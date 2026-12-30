# 0-3 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "apps/react-vite (template in /work/ursus/template)"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/ursus/template; find . -type f | head -50; cat docs/spec/README.md; cat ci/*; cd /work/bulletproof-react; git status; git log --oneline | head -20; ls -a . apps apps/react-vite; ls docs .github/workflows
````
<details><summary>result, 11690 chars</summary>

````
./skills/ursus-adopt/SKILL.md
./skills/ursus-audit/SKILL.md
./skills/ursus-sync/SKILL.md
./docs/spec/README.md
./ci/spec.markdownlint.json
./ci/check-spec.sh
./ci/github-workflow.yml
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
- Write down what the owner would want to decide
... [9190 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files . | grep -v -e '^public/.*\.svg' | xargs wc -l | sort -n
````
<details><summary>result, 7019 chars</summary>

````
     0 .prettierignore
     0 public/_redirects
     0 src/assets/logo.svg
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
    12 public/favicon.ico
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
    19 public/logo192.png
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
    27 src/feature
... [4519 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in $(git ls-files src/app src/config src/lib src/types src/utils src/hooks src/main.tsx | grep -v __tests__); do echo "=== $f"; cat $f; done
````
<details><summary>result, 28247 chars</summary>

````
=== src/app/index.tsx
import { AppProvider } from './provider';
import { AppRouter } from './router';

export const App = () => {
  return (
    <AppProvider>
      <AppRouter />
    </AppProvider>
  );
};
=== src/app/provider.tsx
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
=== src/app/router.tsx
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
    action: clientAction?.(queryClien
... [25747 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in $(git ls-files src/features | grep -v __tests__); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (38.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/aedd8a89-1053-43ad-8993-f1dbc6c0cf33/tool-results/b6u1ez7h8.txt

Preview (first 2KB):
=== src/features/auth/components/login-form.tsx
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
=== src/features/auth/components/register-form.tsx
import * as React from 'react';
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in src/testing/mocks/*.ts src/testing/mocks/handlers/*.ts src/testing/data-generators.ts mock-server.ts; do echo "=== $f"; cat $f; done
````
<details><summary>result, 24661 chars</summary>

````
=== src/testing/mocks/browser.ts
import { setupWorker } from 'msw/browser';

import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
=== src/testing/mocks/db.ts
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
     
... [22161 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/aedd8a89-1053-43ad-8993-f1dbc6c0cf33/tool-results/b6u1ez7h8.txt",
 "allow_large": true
}
````
<details><summary>result, 45936 chars</summary>

````
1	=== src/features/auth/components/login-form.tsx
2	import { Link, useSearchParams } from 'react-router';
3	
4	import { Button } from '@/components/ui/button';
5	import { Form, Input } from '@/components/ui/form';
6	import { paths } from '@/config/paths';
7	import { useLogin, loginInputSchema } from '@/lib/auth';
8	
9	type LoginFormProps = {
10	  onSuccess: () => void;
11	};
12	
13	export const LoginForm = ({ onSuccess }: LoginFormProps) => {
14	  const login = useLogin({
15	    onSuccess,
16	  });
17	  const [searchParams] = useSearchParams();
18	  const redirectTo = searchParams.get('redirectTo');
19	
20	  return (
21	    <div>
22	      <Form
23	        onSubmit={(values) => {
24	          login.mutate(values);
25	        }}
26	        schema={loginInputSchema}
27	      >
28	        {({ register, formState }) => (
29	          <>
30	            <Input
31	              type="email"
32	              label="Email Address"
33	              error={formState.errors['email']}
34	              registration={register('email')}
35	            />
36	            <Input
37	              type="password"
38	              label="Password"
39	              error={formState.errors['password']}
40	              registration={register('password')}
41	            />
42	            <div>
43	              <Button
44	                isLoading={login.isPending}
45	                type="submit"
46	                className="w-full"
47	              >
48	                Log in
49	              </Button>
50	            </div>
51	          </>
52	        )}
53	      </Form>
54	      <div className="mt-2 flex items-center justify-end">
55	        <div className="text-sm">
56	          <Link
57	            to={paths.auth.register.getHref(redirectTo)}
58	            className="font-medium text-blue-600 hover:text-blue-500"
59	          >
60	            Register
61	          </Link>
62	        </div>
63	      </div>
64	    </div>
65	  );
66	};
67	=== src/features/auth/components/register-form.tsx
68	import * as React from 'react';
69	import { Link, useSearchParams } from 'react-router';
70	
71	import { Button } from '@/components/ui/button';
72	import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
73	import { paths } from '@/config/paths';
74	import { useRegister, registerInputSchema } from '@/lib/auth';
75	import { Team } from '@/types/api';
76	
77	type RegisterFormProps = {
78	  onSuccess: () => void;
79	  chooseTeam: boolean;
80	  setChooseTeam: () => void;
81	  
... [43436 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components; cat layouts/{dashboard,auth,content}-layout.tsx errors/main.tsx seo/head.tsx ui/notifications/{notifications,notification}.tsx ui/notifications/notifications-store.ts ui/dialog/confirmation-dialog/confirmation-dialog.tsx
````
<details><summary>result, 15502 chars</summary>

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
... [13002 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components/ui; cat form/{form,form-drawer,field-wrapper,error,select,switch}.tsx table/{table,pagination}.tsx md-preview/md-preview.tsx link/link.tsx drawer/drawer.tsx
````
<details><summary>result, 23965 chars</summary>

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
... [21465 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; cat docs/application-overview.md docs/security.md docs/error-handling.md docs/deployment.md docs/performance.md; cat README.md apps/react-vite/README.md
````
<details><summary>result, 18373 chars</summary>

````
# 💻 Application Overview

The application is relatively simple. Users can create teams where other users can join, and they start discussions on different topics between each other.

A team is created during the registration if the user didn't choose to join an existing team and the user becomes the admin of it.

[Demo](https://bulletproof-react-app.netlify.app)

## Data model

The application contains the following models:

- User - can have one of these roles:

  - `ADMIN` can:
    - create/edit/delete discussions
    - create/delete all comments
    - delete users
    - edit own profile
  - `USER` - can:
    - edit own profile
    - create/delete own comments

- Team: represents a team that has 1 admin and many users that can participate in discussions between each other.

- Discussion: represents discussions created by team members.

- Comment: represents all the messages in a discussion.

## Get Started

To get started, check the README.md file in the application you want to run.

- [React Vite](../apps/react-vite/README.md)
- [Next.js App Router](../apps/nextjs-app/README.md)
- [Next.js Pages](../apps/nextjs-pages/README.md)
# 🔐 Security

## Auth

NOTE: While managing authentication on the client side is crucial, it is equally vital to implement robust security measures on the server to protect resources. Client-side authentication enhances user experience and complements server-side security measures.

Protecting resources comprises two key components:

### Authentication

Authentication is the process of verifying the identity of a user. In single-page applications (SPAs), the prevalent method of authenticating users is through JSON Web Tokens ([JWT](https://jwt.io/)). When a user logs in or registers, they receive a token that is stored within the application. Subsequently, for each authenticated request, the token is sent in the header or via a cookie along with the request to validate the user's identity and access permissions.

The most secure practice is to store the token in the application state. However, it's important to note that if the user refreshes the application, the token will be reset. That can lead to the loss of the user's authentication status.

That is why tokens need to be stored in a cookie or `localStorage/sessionStorage`.

#### `localStorage` vs cookie for storing tokens

Storing authentication tokens in localStorage can pose a security risk, especially in the context of Cross-Site Scripting ([XSS](https://owasp.org/www-com
... [15873 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json .env.example .env.example-e2e vite.config.ts index.html playwright.config.ts .eslintrc.cjs ../../.github/workflows/react-vite-ci.yml ../../package.json ../../.husky/*; cat e2e/tests/*; 
````
<details><summary>result, 19335 chars</summary>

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
... [16835 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/* features/auth/components/__tests__/* lib/__tests__/* testing/test-utils.tsx testing/setup-tests.ts components/ui/notifications/__tests__/*; cat ../public/_redirects ../public/robots.txt; cd ..; ls -a ../../.claude ../../.claude/*; which lychee markdownlint-cli2
````
<details><summary>result, 14057 chars</summary>

````
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  createDiscussion,
  createUser,
  within,
} from '@/testing/test-utils';

import { default as DiscussionRoute } from '../discussion';

const renderDiscussion = async () => {
  const fakeUser = await createUser();
  const fakeDiscussion = await createDiscussion({ teamId: fakeUser.teamId });

  const utils = await renderApp(<DiscussionRoute />, {
    user: fakeUser,
    path: `/app/discussions/:discussionId`,
    url: `/app/discussions/${fakeDiscussion.id}`,
  });

  await screen.findByText(fakeDiscussion.title);

  return {
    ...utils,
    fakeUser,
    fakeDiscussion,
  };
};

test('should render discussion', async () => {
  const { fakeDiscussion } = await renderDiscussion();
  expect(screen.getByText(fakeDiscussion.body)).toBeInTheDocument();
});

test('should update discussion', async () => {
  const { fakeDiscussion } = await renderDiscussion();

  const titleUpdate = '-Updated';
  const bodyUpdate = '-Updated';

  await userEvent.click(
    screen.getByRole('button', { name: /update discussion/i }),
  );

  const drawer = await screen.findByRole('dialog', {
    name: /update discussion/i,
  });

  const titleField = within(drawer).getByText(/title/i);
  const bodyField = within(drawer).getByText(/body/i);

  const newTitle = `${fakeDiscussion.title}${titleUpdate}`;
  const newBody = `${fakeDiscussion.body}${bodyUpdate}`;

  // replacing the title with the new title
  await userEvent.type(titleField, newTitle);

  // appending updated to the body
  await userEvent.type(bodyField, bodyUpdate);

  const submitButton = within(drawer).getByRole('button', {
    name: /submit/i,
  });

  await userEvent.click(submitButton);

  await waitFor(() => expect(drawer).not.toBeInTheDocument());

  expect(
    await screen.findByRole('heading', { name: newTitle }),
  ).toBeInTheDocument();
  expect(await screen.findByText(newBody)).toBeInTheDocument();
});

test(
  'should create and delete a comment on the discussion',
  async () => {
    await renderDiscussion();

    const comment = 'Hello World';

    await userEvent.click(
      screen.getByRole('button', { name: /create comment/i }),
    );

    const drawer = await screen.findByRole('dialog', {
      name: /create comment/i,
    });

    const bodyField = await within(drawer).findByText(/body/i);

    await userEvent.type(bodyField, comment);

    const submitButton = await within(drawer).findByRole('button', {
      name: /submit/i,
    });

    awai
... [11557 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/docs; cat project-structure.md api-layer.md state-management.md testing.md components-and-styling.md project-standards.md
````
<details><summary>result, 27564 chars</summary>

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
... [25064 more characters]
````
</details>

Everything is read, including the handlers, tests and docs. Now I'm creating the `spec` branch, adding the setup, and writing the spec.


**14. Bash** 
````
cd /work/bulletproof-react && git checkout -q -b spec && mkdir -p docs/spec ci .github/workflows && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && python3 -I - <<'E'
s=open('ci/github-workflow.yml').read()
s=s.replace("# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.\n","# The spec in docs/spec describes apps/react-vite; the other apps are variants of it.\n")
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md"')
open('.github/workflows/spec.yml','w').write(s)
a=open('AGENTS.md').read()
a=a.replace("# AGENTS.md\n\n","# AGENTS.md\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n\n",1)
open('AGENTS.md','w').write(a)
E
git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up the spec and its check

The spec describes apps/react-vite, so only that folder counts as code.

Spec: none (setup)
mkdir -p docs/spec/product docs/spec/technical
cat > docs/spec/product/general.md <<'E'
# The whole product

A collaboration platform on which the members of a team discuss topics.

## Goals

As a team I want one shared place for our discussions, so that what we say about a topic stays together.

## Rules

### A person is a member of one team and is an admin or a user

Who starts a team is its admin.
Who joins an existing team is a user.
The product offers no way to change a role or to move to another team.

### A member sees the discussions and members of their own team only

Nothing of another team's discussions or member list is shown to them.

### Without an account only the public pages and the list of team names are open

The public pages are the start page, registration, login and the page for unknown addresses.
The list of teams is needed to join one.
Everything under the application itself asks for a login first.

### The server decides what somebody may do

Hiding a button is a convenience and protects nothing.
The server refuses what a person may not do, also when the request doesn't come from this application.

### What people write is shown as formatted text without anything that runs

The text of discussions and comments may use Markdown.
Scripts and other active content in it are removed before it is shown.

### Every failed request is reported with the server's message

A notice with the title "Error" shows what the server said, or what went wrong with the connection.

### A successful change is confirmed with a notice

This holds for creating, changing and deleting discussions, comments, members and one's own profile.
Notices stay until the person closes them.

### Deleting asks for con
... [9196 more characters]
````
<details><summary>result, 294 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
?? docs/spec/open.md
?? docs/spec/product/
?? docs/spec/technical/
````
</details>

Now the proof-reading pass: checking the most specific sentences against the code again.


**15. Bash** 
````
python3 -I - <<'E'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
p='docs/spec/product/'
sub(p+'general.md','### A member sees the discussions and members of their own team only','### Discussions and members stay within their team')
sub(p+'general.md','Notices stay until the person closes them.','Notices stay until the person closes them or the page is loaded anew.')
sub(p+'accounts.md','It ends when the person signs out or their account no longer exists.','It ends when the person signs out, their account no longer exists, or the browser ends its session.')
sub(p+'members.md','### Only an admin gets the list of members','### Only an admin sees the list of members')
sub(p+'profile.md',"Role and team are shown or implied but can't be changed.","Role and team can't be changed there.")
o='docs/spec/open.md'
sub(o,'## A member sees the discussions and members of their own team only','## Discussions and members stay within their team')
s=open(o).read()
a=s.index('## The list shows ten discussions per page'); b=s.index('## Goals, constraints')
s=s[:a]+s[b:]
s=s.replace('## A person can change their first name','''## Only an admin sees the list of members

The application hides the list from users, but the server gives it, with all email addresses, to any member of the team who asks.
Should the server refuse users (fix), or may every member know who is in the team?

## A person can change their first name''',1)
open(o,'w').write(s)
E
sh ci/check-spec.sh main; grep -c '^## ' docs/spec/open.md
git add docs/spec && git commit -qm "Write the first spec for apps/react-vite

Code: none (first spec)
CODE='apps/react-vite :!*.md' sh ci/check-spec.sh main; git status --short; git log --stat --oneline main..HEAD
````
<details><summary>result, 1343 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
11
The check can't run: no file counts as code (CODE is "apps/react-vite :!*.md")
e969f22 Write the first spec for apps/react-vite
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
4420ed4 Set up the spec and its check
 .github/workflows/spec.yml | 17 ++++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 136 insertions(+)
````
</details>

The check fails with my `CODE` setting, which CI uses too, so I'm finding out why.


**16. Bash** 
````
cd /work/bulletproof-react; git ls-files -- apps/react-vite | wc -l; git ls-files -- apps/react-vite ':!*.md' ':!docs/spec' | wc -l; git ls-files -- . ':!*.md' ':!docs/spec' | wc -l; sh -c 'set -uf; CODE="apps/react-vite :!*.md"; printf "[%s]\n" $CODE'; CODE='apps/react-vite :!*.md' sh -x ci/check-spec.sh main 2>&1 | grep -A3 'ls-files'
````
<details><summary>result, 250 chars</summary>

````
168
0
522
[apps/react-vite]
[:!*.md]
+ git ls-files -- apps/react-vite :!*.md :!docs/spec
+ [ -n  ]
+ stop no file counts as code (CODE is "apps/react-vite :!*.md")
+ echo The check can't run: no file counts as code (CODE is "apps/react-vite :!*.md")
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react; git --version; for e in "apps/react-vite :!docs/spec" "apps/react-vite :!*.md" "apps/react-vite/ :!*.md :!docs/spec" ":(glob)apps/react-vite/** :!*.md :!docs/spec" "apps/react-vite/* :!*.md :!docs/spec"; do set -f; printf '%s -> ' "$e"; git ls-files -- $e | wc -l; printf 'diff: '; git diff --name-only $(git rev-list --max-parents=0 HEAD) HEAD -- $e | wc -l; done
````
<details><summary>result, 254 chars</summary>

````
git version 2.43.0
apps/react-vite :!docs/spec -> 168
diff: 0
apps/react-vite :!*.md -> 0
diff: 0
apps/react-vite/ :!*.md :!docs/spec -> 0
diff: 0
:(glob)apps/react-vite/** :!*.md :!docs/spec -> 0
diff: 0
apps/react-vite/* :!*.md :!docs/spec -> 0
diff: 0
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react; set -f; for e in "apps/react-vite :(exclude,glob)**/*.md" "apps/react-vite :!apps/react-vite/*.md" "apps/react-vite :!apps/react-vite/README.md" ". :!apps/nextjs-app :!apps/nextjs-pages :!ci :!docs :!.github :!.claude :!*.md"; do printf '%s -> ' "$e"; git ls-files -- $e ':!docs/spec' | wc -l; done; git ls-files apps/react-vite | grep -c '\.md$'
````
<details><summary>result, 230 chars</summary>

````
apps/react-vite :(exclude,glob)**/*.md -> 168
apps/react-vite :!apps/react-vite/*.md -> 167
apps/react-vite :!apps/react-vite/README.md -> 167
. :!apps/nextjs-app :!apps/nextjs-pages :!ci :!docs :!.github :!.claude :!*.md -> 171
1
````
</details>

**19. Bash** 
````
sed -i 's#CODE: "apps/react-vite :!\*.md"#CODE: "apps/react-vite :!apps/react-vite/*.md"\n# The path is repeated in the exclude because git lists nothing for "apps/react-vite :!*.md".#' .github/workflows/spec.yml && sed -i '/^# The path is repeated/{s/^/          /}' .github/workflows/spec.yml && cat .github/workflows/spec.yml && spec=$(git rev-parse HEAD) && git reset -q --soft main && git reset -q && git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up the spec and its check

The spec describes apps/react-vite, so only that folder counts as code.

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result, 496 chars</summary>

````
sed: -e expression #1, char 85: unknown option to `s'
exit 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
The code changed and docs/spec didn't. Bring them together, or say in the commit message `Spec: none (<reason>)`:
exit 1
e969f22 Write the first spec for apps/react-vite
4420ed4 Set up the spec and its check
````
</details>

**20. Bash** 
````
python3 -I - <<'E'
f='.github/workflows/spec.yml'; s=open(f).read()
a='          CODE: "apps/react-vite :!*.md"'
assert a in s
s=s.replace(a,'          # the folder is repeated in the exclude: git lists nothing for "apps/react-vite :!*.md"\n          CODE: "apps/react-vite :!apps/react-vite/*.md"')
open(f,'w').write(s)
E
cat .github/workflows/spec.yml; git reset -q --soft main && git reset -q && git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up the spec and its check

The spec describes apps/react-vite, so only that folder counts as code.

Spec: none (setup)

Code: none (first spec)
export CODE='apps/react-vite :!apps/react-vite/*.md'; sh ci/check-spec.sh main; echo "exit $?"
git checkout -q -b tmp-check && echo '// x' >> apps/react-vite/src/main.tsx && git commit -qam probe && sh ci/check-spec.sh spec; echo "exit $?"; git checkout -q spec && git branch -qD tmp-check; git status --short; git log --stat --oneline main..HEAD
````
<details><summary>result, 2281 chars</summary>

````
# The spec in docs/spec describes apps/react-vite; the other apps are variants of it.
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
          # the folder is repeated in the exclude: git lists nothing for "apps/react-vite :!*.md"
          CODE: "apps/react-vite :!apps/react-vite/*.md"
🔍 0 Total (in 1ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
The code changed and docs/spec didn't. Bring them together, or say in the commit message `Spec: none (<reason>)`:
exit 1
e4010b2 Write the first spec for apps/react-vite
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
50e30bf Set up the spec and its check
 .github/workflows/spec.yml | 18 ++++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 137 insertions(+)
````
</details>

The first spec for `apps/react-vite` is committed on branch `spec` (not pushed): start in `docs/spec/open.md`, where 10 possible faults and 1 list of guesses await you; CI stays red until then.
- **Most urgent:** users can make themselves admin, teams can reach each other's comments, and dates show the month number as the day.
- **Described:** accounts, discussions, comments, members, profile, navigation and the technical ground; not described: the other two apps (as you asked), UI components, Storybook and generators.
- **Proof-reading:** 4 of 20 sentences were wrong (who can get the member list, how long notices and logins last, what the profile shows); I corrected them and asked about the member list.
- **Unsure:** all goals and constraints are guesses; nothing was run, so I couldn't check whether editing a discussion moves it to the end of the "oldest first" list.
- **Other faults, not in `open.md`:** "Next" jumps to the last page; the list can show an old title after an edit; comments that fail to load show as "No Comments Found"; logging in again loses the list's page number.
- **Docs:** `AGENTS.md` promises token refresh and Sentry, which I didn't find in the code.
- **Check:** ursus' script finds no code with `CODE="apps/react-vite :!*.md"`, so CI and local runs need `"apps/react-vite :!apps/react-vite/*.md"`; with that, only the open questions fail on the spec commits.
