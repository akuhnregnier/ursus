# 0-2 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; git status --short; git branch -a; git log --oneline | head -30; ls -a . apps apps/react-vite .github .github/workflows docs; ls -aR /work/ursus/template; cat /work/ursus/template/docs/spec/README.md /work/ursus/template/ci/*
````
<details><summary>result, 12031 chars</summary>

````
* main
186eb76 Start
.:
.
..
.claude
.git
.github
.gitignore
.husky
AGENTS.md
LICENSE
README.md
apps
docs
package.json

.github:
.
..
workflows

.github/workflows:
.
..
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml

apps:
.
..
nextjs-app
nextjs-pages
react-vite

apps/react-vite:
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

docs:
.
..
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
state-management.md
testing.md
/work/ursus/template:
.
..
ci
docs
skills

/work/ursus/template/ci:
.
..
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
.
..
spec

/work/ursus/template/docs/spec:
.
..
README.md

/work/ursus/template/skills:
.
..
ursus-adopt
ursus-audit
ursus-sync

/work/ursus/template/skills/ursus-adopt:
.
..
SKILL.md

/work/ursus/template/skills/ursus-audit:
.
..
SKILL.md

/work/ursus/template/skills/ursus-sync:
.
..
SKILL.md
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
4. Would changing it be expensive, or woul
... [9531 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files .. ../../.claude ../../.husky ../../package.json | grep -v nextjs; wc -c $(git ls-files src e2e generators mock-server.ts vite.config.ts index.html .env* playwright.config.ts package.json README.md) | tail -1; wc -l $(git ls-files src mock-server.ts e2e); cat ../../.husky/* ../../package.json ../../.github/workflows/react-vite-ci.yml; which lychee markdownlint-cli2
````
<details><summary>result, 14256 chars</summary>

````
../../.claude/skills/ursus-adopt/SKILL.md
../../.claude/skills/ursus-audit/SKILL.md
../../.claude/skills/ursus-sync/SKILL.md
../../.husky/pre-commit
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
generators/component/component.stories.tsx.hbs
generators/component/component.tsx.hbs
generators/component/index.cjs
generators/component/index.ts.hbs
index.html
mock-server.ts
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public/_redirects
public/favicon.ico
public/logo192.png
public/logo512.png
public/mockServiceWorker.js
public/robots.txt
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
src/components/ui/button/button.stories.tsx
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.stories.tsx
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.stories.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.stories.tsx
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/ind
... [11756 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in testing/mocks/handlers/auth.ts testing/mocks/handlers/users.ts testing/mocks/utils.ts; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 11621 chars</summary>

````
=== testing/mocks/handlers/auth.ts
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
    88	      
... [9121 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in testing/mocks/handlers/{discussions,comments,teams,index}.ts testing/mocks/{db,index,browser}.ts; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 16700 chars</summary>

````
=== testing/mocks/handlers/discussions.ts
     1	import { HttpResponse, http } from 'msw';
     2	
     3	import { env } from '@/config/env';
     4	
     5	import { db, persistDb } from '../db';
     6	import {
     7	  requireAuth,
     8	  requireAdmin,
     9	  sanitizeUser,
    10	  networkDelay,
    11	} from '../utils';
    12	
    13	type DiscussionBody = {
    14	  title: string;
    15	  body: string;
    16	};
    17	
    18	export const discussionsHandlers = [
    19	  http.get(`${env.API_URL}/discussions`, async ({ cookies, request }) => {
    20	    await networkDelay();
    21	
    22	    try {
    23	      const { user, error } = requireAuth(cookies);
    24	      if (error) {
    25	        return HttpResponse.json({ message: error }, { status: 401 });
    26	      }
    27	
    28	      const url = new URL(request.url);
    29	
    30	      const page = Number(url.searchParams.get('page') || 1);
    31	
    32	      const total = db.discussion.count({
    33	        where: {
    34	          teamId: {
    35	            equals: user?.teamId,
    36	          },
    37	        },
    38	      });
    39	
    40	      const totalPages = Math.ceil(total / 10);
    41	
    42	      const result = db.discussion
    43	        .findMany({
    44	          where: {
    45	            teamId: {
    46	              equals: user?.teamId,
    47	            },
    48	          },
    49	          take: 10,
    50	          skip: 10 * (page - 1),
    51	        })
    52	        .map(({ authorId, ...discussion }) => {
    53	          const author = db.user.findFirst({
    54	            where: {
    55	              id: {
    56	                equals: authorId,
    57	              },
    58	            },
    59	          });
    60	          return {
    61	            ...discussion,
    62	            author: author ? sanitizeUser(author) : {},
    63	          };
    64	        });
    65	      return HttpResponse.json({
    66	        data: result,
    67	        meta: {
    68	          page,
    69	          total,
    70	          totalPages,
    71	        },
    72	      });
    73	    } catch (error: any) {
    74	      return HttpResponse.json(
    75	        { message: error?.message || 'Server Error' },
    76	        { status: 500 },
    77	      );
    78	    }
    79	  }),
    80	
    81	  http.get(
    82	    `${env.API_URL}/discussions/:discussionId`,
    83	    async ({ params, cookies }) => {
    84	      await networkDelay();
... [14200 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in lib/{api-client,auth,authorization,react-query}.ts* config/*.ts main.tsx app/{index,provider,router}.tsx types/api.ts utils/format.ts; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 17544 chars</summary>

````
=== lib/api-client.ts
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
=== lib/auth.tsx
     1	import { configureAuth } from 'react-query-auth';
     2	import { Navigate, useLocation } from 'react-router';
     3	import { z } from 'zod';
     4	
     5	import { paths } from '@/config/paths';
     6	import { AuthResponse, User } from '@/types/api';
     7	
     8	import { api } from './api-client';
     9	
    10	// api call definitions for auth (types, schemas, requests):
    11	// these are not part of features as this is a module shared across features
    12	
    13	const getUser = async (): Promise<User> => {
    14	  const response = await api.get('/auth/me');
    15	
    16	  return response.data;
    17	};
    18	
    19	const logout = (): Promise<void> => {
    20	  return api.post('/auth/logout');
    21	};
    22	
    23	export const loginInputSchema = z.object({
    24	  email: z.string().min(1, 'Required').email('Invalid email'),
    25	  password: z.string().min(5, 'Required'),
    26	});
    27	
    28	export type LoginInput = z.infer<typeof loginInputSchema>;
    29	const loginWithEmailAndPassword = (data: LoginInput): Pr
... [15044 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in features/{discussions,comments}/{api,components}/*; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (31.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/aa8ff08a-905b-4df8-a9bc-0519e3fbdd8f/tool-results/bv2dr0y6t.txt

Preview (first 2KB):
=== features/discussions/api/create-discussion.ts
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
=== features/discussions/api/delete-discussion.ts
     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
     2	
     3	import { api } from '@/lib/api-client';
     4	import { MutationConfig } from '@/lib/react-query';
     5	
     6	import { getDiscussionsQueryOptions } from './get-discussions';
     7	
     8	export const deleteDiscussion = ({
     9	  discussionId,
    10	}: {
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in features/{auth,users,teams}/*/*.ts* app/routes/*.tsx app/routes/{app,auth}/*.tsx app/routes/app/discussions/*.tsx; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/aa8ff08a-905b-4df8-a9bc-0519e3fbdd8f/tool-results/by5pkk4mq.txt

Preview (first 2KB):
=== features/auth/components/login-form.tsx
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
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in components/layouts/*.tsx components/errors/main.tsx components/seo/head.tsx components/ui/md-preview/md-preview.tsx components/ui/notifications/{notification.tsx,notifications.tsx,notifications-store.ts} components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form,form-drawer,select,switch,error,field-wrapper}.tsx components/ui/table/{table,pagination}.tsx hooks/use-disclosure.ts; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/aa8ff08a-905b-4df8-a9bc-0519e3fbdd8f/tool-results/bdvrb551l.txt

Preview (first 2KB):
=== components/layouts/auth-layout.tsx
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
...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat README.md .env.example .env.example-e2e mock-server.ts vite.config.ts package.json index.html e2e/tests/* public/_redirects public/robots.txt
````
<details><summary>result, 12643 chars</summary>

````
# React Vite Application

## Get Started

Prerequisites:

- Node 20+
- Yarn 1.22+

To set up the app execute the following commands.

```bash
git clone https://github.com/alan2207/bulletproof-react.git
cd bulletproof-react
cd apps/react-vite
cp .env.example .env
yarn install
```

##### `yarn dev`

Runs the app in the development mode.\
Open [http://localhost:3000](http://localhost:3000) to view it in the browser.

##### `yarn build`

Builds the app for production to the `dist` folder.\
It correctly bundles React in production mode and optimizes the build for the best performance.

See the section about [deployment](https://vitejs.dev/guide/static-deploy) for more information.
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } from './src/config/env';
import { initializeDb } from './src/testing/mocks/db';
import { handlers } from './src/testing/mocks/handlers';

const app = express();

app.use(
  cors({
    origin: env.APP_URL,
    credentials: true,
  }),
);

app.use(express.json());
app.use(logger());
app.use(createMiddleware(...handlers));

initializeDb().then(() => {
  console.log('Mock DB initialized');
  app.listen(env.APP_MOCK_API_PORT, () => {
    console.log(
      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
    );
  });
});
/// <reference types="vitest" />
/// <reference types="vite/client" />

import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';
import viteTsconfigPaths from 'vite-tsconfig-paths';

export default defineConfig({
  base: './',
  plugins: [react(), viteTsconfigPaths()],
  server: {
    port: 3000,
  },
  preview: {
    port: 3000,
  },
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: './src/testing/setup-tests.ts',
    exclude: ['**/node_modules/**', '**/e2e/**'],
    coverage: {
      include: ['src/**'],
    },
  },
  optimizeDeps: { exclude: ['fsevents'] },
  build: {
    rollupOptions: {
      external: ['fs/promises'],
      output: {
        experimentalMinChunkSize: 3500,
      },
    },
  },
});
{
  "name": "bulletproof-react-vite",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
... [10143 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/docs; cat application-overview.md security.md deployment.md error-handling.md; cat ../README.md
````
<details><summary>result, 12080 chars</summary>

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
... [9580 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/aa8ff08a-905b-4df8-a9bc-0519e3fbdd8f/tool-results/bv2dr0y6t.txt"
}
````
<details><summary>result, 36033 chars</summary>

````
1	=== features/discussions/api/create-discussion.ts
2	     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
3	     2	import { z } from 'zod';
4	     3	
5	     4	import { api } from '@/lib/api-client';
6	     5	import { MutationConfig } from '@/lib/react-query';
7	     6	import { Discussion } from '@/types/api';
8	     7	
9	     8	import { getDiscussionsQueryOptions } from './get-discussions';
10	     9	
11	    10	export const createDiscussionInputSchema = z.object({
12	    11	  title: z.string().min(1, 'Required'),
13	    12	  body: z.string().min(1, 'Required'),
14	    13	});
15	    14	
16	    15	export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;
17	    16	
18	    17	export const createDiscussion = ({
19	    18	  data,
20	    19	}: {
21	    20	  data: CreateDiscussionInput;
22	    21	}): Promise<Discussion> => {
23	    22	  return api.post(`/discussions`, data);
24	    23	};
25	    24	
26	    25	type UseCreateDiscussionOptions = {
27	    26	  mutationConfig?: MutationConfig<typeof createDiscussion>;
28	    27	};
29	    28	
30	    29	export const useCreateDiscussion = ({
31	    30	  mutationConfig,
32	    31	}: UseCreateDiscussionOptions = {}) => {
33	    32	  const queryClient = useQueryClient();
34	    33	
35	    34	  const { onSuccess, ...restConfig } = mutationConfig || {};
36	    35	
37	    36	  return useMutation({
38	    37	    onSuccess: (...args) => {
39	    38	      queryClient.invalidateQueries({
40	    39	        queryKey: getDiscussionsQueryOptions().queryKey,
41	    40	      });
42	    41	      onSuccess?.(...args);
43	    42	    },
44	    43	    ...restConfig,
45	    44	    mutationFn: createDiscussion,
46	    45	  });
47	    46	};
48	=== features/discussions/api/delete-discussion.ts
49	     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
50	     2	
51	     3	import { api } from '@/lib/api-client';
52	     4	import { MutationConfig } from '@/lib/react-query';
53	     5	
54	     6	import { getDiscussionsQueryOptions } from './get-discussions';
55	     7	
56	     8	export const deleteDiscussion = ({
57	     9	  discussionId,
58	    10	}: {
59	    11	  discussionId: string;
60	    12	}) => {
61	    13	  return api.delete(`/discussions/${discussionId}`);
62	    14	};
63	    15	
64	    16	type UseDeleteDiscussionOptions = {
65	    17	  mutationConfig?: MutationConfig<typeof deleteDiscussion>;
66	    18	};
67	    19	
68	    20	export const useDeleteDiscussion = ({
69	    21
... [33533 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in features/{auth,users,teams}/*/*.ts*; do case $f in *__tests__*) continue;; esac; echo "=== $f"; cat -n $f; done
````
<details><summary>result, 17382 chars</summary>

