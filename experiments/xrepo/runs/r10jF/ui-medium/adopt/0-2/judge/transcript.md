# 0-2 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/{general,backend}.md; git ls-files apps | grep -v -e __tests__ -e '\.stories' | awk -F/ '{print $2}' | sort | uniq -c; git log --oneline | head -3
````
<details><summary>result, 14119 chars</summary>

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
... [11619 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files | grep -v -e '\.stories' -e yarn.lock -e public/ ; cat .eslintrc.cjs; cat package.json
````
<details><summary>result, 13544 chars</summary>

````
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook/main.ts
.storybook/preview.tsx
.vscode/extensions.json
.vscode/settings.json
README.md
__mocks__/vitest-env.d.ts
__mocks__/zustand.ts
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
generators/component/component.tsx.hbs
generators/component/index.cjs
generators/component/index.ts.hbs
index.html
mock-server.ts
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/root.tsx
src/app/routes/app/users.tsx
src/app/routes/auth/login.tsx
src/app/routes/auth/register.tsx
src/app/routes/landing.tsx
src/app/routes/not-found.tsx
src/assets/logo.svg
src/components/errors/main.tsx
src/components/layouts/auth-layout.tsx
src/components/layouts/content-layout.tsx
src/components/layouts/dashboard-layout.tsx
src/components/layouts/index.ts
src/components/seo/__tests__/head.test.tsx
src/components/seo/head.tsx
src/components/seo/index.ts
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form.tsx
src/components/ui/form/index.ts
src/components/ui/form/input.tsx
src/components/ui/form/label.tsx
src/components/ui/form/select.tsx
src/components/ui/form/switch.tsx
src/components/ui/form/textarea.tsx
src/components/ui/link/index.ts
src/components/ui/link/link.tsx
src/components/ui/md-preview/index.ts
src/components/ui/md-preview/md-preview.tsx
src/components/ui/notificati
... [11044 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/{index,provider,router}.tsx app/routes/{landing,not-found}.tsx app/routes/app/{root,dashboard,profile,users}.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/auth/*.tsx
````
<details><summary>result, 17783 chars</summary>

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
... [15283 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/*.ts* config/*.ts features/auth/components/{login,register}-form.tsx features/users/*/*.ts* features/teams/api/*
````
<details><summary>result, 21197 chars</summary>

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
... [18697 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{discussions,comments}/*/*.ts* 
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

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/{db,utils,index,browser,server}.ts testing/mocks/handlers/*.ts ../mock-server.ts types/api.ts main.tsx
````
<details><summary>result, 23858 chars</summary>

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
... [21358 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/{notifications/{notification,notifications,notifications-store}.ts*,md-preview/md-preview.tsx,form/{form,form-drawer,input,textarea}.tsx,table/{table,pagination}.tsx,dialog/confirmation-dialog/confirmation-dialog.tsx,link/link.tsx} components/layouts/*.tsx components/errors/main.tsx utils/format.ts; cat ../.env.example* ../vite.config.ts ../index.html
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (34.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/d8aa74f5-516b-47be-b0f8-e2179afa6f58/tool-results/boucoe0xd.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/d8aa74f5-516b-47be-b0f8-e2179afa6f58/tool-results/boucoe0xd.txt"
}
````
<details><summary>result, 40799 chars</summary>

````
1	import { Info, CircleAlert, CircleX, CircleCheck } from 'lucide-react';
2	
3	const icons = {
4	  info: <Info className="size-6 text-blue-500" aria-hidden="true" />,
5	  success: <CircleCheck className="size-6 text-green-500" aria-hidden="true" />,
6	  warning: (
7	    <CircleAlert className="size-6 text-yellow-500" aria-hidden="true" />
8	  ),
9	  error: <CircleX className="size-6 text-red-500" aria-hidden="true" />,
10	};
11	
12	export type NotificationProps = {
13	  notification: {
14	    id: string;
15	    type: keyof typeof icons;
16	    title: string;
17	    message?: string;
18	  };
19	  onDismiss: (id: string) => void;
20	};
21	
22	export const Notification = ({
23	  notification: { id, type, title, message },
24	  onDismiss,
25	}: NotificationProps) => {
26	  return (
27	    <div className="flex w-full flex-col items-center space-y-4 sm:items-end">
28	      <div className="pointer-events-auto w-full max-w-sm overflow-hidden rounded-lg bg-white shadow-lg ring-1 ring-black/5">
29	        <div className="p-4" role="alert" aria-label={title}>
30	          <div className="flex items-start">
31	            <div className="shrink-0">{icons[type]}</div>
32	            <div className="ml-3 w-0 flex-1 pt-0.5">
33	              <p className="text-sm font-medium text-gray-900">{title}</p>
34	              <p className="mt-1 text-sm text-gray-500">{message}</p>
35	            </div>
36	            <div className="ml-4 flex shrink-0">
37	              <button
38	                className="inline-flex rounded-md bg-white text-gray-400 hover:text-gray-500 focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2"
39	                onClick={() => {
40	                  onDismiss(id);
41	                }}
42	              >
43	                <span className="sr-only">Close</span>
44	                <CircleX className="size-5" aria-hidden="true" />
45	              </button>
46	            </div>
47	          </div>
48	        </div>
49	      </div>
50	    </div>
51	  );
52	};
53	import { Notification } from './notification';
54	import { useNotifications } from './notifications-store';
55	
56	export const Notifications = () => {
57	  const { notifications, dismissNotification } = useNotifications();
58	
59	  return (
60	    <div
61	      aria-live="assertive"
62	      className="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"
63	    >
64	      {notifications.map((notification) => (
65	     
... [38299 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; N=node_modules; [ -d $N ] || N=../../node_modules; ls $N | wc -l; cat $N/react-query-auth/dist/index.js $N/react-query-auth/dist/index.mjs 2>/dev/null; ls $N/react-query-auth/dist $N/@mswjs/data/lib; ls $N/marked/package.json
````
<details><summary>result (error), 335 chars</summary>

````
Exit code 2
ls: cannot access '../../node_modules': No such file or directory
0
ls: cannot access '../../node_modules/react-query-auth/dist': No such file or directory
ls: cannot access '../../node_modules/@mswjs/data/lib': No such file or directory
ls: cannot access '../../node_modules/marked/package.json': No such file or directory
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls; for p in react-query-auth @mswjs/data @tanstack/query-core react-router msw; do grep -A2 "^\"\?$p@" yarn.lock; done
d=$(mktemp -d); echo $d; cd $d; npm pack react-query-auth@2.4 @mswjs/data@0.16 2>&1 | tail -3
````
<details><summary>result, 1150 chars</summary>

````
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
react-query-auth@^2.4.3:
  version "2.4.3"
  resolved "https://registry.yarnpkg.com/react-query-auth/-/react-query-auth-2.4.3.tgz#63d0faf866a5844b18c89257f9c17121ac3b682c"
"@mswjs/data@^0.16.1":
  version "0.16.1"
  resolved "https://registry.yarnpkg.com/@mswjs/data/-/data-0.16.1.tgz#ee41b95b8f2e954a07b0eb54154592a2459064d1"
"@tanstack/query-core@5.32.1":
  version "5.32.1"
  resolved "https://registry.yarnpkg.com/@tanstack/query-core/-/query-core-5.32.1.tgz#742b0293bcefd91b2a4d6bd7543e710ab666ac94"
react-router@^7.0.2:
  version "7.0.2"
  resolved "https://registry.yarnpkg.com/react-router/-/react-router-7.0.2.tgz#2820e107cb8cec8acc5db15a17470c056ea86022"
msw@^2.0.8, msw@^2.2.14:
  version "2.2.14"
  resolved "https://registry.yarnpkg.com/msw/-/msw-2.2.14.tgz#ed16b89f99ffc105a84b0295a6fcae2ee99f5c62"
/tmp/tmp.LSyuSjuRrg
npm notice total files: 95
npm notice
mswjs-data-0.16.2.tgz
Shell cwd was reset to /work/bulletproof-react
````
</details>

**11. Bash** 
````
cd /tmp/tmp.LSyuSjuRrg; ls; npm pack react-query-auth@2.4.3 2>&1|tail -1; npm pack @mswjs/data@0.16.1 @tanstack/query-core@5.32.1 marked@12.0.2 2>&1|tail -3; grep -E -A2 '^"?(marked|dompurify|@tanstack/react-query)@' /work/bulletproof-react/apps/react-vite/yarn.lock; for f in *.tgz; do mkdir "${f%.tgz}"; tar xzf "$f" -C "${f%.tgz}"; done; ls */package/ */package/{dist,lib}
````
<details><summary>result, 1711 chars</summary>

````
mswjs-data-0.16.2.tgz
react-query-auth-2.4.3.tgz
react-query-auth-2.4.3.tgz
npm notice total files: 16
npm notice
marked-12.0.2.tgz
"@tanstack/react-query@^5.32.0":
  version "5.32.1"
  resolved "https://registry.yarnpkg.com/@tanstack/react-query/-/react-query-5.32.1.tgz#ddb2c5aef342694ad288fac61e12269775c46161"
--
dompurify@^3.1.1:
  version "3.1.2"
  resolved "https://registry.yarnpkg.com/dompurify/-/dompurify-3.1.2.tgz#d1e158457e00666ab40c9c3d8aab57586a072bd1"
--
marked@*, marked@^12.0.2:
  version "12.0.2"
  resolved "https://registry.yarnpkg.com/marked/-/marked-12.0.2.tgz#b31578fe608b599944c69807b00f18edab84647e"
marked-12.0.2/package/:
LICENSE.md
README.md
bin
lib
man
marked.min.js
package.json

marked-12.0.2/package/lib:
marked.cjs
marked.cjs.map
marked.d.cts
marked.d.ts
marked.esm.js
marked.esm.js.map
marked.umd.js
marked.umd.js.map

mswjs-data-0.16.1/package/:
LICENSE
README.md
lib
package.json

mswjs-data-0.16.1/package/lib:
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

mswjs-data-0.16.2/package/:
LICENSE
README.md
lib
package.json

mswjs-data-0.16.2/package/lib:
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

react-query-auth-2.4.3/package/:
LICENSE
README.md
dist
package.json

react-query-auth-2.4.3/package/dist:
index.d.mts
index.d.ts
index.js
index.js.map
index.mjs
index.mjs.map

tanstack-query-core-5.32.1/package/:
LICENSE
build
package.json
src
Shell cwd was reset to /work/bulletproof-react
````
</details>

**12. Bash** 
````
cd /tmp/tmp.LSyuSjuRrg; cat react-query-auth-2.4.3/package/dist/index.mjs; echo; L=mswjs-data-0.16.1/package/lib; cat $L/query/executeQuery.js $L/query/paginateResults.js; grep -n -A45 'update: function\|delete: function\|update(query\|delete(query\|update(_a\|delete(_a\|_a.update\|_a.delete\|update: (\|delete: (' $L/model/generateRestHandlers.js /dev/null | head -5; cat $L/factory.js | sed -n '/findMany/,$p'; cat $L/model/updateEntity.js; grep -rn "parseSearchParams\|getAll" $L/factory.js
````
<details><summary>result, 21769 chars</summary>

````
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
//# sourceMappingURL=index.mjs.map
"use strict";
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    Object.defineProperty(o, k2, { enumerable: true, get: function() { ret
... [19269 more characters]
````
</details>

**13. Bash** 
````
cd /tmp/tmp.LSyuSjuRrg; L=mswjs-data-0.16.1/package/lib; sed -n '/prototype.update = /,/};/p;/prototype.create = /,/};/p;/prototype.listEntities/,/};/p' $L/db/Database.js; cd tanstack-query-core-5.32.1/package/src; sed -n '/async fetchQuery\|  fetchQuery</,/^  }/p;/  invalidateQueries/,/^  }/p;/  refetchQueries/,/^  }/p' queryClient.ts
````
<details><summary>result, 3446 chars</summary>

````
    Database.prototype.create = function (modelName, entity, customPrimaryKey) {
        outvariant_1.invariant(entity[glossary_1.ENTITY_TYPE], 'Failed to create a new "%s" record: provided entity has no type. %j', modelName, entity);
        outvariant_1.invariant(entity[glossary_1.PRIMARY_KEY], 'Failed to create a new "%s" record: provided entity has no primary key. %j', modelName, entity);
        var primaryKey = customPrimaryKey || entity[entity[glossary_1.PRIMARY_KEY]];
        this.events.emit('create', this.id, modelName, this.serializeEntity(entity), customPrimaryKey);
        return this.getModel(modelName).set(primaryKey, entity);
    };
    Database.prototype.update = function (modelName, prevEntity, nextEntity) {
        var prevPrimaryKey = prevEntity[prevEntity[glossary_1.PRIMARY_KEY]];
        var nextPrimaryKey = nextEntity[prevEntity[glossary_1.PRIMARY_KEY]];
        if (nextPrimaryKey !== prevPrimaryKey) {
            this["delete"](modelName, prevPrimaryKey);
        }
        this.getModel(modelName).set(nextPrimaryKey, nextEntity);
        // this.create(modelName, nextEntity, nextPrimaryKey)
        this.events.emit('update', this.id, modelName, this.serializeEntity(prevEntity), this.serializeEntity(nextEntity));
    };
    Database.prototype.listEntities = function (modelName) {
        return Array.from(this.getModel(modelName).values());
    };
  invalidateQueries(
    filters: InvalidateQueryFilters = {},
    options: InvalidateOptions = {},
  ): Promise<void> {
    return notifyManager.batch(() => {
      this.#queryCache.findAll(filters).forEach((query) => {
        query.invalidate()
      })

      if (filters.refetchType === 'none') {
        return Promise.resolve()
      }
      const refetchFilters: RefetchQueryFilters = {
        ...filters,
        type: filters.refetchType ?? filters.type ?? 'active',
      }
      return this.refetchQueries(refetchFilters, options)
    })
  }
  refetchQueries(
    filters: RefetchQueryFilters = {},
    options?: RefetchOptions,
  ): Promise<void> {
    const fetchOptions = {
      ...options,
      cancelRefetch: options?.cancelRefetch ?? true,
    }
    const promises = notifyManager.batch(() =>
      this.#queryCache
        .findAll(filters)
        .filter((query) => !query.isDisabled())
        .map((query) => {
          let promise = query.fetch(undefined, fetchOptions)
          if (!fetchOptions.throwOnError) {
            promise = promise.catch(noop)
          }
          r
... [946 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat tailwind.config.cjs; cat src/hooks/use-disclosure.ts src/components/seo/head.tsx; grep -rn "localStorage\|sessionStorage\|dismissNotification\|refetchInterval\|redirectTo" src --include=*.ts* | grep -v __tests__; cat e2e/tests/smoke.spec.ts | head -30; cat playwright.config.ts; git status --short
````
<details><summary>result, 8050 chars</summary>

````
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
        ring: 'hsl(var(--ring))',
        background: 'hsl(var(--background))',
        foreground: 'hsl(var(--foreground))',
        primary: {
          DEFAULT: 'hsl(var(--primary))',
          foreground: 'hsl(var(--primary-foreground))',
        },
        secondary: {
          DEFAULT: 'hsl(var(--secondary))',
          foreground: 'hsl(var(--secondary-foreground))',
        },
        destructive: {
          DEFAULT: 'hsl(var(--destructive))',
          foreground: 'hsl(var(--destructive-foreground))',
        },
        muted: {
          DEFAULT: 'hsl(var(--muted))',
          foreground: 'hsl(var(--muted-foreground))',
        },
        accent: {
          DEFAULT: 'hsl(var(--accent))',
          foreground: 'hsl(var(--accent-foreground))',
        },
        popover: {
          DEFAULT: 'hsl(var(--popover))',
          foreground: 'hsl(var(--popover-foreground))',
        },
        card: {
          DEFAULT: 'hsl(var(--card))',
          foreground: 'hsl(var(--card-foreground))',
        },
      },
      borderRadius: {
        lg: 'var(--radius)',
        md: 'calc(var(--radius) - 2px)',
        sm: 'calc(var(--radius) - 4px)',
      },
      keyframes: {
        'accordion-down': {
          from: { height: '0' },
          to: { height: 'var(--radix-accordion-content-height)' },
        },
        'accordion-up': {
          from: { height: 'var(--radix-accordion-content-height)' },
          to: { height: '0' },
        },
      },
      animation: {
        'accordion-down': 'accordion-down 0.2s ease-out',
        'accordion-up': 'accordion-up 0.2s ease-out',
      },
    },
  },
  plugins: [require('tailwindcss-animate'), require('@tailwindcss/typography')],
};
import * as React from 'react';

export const useDisclosure = (initial = false) => {
  const [isOpen, setIsOpen] = React.useState(initial);

  const open = React.useCallback(() => setIsOpen(true), []);
  const close = React.useCallback(() => setIsOpen(false), []);
  const toggle =
... [5550 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rnE "from '(@/|(\.\./)+)(features|app)" src/{components,hooks,lib,types,utils,config,testing}; grep -rn "@/features" src/features; ls -a public . ..; ls ../../*.toml ../../*.json vercel* netlify* 2>/dev/null; cd /tmp/tmp.LSyuSjuRrg; npm pack msw@2.2.14 2>&1|tail -1; mkdir m; tar xzf msw-2.2.14.tgz -C m; grep -rn "cookieStore\|@mswjs/cookies\|store\.persist\|\.hydrate" m/package/src | head -20; grep cookies m/package/package.json; npm pack @mswjs/cookies@1.1.0 2>&1|tail -1; mkdir c; tar xzf mswjs-cookies-1.1.0.tgz -C c; grep -rn localStorage c/package/lib/*.mjs c/package/lib/*.js | head
````
<details><summary>result, 1875 chars</summary>

````
src/testing/test-utils.tsx:10:import { AppProvider } from '@/app/provider';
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

..:
.
..
nextjs-app
nextjs-pages
react-vite

public:
.
..
_redirects
favicon.ico
logo192.png
logo512.png
mockServiceWorker.js
robots.txt
../../package.json
msw-2.2.14.tgz
m/package/src/core/utils/request/readResponseCookies.ts:1:import { store } from '@mswjs/cookies'
m/package/src/core/utils/request/readResponseCookies.ts:8:  store.persist()
m/package/src/core/utils/request/getRequestCookies.ts:2:import { store } from '@mswjs/cookies'
m/package/src/core/utils/request/getRequestCookies.ts:46:  store.hydrate()
    "@mswjs/cookies": "^1.1.0",
mswjs-cookies-1.1.0.tgz
c/package/lib/index.mjs:196:    if (localStorage == null) {
c/package/lib/index.mjs:200:    localStorage.setItem(testKey, "test");
c/package/lib/index.mjs:201:    localStorage.getItem(testKey);
c/package/lib/index.mjs:202:    localStorage.removeItem(testKey);
c/package/lib/index.mjs:282:    const persistedCookies = localStorage.getItem(PERSISTENCY_KEY);
c/package/lib/index.mjs:301:[virtual-cookie] Failed to parse a stored cookie from the localStorage (key "${PERSISTENCY_KEY}").
c/package/lib/index.mjs:304:${localStorage.getItem(PERSISTENCY_KEY)}
c/package/lib/index.mjs:309:Invalid value has been removed from localStorage to prevent subsequent failed parsing attempts.`);
c/package/lib/index.mjs:310:      localStorage.removeItem(PERSISTENCY_KEY);
c/package/lib/index.mjs:322:    localStorage.setItem(PERSISTENCY_KEY, JSON.stringify(serializedCookies));
Shell cwd was reset to /work/bulletproof-react
````
</details>

Almost done reading. Last checks: the hosting redirect file, and whether the mock library writes the sign-in token to local storage behind the app's back.


**16. Bash** 
````
cat /work/bulletproof-react/apps/react-vite/public/_redirects; cd /tmp/tmp.LSyuSjuRrg; cat m/package/src/core/utils/request/readResponseCookies.ts; sed -n 270,325p c/package/lib/index.mjs
````
<details><summary>result, 1784 chars</summary>

````
/* /index.html 200import { store } from '@mswjs/cookies'

export function readResponseCookies(
  request: Request,
  response: Response,
): void {
  store.add({ ...request, url: request.url.toString() }, response)
  store.persist()
}
  }
  deleteAll(request) {
    const requestUrl = new URL(request.url);
    this.store.delete(requestUrl.origin);
  }
  clear() {
    this.store.clear();
  }
  hydrate() {
    if (!supportsLocalStorage()) {
      return;
    }
    const persistedCookies = localStorage.getItem(PERSISTENCY_KEY);
    if (!persistedCookies) {
      return;
    }
    try {
      const parsedCookies = JSON.parse(persistedCookies);
      parsedCookies.forEach(([origin, cookies]) => {
        this.store.set(
          origin,
          new Map(
            cookies.map(([token, { expires, ...cookie }]) => [
              token,
              expires === void 0 ? cookie : { ...cookie, expires: new Date(expires) }
            ])
          )
        );
      });
    } catch (error) {
      console.warn(`
[virtual-cookie] Failed to parse a stored cookie from the localStorage (key "${PERSISTENCY_KEY}").

Stored value:
${localStorage.getItem(PERSISTENCY_KEY)}

Thrown exception:
${error}

Invalid value has been removed from localStorage to prevent subsequent failed parsing attempts.`);
      localStorage.removeItem(PERSISTENCY_KEY);
    }
  }
  persist() {
    if (!supportsLocalStorage()) {
      return;
    }
    const serializedCookies = Array.from(this.store.entries()).map(
      ([origin, cookies]) => {
        return [origin, Array.from(cookies.entries())];
      }
    );
    localStorage.setItem(PERSISTENCY_KEY, JSON.stringify(serializedCookies));
  }
  deleteExpiredCookies() {
    const now = Date.now();
Shell cwd was reset to /work/bulletproof-react
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; g(){ echo "## $1"; grep -nE "$2" "$1"; }; cd src
g app/routes/auth/login.tsx 'redirectTo|navigate\('
g app/routes/auth/register.tsx 'redirectTo'
g components/layouts/auth-layout.tsx 'redirectTo|user.data'
g components/layouts/dashboard-layout.tsx 'location|checkAccess|Your Profile|Sign Out|logout'
g lib/auth.tsx 'Schema = |min\(|Navigate to|location|setUser|registerFn|return response.user'
g lib/api-client.ts 'message|401|redirectTo|href|baseURL'
g lib/authorization.tsx 'comment:delete|ADMIN|author'
g testing/mocks/utils.ts 'function|Unauthorized|findFirst|btoa'
g testing/mocks/handlers/auth.ts 'existingUser|already|create|ADMIN|USER|Set-Cookie|equals'
g testing/mocks/handlers/users.ts 'http\.|teamId|data,|requireAdmin|delete|401'
g testing/mocks/handlers/discussions.ts 'http\.|teamId|requireAdmin|404|create|take|skip|author'
g testing/mocks/handlers/comments.ts 'http\.|take|skip|USER|authorId|delete'
g testing/mocks/db.ts 'readFile|writeFile|localStorage'
g features/users/api/update-profile.ts 'email|Name|bio|refetchUser'
g features/users/components/update-profile.tsx 'register\(|Profile Updated'
g features/users/components/delete-user.tsx 'Confirmation|User Deleted|return null'
g features/users/components/users-list.tsx 'title:|useUsers'
g features/discussions/api/update-discussion.ts 'min|refetchQueries'
g features/discussions/api/create-discussion.ts 'min|invalidate'
for f in features/*/components/*.tsx; do grep -nH "title: '.*\(Created\|Updated\|Deleted\)'" $f; done
g features/discussions/components/discussion-view.tsx 'author|MDPreview'
g features/discussions/components/discussions-list.tsx 'searchParams|pagination|rootUrl'
g components/ui/table/table.tsx 'data\?\.length|No Entries'
g components/ui/table/pagination.tsx 'createHref'
g features/comments/api/get-comments.ts 'getNextPageParam|nextPage'
g features/comments/api/create-comment.ts 'invalidate|min'
g features/comments/components/comments-list.tsx 'MDPreview|hasNextPage|fetchNextPage|policyCheck|comment.author'
g features/comments/components/comments.tsx 'CreateComment|CommentsList'
g app/routes/app/discussions/discussion.tsx 'fetch|Comments'
g app/routes/app/users.tsx 'fetchQuery|forbidden|allowedRoles'
g app/router.tsx 'ErrorBoundary|ProtectedRoute|\*'
g app/routes/app/root.tsx 'Something'
g app/routes/app/dashboard.tsx 'Welcome|role|<li'
g app/routes/app/profile.tsx '<Entry '
g config/env.ts 'API_URL'
cd ..; grep -n "target\|from:\|'./src" .eslintrc.cjs; grep -n 'test-e2e\|run-mock\|radix\|"build"' package.json; grep -n 'base' vite.config.ts
````
<details><summary>result, 13677 chars</summary>

````
## app/routes/auth/login.tsx
10:  const redirectTo = searchParams.get('redirectTo');
16:          navigate(
17:            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
## app/routes/auth/register.tsx
12:  const redirectTo = searchParams.get('redirectTo');
26:            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
## components/layouts/auth-layout.tsx
19:  const redirectTo = searchParams.get('redirectTo');
24:    if (user.data) {
25:      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
29:  }, [user.data, navigate, redirectTo]);
## components/layouts/dashboard-layout.tsx
40:  const { state, location } = useNavigation();
46:  }, [location?.pathname]);
81:  const logout = useLogout({
82:    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
84:  const { checkAccess } = useAuthorization();
88:    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
187:                Your Profile
192:                onClick={() => logout.mutate({})}
194:                Sign Out
## lib/auth.tsx
23:export const loginInputSchema = z.object({
24:  email: z.string().min(1, 'Required').email('Invalid email'),
25:  password: z.string().min(5, 'Required'),
33:export const registerInputSchema = z
35:    email: z.string().min(1, 'Required'),
36:    firstName: z.string().min(1, 'Required'),
37:    lastName: z.string().min(1, 'Required'),
38:    password: z.string().min(3, 'Required'),
43:        teamId: z.string().min(1, 'Required'),
48:          teamName: z.string().min(1, 'Required'),
66:    return response.user;
68:  registerFn: async (data: RegisterInput) => {
70:    return response.user;
80:  const location = useLocation();
84:      <Navigate to={paths.auth.login.getHref(location.pathname)} replace />
## lib/api-client.ts
17:  baseURL: env.API_URL,
26:    const message = error.response?.data?.message || error.message;
30:      message,
33:    if (error.response?.status === 401) {
35:      const redirectTo =
36:        searchParams.get('redirectTo') || window.location.pathname;
37:      window.location.href = paths.auth.login.getHref(redirectTo);
## lib/authorization.tsx
8:  ADMIN = 'ADMIN',
15:  'comment:delete': (user: User, comment: Comment) => {
16:    if (user.role === 'ADMIN') {
20:    if (user.role === 'USER' && comment.author?.id === user.id) {
## testing/mocks/utils.ts
7:  const btoa =
10:      : window.btoa;
11:  return btoa(JSON.stringify(obj));
53:export function authenticate({
60:  const 
... [11177 more characters]
````
</details>

**18. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/tmp.LSyuSjuRrg/w.py <<'EOF'
import json
A='apps/react-vite/';S=A+'src/';M=S+'testing/mocks/';F=S+'features/'
T,X,U='true','false','unclear'
r=[
(1,T,f"{F}users/components/update-profile.tsx:67-84 registers firstName, lastName, email, bio; {M}handlers/users.ts:48-64 saves them."),
(2,T,f"{S}components/layouts/auth-layout.tsx:19-29: a signed-in user is navigated to redirectTo, else the dashboard; both sign-in and registration use this layout."),
(3,T,f"{S}lib/auth.tsx:84 and {S}lib/api-client.ts:35-37 pass only the pathname as redirectTo; login.tsx:16-17 and register.tsx:25-26 navigate to it; the links between the two forms keep it."),
(4,T,f"{M}handlers/discussions.ts:142,170,204 call requireAdmin, which throws for non-admins ({M}utils.ts:106-108); answered with status 500. Separate hole: {M}handlers/users.ts:63 saves the whole profile body, so a member can PATCH role=ADMIN and is then no normal member any more."),
(5,T,f"{M}utils.ts:88-97 finds no user; discussion, comment and user handlers answer 401; {S}lib/api-client.ts:33-37 loads sign-in. (/auth/me answers 200 with no user, and ProtectedRoute redirects, {S}lib/auth.tsx:84.) Cached data causes no request until refetched."),
(6,T,f"{S}components/layouts/dashboard-layout.tsx:81-82 navigates to sign-in with window.location.pathname as redirectTo (react-query-auth 2.4.3 calls this right after clearing the user); login.tsx:16-17 returns there."),
(7,T,f"{S}lib/auth.tsx:35-38 requires email, firstName, lastName (min 1) and password (min 3). Related bug: sign-in requires 5 characters ({S}lib/auth.tsx:25), so a 3-4 character password registers but can't be used to sign in later."),
(8,T,f"{M}handlers/comments.ts:43-44 pages by 10; {F}comments/components/comments-list.tsx:80-82 loads the next page."),
(9,T,f"{M}handlers/discussions.ts:43-50 has no orderBy, so records come in insertion order (@mswjs/data 0.16.1); a new one is last. {F}discussions/api/create-discussion.ts:38 invalidates the list."),
(10,T,f"{F}users/api/update-profile.ts:9-12: email required and well-formed, names min 1, bio any string. Checked in the app only."),
(11,T,"Success notifications: create-discussion.tsx:20, update-discussion.tsx:25, delete-discussion.tsx:21, create-comment.tsx:24, delete-comment.tsx:22, delete-user.tsx:20, update-profile.tsx:21 (under src/features/*/components), each on mutation success."),
(12,T,f"{F}discussions/api/create-discussion.ts:11-12 and update-discussion.ts:11-12 require title and body. Checked in the app only."),
(13,T,f"{S}components/ui/notifications/notifications-store.ts has no timer; removal only through the Close button (notification.tsx)."),
(14,T,f"{F}users/components/delete-user.tsx:29 wraps the delete in a ConfirmationDialog."),
(15,T,f"react-query-auth useRegister sets the returned user ({S}lib/auth.tsx:68-70); {M}handlers/auth.ts:101 sets the token cookie. Related bug: {M}utils.ts:7-11 uses window.btoa, which throws on characters outside Latin-1, so i
... [5583 more characters]
````
<details><summary>result, 47 chars</summary>

````
Counter({'true': 45, 'false': 2, 'unclear': 1})
````
</details>

I checked all 48 statements: **45 true, 2 false, 1 unclear**, and all stand on the right level. The verdicts and evidence are in `/work/handoff/judge.json`. That is outside the folder the app can open, so the main points are below. I changed nothing in the repository.

**False**
- **43 (the linter enforces both directions):** `apps/react-vite/.eslintrc.cjs:87-94` doesn't cover `src/config` or `src/testing`, so an import from a feature there would pass. No shared code imports a feature today.
- **46 (any static host can deliver it):** the app needs every path answered with `index.html`, and only a Netlify-style rule ships (`public/_redirects`). On a host without such a rule, reloads and deep links return 404. The build also assumes the app sits at the domain root.

**Unclear**
- **48 (the reason for grouping by feature):** features don't import each other, but code can't show that it stays understandable as it grows.

**A judgement call**
- **20 (failed page load says something went wrong):** I marked it true for the page's own data. If the sign-in check (`/auth/me`) itself fails, you get an error message and raw JSON instead. If you count that as page data, it's false.

**Problems found along the way**, none of which changes a verdict. They are in the stand-in backend or the app, and I found them by reading the code, not by running it:
1. **A member can make themselves admin:** the profile update saves whatever is sent, including `role` (`src/testing/mocks/handlers/users.ts:63`).
2. **Short passwords lock people out:** registration accepts 3 characters, but sign-in requires 5 (`src/lib/auth.tsx:25,38`).
3. **Some names break registration:** in the browser, a character such as `Ł` causes an error after the account has already been created (`src/testing/mocks/utils.ts:7-11`).
4. **Members can fetch the member list:** the page hides it, but the server doesn't check the role.
5. **Comment headers are hidden:** a member sees no author or date on other people's comments (`src/features/comments/components/comments-list.tsx:54-73`).

Dependencies aren't installed, so I ran no tests or app. Where a verdict depends on a library, I read its source in packages downloaded to a temporary folder.
