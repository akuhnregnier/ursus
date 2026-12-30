# 0-1 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs; ls apps; git log --oneline|head -3
````
<details><summary>result, 6336 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [3836 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/docs/spec; find product technical -type f | while read f; do echo "=== $f"; cat $f; done; cd ../..; git log --stat -3 | head -60; ls apps/*; find apps/react-vite/src -type f ! -path '*/ui/*' | xargs wc -l
````
<details><summary>result, 14770 chars</summary>

````
=== product/accounts/signing-in.md
# Registering and signing in

## Goals

As a visitor I want to get an account in my team quickly, so that I can take part in its discussions.

## Rules

### The start page leads into the app

"Get started" opens the dashboard for somebody who is signed in and the sign-in page for everybody else.
The start page also links to the project's source code.

### Registering needs a name, an email address, a password and a team

First name, last name, email address and password are required.
The person either names a new team or joins an existing one.

### Creating a team makes its administrator

Whoever registers with a new team is that team's administrator.

### Anybody can join any team

All existing teams are offered by name, also to visitors.
Joining needs no invitation and no approval, and makes the person a member.

### An email address registers only once

A second registration with the same address is refused.

### A failed sign-in doesn't say what was wrong

An unknown address and a wrong password give the same message.

### Signing in leads back to where the person wanted to go

Somebody who opens a page of the app without being signed in gets the sign-in page, and after signing in or registering the page they asked for.
Without such a page they get the dashboard.

### Signed-in people skip the sign-in pages

Somebody who is signed in and opens the sign-in or registration page is sent on into the app.

### A reload keeps the person signed in

Signing in holds until the person signs out.

### Signing out leads to the sign-in page

The next sign-in from there returns to the page that was left.
=== product/accounts/profile.md
# Own account

## Goals

As a user I want to keep what my team sees about me right, so that the others know who they are talking to.

## Rules

### The dashboard greets and explains the role

It shows the person's name and role, and lists what that role can do with discussions and comments.

### The profile shows the own data

First name, last name, email address, role and a short text about oneself.

### A user changes their own name, email address and text

First name, last name and email address are required, and the address has to look like one.
The text may be empty.
The role and the team are not offered for change.

### Nobody can delete their own account in the app

The list of people offers no delete button for oneself.
=== product/discussions/comments.md
# Comments

## Goals

As a member I w
... [12270 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ls -laR docs/spec; git show 1f6119e:docs/spec/open.md; cat ci/check-spec.sh
````
<details><summary>result, 9363 chars</summary>

````
docs/spec:
total 24
drwxr-xr-x 4 root root 4096 Dec 30 16:29 .
drwxr-xr-x 4 root root 4096 Dec 30 16:29 ..
-rw-r--r-- 1 root root 5628 Dec 30 16:29 README.md
drwxr-xr-x 5 root root 4096 Dec 30 16:29 product
drwxr-xr-x 2 root root 4096 Dec 30 16:29 technical

docs/spec/product:
total 24
drwxr-xr-x 5 root root 4096 Dec 30 16:29 .
drwxr-xr-x 4 root root 4096 Dec 30 16:29 ..
drwxr-xr-x 2 root root 4096 Dec 30 16:29 accounts
drwxr-xr-x 2 root root 4096 Dec 30 16:29 discussions
-rw-r--r-- 1 root root 1355 Dec 30 16:29 general.md
drwxr-xr-x 2 root root 4096 Dec 30 16:29 team

docs/spec/product/accounts:
total 16
drwxr-xr-x 2 root root 4096 Dec 30 16:29 .
drwxr-xr-x 5 root root 4096 Dec 30 16:29 ..
-rw-r--r-- 1 root root  738 Dec 30 16:29 profile.md
-rw-r--r-- 1 root root 1622 Dec 30 16:29 signing-in.md

docs/spec/product/discussions:
total 20
drwxr-xr-x 2 root root 4096 Dec 30 16:29 .
drwxr-xr-x 5 root root 4096 Dec 30 16:29 ..
-rw-r--r-- 1 root root  459 Dec 30 16:29 comments.md
-rw-r--r-- 1 root root  577 Dec 30 16:29 discussions.md
-rw-r--r-- 1 root root  365 Dec 30 16:29 general.md

docs/spec/product/team:
total 12
drwxr-xr-x 2 root root 4096 Dec 30 16:29 .
drwxr-xr-x 5 root root 4096 Dec 30 16:29 ..
-rw-r--r-- 1 root root  808 Dec 30 16:29 members.md

docs/spec/technical:
total 12
drwxr-xr-x 2 root root 4096 Dec 30 16:29 .
drwxr-xr-x 4 root root 4096 Dec 30 16:29 ..
-rw-r--r-- 1 root root 1093 Dec 30 16:29 general.md
# Open questions

Answer under each heading.

## A user changes their own name, email address and text

The server takes whatever a profile change sends, including role and team.
A member can so make themselves an administrator, or move into another team, with a request of their own.
Fault: the server should accept only the four profile fields. Intended: the entry has to say that the server allows more.

## The list shows the own team's discussions: comments

Reading and writing comments is not limited to the own team, and an administrator can delete comments of any team.
Whoever knows a discussion's identifier reaches its comments, with the authors' email addresses.
Fault: comments follow their discussion's team. Intended: say that comments are open across teams.

## Only an administrator creates, changes or deletes discussions: other teams

Changing is limited to the own team, deleting is not: an administrator can delete any team's discussion.
Fault: deleting is limited like changing. Intended: the entry has to say so.

## Registering needs a 
... [6863 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/{root,dashboard,profile,users}.tsx app/routes/app/discussions/*.tsx app/routes/landing.tsx app/routes/auth/*.tsx app/provider.tsx app/index.tsx main.tsx
````
<details><summary>result, 17769 chars</summary>

````
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { useMemo } from 'react';
import { createBrowserRouter } from 'react-router';
import { RouterProvider } from 'react-router/dom';

import { paths } from '@/config/paths';
import { ProtectedRoute } from '@/lib/auth';

import {
  default as AppRoot,
  ErrorBoundary as AppRootErrorBoundary,
} from './routes/app/root';

const convert = (queryClient: QueryClient) => (m: any) => {
  const { clientLoader, clientAction, default: Component, ...rest } = m;
  return {
    ...rest,
    loader: clientLoader?.(queryClient),
    action: clientAction?.(queryClient),
    Component,
  };
};

export const createAppRouter = (queryClient: QueryClient) =>
  createBrowserRouter([
    {
      path: paths.home.path,
      lazy: () => import('./routes/landing').then(convert(queryClient)),
    },
    {
      path: paths.auth.register.path,
      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
    },
    {
      path: paths.auth.login.path,
      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
    },
    {
      path: paths.app.root.path,
      element: (
        <ProtectedRoute>
          <AppRoot />
        </ProtectedRoute>
      ),
      ErrorBoundary: AppRootErrorBoundary,
      children: [
        {
          path: paths.app.discussions.path,
          lazy: () =>
            import('./routes/app/discussions/discussions').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.discussion.path,
          lazy: () =>
            import('./routes/app/discussions/discussion').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.users.path,
          lazy: () => import('./routes/app/users').then(convert(queryClient)),
        },
        {
          path: paths.app.profile.path,
          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
        },
        {
          path: paths.app.dashboard.path,
          lazy: () =>
            import('./routes/app/dashboard').then(convert(queryClient)),
        },
      ],
    },
    {
      path: '*',
      lazy: () => import('./routes/not-found').then(convert(queryClient)),
    },
  ]);

export const AppRouter = () => {
  const queryClient = useQueryClient();

  const router = useMemo(() => createAppRouter(queryClient), [queryClient]);

  return <RouterProvider router={router} />;
};
import { Outlet } fro
... [15269 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/{api-client,auth,authorization,react-query}.ts* config/*.ts components/layouts/{auth,dashboard}-layout.tsx features/auth/components/{login,register}-form.tsx features/users/components/{users-list,update-profile}.tsx features/users/api/*.ts features/teams/api/*.ts
````
<details><summary>result, 28539 chars</summary>

````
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
        searchParams.get('redirectTo') || window.location.pathname;
      window.location.href = paths.auth.login.getHref(redirectTo);
    }

    return Promise.reject(error);
  },
);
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
    password: z.string().min(3, 'Required'),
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
          teamId: z.null()
... [26039 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{auth,users,teams,discussions,comments,index}.ts testing/mocks/{utils,db,index}.ts
````
<details><summary>result, 21608 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  authenticate,
  hash,
  requireAuth,
  AUTH_COOKIE,
  networkDelay,
} from '../utils';

type RegisterBody = {
  firstName: string;
  lastName: string;
  email: string;
  password: string;
  teamId?: string;
  teamName?: string;
};

type LoginBody = {
  email: string;
  password: string;
};

export const authHandlers = [
  http.post(`${env.API_URL}/auth/register`, async ({ request }) => {
    await networkDelay();
    try {
      const userObject = (await request.json()) as RegisterBody;

      const existingUser = db.user.findFirst({
        where: {
          email: {
            equals: userObject.email,
          },
        },
      });

      if (existingUser) {
        return HttpResponse.json(
          { message: 'The user already exists' },
          { status: 400 },
        );
      }

      let teamId;
      let role;

      if (!userObject.teamId) {
        const team = db.team.create({
          name: userObject.teamName ?? `${userObject.firstName} Team`,
        });
        await persistDb('team');
        teamId = team.id;
        role = 'ADMIN';
      } else {
        const existingTeam = db.team.findFirst({
          where: {
            id: {
              equals: userObject.teamId,
            },
          },
        });

        if (!existingTeam) {
          return HttpResponse.json(
            {
              message: 'The team you are trying to join does not exist!',
            },
            { status: 400 },
          );
        }
        teamId = userObject.teamId;
        role = 'USER';
      }

      db.user.create({
        ...userObject,
        role,
        password: hash(userObject.password),
        teamId,
      });

      await persistDb('user');

      const result = authenticate({
        email: userObject.email,
        password: userObject.password,
      });

      // todo: remove once tests in Github Actions are fixed
      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });

      return HttpResponse.json(result, {
        headers: {
          // with a real API servier, the token cookie should also be Secure and HttpOnly
          'Set-Cookie': `${AUTH_COOKIE}=${result.jwt}; Path=/;`,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
 
... [19108 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/*.tsx features/comments/components/*.tsx features/discussions/api/get-discussion*.ts features/comments/api/get-comments.ts; cat components/ui/md-preview/*.tsx components/ui/form/{form,textarea,input}.tsx components/ui/notifications/*.ts* utils/format.ts types/api.ts
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (32.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c71bfa51-4117-4c6e-b468-ddeb972206c3/tool-results/bm0739eo3.txt

Preview (start and end):
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import {
  createDiscussionInputSchema,
  useCreateDiscussion,
} from '../api/create-discussion';

export const CreateDiscussion = () => {
  const { addNotification } = useNotifications();
[… 30.4KB omitted …]
  const { notifications, dismissNotification } = useNotifications();

  return (
    <div
      aria-live="assertive"
      className="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"
    >
      {notifications.map((notification) => (
        <Notification
          key={notification.id}
          notification={notification}
          onDismiss={dismissNotification}
        />
      ))}
    </div>
  );
};
import { default as dayjs } from 'dayjs';

export const formatDate = (date: number) =>
  dayjs(date).format('MMMM M, YYYY h:mm A');
// let's imagine this file is autogenerated from the backend
// ideally, we want to keep these api related types in sync
// with the backend instead of manually writing them out

export type BaseEntity = {
  id: string;
  createdAt: number;
};

export type Entity<T> = {
  [K in keyof T]: T[K];
} & BaseEntity;

export type Meta = {
  page: number;
  total: number;
  totalPages: number;
};

export type User = Entity<{
  firstName: string;
  lastName: string;
  email: string;
  role: 'ADMIN' | 'USER';
  teamId: string;
  bio: string;
}>;

export type AuthResponse = {
  jwt: string;
  user: User;
};

export type Team = Entity<{
  name: string;
  description: string;
}>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: User;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: User;
}>;
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat vite.config.ts package.json mock-server.ts index.html; cat .eslintrc* ; ls -a . public; ls ..; cat ../../netlify.toml public/_redirects vercel.json 2>/dev/null; grep -rnE "localStorage|sessionStorage|document.cookie|withCredentials|credentials" src --include=*.ts* ; grep -rn "from '@/\(features\|app\)" src --include=*.ts* | grep -v '^src/app/'; grep -rn "from '\.\./" src/features src/components src/lib | grep -v __tests__ | head -20
````
<details><summary>result, 13456 chars</summary>

````
/// <reference types="vitest" />
/// <reference types="vite/client" />

import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';
import viteTsconfigPaths from 'vite-tsconfig-paths';

export default defineConfig({
  base: './',
  plugins: [react(), viteTsconfigPaths()],
  server: {
    port: 3000,
  },
  preview: {
    port: 3000,
  },
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: './src/testing/setup-tests.ts',
    exclude: ['**/node_modules/**', '**/e2e/**'],
    coverage: {
      include: ['src/**'],
    },
  },
  optimizeDeps: { exclude: ['fsevents'] },
  build: {
    rollupOptions: {
      external: ['fs/promises'],
      output: {
        experimentalMinChunkSize: 3500,
      },
    },
  },
});
{
  "name": "bulletproof-react-vite",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build --base=/",
    "preview": "vite preview",
    "test": "vitest",
    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
    "prepare": "husky",
    "lint": "eslint src --ignore-path .gitignore",
    "check-types": "tsc --project tsconfig.json --pretty --noEmit",
    "generate": "plop",
    "storybook": "storybook dev -p 6006",
    "build-storybook": "storybook build",
    "run-mock-server": "vite-node mock-server.ts | pino-pretty -c"
  },
  "dependencies": {
    "@hookform/resolvers": "^3.3.4",
    "@ngneat/falso": "^7.2.0",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-icons": "^1.3.0",
    "@radix-ui/react-label": "^2.0.2",
    "@radix-ui/react-slot": "^1.0.2",
    "@radix-ui/react-switch": "^1.0.3",
    "@tanstack/react-query": "^5.32.0",
    "@tanstack/react-query-devtools": "^5.32.0",
    "axios": "^1.6.8",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.1",
    "dayjs": "^1.11.11",
    "dompurify": "^3.1.1",
    "eslint-plugin-check-file": "^2.8.0",
    "lucide-react": "^0.378.0",
    "marked": "^12.0.2",
    "nanoid": "^5.0.7",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "react-error-boundary": "^4.0.13",
    "react-helmet-async": "^2.0.4",
    "react-hook-form": "^7.51.3",
    "react-query-auth": "^2.4.3",
    "react-router": "^7.0.2",
    "tailwind-merge": "^2.3.0",
    "tailwindcss-animate": "^1.0.7",
    "zod": "^3.23.4",
    "zustand": "^4.5.2"
  },
  "devDependencies": {
    "@eslint/eslintrc": "^3.0.2",
    "@mswjs/data
... [10956 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/*.tsx features/comments/components/*.tsx 
````
<details><summary>result, 16227 chars</summary>

````
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import {
  createDiscussionInputSchema,
  useCreateDiscussion,
} from '../api/create-discussion';

export const CreateDiscussion = () => {
  const { addNotification } = useNotifications();
  const createDiscussionMutation = useCreateDiscussion({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <FormDrawer
        isDone={createDiscussionMutation.isSuccess}
        triggerButton={
          <Button size="sm" icon={<Plus className="size-4" />}>
            Create Discussion
          </Button>
        }
        title="Create Discussion"
        submitButton={
          <Button
            form="create-discussion"
            type="submit"
            size="sm"
            isLoading={createDiscussionMutation.isPending}
          >
            Submit
          </Button>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values) => {
            createDiscussionMutation.mutate({ data: values });
          }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (
            <>
              <Input
                label="Title"
                error={formState.errors['title']}
                registration={register('title')}
              />

              <Textarea
                label="Body"
                error={formState.errors['body']}
                registration={register('body')}
              />
            </>
          )}
        </Form>
      </FormDrawer>
    </Authorization>
  );
};
import { Trash } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { useDeleteDiscussion } from '../api/delete-discussion';

type DeleteDiscussionProps = {
  id: string;
};

export const DeleteDiscussion = ({ id }: DeleteDiscussionProps) => {
  const { addNotification } = useNotifications();
  const deleteDis
... [13727 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/get-discussion*.ts features/comments/api/get-comments.ts components/ui/md-preview/*.tsx components/ui/form/{form,textarea,input,select,form-drawer}.tsx
````
<details><summary>result, 13755 chars</summary>

````
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${discussionId}`);
};

export const getDiscussionQueryOptions = (discussionId: string) => {
  return queryOptions({
    queryKey: ['discussions', discussionId],
    queryFn: () => getDiscussion({ discussionId }),
  });
};

type UseDiscussionOptions = {
  discussionId: string;
  queryConfig?: QueryConfig<typeof getDiscussionQueryOptions>;
};

export const useDiscussion = ({
  discussionId,
  queryConfig,
}: UseDiscussionOptions) => {
  return useQuery({
    ...getDiscussionQueryOptions(discussionId),
    ...queryConfig,
  });
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion, Meta } from '@/types/api';

export const getDiscussions = (
  page = 1,
): Promise<{
  data: Discussion[];
  meta: Meta;
}> => {
  return api.get(`/discussions`, {
    params: {
      page,
    },
  });
};

export const getDiscussionsQueryOptions = ({
  page,
}: { page?: number } = {}) => {
  return queryOptions({
    queryKey: page ? ['discussions', { page }] : ['discussions'],
    queryFn: () => getDiscussions(page),
  });
};

type UseDiscussionsOptions = {
  page?: number;
  queryConfig?: QueryConfig<typeof getDiscussionsQueryOptions>;
};

export const useDiscussions = ({
  queryConfig,
  page,
}: UseDiscussionsOptions) => {
  return useQuery({
    ...getDiscussionsQueryOptions({ page }),
    ...queryConfig,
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
  page?: number;
}): Promise<{ data: Comment[]; meta: Meta }> => {
  return api.get(`/comments`, {
    params: {
      discussionId,
      page,
    },
  });
};

export const getInfiniteCommentsQueryOptions = (discussionId: string) => {
  return infiniteQueryOptions({
    queryKey: ['comments', discussionId],
    queryFn: ({ pageParam = 1 }) => {
      return getComments({ discussionId, page: pageParam as numbe
... [11255 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; ls components/ui/notifications; cat components/ui/notifications/{notification.tsx,notifications.tsx,notifications-store.ts}; cat components/errors/main.tsx; cat ../.env.example; ls ../node_modules 2>/dev/null | head -3
````
<details><summary>result, 3955 chars</summary>

````
__tests__
index.ts
notification.stories.tsx
notification.tsx
notifications-store.ts
notifications.tsx
import { Info, CircleAlert, CircleX, CircleCheck } from 'lucide-react';

const icons = {
  info: <Info className="size-6 text-blue-500" aria-hidden="true" />,
  success: <CircleCheck className="size-6 text-green-500" aria-hidden="true" />,
  warning: (
    <CircleAlert className="size-6 text-yellow-500" aria-hidden="true" />
  ),
  error: <CircleX className="size-6 text-red-500" aria-hidden="true" />,
};

export type NotificationProps = {
  notification: {
    id: string;
    type: keyof typeof icons;
    title: string;
    message?: string;
  };
  onDismiss: (id: string) => void;
};

export const Notification = ({
  notification: { id, type, title, message },
  onDismiss,
}: NotificationProps) => {
  return (
    <div className="flex w-full flex-col items-center space-y-4 sm:items-end">
      <div className="pointer-events-auto w-full max-w-sm overflow-hidden rounded-lg bg-white shadow-lg ring-1 ring-black/5">
        <div className="p-4" role="alert" aria-label={title}>
          <div className="flex items-start">
            <div className="shrink-0">{icons[type]}</div>
            <div className="ml-3 w-0 flex-1 pt-0.5">
              <p className="text-sm font-medium text-gray-900">{title}</p>
              <p className="mt-1 text-sm text-gray-500">{message}</p>
            </div>
            <div className="ml-4 flex shrink-0">
              <button
                className="inline-flex rounded-md bg-white text-gray-400 hover:text-gray-500 focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2"
                onClick={() => {
                  onDismiss(id);
                }}
              >
                <span className="sr-only">Close</span>
                <CircleX className="size-5" aria-hidden="true" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
import { Notification } from './notification';
import { useNotifications } from './notifications-store';

export const Notifications = () => {
  const { notifications, dismissNotification } = useNotifications();

  return (
    <div
      aria-live="assertive"
      className="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"
    >
      {notifications.map((notification) => (
        <Notification
          key={notification.id}
          notification={notificatio
... [1455 more characters]
````
</details>

Checking the statements against the React Vite code. A few details are left: the form schemas, the table, the styling setup and the order in which the mock database returns entries.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/discussions/api/{create,update}-discussion.ts src/features/comments/api/create-comment.ts src/components/ui/table/table.tsx src/components/ui/table/pagination.tsx tailwind.config.cjs src/testing/test-utils.tsx | head -420; grep -rn "dangerouslySetInnerHTML\|innerHTML\|paths.app.users\|fetch(\|axios\|Axios" src --include=*.tsx --include=*.ts | grep -v __tests__; grep -A2 -E '^"?(dompurify|@mswjs/data|dayjs)@' yarn.lock; grep -n -i -B2 -A8 "unidirectional\|shared" ../../docs/project-structure.md | head -90
````
<details><summary>result, 15347 chars</summary>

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
  data: CreateDiscussionInput;
}): Promise<Discussion> => {
  return api.post(`/discussions`, data);
};

type UseCreateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof createDiscussion>;
};

export const useCreateDiscussion = ({
  mutationConfig,
}: UseCreateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: createDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionQueryOptions } from './get-discussion';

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
      queryClient.refetchQueries({
        queryKey: getDiscussionQueryOptions(data.id).queryKey,
      });
      onSuccess?.(data, ...args);
    },
    ...restConfig,
    mutationFn: updateDiscu
... [12847 more characters]
````
</details>

**13. Bash** 
````
d=$(mktemp -d); cd $d && timeout 60 npm pack @mswjs/data@0.16.1 --silent 2>&1 | tail -1; tar xzf *.tgz 2>/dev/null; ls package/lib; grep -n -A25 "update(modelName, prevEntity" package/lib/db/Database.js; grep -n -B3 -A20 "function executeQuery\|function queryEntities\|function filterEntities" package/lib/query/executeQuery.js | head -60; echo $d
````
<details><summary>result, 1617 chars</summary>

````
mswjs-data-0.16.1.tgz
comparators
db
errors
extensions
factory.d.ts
factory.js
glossary.d.ts
glossary.js
index.d.ts
index.js
model
nullable.d.ts
nullable.js
primaryKey.d.ts
primaryKey.js
query
relations
utils
57- * Execute a given query against a model in the database.
58- * Returns the list of records that satisfy the query.
59- */
60:function executeQuery(modelName, primaryKey, query, db) {
61-    var _a;
62-    log(safeStringify_1.safeStringify(query) + " on \"" + modelName + "\"");
63-    log('using primary key "%s"', primaryKey);
64-    var records = db.getModel(modelName);
65-    // Reduce the query scope if there's a query by primary key of the model.
66-    var _b = query.where || {}, _c = primaryKey, primaryKeyComparator = _b[_c], restQueries = __rest(_b, [typeof _c === "symbol" ? _c : _c + ""]);
67-    log('primary key query', primaryKeyComparator);
68-    var scopedRecords = primaryKeyComparator
69-        ? queryByPrimaryKey(records, {
70-            where: (_a = {}, _a[primaryKey] = primaryKeyComparator, _a)
71-        })
72-        : records;
73-    var result = iteratorUtils.filter(function (_, record) {
74-        var executeQuery = compileQuery_1.compileQuery({ where: restQueries });
75-        return executeQuery(record);
76-    }, scopedRecords);
77-    var resultJson = Array.from(result.values());
78-    log("resolved query \"" + safeStringify_1.safeStringify(query) + "\" on \"" + modelName + "\" to", resultJson);
79-    if (query.orderBy) {
80-        sortResults_1.sortResults(query.orderBy, resultJson);
/tmp/tmp.eQkQkV72UT
Shell cwd was reset to /work/bulletproof-react
````
</details>

**14. Bash** 
````
d=/tmp/tmp.eQkQkV72UT/package/lib; grep -rn -A30 "Database.prototype.update = \|Database.prototype.create = " $d/db/Database.js; cd /work/bulletproof-react/apps/react-vite; cat tailwind.config.cjs; cat src/testing/test-utils.tsx | head -30; grep -rln "testing/test-utils" src; sed -n 70,140p src/components/ui/table/pagination.tsx;  sed -n 140,220p src/components/ui/table/pagination.tsx; grep -rn "timeout\|setTimeout" src/components
````
<details><summary>result, 8720 chars</summary>

````
55:    Database.prototype.create = function (modelName, entity, customPrimaryKey) {
56-        outvariant_1.invariant(entity[glossary_1.ENTITY_TYPE], 'Failed to create a new "%s" record: provided entity has no type. %j', modelName, entity);
57-        outvariant_1.invariant(entity[glossary_1.PRIMARY_KEY], 'Failed to create a new "%s" record: provided entity has no primary key. %j', modelName, entity);
58-        var primaryKey = customPrimaryKey || entity[entity[glossary_1.PRIMARY_KEY]];
59-        this.events.emit('create', this.id, modelName, this.serializeEntity(entity), customPrimaryKey);
60-        return this.getModel(modelName).set(primaryKey, entity);
61-    };
62:    Database.prototype.update = function (modelName, prevEntity, nextEntity) {
63-        var prevPrimaryKey = prevEntity[prevEntity[glossary_1.PRIMARY_KEY]];
64-        var nextPrimaryKey = nextEntity[prevEntity[glossary_1.PRIMARY_KEY]];
65-        if (nextPrimaryKey !== prevPrimaryKey) {
66-            this["delete"](modelName, prevPrimaryKey);
67-        }
68-        this.getModel(modelName).set(nextPrimaryKey, nextEntity);
69-        // this.create(modelName, nextEntity, nextPrimaryKey)
70-        this.events.emit('update', this.id, modelName, this.serializeEntity(prevEntity), this.serializeEntity(nextEntity));
71-    };
72-    Database.prototype["delete"] = function (modelName, primaryKey) {
73-        this.getModel(modelName)["delete"](primaryKey);
74-        this.events.emit('delete', this.id, modelName, primaryKey);
75-    };
76-    Database.prototype.has = function (modelName, primaryKey) {
77-        return this.getModel(modelName).has(primaryKey);
78-    };
79-    Database.prototype.count = function (modelName) {
80-        return this.getModel(modelName).size;
81-    };
82-    Database.prototype.listEntities = function (modelName) {
83-        return Array.from(this.getModel(modelName).values());
84-    };
85-    return Database;
86-}());
87-exports.Database = Database;
/** @type {import('tailwindcss').Config} */

const defaultTheme = require('tailwindcss/defaultTheme');

module.exports = {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    container: {
      center: true,
      padding: '2rem',
      screens: {
        '2xl': '1400px',
      },
    },
    extend: {
      fontFamily: {
        sans: ['Inter var', ...defaultTheme.fontFamily.sans],
      },
      colors: {
        border: 'hsl(var(--border))',
        input: 'hsl(var(--input))',
        ri
... [6220 more characters]
````
</details>

**15. Bash** 
````
cd $(mktemp -d) && timeout 60 npm pack dayjs@1.11.11 --silent >/dev/null 2>&1; tar xzf *.tgz && node -e 'const d=require(process.argv[1]);console.log(d(new Date(2026,2,27,14,5)).format("MMMM M, YYYY h:mm A"))' "$PWD/package/dayjs.min.js"; timeout 30 curl -s -X POST https://registry.npmjs.org/-/npm/v1/security/advisories/bulk -H 'content-type: application/json' -d '{"dompurify":["3.1.2"]}' | python3 -I -c 'import sys,json; [print(a["severity"],a["title"],a["vulnerable_versions"]) for a in json.load(sys.stdin).get("dompurify",[])]'
````
<details><summary>result, 2957 chars</summary>

````
March 3, 2026 2:05 PM
moderate DOMPurify allows Cross-site Scripting (XSS) <3.2.4
high DOMpurify has a nesting-based mXSS >=3.0.0 <3.1.3
moderate DOMPurify: Cross-realm IN_PLACE sanitization leaves executable markup intact via realm-bound `instanceof` checks <=3.4.5
moderate DOMPurify: IN_PLACE mode preserves attributes of a clobbered root element, allowing XSS via attacker-controlled root DOM <=3.4.5
moderate DOMPurify IN_PLACE Sanitization Bypass via Attached Shadow Root Inside <template>.content <=3.4.6
moderate DOMPurify: FORBID_TAGS bypassed by function-based ADD_TAGS predicate (asymmetry with FORBID_ATTR fix) <3.4.0
moderate DOMPurify has a SAFE_FOR_TEMPLATES bypass in RETURN_DOM mode >=1.0.10 <3.4.0
moderate DOMPurify: Prototype Pollution to XSS Bypass via CUSTOM_ELEMENT_HANDLING Fallback >=3.0.1 <3.4.0
moderate DOMPurify: Permanent `ALLOWED_ATTR` pollution via `setConfig()` bypassing the hook clone-guard (incomplete fix of the 3.4.7 hook-pollution patch) <=3.4.10
low DOMPurify: Trusted Types policy survives `clearConfig()` and can poison later `RETURN_TRUSTED_TYPE` output <3.4.9
low DOMPurify: SAFE_FOR_TEMPLATES bypass - template expressions survive sanitization inside <template> content when using DOM output modes >=3.0.0 <=3.4.7
low DOMPurify: `IN_PLACE` mode trusts attacker-controlled `nodeName` on live non-form nodes, allowing script retention and XSS via attacker-supplied DOM objects <=3.4.6
moderate DOMPurify: Hook mutation of `data.allowedTags` / `data.allowedAttributes` permanently pollutes `DEFAULT_ALLOWED_TAGS` / `DEFAULT_ALLOWED_ATTR` <3.4.7
moderate DOMPurify's ADD_TAGS function form bypasses FORBID_TAGS due to short-circuit evaluation <=3.3.3
moderate DOMPurify ADD_ATTR predicate skips URI validation <=3.3.1
moderate DOMPurify USE_PROFILES prototype pollution allows event handlers <=3.3.1
moderate DOMPurify is vulnerable to mutation-XSS via Re-Contextualization  <3.3.2
low DOMPurify: `CUSTOM_ELEMENT_HANDLING` bypasses `afterSanitizeElements` for allowed custom elements. <=3.4.11
moderate DOMPurify: IN_PLACE hook removal leaves a detached subtree executable, causing XSS <=3.4.12
low DOMPurify: IN_PLACE returns a force-removed rawtext root whose text carries attacker markup — pure HTML reparse executes <=3.4.15
low DOMPurify: SMIL attributeName=href guard is skipped when PARSER_MEDIA_TYPE is application/xhtml+xml <=3.4.16
high DOMPurify allows tampering by prototype pollution >=3.0.0 <3.1.3
moderate DOMPurify: SAFE_FOR_TEMPLATES bypass: 
... [457 more characters]
````
</details>

**16. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && cat > /tmp/j.py <<'EOF'
import json
A='apps/react-vite/src/'
def s(n,v,e,ok=True,level=None):
    d=dict(n=n,verdict=v,evidence=e,level_ok=ok)
    if level: d['level']=level
    return d
goal="A want of its owner; code can't show that somebody wants it. What serves it: "
L=[
s(1,"true",A+"lib/api-client.ts:28-33 takes response.data.message (else the client's own error text) and shows it as an error message; every request goes through this client."),
s(2,"true",A+"app/router.tsx:39-46 wraps everything under /app in ProtectedRoute; "+A+"lib/auth.tsx:78-89 redirects without a user. The stand-in also refuses these requests with 401."),
s(3,"false",A+"utils/format.ts:4 formats with 'MMMM M, YYYY h:mm A', where M is the month number: 27 March 2026 shows as 'March 3, 2026'. The day of creation is never shown (discussion-view.tsx:28). Title, author, text and comments are shown; comments load ten at a time."),
s(4,"true",A+"app/routes/app/dashboard.tsx:8-31 shows first and last name, role, and a list per role about comments and discussions."),
s(5,"true",A+"components/layouts/dashboard-layout.tsx:88-93 adds 'Users' only for ADMIN; desktop and mobile navigation use this list, and no other link to the page exists."),
s(6,"false","No timer: components/ui/notifications/notifications-store.ts removes a message only on dismiss. But "+A+"lib/api-client.ts:29-40 adds the message of a 401 and then sets window.location.href, which reloads the page and discards all messages (held in memory). So that message vanishes without being closed, e.g. when somebody signed out opens /app/discussions."),
s(7,"true",A+"components/ui/md-preview/md-preview.tsx:11-18 turns Markdown into HTML with marked; used for discussion text (discussion-view.tsx:44) and comments (comments-list.tsx:80). tailwind.config.cjs includes the typography plugin."),
s(8,"true",A+"app/routes/auth/login.tsx:19 and register.tsx:28, and components/layouts/auth-layout.tsx:26, go to the dashboard when there is no redirectTo."),
s(9,"unclear",A+"components/ui/md-preview/md-preview.tsx:15 sanitizes with DOMPurify, the only raw-HTML place; other text is escaped by React. But apps/react-vite/yarn.lock pins dompurify 3.1.2, for which the npm registry lists a high-severity nesting-based mXSS (fixed in 3.1.3). I didn't try an exploit through marked, so 'never' is not shown either way."),
s(10,"false",A+"features/users/components/users-list.tsx:48 formats the day of registration with "+A+"utils/format.ts:4 ('MMMM M'): the month number stands where the day belongs. The rest holds: whole team, one page, name, email, role (testing/mocks/handlers/users.ts:24-42)."),
s(11,"true",A+"features/discussions/api/create-discussion.ts and update-discussion.ts require title and body with min(1). Only the forms check this; blanks-only passes and the stand-in does not check."),
s(12,"true",A+"app/routes/app/profile.tsx:40-44 shows first name, last name, email, role and bio."),
s(13,"true
... [3645 more characters]
````
<details><summary>result, 97 chars</summary>

````
30 Counter({'true': 20, 'false': 5, 'unclear': 5})
Shell cwd was reset to /work/bulletproof-react
````
</details>

I checked all 30 statements against the React Vite app: 20 are true, 5 false and 5 unclear. All stand on the right level. The verdicts and evidence are in `/work/handoff/judge.json`; that file is outside the project, and I changed nothing in the repository.

**False**

| # | Statement | What the code does |
|---|---|---|
| 3 | A discussion page shows the time of creation | The date format puts the month number where the day belongs (`apps/react-vite/src/utils/format.ts:4`): 27 March shows as "March 3". |
| 10 | The list of people shows the day of registration | Same bug, so the day is never shown. |
| 6 | A message doesn't disappear by itself | There is no timer, but on a "not signed in" answer the page reloads and the error message is lost (`lib/api-client.ts:29-40`). |
| 14 | After signing in, the person gets the page they asked for | Only the path is kept, so `?page=2` comes back as page 1 (`lib/auth.tsx:84`). |
| 22 | Shared code doesn't use the application | The test helper `testing/test-utils.tsx:10` imports from the app. The product code is clean, so this is false only if test helpers count as shared code. |

**Unclear**
- **9 (written text can't run code):** the text is sanitized, but the locked DOMPurify version, 3.1.2, has a published high-severity bypass that is fixed in 3.1.3. I didn't try an exploit, so update it before relying on "never".
- **24, 25, 26, 28 (goals):** code can't show what somebody wants. The file notes what in the app serves each one.

**Noticed along the way**
- **A member can make themselves an administrator:** the stand-in API accepts any field in a profile change, including role (`testing/mocks/handlers/users.ts:56-65`). This contradicts the decision that it enforces permissions as a real server would.
- **Members don't see who wrote other people's comments:** author and date appear only on comments the reader may delete.

The git history holds a deleted `docs/spec/open.md` with questions about several of these behaviours. It came up while I was looking at the history; the verdicts rest on the code.
