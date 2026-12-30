# 0-2 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cd apps/react-vite; find src mock-server* server* -type f 2>/dev/null | grep -v node_modules; ls; ls /work/handoff
````
<details><summary>result, 11096 chars</summary>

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
... [8596 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/docs/spec; for f in product/*.md technical/*.md; do echo "=== $f"; cat $f; done; test -e open.md && cat open.md
````
<details><summary>result (error), 7620 chars</summary>

````
Exit code 1
=== product/accounts.md
# Registration and sign-in

## Goals

- As a visitor I want to create an account and either start a team or join one, so that I can take part at once.

## Rules

### Registration creates a new team or joins an existing one

A person gives first name, last name, email address and password, all of them required.
They either name a new team and become its admin, or pick an existing team and become a member of it.

### Anybody can join any team

The names of all teams are offered to every visitor.
Joining needs no invitation and no approval.

### An email address registers only once

A second registration with the same address is refused.

### Sign-in uses email address and password

A wrong address and a wrong password give the same error, so it doesn't tell which of them was wrong.

### After signing in the user is where they wanted to go

After registration or sign-in the user lands on the page that sent them there, otherwise on the dashboard.
Somebody who is signed in and opens the sign-in or registration page is sent on in the same way.

### The user stays signed in until they sign out

Reloading the page keeps the user signed in.
If the server no longer accepts the sign-in, the user is sent to the sign-in page.
Signing out leads to the sign-in page, which remembers the page the user was on.

### There is no way to change or recover a password
=== product/comments.md
# Comments

## Goals

- As a member of a team I want to answer in a discussion, so that my view is heard.

## Rules

### Everybody in the team can comment

A comment has a text, which is required.

### Comments appear oldest first, ten at a time

A button loads the next ten.

### A comment can be deleted by its author and by an admin

Nobody else is offered to delete it.

### Comments can't be changed
=== product/discussions.md
# Discussions

## Goals

- As an admin I want to open topics for my team, so that the team has something to discuss and it stays in order.

## Rules

### Only admins create, change and delete discussions

The server refuses these actions from members.
Creating and deleting are offered to admins only, on the list of discussions.
A discussion is changed on its own page.

### A discussion has a title and a text, both required

### The list shows the team's discussions, ten per page

They stand in the order in which they were created, the oldest first, each with title and date.
The page is part of the address, so it can be linked and rel
... [5120 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/provider.tsx app/index.tsx app/routes/app/*.tsx app/routes/app/discussions/discussion*.tsx app/routes/auth/*.tsx app/routes/landing.tsx app/routes/not-found.tsx
````
<details><summary>result, 17783 chars</summary>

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
... [15283 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/auth.tsx lib/api-client.ts lib/authorization.tsx lib/react-query.ts config/paths.ts config/env.ts components/layouts/*.tsx components/errors/main.tsx main.tsx
````
<details><summary>result, 17780 chars</summary>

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
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotifications } from '@/components/ui/notifications';
im
... [15280 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/*/components/[!_]*.tsx
````
<details><summary>result, 26349 chars</summary>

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
... [23849 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/*/api/*.ts
````
<details><summary>result, 11958 chars</summary>

````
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
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteComment,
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
  page
... [9458 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cd src/testing; cat mocks/handlers/*.ts mocks/utils.ts mocks/db.ts mocks/index.ts mocks/browser.ts mocks/server.ts setup-tests.ts; cd ../..; cat mock-server.ts package.json .env* vite.config.ts playwright.config.ts; ls -a . e2e e2e/*; cat .eslintrc.cjs
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/66874ef9-5c36-40ec-92f8-7434f77be4de/tool-results/bwd4ecm85.txt

Preview (start and end):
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
[… 32KB omitted …]
        'import/order': [
          'error',
          {
            groups: [
              'builtin',
              'external',
              'internal',
              'parent',
              'sibling',
              'index',
              'object',
            ],
            'newlines-between': 'always',
            alphabetize: { order: 'asc', caseInsensitive: true },
          },
        ],
        'import/default': 'off',
        'import/no-named-as-default-member': 'off',
        'import/no-named-as-default': 'off',
        'react/react-in-jsx-scope': 'off',
        'jsx-a11y/anchor-is-valid': 'off',
        '@typescript-eslint/no-unused-vars': ['error'],
        '@typescript-eslint/explicit-function-return-type': ['off'],
        '@typescript-eslint/explicit-module-boundary-types': ['off'],
        '@typescript-eslint/no-empty-function': ['off'],
        '@typescript-eslint/no-explicit-any': ['off'],
        'prettier/prettier': ['error', {}, { usePrettierrc: true }],
        'check-file/filename-naming-convention': [
          'error',
          {
            '**/*.{ts,tsx}': 'KEBAB_CASE',
          },
          {
            ignoreMiddleExtensions: true,
          },
        ],
      },
    },
    {
      plugins: ['check-file'],
      files: ['src/**/!(__tests__)/*'],
      rules: {
        'check-file/folder-naming-convention': [
          'error',
          {
            '**/*': 'KEBAB_CASE',
          },
        ],
      },
    },
  ],
};
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/66874ef9-5c36-40ec-92f8-7434f77be4de/tool-results/bwd4ecm85.txt"
}
````
<details><summary>result, 40452 chars</summary>

