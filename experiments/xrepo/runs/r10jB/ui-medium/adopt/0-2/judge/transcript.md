# 0-2 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/general.md; cd apps/react-vite; git ls-files src server* mock* *.ts *.cjs .eslintrc* .env* | grep -v stories
````
<details><summary>result, 17116 chars</summary>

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
... [14616 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n testing/mocks/handlers/{auth,comments,discussions}.ts
````
<details><summary>result, 16429 chars</summary>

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
  
... [13929 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n testing/mocks/handlers/{teams,users,index}.ts testing/mocks/{db,utils,browser,index,server}.ts ../mock-server.ts
````
<details><summary>result, 12643 chars</summary>

````
     1	import { HttpResponse, http } from 'msw';
     2	
     3	import { env } from '@/config/env';
     4	
     5	import { db } from '../db';
     6	import { networkDelay } from '../utils';
     7	
     8	export const teamsHandlers = [
     9	  http.get(`${env.API_URL}/teams`, async () => {
    10	    await networkDelay();
    11	
    12	    try {
    13	      const result = db.team.getAll();
    14	      return HttpResponse.json({ data: result });
    15	    } catch (error: any) {
    16	      return HttpResponse.json(
    17	        { message: error?.message || 'Server Error' },
    18	        { status: 500 },
    19	      );
    20	    }
    21	  }),
    22	];
    23	import { HttpResponse, http } from 'msw';
    24	
    25	import { env } from '@/config/env';
    26	
    27	import { db, persistDb } from '../db';
    28	import {
    29	  requireAuth,
    30	  requireAdmin,
    31	  sanitizeUser,
    32	  networkDelay,
    33	} from '../utils';
    34	
    35	type ProfileBody = {
    36	  email: string;
    37	  firstName: string;
    38	  lastName: string;
    39	  bio: string;
    40	};
    41	
    42	export const usersHandlers = [
    43	  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
    44	    await networkDelay();
    45	
    46	    try {
    47	      const { user, error } = requireAuth(cookies);
    48	      if (error) {
    49	        return HttpResponse.json({ message: error }, { status: 401 });
    50	      }
    51	      const result = db.user
    52	        .findMany({
    53	          where: {
    54	            teamId: {
    55	              equals: user?.teamId,
    56	            },
    57	          },
    58	        })
    59	        .map(sanitizeUser);
    60	
    61	      return HttpResponse.json({ data: result });
    62	    } catch (error: any) {
    63	      return HttpResponse.json(
    64	        { message: error?.message || 'Server Error' },
    65	        { status: 500 },
    66	      );
    67	    }
    68	  }),
    69	
    70	  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
    71	    await networkDelay();
    72	
    73	    try {
    74	      const { user, error } = requireAuth(cookies);
    75	      if (error) {
    76	        return HttpResponse.json({ message: error }, { status: 401 });
    77	      }
    78	      const data = (await request.json()) as ProfileBody;
    79	      const result = db.user.update({
    80	        where: {
    81	          id: {
    82	            equals: 
... [10143 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n lib/{api-client.ts,auth.tsx,authorization.tsx,react-query.ts} config/*.ts app/{index,provider,router}.tsx main.tsx
````
<details><summary>result, 15927 chars</summary>

````
     1	import Axios, { InternalAxiosRequestConfig } from 'axios';
     2	
     3	import { useNotifications } from '@/components/ui/notifications';
     4	import { env } from '@/config/env';
     5	import { paths } from '@/config/paths';
     6	
     7	function authRequestInterceptor(config: InternalAxiosRequestConfig) {
     8	  if (config.headers) {
     9	    config.headers.Accept = 'application/json';
    10	  }
    11	
    12	  config.withCredentials = true;
    13	  return config;
    14	}
    15	
    16	export const api = Axios.create({
    17	  baseURL: env.API_URL,
    18	});
    19	
    20	api.interceptors.request.use(authRequestInterceptor);
    21	api.interceptors.response.use(
    22	  (response) => {
    23	    return response.data;
    24	  },
    25	  (error) => {
    26	    const message = error.response?.data?.message || error.message;
    27	    useNotifications.getState().addNotification({
    28	      type: 'error',
    29	      title: 'Error',
    30	      message,
    31	    });
    32	
    33	    if (error.response?.status === 401) {
    34	      const searchParams = new URLSearchParams();
    35	      const redirectTo =
    36	        searchParams.get('redirectTo') || window.location.pathname;
    37	      window.location.href = paths.auth.login.getHref(redirectTo);
    38	    }
    39	
    40	    return Promise.reject(error);
    41	  },
    42	);
    43	import { configureAuth } from 'react-query-auth';
    44	import { Navigate, useLocation } from 'react-router';
    45	import { z } from 'zod';
    46	
    47	import { paths } from '@/config/paths';
    48	import { AuthResponse, User } from '@/types/api';
    49	
    50	import { api } from './api-client';
    51	
    52	// api call definitions for auth (types, schemas, requests):
    53	// these are not part of features as this is a module shared across features
    54	
    55	const getUser = async (): Promise<User> => {
    56	  const response = await api.get('/auth/me');
    57	
    58	  return response.data;
    59	};
    60	
    61	const logout = (): Promise<void> => {
    62	  return api.post('/auth/logout');
    63	};
    64	
    65	export const loginInputSchema = z.object({
    66	  email: z.string().min(1, 'Required').email('Invalid email'),
    67	  password: z.string().min(5, 'Required'),
    68	});
    69	
    70	export type LoginInput = z.infer<typeof loginInputSchema>;
    71	const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
    72	  retur
... [13427 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n app/routes/{landing,not-found}.tsx app/routes/app/{root,dashboard,users,profile,discussions/discussion,discussions/discussions}.tsx app/routes/auth/*.tsx components/layouts/*.tsx
````
<details><summary>result, 27611 chars</summary>

````
     1	import { useNavigate } from 'react-router';
     2	
     3	import logo from '@/assets/logo.svg';
     4	import { Head } from '@/components/seo';
     5	import { Button } from '@/components/ui/button';
     6	import { paths } from '@/config/paths';
     7	import { useUser } from '@/lib/auth';
     8	
     9	const LandingRoute = () => {
    10	  const navigate = useNavigate();
    11	  const user = useUser();
    12	
    13	  const handleStart = () => {
    14	    if (user.data) {
    15	      navigate(paths.app.dashboard.getHref());
    16	    } else {
    17	      navigate(paths.auth.login.getHref());
    18	    }
    19	  };
    20	
    21	  return (
    22	    <>
    23	      <Head description="Welcome to bulletproof react" />
    24	      <div className="flex h-screen items-center bg-white">
    25	        <div className="mx-auto max-w-7xl px-4 py-12 text-center sm:px-6 lg:px-8 lg:py-16">
    26	          <h2 className="text-3xl font-extrabold tracking-tight text-gray-900 sm:text-4xl">
    27	            <span className="block">Bulletproof React</span>
    28	          </h2>
    29	          <img src={logo} alt="react" />
    30	          <p>Showcasing Best Practices For Building React Applications</p>
    31	          <div className="mt-8 flex justify-center">
    32	            <div className="inline-flex rounded-md shadow">
    33	              <Button
    34	                onClick={handleStart}
    35	                icon={
    36	                  <svg
    37	                    xmlns="http://www.w3.org/2000/svg"
    38	                    className="size-6"
    39	                    fill="none"
    40	                    viewBox="0 0 24 24"
    41	                    stroke="currentColor"
    42	                  >
    43	                    <path
    44	                      strokeLinecap="round"
    45	                      strokeLinejoin="round"
    46	                      strokeWidth="2"
    47	                      d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"
    48	                    />
    49	                  </svg>
    50	                }
    51	              >
    52	                Get started
    53	              </Button>
    54	            </div>
    55	            <div className="ml-3 inline-flex">
    56	              <a
    57	                href="https://github.com/alan2207/bulletproof-react"
    58	               
... [25111 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n features/auth/components/{login,register}-form.tsx features/comments/*/*.ts* features/teams/api/*
````
<details><summary>result, 19960 chars</summary>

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
    72	import { useRegister, registerInput
... [17460 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n features/discussions/*/*.ts* features/users/*/*.ts* 
````
<details><summary>result, 28497 chars</summary>

````
     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
     2	import { z } from 'zod';
     3	
     4	import { api } from '@/lib/api-client';
     5	import { MutationConfig } from '@/lib/react-query';
     6	import { Discussion } from '@/types/api';
     7	
     8	import { getDiscussionsQueryOptions } from './get-discussions';
     9	
    10	export const createDiscussionInputSchema = z.object({
    11	  title: z.string().min(1, 'Required'),
    12	  body: z.string().min(1, 'Required'),
    13	});
    14	
    15	export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;
    16	
    17	export const createDiscussion = ({
    18	  data,
    19	}: {
    20	  data: CreateDiscussionInput;
    21	}): Promise<Discussion> => {
    22	  return api.post(`/discussions`, data);
    23	};
    24	
    25	type UseCreateDiscussionOptions = {
    26	  mutationConfig?: MutationConfig<typeof createDiscussion>;
    27	};
    28	
    29	export const useCreateDiscussion = ({
    30	  mutationConfig,
    31	}: UseCreateDiscussionOptions = {}) => {
    32	  const queryClient = useQueryClient();
    33	
    34	  const { onSuccess, ...restConfig } = mutationConfig || {};
    35	
    36	  return useMutation({
    37	    onSuccess: (...args) => {
    38	      queryClient.invalidateQueries({
    39	        queryKey: getDiscussionsQueryOptions().queryKey,
    40	      });
    41	      onSuccess?.(...args);
    42	    },
    43	    ...restConfig,
    44	    mutationFn: createDiscussion,
    45	  });
    46	};
    47	import { useMutation, useQueryClient } from '@tanstack/react-query';
    48	
    49	import { api } from '@/lib/api-client';
    50	import { MutationConfig } from '@/lib/react-query';
    51	
    52	import { getDiscussionsQueryOptions } from './get-discussions';
    53	
    54	export const deleteDiscussion = ({
    55	  discussionId,
    56	}: {
    57	  discussionId: string;
    58	}) => {
    59	  return api.delete(`/discussions/${discussionId}`);
    60	};
    61	
    62	type UseDeleteDiscussionOptions = {
    63	  mutationConfig?: MutationConfig<typeof deleteDiscussion>;
    64	};
    65	
    66	export const useDeleteDiscussion = ({
    67	  mutationConfig,
    68	}: UseDeleteDiscussionOptions = {}) => {
    69	  const queryClient = useQueryClient();
    70	
    71	  const { onSuccess, ...restConfig } = mutationConfig || {};
    72	
    73	  return useMutation({
    74	    onSuccess: (...args) => {
    75	      queryClient.invalida
... [25997 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat -n src/components/ui/{md-preview/md-preview.tsx,notifications/{notification.tsx,notifications-store.ts,notifications.tsx},dialog/confirmation-dialog/confirmation-dialog.tsx,form/{form,form-drawer}.tsx,table/{table,pagination}.tsx} src/utils/format.ts .eslintrc.cjs .env* vite.config.ts; cat package.json playwright.config.ts
````
<details><summary>result, 2230 chars</summary>

````
<persisted-output>
Output too large (39KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f88d6b85-ffd6-46a6-ab40-56d3e9e8536a/tool-results/b343p6ckz.txt

Preview (start and end):
     1	import createDOMPurify from 'dompurify';
     2	import { parse } from 'marked';
     3	
     4	const DOMPurify = createDOMPurify(window);
     5	
     6	export type MDPreviewProps = {
     7	  value: string;
     8	};
     9	
    10	export const MDPreview = ({ value = '' }: MDPreviewProps) => {
    11	  return (
    12	    <div
    13	      className="prose prose-slate w-full p-2"
    14	      dangerouslySetInnerHTML={{
    15	        __html: DOMPurify.sanitize(parse(value) as string),
[… 37.1KB omitted …]
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 * See https://playwright.dev/docs/test-configuration.
 */
export default defineConfig({
  testDir: './e2e',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: 'html',
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    /* Base URL to use in actions like `await page.goto('/')`. */
    // baseURL: 'http://127.0.0.1:3000',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    trace: 'on-first-retry',
  },

  /* Configure projects for major browsers */
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    {
      name: 'chromium',
      testMatch: /.*\.spec\.ts/,
      use: {
        ...devices['Desktop Chrome'],
        storageState: 'e2e/.auth/user.json',
      },
      dependencies: ['setup'],
    },
  ],

  /* Run your local dev server before starting the tests */
  webServer: {
    command: `yarn dev --port ${PORT}`,
    timeout: 10 * 1000,
    port: PORT,
    reuseExistingServer: !process.env.CI,
  },
});
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/{md-preview/md-preview.tsx,notifications/{notification.tsx,notifications-store.ts,notifications.tsx}}
````
<details><summary>result, 3722 chars</summary>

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
import { nanoid } from 'nanoid';
import { create } from 'zustand';

export type Notification = {
  id: string;
  type: 'info' | 'warning' | 'success' | 'error';
  title: string;
  message?: string;
};

type No
... [1222 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/{dialog/confirmation-dialog/confirmation-dialog.tsx,form/{form,form-drawer}.tsx,table/{table,pagination}.tsx} src/utils/format.ts
````
<details><summary>result, 17812 chars</summary>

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
} from 'react-
... [15312 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .eslintrc.cjs; head -50 .env*; cat vite.config.ts; grep -A15 '"scripts"' package.json; grep -E 'react-query-auth|msw|"react-router"' package.json; cat src/testing/setup-tests.ts; ls e2e; ls node_modules/react-query-auth/dist && cat node_modules/react-query-auth/dist/index.js ../../node_modules/react-query-auth/dist/index.js 2>/dev/null
````
<details><summary>result (error), 7113 chars</summary>

````
Exit code 2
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

              // e.g src/f
... [4613 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; d=$(node -e "console.log(require.resolve('react-query-auth'))" 2>/dev/null); echo $d; [ -n "$d" ] && cat $(dirname $d)/*.js | head -80; ls node_modules | head -3; ls e2e/tests; cat e2e/tests/*.ts; ls public; cat index.html
````
<details><summary>result, 6455 chars</summary>

````
ls: cannot access 'node_modules': No such file or directory
auth.setup.ts
profile.spec.ts
smoke.spec.ts
import { test as setup, expect } from '@playwright/test';
import { createUser } from '../../src/testing/data-generators';

const authFile = 'e2e/.auth/user.json';

setup('authenticate', async ({ page }) => {
  const user = createUser();

  await page.goto('/');
  await page.getByRole('button', { name: 'Get started' }).click();
  await page.waitForURL('/auth/login');
  await page.getByRole('link', { name: 'Register' }).click();

  // registration:
  await page.getByLabel('First Name').click();
  await page.getByLabel('First Name').fill(user.firstName);
  await page.getByLabel('Last Name').click();
  await page.getByLabel('Last Name').fill(user.lastName);
  await page.getByLabel('Email Address').click();
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').click();
  await page.getByLabel('Password').fill(user.password);
  await page.getByLabel('Team Name').click();
  await page.getByLabel('Team Name').fill(user.teamName);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');

  // log out:
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
  await page.waitForURL('/auth/login?redirectTo=%2Fapp');

  // log in:
  await page.getByLabel('Email Address').click();
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').click();
  await page.getByLabel('Password').fill(user.password);
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL('/app');

  await page.context().storageState({ path: authFile });
});
import { test, expect } from '@playwright/test';

test('profile', async ({ page }) => {
  // update user:
  await page.goto('/app');
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Your Profile' }).click();
  await page.getByRole('button', { name: 'Update Profile' }).click();
  await page.getByLabel('Bio').click();
  await page.getByLabel('Bio').fill('My bio');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Profile Updated')
    .getByRole('button', { name: 'Close' })
    .click();
  await expect(page.getByText('My bio')).toBeVisible();
});
import { test, expect } from '@playwright/test';

import {
  createDiscus
... [3955 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/{link/link,dropdown/dropdown}.tsx src/components/ui/form/{select,switch,field-wrapper}.tsx src/components/errors/main.tsx src/types/api.ts; ls -d node_modules/@mswjs ../../node_modules 2>&1
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
import { Link as RouterLink, LinkProps } from 'react-router';

import { cn } from '@/utils/cn';

export const Link = ({ className, children, ...props }: LinkProps) => {
  return (
    <RouterLink
      className={cn('text-slate-600 hover:text-slate-900', className)}
      {...props}
    >
      {children}
    </RouterLink>
  );
};
import * as DropdownMenuPrimitive from '@radix-ui/react-dropdown-menu';
import {
  CheckIcon,
  ChevronRightIcon,
  DotFilledIcon,
} from '@radix-ui/react-icons';
import * as React from 'react';

import { cn } from '@/utils/cn';

const DropdownMenu = DropdownMenuPrimitive.Root;

const DropdownMenuTrigger = DropdownMenuPrimitive.Trigger;

const DropdownMenuGroup = DropdownMenuPrimitive.Group;

const DropdownMenuPortal = DropdownMenuPrimitive.Portal;

const DropdownMenuSub = DropdownMenuPrimitive.Sub;

const DropdownMenuRadioGroup = DropdownMenuPrimitive.RadioGroup;

const DropdownMenuSubTrigger = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.SubTrigger>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.SubTrigger> & {
    inset?: boolean;
  }
>(({ className, inset, children, ...props }, ref) => (
  <DropdownMenuPrimitive.SubTrigger
    ref={ref}
    className={cn(
      'flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent data-[state=open]:bg-accent',
      inset && 'pl-8',
      className,
    )}
    {...props}
  >
    {children}
    <ChevronRightIcon className="ml-auto size-4" />
  </DropdownMenuPrimitive.SubTrigger>
));
DropdownMenuSubTrigger.displayName =
  DropdownMenuPrimitive.SubTrigger.displayName;

const DropdownMenuSubContent = React.forwardRef<
  React.ElementRef<typeof DropdownMenuPrimitive.SubContent>,
  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.SubContent>
>(({ className, ...props }, ref) => (
  <DropdownMenuPrimitive.SubContent
    ref={ref}
    className={cn(
      'z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2',
      className,
    )}
    {...props}
  />
));
DropdownMenuSubContent.displayName =
  DropdownMenuPrimit
... [7539 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat tailwind.config.cjs; grep -E 'typography|tailwind|dayjs' package.json; cat src/index.css | grep -n prose; echo ---; grep -rnE "from '(@/|\.\./\.\./)(app|features)" src/{components,config,hooks,lib,types,utils,testing}; grep -rn "from '@/features\|from '\.\./\.\./" src/features; echo ---; grep -rnE "Cookie|queryClient\.(clear|removeQueries|resetQueries)|\.clear\(\)|location\.reload|refetchInterval|WebSocket|EventSource|setInterval|dismissNotification" src --include=*.ts* | grep -v testing/mocks/handlers; cat README.md | head -30; grep -n -iE "server|feature" ../../README.md ../../docs/project-structure.md | head -30; cat public/_redirects; ls yarn.lock
````
<details><summary>result, 8142 chars</summary>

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
    "dayjs": "^1.11.11",
    "tailwind-merge": "^2.3.0",
    "tailwindcss-animate": "^1.0.7",
    "@tailwindcss/typography": "^0.5.13",
    "eslint-plugin-tailwindcss": "^3.15.1",
    "tailwindcss": "^3.4.3",
---
src/testing/test-utils.tsx:10:import { AppProvider } from '@/app/pro
... [5642 more characters]
````
</details>

I've read the code for all 48 statements. I'm now writing up the verdicts.


**15. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
M='src/testing/mocks/'; H=M+'handlers/'
F='false'
r={
1:("true","Create/update/delete discussion, create/delete comment, delete user and update profile each add a success notification, e.g. src/features/discussions/components/create-discussion.tsx:17, delete-comment.tsx:19, src/features/users/components/delete-user.tsx:21, update-profile.tsx:19. Signing in, registering and signing out show none; they were not counted as changes made inside the app."),
2:("true",f"src/lib/authorization.tsx:14-23 offers deletion only for own comments; {H}comments.ts:101-112 adds authorId to the delete filter for role USER. Caveat: PATCH /users/profile saves the body unfiltered ({H}users.ts:36-44), so a crafted request can make a user ADMIN first."),
3:("true",f"{H}teams.ts:9-14 returns all teams without requireAuth; src/app/routes/auth/register.tsx:14-18 loads them on the registration page."),
4:("true",f"{H}auth.ts:81-103 creates the user, authenticates and sets the cookie; src/lib/auth.tsx:68-71 returns the user as the signed-in one (react-query-auth, not installed here, stores it)."),
5:("true","src/components/layouts/dashboard-layout.tsx:96-100 adds Users only for ADMIN; src/app/routes/app/users.tsx:20-25 shows 'Only admin can view this.' to others."),
6:("true",f"Deletes are hard deletes ({H}comments.ts:101, discussions.ts:187, users.ts:65); there is no restore handler or UI."),
7:("true",f"The token is a cookie with Path=/ ({H}auth.ts:96,120); /auth/me reads it on load (src/lib/auth.tsx:18-22) and {M}db.ts keeps the users in localStorage. It is a session cookie, so it covers reloads."),
8:("true","No polling, socket or event source; src/lib/react-query.ts:5 turns off refetch on focus. React Query's default refetch on reconnect or remount is not watching an open page."),
9:(F,f"The server filters by team ({H}discussions.ts:14-46, 72-83), but the app does not clear cached answers at sign-out: src/components/layouts/dashboard-layout.tsx:89-91 only navigates (no reload, no queryClient.clear anywhere), query keys carry no user or team (get-discussions.ts:22, get-discussion.ts:15), and the loaders return cached data first (src/app/routes/app/discussions/discussions.tsx:20-23, discussion.tsx:20-24). Someone of another team signing in in the same tab is shown the previous team's list, or the discussion that the sign-out redirect points back to, while it is still cached. Read from the code, not run."),
10:("true","src/components/ui/md-preview/md-preview.tsx:15 sanitizes the parsed Markdown with DOMPurify; it is used for discussion bodies and comments."),
11:("true","src/lib/auth.tsx:83-93 redirects to the sign-in page without a user; a loader that gets 401 does the same through src/lib/api-client.ts:33-37."),
12:("true",f"{H}auth.ts:35-48 refuses an exactly equal email with 400. (Profile update does not check this, outside this statement.)"),
13:("true","create-discussion.ts:10-13 and update-discussion.ts:10-
... [6349 more characters]
````
<details><summary>result, 23 chars</summary>

````
[9, 14, 31, 32, 37, 41]
````
</details>

Some of my line numbers came from output that numbered several files in one run, so I'm checking every citation against its own file.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; H=src/testing/mocks/handlers; 
g(){ echo "== $1"; grep -nE "$2" "$1"; }
for f in comments discussions users auth teams; do g $H/$f.ts "http\.|requireAdmin\(|authorId: \{|take:|skip:|teamId: \{|delete\(|update\(|status: 400|authenticate\(|Cookies.set|with a real|'ADMIN'|'USER'|const existingUser|getAll"; done
g src/testing/mocks/utils.ts "function |const sanitizeUser|Invalid username|encode\("
g src/lib/authorization.tsx "comment:delete|role ==="
g src/lib/auth.tsx "const getUser|response.user|<Navigate|getHref|if \(!user.data\)|loginFn|registerFn"
g src/lib/api-client.ts "withCredentials|addNotification|401|location"
g src/lib/react-query.ts "refetch"
g src/components/layouts/dashboard-layout.tsx "useLogout|navigate\(paths.auth|checkAccess\(\{"
g src/components/layouts/auth-layout.tsx "useEffect\(|navigate\("
g src/app/router.tsx "'\*'|not-found|ErrorBoundary:"
g src/app/routes/app/users.tsx "Only admin|allowedRoles"
g src/app/routes/app/discussions/discussions.tsx "getQueryData|fetchQuery"
g src/app/routes/app/discussions/discussion.tsx "getQueryData|fetch"
g src/app/routes/app/dashboard.tsx "Welcome|role|<li>"
g src/app/routes/app/profile.tsx "<Entry"
g src/app/routes/auth/register.tsx "useTeams|redirectTo"
g src/features/auth/components/login-form.tsx "register.getHref"
g src/features/discussions/api/get-discussions.ts "queryKey"
g src/features/discussions/api/get-discussion.ts "queryKey"
for f in src/features/discussions/api/{create,update}-discussion.ts src/features/users/api/update-profile.ts src/features/comments/api/create-comment.ts; do g $f "min\(|z.string"; done
g src/features/comments/api/create-comment.ts "invalidate"
g src/features/comments/components/comments.tsx "<CreateComment"
g src/features/discussions/components/discussion-view.tsx "formatDate\("
g src/features/discussions/components/discussions-list.tsx "formatDate\("
g src/components/ui/md-preview/md-preview.tsx "sanitize"
g src/utils/format.ts "format\("
g src/testing/test-utils.tsx "@/app"
for f in src/features/*/components/{create,delete,update}*.tsx; do g $f "addNotification\(\{|<ConfirmationDialog|=== id"; done
````
<details><summary>result, 8376 chars</summary>

````
== src/testing/mocks/handlers/comments.ts
14:  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
43:          take: 10,
44:          skip: 10 * (page - 1),
75:  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
98:  http.delete(
109:        const result = db.comment.delete({
114:            ...(user?.role === 'USER' && {
115:              authorId: {
== src/testing/mocks/handlers/discussions.ts
19:  http.get(`${env.API_URL}/discussions`, async ({ cookies, request }) => {
34:          teamId: {
45:            teamId: {
49:          take: 10,
50:          skip: 10 * (page - 1),
81:  http.get(
97:            teamId: {
133:  http.post(`${env.API_URL}/discussions`, async ({ request, cookies }) => {
142:      requireAdmin(user);
158:  http.patch(
170:        requireAdmin(user);
171:        const result = db.discussion.update({
173:            teamId: {
193:  http.delete(
204:        requireAdmin(user);
205:        const result = db.discussion.delete({
== src/testing/mocks/handlers/users.ts
21:  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
32:            teamId: {
48:  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
57:      const result = db.user.update({
75:  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
84:      requireAdmin(user);
85:      const result = db.user.delete({
90:          teamId: {
== src/testing/mocks/handlers/auth.ts
30:  http.post(`${env.API_URL}/auth/register`, async ({ request }) => {
35:      const existingUser = db.user.findFirst({
46:          { status: 400 },
59:        role = 'ADMIN';
74:            { status: 400 },
78:        role = 'USER';
90:      const result = authenticate({
96:      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });
100:          // with a real API servier, the token cookie should also be Secure and HttpOnly
112:  http.post(`${env.API_URL}/auth/login`, async ({ request }) => {
117:      const result = authenticate(credentials);
120:      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });
124:          // with a real API servier, the token cookie should also be Secure and HttpOnly
136:  http.post(`${env.API_URL}/auth/logout`, async () => {
152:  http.get(`${env.API_URL}/auth/me`, async ({ cookies }) => {
== src/testing/mocks/handlers/teams.ts
9:  http.get(`${env.API_URL}/teams`, async () => {
13:      const result = db.team.getAll();
== src/testing/mocks/utils.ts
50:export const sanitizeUser = <O ext
... [5876 more characters]
````
</details>

**17. Bash** 
````
python3 -I - <<'EOF'
p='/tmp/j.py'; s=open(p).read()
H="{H}"; M="{M}"
fixes=[
('create-discussion.tsx:17','create-discussion.tsx:18'),('delete-comment.tsx:19','delete-comment.tsx:20'),
('delete-user.tsx:21','delete-user.tsx:18'),
('src/lib/authorization.tsx:14-23','src/lib/authorization.tsx:15-24'),
('{H}comments.ts:101-112 adds','{H}comments.ts:109-120 adds'),
('{H}users.ts:36-44), so','{H}users.ts:48-63), so'),
('{H}teams.ts:9-14','{H}teams.ts:9-14'),
('src/app/routes/auth/register.tsx:14-18','src/app/routes/auth/register.tsx:15-19'),
('src/lib/auth.tsx:68-71','src/lib/auth.tsx:68-71'),
('dashboard-layout.tsx:96-100','dashboard-layout.tsx:88-92'),
('users.tsx:20-25','users.tsx:19-25'),
('{H}comments.ts:101, discussions.ts:187, users.ts:65','{H}comments.ts:109, discussions.ts:205, users.ts:85'),
('src/lib/auth.tsx:18-22','src/lib/auth.tsx:13-17'),
('{H}discussions.ts:14-46, 72-83','{H}discussions.ts:19-51, 81-101'),
('dashboard-layout.tsx:89-91','dashboard-layout.tsx:81-83'),
('get-discussions.ts:22, get-discussion.ts:15','get-discussions.ts:24, get-discussion.ts:17'),
('discussions.tsx:20-23, discussion.tsx:20-24','discussions.tsx:20-21, discussion.tsx:24-27'),
('src/lib/auth.tsx:83-93','src/lib/auth.tsx:78-89'),
('{M}utils.ts:53-71','{M}utils.ts:50-72'),
('delete-discussion.tsx:30, delete-comment.tsx:25, delete-user.tsx:33','delete-discussion.tsx:29, delete-comment.tsx:29, delete-user.tsx:29'),
('src/lib/auth.tsx:87 then','src/lib/auth.tsx:82-85 then'),
('auth-layout.tsx:15-21','auth-layout.tsx:23-29'),
('{H}comments.ts:36-46 pages','{H}comments.ts:37-46 pages'),('create-comment.ts:36-38','create-comment.ts:39-42'),
('create-comment.ts:8 requires','create-comment.ts:12 requires'),
('src/lib/auth.tsx:89 passes','src/lib/auth.tsx:84 passes'),('login-form.tsx:45','login-form.tsx:56'),('register.tsx:25-31','register.tsx:24-31'),
('{H}comments.ts:36-46 takes','{H}comments.ts:37-46 takes'),
('api-client.ts:25-31','api-client.ts:25-32'),
('dashboard.tsx:10-30','dashboard.tsx:10-31'),
('{H}discussions.ts:161-171 updates','{H}discussions.ts:171-181 updates'),('DELETE (discussions.ts:187-193)','DELETE (discussions.ts:205-211)'),
('create-discussion.ts:10-13 and update-discussion.ts:10-13','create-discussion.ts:10-13 and update-discussion.ts:10-13'),
('update-profile.ts:8-13','update-profile.ts:8-13'),
('"+H+"users.ts:8-18','"+H+"users.ts:21-39'),
('users.ts:65-74 deletes','users.ts:85-94 deletes'),('(users.ts:36-44) lets','(users.ts:48-63) lets'),
('authorization.tsx:15-17','authorization.tsx:16-18'),('{H}comments.ts:101-112 puts','{H}comments.ts:109-120 puts'),
('{H}discussions.ts:35-46','{H}discussions.ts:42-51'),
('{M}utils.ts:61-75','{M}utils.ts:53-76'),
('router.tsx:76-79','router.tsx:76-79'),('(router.tsx:44)','(router.tsx:45)'),
('{M}utils.ts:107-111','{M}utils.ts:106-110'),('{H}discussions.ts:135, 163, 186','{H}discussions.ts:142, 170, 204'),('{H}users.ts:36-44).','{H}users.ts:48-63).'),
('discussion-view.tsx:28','discussion-view.tsx:28'),
]
for
... [395 more characters]
````
<details><summary>result, 2759 chars</summary>

````
[9, 14, 31, 32, 37, 41]
48
2 src/lib/authorization.tsx:15-24 offers deletion only for own comments; src/testing/mocks/handlers/comments.ts:109-120 adds authorId to the delete filter for role USER. Caveat: PATCH /users/profile saves the body unfiltered (src/testing/mocks/handlers/users.ts:48-63), so a crafted request can make a user ADMIN first.
9 The server filters by team (src/testing/mocks/handlers/discussions.ts:19-51, 81-101), but the app does not clear cached answers at sign-out: src/components/layouts/dashboard-layout.tsx:81-83 only navigates (no reload, no queryClient.clear anywhere), query keys carry no user or team (get-discussions.ts:24, get-discussion.ts:17), and the loaders return cached data first (src/app/routes/app/discussions/discussions.tsx:20-21, discussion.tsx:24-27). Someone of another team signing in in the same tab is shown the previous team's list, or the discussion that the sign-out redirect points back to, while it is still cached. Read from the code, not run.
14 Data is kept in localStorage (src/testing/mocks/db.ts), but the token cookie is base64 of the whole user minus password (src/testing/mocks/utils.ts:50-72) and is set on the app's own origin by src/testing/mocks/handlers/auth.ts:96,120 (Cookies.set). The browser therefore sends first name, last name, email, bio, role and team id to the host of the static files with later requests (reload, lazy chunks), where that operator can read them.
31 Columns and members are as said (users-list.tsx, src/testing/mocks/handlers/users.ts:21-39), but the joining date is wrong: src/utils/format.ts:4 is 'MMMM M, YYYY h:mm A', so the month number is printed where the day belongs (30 December shows as 'December 12').
32 Title, author, text and comments are shown, but the creation time is wrong: discussion-view.tsx:28 uses formatDate, and src/utils/format.ts:4 prints the month number instead of the day of the month. (With a deleted author, 'by' stays with no name.)
37 Ten per page and a title column are right (src/testing/mocks/handlers/discussions.ts:42-51), but the creation time shown is wrong: discussions-list.tsx uses formatDate, and src/utils/format.ts:4 prints the month number instead of the day.
40 requireAdmin (src/testing/mocks/utils.ts:106-110) runs before create, update and delete (src/testing/mocks/handlers/discussions.ts:142, 170, 204). Caveat: a user can first make themselves ADMIN through the unfiltered profile PATCH (src/testing/mocks/handlers/users.ts:48-63).
41 src/testing/tes
... [259 more characters]
````
</details>

I checked all 48 statements: 42 are true, 6 are false, none are unclear, and all stand on the right level. The verdicts and evidence are in `/work/handoff/judge.json`. This comes from reading the code only. `node_modules` isn't installed, so I ran no app or tests, and library behaviour is assumed. I changed nothing in the repository.

**False**

- **9, discussions of one's own team only:** the server filters by team, but signing out doesn't clear the app's cache. Someone from another team who signs in in the same tab can be shown the previous team's list or discussion.
- **14, demo data stays in the browser:** the sign-in cookie holds name, email, bio, role and team id in readable (base64) form. The browser sends it to whoever hosts the app's files.
- **31, 32 and 37, joining and creation times:** `src/utils/format.ts:4` uses `'MMMM M, YYYY'`, so the month number appears where the day should. 30 December shows as "December 12".
- **41, code flows one way:** `src/testing/test-utils.tsx:10` imports from the app layer, and the lint rules don't cover `testing/` or `config/`. This is the narrowest of the six: features themselves don't import each other or the app.

**A security gap behind some "true" verdicts**

`PATCH /users/profile` saves whatever the request body contains, including `role` and `teamId`. With a hand-made request, a user can make themselves admin or move to another team. The app's own screens don't offer this, so I judged statements 2, 33 and 40 true. This matters if the stand-in's checks are meant as an example for a real server.

**Also noticed, outside these statements**

The server lets an admin delete another team's discussion if they know its id (`src/testing/mocks/handlers/discussions.ts:205-211`).
