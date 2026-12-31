# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline | head -20; ls; ls docs /work/ursus /work/ursus/template /work/ursus/template/*/ /work/ursus/template/docs/spec; ls .claude .github/workflows
````
<details><summary>result, 729 chars</summary>

````
On branch main
nothing to commit, working tree clean
05379c8 Start
AGENTS.md
LICENSE
README.md
apps
docs
package.json
/work/ursus:
template

/work/ursus/template:
ci
docs
skills

/work/ursus/template/ci/:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs/:
spec

/work/ursus/template/docs/spec:
README.md

/work/ursus/template/skills/:
ursus-adopt
ursus-audit
ursus-sync

docs:
additional-resources.md
api-layer.md
application-overview.md
assets
components-and-styling.md
deployment.md
error-handling.md
performance.md
project-standards.md
project-structure.md
security.md
state-management.md
testing.md
.claude:
skills

.github/workflows:
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; find . -type f
````
<details><summary>result, 10962 chars</summary>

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
... [8462 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files | grep -v '\.png$' | xargs wc -l | sort -rn | head -200; cat README.md package.json .env*
````
<details><summary>result, 11790 chars</summary>

````
 18958 total
 10778 yarn.lock
   284 public/mockServiceWorker.js
   222 src/testing/mocks/handlers/discussions.ts
   217 src/components/ui/form/form.tsx
   205 src/components/layouts/dashboard-layout.tsx
   203 src/components/ui/dropdown/dropdown.tsx
   188 src/components/ui/table/pagination.tsx
   177 src/components/ui/table/table.tsx
   165 src/testing/mocks/handlers/auth.ts
   153 .eslintrc.cjs
   145 src/app/routes/app/discussions/__tests__/discussion.test.tsx
   139 src/components/ui/drawer/drawer.tsx
   131 src/testing/mocks/handlers/comments.ts
   123 package.json
   120 src/components/ui/dialog/dialog.tsx
   119 src/features/auth/components/register-form.tsx
   110 src/testing/mocks/utils.ts
   108 src/components/ui/dropdown/dropdown.stories.tsx
   104 src/testing/mocks/handlers/users.ts
   101 src/testing/mocks/db.ts
    97 src/testing/test-utils.tsx
    96 src/app/routes/app/discussions/__tests__/discussions.test.tsx
    95 e2e/tests/smoke.spec.ts
    93 src/features/comments/components/comments-list.tsx
    92 src/features/discussions/components/discussions-list.tsx
    91 src/features/users/components/update-profile.tsx
    89 src/lib/auth.tsx
    88 src/index.css
    88 src/features/discussions/components/update-discussion.tsx
    88 src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
    88 src/app/routes/landing.tsx
    88 src/app/router.tsx
    87 src/components/ui/form/form.stories.tsx
    83 src/lib/__tests__/authorization.test.tsx
    82 src/lib/authorization.tsx
    76 tailwind.config.cjs
    76 src/testing/data-generators.ts
    76 src/features/comments/components/create-comment.tsx
    76 src/components/ui/button/button.tsx
    75 src/app/routes/app/discussions/discussion.tsx
    74 src/components/ui/form/__tests__/form.test.tsx
    73 src/features/discussions/components/create-discussion.tsx
    69 src/components/ui/form/form-drawer.tsx
    68 src/components/ui/dialog/__tests__/dialog.test.tsx
    66 src/components/ui/drawer/__tests__/drawer.test.tsx
    65 src/features/auth/components/login-form.tsx
    64 src/components/ui/drawer/drawer.stories.tsx
    63 src/components/ui/table/table.stories.tsx
    63 src/components/ui/notifications/notification.stories.tsx
    63 src/components/ui/dialog/dialog.stories.tsx
    61 src/features/users/components/users-list.tsx
    58 src/components/layouts/auth-layout.tsx
    57 src/hooks/__tests__/use-disclosure.test.ts
    56 playwright.config.ts
    56 generators/component/index
... [9290 more characters]
````
</details>

**5. Bash** 
````
cat src/app/{index,router,provider}.tsx src/app/routes/{landing,not-found}.tsx src/app/routes/app/*.tsx src/app/routes/app/discussions/{discussion,discussions}.tsx src/app/routes/auth/*.tsx src/config/*.ts src/main.tsx
````
<details><summary>result, 20241 chars</summary>

````
import { AppProvider } from './provider';
import { AppRouter } from './router';

export const App = () => {
  return (
    <AppProvider>
      <AppRouter />
    </AppProvider>
  );
};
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
  co
... [17741 more characters]
````
</details>

**6. Bash** 
````
cat src/lib/{auth,authorization}.tsx src/lib/{api-client,react-query}.ts src/types/api.ts src/utils/*.ts src/features/auth/components/*.tsx src/features/teams/api/*.ts src/features/users/{api,components}/*
````
<details><summary>result, 20321 chars</summary>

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
      <Navigate to={paths.auth.login.getHref(location.pathname)} replace />
    );
  }

  return children;
};
import * as React from 'react';

import { Comment, User } from '@/types/api';

import { useUser } from './auth';

export enum RO
... [17821 more characters]
````
</details>

**7. Bash** 
````
cat src/features/discussions/{api,components}/* src/features/comments/{api,components}/*
````
<details><summary>result, 24898 chars</summary>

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

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getDiscussionsQueryOptions } from './get-discussions';

export const deleteDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}) => {
  return api.delete(`/discussions/${discussionId}`);
};

type UseDeleteDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof deleteDiscussion>;
};

export const useDeleteDiscussion = ({
  mutationConfig,
}: UseDeleteDiscussionOptions = {}) => {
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
    mutationFn: deleteDiscussion,
  });
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${dis
... [22398 more characters]
````
</details>

**8. Bash** 
````
cd src/testing; cat mocks/*.ts mocks/handlers/*.ts data-generators.ts setup-tests.ts
````
<details><summary>result, 24210 chars</summary>

````
import { setupWorker } from 'msw/browser';

import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
import { factory, primaryKey } from '@mswjs/data';
import { nanoid } from 'nanoid';

const models = {
  user: {
    id: primaryKey(nanoid),
    firstName: String,
    lastName: String,
    email: String,
    password: String,
    teamId: String,
    role: String,
    bio: String,
    createdAt: Date.now,
  },
  team: {
    id: primaryKey(nanoid),
    name: String,
    description: String,
    createdAt: Date.now,
  },
  discussion: {
    id: primaryKey(nanoid),
    title: String,
    body: String,
    authorId: String,
    teamId: String,
    createdAt: Date.now,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
};

export const db = factory(models);

export type Model = keyof typeof models;

const dbFilePath = 'mocked-db.json';

export const loadDb = async () => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { readFile, writeFile } = await import('fs/promises');
    try {
      const data = await readFile(dbFilePath, 'utf8');
      return JSON.parse(data);
    } catch (error: any) {
      if (error?.code === 'ENOENT') {
        const emptyDB = {};
        await writeFile(dbFilePath, JSON.stringify(emptyDB, null, 2));
        return emptyDB;
      } else {
        console.error('Error loading mocked DB:', error);
        return null;
      }
    }
  }
  // If we are running in a browser environment
  return Object.assign(
    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
  );
};

export const storeDb = async (data: string) => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { writeFile } = await import('fs/promises');
    await writeFile(dbFilePath, data);
  } else {
    // If we are running in a browser environment
    window.localStorage.setItem('msw-db', data);
  }
};

export const persistDb = async (model: Model) => {
  if (process.env.NODE_ENV === 'test') return;
  const data = await loadDb();
  data[model] = db[model].getAll();
  await storeDb(JSON.stringify(data));
};

export const initializeDb = async () => {
  const database = await loadDb();
  Object.entries(db).forEach(([key, model]) => {
    const dataEntres = database[key];
    if (dataEntres) {
      dataEntres?.forEach((entry: Record<string, any>) => {
      
... [21710 more characters]
````
</details>

**9. Bash** 
````
cd src/components; cat layouts/*.tsx errors/main.tsx seo/head.tsx ui/table/{table,pagination}.tsx ui/md-preview/md-preview.tsx ui/notifications/{notification,notifications}.tsx ui/notifications/notifications-store.ts
````
<details><summary>result (error), 590 chars</summary>

````
Exit code 1
/bin/bash: line 1: cd: src/components: No such file or directory
cat: 'layouts/*.tsx': No such file or directory
cat: errors/main.tsx: No such file or directory
cat: seo/head.tsx: No such file or directory
cat: ui/table/table.tsx: No such file or directory
cat: ui/table/pagination.tsx: No such file or directory
cat: ui/md-preview/md-preview.tsx: No such file or directory
cat: ui/notifications/notification.tsx: No such file or directory
cat: ui/notifications/notifications.tsx: No such file or directory
cat: ui/notifications/notifications-store.ts: No such file or directory
````
</details>

**10. Bash** 
````
cat src/components/ui/form/{form,form-drawer,error,field-wrapper,select,switch,input}.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/components/ui/drawer/drawer.tsx src/components/ui/button/button.tsx src/components/ui/dropdown/dropdown.tsx src/hooks/use-disclosure.ts
````
<details><summary>result (error), 850 chars</summary>

````
Exit code 1
cat: src/components/ui/form/form.tsx: No such file or directory
cat: src/components/ui/form/form-drawer.tsx: No such file or directory
cat: src/components/ui/form/error.tsx: No such file or directory
cat: src/components/ui/form/field-wrapper.tsx: No such file or directory
cat: src/components/ui/form/select.tsx: No such file or directory
cat: src/components/ui/form/switch.tsx: No such file or directory
cat: src/components/ui/form/input.tsx: No such file or directory
cat: src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx: No such file or directory
cat: src/components/ui/drawer/drawer.tsx: No such file or directory
cat: src/components/ui/button/button.tsx: No such file or directory
cat: src/components/ui/dropdown/dropdown.tsx: No such file or directory
cat: src/hooks/use-disclosure.ts: No such file or directory
````
</details>

**11. Bash** 
````
cat e2e/tests/* playwright.config.ts mock-server.ts vite.config.ts index.html public/_redirects public/robots.txt .env.example-e2e src/app/routes/app/discussions/__tests__/* src/features/auth/components/__tests__/* src/lib/__tests__/*; cd /work/bulletproof-react; cat .github/workflows/react-vite-ci.yml docs/{application-overview,security,deployment,error-handling}.md README.md; git ls-files .claude
````
<details><summary>result, 14344 chars</summary>

````
cat: 'e2e/tests/*': No such file or directory
cat: playwright.config.ts: No such file or directory
cat: mock-server.ts: No such file or directory
cat: vite.config.ts: No such file or directory
cat: index.html: No such file or directory
cat: public/_redirects: No such file or directory
cat: public/robots.txt: No such file or directory
cat: .env.example-e2e: No such file or directory
cat: 'src/app/routes/app/discussions/__tests__/*': No such file or directory
cat: 'src/features/auth/components/__tests__/*': No such file or directory
cat: 'src/lib/__tests__/*': No such file or directory
name: React Vite CI
on:
  push:
    branches: ["*"]
    paths-ignore:
      - "README.md"
      - "docs/**"
  pull_request:
    branches: [master]
    paths-ignore:
      - "README.md"
      - "docs/**"
jobs:
  all-cli-checks:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: ./apps/react-vite
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: lts/*
      - name: Set environment variables
        run: mv .env.example .env
      - name: Install dependencies
        run: yarn install
      - name: Build application
        run: yarn build
      - name: Run tests
        run: yarn test
      - name: Run linter
        run: yarn lint
      - name: Check types
        run: yarn check-types
  e2e:
    timeout-minutes: 60
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: ./apps/react-vite
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: lts/*
      - name: Set environment variables
        run: mv .env.example-e2e .env
      - name: Install dependencies
        run: npm install -g yarn && yarn
      - name: Install Playwright Browsers
        run: yarn playwright install --with-deps
      - name: Run Playwright tests
        run: yarn test-e2e
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: playwright-report
          path: |
            playwright-report/
            mocked-db.json
          retention-days: 30
# 💻 Application Overview

The application is relatively simple. Users can create teams where other users can join, and they start discussions on different topics between each other.

A team is created during the registration if the user didn't choose to join an existing team and the user becomes the admin of it.

[Demo](https://bulletproof-r
... [11844 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components; cat layouts/*.tsx errors/main.tsx seo/head.tsx ui/table/{table,pagination}.tsx ui/md-preview/md-preview.tsx ui/notifications/{notification,notifications}.tsx ui/notifications/notifications-store.ts
````
<details><summary>result, 22804 chars</summary>

````
import * as React from 'react';
import { useEffect } from 'react';
import { useNavigate, useSearchParams } from 'react-router';

import logo from '@/assets/logo.svg';
import { Head } from '@/components/seo';
import { Link } from '@/components/ui/link';
import { paths } from '@/config/paths';
import { useUser } from '@/lib/auth';

type LayoutProps = {
  children: React.ReactNode;
  title: string;
};

export const AuthLayout = ({ children, title }: LayoutProps) => {
  const user = useUser();
  const [searchParams] = useSearchParams();
  const redirectTo = searchParams.get('redirectTo');

  const navigate = useNavigate();

  useEffect(() => {
    if (user.data) {
      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
        replace: true,
      });
    }
  }, [user.data, navigate, redirectTo]);

  return (
    <>
      <Head title={title} />
      <div className="flex min-h-screen flex-col justify-center bg-gray-50 py-12 sm:px-6 lg:px-8">
        <div className="sm:mx-auto sm:w-full sm:max-w-md">
          <div className="flex justify-center">
            <Link
              className="flex items-center text-white"
              to={paths.home.getHref()}
            >
              <img className="h-24 w-auto" src={logo} alt="Workflow" />
            </Link>
          </div>

          <h2 className="mt-3 text-center text-3xl font-extrabold text-gray-900">
            {title}
          </h2>
        </div>

        <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
          <div className="bg-white px-4 py-8 shadow sm:rounded-lg sm:px-10">
            {children}
          </div>
        </div>
      </div>
    </>
  );
};
import * as React from 'react';

import { Head } from '../seo';

type ContentLayoutProps = {
  children: React.ReactNode;
  title: string;
};

export const ContentLayout = ({ children, title }: ContentLayoutProps) => {
  return (
    <>
      <Head title={title} />
      <div className="py-6">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 md:px-8">
          <h1 className="text-2xl font-semibold text-gray-900">{title}</h1>
        </div>
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8">
          {children}
        </div>
      </div>
    </>
  );
};
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } f
... [20304 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,error,field-wrapper,select,input,textarea}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/drawer/drawer.tsx components/ui/link/link.tsx hooks/use-disclosure.ts
````
<details><summary>result, 18207 chars</summary>

````
import { zodResolver } from '@hookform/resolvers/zod';
import * as LabelPrimitive from '@radix-ui/react-label';
import { Slot } from '@radix-ui/react-slot';
import * as React from 'react';
import {
  Controller,
  ControllerProps,
  FieldPath,
  FieldValues,
  FormProvider,
  SubmitHandler,
  UseFormProps,
  UseFormReturn,
  useForm,
  useFormContext,
} from 'react-hook-form';
import { ZodType, z } from 'zod';

import { cn } from '@/utils/cn';

import { Label } from './label';

type FormFieldContextValue<
  TFieldValues extends FieldValues = FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
> = {
  name: TName;
};

const FormFieldContext = React.createContext<FormFieldContextValue>(
  {} as FormFieldContextValue,
);

const FormField = <
  TFieldValues extends FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
>({
  ...props
}: ControllerProps<TFieldValues, TName>) => {
  return (
    <FormFieldContext.Provider value={{ name: props.name }}>
      <Controller {...props} />
    </FormFieldContext.Provider>
  );
};

const useFormField = () => {
  const fieldContext = React.useContext(FormFieldContext);
  const itemContext = React.useContext(FormItemContext);
  const { getFieldState, formState } = useFormContext();

  const fieldState = getFieldState(fieldContext.name, formState);

  if (!fieldContext) {
    throw new Error('useFormField should be used within <FormField>');
  }

  const { id } = itemContext;

  return {
    id,
    name: fieldContext.name,
    formItemId: `${id}-form-item`,
    formDescriptionId: `${id}-form-item-description`,
    formMessageId: `${id}-form-item-message`,
    ...fieldState,
  };
};

type FormItemContextValue = {
  id: string;
};

const FormItemContext = React.createContext<FormItemContextValue>(
  {} as FormItemContextValue,
);

const FormItem = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const id = React.useId();

  return (
    <FormItemContext.Provider value={{ id }}>
      <div ref={ref} className={cn('space-y-2', className)} {...props} />
    </FormItemContext.Provider>
  );
});
FormItem.displayName = 'FormItem';

const FormLabel = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root>
>(({ className, ...props }, ref) => {
  const { error, formItemId } = useFormField();

  return (
    <Label
      ref={ref}
      className=
... [15707 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat e2e/tests/* playwright.config.ts mock-server.ts vite.config.ts index.html public/_redirects public/robots.txt .env.example-e2e src/app/routes/app/discussions/__tests__/* src/features/auth/components/__tests__/* src/lib/__tests__/*; ls -a . public
````
<details><summary>result, 19951 chars</summary>

````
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
import { test, expect } from '@playwright/test';

test('profile', async ({ page }) => {
  // update user:
  await page.goto('/app');
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Your Profile' }).click();
  await page.getByRole('button', { name: 'Update Profile' }).click();
  await page.getByLabel('Bio').click();
  await page.getByLabel('Bio').fill('My bio');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Profile Updated')
    .getByRole('button', { name: 'Close' })
    .click();
  await expect(page.getByText('My bio')).toBeVisible();
});
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
 
... [17451 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .eslintrc.cjs src/components/ui/button/button.tsx src/components/ui/form/switch.tsx .gitignore; cat ../../docs/{project-structure,state-management,api-layer,testing,components-and-styling,project-standards}.md; which lychee markdownlint-cli2; ls node_modules ../../node_modules 2>&1 | head
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (35.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6532f600-10e2-4d75-a25e-c70a22fb2e40/tool-results/by44thp0c.txt

Preview (first 2KB):
module.exports = {
  root: true,
  env: {
    node: true,
    es6: true,
  },
  parserOptions: { ecmaVersion: 'latest', sourceType: 'module' },
  ignorePatterns: [
    'node_modules/*',
    'public/mockServiceWorker.js',
    'generators/*',
  ],
  extends: ['eslint:recommended'],
  plugins: ['check-file'],
  overrides: [
    {
      files: ['**/*.ts', '**/*.tsx'],
      parser: '@typescript-eslint/parser',
      settings: {
        react: { version: 'detect' },
        'import/resolver': {
          typescript: {},
        },
      },
      env: {
        browser: true,
        node: true,
        es6: true,
      },
      extends: [
        'eslint:recommended',
        'plugin:import/errors',
        'plugin:import/warnings',
        'plugin:import/typescript',
        'plugin:@typescript-eslint/recommended',
        'plugin:react/recommended',
        'plugin:react-hooks/recommended',
        'plugin:jsx-a11y/recommended',
        'plugin:prettier/recommended',
        'plugin:testing-library/react',
        'plugin:jest-dom/recommended',
        'plugin:tailwindcss/recommended',
        'plugin:vitest/legacy-recommended',
      ],
      rules: {
        'import/no-restricted-paths': [
          'error',
          {
            zones: [
              // disables cross-feature imports:
              // eg. src/features/discussions should not import from src/features/comments, etc.
              {
                target: './src/features/auth',
                from: './src/features',
                except: ['./auth'],
              },
              {
                target: './src/features/comments',
                from: './src/features',
                except: ['./comments'],
              },
              {
                target: './src/features/discussions',
                from: './src/features',
                except: ['./discussions'],
              },
              {
                target: './src/features/teams',
                from: './src/features',
...
</persisted-output>
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/button/button.tsx; sed -n 60,153p .eslintrc.cjs; grep -n 'mocked\|e2e\|^\.env' .gitignore; command -v lychee markdownlint-cli2
````
<details><summary>result, 5245 chars</summary>

````
import { Slot } from '@radix-ui/react-slot';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

import { Spinner } from '../spinner';

const buttonVariants = cva(
  'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        default:
          'bg-primary text-primary-foreground shadow hover:bg-primary/90',
        destructive:
          'bg-destructive text-destructive-foreground shadow-sm hover:bg-destructive/90',
        outline:
          'border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground',
        secondary:
          'bg-secondary text-secondary-foreground shadow-sm hover:bg-secondary/80',
        ghost: 'hover:bg-accent hover:text-accent-foreground',
        link: 'text-primary underline-offset-4 hover:underline',
      },
      size: {
        default: 'h-9 px-4 py-2',
        sm: 'h-8 rounded-md px-3 text-xs',
        lg: 'h-10 rounded-md px-8',
        icon: 'size-9',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

export type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean;
    isLoading?: boolean;
    icon?: React.ReactNode;
  };

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  (
    {
      className,
      variant,
      size,
      asChild = false,
      children,
      isLoading,
      icon,
      ...props
    },
    ref,
  ) => {
    const Comp = asChild ? Slot : 'button';
    return (
      <Comp
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        {...props}
      >
        {isLoading && <Spinner size="sm" className="text-current" />}
        {!isLoading && icon && <span className="mr-2">{icon}</span>}
        <span className="mx-2">{children}</span>
      </Comp>
    );
  },
);
Button.displayName = 'Button';

export { Button, buttonVariants };
                except: ['./comments'],
              },
              {
                target: './src/features/discussions',
                from: './src/features',
                except: ['./discussions'],
              },
              {
                target: './src/f
... [2745 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/docs; cat project-structure.md; cat state-management.md api-layer.md components-and-styling.md | head -120
````
<details><summary>result, 13839 chars</summary>

````
# 🗄️ Project Structure

Most of the code lives in the `src` folder and looks something like this:

```sh
src
|
+-- app               # application layer containing:
|   |                 # this folder might differ based on the meta framework used
|   +-- routes        # application routes / can also be pages
|   +-- app.tsx       # main application component
|   +-- provider.tsx  # application provider that wraps the entire application with different global providers - this might also differ based on meta framework used
|   +-- router.tsx    # application router configuration
+-- assets            # assets folder can contain all the static files such as images, fonts, etc.
|
+-- components        # shared components used across the entire application
|
+-- config            # global configurations, exported env variables etc.
|
+-- features          # feature based modules
|
+-- hooks             # shared hooks used across the entire application
|
+-- lib               # reusable libraries preconfigured for the application
|
+-- stores            # global state stores
|
+-- testing           # test utilities and mocks
|
+-- types             # shared types used across the application
|
+-- utils             # shared utility functions
```

For easy scalability and maintenance, organize most of the code within the features folder. Each feature folder should contain code specific to that feature, keeping things neatly separated. This approach helps prevent mixing feature-related code with shared components, making it simpler to manage and maintain the codebase compared to having many files in a flat folder structure. By adopting this method, you can enhance collaboration, readability, and scalability in the application's architecture.

A feature could have the following structure:

```sh
src/features/awesome-feature
|
+-- api         # exported API request declarations and api hooks related to a specific feature
|
+-- assets      # assets folder can contain all the static files for a specific feature
|
+-- components  # components scoped to a specific feature
|
+-- hooks       # hooks scoped to a specific feature
|
+-- stores      # state stores for a specific feature
|
+-- types       # typescript types used within the feature
|
+-- utils       # utility functions for a specific feature
```

NOTE: You don't need all of these folders for every feature. Only include the ones that are necessary for the feature.

In some cases it might be more practical to keep 
... [11339 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react && git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && sed 's|      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"|      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md" # the spec describes this app; the others are variants of it|' ci/github-workflow.yml > .github/workflows/spec.yml && cat .github/workflows/spec.yml
python3 - <<'E'
p='AGENTS.md';s=open(p).read()
s=s.replace("## Project Overview","Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\nThe spec describes `apps/react-vite`; the other apps are variants of it and have none of their own.\n\n## Project Overview",1)
open(p,'w').write(s)
E
cd docs/spec
cat > product/general.md <<'E'
# The whole application

## Goals

As a developer of React applications I want to see a small but complete application built with good practices, so that I can take them over into my own.

## Rules

### The application itself needs an account

The start page, logging in, registering and the page for unknown addresses are open to everybody.
A visitor who opens any other page of the application without being signed in ends up at the log-in page.

### The start page leads in

"Get started" opens the dashboard for somebody who is signed in, and the log-in page for everybody else.

### The dashboard says who you are

It greets a person by first and last name, names their role and lists things that the role allows.

### An unknown address says so

It shows "404 - Not Found" with a link to the start page.

### A failed request is announced

A message titled "Error" gives the server's reason, or what went wrong if the server gave none.

### Saving and deleting are confirmed

Creating, changing or deleting something inside the application shows a message that says what was done.

### Messages stay until they are closed

No message disappears after a while.

### Forms open in a side panel

Creating and changing discussions, writing comments and changing the profile happen in a panel beside the page.
The panel closes once saving succeeded, and stays open if it was refused.
Closing it throws away what was typed.
A required field that is left empty is marked "Required", and nothing is sent.

### Deleting asks first

A discussion, comment or person is deleted only after a second confirming click.

### Written text can't run code

Nothing that one person writes can run as a program in another person's browser.

### Open pages don't follow other people

The application doesn't regularly ask for news while a page stays open.
Reloading shows what others have changed.
E
cat > product/accounts.md <<'E'
# Accounts

## Goals

As a visitor I want an account of my own, so that I can take part in my team.

## Rules

### What registering asks for

... [10012 more characters]
````
<details><summary>result (error), 915 chars</summary>

````
Exit code 1
# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.
name: Spec
on: pull_request
jobs:
  spec:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0 # the check looks at every commit of the pull request
      - uses: taiki-e/install-action@v2
        with:
          tool: lychee@0.25.0
      - run: npm install --global markdownlint-cli2@0.25.0
      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"
        env:
          CODE: "apps/react-vite :!*.md" # the spec describes this app; the others are variants of it
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react && python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
sub('docs/spec/product/accounts.md','An email address that already has an account is refused.','An email address that already has an account is refused if it is written exactly the same, capitals included.')
sub('docs/spec/product/accounts.md','A person whose password has at least five characters logs in with email address and password.','People log in with email address and password.\nThis works for a password of at least five characters and an address of the usual form (name@domain.tld) that no other account uses.')
sub('docs/spec/product/team.md','The server gives a person only the discussions and members of their own team.',"Asked for discussions or members, the server answers with those of the person's own team.")
sub('.github/workflows/spec.yml','# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.\n','')
E
git add ci .github/workflows/spec.yml docs/spec/README.md AGENTS.md && git commit -qm "Set up the spec check

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result, 1158 chars</summary>

````
🔍 1 Total (in 0s) 🔗 1 Unique ✅ 0 OK 🚫 0 Errors 👻 1 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
cd660bf Add the first spec for apps/react-vite
3296a3c Set up the spec check
 .github/workflows/spec.yml       | 16 +++++++++++
 AGENTS.md                        |  3 ++
 ci/check-spec.sh                 | 50 ++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml           | 15 ++++++++++
 ci/spec.markdownlint.json        |  1 +
 docs/spec/README.md              | 51 ++++++++++++++++++++++++++++++++++
 docs/spec/open.md                | 59 ++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md    | 41 ++++++++++++++++++++++++++++
 docs/spec/product/comments.md    | 26 ++++++++++++++++++
 docs/spec/product/discussions.md | 28 +++++++++++++++++++
 docs/spec/product/general.md     | 56 ++++++++++++++++++++++++++++++++++++++
 docs/spec/product/team.md        | 33 ++++++++++++++++++++++
 docs/spec/technical/general.md   | 41 ++++++++++++++++++++++++++++
 13 files changed, 420 insertions(+)
````
</details>

The first spec for `apps/react-vite` is committed on branch `spec` (not pushed): accounts, teams, discussions, comments, app-wide behaviour and technical choices, with setup in its own commit.
Not described: the other two apps, visual design and developer tooling; nothing in the app was run, and the spec check fails only because of `docs/spec/open.md`.
Of the sentences I tried to disprove, 3 of 20 were wrong (exact-match emails, who can log in, what the server returns per team); I corrected them.
Answer first: members can't see who wrote others' comments; anyone can make themself admin or reach other teams by direct request; 3–4 character passwords lock people out; dates show the month number as the day.
`open.md` has 6 more questions, including one to confirm the goals and reasons I partly guessed, and whether the stand-in server's behaviour is what the spec should promise.
Also seen, not asked: the stand-in's session token is forgeable and profile updates return the password hash; double clicks can submit twice; an emptied last page has no page links back.