````
1	import Cookies from 'js-cookie';
2	import { HttpResponse, http } from 'msw';
3	
4	import { env } from '@/config/env';
5	
6	import { db, persistDb } from '../db';
7	import {
8	  authenticate,
9	  hash,
10	  requireAuth,
11	  AUTH_COOKIE,
12	  networkDelay,
13	} from '../utils';
14	
15	type RegisterBody = {
16	  firstName: string;
17	  lastName: string;
18	  email: string;
19	  password: string;
20	  teamId?: string;
21	  teamName?: string;
22	};
23	
24	type LoginBody = {
25	  email: string;
26	  password: string;
27	};
28	
29	export const authHandlers = [
30	  http.post(`${env.API_URL}/auth/register`, async ({ request }) => {
31	    await networkDelay();
32	    try {
33	      const userObject = (await request.json()) as RegisterBody;
34	
35	      const existingUser = db.user.findFirst({
36	        where: {
37	          email: {
38	            equals: userObject.email,
39	          },
40	        },
41	      });
42	
43	      if (existingUser) {
44	        return HttpResponse.json(
45	          { message: 'The user already exists' },
46	          { status: 400 },
47	        );
48	      }
49	
50	      let teamId;
51	      let role;
52	
53	      if (!userObject.teamId) {
54	        const team = db.team.create({
55	          name: userObject.teamName ?? `${userObject.firstName} Team`,
56	        });
57	        await persistDb('team');
58	        teamId = team.id;
59	        role = 'ADMIN';
60	      } else {
61	        const existingTeam = db.team.findFirst({
62	          where: {
63	            id: {
64	              equals: userObject.teamId,
65	            },
66	          },
67	        });
68	
69	        if (!existingTeam) {
70	          return HttpResponse.json(
71	            {
72	              message: 'The team you are trying to join does not exist!',
73	            },
74	            { status: 400 },
75	          );
76	        }
77	        teamId = userObject.teamId;
78	        role = 'USER';
79	      }
80	
81	      db.user.create({
82	        ...userObject,
83	        role,
84	        password: hash(userObject.password),
85	        teamId,
86	      });
87	
88	      await persistDb('user');
89	
90	      const result = authenticate({
91	        email: userObject.email,
92	        password: userObject.password,
93	      });
94	
95	      // todo: remove once tests in Github Actions are fixed
96	      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });
97	
98	      return HttpResponse.json(result, {
99	        headers: {
100	          // with a real API serv
... [37952 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/table/pagination.tsx components/ui/table/table.tsx components/ui/notifications/notifications*.ts* components/ui/link/link.tsx components/ui/form/form-drawer.tsx
````
<details><summary>result, 12258 chars</summary>

````
import {
  ChevronLeftIcon,
  ChevronRightIcon,
  DotsHorizontalIcon,
} from '@radix-ui/react-icons';
import * as React from 'react';

import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/utils/cn';

import { Link } from '../link';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    className={cn('mx-auto flex w-full justify-center', className)}
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    className={cn('flex flex-row items-center gap-1', className)}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
  <li ref={ref} className={cn('', className)} {...props} />
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  children,
  href,
  ...props
}: PaginationLinkProps) => (
  <Link
    to={href as string}
    aria-current={isActive ? 'page' : undefined}
    className={cn(
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  >
    {children}
  </Link>
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    className={cn('gap-1 pl-2.5', className)}
    {...props}
  >
    <ChevronLeftIcon className="size-4" />
    <span>Previous</span>
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to next page"
    size="default"
    className={cn('gap-1 pr-2.5', className)}
    {...props}
  >
    <span>Next</span>
    <ChevronRightIcon className="size-4" />
  </PaginationLink>
);
PaginationNext.displayName = 'PaginationNext';

const PaginationEllipsis = ({
  className,
  ...props
}: React.ComponentProps<'span'>) => (
  <span
    
... [9758 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls node_modules/react-query-auth/dist 2>/dev/null; cat node_modules/react-query-auth/dist/index.js node_modules/react-query-auth/dist/*.mjs 2>/dev/null | head -80; cd src; grep -rnE "queryClient\.(clear|removeQueries|resetQueries)|\.clear\(\)" . ; cat components/ui/md-preview/md-preview.tsx components/ui/form/form.tsx; cat testing/test-utils.tsx; grep -rn "mocks/server\|setup-tests" . ; cat ../e2e/tests/*.ts
````
<details><summary>result, 13675 chars</summary>

````
./testing/mocks/db.ts:100:  window.localStorage.clear();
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
    <Form
... [11175 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/node_modules/react-query-auth 2>/dev/null && { ls -R . | head; cat dist/*.js src/*.tsx 2>/dev/null | head -90; } || find /work/bulletproof-react -type d -name react-query-auth
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I'm still checking the statements. Next is whether sign-out clears cached team data, which needs the auth library's source (statement 7).


**12. Bash** 
````
cd /work/bulletproof-react; ls -d node_modules apps/react-vite/node_modules 2>&1; find / -type d \( -name react-query-auth -o -name react-query-core -o -name query-core \) -not -path /proc 2>/dev/null | head; grep -n -A8 "react-query-auth@" apps/react-vite/yarn.lock
````
<details><summary>result, 1070 chars</summary>

````
ls: cannot access 'node_modules': No such file or directory
ls: cannot access 'apps/react-vite/node_modules': No such file or directory
/root/.bun/install/cache/@tanstack/query-core
/usr/local/share/.cache/yarn/v6/npm-react-query-auth-2.4.3-63d0faf866a5844b18c89257f9c17121ac3b682c-integrity/node_modules/react-query-auth
/usr/local/share/.cache/yarn/v6/npm-@tanstack-query-core-5.32.1-742b0293bcefd91b2a4d6bd7543e710ab666ac94-integrity/node_modules/@tanstack/query-core
8741:react-query-auth@^2.4.3:
8742-  version "2.4.3"
8743-  resolved "https://registry.yarnpkg.com/react-query-auth/-/react-query-auth-2.4.3.tgz#63d0faf866a5844b18c89257f9c17121ac3b682c"
8744-  integrity sha512-sSDX4OZSyBTvTOItiWEH/SsTfKg7AEAc7qOL1qsxx+vIx5s82VeUyj4W1vNlHY9nFeU1accm1hRW1FVF2TzaiA==
8745-
8746-react-refresh@^0.14.0:
8747-  version "0.14.2"
8748-  resolved "https://registry.yarnpkg.com/react-refresh/-/react-refresh-0.14.2.tgz#3833da01ce32da470f1f936b9d477da5c7028bf9"
8749-  integrity sha512-jCvmsr+1IUSMUyzOkRcvnVbX3ZYC6g9TDrDbFuFmRDq7PD4yaGbLKNQL6k2jnArV8hjYxh7hVhAZB6s9HDGpZA==
````
</details>

**13. Bash** 
````
cd /usr/local/share/.cache/yarn/v6/npm-react-query-auth-2.4.3-*/node_modules/react-query-auth; ls . dist; cat dist/*.mjs dist/index.js 2>/dev/null | head -120
````
<details><summary>result, 4090 chars</summary>

````
.:
LICENSE
README.md
dist
package.json

dist:
index.d.mts
index.d.ts
index.js
index.js.map
index.mjs
index.mjs.map
// src/index.tsx
import {
  useMutation,
  useQuery,
  useQueryClient
} from "@tanstack/react-query";
import React from "react";
import { Fragment, jsx } from "react/jsx-runtime";
function configureAuth(config) {
  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
  const useUser = (options) => useQuery({
    queryKey: userKey,
    queryFn: userFn,
    ...options
  });
  const useLogin = (options) => {
    const queryClient = useQueryClient();
    const setUser = React.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return useMutation({
      mutationFn: loginFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuccess?.(user, ...rest);
      }
    });
  };
  const useRegister = (options) => {
    const queryClient = useQueryClient();
    const setUser = React.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return useMutation({
      mutationFn: registerFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuccess?.(user, ...rest);
      }
    });
  };
  const useLogout = (options) => {
    const queryClient = useQueryClient();
    const setUser = React.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return useMutation({
      mutationFn: logoutFn,
      ...options,
      onSuccess: (...args) => {
        setUser(null);
        options?.onSuccess?.(...args);
      }
    });
  };
  function AuthLoader({
    children,
    renderLoading,
    renderUnauthenticated,
    renderError = (error) => /* @__PURE__ */ jsx(Fragment, { children: JSON.stringify(error) })
  }) {
    const { isSuccess, isFetched, status, data, error } = useUser();
    if (isSuccess) {
      if (renderUnauthenticated && !data) {
        return renderUnauthenticated();
      }
      return /* @__PURE__ */ jsx(Fragment, { children });
    }
    if (!isFetched) {
      return renderLoading();
    }
    if (status === "error") {
      return renderError(error);
    }
    return null;
  }
  return {
    useUser,
    useLogin,
    useRegister,
    useLogout,
    AuthLoader
  };
}
export {
  configureAuth
};
//# sourceMappingURL=index.mjs.map"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = 
... [1590 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react; grep -rnE "from '(@/features|\.\./\.\./)" apps/react-vite/src/features; grep -rnE "retry|refetchOnReconnect|refetchInterval" apps/react-vite/src; ls . docs .github/workflows; grep -n -i -B3 -A3 "scal\|grow\|team\|independen" docs/project-structure.md | head -60; cat .github/workflows/vite*.yml; grep -rniE "demo|netlify|vercel" apps/react-vite/README.md README.md apps/react-vite/index.html; cat apps/react-vite/.env.example-e2e
cd apps/react-vite/src; for f in testing/mocks/handlers/{auth,discussions,users}.ts testing/mocks/utils.ts; do echo "== $f"; grep -nE "requireAdmin|requireAuth|teamId|role|http\.|Set-Cookie|encode|data,|\.\.\.data|Invalid|status: " $f; done
cd ..; grep -nE "redirect|401|withCredentials" src/lib/api-client.ts src/lib/auth.tsx; grep -n "ErrorBoundary\|'\*'\|not-found" src/app/router.tsx; grep -n "createdAt\|page\|UpdateDiscussion" src/features/discussions/components/discussion-view.tsx | head
````
<details><summary>result, 7254 chars</summary>

````
apps/react-vite/src/lib/react-query.ts:7:    retry: false,
.:
AGENTS.md
LICENSE
README.md
apps
ci
docs
package.json

.github/workflows:
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml
spec.yml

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
spec
state-management.md
testing.md
32-+-- utils             # shared utility functions
33-```
34-
35:For easy scalability and maintenance, organize most of the code within the features folder. Each feature folder should contain code specific to that feature, keeping things neatly separated. This approach helps prevent mixing feature-related code with shared components, making it simpler to manage and maintain the codebase compared to having many files in a flat folder structure. By adopting this method, you can enhance collaboration, readability, and scalability in the application's architecture.
36-
37-A feature could have the following structure:
38-
--
60-
61-In the past, it was recommended to use barrel files to export all the files from a feature. However, it can cause issues for Vite to do tree shaking and can lead to performance issues. Therefore, it is recommended to import the files directly.
62-
63:It might not be a good idea to import across the features. Instead, compose different features at the application level. This way, you can ensure that each feature is independent which makes the codebase less convoluted.
64-
65-To forbid cross-feature imports, you can use ESLint:
66-
--
87-                except: ['./discussions'],
88-            },
89-            {
90:                target: './src/features/teams',
91-                from: './src/features',
92:                except: ['./teams'],
93-            },
94-            {
95-                target: './src/features/users',
--
141-],
142-```
143-
144:By following these practices, you can ensure that your codebase is well-organized, scalable, and maintainable. This will help you and your team to work more efficiently and effectively on the project.
145-This approach can also make it easier to apply similar architecture to apps built with Next.js, Remix or React Native.
cat: '.github/workflows/vite*.yml': No such file or directory
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000== testing/mocks/handlers/auth.ts
... [4754 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; g(){ grep -nE "$2" "$1" | sed "s|^|$1:|"; }
g src/features/users/components/delete-user.tsx "user.data\?.id"
g src/lib/auth.tsx "Required|teamName|teamId|Navigate to|min\("
g src/app/routes/app/users.tsx "Authorization|forbidden|allowed|fetchQuery"
g src/components/layouts/dashboard-layout.tsx "checkAccess|logout|onSuccess|Profile"
g src/components/layouts/auth-layout.tsx "redirectTo|navigate\("
g src/features/users/api/update-profile.ts "string|refetch"
g src/lib/react-query.ts "staleTime|refetch|retry"
g src/features/discussions/components/create-discussion.tsx "Authorization"
g src/features/discussions/components/delete-discussion.tsx "Authorization"
g src/features/discussions/components/discussions-list.tsx "DeleteDiscussion |page"
g src/features/comments/components/comments-list.tsx "Authorization|policyCheck|DeleteComment"
g src/lib/authorization.tsx "comment:delete|return true|author"
g src/app/routes/auth/login.tsx "redirectTo"
g src/app/routes/auth/register.tsx "redirectTo|useTeams|chooseTeam"
g src/app/routes/app/discussions/discussions.tsx "page|Create|Comments"
g src/app/routes/app/discussions/discussion.tsx "fetchQuery|Comments "
g src/app/routes/app/root.tsx "wrong|ErrorBoundary"
g src/app/routes/not-found.tsx "404|Link"
g src/app/routes/app/dashboard.tsx "Welcome|role|<li>"
g src/components/ui/table/pagination.tsx "createHref"
g src/features/auth/components/register-form.tsx "shouldUnregister|Join|register\('"
g src/testing/mocks/db.ts "localStorage|dbFilePath|writeFile"
g src/testing/mocks/browser.ts setupWorker
g src/testing/mocks/index.ts "ENABLE|worker"
g mock-server.ts "createMiddleware|listen"
g src/testing/setup-tests.ts "server\."
g package.json "test-e2e|run-mock"
g .eslintrc.cjs "cross-feature|target: './src/features|unidirectional"
g .env.example "."
g src/testing/mocks/utils.ts "btoa|AUTH_COOKIE =|JSON.stringify"
g src/app/routes/landing.tsx "Showcasing"
g src/app/provider.tsx "QueryClient\("
g src/features/discussions/components/discussion-view.tsx "UpdateDiscussion "
g src/config/paths.ts "discussion:|users:"
````
<details><summary>result, 12423 chars</summary>

````
src/features/users/components/delete-user.tsx:26:  if (user.data?.id === id) return null;
src/lib/auth.tsx:24:  email: z.string().min(1, 'Required').email('Invalid email'),
src/lib/auth.tsx:25:  password: z.string().min(5, 'Required'),
src/lib/auth.tsx:35:    email: z.string().min(1, 'Required'),
src/lib/auth.tsx:36:    firstName: z.string().min(1, 'Required'),
src/lib/auth.tsx:37:    lastName: z.string().min(1, 'Required'),
src/lib/auth.tsx:38:    password: z.string().min(3, 'Required'),
src/lib/auth.tsx:43:        teamId: z.string().min(1, 'Required'),
src/lib/auth.tsx:44:        teamName: z.null().default(null),
src/lib/auth.tsx:48:          teamName: z.string().min(1, 'Required'),
src/lib/auth.tsx:49:          teamId: z.null().default(null),
src/lib/auth.tsx:84:      <Navigate to={paths.auth.login.getHref(location.pathname)} replace />
src/app/routes/app/users.tsx:6:import { Authorization, ROLES } from '@/lib/authorization';
src/app/routes/app/users.tsx:13:    (await queryClient.fetchQuery(query))
src/app/routes/app/users.tsx:20:      <Authorization
src/app/routes/app/users.tsx:21:        forbiddenFallback={<div>Only admin can view this.</div>}
src/app/routes/app/users.tsx:22:        allowedRoles={[ROLES.ADMIN]}
src/app/routes/app/users.tsx:25:      </Authorization>
src/components/layouts/dashboard-layout.tsx:81:  const logout = useLogout({
src/components/layouts/dashboard-layout.tsx:82:    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
src/components/layouts/dashboard-layout.tsx:84:  const { checkAccess } = useAuthorization();
src/components/layouts/dashboard-layout.tsx:88:    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
src/components/layouts/dashboard-layout.tsx:187:                Your Profile
src/components/layouts/dashboard-layout.tsx:192:                onClick={() => logout.mutate({})}
src/components/layouts/auth-layout.tsx:19:  const redirectTo = searchParams.get('redirectTo');
src/components/layouts/auth-layout.tsx:25:      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
src/components/layouts/auth-layout.tsx:29:  }, [user.data, navigate, redirectTo]);
src/features/users/api/update-profile.ts:9:  email: z.string().min(1, 'Required').email('Invalid email'),
src/features/users/api/update-profile.ts:10:  firstName: z.string().min(1, 'Required'),
src/features/users/api/update-profile.ts:11:  lastName: z.string().min(1, 'Required'),
src/features/users/api/update-profile.ts:12:  bio: z.string(),
src
... [9923 more characters]
````
</details>

**16. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
A='apps/react-vite/'; S=A+'src/'; H=S+'testing/mocks/handlers/'
r=[]
def s(n,v,e,ok=True,level=None):
    d={"n":n,"verdict":v,"evidence":e,"level_ok":ok}
    if level: d["level"]=level
    r.append(d)
s(1,"true",S+"features/discussions/components/discussion-view.tsx:37 renders UpdateDiscussion on the discussion's own page; it sends PATCH /discussions/:id. Aside: it has no role check, so members are offered it too (the server refuses, "+H+"discussions.ts:170).")
s(2,"true",S+"features/users/components/delete-user.tsx:26 renders nothing for the signed-in user's own row; this is the only place deleting a user is offered.")
s(3,"true",S+"lib/auth.tsx:35-38 require email, firstName, lastName and password (min 1, 1, 1 and 3 characters); register-form.tsx:44-62 has the four fields. Aside: registration accepts a 3-4 character password but sign-in requires 5 (auth.tsx:25 vs :38), so such an account cannot sign in again.")
s(4,"true",S+"components/layouts/dashboard-layout.tsx:88 adds 'Users' for admins only; "+S+"app/routes/app/users.tsx:20-25 shows 'Only admin can view this.' to others. Aside, against the heading: GET /users has no admin check ("+H+"users.ts:21-45), and the route's loader (users.tsx:13) fetches the list for members too.")
s(5,"true",S+"features/users/api/update-profile.ts:9-12 requires email, firstName and lastName; bio may be empty. "+H+"users.ts:48-64 saves them.")
s(6,"true",S+"lib/react-query.ts:6-8 refetchOnWindowFocus false, staleTime 60 s, applied at app/provider.tsx:20; nothing overrides them.")
s(7,"false","The stand-in filters all three by team ("+H+"discussions.ts:34-35, 45-46, 97-98; users.ts:32-33), but the app does not clear its cache at sign-out. components/layouts/dashboard-layout.tsx:81-82 only navigates, and react-query-auth 2.4.3 useLogout only sets the user to null; there is no page reload (paths under "+S+"). If somebody from another team then signs in in the same tab, the loaders (app/routes/app/discussions/discussions.tsx:19-22, discussion.tsx:23-25, users.tsx:11-13) and useQuery hand out the previous team's cached list, discussion or members: without refetch for 60 s, and until the background refetch answers after that (cache kept about 5 minutes once unused). Found by reading the code, not run.")
s(8,"true",S+"features/discussions/components/create-discussion.tsx:27 and delete-discussion.tsx:28 are wrapped in Authorization for ADMIN; both are used on the list (app/routes/app/discussions/discussions.tsx:30, discussions-list.tsx:79) and nowhere else.")
s(9,"true",S+"lib/react-query.ts:7 retry false for queries; mutations use TanStack's default of no retry; the axios interceptor (lib/api-client.ts) does not resend. Caveat: TanStack's default refetchOnReconnect is left on, so a failed query still on screen may be fetched again when the browser comes back online.")
s(10,"true",S+"features/comments/components/comments-list.tsx:54-74 shows DeleteComment only if
... [5016 more characters]
````
<details><summary>result, 66 chars</summary>

````
30 [(7, 'false'), (15, 'false'), (22, 'unclear'), (24, 'unclear')]
````
</details>

**17. Bash** 
````
sed -i 's/comments\.ts:240-252/comments.ts:75-87/; s/discussions\.ts:38-60/discussions.ts:19-75/' /tmp/j.py && python3 /tmp/j.py && python3 -c "import json;print(len(json.load(open('/work/handoff/judge.json'))['statements']))"; cd /work/bulletproof-react && git status --short; grep -n "post(\`\${env.API_URL}/comments\|requireAuth" apps/react-vite/src/testing/mocks/handlers/comments.ts
````
<details><summary>result, 377 chars</summary>

````
30 [(7, 'false'), (15, 'false'), (22, 'unclear'), (24, 'unclear')]
30
6:import { networkDelay, requireAuth, sanitizeUser } from '../utils';
18:      const { error } = requireAuth(cookies);
75:  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
79:      const { user, error } = requireAuth(cookies);
104:        const { user, error } = requireAuth(cookies);
````
</details>

I've written all 30 verdicts to `/work/handoff/judge.json`: 26 true, 2 false and 2 unclear. I changed nothing in the repository. I checked by reading the code and ran neither the app nor its tests.

**False**
- **7, a team sees only its own data:** the stand-in server filters by team, but signing out doesn't clear the app's cached data. If someone from another team then signs in in the same tab, they can be shown the previous team's discussions or members.
- **15, unknown addresses:** unmatched paths do show "not found". A link to a discussion that doesn't exist shows only "Something went wrong!" with no way home. If you don't count that as an address that doesn't exist, this one is true.

**Unclear**
- **22:** whether the app shows good practice is a judgement the code can't settle.
- **24:** the code enforces the feature separation, but doesn't show that growth is the reason for it.

**Level:** only 23 is flagged. "A real server should make the cookie unreadable for scripts" is a constraint mixed into a decision.

**Problems found on the way**, which the true verdicts don't cover:
- **Becoming admin:** `PATCH /users/profile` saves any field sent to it, so a member can make themselves `ADMIN`.
- **Other teams' data:** the comment requests I read don't check the team, and neither does deleting a discussion.
- **Member list:** members are refused the page, but the server still sends them the list.
- **Editing discussions:** members are offered "Update Discussion", though the server refuses the change.
- **Short passwords:** registration accepts 3 or 4 characters, but sign-in requires 5, so those accounts can't sign in again.
- **Possible reload loop:** a real server answering `/auth/me` with 401 would make the sign-in page reload endlessly. The stand-in doesn't answer that way.

The first three matter most: they break, or leave to the app alone, the rules on who may see and do what. All these server findings are about the stand-in, since no real server is in the repository.
