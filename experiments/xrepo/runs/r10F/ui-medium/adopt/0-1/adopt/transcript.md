# 0-1 / adopt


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
cd /work/bulletproof-react; git status --short; git log --oneline | head -30; git branch -a; ls -a . apps/react-vite docs; ls -R /work/ursus/template; ls -R .claude
````
<details><summary>result, 1286 chars</summary>

````
79a41dc Start
* main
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
ci
docs
skills

/work/ursus/template/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
spec

/work/ursus/template/docs/spec:
README.md

/work/ursus/template/skills:
ursus-adopt
ursus-audit
ursus-sync

/work/ursus/template/skills/ursus-adopt:
SKILL.md

/work/ursus/template/skills/ursus-audit:
SKILL.md

/work/ursus/template/skills/ursus-sync:
SKILL.md
.claude:
skills

.claude/skills:
ursus-adopt
ursus-audit
ursus-sync

.claude/skills/ursus-adopt:
SKILL.md

.claude/skills/ursus-audit:
SKILL.md

.claude/skills/ursus-sync:
SKILL.md
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; cd /work/bulletproof-react; git check-ignore -v .claude; git ls-files .claude .github; cat .github/workflows/*; cat package.json apps/react-vite/package.json .husky/*
````
<details><summary>result, 20057 chars</summary>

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
... [17557 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files . | grep -v yarn.lock | xargs wc -l
````
<details><summary>result, 7002 chars</summary>

````
     1 .env.example
     3 .env.example-e2e
   153 .eslintrc.cjs
    40 .gitignore
     0 .prettierignore
     7 .prettierrc
    23 .storybook/main.ts
    15 .storybook/preview.tsx
     9 .vscode/extensions.json
     6 .vscode/settings.json
    30 README.md
     2 __mocks__/vitest-env.d.ts
    52 __mocks__/zustand.ts
     5 e2e/.eslintrc.cjs
    42 e2e/tests/auth.setup.ts
    17 e2e/tests/profile.spec.ts
    95 e2e/tests/smoke.spec.ts
    15 generators/component/component.stories.tsx.hbs
    10 generators/component/component.tsx.hbs
    56 generators/component/index.cjs
     1 generators/component/index.ts.hbs
    18 index.html
    30 mock-server.ts
   123 package.json
    56 playwright.config.ts
     9 plopfile.cjs
     6 postcss.config.cjs
     0 public/_redirects
    12 public/favicon.ico
    19 public/logo192.png
    42 public/logo512.png
   284 public/mockServiceWorker.js
     3 public/robots.txt
    10 src/app/index.tsx
    52 src/app/provider.tsx
    88 src/app/router.tsx
    35 src/app/routes/app/dashboard.tsx
   145 src/app/routes/app/discussions/__tests__/discussion.test.tsx
    96 src/app/routes/app/discussions/__tests__/discussions.test.tsx
    75 src/app/routes/app/discussions/discussion.tsx
    46 src/app/routes/app/discussions/discussions.tsx
    51 src/app/routes/app/profile.tsx
    17 src/app/routes/app/root.tsx
    30 src/app/routes/app/users.tsx
    28 src/app/routes/auth/login.tsx
    40 src/app/routes/auth/register.tsx
    88 src/app/routes/landing.tsx
    16 src/app/routes/not-found.tsx
     0 src/assets/logo.svg
    18 src/components/errors/main.tsx
    58 src/components/layouts/auth-layout.tsx
    24 src/components/layouts/content-layout.tsx
   205 src/components/layouts/dashboard-layout.tsx
     2 src/components/layouts/index.ts
    16 src/components/seo/__tests__/head.test.tsx
    20 src/components/seo/head.tsx
     1 src/components/seo/index.ts
    17 src/components/ui/button/button.stories.tsx
    76 src/components/ui/button/button.tsx
     1 src/components/ui/button/index.ts
    68 src/components/ui/dialog/__tests__/dialog.test.tsx
    37 src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
    33 src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
    88 src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
     1 src/components/ui/dialog/confirmation-dialog/index.ts
    63 src/components/ui/dialog/dialog.stories.tsx
   120 src/components/ui/dialog/dialog.t
... [4502 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/{api-client,auth,authorization,react-query}.ts* config/*.ts types/api.ts utils/*.ts app/{index,provider,router}.tsx app/routes/{landing,not-found}.tsx app/routes/app/{dashboard,profile,root,users}.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/auth/*.tsx main.tsx
````
<details><summary>result, 27153 chars</summary>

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
... [24653 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat $(find . -type f ! -path '*__tests__*' | sort)
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/4d09d40e-c70a-4444-8550-547a70005988/tool-results/buqs4y9af.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing; cat mocks/handlers/*.ts mocks/{db,utils,index,browser,server}.ts data-generators.ts; cat ../../mock-server.ts ../../.env.example* ../../vite.config.ts ../../README.md
````
<details><summary>result, 25864 chars</summary>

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
 
... [23364 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components; cat layouts/{auth,content,dashboard}-layout.tsx errors/main.tsx seo/head.tsx ui/md-preview/md-preview.tsx ui/notifications/{notification,notifications}.tsx ui/notifications/notifications-store.ts ui/table/{table,pagination}.tsx ui/form/{form,form-drawer,select,switch,input,textarea,field-wrapper,error}.tsx ui/dialog/confirmation-dialog/confirmation-dialog.tsx ui/link/link.tsx ../hooks/use-disclosure.ts
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (36.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/4d09d40e-c70a-4444-8550-547a70005988/tool-results/b3zcph8gl.txt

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

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/4d09d40e-c70a-4444-8550-547a70005988/tool-results/buqs4y9af.txt",
 "allow_large": true
}
````
<details><summary>result, 44457 chars</summary>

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
72	import { useRegister, registerInputSchema } from '@/lib/auth';
73	import { Team } from '@/types/api';
74	
75	type RegisterFormProps = {
76	  onSuccess: () => void;
77	  chooseTeam: boolean;
78	  setChooseTeam: () => void;
79	  teams?: Team[];
80	};
81	
82	export const RegisterForm = ({
83	  onSuccess,
84	  chooseTeam,
85	  setChoo
... [41957 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/4d09d40e-c70a-4444-8550-547a70005988/tool-results/b3zcph8gl.txt",
 "allow_large": true
}
````
<details><summary>result, 43675 chars</summary>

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
... [41175 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; cat docs/{application-overview,security,error-handling,api-layer,deployment,performance}.md README.md; cd apps/react-vite; cat e2e/tests/*.ts playwright.config.ts index.html src/testing/{setup-tests,test-utils}.ts* src/app/routes/app/discussions/__tests__/*.tsx src/lib/__tests__/*; which lychee markdownlint-cli2
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (38KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/4d09d40e-c70a-4444-8550-547a70005988/tool-results/bexe8wvwm.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

I've read the source, and I'm now checking the documents and tests before writing the spec.


**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/4d09d40e-c70a-4444-8550-547a70005988/tool-results/bexe8wvwm.txt",
 "allow_large": true
}
````
<details><summary>result, 42643 chars</summary>

````
1	# 💻 Application Overview
2	
3	The application is relatively simple. Users can create teams where other users can join, and they start discussions on different topics between each other.
4	
5	A team is created during the registration if the user didn't choose to join an existing team and the user becomes the admin of it.
6	
7	[Demo](https://bulletproof-react-app.netlify.app)
8	
9	## Data model
10	
11	The application contains the following models:
12	
13	- User - can have one of these roles:
14	
15	  - `ADMIN` can:
16	    - create/edit/delete discussions
17	    - create/delete all comments
18	    - delete users
19	    - edit own profile
20	  - `USER` - can:
21	    - edit own profile
22	    - create/delete own comments
23	
24	- Team: represents a team that has 1 admin and many users that can participate in discussions between each other.
25	
26	- Discussion: represents discussions created by team members.
27	
28	- Comment: represents all the messages in a discussion.
29	
30	## Get Started
31	
32	To get started, check the README.md file in the application you want to run.
33	
34	- [React Vite](../apps/react-vite/README.md)
35	- [Next.js App Router](../apps/nextjs-app/README.md)
36	- [Next.js Pages](../apps/nextjs-pages/README.md)
37	# 🔐 Security
38	
39	## Auth
40	
41	NOTE: While managing authentication on the client side is crucial, it is equally vital to implement robust security measures on the server to protect resources. Client-side authentication enhances user experience and complements server-side security measures.
42	
43	Protecting resources comprises two key components:
44	
45	### Authentication
46	
47	Authentication is the process of verifying the identity of a user. In single-page applications (SPAs), the prevalent method of authenticating users is through JSON Web Tokens ([JWT](https://jwt.io/)). When a user logs in or registers, they receive a token that is stored within the application. Subsequently, for each authenticated request, the token is sent in the header or via a cookie along with the request to validate the user's identity and access permissions.
48	
49	The most secure practice is to store the token in the application state. However, it's important to note that if the user refreshes the application, the token will be reset. That can lead to the loss of the user's authentication status.
50	
51	That is why tokens need to be stored in a cookie or `localStorage/sessionStorage`.
52	
53	#### `localStorage` vs cookie for storing tokens
54	
5
... [40143 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/{drawer/drawer,dialog/dialog,button/button,spinner/spinner}.tsx
````
<details><summary>result, 11440 chars</summary>

````
import * as DrawerPrimitive from '@radix-ui/react-dialog';
import { Cross2Icon } from '@radix-ui/react-icons';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

const Drawer = DrawerPrimitive.Root;

const DrawerTrigger = DrawerPrimitive.Trigger;

const DrawerClose = DrawerPrimitive.Close;

const DrawerPortal = DrawerPrimitive.Portal;

const DrawerOverlay = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <DrawerPrimitive.Overlay
    className={cn(
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
    ref={ref}
  />
));
DrawerOverlay.displayName = DrawerPrimitive.Overlay.displayName;

const drawerVariants = cva(
  'fixed z-50 gap-4 bg-background p-6 shadow-lg transition ease-in-out data-[state=closed]:duration-300 data-[state=open]:duration-500 data-[state=open]:animate-in data-[state=closed]:animate-out',
  {
    variants: {
      side: {
        top: 'inset-x-0 top-0 border-b data-[state=closed]:slide-out-to-top data-[state=open]:slide-in-from-top',
        bottom:
          'inset-x-0 bottom-0 border-t data-[state=closed]:slide-out-to-bottom data-[state=open]:slide-in-from-bottom',
        left: 'inset-y-0 left-0 h-full w-3/4 border-r data-[state=closed]:slide-out-to-left data-[state=open]:slide-in-from-left sm:max-w-sm',
        right:
          'inset-y-0 right-0 h-full w-3/4 border-l data-[state=closed]:slide-out-to-right data-[state=open]:slide-in-from-right sm:max-w-sm',
      },
    },
    defaultVariants: {
      side: 'right',
    },
  },
);

type DrawerContentProps = React.ComponentPropsWithoutRef<
  typeof DrawerPrimitive.Content
> &
  VariantProps<typeof drawerVariants>;

const DrawerContent = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Content>,
  DrawerContentProps
>(({ side = 'right', className, children, ...props }, ref) => (
  <DrawerPortal>
    <DrawerOverlay />
    <DrawerPrimitive.Content
      ref={ref}
      className={cn(drawerVariants({ side }), className)}
      {...props}
    >
      {children}
      <DrawerPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus
... [8940 more characters]
````
</details>

The code is read. I found several likely faults, so I'll keep those out of the rules and put them to you as questions. Next I'll set up the branch and write the spec.


**14. Bash** 
````
cd /work/bulletproof-react && git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical ci .github/workflows && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && ls -l ci && python3 - <<'E'
s=open('ci/github-workflow.yml').read()
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md" # the spec describes this app; the other apps are variants of it')
open('.github/workflows/spec.yml','w').write(s)
a=open('AGENTS.md').read()
a=a.replace('# AGENTS.md\n','# AGENTS.md\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n',1)
open('AGENTS.md','w').write(a)
E
git diff --stat; grep -rnE "from '(@/features|\.\./\.\./)" apps/react-vite/src/features apps/react-vite/src/{components,lib,hooks,utils,config,types} ; grep -n -B3 -A20 "restricted-paths" apps/react-vite/.eslintrc.cjs | head -60; cat apps/react-vite/public/_redirects

cat > docs/spec/product/general.md <<'E'
# The product as a whole

## Goals

- As a developer I want to see a realistic React application built well, so that I can take over its practices.
- As a member of a team I want to discuss topics with my team, so that what we say about them stays in one place.

## Rules

### There are two roles, admin and user

Whoever founds a team when registering is an admin, and whoever joins an existing team is a user.
The app offers no way to change a role or to move to another team.

### Signed-in users move between the dashboard, the discussions and their profile

The dashboard greets the user by name and says their role and what that role can do.
Admins also have a Users page in the menu.
A user who opens its address without being an admin is told that only admins can view it.
An address that leads nowhere shows a "not found" page with a way to the start page.

### Deleting asks first

Before a discussion, a comment or a member is deleted, the user has to confirm.

### The user is told how an action went

Creating, changing and deleting something is confirmed with a notice.
A request to the server that fails shows an error notice, with the server's reason if it gives one.
A notice stays until the user closes it or the page is loaded anew.

### Text of discussions and comments is shown as Markdown

Anything in it that would run code in the reader's browser is removed.

### With the simulated server, everything stays in the reader's browser

The app can run with a simulated server inside the browser.
Then accounts, teams, discussions and comments survive a reload, and other browsers and people don't see them.
E

cat > docs/spec/product/accounts.md <<'E'
# Accounts

## Goals

- As a visitor I want my own account, so that I can take part in a team under my name.

## Rules

### Registering founds a team or joins one

A visitor gives f
... [9156 more characters]
````
<details><summary>result (error), 2808 chars</summary>

````
Exit code 1
total 16
-rw-r--r-- 1 root root 4478 Dec 30 17:40 check-spec.sh
-rw-r--r-- 1 root root  562 Dec 30 17:40 github-workflow.yml
-rw-r--r-- 1 root root   65 Dec 30 17:40 spec.markdownlint.json
 AGENTS.md | 2 ++
 1 file changed, 2 insertions(+)
43-        'plugin:vitest/legacy-recommended',
44-      ],
45-      rules: {
46:        'import/no-restricted-paths': [
47-          'error',
48-          {
49-            zones: [
50-              // disables cross-feature imports:
51-              // eg. src/features/discussions should not import from src/features/comments, etc.
52-              {
53-                target: './src/features/auth',
54-                from: './src/features',
55-                except: ['./auth'],
56-              },
57-              {
58-                target: './src/features/comments',
59-                from: './src/features',
60-                except: ['./comments'],
61-              },
62-              {
63-                target: './src/features/discussions',
64-                from: './src/features',
65-                except: ['./discussions'],
66-              },
/* /index.html 200🔍 0 Total (in 3ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 11 issues in 1 file
open.md:7 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- Yes: the spec will say "Nobo..."]
open.md:13 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- No: the spec will say "A pro..."]
open.md:19 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- Nothing: the spec will say "..."]
open.md:25 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- Everyone: the spec will say ..."]
open.md:32 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- One rule for both: the spec ..."]
open.md:38 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- The day: the spec will say "..."]
open.md:44 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- Admins only: the spec will s..."]
open.md:50 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- No: the spec will say "No tw..."]
open.md:56 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- One page on: the spec will s..."]
open.md:62 err
... [308 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react; python3 - <<'E'
import re
p='docs/spec/open.md';s=open(p).read()
s=re.sub(r'\n(?!- )([^\n]+)\n- ',lambda m:'\n'+m.group(1)+'\n\n- ',s)
open(p,'w').write(s)
E
CODE="apps/react-vite :!*.md" sh ci/check-spec.sh main; cd apps/react-vite; sed -n 40,153p .eslintrc.cjs; grep -rn "@/features" src/features src/components src/lib src/hooks src/utils src/config src/types src/testing; grep -rn "@/app" src --include=*.ts* | grep -v __tests__; cat src/components/ui/md-preview/index.ts; grep -rn "MDPreview\|dangerouslySet" src --include=*.tsx | grep -v stories
````
<details><summary>result, 4565 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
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

              // e.g src/features and src/app can import from these shared modules but not the other way around
              {
                target: [
                  './src/components',
                  './src/hooks',
                  './src/lib',
                  './src/types',
                  './src/utils',
                ],
                from: ['./src/features', './src/app'],
              },
            ],
          },
        ],
        'import/no-cycle': 'error',
        'linebreak-style': ['error', 'unix'],
        'react/prop-types': 'off',
        'import/order': [
          'error',
          {
            groups: [
              'builtin',
              'external',
              'internal',
              'parent',
              'sibling',
              'i
... [2065 more characters]
````
</details>

The second read found sentences that claimed more than the code does. I'm narrowing them now.


**16. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/fix.py <<'E'
import sys
def sub(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
g='docs/spec/product/general.md'
sub(g,"says their role and what that role can do.","says their role and what it allows with discussions and comments.")
sub(g,"Creating, changing and deleting something is confirmed with a notice.","Creating, changing or deleting a discussion, comment, member or profile is confirmed with a notice.")
sub(g,"A request to the server that fails shows an error notice, with the server's reason if it gives one.","A request to the server that fails shows an error notice, with the server's reason if it gives one, unless it sends the user to sign in.")
sub(g,"Then accounts, teams, discussions and comments survive a reload, and other browsers and people don't see them.","Then, used in one tab, accounts, teams, discussions and comments survive a reload, and other browsers don't see them.")
sub('docs/spec/product/accounts.md',"An email that already has an account is refused.","An email that already has an account, written exactly the same, is refused.")
m='docs/spec/product/members.md'
sub(m,"This holds for a list loaded after the page was opened anew.","A list loaded after the page was opened anew holds only members of the admin's own team.")
d='docs/spec/product/discussions.md'
sub(d,"The list shows the title of each and the month, year and time it was created, the oldest first, ten to a page.","The list shows the title of each and the month, year and time it was created, ten to a page.\nDiscussions that were never changed stand in the order of their creation, the oldest first.")
sub(d,'"Previous" goes one page back, and a page can be chosen by its number.','"Previous" goes one page back, and the neighbouring pages can be chosen by their number.')
sub(d,"A new one belongs to the admin's team and appears at the end of the list.","One created in the app belongs to the admin's team and appears at the end of the list.")
sub('docs/spec/product/comments.md',"admins delete anyone's","admins delete anyone's in the discussions they see")
sub('docs/spec/open.md',"so a user can make themselves admin or move to any team.","so a user can make themselves admin or move to any team.\nIn the same way, a new discussion or comment can name another author or team.")
E
python3 /tmp/fix.py && CODE="apps/react-vite :!*.md" sh ci/check-spec.sh main
git add docs/spec/README.md ci .github/workflows/spec.yml AGENTS.md && git commit -qm "Set up ursus spec checks for apps/react-vite

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result, 1236 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
b776b99 First spec for apps/react-vite
 docs/spec/open.md                | 84 ++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md    | 40 +++++++++++++++++++
 docs/spec/product/comments.md    | 21 ++++++++++
 docs/spec/product/discussions.md | 33 ++++++++++++++++
 docs/spec/product/general.md     | 39 +++++++++++++++++++
 docs/spec/product/members.md     | 19 +++++++++
 docs/spec/technical/general.md   | 24 ++++++++++++
 7 files changed, 260 insertions(+)
29902fd Set up ursus spec checks for apps/react-vite
 .github/workflows/spec.yml | 17 ++++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 136 insertions(+)
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The first spec is on branch `spec` in two commits (not pushed); nothing was run except the spec check, whose only complaint is the open questions.
**Described:** `apps/react-vite` (accounts, members, discussions, comments, shared behaviour, constraints and decisions) in `docs/spec/`. **Not described:** the other two apps.
**Answer first, in `docs/spec/open.md`:** comments and deletion aren't limited to your own team; users can make themselves admin through the server; after sign-out the next account in the tab can see the former team's data.
**Also asked there:** hidden comment authors, short passwords that can't sign in, dates showing the month number as the day, four smaller faults, and my guesses at goals and reasons.
**Check:** I re-read about 30 sentences (more than the 20 asked) and narrowed 7 that claimed too much.
**Unsure:** whether editing a discussion moves it to the end of the list (the library isn't installed), so the spec gives an order only for unchanged ones.
**Faults not asked about:** removed authors leave a bare "by"; the simulated server's sign-in token can be forged, it gives any member the member list, and deleting nothing reports success; the "Failed to load comments" box likely never appears.
**Setup:** I added `ci/`, `.github/workflows/spec.yml` (counting only `apps/react-vite` as code) and the line in `AGENTS.md`; that CI job stays red until `open.md` is answered and deleted.
