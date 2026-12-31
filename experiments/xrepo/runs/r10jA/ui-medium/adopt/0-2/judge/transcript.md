# 0-2 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls docs/spec docs/spec/*; cat docs/spec/product/*.md docs/spec/technical/*.md; git ls-files apps/react-vite/src | grep -v __tests__; ls /work/handoff
````
<details><summary>result, 19544 chars</summary>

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
... [17044 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/provider.tsx app/router.tsx app/routes/app/{dashboard,profile,root,users}.tsx app/routes/app/discussions/*.tsx app/routes/auth/*.tsx app/routes/{landing,not-found}.tsx lib/{api-client,auth,authorization,react-query}.ts* config/*.ts
````
<details><summary>result, 25387 chars</summary>

````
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

export const createAppRouter = (queryClient: QueryClient) =>
  createBrowserRouter([
    {
      path: paths.home.path,
      lazy: () => import('./routes/landing').then(convert(queryClient)),
    },
    {
      path: paths.au
... [22887 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/*/api/*.ts features/*/components/*.tsx
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/be448bda-4aa7-4c29-ac16-3355fd85b2b8/tool-results/byigh5pj2.txt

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

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/{db,utils,index}.ts testing/mocks/handlers/*.ts testing/setup-tests.ts
````
<details><summary>result, 22322 chars</summary>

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
... [19822 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/layouts/*.tsx src/components/ui/{md-preview/md-preview,notifications/notification,notifications/notifications,table/table,table/pagination,dialog/confirmation-dialog/confirmation-dialog,form/form-drawer,link/link}.tsx src/components/ui/notifications/notifications-store.ts src/components/errors/main.tsx src/utils/format.ts src/types/api.ts src/main.tsx src/app/index.tsx; cat package.json vite.config.ts .eslintrc.cjs index.html; ls . e2e e2e/tests mock-server* __mocks__; cat mock-server.ts .env*
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (38KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/be448bda-4aa7-4c29-ac16-3355fd85b2b8/tool-results/bkjj6m3d2.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/be448bda-4aa7-4c29-ac16-3355fd85b2b8/tool-results/byigh5pj2.txt"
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

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/be448bda-4aa7-4c29-ac16-3355fd85b2b8/tool-results/bkjj6m3d2.txt"
}
````
<details><summary>result, 45023 chars</summary>

````
1	import * as React from 'react';
2	import { useEffect } from 'react';
3	import { useNavigate, useSearchParams } from 'react-router';
4	
5	import logo from '@/assets/logo.svg';
6	import { Head } from '@/components/seo';
7	import { Link } from '@/components/ui/link';
8	import { paths } from '@/config/paths';
9	import { useUser } from '@/lib/auth';
10	
11	type LayoutProps = {
12	  children: React.ReactNode;
13	  title: string;
14	};
15	
16	export const AuthLayout = ({ children, title }: LayoutProps) => {
17	  const user = useUser();
18	  const [searchParams] = useSearchParams();
19	  const redirectTo = searchParams.get('redirectTo');
20	
21	  const navigate = useNavigate();
22	
23	  useEffect(() => {
24	    if (user.data) {
25	      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
26	        replace: true,
27	      });
28	    }
29	  }, [user.data, navigate, redirectTo]);
30	
31	  return (
32	    <>
33	      <Head title={title} />
34	      <div className="flex min-h-screen flex-col justify-center bg-gray-50 py-12 sm:px-6 lg:px-8">
35	        <div className="sm:mx-auto sm:w-full sm:max-w-md">
36	          <div className="flex justify-center">
37	            <Link
38	              className="flex items-center text-white"
39	              to={paths.home.getHref()}
40	            >
41	              <img className="h-24 w-auto" src={logo} alt="Workflow" />
42	            </Link>
43	          </div>
44	
45	          <h2 className="mt-3 text-center text-3xl font-extrabold text-gray-900">
46	            {title}
47	          </h2>
48	        </div>
49	
50	        <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
51	          <div className="bg-white px-4 py-8 shadow sm:rounded-lg sm:px-10">
52	            {children}
53	          </div>
54	        </div>
55	      </div>
56	    </>
57	  );
58	};
59	import * as React from 'react';
60	
61	import { Head } from '../seo';
62	
63	type ContentLayoutProps = {
64	  children: React.ReactNode;
65	  title: string;
66	};
67	
68	export const ContentLayout = ({ children, title }: ContentLayoutProps) => {
69	  return (
70	    <>
71	      <Head title={title} />
72	      <div className="py-6">
73	        <div className="mx-auto max-w-7xl px-4 sm:px-6 md:px-8">
74	          <h1 className="text-2xl font-semibold text-gray-900">{title}</h1>
75	        </div>
76	        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8">
77	          {children}
78	        </div>
79	      </div>
80	    </>
81	  );
82	};
83	i
... [42523 more characters]
````
</details>

Two verdicts hinge on library behaviour (list order after an edit, and the cache after signing out), so I'm checking the installed packages.


**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls node_modules | head -3; cat node_modules/react-query-auth/dist/index.js node_modules/react-query-auth/dist/*.mjs 2>/dev/null | head -90; grep -n -B3 -A14 'update(modelName\|^  update\|Database.prototype.update =' node_modules/@mswjs/data/lib/db/Database.js; cat node_modules/@tanstack/query-core/package.json | grep '"version"'; grep -n -A8 'function shouldLoadOnMount\|function shouldFetchOn(' node_modules/@tanstack/query-core/src/queryObserver.ts; grep -n -A8 'onOnline()' node_modules/@tanstack/query-core/src/queryCache.ts node_modules/@tanstack/query-core/src/query.ts; grep -n typography tailwind.config.cjs; grep -rn "@/features\|\.\./\.\./" src/features src/lib src/components
````
<details><summary>result, 552 chars</summary>

````
ls: cannot access 'node_modules': No such file or directory
grep: node_modules/@mswjs/data/lib/db/Database.js: No such file or directory
cat: node_modules/@tanstack/query-core/package.json: No such file or directory
grep: node_modules/@tanstack/query-core/src/queryObserver.ts: No such file or directory
grep: node_modules/@tanstack/query-core/src/queryCache.ts: No such file or directory
grep: node_modules/@tanstack/query-core/src/query.ts: No such file or directory
75:  plugins: [require('tailwindcss-animate'), require('@tailwindcss/typography')],
````
</details>

No dependencies are installed, so I'll fetch the locked versions into a fresh temporary directory, outside the repo, and only read them.


**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for p in '@mswjs/data' react-query-auth '@tanstack/query-core' '@tanstack/react-query'; do grep -A2 "^\"\?$p@" yarn.lock | head -2; done
````
<details><summary>result, 186 chars</summary>

````
"@mswjs/data@^0.16.1":
  version "0.16.1"
react-query-auth@^2.4.3:
  version "2.4.3"
"@tanstack/query-core@5.32.1":
  version "5.32.1"
"@tanstack/react-query@^5.32.0":
  version "5.32.1"
````
</details>

**10. Bash** 
````
d=$(mktemp -d) && cd $d && npm pack --silent @mswjs/data@0.16.1 react-query-auth@2.4.3 @tanstack/query-core@5.32.1 >/dev/null && for f in *.tgz; do mkdir ${f%.tgz}; tar xzf $f -C ${f%.tgz}; done && echo $d && ls */package */package/{lib,dist}* | head -60
````
<details><summary>result, 591 chars</summary>

````
/tmp/tmp.cxuGgiilht
mswjs-data-0.16.1/package:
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

react-query-auth-2.4.3/package:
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

tanstack-query-core-5.32.1/package:
LICENSE
build
package.json
src
Shell cwd was reset to /work/bulletproof-react
````
</details>

**11. Bash** 
````
cd /tmp/tmp.cxuGgiilht; cat react-query-auth*/package/dist/index.mjs; cat mswjs*/package/lib/db/Database.js | grep -n -A14 'prototype.update = '; grep -rn -A6 'db.update(' mswjs*/package/lib/model/updateEntity.js mswjs*/package/lib/model/generateApi*.js | head -30; cd tanstack*/package/src; grep -n -A8 'function shouldLoadOnMount\|function shouldFetchOn(\|function isStale' queryObserver.ts; grep -n -A8 'onOnline()' queryCache.ts query.ts
````
<details><summary>result, 5053 chars</summary>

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
//# sourceMappingURL=index.mjs.map62:    Database.prototype.update = function (modelName, prevEntity, nextEntity) {
63-        var prevPrimaryKey = prevEntity[prevEntity[glossary_1.PRIMARY_KEY]];
64-        var nextPrimaryKey = nextEntity[prevEntity[gloss
... [2553 more characters]
````
</details>

**12. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/tmp.cxuGgiilht/w.py <<'EOF'
import json
A='apps/react-vite/'; S=A+'src/'; M=S+'testing/mocks/'; H=M+'handlers/'; F=S+'features/'; R=S+'app/routes/'
e={}
def t(n,ev,v='true'): e[n]=(v,ev)
t(1,H+"auth.ts:57-85 creates a team and sets ADMIN when no teamId, else joins an existing team as USER; "+S+"lib/auth.tsx:39-58 requires teamName or teamId; "+F+"auth/components/register-form.tsx:76-93 offers one or the other.")
t(2,S+"lib/react-query.ts:3-10 sets retry:false and mutations are not retried, but refetchOnReconnect is left at the library default (on). A failed query that a view still observes (e.g. /auth/me observed by AuthLoader, "+S+"app/provider.tsx:42-51, or the team list on registration) is requested again by itself when the browser comes back online (query-core 5.32.1, query.ts onOnline). Narrow case: it needs an offline/online change after the failure.","false")
t(3,H+"auth.ts:96-107 sets the token cookie (Path=/, a session cookie); "+S+"app/provider.tsx:42-51 and "+S+"lib/auth.tsx:17-21 load /auth/me again on every page load.")
t(4,H+"auth.ts:65-84 only checks that the team exists.")
t(5,S+"components/layouts/auth-layout.tsx:23-29 navigates a signed-in user to redirectTo, else the dashboard.")
t(6,H+"auth.ts:57-92 gives every registered user one teamId and ADMIN or USER. The app offers no change (the stand-in's profile PATCH, "+H+"users.ts:58-65, would accept one).")
t(7,H+"discussions.ts:40-48 takes 10 in insertion order, which is creation order; an edit keeps the position (@mswjs/data 0.16.1 Database.update sets the same key). "+F+"discussions/components/discussions-list.tsx:117-128 shows title and date.")
t(8,S+"components/ui/md-preview/md-preview.tsx:297-304 runs DOMPurify.sanitize on the parsed Markdown; discussion and comment bodies are shown only through it, titles and names as React text.")
t(9,R+"landing.tsx:14-20 goes to the dashboard if there is user data, else to sign-in.")
t(10,F+"discussions/components/create-discussion.tsx:922 and delete-discussion.tsx:996 are wrapped in Authorization ADMIN; used on "+R+"app/discussions/discussions.tsx:33 and discussions-list.tsx:151.")
t(11,F+"users/api/update-profile.ts:8-13 has email, firstName, lastName required and bio a plain string; "+F+"users/components/update-profile.tsx:62-83 offers these four.")
t(12,S+"lib/api-client.ts:36-41 sends the browser to sign-in on any 401; "+S+"lib/auth.tsx:82-91 does so when /auth/me yields no user. Noticed at the next request.")
t(13,F+"discussions/components/discussion-view.tsx:58 is the only use of UpdateDiscussion. (It is not wrapped in an admin check, so members are offered it too.)")
t(14,R+"app/dashboard.tsx:9-34 shows name, role and a list of abilities per role.")
t(15,H+"auth.ts:60-83 makes the creator of a new team ADMIN and every joiner USER.")
t(16,S+"app/router.tsx:33-44 has /, register and login without ProtectedRoute.")
t(17,S+"components/ui/md-preview/md-preview.tsx:300-303 renders marked output with pro
... [6044 more characters]
````
<details><summary>result, 47 chars</summary>

````
Counter({'true': 42, 'false': 3, 'unclear': 3})
````
</details>

I checked all 48 statements: 42 are true, 3 are false and 3 are unclear. All of them stand on the right level in my judgment. The results are in `/work/handoff/judge.json`, and the repository is unchanged. I judged by reading the code and three of the libraries it uses; I didn't run the app or its tests.

**False**

- **24, a team sees only its own:** signing out doesn't clear cached data. If someone from another team then signs in in the same tab, they can be shown the previous team's discussions or members.
- **35, another team's discussion is "not found":** same cause. Sign-out also remembers the page, so the next user can land on the previous team's discussion and see it from the cache, within about 5 minutes. The server itself does answer "not found".
- **2, failed requests aren't repeated:** automatic retry is off, but a failed request still on screen is sent again when the browser comes back online. This is a narrow case.

**Unclear**

- **46 and 47:** these are reasons for a decision, which the code can't confirm.
- **48:** it's a requirement on the real server, which isn't in this repository.

**Noticed along the way, outside the statements as worded**

- **Short passwords:** registration accepts 3 or 4 characters, but sign-in requires 5 (`apps/react-vite/src/lib/auth.tsx:33` and `:44`). Those users can't sign in again.
- **Update button:** members are offered "Update Discussion", though the server refuses the change (`discussion-view.tsx:58`).
- **Stand-in server gaps:** members can fetch the member list, an admin can delete another team's discussions and comments, and a profile update can change role or team. The spec says the stand-in keeps the same rules as the product, so these matter beyond statement 48.
