# 0-2 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; find docs/spec -type f; ls . apps apps/*; git log --oneline | head -3
````
<details><summary>result, 6963 chars</summary>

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
... [4463 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/docs/spec; for f in product/general.md product/*/*.md product/navigation.md technical/general.md; do echo "=== $f"; cat $f; done; cd ../../apps/react-vite; find src mock-server.ts vite.config.ts .env* .eslintrc* -type f | grep -v -E 'stories|__tests__' 
````
<details><summary>result, 12072 chars</summary>

````
=== product/general.md
# The whole product

## Goals

- As a member of a team I want to discuss topics with my team, so that what we say about them stays in one place.

## Rules

### Every page under the app needs a sign-in

A visitor who is not signed in and opens the address of such a page is sent to the sign-in page.
After signing in they return to the page they asked for, without anything that stood after a question mark in its address.

### A failed request is reported

A request that the backend refuses or that doesn't get through shows an error notice with the reason.
If the backend answers that the user is not signed in, the sign-in page is loaded anew instead, and the notice is gone with it.

### Successful changes are confirmed

Creating, changing or deleting a discussion, comment, member or one's own profile shows a notice that says what happened.
Notices stay until the user closes them or the page is loaded anew.

### Forms check what was typed

A required field that is left empty, or an entry that doesn't fit, is marked with a message and nothing is sent.
Forms for new or changed things open in a side panel, which closes when the change has succeeded.
Closing the panel discards what was typed.

### Deleting asks first

Every deletion has to be confirmed in a dialog.

### Without a server the product can run on a built-in mock

A setting replaces the server with a mock that runs in the browser.
The data then stays in that browser and is still there after a reload, as long as only one tab is used.
What this spec says the backend does or refuses is what this mock does with requests as the app sends them.
=== product/accounts/profile.md
# Own profile

## Goals

- As a user I want to keep my details current, so that my team knows who I am.

## Rules

### The profile shows the user's own details

It shows first name, last name, email address, role and a short text about the user, called bio.

### Users change their own name, email address and bio

First name, last name and a well-formed email address are required, the bio may be empty.
The app offers no way to change the password.
=== product/accounts/registration.md
# Registration

## Goals

- As a new user I want to start a team or join one, so that I have people to discuss with.

## Rules

### Registration asks for name, email, password and team

First name, last name, email address and password are required.
The user either names a new team or switches to joining an existing one and, once the li
... [9572 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/*.ts* config/*.ts app/*.tsx app/routes/*.tsx app/routes/auth/*.tsx main.tsx
````
<details><summary>result, 18312 chars</summary>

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
... [15812 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/*.tsx app/routes/app/discussions/*.tsx components/layouts/*.tsx
````
<details><summary>result, 16784 chars</summary>

````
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
          </p>
        </div>
        <div className="border-t border-gray-200 px-4 py-5 sm:p-0">
          <dl className="sm:divide-y sm:divide-gray-200">
            <Entry label="First Name" value={user.data.firstName} />
            <Entry label="Last Name" value={user.data.lastName} />
            <Entry
... [14284 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/*.ts testing/mocks/handlers/*.ts
````
<details><summary>result, 21869 chars</summary>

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
      
... [19369 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{auth,comments,teams}/*/*.ts*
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

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{discussions,users}/*/*.ts*
````
<details><summary>result, 22428 chars</summary>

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
... [19928 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/{form/{form,form-drawer,input,field-wrapper,error,select,switch,textarea}.tsx,drawer/drawer.tsx,md-preview/md-preview.tsx,notifications/{notifications.tsx,notification.tsx,notifications-store.ts},table/pagination.tsx} types/api.ts utils/format.ts
````
<details><summary>result, 25822 chars</summary>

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
... [23322 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .eslintrc.cjs .env* mock-server.ts vite.config.ts package.json index.html; ls public; ls -a . ..  ../..
````
<details><summary>result, 11269 chars</summary>

````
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

              // e.g src/features and 
... [8769 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/{dialog/confirmation-dialog/confirmation-dialog.tsx,table/table.tsx,link/link.tsx} src/hooks/use-disclosure.ts src/components/errors/main.tsx public/_redirects; ls node_modules | head; ls node_modules/react-query-auth/dist 2>/dev/null; grep -n -E 'dompurify|js-cookie|"msw|@mswjs|react-hook-form|react-query-auth|marked' -A2 yarn.lock | head -40; ls ../../ci ../../.github/workflows; ls -R e2e src/features | head -30; grep -rn "eslint-disable" src
````
<details><summary>result, 10541 chars</summary>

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
import { ArchiveX } from 'lucide-react';
import * as React from 'react';

import { BaseEntity } from '@/types/api';
import { cn } from '@/utils/cn';

import { TablePagination, TablePaginationProps } from './pagination';

const TableElement = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div cl
... [8041 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -rnE "from '(@/|\.\./\.\./)(features|app)" components hooks lib types utils config testing features; echo ---; grep -rnE "fetch\(|localStorage|document\.cookie|Cookies|\.jwt|axios\." --include=*.ts* . | grep -v testing/mocks; echo ---; cat testing/setup-tests.ts; cat ../../../.github/workflows/react-vite-ci.yml | grep -n -E "lint|run"
````
<details><summary>result, 1384 chars</summary>

````
testing/test-utils.tsx:10:import { AppProvider } from '@/app/provider';
---
./testing/test-utils.tsx:7:import Cookies from 'js-cookie';
./testing/test-utils.tsx:33:  Cookies.set(AUTH_COOKIE, authUser.jwt);
---
import '@testing-library/jest-dom/vitest';

import { initializeDb, resetDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';

vi.mock('zustand');

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());
beforeEach(() => {
  const ResizeObserverMock = vi.fn(() => ({
    observe: vi.fn(),
    unobserve: vi.fn(),
    disconnect: vi.fn(),
  }));

  vi.stubGlobal('ResizeObserver', ResizeObserverMock);

  window.btoa = (str: string) => Buffer.from(str, 'binary').toString('base64');
  window.atob = (str: string) => Buffer.from(str, 'base64').toString('binary');

  initializeDb();
});
afterEach(() => {
  server.resetHandlers();
  resetDb();
});
15:    runs-on: ubuntu-latest
17:      run:
25:        run: mv .env.example .env
27:        run: yarn install
29:        run: yarn build
31:        run: yarn test
32:      - name: Run linter
33:        run: yarn lint
35:        run: yarn check-types
38:    runs-on: ubuntu-latest
40:      run:
48:        run: mv .env.example-e2e .env
50:        run: npm install -g yarn && yarn
52:        run: yarn playwright install --with-deps
54:        run: yarn test-e2e
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -A2 -E '^"(react-query-auth|@mswjs/data)@' yarn.lock; d=$(mktemp -d); cd $d; npm pack react-query-auth@$(grep -A1 '^"react-query-auth@' /work/bulletproof-react/apps/react-vite/yarn.lock | sed -n 's/.*version "\(.*\)"/\1/p') @mswjs/data@0.16.1 2>&1 | tail -3; for f in *.tgz; do mkdir ${f%.tgz}; tar xzf $f -C ${f%.tgz}; done; cat react-query-auth-*/package/dist/index.js | head -80; cat mswjs-data-*/package/lib/db/Database.js | sed -n '/prototype.update = /,+20p;/prototype.create = /,+15p'
````
<details><summary>result, 5897 chars</summary>

````
"@mswjs/data@^0.16.1":
  version "0.16.1"
  resolved "https://registry.yarnpkg.com/@mswjs/data/-/data-0.16.1.tgz#ee41b95b8f2e954a07b0eb54154592a2459064d1"
npm notice total files: 95
npm notice
mswjs-data-0.16.1.tgz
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
      on
... [3397 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; g(){ grep -nHE "$1" $2 | head -${3:-6}; }; cd src; g "addNotification|401|window.location" lib/api-client.ts; g "Navigate|logoutFn|z.string|email\(" lib/auth.tsx 20; g "policyCheck|comment:delete|author\?\.id|role ===" lib/authorization.tsx; g "useLogout|onSuccess|checkAccess|Sign Out|logout" components/layouts/dashboard-layout.tsx 12; g "navigate|useEffect" components/layouts/auth-layout.tsx; g "handleStart|navigate|href=" app/routes/landing.tsx; g "path|element" app/router.tsx 20; g "Link|Not Found" app/routes/not-found.tsx; g "redirectTo|enabled" app/routes/auth/register.tsx; g "navigate|redirectTo" app/routes/auth/login.tsx; g "staleTime" lib/react-query.ts; g "getQueryData|fetchQuery" app/routes/app/discussions/discussions.tsx; g "getQueryData|fetchQuery" app/routes/app/discussions/discussion.tsx; g "getQueryData|fetchQuery|Only admin" app/routes/app/users.tsx; g "queryKey" features/discussions/api/get-discussions.ts; g "queryKey" features/discussions/api/get-discussion.ts; g "format" utils/format.ts; g "formatDate" features/comments/components/comments-list.tsx; g "createdAt|formatDate|DeleteUser|title:" features/users/components/users-list.tsx 14;  g "createdAt|formatDate" features/discussions/components/discussions-list.tsx; g "sanitize" components/ui/md-preview/md-preview.tsx; g "Authorization|onSuccess|title: '" features/discussions/components/create-discussion.tsx; g "user.data\?.id === id" features/users/components/delete-user.tsx; g "teamId|role =|equals|http\.|Cookie|authenticate\(" testing/mocks/handlers/auth.ts 30; g "http\.|teamId|requireAdmin\(|authorId" testing/mocks/handlers/discussions.ts 30; g "http\.|role ===|authorId" testing/mocks/handlers/comments.ts 20; g "http\.|teamId|requireAdmin\(|delete\(" testing/mocks/handlers/users.ts; g "http\." testing/mocks/handlers/teams.ts; g "equals: email|findFirst|hash\(password|Cookies" testing/mocks/utils.ts; g "ENABLE|worker" testing/mocks/index.ts; g "withCredentials|baseURL" lib/api-client.ts; g "API_URL" config/env.ts; g "close|DrawerContent|useEffect" components/ui/form/form-drawer.tsx 10; g "Welcome|role|<li>" app/routes/app/dashboard.tsx 12; cd ..; g "target|from:|'./src" .eslintrc.cjs 30; grep -rnE "clear\(\)|removeQueries|resetQueries" src --include=*.ts* | grep -v testing
````
<details><summary>result, 15379 chars</summary>

````
lib/api-client.ts:27:    useNotifications.getState().addNotification({
lib/api-client.ts:33:    if (error.response?.status === 401) {
lib/api-client.ts:36:        searchParams.get('redirectTo') || window.location.pathname;
lib/api-client.ts:37:      window.location.href = paths.auth.login.getHref(redirectTo);
lib/auth.tsx:2:import { Navigate, useLocation } from 'react-router';
lib/auth.tsx:24:  email: z.string().min(1, 'Required').email('Invalid email'),
lib/auth.tsx:25:  password: z.string().min(5, 'Required'),
lib/auth.tsx:35:    email: z.string().min(1, 'Required'),
lib/auth.tsx:36:    firstName: z.string().min(1, 'Required'),
lib/auth.tsx:37:    lastName: z.string().min(1, 'Required'),
lib/auth.tsx:38:    password: z.string().min(3, 'Required'),
lib/auth.tsx:43:        teamId: z.string().min(1, 'Required'),
lib/auth.tsx:48:          teamName: z.string().min(1, 'Required'),
lib/auth.tsx:72:  logoutFn: logout,
lib/auth.tsx:84:      <Navigate to={paths.auth.login.getHref(location.pathname)} replace />
lib/authorization.tsx:15:  'comment:delete': (user: User, comment: Comment) => {
lib/authorization.tsx:16:    if (user.role === 'ADMIN') {
lib/authorization.tsx:20:    if (user.role === 'USER' && comment.author?.id === user.id) {
lib/authorization.tsx:55:      policyCheck?: never;
lib/authorization.tsx:59:      policyCheck: boolean;
lib/authorization.tsx:64:  policyCheck,
components/layouts/dashboard-layout.tsx:9:import { useLogout } from '@/lib/auth';
components/layouts/dashboard-layout.tsx:81:  const logout = useLogout({
components/layouts/dashboard-layout.tsx:82:    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
components/layouts/dashboard-layout.tsx:84:  const { checkAccess } = useAuthorization();
components/layouts/dashboard-layout.tsx:88:    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
components/layouts/dashboard-layout.tsx:192:                onClick={() => logout.mutate({})}
components/layouts/dashboard-layout.tsx:194:                Sign Out
components/layouts/auth-layout.tsx:2:import { useEffect } from 'react';
components/layouts/auth-layout.tsx:21:  const navigate = useNavigate();
components/layouts/auth-layout.tsx:23:  useEffect(() => {
components/layouts/auth-layout.tsx:25:      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
components/layouts/auth-layout.tsx:29:  }, [user.data, navigate, redirectTo]);
app/routes/landing.tsx:10:  const navigate = useNavigate();
app/routes/landing.tsx:13:  cons
... [12879 more characters]
````
</details>

**14. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
A='apps/react-vite/'; S=A+'src/'
M=S+'testing/mocks/'
date=S+"utils/format.ts:4 formats with 'MMMM M, YYYY h:mm A': M is the month number, so the day of the month is never shown (5 March reads 'March 3, ...')"
t,f='true','false'
r=[
(t,S+"lib/api-client.ts:24-31 every failed api request adds an error notice with the backend's message or the transport error. On 401 (:33-37) the page reloads at once, which the rule's next sentence covers."),
(t,"No update call or control for comments: "+S+"features/comments/api has only create, get, delete; "+M+"handlers/comments.ts has no PATCH."),
(t,S+"app/routes/landing.tsx:13-18 'Get started' goes to the dashboard if there is a user, else to sign-in; :57 links to the GitHub repository."),
(t,S+"components/ui/notifications/notifications-store.ts:19-35 removes a notice only via dismissNotification (the close button); no timer. The store is in memory, so a page load empties it."),
(t,S+"app/router.tsx:77 '*' loads not-found; "+S+"app/routes/not-found.tsx:7-11 shows '404 - Not Found' and links to '/'."),
(t,S+"lib/authorization.tsx:15-24 allows admins or the author; "+S+"features/comments/components/comments-list.tsx shows DeleteComment only inside that check, its only use."),
(t,S+"lib/auth.tsx:84 and lib/api-client.ts:36-37 pass only the pathname as redirectTo; app/routes/auth/login.tsx:16-21 navigates to it."),
(t,M+"handlers/auth.ts:76-78 sets role USER when joining; the role is printed as is (app/routes/app/dashboard.tsx:13, profile.tsx)."),
(t,S+"components/ui/md-preview/md-preview.tsx:15 runs DOMPurify.sanitize on the parsed markdown; it is used for discussion and comment text."),
(t,S+"app/routes/app/dashboard.tsx:10-30 shows name, role and a list per role."),
(t,"Zod schemas through "+S+"components/ui/form/form.tsx show messages via field-wrapper.tsx and submit only when valid. The registration email has no zod format check (lib/auth.tsx:35); a malformed one is stopped by the browser's type=email validation and its message."),
(t,M+"handlers/teams.ts:9-12 returns all teams without requireAuth; "+S+"app/routes/auth/register.tsx:15-19 fetches them when joining."),
(f,"The backend mock filters by team ("+M+"handlers/discussions.ts:34-46, 97-98), but the app keeps the previous user's data. Query keys carry no user or team ("+S+"features/discussions/api/get-discussions.ts:24, get-discussion.ts:17), and sign-out only sets the user to null (react-query-auth useLogout; components/layouts/dashboard-layout.tsx:81-83), with no reload and no cache clear anywhere. If someone of another team signs in in the same tab, the loaders return the cached data (app/routes/app/discussions/discussions.tsx:20-21, discussion.tsx:24-25), so the old team's list and pages show for up to the 1 min staleTime (lib/react-query.ts:8) and until a refetch replaces them; a discussion page whose refetch fails with 404 keeps the cached data."),
(t,M+"handlers/auth.ts:96,101,120,125 set
... [5490 more characters]
````
<details><summary>result, 20 chars</summary>

````
[13, 35, 38, 40, 46]
````
</details>

I checked all 48 statements against the React Vite app: 43 are true, 5 are false and none are unclear. I judged all of them to be on the right level. I checked by reading the code and didn't run the app or its tests. The results are in `/work/handoff/judge.json`, and nothing in the repository was changed.

**False**

- **13, a team sees only its own discussions:** the mock backend filters by team, but the app keeps cached data after sign-out. If someone from another team signs in in the same tab, the previous team's discussions can show (`features/discussions/api/get-discussions.ts:24`, `app/routes/app/discussions/discussions.tsx:20-21`). This is the most serious one.
- **35, 38 and 40, dates of comments, members and discussions:** all three show the wrong date. `utils/format.ts:4` uses `'MMMM M, YYYY'`, which prints the month number where the day should be, so 5 March reads "March 3".
- **46, lint enforces the one-way code flow:** it does so only in part. `src/config` and `src/testing` aren't covered, and a new feature wouldn't be until someone adds it to the list (`.eslintrc.cjs:52-94`).

**Judgement calls among the true ones**

- **26, notices for successful changes:** registering creates a member but shows no notice. I didn't count registration as one of the operations the sentence means.
- **24 and 27, refused changes:** the mock does refuse to change another team's discussion or delete another user's comment. It still answers with success (200 and an empty result), though.

Paths are relative to `apps/react-vite/src/`, except `.eslintrc.cjs`, which is in `apps/react-vite/`.
