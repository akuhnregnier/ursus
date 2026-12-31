# 0-1 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; git log --oneline | head -3; cd apps/react-vite; find src server* mock* -type f 2>/dev/null | grep -v node_modules; ls
````
<details><summary>result, 11178 chars</summary>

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
... [8678 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/docs/spec; for f in product/*.md technical/*.md; do echo "=== $f"; cat $f; done
````
<details><summary>result, 6178 chars</summary>

````
=== product/accounts.md
# Registration and sign-in

## Goals

As a visitor I want my own account in a team, so that I can take part in its discussions.

## Rules

### Registering asks for a person and a team

First name, last name, email address, password and a team are required.
The visitor names a new team, or switches to joining and chooses one of the existing teams once their list has appeared.
Anyone can join any existing team, without invitation or approval.
The names of all teams can be read without signing in.

### An email address can be registered once

Registering with exactly the same address as an existing account is refused.

### Signing in takes email address and password

A wrong address and a wrong password give the same message.

### A session lasts across reloads

After registering or signing in, the user is signed in, also after reloading the page.
Signing out ends the session; other open tabs may go on showing pages until they ask the server for something or are reloaded.

### Pages of the app need a session

A visitor who loads a page under the app area without a session is sent to sign-in.
After signing in or registering they arrive at that page, or else at the dashboard; a list starts at its first page again.
Somebody who is signed in and opens sign-in or registration is sent on in the same way.
After signing out, the sign-in page leads back to the page that was left.
=== product/comments.md
# Comments

## Goals

As a team member I want to answer a discussion, so that the others learn what I think.

## Rules

### Every signed-in user can comment

A comment needs a text.
The app offers no way to change a comment.

### Members delete their own comments, admins any

The app offers the deletion only to the comment's author and to admins, and asks for confirmation first.
The server doesn't delete another person's comment for a member.

### Comments are shown oldest first, ten at a time

Further comments are loaded on request.
Admins see the author of every comment, members see it on their own.
=== product/discussions.md
# Discussions

## Goals

As a team I want to discuss topics in one place, so that everybody can follow them.

## Rules

### Only admins create, change and delete discussions

The server refuses these actions to members.
A discussion needs a title and a body.
Deleting asks for confirmation first and is offered in the list of discussions.

### A new discussion belongs to its creator's team

In the app, its author is the adm
... [3678 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/auth.tsx lib/api-client.ts lib/authorization.tsx lib/react-query.ts app/router.tsx app/provider.tsx app/routes/app/root.tsx app/routes/auth/*.tsx config/paths.ts config/env.ts main.tsx
````
<details><summary>result, 14462 chars</summary>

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
... [11962 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/{index,db,browser,server,utils}.ts testing/mocks/handlers/*.ts; cat ../mock-server.ts
````
<details><summary>result, 22577 chars</summary>

````
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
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
  Object.entries(db).forEach(([key
... [20077 more characters]
````
</details>

**5. Bash** 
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

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/*/components/*.tsx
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

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/{dashboard,profile,users}.tsx app/routes/app/discussions/*.tsx app/routes/landing.tsx components/layouts/*.tsx components/ui/notifications/*.ts* components/ui/md-preview/md-preview.tsx components/ui/table/{table,pagination}.tsx components/ui/link/link.tsx utils/format.ts types/api.ts
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9ec86e38-caf3-4799-8b82-6fef56caea65/tool-results/bho4ez6x2.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/{profile,users}.tsx app/routes/app/discussions/{discussions,discussion}.tsx app/routes/landing.tsx
````
<details><summary>result, 9815 chars</summary>

````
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
          </p>
        </div>
        <div className="border-t border-gray-200 px-4 py-5 sm:p-0">
          <dl className="sm:divide-y sm:divide-gray-200">
            <Entry label="First Name" value={user.data.firstName} />
            <Entry label="Last Name" value={user.data.lastName} />
            <Entry label="Email Address" value={user.data.email} />
            <Entry label="Role" value={user.data.role} />
            <Entry label="Bio" value={user.data.bio} />
          </dl>
        </div>
      </div>
    </ContentLayout>
  );
};

export default ProfileRoute;
import { QueryClient } from '@tanstack/react-query';

import { ContentLayout } from '@/components/layouts';
import { getUsersQueryOptions } from '@/features/users/api/get-users';
import { UsersList } from '@/features/users/components/users-list';
import { Authorization, ROLES } from '@/lib/authorization';

export const clientLoader = (queryClient: QueryClient) => async () => {
  const query = getUsersQueryOptions();

  return (
    queryClient.getQueryData(query.queryKey) ??
    (await queryClient.fetchQuery(query))
  );
};

const UsersRoute = () => {
  return (
    <ContentLayout title="Users">
      <Authorization
        forbiddenFallback={<div>Only admin can view this.</div>}
        allowedRoles={[ROLES.ADMIN]}
      >
        <UsersList />
      </Authorization>
    </ContentLayout>
  );
};

export default User
... [7315 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/{dashboard-layout,auth-layout}.tsx components/ui/notifications/{notifications,notification,notifications-store}.ts*
````
<details><summary>result, 11837 chars</summary>

````
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } from '@/components/ui/button';
import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import { paths } from '@/config/paths';
import { useLogout } from '@/lib/auth';
import { ROLES, useAuthorization } from '@/lib/authorization';
import { cn } from '@/utils/cn';

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '../ui/dropdown';
import { Link } from '../ui/link';

type SideNavigationItem = {
  name: string;
  to: string;
  icon: (props: React.SVGProps<SVGSVGElement>) => JSX.Element;
};

const Logo = () => {
  return (
    <Link className="flex items-center text-white" to={paths.home.getHref()}>
      <img className="h-8 w-auto" src={logo} alt="Workflow" />
      <span className="text-sm font-semibold text-white">
        Bulletproof React
      </span>
    </Link>
  );
};

const Progress = () => {
  const { state, location } = useNavigation();

  const [progress, setProgress] = useState(0);

  useEffect(() => {
    setProgress(0);
  }, [location?.pathname]);

  useEffect(() => {
    if (state === 'loading') {
      const timer = setInterval(() => {
        setProgress((oldProgress) => {
          if (oldProgress === 100) {
            clearInterval(timer);
            return 100;
          }
          const newProgress = oldProgress + 10;
          return newProgress > 100 ? 100 : newProgress;
        });
      }, 300);

      return () => {
        clearInterval(timer);
      };
    }
  }, [state]);

  if (state !== 'loading') {
    return null;
  }

  return (
    <div
      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
      style={{ width: `${progress}%` }}
    ></div>
  );
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 
... [9337 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/md-preview/md-preview.tsx src/components/ui/table/{table,pagination}.tsx src/components/ui/link/link.tsx src/components/ui/form/{form,form-drawer}.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; cat .env* vite.config.ts package.json playwright.config.ts; ls -a . ..; grep -n react-query-auth -A3 yarn.lock | head; ls node_modules | head -3; cat node_modules/react-query-auth/dist/index.js; cat .eslintrc* | grep -n -B3 -A8 restricted
````
<details><summary>result, 26217 chars</summary>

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
... [23717 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rnE "from '(@/features|\.\./\.\.)" src/features; echo ---; grep -rnE "queryClient\.(clear|removeQueries|resetQueries)|location\.reload|setTimeout|dangerouslySetInnerHTML|innerHTML|localStorage|fetch\(|document\.cookie|Cookies\." src --include=*.ts* | grep -v "testing/mocks"; echo ---; ls public; ls ../../ ../../docs ../../.github/workflows; cat ../../.github/workflows/*vite*; cat .env.example-e2e; grep -n -i -B2 -A8 "cross-feature\|unidirectional" ../../docs/project-structure.md; grep -A3 -E '^"?(msw|@mswjs/data)@' yarn.lock
````
<details><summary>result, 4743 chars</summary>

````
---
src/testing/test-utils.tsx:33:  Cookies.set(AUTH_COOKIE, authUser.jwt);
src/components/ui/md-preview/md-preview.tsx:14:      dangerouslySetInnerHTML={{
---
_redirects
favicon.ico
logo192.png
logo512.png
mockServiceWorker.js
robots.txt
../../:
AGENTS.md
LICENSE
README.md
apps
ci
docs
package.json

../../.github/workflows:
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml
spec.yml

../../docs:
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
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:300063-It might not be a good idea to import across the features. Instead, compose different features at the application level. This way, you can ensure that each 
... [2243 more characters]
````
</details>

Verdicts 2 and 7 depend on whether signing out clears cached data, so I'll check the auth library at the locked version.


**12. Bash** 
````
d=$(mktemp -d); cd $d && npm pack react-query-auth@2.4.3 --silent && tar xzf *.tgz && ls -R package; cat package/dist/*.mjs package/dist/index.js 2>/dev/null | head -80; cd /work/bulletproof-react; grep -rn "api/\|mock" apps/nextjs-app/src/app/api 2>/dev/null | head -3; find apps/nextjs-*/src -path '*pages/api*' -o -path '*app/api*' | head; git status --short
````
<details><summary>result, 2372 chars</summary>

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
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
A='apps/react-vite/'
S=A+'src/'
M=S+'testing/mocks/'
H=M+'handlers/'
F=S+'features/'
R=S+'app/routes/'
T={}
def t(n,ev,v='true',level=None):
    d={"n":n,"verdict":v,"evidence":ev,"level_ok":level is None}
    if level: d["level"]=level
    T[n]=d
t(1,S+"lib/auth.tsx:97 passes only location.pathname as redirectTo (query with ?page dropped); "+R+"auth/login.tsx:18, "+R+"auth/register.tsx:28 and "+S+"components/layouts/auth-layout.tsx:25 go there or to /app; "+S+"lib/api-client.ts:32-34 (401 path) also uses pathname only.")
t(2,"The server answers 404 for another team ("+H+"discussions.ts:97-113), but the app still shows cached ones: sign-out only sets the user to null (react-query-auth 2.4.3 useLogout; "+S+"components/layouts/dashboard-layout.tsx:96-98) and nothing clears the query cache. A user of another team who signs in in the same tab (no reload) and opens that URL (e.g. via the redirect after sign-out) gets the cached discussion: "+R+"app/discussions/discussion.tsx:23-24 returns cached data, staleTime 60 s ("+S+"lib/react-query.ts:8); a later refetch gets 404 but the cached data stays while cached. Found by reading, not run.",'false')
t(3,S+"lib/authorization.tsx:14-25 admin or comment author; "+F+"comments/components/comments-list.tsx:56-77 shows the button only then; "+F+"comments/components/delete-comment.tsx:31-56 ConfirmationDialog.")
t(4,S+"components/ui/notifications/notifications-store.ts:18-34 has no timer; removal only by the close button (notification.tsx:40-47).")
t(5,A+".env.example enables mocking; "+M+"db.ts:66-82 stores in window.localStorage ('msw-db'); user, team, discussion and comment are all persisted by the handlers.")
t(6,H+"auth.ts:51-78 no teamId: new team and ADMIN; existing teamId: USER.")
t(7,"Server filters by teamId ("+H+"discussions.ts:30-50, users.ts:27-34), but the app's cache survives sign-out (nothing calls clear/removeQueries). Signing in as a user of another team in the same tab shows the previous team's cached list: the loaders return cached data ("+R+"app/discussions/discussions.tsx:21-24, "+R+"app/users.tsx:11-14) and it counts as fresh for 60 s ("+S+"lib/react-query.ts:8); after that it shows until the refetch answers. Found by reading, not run.",'false')
t(8,F+"users/api/update-profile.ts:8-13: email min 1 + .email(), firstName and lastName min 1, bio z.string() with no minimum.")
t(9,S+"lib/auth.tsx:42-61: all min 1 (password min 3), and teamId or teamName. Checked in the app only; the mock server doesn't validate.")
t(10,S+"app/router.tsx:44-49 ProtectedRoute around /app; "+S+"lib/auth.tsx:91-101 redirects. Pages with loaders get 401 first and "+S+"lib/api-client.ts:30-35 redirects to sign-in too.")
t(11,"addNotification type success in create-/update-/delete-discussion.tsx, create-/delete-comment.tsx, "+F+"users/components/delete-user.tsx:20-24 and update-profile.tsx:19-23 (comments have no update).")
t(12,H+"discussions.ts:156-161 author
... [5542 more characters]
````
<details><summary>result, 2 chars</summary>

````
48
````
</details>

I checked all 48 statements and wrote the verdicts to `/work/handoff/judge.json`. I changed nothing in the repository. 46 are true, 2 are false, and 1 is on the wrong level. I judged these by reading the code and ran neither the app nor its tests.

**False**
- **#7, lists hold only your own team:** the server filters by team, but signing out doesn't clear the app's data cache. Someone from another team who signs in in the same tab, without reloading, can see the previous user's discussion and user lists. The cached lists count as fresh for 60 seconds.
- **#2, another team's discussion can't be opened:** same cause. A cached discussion still displays, even after the server answers "not found" to a refetch.

I confirmed in the source of the sign-out library (`react-query-auth` 2.4.3) that signing out only sets the user to empty.

**Wrong level**
- **#44, users' texts never run as code:** this is true, but users would notice if it broke. By the README's questions it belongs under Rules in `product/general.md`, not under Constraints.

**Problems I noticed that don't make a listed statement false**
- **Members can make themselves admin:** the mock server saves whatever the profile request contains, including `role` and `teamId` (`handlers/users.ts:54-62`). The app itself never sends them.
- **Update button:** members see "Update Discussion", although the server refuses the change (`discussion-view.tsx:42`).
- **Delete across teams:** the server lets an admin delete another team's discussion (`handlers/discussions.ts:220-226`).
- **Sign-in edge cases:**
  - Names or bios with characters outside Latin-1 should make the in-browser mock fail when it creates the session token.
  - Registration accepts passwords of 3 or 4 characters, but sign-in requires at least 5.
