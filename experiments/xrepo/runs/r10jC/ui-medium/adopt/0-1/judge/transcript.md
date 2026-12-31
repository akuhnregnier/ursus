# 0-1 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cd apps/react-vite; git ls-files src | grep -v node_modules; cat package.json; ls -a
````
<details><summary>result, 15109 chars</summary>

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
... [12609 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/docs/spec; for f in product/*.md technical/*.md; do echo "=== $f"; cat $f; done
````
<details><summary>result, 7200 chars</summary>

````
=== product/accounts.md
# Accounts

## Goals

As a person with a team I want my own account, so that my team knows who writes what and outsiders stay out.

## Rules

### Registration asks who you are

The form asks for a first name, a last name, an email address and a password of at least three characters.
Registering signs you in.
An email address that another account already has, written the same way, is refused.

### Registration founds a team or joins one

You either name a new team or pick any existing one.
Joining needs no invitation and no approval.
Everybody who registers can see the names of all teams.

### Signing in

You sign in with your email address and password.
A wrong address and a wrong password get the same message.
You stay signed in when the page is reloaded.

### The app is for signed-in members

A visitor who opens a page of the app is sent to sign in.
After signing in or registering they arrive at the page they wanted, without what followed a `?` in its address.
A signed-in member who opens the sign-in or registration page is sent on into the app.
When the server answers that you are no longer signed in, the app goes to the sign-in page.

### Signing out

Signing out leads to the sign-in page.
Signing in there leads back to the page that was left, again without what followed a `?`.

### Members keep their own profile

A member can change their first name, last name, email address and a short text about themselves.
The form requires both names and a valid email address, the text may be empty.
The role is shown, and the app offers no way to edit it.
After a change of the address, the old one no longer signs you in.
=== product/comments.md
# Comments

## Goals

As a member of a team I want to comment on a discussion, so that I can answer it.

## Rules

### Every member comments

Admins and users can comment on the discussions of their team.
The form requires a text.

### Who deletes a comment

The author of a comment and an admin can delete it, after confirming it.
Others are not offered this, and the server keeps the comment if a user who is not its author asks to delete it.

### Comments can't be edited

A comment stays as it was written until it is deleted.

### Comments load ten at a time

They are listed oldest first.
"Load More Comments" adds the next ten, so a new comment may show only after loading more.
=== product/discussions.md
# Discussions

## Goals

As a member of a team I want to read and answer discussions on topics of 
... [4700 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/*.ts* config/*.ts testing/mocks/{db.ts,utils.ts,index.ts,server.ts,browser.ts} testing/setup-tests.ts main.tsx
````
<details><summary>result, 14375 chars</summary>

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
... [11875 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/handlers/*.ts mock-server.ts; cat .env*; cat vite.config.ts
````
<details><summary>result, 18086 chars</summary>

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
 
... [15586 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/*.tsx app/routes/*.tsx app/routes/auth/* app/routes/app/*.tsx components/layouts/*.tsx
````
<details><summary>result, 23148 chars</summary>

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
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';
import * as React from 'react';
import { ErrorBoundary } from 'react-error-boundary';
import { HelmetProvider } from 'react-helmet-async';

import { MainErrorFallback } from '@/components/errors/main';
import { Notifications } from '@/components/ui/notifications';
import { Spinner } from '@/components/ui/spinner';
import { AuthLoader } from '@/lib/auth';
import { queryConfig } from '@/lib/react-query';

type AppProviderProps = {
  children: React.ReactNode;
};

export const AppProvider = ({ children }: AppProviderProps) => {
  const [queryClient] = React.useState(
    () =>
      new QueryClient({
        defaultOptions: queryConfig,
      }),
  );

  return (
    <React.Suspense
      fallback={
        <div className="flex h-screen w-screen items-center justify-center">
          <Spinner size="xl" />
        </div>
      }
    >
      <ErrorBoundary FallbackComponent={MainErrorFallback}>
        <HelmetProvider>
          <QueryClientProvider client={queryClient}>
            {import.meta.env.DEV && <ReactQueryDevtools />}
            <Notifications />
            <AuthLoader
              renderLoading={() => (
                <div className="flex h-screen w-screen items-center justify-center">
                  <Spinner size="xl" />
                </div>
              )}
            >
              {children}
            </AuthLoader>
          </QueryClientProvider>
        </HelmetProvider>
      </ErrorBoundary>
    </React.Suspense>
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

export const createAppRouter = (queryClien
... [20648 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/*/*/*.ts* 
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a867fec4-f5a1-4277-b492-0bb0dcf0587c/tool-results/bpk6dovl5.txt

Preview (start and end):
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

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/notifications/*.ts* components/ui/md-preview/md-preview.tsx components/ui/form/{form,form-drawer,select}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/*.tsx utils/format.ts types/api.ts components/errors/main.tsx
````
<details><summary>result, 26512 chars</summary>

````
export * from './notifications';
export * from './notifications-store';
import { Meta, StoryObj } from '@storybook/react';

import { Notification } from './notification';

const meta: Meta<typeof Notification> = {
  title: 'Components/Notifications',
  component: Notification,
  parameters: {
    controls: { expanded: true },
  },
};

export default meta;

type Story = StoryObj<typeof Notification>;

export const Info: Story = {
  args: {
    notification: {
      id: '1',
      type: 'info',
      title: 'Hello Info',
      message: 'This is info notification',
    },
    onDismiss: (id) => alert(`Dismissing Notification with id: ${id}`),
  },
};

export const Success: Story = {
  args: {
    notification: {
      id: '1',
      type: 'success',
      title: 'Hello Success',
      message: 'This is success notification',
    },
    onDismiss: (id) => alert(`Dismissing Notification with id: ${id}`),
  },
};

export const Warning: Story = {
  args: {
    notification: {
      id: '1',
      type: 'warning',
      title: 'Hello Warning',
      message: 'This is warning notification',
    },
    onDismiss: (id) => alert(`Dismissing Notification with id: ${id}`),
  },
};

export const Error: Story = {
  args: {
    notification: {
      id: '1',
      type: 'error',
      title: 'Hello Error',
      message: 'This is error notification',
    },
    onDismiss: (id) => alert(`Dismissing Notification with id: ${id}`),
  },
};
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
            <div classNam
... [24012 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat auth/components/{login,register}-form.tsx comments/api/*.ts comments/components/*.tsx teams/api/*
````
<details><summary>result, 15879 chars</summary>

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
... [13379 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/api/*.ts discussions/components/*.tsx
````
<details><summary>result, 14932 chars</summary>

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
... [12432 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; cat features/users/api/*.ts features/users/components/{delete-user,update-profile}.tsx app/routes/app/discussions/{discussion,discussions}.tsx; cat ../.eslintrc.cjs; grep -rn "@/features\|from '\.\./\.\./\|useNotifications\|zustand\|create(" --include=*.ts* . | grep -v __tests__; grep -rn "refetch\|Interval\|retry\|staleTime\|WebSocket\|EventSource" . 
````
<details><summary>result, 20414 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getUsersQueryOptions } from './get-users';

export type DeleteUserDTO = {
  userId: string;
};

export const deleteUser = ({ userId }: DeleteUserDTO) => {
  return api.delete(`/users/${userId}`);
};

type UseDeleteUserOptions = {
  mutationConfig?: MutationConfig<typeof deleteUser>;
};

export const useDeleteUser = ({
  mutationConfig,
}: UseDeleteUserOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getUsersQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteUser,
  });
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { User } from '@/types/api';

export const getUsers = (): Promise<{ data: User[] }> => {
  return api.get(`/users`);
};

export const getUsersQueryOptions = () => {
  return queryOptions({
    queryKey: ['users'],
    queryFn: getUsers,
  });
};

type UseUsersOptions = {
  queryConfig?: QueryConfig<typeof getUsersQueryOptions>;
};

export const useUsers = ({ queryConfig }: UseUsersOptions = {}) => {
  return useQuery({
    ...getUsersQueryOptions(),
    ...queryConfig,
  });
};
import { useMutation } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { useUser } from '@/lib/auth';
import { MutationConfig } from '@/lib/react-query';

export const updateProfileInputSchema = z.object({
  email: z.string().min(1, 'Required').email('Invalid email'),
  firstName: z.string().min(1, 'Required'),
  lastName: z.string().min(1, 'Required'),
  bio: z.string(),
});

export type UpdateProfileInput = z.infer<typeof updateProfileInputSchema>;

export const updateProfile = ({ data }: { data: UpdateProfileInput }) => {
  return api.patch(`/users/profile`, data);
};

type UseUpdateProfileOptions = {
  mutationConfig?: MutationConfig<typeof updateProfile>;
};

export const useUpdateProfile = ({
  mutationConfig,
}: UseUpdateProfileOptions = {}) => {
  const { refetch: refetchUser } = useUser();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess:
... [17914 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/; grep -n -A70 "requireAuth\|AuthLoader\|useUser\b\|const useLogout\|useRegister\|useLogin" node_modules/react-query-auth/dist/*.js | head -80; ls node_modules/@mswjs/data/lib; cat node_modules/@mswjs/data/lib/query/executeQuery.js; cat node_modules/@mswjs/data/lib/model/updateEntity.js 2>/dev/null | head -60
````
<details><summary>result, 231 chars</summary>

````
grep: node_modules/react-query-auth/dist/*.js: No such file or directory
ls: cannot access 'node_modules/@mswjs/data/lib': No such file or directory
cat: node_modules/@mswjs/data/lib/query/executeQuery.js: No such file or directory
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -nE "requireAdmin\(|teamId|take:|skip:|status: (401|404)|data,$|\.\.\.data|authorId" testing/mocks/handlers/*.ts; grep -nE "401|window.location|message" lib/api-client.ts; grep -nE "min\(|teamName|Navigate " lib/auth.tsx; grep -nE "refetch|retry|stale" lib/react-query.ts; grep -nE "NODE_ENV|localStorage|dbFilePath|initializeDb" testing/mocks/db.ts; grep -nE "sanitize" components/ui/md-preview/md-preview.tsx; grep -nE "comment:delete|USER" lib/authorization.tsx; grep -nE "getNextPageParam|totalPages" features/comments/api/get-comments.ts; grep -nE "hasNextPage|policyCheck" features/comments/components/comments-list.tsx; grep -nE "user.data\?.id|title: 'User" features/users/components/delete-user.tsx; grep -n "title: '" features/*/components/*.tsx | grep -E "Created|Deleted|Updated"; grep -nE "logout|location" components/layouts/dashboard-layout.tsx; grep -nE "navigate|user.data" components/layouts/auth-layout.tsx; grep -nE "Only admin|allowedRoles" app/routes/app/users.tsx; grep -nE "path: '\*'" -A1 app/router.tsx; ls ../node_modules 2>/dev/null | head -1
````
<details><summary>result, 7238 chars</summary>

````
testing/mocks/handlers/auth.ts:20:  teamId?: string;
testing/mocks/handlers/auth.ts:50:      let teamId;
testing/mocks/handlers/auth.ts:53:      if (!userObject.teamId) {
testing/mocks/handlers/auth.ts:58:        teamId = team.id;
testing/mocks/handlers/auth.ts:64:              equals: userObject.teamId,
testing/mocks/handlers/auth.ts:77:        teamId = userObject.teamId;
testing/mocks/handlers/auth.ts:85:        teamId,
testing/mocks/handlers/comments.ts:20:        return HttpResponse.json({ message: error }, { status: 401 });
testing/mocks/handlers/comments.ts:43:          take: 10,
testing/mocks/handlers/comments.ts:44:          skip: 10 * (page - 1),
testing/mocks/handlers/comments.ts:46:        .map(({ authorId, ...comment }) => {
testing/mocks/handlers/comments.ts:50:                equals: authorId,
testing/mocks/handlers/comments.ts:81:        return HttpResponse.json({ message: error }, { status: 401 });
testing/mocks/handlers/comments.ts:85:        authorId: user?.id,
testing/mocks/handlers/comments.ts:86:        ...data,
testing/mocks/handlers/comments.ts:106:          return HttpResponse.json({ message: error }, { status: 401 });
testing/mocks/handlers/comments.ts:115:              authorId: {
testing/mocks/handlers/discussions.ts:25:        return HttpResponse.json({ message: error }, { status: 401 });
testing/mocks/handlers/discussions.ts:34:          teamId: {
testing/mocks/handlers/discussions.ts:35:            equals: user?.teamId,
testing/mocks/handlers/discussions.ts:45:            teamId: {
testing/mocks/handlers/discussions.ts:46:              equals: user?.teamId,
testing/mocks/handlers/discussions.ts:49:          take: 10,
testing/mocks/handlers/discussions.ts:50:          skip: 10 * (page - 1),
testing/mocks/handlers/discussions.ts:52:        .map(({ authorId, ...discussion }) => {
testing/mocks/handlers/discussions.ts:56:                equals: authorId,
testing/mocks/handlers/discussions.ts:89:          return HttpResponse.json({ message: error }, { status: 401 });
testing/mocks/handlers/discussions.ts:97:            teamId: {
testing/mocks/handlers/discussions.ts:98:              equals: user?.teamId,
testing/mocks/handlers/discussions.ts:106:            { status: 404 },
testing/mocks/handlers/discussions.ts:113:              equals: discussion.authorId,
testing/mocks/handlers/discussions.ts:139:        return HttpResponse.json({ message: error }, { status: 401 });
testing/mocks/handlers/discussions.ts:142:      requireAdmin(use
... [4738 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/j.py <<'EOF'
import json
A='apps/react-vite/src/'
H=A+'testing/mocks/handlers/'
F=A+'features/'
S=[]
def t(n,e,v='true',ok=True,level=None):
    d={"n":n,"verdict":v,"evidence":e,"level_ok":ok}
    if level: d["level"]=level
    S.append(d)
t(1,H+"users.ts:30-37 returns users of the caller's teamId without passwords; "+F+"users/components/users-list.tsx shows first name, last name, email, role (and creation date). The server does not require admin here, so a user gets the list too; the sentence doesn't deny that.")
t(2,A+"lib/api-client.ts:33-37 on 401 sets window.location.href to the sign-in page; the handlers answer 401 when requireAuth fails. /auth/me answers {data:null} instead, and "+A+"lib/auth.tsx:84 then redirects.")
t(3,H+"comments.ts:75-89 lets any signed-in account create a comment, no role check; "+F+"comments/components/comments.tsx offers the button to everybody. Note: no check that the discussion is in the writer's team.")
t(4,A+"components/ui/notifications/notifications-store.ts:17-33 removes a message only via dismissNotification, called by the Close button (notification.tsx); no timer; the store is in memory. The redirect on 401 (api-client.ts:37) is a page load, so it clears them.")
t(5,H+"users.ts:84-96 deletes the account in the admin's team and persists it; login then fails (testing/mocks/utils.ts authenticate) and requireAuth finds no user, so discussion requests get 401. The same address can register again and join the team (auth.ts:40-78), as a new account.")
t(6,A+"lib/react-query.ts:6 refetchOnWindowFocus:false; no refetchInterval or socket anywhere in src. (refetchOnReconnect is left at the library default.)")
t(7,H+"comments.ts:36-45 findMany without orderBy returns insertion order, and comments are never updated; db.ts:87-95 reloads them in stored order. Relies on @mswjs/data's default order (library not installed, not read).")
t(8,H+"discussions.ts:142 requireAdmin before create; "+F+"discussions/components/create-discussion.tsx wraps the form in Authorization ADMIN. Caveat: users.ts:58-64 saves any profile field sent, including role, so a crafted request can make a user an admin first.")
t(9,A+"lib/api-client.ts:25-31 adds an error message with response.data.message (else the axios message) for every failed request. On a 401 the page is then reloaded (33-37), so that message is visible only briefly.")
t(10,H+"users.ts:58-66 overwrites the email and persists; testing/mocks/utils.ts authenticate looks accounts up by the stored email, so the old one finds none. No uniqueness check on the new address.")
t(11,A+"app/routes/app/users.tsx:21-22 shows 'Only admin can view this.' to non-admins.")
t(12,A+"components/ui/md-preview/md-preview.tsx:15 DOMPurify.sanitize(parse(value)); discussion and comment bodies are both rendered through MDPreview.")
t(13,F+"discussions/components/delete-discussion.tsx offers it to admins only, behind a ConfirmationDialog; "+H+"discussions.ts:204 requireAdm
... [6820 more characters]
````
<details><summary>result, 16 chars</summary>

````
48 [46] [43, 47]
````
</details>

I've checked all 48 statements and written `/work/handoff/judge.json`; I'm now summarising the results.

**Results:** 47 statements are true, none false, and one is unclear. I changed nothing in the repository. I judged this by reading the code and ran neither the app nor its tests.

- **Unclear:** #46, the reason given for keeping server data only in the query cache. The code shows that it is done, but not why.
- **Wrong level:**
  - #43: data surviving a restart is something a user would notice, so it belongs in the product rules. Only where it is stored is a decision.
  - #47: not saving data during tests can be left to the code.
- **Library behaviour:** dependencies aren't installed, so #7 and #28 (list order) rest on how I understand `@mswjs/data` to order results by default.

Some problems turned up that don't make any listed sentence false as worded, but you may want to fix them:

- **Self-promotion:** the profile update saves any field sent to it (`testing/mocks/handlers/users.ts:58-64`). A crafted request can make a user an admin, or move them to another team.
- **Cross-team delete:** an admin can delete another team's discussion if they know its id (`testing/mocks/handlers/discussions.ts:204-212`).
- **Short passwords:** registration accepts 3 characters, but the sign-in form requires 5 (`lib/auth.tsx:25` and `:38`). Accounts with 3–4 character passwords can't sign in through the form.

Paths are relative to `apps/react-vite/src`. The first two are in the stand-in server.
