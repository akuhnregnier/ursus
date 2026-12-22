# ui-medium-change / quality-1


**1. Bash** 
````
cd /work/review; cat request.md; ls; wc -l *.patch; cat A.patch
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (52.8KB). Full output saved to: /root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/bf7xz1wt3.txt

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
A
A.patch
B
B.patch
C
C.patch
request.md
start
  1534 A.patch
  1233 B.patch
  1099 C.patch
  3866 total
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/review; cat B.patch
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (40KB). Full output saved to: /root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/by5i2ukh3.txt

Preview (first 2KB):
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
index fe14a4c..48746ce 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
@@ -1,9 +1,10 @@
 import { delay, http } from 'msw';
 
 import { env } from '@/config/env';
-import { db } from '@/testing/mocks/db';
+import { useLogin, useLogout } from '@/lib/auth';
 import { server } from '@/testing/mocks/server';
 import {
+  act,
   createDiscussion,
   createUser,
   renderApp,
@@ -28,12 +29,32 @@ const pinButton = (title: string, name: 'Pin' | 'Unpin') =>
 const isPinned = (title: string) =>
   within(row(title)).queryByText('Pinned', { exact: true }) !== null;
 
-const waitForRows = () =>
-  waitFor(() => expect(rowTitles()).toHaveLength(titles.length));
+const waitForRows = (count = titles.length) =>
+  waitFor(() => expect(rowTitles()).toHaveLength(count));
 
-test('an admin pins and unpins a discussion', async () => {
-  await renderDiscussions({ titles });
-  await waitForRows();
+// a team member who is not an admin, with discussions listed oldest to newest
+const renderAsMember = async (names = titles) => {
+  const user = await createUser({ role: 'USER' });
+  for (const [index, title] of names.entries()) {
+    await createDiscussion({
+      title,
+      teamId: user.teamId,
+      authorId: user.id,
+      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
+    });
+  }
+  const utils = await renderApp(<DiscussionsRoute />, { user });
+  await waitForRows(names.length);
+  return { ...utils, user };
+};
+
+test.each(['admin', 'member'])('an %s pins and unpins', async (who) => {
+  if (who === 'admin') {
+    await renderDiscussions({ titles });
+    await waitForRows();
+  } else {
+    await renderAsMember();
+  }
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/review; cat C.patch
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/by1590irb.txt

Preview (first 2KB):
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
index fe14a4c..a4d4fd3 100644
--- a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
@@ -1,10 +1,11 @@
 import { delay, http } from 'msw';
 
+import { DashboardLayout } from '@/components/layouts';
 import { env } from '@/config/env';
-import { db } from '@/testing/mocks/db';
 import { server } from '@/testing/mocks/server';
 import {
   createDiscussion,
+  createPin,
   createUser,
   renderApp,
   screen,
@@ -13,6 +14,7 @@ import {
   within,
 } from '@/testing/test-utils';
 
+import LoginRoute from '../../../auth/login';
 import DiscussionsRoute from '../discussions';
 
 import { renderDiscussions, rowTitles } from './discussions-page';
@@ -31,7 +33,7 @@ const isPinned = (title: string) =>
 const waitForRows = () =>
   waitFor(() => expect(rowTitles()).toHaveLength(titles.length));
 
-test('an admin pins and unpins a discussion', async () => {
+test('pins and unpins a discussion', async () => {
   await renderDiscussions({ titles });
   await waitForRows();
   expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
@@ -63,48 +65,70 @@ test('an admin pins and unpins a discussion', async () => {
   expect(pinButton('First', 'Pin')).toBeInTheDocument();
 });
 
-test('a fourth pin is refused with one message', async () => {
+test('says that pins are personal, and has no limit', async () => {
   await renderDiscussions({ titles });
   await waitForRows();
-  for (const title of ['First', 'Second', 'Third']) {
+  expect(screen.getByText(/pins are personal/i)).toBeInTheDocument();
+
+  for (const title of titles) {
     await userEvent.click(pinButton(title, 'Pin'));
     await waitFor(() => expect(isPinned(title)).toBe(true));
   }
-
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/review; for f in A B C; do echo "== $f"; grep -E '^diff|^\+\+\+' $f.patch | grep diff | awk '{print $3, "" }'; done
````
<details><summary>result, 2717 chars</summary>

````
== A
a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx 
a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx 
a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx 
a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx 
a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx 
a/apps/react-vite/src/app/routes/auth/login.tsx 
a/apps/react-vite/src/app/routes/auth/register.tsx 
a/apps/react-vite/src/features/discussions/components/pin-discussion.tsx 
a/apps/react-vite/src/testing/mocks/__tests__/db-migration.test.ts 
a/apps/react-vite/src/testing/mocks/db.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-pin.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-write.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/discussions.ts 
a/apps/react-vite/src/testing/test-utils.tsx 
== B
a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx 
a/apps/react-vite/src/features/discussions/components/discussions-list.tsx 
a/apps/react-vite/src/features/discussions/components/pin-discussion.tsx 
a/apps/react-vite/src/lib/__tests__/auth-cache.test.tsx 
a/apps/react-vite/src/lib/auth.tsx 
a/apps/react-vite/src/testing/mocks/__tests__/db-migration.test.ts 
a/apps/react-vite/src/testing/mocks/db.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-pin.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-write.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/discussions.ts 
a/apps/react-vite/src/types/api.ts 
== C
a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx 
a/apps/react-vite/src/app/routes/auth/login.tsx 
a/apps/react-vite/src/app/routes/auth/register.tsx 
a/apps/react-vite/src/features/discussions/components/discussions-list.tsx 
a/apps/react-vite/src/features/discussions/components/pin-discussion.tsx 
a/apps/react-vite/src/testing/mocks/__tests__/db.test.ts 
a/apps/react-vite/src/testing/mocks/db.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-list.test.ts 
a/apps/react-vite/src/testing/mocks/handlers/__tes
... [217 more characters]
````
</details>

**5. Bash** 
````
cd /work/review; python3 -I - <<'E'
import re
for f in 'ABC':
    print('=================',f)
    keep=True
    for l in open(f+'.patch'):
        if l.startswith('diff'): keep='__tests__' not in l and '.test.' not in l
        if keep and not l.startswith('index'): print(l,end='')
E
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (47.3KB). Full output saved to: /root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/b7qwsw1vh.txt

Preview (first 2KB):
================= A
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
@@ -39,6 +39,9 @@ const DiscussionsRoute = () => {
           <CreateDiscussion />
         </div>
       </div>
+      <p className="text-sm text-muted-foreground">
+        Pins are only visible to you.
+      </p>
       <div className="mt-4">
         <DiscussionsList
           onDiscussionPrefetch={(id) => {
diff --git a/apps/react-vite/src/app/routes/auth/login.tsx b/apps/react-vite/src/app/routes/auth/login.tsx
--- a/apps/react-vite/src/app/routes/auth/login.tsx
+++ b/apps/react-vite/src/app/routes/auth/login.tsx
@@ -1,11 +1,14 @@
+import { useQueryClient } from '@tanstack/react-query';
 import { useNavigate, useSearchParams } from 'react-router';
 
 import { AuthLayout } from '@/components/layouts/auth-layout';
 import { paths } from '@/config/paths';
 import { LoginForm } from '@/features/auth/components/login-form';
+import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
 
 const LoginRoute = () => {
   const navigate = useNavigate();
+  const queryClient = useQueryClient();
   const [searchParams] = useSearchParams();
   const redirectTo = searchParams.get('redirectTo');
 
@@ -13,6 +16,10 @@ const LoginRoute = () => {
     <AuthLayout title="Log in to your account">
       <LoginForm
         onSuccess={() => {
+          // cached discussions carry the previous user's pins
+          queryClient.removeQueries({
+            queryKey: getDiscussionsQueryOptions().queryKey,
+          });
           navigate(
             `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
             {
diff --git a/apps/react-vite/src/app/routes/auth/register.tsx b/apps/react-vite/src/app/routes/auth/register.tsx
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/b7qwsw1vh.txt"
}
````
<details><summary>result, 54448 chars</summary>

````
1	================= A
2	diff --git a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
3	--- a/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
4	+++ b/apps/react-vite/src/app/routes/app/discussions/discussions.tsx
5	@@ -39,6 +39,9 @@ const DiscussionsRoute = () => {
6	           <CreateDiscussion />
7	         </div>
8	       </div>
9	+      <p className="text-sm text-muted-foreground">
10	+        Pins are only visible to you.
11	+      </p>
12	       <div className="mt-4">
13	         <DiscussionsList
14	           onDiscussionPrefetch={(id) => {
15	diff --git a/apps/react-vite/src/app/routes/auth/login.tsx b/apps/react-vite/src/app/routes/auth/login.tsx
16	--- a/apps/react-vite/src/app/routes/auth/login.tsx
17	+++ b/apps/react-vite/src/app/routes/auth/login.tsx
18	@@ -1,11 +1,14 @@
19	+import { useQueryClient } from '@tanstack/react-query';
20	 import { useNavigate, useSearchParams } from 'react-router';
21	 
22	 import { AuthLayout } from '@/components/layouts/auth-layout';
23	 import { paths } from '@/config/paths';
24	 import { LoginForm } from '@/features/auth/components/login-form';
25	+import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
26	 
27	 const LoginRoute = () => {
28	   const navigate = useNavigate();
29	+  const queryClient = useQueryClient();
30	   const [searchParams] = useSearchParams();
31	   const redirectTo = searchParams.get('redirectTo');
32	 
33	@@ -13,6 +16,10 @@ const LoginRoute = () => {
34	     <AuthLayout title="Log in to your account">
35	       <LoginForm
36	         onSuccess={() => {
37	+          // cached discussions carry the previous user's pins
38	+          queryClient.removeQueries({
39	+            queryKey: getDiscussionsQueryOptions().queryKey,
40	+          });
41	           navigate(
42	             `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
43	             {
44	diff --git a/apps/react-vite/src/app/routes/auth/register.tsx b/apps/react-vite/src/app/routes/auth/register.tsx
45	--- a/apps/react-vite/src/app/routes/auth/register.tsx
46	+++ b/apps/react-vite/src/app/routes/auth/register.tsx
47	@@ -1,13 +1,16 @@
48	+import { useQueryClient } from '@tanstack/react-query';
49	 import { useState } from 'react';
50	 import { useNavigate, useSearchParams } from 'react-router';
51	 
52	 import { AuthLayout } from '@/components/layouts/auth-layout';
53	 import { paths }
... [51948 more characters]
````
</details>

**7. Bash** 
````
cd /work/review/start/apps/react-vite; cat src/lib/auth.tsx src/app/routes/auth/login.tsx; cat src/features/auth/components/login-form.tsx; cat src/testing/mocks/db.ts; cat src/features/discussions/api/get-discussions.ts src/features/discussions/api/pin-discussion.ts src/features/discussions/components/discussions-list.tsx src/app/routes/app/discussions/discussions.tsx; grep -rnE "useLogout|useLogin|useRegister|queryClient\.(clear|remove)|window.location" src --include=*.ts* ; cat src/lib/react-query.ts; cat node_modules/react-query-auth/dist/index.js ../../node_modules/react-query-auth/dist/index.js 2>/dev/null | head -80
````
<details><summary>result, 17646 chars</summary>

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
import { useNavigate, useSearchParams } from 'react-router';

import { AuthLayout } from
... [15146 more characters]
````
</details>

**8. Bash** 
````
cd /work/review; cat start/apps/react-vite/src/testing/mocks/utils.ts start/apps/react-vite/src/components/ui/table/table.tsx; cat start/apps/react-vite/src/testing/mocks/handlers/discussions.ts | sed -n 60,140p; ls start/apps/react-vite/src/testing/mocks/handlers/; grep -rn "pinned" start/apps/react-vite/src start/apps/react-vite/e2e start/apps/*/src --include=*.ts* | grep -v __tests__ | grep -v react-vite/src/testing; grep -rn "discussion" start/apps/react-vite/src/testing/mocks/handlers/users.ts start/apps/react-vite/src/testing/mocks/handlers/teams.ts
````
<details><summary>result, 11506 chars</summary>

````
import Cookies from 'js-cookie';
import { delay } from 'msw';

import { db } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};

export const networkDelay = () => {
  const delayTime = import.meta.env.TEST
    ? 200
    : Math.floor(Math.random() * 700) + 300;
  return delay(delayTime);
};

const omit = <T extends object>(obj: T, keys: string[]): T => {
  const result = {} as T;
  for (const key in obj) {
    if (!keys.includes(key)) {
      result[key] = obj[key];
    }
  }

  return result;
};

export const sanitizeUser = <O extends object>(user: O) =>
  omit<O>(user, ['password', 'iat']);

export function authenticate({
  email,
  password,
}: {
  email: string;
  password: string;
}) {
  const user = db.user.findFirst({
    where: {
      email: {
        equals: email,
      },
    },
  });

  if (user?.password === hash(password)) {
    const sanitizedUser = sanitizeUser(user);
    const encodedToken = encode(sanitizedUser);
    return { user: sanitizedUser, jwt: encodedToken };
  }

  const error = new Error('Invalid username or password');
  throw error;
}

export const AUTH_COOKIE = `bulletproof_react_app_token`;

export function requireAuth(cookies: Record<string, string>) {
  try {
    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    if (!encodedToken) {
      return { error: 'Unauthorized', user: null };
    }
    const decodedToken = decode(encodedToken) as { id: string };

    const user = db.user.findFirst({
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
import { ArchiveX } from 'lucide-react';
import * 
... [9006 more characters]
````
</details>

**9. Bash** 
````
cd /work/review; d=$(find / -type d -name react-query-auth -path '*node_modules*' 2>/dev/null | head -1); echo $d; [ -n "$d" ] && cat $d/dist/*.js | head -60; grep -n -B3 -A8 "useLogout" start/apps/react-vite/src/components/layouts/dashboard-layout.tsx; grep -rn "LoginForm\|RegisterForm\|/auth/login" start/apps/react-vite/src --include=*.tsx | grep -v __tests__; ls start/apps/react-vite/src/app/routes/app/discussions/__tests__/ ; ls start/apps/react-vite/e2e/tests
````

**10. Bash** 
````
cd /work/review; python3 -I - <<'E'
for f in 'ABC':
    print('=================',f)
    keep=False
    for l in open(f+'.patch'):
        if l.startswith('diff'): keep='__tests__' in l or '.test.' in l; print(l,end='') if keep else None; continue
        if keep and not l.startswith(('index','---','+++')): print(l,end='')
E
````
<details><summary>result, 5151 chars</summary>

````
/usr/local/share/.cache/yarn/v6/npm-react-query-auth-2.4.3-63d0faf866a5844b18c89257f9c17121ac3b682c-integrity/node_modules/react-query-auth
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
      mutationFn: loginFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuc
... [2651 more characters]
````
</details>
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (78KB). Full output saved to: /root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/b12ab5z1x.txt

Preview (first 2KB):
================= A
diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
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
@@ -0,0 +1,40 @@
+import { screen, waitFor } from '@/testing/test-utils';
+
+import { renderDiscussions, rowTitles } from './discussions-page';
+
+const note = () => screen.getByText('Pins are only visible to you.');
+
+describe.each(['USER', 'ADMIN'] as const)('for the role %s', (role) => {
+  test('the note is there with rows, above the list', async () => {
+    await renderDiscussions({ titles: ['First'], role });
+    await waitFor(() => expect(rowTitles()).toEqual(['First']));
+
+    expect(note()).toBeVisible();
+    expect(note().compareDocumentPosition(screen.getByRole('table'))).toBe(
+      Node.DOCUMENT_POSITION_FOLLOWING,
+    );
+    expect(screen.getByRole('combobox').compareDocumentPosition(note())).toBe(
+      Node.DOCUMENT_POSITION_FOLLOWING,
+    );
+  });
+
+  test('the note is there without discussions', async () => {
+    await renderDiscussions({ titles: [], role });
+
+    expect(await screen.findByText('No Entries Found')).toBeInTheDocument();
+    expect(note()).toBeVisible();
+  });
+
+  test('the note is there with a search without matches', async () => {
+    await renderDiscussions({
...
</persisted-output>
````
</details>

I've compared the non-test changes and the existing auth and cache code. Next I'm checking the tests.


**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-review/e022298d-e439-4d82-8d40-3b32dadeee01/tool-results/b12ab5z1x.txt"
}
````
<details><summary>result, 90645 chars</summary>

````
1	================= A
2	diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
3	@@ -17,13 +17,15 @@ export const renderDiscussions = async ({
4	   url = PATH,
5	   withLoader = false,
6	   routes = [],
7	+  role = 'ADMIN',
8	 }: {
9	   titles: string[];
10	   url?: string;
11	   withLoader?: boolean;
12	   routes?: object[];
13	+  role?: 'ADMIN' | 'USER';
14	 }) => {
15	-  const user = await createUser({ role: 'ADMIN' });
16	+  const user = await createUser({ role });
17	   for (const [index, title] of titles.entries()) {
18	     await createDiscussion({
19	       title,
20	diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx b/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-note.test.tsx
21	new file mode 100644
22	@@ -0,0 +1,40 @@
23	+import { screen, waitFor } from '@/testing/test-utils';
24	+
25	+import { renderDiscussions, rowTitles } from './discussions-page';
26	+
27	+const note = () => screen.getByText('Pins are only visible to you.');
28	+
29	+describe.each(['USER', 'ADMIN'] as const)('for the role %s', (role) => {
30	+  test('the note is there with rows, above the list', async () => {
31	+    await renderDiscussions({ titles: ['First'], role });
32	+    await waitFor(() => expect(rowTitles()).toEqual(['First']));
33	+
34	+    expect(note()).toBeVisible();
35	+    expect(note().compareDocumentPosition(screen.getByRole('table'))).toBe(
36	+      Node.DOCUMENT_POSITION_FOLLOWING,
37	+    );
38	+    expect(screen.getByRole('combobox').compareDocumentPosition(note())).toBe(
39	+      Node.DOCUMENT_POSITION_FOLLOWING,
40	+    );
41	+  });
42	+
43	+  test('the note is there without discussions', async () => {
44	+    await renderDiscussions({ titles: [], role });
45	+
46	+    expect(await screen.findByText('No Entries Found')).toBeInTheDocument();
47	+    expect(note()).toBeVisible();
48	+  });
49	+
50	+  test('the note is there with a search without matches', async () => {
51	+    await renderDiscussions({
52	+      titles: ['First'],
53	+      role,
54	+      url: '/app/discussions?q=nothing',
55	+    });
56	+
57	+    expect(
58	+      await screen.findByText('No discussions match "nothing"'),
59	+    ).toBeInTheDocument();
60	+    expect(note()).toBeVisible();
61	+  });
62	+});
63	diff --git a/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-
... [88145 more characters]
````
</details>

**12. Bash** 
````
cd /work/review; cat > result.json <<'E'
{
 "ranking": ["B", "A", "C"],
 "scores": {
  "A": {"correctness": 9, "fit": 8, "clarity": 8, "tests": 8, "overall": 8},
  "B": {"correctness": 9, "fit": 8, "clarity": 8, "tests": 8, "overall": 8},
  "C": {"correctness": 9, "fit": 7, "clarity": 8, "tests": 7, "overall": 7}
 },
 "findings": [
  {"alternative": "B", "severity": "minor", "what": "The note that pins are personal is rendered only when the current page has rows, so it is absent for an empty list, a search without matches and while loading.", "where": "apps/react-vite/src/features/discussions/components/discussions-list.tsx (added `discussions.length > 0 &&` paragraph)"},
  {"alternative": "B", "severity": "minor", "what": "useLogin and useRegister are now hand-written wrappers around the react-query-auth hooks, with their own options merging. This is more machinery to maintain, although it puts cache clearing in one place and covers every cached query.", "where": "apps/react-vite/src/lib/auth.tsx (removeCachedData, useLogin, useRegister)"},
  {"alternative": "B", "severity": "minor", "what": "The persistence test restores the stubbed NODE_ENV only on its last line, not in afterEach, so a failed assertion leaves the stub in place for any later test.", "where": "apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-pin.test.ts ('pins are saved and removed in the stored data')"},
  {"alternative": "A", "severity": "minor", "what": "Cache clearing for a change of account is copied into the login and register route components. Any other sign-in path would miss it, and other per-user cached data is left alone.", "where": "apps/react-vite/src/app/routes/auth/login.tsx and register.tsx (onSuccess removeQueries)"},
  {"alternative": "A", "severity": "minor", "what": "The new discussionPin model has no createdAt, unlike every other model. setPinned also uses `user?.id ?? ''` and `user?.teamId` after the auth check, which hides the guarantee that a user exists.", "where": "apps/react-vite/src/testing/mocks/db.ts (discussionPin); handlers/discussions.ts (setPinned, ownPin)"},
  {"alternative": "A", "severity": "minor", "what": "The tests are bulky for the change. They include a session test that rebuilds the whole router with a vitest workaround and DOM-order assertions on the note, both likely to be costly to keep up.", "where": "apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-session.test.tsx; discussions-pin-note.test.tsx"},
  {"alternative": "C", "severity": "minor", "what": "Cache clearing is duplicated in the login and register routes with a hard-coded ['discussions'] key instead of getDiscussionsQueryOptions().queryKey.", "where": "apps/react-vite/src/app/routes/auth/login.tsx and register.tsx"},
  {"alternative": "C", "severity": "minor", "what": "`if (error)` is changed to `if (!user)` across all discussion handlers, which is churn not needed by the request.", "where": "apps/react-vite/src/testing/mocks/handlers/
... [1318 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `result.json`, ranking B first, then A, then C; all three appear to meet the request, and I found no major defects from reading the code (I ran no tests). B wins narrowly because it clears cached data in one place in the auth module, while A has the most thorough but bulkier tests and copies that clearing into two routes, as C does with thinner tests. It is a close call, especially between B and A, since A's always-visible note about personal pins is simpler than B's, which disappears when the list is empty.