````
=== features/auth/components/login-form.tsx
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
=== features/auth/components/register-form.tsx
     1	import * as React from 'react';
     2	import { Link, useSearchParams } from 'react-router';
     3	
     4	import { Button } from '@/components/ui/button';
     5	import { Form, Input, Select, Label, Switch } from '@/components/ui/form'
... [14882 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in app/routes/*.tsx app/routes/{app,auth}/*.tsx app/routes/app/discussions/*.tsx; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 16817 chars</summary>

````
=== app/routes/landing.tsx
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
    57	                href="https://github.com/alan2207/bulletproof-re
... [14317 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in components/layouts/*.tsx components/errors/main.tsx components/seo/head.tsx components/ui/md-preview/md-preview.tsx components/ui/notifications/{notification.tsx,notifications.tsx,notifications-store.ts}; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 17312 chars</summary>

````
=== components/layouts/auth-layout.tsx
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
=== components/layouts/content-layout.tsx
     1	import * as React from 'react';
     2	
     3	import { Head } from '../seo';
     4	
     5	type ContentLayoutProps = {
     6	  children: React.ReactNode;
     7	  title: string;
     8	};
     9	
    10	export const ContentLayout = ({ children, title }: ContentLayoutProps) => {
    11	  return (
    12	    <>
    13	      <Head 
... [14812 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form,form-drawer,select,switch,error,field-wrapper}.tsx components/ui/table/{table,pagination}.tsx components/ui/drawer/drawer.tsx components/ui/link/link.tsx hooks/use-disclosure.ts testing/data-generators.ts ; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2222 chars</summary>

````
<persisted-output>
Output too large (35KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/aa8ff08a-905b-4df8-a9bc-0519e3fbdd8f/tool-results/bd0abeyxh.txt

Preview (first 2KB):
=== components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
     1	import { CircleAlert, Info } from 'lucide-react';
     2	import * as React from 'react';
     3	import { useEffect } from 'react';
     4	
     5	import { Button } from '@/components/ui/button';
     6	import { useDisclosure } from '@/hooks/use-disclosure';
     7	
     8	import {
     9	  Dialog,
    10	  DialogContent,
    11	  DialogFooter,
    12	  DialogHeader,
    13	  DialogTitle,
    14	  DialogTrigger,
    15	} from '../dialog';
    16	
    17	export type ConfirmationDialogProps = {
    18	  triggerButton: React.ReactElement;
    19	  confirmButton: React.ReactElement;
    20	  title: string;
    21	  body?: string;
    22	  cancelButtonText?: string;
    23	  icon?: 'danger' | 'info';
    24	  isDone?: boolean;
    25	};
    26	
    27	export const ConfirmationDialog = ({
    28	  triggerButton,
    29	  confirmButton,
    30	  title,
    31	  body = '',
    32	  cancelButtonText = 'Cancel',
    33	  icon = 'danger',
    34	  isDone = false,
    35	}: ConfirmationDialogProps) => {
    36	  const { close, open, isOpen } = useDisclosure();
    37	  const cancelButtonRef = React.useRef(null);
    38	
    39	  useEffect(() => {
    40	    if (isDone) {
    41	      close();
    42	    }
    43	  }, [isDone, close]);
    44	
    45	  return (
    46	    <Dialog
    47	      open={isOpen}
    48	      onOpenChange={(isOpen) => {
    49	        if (!isOpen) {
    50	          close();
    51	        } else {
    52	          open();
    53	        }
    54	      }}
    55	    >
    56	      <DialogTrigger asChild>{triggerButton}</DialogTrigger>
    57	      <DialogContent className="sm:max-w-[425px]">
    58	        <DialogHeader className="flex">
    59	          <DialogTitle className="flex items-center gap-2">
    60	            {' '}
    61	            {icon === 'danger' && (
    62	              <CircleAlert className="size-6 text-red-600" aria-hidden="true" />
    63	            )}
...
</persisted-output>
````
</details>

Still reading the app. Next are the shared form, table and dialog pieces and the test data, and then I'll write the spec on branch `spec`.


**17. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/aa8ff08a-905b-4df8-a9bc-0519e3fbdd8f/tool-results/bd0abeyxh.txt"
}
````
<details><summary>result, 40268 chars</summary>

````
1	=== components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
2	     1	import { CircleAlert, Info } from 'lucide-react';
3	     2	import * as React from 'react';
4	     3	import { useEffect } from 'react';
5	     4	
6	     5	import { Button } from '@/components/ui/button';
7	     6	import { useDisclosure } from '@/hooks/use-disclosure';
8	     7	
9	     8	import {
10	     9	  Dialog,
11	    10	  DialogContent,
12	    11	  DialogFooter,
13	    12	  DialogHeader,
14	    13	  DialogTitle,
15	    14	  DialogTrigger,
16	    15	} from '../dialog';
17	    16	
18	    17	export type ConfirmationDialogProps = {
19	    18	  triggerButton: React.ReactElement;
20	    19	  confirmButton: React.ReactElement;
21	    20	  title: string;
22	    21	  body?: string;
23	    22	  cancelButtonText?: string;
24	    23	  icon?: 'danger' | 'info';
25	    24	  isDone?: boolean;
26	    25	};
27	    26	
28	    27	export const ConfirmationDialog = ({
29	    28	  triggerButton,
30	    29	  confirmButton,
31	    30	  title,
32	    31	  body = '',
33	    32	  cancelButtonText = 'Cancel',
34	    33	  icon = 'danger',
35	    34	  isDone = false,
36	    35	}: ConfirmationDialogProps) => {
37	    36	  const { close, open, isOpen } = useDisclosure();
38	    37	  const cancelButtonRef = React.useRef(null);
39	    38	
40	    39	  useEffect(() => {
41	    40	    if (isDone) {
42	    41	      close();
43	    42	    }
44	    43	  }, [isDone, close]);
45	    44	
46	    45	  return (
47	    46	    <Dialog
48	    47	      open={isOpen}
49	    48	      onOpenChange={(isOpen) => {
50	    49	        if (!isOpen) {
51	    50	          close();
52	    51	        } else {
53	    52	          open();
54	    53	        }
55	    54	      }}
56	    55	    >
57	    56	      <DialogTrigger asChild>{triggerButton}</DialogTrigger>
58	    57	      <DialogContent className="sm:max-w-[425px]">
59	    58	        <DialogHeader className="flex">
60	    59	          <DialogTitle className="flex items-center gap-2">
61	    60	            {' '}
62	    61	            {icon === 'danger' && (
63	    62	              <CircleAlert className="size-6 text-red-600" aria-hidden="true" />
64	    63	            )}
65	    64	            {icon === 'info' && (
66	    65	              <Info className="size-6 text-blue-600" aria-hidden="true" />
67	    66	            )}
68	    67	            {title}
69	    68	          </DialogTitle>
70	    69	        </DialogHeader>
71	    70	
72	    71	        <div className="mt-3 text-center sm
... [37768 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/app/routes/app/discussions/__tests__/*.tsx src/testing/test-utils.tsx src/testing/setup-tests.ts src/features/auth/components/__tests__/* src/lib/__tests__/*; cat public/mockServiceWorker.js | head -30; cat .gitignore e2e/.eslintrc.cjs playwright.config.ts
````
<details><summary>result, 16006 chars</summary>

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
... [13506 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react; cat docs/project-structure.md docs/state-management.md docs/api-layer.md; cat apps/react-vite/.eslintrc.cjs; grep -rn "@/features\|@/app\|dangerouslySetInnerHTML\|innerHTML" apps/react-vite/src --include=*.ts* | grep -v "^apps/react-vite/src/app/" ; cat apps/react-vite/.storybook/main.ts apps/react-vite/src/testing/mocks/server.ts
````
<details><summary>result, 18194 chars</summary>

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
... [15694 more characters]
````
</details>

**20. MarkChapter** 
````
{
 "title": "Writing the spec"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**21. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical ci .github/workflows && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && cp ci/github-workflow.yml .github/workflows/spec.yml
sed -i 's|^      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"|      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md" # the other apps are variants of this one and have no spec of their own|' .github/workflows/spec.yml
sed -i '0,/^## Project Overview/s//Before you change anything, read `docs\/spec\/README.md`: it says what the product has to do and how code and spec are kept together.\nThe spec describes `apps\/react-vite`; the other apps are variants of it.\n\n## Project Overview/' AGENTS.md

cat > docs/spec/product/general.md <<'EOF'
# The product as a whole

## Goals

- As a developer I want to see a small but complete team discussion app built well, so that I can take over its practices for my own React app.

## Rules

### There are two roles: admin and member

Whoever founds a team when registering is its admin, and whoever joins an existing team is a member.
The app offers no way to change a role or to move to another team.

### Deleting asks for confirmation

Before a discussion, a comment or a user is deleted, the app asks whether it should be.

### A form closes only when saving worked

A form that opens beside the page closes and a success message appears once the change is saved.
If saving fails, the form stays open with what was typed.

### Messages stay until closed

A request that the server refuses or that fails shows an error message, with the server's explanation if it sends one.
Error and success messages stay until the user closes them.

### Discussions and comments are written in Markdown

Their text is shown formatted.
Anything in it that could run code in the reader's browser is removed.

### With the built-in demo server, data stays in the visitor's browser

Whoever runs the app can switch on a demo server that lives inside the app.
Accounts, teams, discussions and comments are then kept in that browser only, and nobody on another device sees them.
While only one tab is in use, they are still there after a reload.
EOF

cat > docs/spec/product/accounts.md <<'EOF'
# Accounts, teams and signing in

## Goals

- As a visitor I want to set up a team or join one with little effort, so that I can start discussing.

## Rules

### Registering asks for name, email, password and a team

First name, last name, email address, password and a team are required.
The team is either a new one, given by its name, or an existing one, picked from a list.
The password needs at least 3 characters.
Registering signs the new user in.

### An email address can be registered once

Registering with the address of an existing account, written exactly the same, is refused.

### Anyone can join any team

No invitation or approval is needed.
The name
... [8672 more characters]
````
<details><summary>result, 290 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
 M AGENTS.md
?? .github/workflows/spec.yml
?? ci/
?? docs/spec/
````
</details>

**22. Bash** 
````
cat > /tmp/fix.py <<'EOF'
import re
def sub(f,a,b):
    p='docs/spec/'+f; s=open(p).read(); assert a in s,(f,a); open(p,'w').write(s.replace(a,b,1))
sub('product/general.md','### A form closes only when saving worked','### A form beside the page closes itself once saving worked')
sub('product/general.md','A form that opens beside the page closes and a success message appears once the change is saved.','Once the change is saved, the form closes and a success message appears.')
sub('product/general.md','Error and success messages stay until the user closes them.','Error and success messages don\'t disappear by themselves; loading the page anew clears them.')
sub('product/general.md','### Messages stay until closed','### Refusals and failures are reported')
sub('product/accounts.md','Registering signs the new user in.','Registering signs the new user in, if the details are short and use only Western European characters.')
sub('product/discussions.md','The server lists and hands out a discussion only to members of its team.','Asked for the list or for one discussion, the server gives only those of the user\'s own team.')
sub('product/discussions.md','the time it was created and the name of its author.','the time it was created and, while the account exists, the name of its author.')
p='docs/spec/open.md'; s=open(p).read()
new='''## 1. Which names and texts must work? (Registering, A sign-in lasts over a reload)

The demo server in the browser packs the whole profile into the sign-in token. With a character outside the Western European ones (such as "Ł", Cyrillic or an emoji) in a name or the profile text, signing in fails, and so does it, by the browser's cookie limit, with a very long text.
Registering such a name creates the account and then reports an error.

- All must work: "Names and texts in any language and of any length work."
- Limit them: say what is allowed, and the forms have to refuse the rest.

'''
parts=re.split(r'(?m)^(?=## )',s)
head,qs=parts[0],parts[1:]
qs.insert(1,new)
qs=[re.sub(r'^## \d+\.',f'## {i}.',q) for i,q in enumerate(qs,1)]
open(p,'w').write(head+''.join(qs))
EOF
python3 -I /tmp/fix.py
cat > /tmp/spec-evidence.txt <<'EOF'
paths relative to apps/react-vite ; S=src H=src/testing/mocks/handlers U=src/testing/mocks/utils.ts
general: roles H/auth.ts:53-79; no change UI users/components/update-profile.tsx:64-85
 confirm delete-discussion.tsx:29, delete-comment.tsx:29, delete-user.tsx:29
 form closes S/components/ui/form/form-drawer.tsx:33-37; success create-discussion.tsx:17, update-discussion.tsx:22, create-comment.tsx:21, update-profile.tsx:17
 errors S/lib/api-client.ts:25-31; no timer notifications-store.ts:19-31; reload api-client.ts:37
 markdown md-preview.tsx:15
 demo data mocks/index.ts:4, mocks/db.ts:76,80-97; persist H/auth.ts:57,88 H/discussions.ts:148,182,212 H/comments.ts:88,121 H/users.ts:65,95
accounts: fields S/lib/auth.tsx:33-52; team list register-form.tsx:77-93; signs in auth.ts:90-102, U:6-12
 email once H
... [1938 more characters]
````
<details><summary>result, 1316 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
11
 AGENTS.md | 3 +++
 1 file changed, 3 insertions(+)
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
3b3d77e Set up the spec check and point agents to the spec
dcd79dd Add the first spec for apps/react-vite
186eb76 Start
# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.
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
          CODE: "apps/react-vite :!*.md" # the other apps are variants of this one and have no spec of their own
````
</details>

The first spec is on branch `spec` in two commits (not pushed); I only read the code, and the spec check fails only because `docs/spec/open.md` is waiting for your answers.
**Described:** roles and general behaviour, accounts, discussions, comments, profile and team members, and how it's built. **Not:** the other two apps, Storybook, code generators, visual design.
**Checked against the code:** I found 5 sentences that claimed too much and narrowed or reworded them.
**Answer first, in [open.md](docs/spec/open.md):** requests can make a member an admin (1); some names and long profile texts break sign-in (2); passwords of 3–4 characters register but can't sign in (3); other teams' data isn't fully protected (4).
It holds 11 questions: ten possible faults, plus one asking you to confirm the goals, reasons and constraints I inferred.
**Also seen, not asked:** edited titles stay old in the list for a while; deleted users leave a blank "by"; deleted discussions keep their comments; failed comment loading says "No Comments Found"; two tabs can overwrite each other's demo data.
**Unsure:** "oldest first" relies on the mock library's order; I left discussion order unstated and didn't test whether a crafted sign-in link can redirect off-site; the demo's sign-in token is unsigned.
