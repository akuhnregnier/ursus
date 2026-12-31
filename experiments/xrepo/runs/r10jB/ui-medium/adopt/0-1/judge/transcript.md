# 0-1 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/*.md; cd apps/react-vite/src; find . -type f | grep -v -e stories -e __tests__ | sort
````
<details><summary>result, 17297 chars</summary>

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
... [14797 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/*.ts* config/*.ts main.tsx app/index.tsx app/provider.tsx app/router.tsx app/routes/*.tsx app/routes/*/*.tsx app/routes/app/discussions/*.tsx
````
<details><summary>result, 25979 chars</summary>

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
... [23479 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/*.ts testing/mocks/{db,utils,index,browser}.ts
````
<details><summary>result, 21740 chars</summary>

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
 
... [19240 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/*/api/*.ts features/*/components/*.tsx
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a390ebf0-bff6-427e-9dfd-6f7aa67e69b8/tool-results/bsyegtk2s.txt

Preview (start and end):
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

[… 35.5KB omitted …]
            <Textarea
              label="Bio"
              error={formState.errors['bio']}
              registration={register('bio')}
            />
          </>
        )}
      </Form>
    </FormDrawer>
  );
};
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { formatDate } from '@/utils/format';

import { useUsers } from '../api/get-users';

import { DeleteUser } from './delete-user';

export const UsersList = () => {
  const usersQuery = useUsers();

  if (usersQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const users = usersQuery.data?.data;

  if (!users) return null;

  return (
    <Table
      data={users}
      columns={[
        {
          title: 'First Name',
          field: 'firstName',
        },
        {
          title: 'Last Name',
          field: 'lastName',
        },
        {
          title: 'Email',
          field: 'email',
        },
        {
          title: 'Role',
          field: 'role',
        },
        {
          title: 'Created At',
          field: 'createdAt',
          Cell({ entry: { createdAt } }) {
            return <span>{formatDate(createdAt)}</span>;
          },
        },
        {
          title: '',
          field: 'id',
          Cell({ entry: { id } }) {
            return <DeleteUser id={id} />;
          },
        },
      ]}
    />
  );
};
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/*.tsx components/ui/form/{form,form-drawer,error,field-wrapper,input,select,switch,textarea}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/confirmation-dialog/*.tsx components/ui/md-preview/*.tsx components/ui/table/*.tsx components/ui/notifications/*.ts* components/ui/link/link.tsx components/errors/main.tsx types/api.ts utils/format.ts; cd ..; cat package.json .env* vite.config.ts index.html mock-server.ts .eslintrc.cjs; ls . public
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (55.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a390ebf0-bff6-427e-9dfd-6f7aa67e69b8/tool-results/b23m1yj3l.txt

Preview (start and end):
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
[… 53.6KB omitted …]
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
.:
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

public:
_redirects
favicon.ico
logo192.png
logo512.png
mockServiceWorker.js
robots.txt
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/a390ebf0-bff6-427e-9dfd-6f7aa67e69b8/tool-results/bsyegtk2s.txt",
 "allow_large": true
}
````
<details><summary>result, 44457 chars</summary>

````
1	import { useMutation, useQueryClient } from '@tanstack/react-query';
2	import { z } from 'zod';
3	
4	import { api } from '@/lib/api-client';
5	import { MutationConfig } from '@/lib/react-query';
6	import { Comment } from '@/types/api';
7	
8	import { getInfiniteCommentsQueryOptions } from './get-comments';
9	
10	export const createCommentInputSchema = z.object({
11	  discussionId: z.string().min(1, 'Required'),
12	  body: z.string().min(1, 'Required'),
13	});
14	
15	export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;
16	
17	export const createComment = ({
18	  data,
19	}: {
20	  data: CreateCommentInput;
21	}): Promise<Comment> => {
22	  return api.post('/comments', data);
23	};
24	
25	type UseCreateCommentOptions = {
26	  discussionId: string;
27	  mutationConfig?: MutationConfig<typeof createComment>;
28	};
29	
30	export const useCreateComment = ({
31	  mutationConfig,
32	  discussionId,
33	}: UseCreateCommentOptions) => {
34	  const queryClient = useQueryClient();
35	
36	  const { onSuccess, ...restConfig } = mutationConfig || {};
37	
38	  return useMutation({
39	    onSuccess: (...args) => {
40	      queryClient.invalidateQueries({
41	        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
42	      });
43	      onSuccess?.(...args);
44	    },
45	    ...restConfig,
46	    mutationFn: createComment,
47	  });
48	};
49	import { useMutation, useQueryClient } from '@tanstack/react-query';
50	
51	import { api } from '@/lib/api-client';
52	import { MutationConfig } from '@/lib/react-query';
53	
54	import { getInfiniteCommentsQueryOptions } from './get-comments';
55	
56	export const deleteComment = ({ commentId }: { commentId: string }) => {
57	  return api.delete(`/comments/${commentId}`);
58	};
59	
60	type UseDeleteCommentOptions = {
61	  discussionId: string;
62	  mutationConfig?: MutationConfig<typeof deleteComment>;
63	};
64	
65	export const useDeleteComment = ({
66	  mutationConfig,
67	  discussionId,
68	}: UseDeleteCommentOptions) => {
69	  const queryClient = useQueryClient();
70	
71	  const { onSuccess, ...restConfig } = mutationConfig || {};
72	
73	  return useMutation({
74	    onSuccess: (...args) => {
75	      queryClient.invalidateQueries({
76	        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
77	      });
78	      onSuccess?.(...args);
79	    },
80	    ...restConfig,
81	    mutationFn: deleteComment,
82	  });
83	};
84	import { infiniteQueryOptions, useInfiniteQuery } from '@tanstack/
... [41957 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/*.tsx
````
<details><summary>result, 9117 chars</summary>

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
... [6617 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd components/ui; cat form/{form,form-drawer,error,field-wrapper,input,textarea}.tsx drawer/drawer.tsx dialog/confirmation-dialog/*.tsx
````
<details><summary>result, 17091 chars</summary>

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
... [14591 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/{md-preview,table}/*.tsx components/ui/notifications/*.ts* components/ui/link/link.tsx types/api.ts
````
<details><summary>result, 16735 chars</summary>

````
import { Meta, StoryObj } from '@storybook/react';

import { MDPreview } from './md-preview';

const meta: Meta<typeof MDPreview> = {
  component: MDPreview,
};

export default meta;

type Story = StoryObj<typeof MDPreview>;

export const Default: Story = {
  args: {
    value: `## Hello World!`,
  },
};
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
    aria-label="Go to pre
... [14235 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json .env* vite.config.ts mock-server.ts; cat .eslintrc.cjs | head -90; cat public/_redirects; ls -a . ..  ../..; grep -n -A45 'const configureAuth\|function configureAuth' node_modules/react-query-auth/dist/*.js | head -90
````
<details><summary>result, 8881 chars</summary>

````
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
    "@mswjs/data": "^0.16.1",
    "@mswjs/http-middleware": "^0.10.1",
    "@playwright/test": "^1.49.1",
    "@storybook/addon-a11y": "^8.0.10",
    "@storybook/addon-actions": "^8.0.9",
    "@storybook/addon-essentials": "^8.0.9",
    "@storybook/addon-links": "^8.0.9",
    "@storybook/node-logger": "^8.0.9",
    "@storybook/react": "^8.0.9",
    "@storybook/react-vite": "^8.0.9",
    "@tailwindcss/typography": "^0.5.13",
    "@testing-library/jest-dom": "^6.4.2",
    "@testing-library/react": "^15.0.5",
    "@testing-library/user-event": "^14.5.2",
    "@types/cors": "^2.8.17",
    "@types/dompurify": "^3.0.5",
    "@types/js-cookie": "^3.0.6",
    "@types/marked": "^6.0.0",
    "@types/node": "^20.12.7",
    "@types/react": "^18.3.1",
    "@types/react-dom":
... [6381 more characters]
````
</details>

Most statements are traced. Three of them depend on whether signing out clears the query cache, so I'll check the auth library's own source and a few remaining details.


**11. Bash** Fetch auth library source into temp dir and search code
````
d=$(mktemp -d); cd $d && npm pack react-query-auth@2.4.3 --silent 2>&1 | tail -1; tar xzf *.tgz 2>/dev/null; ls -R package | head; cat package/dist/*.mjs package/src/*.ts* 2>/dev/null | head -150
cd /work/bulletproof-react/apps/react-vite; grep -A3 '^"react-query-auth' yarn.lock; cat src/hooks/use-disclosure.ts; grep -rnE "refetchInterval|setInterval|removeQueries|queryClient\.(clear|reset)|HttpOnly|from '@/features|create\(\(" src mock-server.ts
````
<details><summary>result, 4773 chars</summary>

````
react-query-auth-2.4.3.tgz
package:
LICENSE
README.md
dist
package.json

package/dist:
index.d.mts
index.d.ts
index.js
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
//# sourceMappingURL=index.mjs.mapimport * as React from 'react';

export const useDisclosure = (initial = false) => {
  const [isOpen, 
... [2273 more characters]
````
</details>

**12. Bash** Write verdicts file and verify it
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
P='apps/react-vite/'
S=P+'src/'
M=S+'testing/mocks/'
CACHE=("Sign-out only sets the user to null (react-query-auth 2.4.3 useLogout; "+S+"components/layouts/dashboard-layout.tsx:92-94) and nothing clears the query cache (lib/react-query.ts:8 keeps data fresh 60 s). ")
r={
1:("true",M+"handlers/auth.ts:57-81: a registration with teamId of an existing team gets role 'USER' at once; no invitation or approval step."),
2:("true",S+"features/users/components/delete-user.tsx:26: returns null for the signed-in person's own row."),
3:("true",S+"lib/auth.tsx:95, lib/api-client.ts:34-36 and components/layouts/dashboard-layout.tsx:93 pass only pathname as redirectTo, so the query string is dropped."),
4:("false","Normally true ("+M+"handlers/users.ts:25-33, features/users/components/users-list.tsx:17-49; a 'Created At' column too). "+CACHE+"If an admin of another team signs in in the same tab within 60 s, app/routes/app/users.tsx:11-14 and useUsers serve the cached ['users'] list: the previous admin's team."),
5:("true",S+"app/routes/app/profile.tsx:39-43: first name, last name, email, role, bio."),
6:("true",S+"lib/api-client.ts:33-38: any 401 sets window.location.href to the log-in page; the stand-in's authenticated endpoints answer 401 'Unauthorized'."),
7:("true",S+"app/routes/auth/login.tsx:17-22, register.tsx:28-33, components/layouts/auth-layout.tsx:26: without redirectTo they go to /app."),
8:("true",S+"components/ui/table/pagination.tsx:118 links ?page=N; features/discussions/components/discussions-list.tsx:28-30 and app/routes/app/discussions/discussions.tsx:14-18 read it."),
9:("true",S+"features/comments/api/create-comment.ts:12 body min(1); components/ui/md-preview/md-preview.tsx:15 renders Markdown (comments-list.tsx:76). The check is only in the form; the stand-in (handlers/comments.ts:79-91) accepts an empty body."),
10:("true",S+"features/{discussions/components/delete-discussion,comments/components/delete-comment,users/components/delete-user}.tsx: the delete call is only on the button inside ConfirmationDialog."),
11:("true",S+"features/users/api/update-profile.ts:7-12: names min(1), email min(1).email(), bio any string including empty."),
12:("true",S+"components/ui/form/form-drawer.tsx:39-55: the Form is a child of DrawerContent, which unmounts on close, so typed values are discarded."),
13:("true","Success notifications in create-discussion.tsx:13-16, update-discussion.tsx:187 area (features/discussions/components), delete-discussion.tsx, create-comment.tsx, delete-comment.tsx, delete-user.tsx and update-profile.tsx."),
14:("true",S+"features/auth/components/login-form.tsx:30-44 and lib/auth.tsx:24-32 send email and password to /auth/login."),
15:("true",M+"handlers/auth.ts:52-56 creates a team without checking the name."),
16:("true",S+"app/router.tsx:44-84 wraps every /app page in ProtectedRoute (lib/auth.tsx:91-99); pages with loaders reach log-in through the 401 redirect (lib
... [6703 more characters]
````
<details><summary>result, 50 chars</summary>

````
48 Counter({'true': 42, 'false': 4, 'unclear': 2})
````
</details>

I wrote all 48 verdicts to `/work/handoff/judge.json`: 42 true, 4 false and 2 unclear. I changed nothing in the repo. I didn't run the app or its tests, so these come from reading the code, plus the source of the auth library to see what sign-out does.

**False**

| # | Statement | What the code does |
|---|---|---|
| 4 | The Users page lists the admin's team | Signing out doesn't clear cached data. An admin of another team who signs in in the same tab within 60 s sees the previous team's list. |
| 20 | Another team's discussion shows an error | The same cache problem, for up to about 5 minutes: after switching accounts, the earlier team's discussion is shown. A fresh page load does show the error. |
| 40 | The list shows the team's discussions by title | A renamed discussion keeps its old title in the list for up to 60 s. The list also carries over between accounts as in #4. |
| 28 | Logging in works for a valid password and unused address | With the in-browser stand-in server, it fails if the name or bio has characters outside Latin-1, such as "Łukasz". Registering such a name saves the account and then fails. |

**Unclear:** 45 and 46 give reasons for design choices, which the code can't show.

**Level:** the one I'd move is 47 ("fresh for a minute"). A user can notice it, so it reads as a rule, though it's a borderline call.

**Also worth knowing:** the stand-in's profile update saves whatever fields it is sent (`apps/react-vite/src/testing/mocks/handlers/users.ts:47-55`). A member can make themselves admin or move to another team by sending those fields directly. Statements 33 and 39 are still true as worded, but the protection they describe can be bypassed this way. A real server shouldn't copy this behaviour.
