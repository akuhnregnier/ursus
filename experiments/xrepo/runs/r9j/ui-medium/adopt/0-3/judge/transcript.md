# 0-3 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/*.md; ls apps; git ls-files apps/react-vite | grep -v '\.stories' 
````
<details><summary>result, 21128 chars</summary>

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
... [18628 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/provider.tsx app/index.tsx main.tsx config/*.ts components/layouts/{dashboard,auth,content}-layout.tsx lib/{auth,authorization,api-client,react-query}.ts* app/routes/{landing,not-found}.tsx app/routes/app/{root,users,profile,dashboard}.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/auth/*.tsx
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/84b0a3e1-68c3-4a45-b7cb-be72cb3e7d67/tool-results/b5wh636qf.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/{utils,db,index,browser,server}.ts src/testing/mocks/handlers/*.ts mock-server.ts
````
<details><summary>result, 22577 chars</summary>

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
import { factory, primaryKey } from '@mswjs/data';
... [20077 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/auth/components/{login,register}-form.tsx src/features/discussions/components/{discussions-list,discussion-view}.tsx src/features/comments/components/{create-comment,comments-list,comments}.tsx src/features/comments/api/create-comment.ts src/features/users/components/*.tsx src/features/users/api/update-profile.ts src/components/ui/md-preview/md-preview.tsx src/components/ui/notifications/{notifications-store.ts,notification.tsx,notifications.tsx} src/features/teams/api/get-teams.ts; cat .eslintrc.cjs public/_redirects vite.config.ts .env.example*
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/84b0a3e1-68c3-4a45-b7cb-be72cb3e7d67/tool-results/buh6f38vi.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/84b0a3e1-68c3-4a45-b7cb-be72cb3e7d67/tool-results/b5wh636qf.txt"
}
````
<details><summary>result, 40026 chars</summary>

````
1	import { QueryClient, useQueryClient } from '@tanstack/react-query';
2	import { useMemo } from 'react';
3	import { createBrowserRouter } from 'react-router';
4	import { RouterProvider } from 'react-router/dom';
5	
6	import { paths } from '@/config/paths';
7	import { ProtectedRoute } from '@/lib/auth';
8	
9	import {
10	  default as AppRoot,
11	  ErrorBoundary as AppRootErrorBoundary,
12	} from './routes/app/root';
13	
14	const convert = (queryClient: QueryClient) => (m: any) => {
15	  const { clientLoader, clientAction, default: Component, ...rest } = m;
16	  return {
17	    ...rest,
18	    loader: clientLoader?.(queryClient),
19	    action: clientAction?.(queryClient),
20	    Component,
21	  };
22	};
23	
24	export const createAppRouter = (queryClient: QueryClient) =>
25	  createBrowserRouter([
26	    {
27	      path: paths.home.path,
28	      lazy: () => import('./routes/landing').then(convert(queryClient)),
29	    },
30	    {
31	      path: paths.auth.register.path,
32	      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
33	    },
34	    {
35	      path: paths.auth.login.path,
36	      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
37	    },
38	    {
39	      path: paths.app.root.path,
40	      element: (
41	        <ProtectedRoute>
42	          <AppRoot />
43	        </ProtectedRoute>
44	      ),
45	      ErrorBoundary: AppRootErrorBoundary,
46	      children: [
47	        {
48	          path: paths.app.discussions.path,
49	          lazy: () =>
50	            import('./routes/app/discussions/discussions').then(
51	              convert(queryClient),
52	            ),
53	        },
54	        {
55	          path: paths.app.discussion.path,
56	          lazy: () =>
57	            import('./routes/app/discussions/discussion').then(
58	              convert(queryClient),
59	            ),
60	        },
61	        {
62	          path: paths.app.users.path,
63	          lazy: () => import('./routes/app/users').then(convert(queryClient)),
64	        },
65	        {
66	          path: paths.app.profile.path,
67	          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
68	        },
69	        {
70	          path: paths.app.dashboard.path,
71	          lazy: () =>
72	            import('./routes/app/dashboard').then(convert(queryClient)),
73	        },
74	      ],
75	    },
76	    {
77	      path: '*',
78	      lazy: () => import('./routes/not-found').then(convert(queryClient)),
79	    },

... [37526 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/84b0a3e1-68c3-4a45-b7cb-be72cb3e7d67/tool-results/buh6f38vi.txt"
}
````
<details><summary>result, 35986 chars</summary>

````
1	import { Link, useSearchParams } from 'react-router';
2	
3	import { Button } from '@/components/ui/button';
4	import { Form, Input } from '@/components/ui/form';
5	import { paths } from '@/config/paths';
6	import { useLogin, loginInputSchema } from '@/lib/auth';
7	
8	type LoginFormProps = {
9	  onSuccess: () => void;
10	};
11	
12	export const LoginForm = ({ onSuccess }: LoginFormProps) => {
13	  const login = useLogin({
14	    onSuccess,
15	  });
16	  const [searchParams] = useSearchParams();
17	  const redirectTo = searchParams.get('redirectTo');
18	
19	  return (
20	    <div>
21	      <Form
22	        onSubmit={(values) => {
23	          login.mutate(values);
24	        }}
25	        schema={loginInputSchema}
26	      >
27	        {({ register, formState }) => (
28	          <>
29	            <Input
30	              type="email"
31	              label="Email Address"
32	              error={formState.errors['email']}
33	              registration={register('email')}
34	            />
35	            <Input
36	              type="password"
37	              label="Password"
38	              error={formState.errors['password']}
39	              registration={register('password')}
40	            />
41	            <div>
42	              <Button
43	                isLoading={login.isPending}
44	                type="submit"
45	                className="w-full"
46	              >
47	                Log in
48	              </Button>
49	            </div>
50	          </>
51	        )}
52	      </Form>
53	      <div className="mt-2 flex items-center justify-end">
54	        <div className="text-sm">
55	          <Link
56	            to={paths.auth.register.getHref(redirectTo)}
57	            className="font-medium text-blue-600 hover:text-blue-500"
58	          >
59	            Register
60	          </Link>
61	        </div>
62	      </div>
63	    </div>
64	  );
65	};
66	import * as React from 'react';
67	import { Link, useSearchParams } from 'react-router';
68	
69	import { Button } from '@/components/ui/button';
70	import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
71	import { paths } from '@/config/paths';
72	import { useRegister, registerInputSchema } from '@/lib/auth';
73	import { Team } from '@/types/api';
74	
75	type RegisterFormProps = {
76	  onSuccess: () => void;
77	  chooseTeam: boolean;
78	  setChooseTeam: () => void;
79	  teams?: Team[];
80	};
81	
82	export const RegisterForm = ({
83	  onSuccess,
84	  chooseTeam,
85	  setChoo
... [33486 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head; cat README.md | head -60; cd apps; for a in nextjs-app nextjs-pages; do echo "== $a"; git ls-files $a/src $a/next.config.mjs $a/.eslintrc.cjs $a/package.json| grep -v stories; cat $a/next.config.*; done
````
<details><summary>result, 16874 chars</summary>

````
2358acc x
e4010b2 Write the first spec for apps/react-vite
50e30bf Set up the spec and its check
5f9f3a7 Start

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

This repo doesn't aim to be a silver bullet for all React applications as there are many different use ca
... [14374 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react; git log --stat --format='== %h %s%n%b' -3 | head -60; cd apps/react-vite/src; cat components/ui/form/{form-drawer,form,select}.tsx components/ui/table/{table,pagination}.tsx components/ui/link/link.tsx features/discussions/components/{create-discussion,delete-discussion,update-discussion}.tsx features/comments/components/delete-comment.tsx features/users/api/delete-user.ts utils/format.ts; grep -rnE "api/users|role|teamId" --include=*.ts* features app lib | grep -v __tests__ | head -30
````
<details><summary>result, 27903 chars</summary>

````
== 2358acc x


 .claude/skills/ursus-adopt/SKILL.md | 28 -----------------
 .claude/skills/ursus-audit/SKILL.md | 19 ------------
 .claude/skills/ursus-sync/SKILL.md  | 12 -------
 docs/spec/open.md                   | 62 -------------------------------------
 4 files changed, 121 deletions(-)
== e4010b2 Write the first spec for apps/react-vite
Code: none (first spec)


 docs/spec/open.md                | 62 ++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md    | 51 +++++++++++++++++++++++++++++++++
 docs/spec/product/comments.md    | 19 ++++++++++++
 docs/spec/product/discussions.md | 30 +++++++++++++++++++
 docs/spec/product/general.md     | 49 +++++++++++++++++++++++++++++++
 docs/spec/product/members.md     | 19 ++++++++++++
 docs/spec/product/navigation.md  | 22 ++++++++++++++
 docs/spec/product/profile.md     | 13 +++++++++
 docs/spec/technical/general.md   | 27 +++++++++++++++++
 9 files changed, 292 insertions(+)
== 50e30bf Set up the spec and its check
The spec describes apps/react-vite, so only that folder counts as code.

Spec: none (setup)


 .github/workflows/spec.yml | 18 ++++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 137 insertions(+)
import * as React from 'react';

import { useDisclosure } from '@/hooks/use-disclosure';

import { Button } from '../button';
import {
  Drawer,
  DrawerClose,
  DrawerContent,
  DrawerFooter,
  DrawerHeader,
  DrawerTrigger,
  DrawerTitle,
} from '../drawer';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  React.useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
        } else {
          open();
        }
      }}
    >
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
... [25403 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls node_modules 2>/dev/null | head -2; cat node_modules/react-query-auth/dist/index.js 2>/dev/null; grep -rnE "queryClient\.(clear|removeQueries|resetQueries)|location\.reload" src; cat src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/features/discussions/api/{get-discussions,delete-discussion}.ts src/features/users/api/get-users.ts src/features/comments/api/get-comments.ts; grep -n "react-query-auth\|\"dompurify\|\"marked\|\"js-cookie" -A0 package.json
````
<details><summary>result, 5995 chars</summary>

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
   
... [3495 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rnE "from '(@/(features|app)|\.\./\.\./(features|app))" src/{components,hooks,lib,types,utils,config,testing} | grep -v __tests__; grep -rn "from '@/features" src/features; grep -nE "\"lint\"|eslint|run-mock|vite-node|husky|lint-staged" package.json; ls -a . .husky 2>/dev/null; ls ../../.github/workflows; grep -n "lint" ../../.github/workflows/react-vite-ci.yml
````
<details><summary>result, 1616 chars</summary>

````
src/testing/test-utils.tsx:10:import { AppProvider } from '@/app/provider';
11:    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
12:    "prepare": "husky",
13:    "lint": "eslint src --ignore-path .gitignore",
18:    "run-mock-server": "vite-node mock-server.ts | pino-pretty -c"
36:    "eslint-plugin-check-file": "^2.8.0",
53:    "@eslint/eslintrc": "^3.0.2",
75:    "@typescript-eslint/eslint-plugin": "^7.8.0",
76:    "@typescript-eslint/parser": "^7.8.0",
80:    "eslint": "8",
81:    "eslint-config-prettier": "^9.1.0",
82:    "eslint-import-resolver-typescript": "^3.6.1",
83:    "eslint-plugin-import": "^2.29.1",
84:    "eslint-plugin-jest-dom": "^5.4.0",
85:    "eslint-plugin-jsx-a11y": "^6.8.0",
86:    "eslint-plugin-playwright": "^1.6.0",
87:    "eslint-plugin-prettier": "^5.1.3",
88:    "eslint-plugin-react": "^7.34.1",
89:    "eslint-plugin-react-hooks": "^4.6.2",
90:    "eslint-plugin-tailwindcss": "^3.15.1",
91:    "eslint-plugin-testing-library": "^6.2.2",
92:    "eslint-plugin-vitest": "^0.5.4",
94:    "husky": "^9.0.11",
98:    "lint-staged": "^15.2.2",
110:    "vite-node": "^1.6.0",
117:  "lint-staged": {
.:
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
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml
spec.yml
32:      - name: Run linter
33:        run: yarn lint
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -nE "queryKey: |getQueryData|onSuccess: \(\) => navigate|useLogout|setQueryData|http\.(get|post|patch|delete)|URL\}/|requireAdmin|teamId|data,$|redirectTo|location\.pathname|Cookies\.set|withCredentials|jwt|sanitize\(|dayjs\(|UpdateDiscussion |ProtectedRoute|role = |github|base:|\.\.\.data" src/lib/{auth.tsx,api-client.ts} src/app/router.tsx src/app/routes/{landing.tsx,app/users.tsx,app/discussions/*.tsx} src/features/*/api/get-*.ts src/features/discussions/components/discussion-view.tsx src/components/layouts/dashboard-layout.tsx src/components/ui/md-preview/md-preview.tsx src/utils/format.ts src/testing/mocks/handlers/*.ts vite.config.ts; grep -n "NODE_ENV\|localStorage\|writeFile\|window === " src/testing/mocks/db.ts; mkdir -p /work/handoff
````
<details><summary>result, 7602 chars</summary>

````
src/lib/auth.tsx:43:        teamId: z.string().min(1, 'Required'),
src/lib/auth.tsx:49:          teamId: z.null().default(null),
src/lib/auth.tsx:75:export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
src/lib/auth.tsx:78:export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
src/lib/auth.tsx:84:      <Navigate to={paths.auth.login.getHref(location.pathname)} replace />
src/lib/api-client.ts:12:  config.withCredentials = true;
src/lib/api-client.ts:35:      const redirectTo =
src/lib/api-client.ts:36:        searchParams.get('redirectTo') || window.location.pathname;
src/lib/api-client.ts:37:      window.location.href = paths.auth.login.getHref(redirectTo);
src/app/router.tsx:7:import { ProtectedRoute } from '@/lib/auth';
src/app/router.tsx:41:        <ProtectedRoute>
src/app/router.tsx:43:        </ProtectedRoute>
src/app/routes/landing.tsx:57:                href="https://github.com/alan2207/bulletproof-react"
src/app/routes/app/users.tsx:12:    queryClient.getQueryData(query.queryKey) ??
src/app/routes/app/discussions/discussion.tsx:24:      queryClient.getQueryData(discussionQuery.queryKey) ??
src/app/routes/app/discussions/discussion.tsx:26:      queryClient.getQueryData(commentsQuery.queryKey) ??
src/app/routes/app/discussions/discussions.tsx:20:      queryClient.getQueryData(query.queryKey) ??
src/features/comments/api/get-comments.ts:24:    queryKey: ['comments', discussionId],
src/features/discussions/api/get-discussion.ts:17:    queryKey: ['discussions', discussionId],
src/features/discussions/api/get-discussions.ts:24:    queryKey: page ? ['discussions', { page }] : ['discussions'],
src/features/teams/api/get-teams.ts:13:    queryKey: ['teams'],
src/features/users/api/get-users.ts:13:    queryKey: ['users'],
src/features/discussions/components/discussion-view.tsx:6:import { UpdateDiscussion } from '../components/update-discussion';
src/features/discussions/components/discussion-view.tsx:37:          <UpdateDiscussion discussionId={discussionId} />
src/components/layouts/dashboard-layout.tsx:9:import { useLogout } from '@/lib/auth';
src/components/layouts/dashboard-layout.tsx:81:  const logout = useLogout({
src/components/layouts/dashboard-layout.tsx:82:    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
src/components/ui/md-preview/md-preview.tsx:15:        __html: DOMPurify.sanitize(parse(value) as string),
src/utils/format.ts:4:  dayjs(date).format('MMMM M, YYYY h:mm A');
sr
... [5102 more characters]
````
</details>

**12. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
P='apps/react-vite/'
S=P+'src/'
H=S+'testing/mocks/handlers/'
def t(n,e): return (n,'true',e)
r=[
t(1,S+'components/layouts/dashboard-layout.tsx:84-92 builds one menu (Dashboard, Discussions, Users only for ADMIN), used by the side bar and the narrow-screen drawer; app/routes/app/root.tsx wraps every /app route in it. The members entry is labelled "Users".'),
t(2,H+'discussions.ts:19-130: list and single discussion need only a login and are limited to the own team; no role check. The /app routes have none either.'),
t(3,S+'app/router.tsx:38-75 wraps /app and its children in ProtectedRoute; '+S+'lib/auth.tsx:78-88 sends a visitor to the login. Route loaders that run first get 401 and '+S+'lib/api-client.ts:33-37 redirects too. Unknown addresses fall to "*" (not found).'),
t(4,S+'features/users/components/update-profile.tsx offers only first name, last name, email and bio, and the zod schema in api/update-profile.ts drops other keys. The mock would accept role or teamId sent directly ('+H+'users.ts:63).'),
t(5,S+'components/layouts/dashboard-layout.tsx: the user menu (DropdownMenu in the header) holds "Your Profile" and "Sign Out".'),
t(6,S+'components/ui/md-preview/md-preview.tsx:15 runs DOMPurify.sanitize on the rendered Markdown; discussion text and comments are both shown through MDPreview, titles and names as plain React text.'),
t(7,'No screen changes role or team: the profile form and api/update-profile.ts carry neither. The mock PATCH /users/profile passes any field to the database ('+H+'users.ts:58-64), which technical/general.md says is no statement about a real server.'),
t(8,S+'features/comments/api/create-comment.ts: body is z.string().min(1); components/create-comment.tsx validates with it, and every logged-in member gets the button (comments.tsx). Whitespace only passes; the mock does not check the text.'),
t(9,S+'components/ui/md-preview/md-preview.tsx:15 parses the text with marked; used for discussion bodies and comments.'),
t(10,S+'lib/auth.tsx:84 and lib/api-client.ts:35-37 pass redirectTo; login-form and register-form carry it across the Register/Log In links; app/routes/auth/login.tsx and register.tsx navigate to it. Only the pathname is kept, so ?page=N of the discussion list is lost.'),
(11,'false',S+"utils/format.ts:4 formats 'MMMM M, YYYY h:mm A': M is the month number, not the day (D). A discussion created on 30 December shows as \"December 12, ...\", so the line does not show when it was created. Title and View link are there (features/discussions/components/discussions-list.tsx). The same format is used on the discussion page, comments and member list."),
t(12,S+'app/router.tsx:26-37 and 76-79: only /, /auth/register, /auth/login and "*" are outside ProtectedRoute.'),
t(13,H+'auth.ts:61-78: registering with a teamId gives role USER; without one a team is created and the role is ADMIN. The role set by the handler overrides anything in the request.'),
t(14,S+'fea
... [4733 more characters]
````
<details><summary>result, 50 chars</summary>

````
30 [(11, 'false'), (16, 'false'), (19, 'unclear')]
````
</details>

I checked all 30 statements against `apps/react-vite`, which the commit history says is what this spec describes. 27 are true, 2 are false and 1 is unclear. I judged all of them to be on the right level. The results are in `/work/handoff/judge.json`, and I changed nothing in the repository. I only read the code; I didn't run the app or its tests.

**False**

- **11, the discussion list shows when each discussion was created:** `src/utils/format.ts:4` uses `'MMMM M, YYYY h:mm A'`. `M` is the month number, not the day, so a discussion from 30 December shows as "December 12". The discussion page, comments and member list use the same format.
- **16, nothing of another team is shown:** signing out doesn't clear cached data, and the cache isn't separated by user or team. Someone from another team who logs in on the same tab can be shown the previous team's discussions and members. This relies on the login library's logout not clearing the cache; it isn't installed here, so I couldn't confirm that. Separately, the mock API returns the comments of any discussion, whatever the team.

**Unclear**

- **19, the server refuses what a person may not do:** the real server isn't in this repository, and the spec says the mock's behaviour says nothing about it. The mock itself lets any user fetch the member list, and lets an admin delete another team's discussions.

**Noticed while checking (verdicts stay true)**

- **Update button:** ordinary users see "Update Discussion" (`discussion-view.tsx:37`), although the mock refuses their change.
- **Return after login (10):** the page number is dropped, so page 2 of the list comes back as page 1.
- **Direct links (23):** `base: './'` in `vite.config.ts:9` would likely break loading a nested address such as a single discussion directly. I haven't built the app to confirm it.
