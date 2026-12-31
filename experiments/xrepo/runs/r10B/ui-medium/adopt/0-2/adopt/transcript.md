# 0-2 / adopt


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
git status && git log --oneline | head -20 && ls -a . apps/react-vite /work/ursus /work/ursus/template; ls -R /work/ursus/template; ls docs .github/workflows; cat /work/ursus/template/docs/spec/README.md /work/ursus/template/ci/*
````
<details><summary>result, 12025 chars</summary>

````
On branch main
nothing to commit, working tree clean
82ce588 Start
.:
.
..
.claude
.git
.github
.gitignore
.husky
AGENTS.md
LICENSE
README.md
apps
docs
package.json

/work/ursus:
.
..
template

/work/ursus/template:
.
..
ci
docs
skills

apps/react-vite:
.
..
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook
.vscode
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
tsconfig.json
vite-env.d.ts
vite.config.ts
yarn.lock
/work/ursus/template:
ci
docs
skills

/work/ursus/template/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
spec

/work/ursus/template/docs/spec:
README.md

/work/ursus/template/skills:
ursus-adopt
ursus-audit
ursus-sync

/work/ursus/template/skills/ursus-adopt:
SKILL.md

/work/ursus/template/skills/ursus-audit:
SKILL.md

/work/ursus/template/skills/ursus-sync:
SKILL.md
.github/workflows:
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml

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
4. Would changing it be expensive, or would some
... [9525 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files | grep -v -E '\.(png|svg|ico)$' | xargs wc -l | sort -n
````
<details><summary>result, 6914 chars</summary>

````
     0 .prettierignore
     0 public/_redirects
     1 .env.example
     1 generators/component/index.ts.hbs
     1 src/components/seo/index.ts
     1 src/components/ui/button/index.ts
     1 src/components/ui/dialog/confirmation-dialog/index.ts
     1 src/components/ui/drawer/index.ts
     1 src/components/ui/dropdown/index.ts
     1 src/components/ui/link/index.ts
     1 src/components/ui/md-preview/index.ts
     1 src/components/ui/spinner/index.ts
     1 src/components/ui/table/index.ts
     1 src/vite-env.d.ts
     1 vite-env.d.ts
     2 __mocks__/vitest-env.d.ts
     2 src/components/layouts/index.ts
     2 src/components/ui/dialog/index.ts
     2 src/components/ui/notifications/index.ts
     3 .env.example-e2e
     3 public/robots.txt
     4 src/utils/format.ts
     5 e2e/.eslintrc.cjs
     5 src/testing/mocks/browser.ts
     5 src/testing/mocks/server.ts
     6 .vscode/settings.json
     6 postcss.config.cjs
     6 src/utils/cn.ts
     7 .prettierrc
     7 src/components/ui/form/index.ts
     9 .vscode/extensions.json
     9 plopfile.cjs
    10 generators/component/component.tsx.hbs
    10 src/app/index.tsx
    10 src/testing/mocks/index.ts
    11 src/hooks/use-disclosure.ts
    14 src/components/ui/link/link.tsx
    15 .storybook/preview.tsx
    15 generators/component/component.stories.tsx.hbs
    16 src/app/routes/not-found.tsx
    16 src/components/seo/__tests__/head.test.tsx
    17 e2e/tests/profile.spec.ts
    17 src/app/routes/app/root.tsx
    17 src/components/ui/button/button.stories.tsx
    17 src/components/ui/form/error.tsx
    17 src/components/ui/md-preview/md-preview.stories.tsx
    17 src/components/ui/spinner/spinner.stories.tsx
    17 src/main.tsx
    18 index.html
    18 src/components/errors/main.tsx
    18 src/components/ui/link/link.stories.tsx
    18 src/features/comments/components/comments.tsx
    19 src/components/ui/md-preview/md-preview.tsx
    20 src/components/seo/head.tsx
    21 src/components/ui/notifications/notifications.tsx
    22 src/testing/mocks/handlers/teams.ts
    23 .storybook/main.ts
    23 src/testing/mocks/handlers/index.ts
    24 src/components/layouts/content-layout.tsx
    24 src/components/ui/form/label.tsx
    24 src/features/auth/components/__tests__/login-form.test.tsx
    26 src/lib/react-query.ts
    26 tsconfig.json
    27 src/components/ui/form/switch.tsx
    27 src/features/teams/api/get-teams.ts
    27 src/features/users/api/get-users.ts
    27 src/testing/setup-tests.ts
    28 src/app/route
... [4414 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat lib/{api-client,auth,authorization}.tsx lib/{api-client,react-query}.ts config/*.ts types/api.ts utils/format.ts app/{router,provider,index}.tsx app/routes/{landing,not-found}.tsx app/routes/auth/*.tsx app/routes/app/{root,dashboard,profile,users}.tsx app/routes/app/discussions/{discussion,discussions}.tsx components/layouts/{auth,dashboard,content}-layout.tsx 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

ex
... [7540 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat features/*/api/*.ts features/*/components/*.tsx
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/3d2367ae-5c73-48f8-8406-40e25c7f07f1/tool-results/b1k1pzl8a.txt

Preview (first 2KB):
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Comment } from '@/types/api';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const createCommentInputSchema = z.object({
  discussionId: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;

export const createComment = ({
  data,
}: {
  data: CreateCommentInput;
}): Promise<Comment> => {
  return api.post('/comments', data);
};

type UseCreateCommentOptions = {
  discussionId: string;
  mutationConfig?: MutationConfig<typeof createComment>;
};

export const useCreateComment = ({
  mutationConfig,
  discussionId,
}: UseCreateCommentOptions) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: createComment,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const deleteComment = ({ commentId }: { commentId: string }) => {
  return api.delete(`/comments/${commentId}`);
};

type UseDeleteCommentOptions = {
  discussionId: string;
  mutationConfig?: MutationConfig<typeof deleteComment>;
};

export const useDeleteComment = ({
  mutationConfig,
  discussionId,
}: UseDeleteCommentOptions) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/testing/mocks/{db,utils,index,browser}.ts src/testing/mocks/handlers/*.ts mock-server.ts
````
<details><summary>result, 22448 chars</summary>

````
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
        model.create(entry);
      });
    }
  });
};

export const resetDb = () => {
  window.localStorage.clear();
};
import Cookies fro
... [19948 more characters]
````
</details>

**7. Bash** 
````
cat src/main.tsx index.html vite.config.ts package.json README.md .env.example* playwright.config.ts e2e/tests/* src/testing/{data-generators.ts,test-utils.tsx,setup-tests.ts} src/app/routes/app/discussions/__tests__/*.tsx src/lib/__tests__/*; cat ../../.github/workflows/react-vite-ci.yml
````
<details><summary>result, 28349 chars</summary>

````
import * as React from 'react';
import { createRoot } from 'react-dom/client';

import './index.css';
import { App } from './app';
import { enableMocking } from './testing/mocks';

const root = document.getElementById('root');
if (!root) throw new Error('No root element found');

enableMocking().then(() => {
  createRoot(root).render(
    <React.StrictMode>
      <App />
    </React.StrictMode>,
  );
});
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <link rel="icon" href="/favicon.ico" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="theme-color" content="#000000" />
    <meta name="description" content="Bulletproof React Application" />
    <link rel="stylesheet" href="https://rsms.me/inter/inter.css" />

    <title>Bulletproof React</title>
  </head>
  <body>
    <noscript>You need to enable JavaScript to run this app.</noscript>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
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
    "@ngneat/falso": "^7.
... [25849 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components && cat ui/md-preview/md-preview.tsx ui/table/{table,pagination}.tsx ui/form/{form,form-drawer,field-wrapper,select,switch,input}.tsx ui/notifications/{notifications,notification}.tsx ui/notifications/notifications-store.ts ui/dialog/confirmation-dialog/confirmation-dialog.tsx errors/main.tsx seo/head.tsx ui/link/link.tsx
````
<details><summary>result, 26853 chars</summary>

````
import createDOMPurify from 'dompurify';
import { parse } from 'marked';

const DOMPurify = createDOMPurify(window);

export type MDPreviewProps = {
  value: string;
};

export const MDPreview = ({ value = '' }: MDPreviewProps) => {
  return (
    <div
      className="prose prose-slate w-full p-2"
      dangerouslySetInnerHTML={{
        __html: DOMPurify.sanitize(parse(value) as string),
      }}
    />
  );
};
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
TableRow.displayName = 'TableRow';

const TableHead = React.forwardRef<
  HTMLTableCellElement,
  React.ThHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <th
    ref={ref}
    className={cn(
      'h-10 px-2 text-left align-middle font-medium text-mu
... [24353 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react; cat README.md docs/{application-overview,security,error-handling,deployment,testing}.md .gitignore package.json; ls .husky .claude/skills; cat .husky/*; diff -r .claude/skills /work/ursus/template/skills
````
<details><summary>result, 17276 chars</summary>

````
<div align="center">
  <img src="docs/assets/logo.svg" width="100%" alt="Bulletproof React Logo" />
</div>

# Bulletproof React 🛡️ ⚛️

[![MIT License](https://img.shields.io/github/license/alan2207/bulletproof-react)](https://github.com/alan2207/bulletproof-react/blob/master/LICENSE)
[![Next.js App CI](https://github.com/alan2207/bulletproof-react/actions/workflows/nextjs-app-ci.yml/badge.svg)](https://github.com/alan2207/bulletproof-react/actions/workflows/nextjs-app-ci.yml)
[![Next.js Pages CI](https://github.com/alan2207/bulletproof-react/actions/workflows/nextjs-pages-ci.yml/badge.svg)](https://github.com/alan2207/bulletproof-react/actions/workflows/nextjs-pages-ci.yml)
[![React Vite CI](https://github.com/alan2207/bulletproof-react/actions/workflows/react-vite-ci.yml/badge.svg)](https://github.com/alan2207/bulletproof-react/actions/workflows/react-vite-ci.yml)

A simple, scalable, and powerful architecture for building production ready React applications.

## Introduction

React is an excellent tool for building front-end applications. It has a diverse ecosystem with hundreds of great libraries for literally anything you might need. However, being forced to make so many choices can be overwhelming. It is also very flexible, you can write React applications in any way you like, but that flexibility comes with a cost. Since there is no pre-defined architecture that developers can follow, it often leads to a messy, inconsistent, and over-complicated codebase.

This repo attempts to present a way of creating React applications using some of the best tools in the ecosystem with a good project structure that scales very well. Based on my experience working with a lot of different codebases, this architecture turns out to be the most effective.

The goal here is to serve as a collection of resources and best practices when developing React applications. It is supposed to showcase solving most of the real-world problems of an application in a practical way and help developers write better applications.

Feel free to explore the sample app codebase to get the most value out of the repo.

> 🤝 **Looking for help implementing these patterns at your company?** [Get in touch](mailto:alan2207@live.com)

## What makes a React application "bulletproof"?

This repo doesn't aim to be a silver bullet for all React applications as there are many different use cases, but it tries to provide a solid foundation for building applications based on the following principles:

- 
... [14776 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat lib/api-client.ts lib/react-query.ts config/*.ts types/api.ts utils/format.ts
````
<details><summary>result, 4822 chars</summary>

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
import * as z from 'zod';

const createEnv = () => {
  const EnvSchema = z.object({
    API_URL: z.string(),
    ENABLE_API_MOCKING: z
      .string()
      .refine((s) => s === 'true' || s === 'false')
      .transform((s) => s === 'true')
      .optional(),
    APP_URL: z.string().optional().default('http://localhost:3000'),
    APP_MOCK_API_PORT: z.string().optional().default('8080'),
  });

  const envVars = Object.entries(import.meta.env).reduce<
    Record<string, string>
  >((acc, curr) => {
    const [key, value] = curr;
    if (key.startsWith('VITE_APP_')) {
      acc[key.replace('VITE_APP_', '')] = value;
    }
    return acc;
  }, {});

  const parsedEnv = EnvSchema.safeParse(envVars);

  if (!parsedEnv.success)
... [2322 more characters]
````
</details>

**11. Bash** 
````
cat app/{router,provider}.tsx app/routes/landing.tsx app/routes/not-found.tsx app/routes/auth/*.tsx
````
<details><summary>result, 9932 chars</summary>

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
import { QueryClient,
... [7432 more characters]
````
</details>

**12. Bash** 
````
cat app/routes/app/{root,dashboard,profile,users}.tsx app/routes/app/discussions/discussion.tsx components/layouts/{dashboard,content}-layout.tsx
````
<details><summary>result, 13595 chars</summary>

````
import { Outlet } from 'react-router';

import { DashboardLayout } from '@/components/layouts';

export const ErrorBoundary = () => {
  return <div>Something went wrong!</div>;
};

const AppRoot = () => {
  return (
    <DashboardLayout>
      <Outlet />
    </DashboardLayout>
  );
};

export default AppRoot;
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
import { ContentLayout } from '@/components/layouts';
import { UpdateProfile } from '@/features/users/components/update-profile';
import { useUser } from '@/lib/auth';

type EntryProps = {
  label: string;
  value: string;
};
const Entry = ({ label, value }: EntryProps) => (
  <div className="py-4 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6 sm:py-5">
    <dt className="text-sm font-medium text-gray-500">{label}</dt>
    <dd className="mt-1 text-sm text-gray-900 sm:col-span-2 sm:mt-0">
      {value}
    </dd>
  </div>
);

const ProfileRoute = () => {
  const user = useUser();

  if (!user.data) return null;

  return (
    <ContentLayout title="Profile">
      <div className="overflow-hidden bg-white shadow sm:rounded-lg">
        <div className="px-4 py-5 sm:px-6">
          <div className="flex justify-between">
            <h3 className="text-lg font-medium leading-6 text-gray-900">
              User Information
            </h3>
            <UpdateProfile />
          </div>
          <p className="mt-1 max-w-2xl text-sm text-gray-500">
            Personal details of the user.
... [11095 more characters]
````
</details>

**13. Bash** 
````
cat features/{auth,comments}/components/*.tsx features/comments/api/get-comments.ts
````
<details><summary>result, 13031 chars</summary>

````
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Form, Input } from '@/components/ui/form';
import { paths } from '@/config/paths';
import { useLogin, loginInputSchema } from '@/lib/auth';

type LoginFormProps = {
  onSuccess: () => void;
};

export const LoginForm = ({ onSuccess }: LoginFormProps) => {
  const login = useLogin({
    onSuccess,
  });
  const [searchParams] = useSearchParams();
  const redirectTo = searchParams.get('redirectTo');

  return (
    <div>
      <Form
        onSubmit={(values) => {
          login.mutate(values);
        }}
        schema={loginInputSchema}
      >
        {({ register, formState }) => (
          <>
            <Input
              type="email"
              label="Email Address"
              error={formState.errors['email']}
              registration={register('email')}
            />
            <Input
              type="password"
              label="Password"
              error={formState.errors['password']}
              registration={register('password')}
            />
            <div>
              <Button
                isLoading={login.isPending}
                type="submit"
                className="w-full"
              >
                Log in
              </Button>
            </div>
          </>
        )}
      </Form>
      <div className="mt-2 flex items-center justify-end">
        <div className="text-sm">
          <Link
            to={paths.auth.register.getHref(redirectTo)}
            className="font-medium text-blue-600 hover:text-blue-500"
          >
            Register
          </Link>
        </div>
      </div>
    </div>
  );
};
import * as React from 'react';
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
import { paths } from '@/config/paths';
import { useRegister, registerInputSchema } from '@/lib/auth';
import { Team } from '@/types/api';

type RegisterFormProps = {
  onSuccess: () => void;
  chooseTeam: boolean;
  setChooseTeam: () => void;
  teams?: Team[];
};

export const RegisterForm = ({
  onSuccess,
  chooseTeam,
  setChooseTeam,
  teams,
}: RegisterFormProps) => {
  const registering = useRegister({ onSuccess });
  const [searchParams] = useSearchParams();
  const redirectTo = searchParams.get('redirectTo');

  return (
    <div>
      <Form
        onSubmit={(va
... [10531 more characters]
````
</details>

**14. Bash** 
````
cat features/{discussions,users}/components/*.tsx features/{discussions,users,teams}/api/*.ts
````
<details><summary>result, 23085 chars</summary>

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
... [20585 more characters]
````
</details>

**15. Bash** 
````
cat components/ui/button/button.tsx hooks/use-disclosure.ts components/ui/form/{textarea,error}.tsx components/ui/drawer/drawer.tsx | head -250; cat ../generators/component/index.cjs ../public/_redirects; ls ../public ../node_modules 2>/dev/null | head; grep -rn "netlify" ../../.. --include=*.toml --include=_redirects -l 2>/dev/null; which lychee markdownlint-cli2
````
<details><summary>result, 9470 chars</summary>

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
import * as React from 'react';

export const useDisclosure = (initial = false) => {
  const [isOpen, setIsOpen] = React.useState(initial);

  const open = React.useCallback(() => setIsOpen(true), []);
  const close = React.useCallback(() => setIsOpen(false), []);
  const to
... [6970 more characters]
````
</details>

Still adopting: I've read the React Vite app's code and its mock server, and I'm now checking a few helpers before writing the spec.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && sed -n 20,110p .eslintrc.cjs; grep -rnE "jwt|js-cookie|localStorage|@/testing" src --include=*.ts* | grep -v -E "^src/testing|__tests__"; cat ../../docs/project-structure.md | sed -n 40,200p; cat ../../docs/api-layer.md ../../docs/state-management.md | head -60
````
<details><summary>result, 11511 chars</summary>

````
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
                except: ['./teams'],
              },
              {
                target: './src/features/users',
                from: './src/features',
                except: ['./users'],
              },
              // enforce unidirectional codebase:

              // e.g. src/app can import from src/features but not the other way around
              {
                target: './src/features',
                from: './src/app',
              },

              // e.g src/features and src/app can import from these shared modules but not the other way around
              {
                target: [
                  './src/components',
                  './src/hooks',
                  './src/lib',
                  './src/types',
                  './src/utils',
                ],
                from: ['./src/features', './src/app'],
              },
            ],
          },
        ],
        'impor
... [9011 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react && git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && sed 's|      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"|&\n        env:\n          CODE: "apps/react-vite :!*.md" # the other apps are variants of this one and have no spec|' ci/github-workflow.yml | sed '1d' > .github/workflows/spec.yml && printf '\n## Spec\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\nThe spec describes `apps/react-vite`; the other apps are variants of it.\n' >> AGENTS.md && cat .github/workflows/spec.yml

cd docs/spec
cat > product/general.md <<'EOF'
# The whole product

## Goals

- As a React developer I want to see a working application built with good practice, so that I can apply it to my own.
- As a team I want one place to discuss topics, so that everybody in the team can follow and answer.

## Rules

### There are two roles

Whoever creates a team is its admin, and whoever joins a team is a user of it.

### The app is for signed-in people

A visitor who is not signed in and opens a page inside the app is sent to the sign-in page.
When the server answers that somebody is not signed in, the app goes to the sign-in page too.
The start page is open to everybody, and its "Get started" button leads to the dashboard or, without a sign-in, to the sign-in page.
An unknown address shows a "not found" page with a link to the start page.

### The dashboard greets and explains

It shows the person's name and role and lists what that role can do.

### Deleting asks first and is final

Deleting a discussion, a comment or a user happens only after a second, confirming click.
The app offers no way to bring it back.

### The app says what happened

Creating, changing or deleting something is confirmed by a message.
A request that fails shows an error message with the reason the server gives.
A message stays until it is closed.

### Formatted text can't run code

Discussion texts and comments are written in Markdown and shown formatted.
Whatever in them could run code is removed before it is shown.

### There are no live updates

The app doesn't watch for what others change while a page is open.

### The demo keeps its data in the browser

With the built-in stand-in server running in the browser, everything entered stays in that browser.
Nobody else sees it, and it is still there after a reload.
EOF
cat > product/accounts.md <<'EOF'
# Accounts and teams

## Goals

- As a newcomer I want to start a team or join one, so that I can take part in its discussions.

## Rules

### Registering needs a name, an email address, a password and a team

The person either names a new team or switches to "Join Existing Team" and picks one.
An email address that already has an account, written the same way, is refused.
After registering, the person is signed
... [7914 more characters]
````
<details><summary>result (error), 760 chars</summary>

````
Exit code 1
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
          CODE: "apps/react-vite :!*.md" # the other apps are variants of this one and have no spec
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/fix.py <<'EOF'
def sub(f, old, new):
    p = 'docs/spec/' + f
    s = open(p).read()
    assert old in s, (f, old)
    open(p, 'w').write(s.replace(old, new))
g = 'product/general.md'
sub(g, 'Creating, changing or deleting something is confirmed by a message.', 'Every change made inside the app is confirmed by a message.')
sub(g, 'A request that fails shows an error message with the reason the server gives.', 'A request that fails shows an error message with the reason, unless it fails for a missing sign-in and the app moves to the sign-in page.')
sub(g, 'A message stays until it is closed.', 'A message stays until it is closed or the page is loaded anew.')
sub(g, 'everything entered stays in that browser.\nNobody else sees it, and it is still there after a reload.', 'everything entered stays in that browser and nobody else sees it.\nUsed in one tab, it is still there after a reload.')
sub('product/accounts.md', 'After registering, the person is signed in.', 'A successful registration signs the person in.')
sub('product/discussions.md', 'title and creation time, oldest first, ten to a page.', 'title and creation time, ten to a page.')
s = open('docs/spec/open.md').read()
a = s.index('## product/people: the server sends out'); b = s.index('## product/accounts, "Signing out')
s = s[:a] + s[b:]
a = s.index('## product/comments: users don\'t see')
s = s[:a] + '''## product/accounts: some letters and signs lock people out

With the stand-in in the browser, a name or profile text with characters such as "Ł", Chinese letters or emoji makes signing in fail.
At registration the account is still created.
Fault: "Names and profile texts can use any characters."
Accepted: "Names and profile texts are limited to Western European characters."

''' + s[a:]
open('docs/spec/open.md', 'w').write(s)
EOF
python3 -I /tmp/fix.py && grep -c '^## ' docs/spec/open.md && CODE="apps/react-vite :!*.md" sh ci/check-spec.sh main; grep -rn "@/features\|@/app" apps/react-vite/src/{components,hooks,lib,types,utils} apps/react-vite/src/features | grep -v __tests__
git config core.hooksPath; git add ci .github/workflows/spec.yml docs/spec/README.md AGENTS.md && git commit -qm "Set up the spec: how it works, its check and the CI job

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result (error), 1417 chars</summary>

````
Exit code 1
11
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
3f403c4 Write the first spec for the React Vite app
 docs/spec/open.md                | 68 ++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md    | 33 +++++++++++++++++++
 docs/spec/product/comments.md    | 25 +++++++++++++++
 docs/spec/product/discussions.md | 26 +++++++++++++++
 docs/spec/product/general.md     | 48 ++++++++++++++++++++++++++++
 docs/spec/product/people.md      | 29 +++++++++++++++++
 docs/spec/technical/general.md   | 28 +++++++++++++++++
 7 files changed, 257 insertions(+)
e2afbba Set up the spec: how it works, its check and the CI job
 .github/workflows/spec.yml | 16 +++++++++++++++
 AGENTS.md                  |  5 +++++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 138 insertions(+)
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The first spec for `apps/react-vite` is committed on branch `spec` (not pushed), with its check and CI job in a separate setup commit; `ci/check-spec.sh` fails only because of the open questions.
**Described:** accounts and teams, discussions, comments, users and profiles, general behaviour and the technical choices. **Not:** looks and layout, developer tooling (Storybook, generators), the other two apps.
**Check:** 6 of the sentences I checked (more than 20) were wrong or unprovable; I narrowed or removed them. Nothing was run, so library behaviour is from my knowledge of it.
**Answer first in `docs/spec/open.md`:** users can make themselves admin by request, and deleting discussions and reading or writing comments aren't limited to the team.
It has 7 more likely faults (e.g. dates show the month as the day), plus one question to confirm the goals and reasons I guessed.
**Other faults seen:** password hashes are sent back after profile edits and user removal; "Next" jumps to the last page; a double click can create two discussions.
Also: removed users leave an empty "by", and deleting the only entry on page 2 leaves no page links.
**Unsure:** whether changing a discussion moves it in the list (so no order is promised), and whether a crafted `redirectTo` can send people to another site.
