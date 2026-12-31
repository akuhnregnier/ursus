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
cd /work/bulletproof-react; git status --short; git log --oneline | head -20; git branch -a; ls -a . docs apps/react-vite /work/ursus /work/ursus/template; find /work/ursus/template -type f; ls -a .claude/skills .github/workflows .husky
````
<details><summary>result, 1241 chars</summary>

````
6f8104b Start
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

/work/ursus:
.
..
template

/work/ursus/template:
.
..
ci
docs
skills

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
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
.claude/skills:
.
..
ursus-adopt
ursus-audit
ursus-sync

.github/workflows:
.
..
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml

.husky:
.
..
pre-commit
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; cat /work/bulletproof-react/.github/workflows/react-vite-ci.yml /work/bulletproof-react/.husky/pre-commit /work/bulletproof-react/package.json; diff -r skills /work/bulletproof-react/.claude/skills && echo same
````
<details><summary>result, 12833 chars</summary>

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
... [10333 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; find src e2e generators mock-server.ts -type f | grep -v '\.stories\.' | xargs wc -l; cat package.json .env.example* README.md
````
<details><summary>result, 10474 chars</summary>

````
    57 src/hooks/__tests__/use-disclosure.test.ts
    11 src/hooks/use-disclosure.ts
     0 src/assets/logo.svg
    83 src/lib/__tests__/authorization.test.tsx
    89 src/lib/auth.tsx
    42 src/lib/api-client.ts
    82 src/lib/authorization.tsx
    26 src/lib/react-query.ts
    40 src/app/routes/auth/register.tsx
    28 src/app/routes/auth/login.tsx
    35 src/app/routes/app/dashboard.tsx
    51 src/app/routes/app/profile.tsx
    75 src/app/routes/app/discussions/discussion.tsx
    46 src/app/routes/app/discussions/discussions.tsx
    96 src/app/routes/app/discussions/__tests__/discussions.test.tsx
   145 src/app/routes/app/discussions/__tests__/discussion.test.tsx
    30 src/app/routes/app/users.tsx
    17 src/app/routes/app/root.tsx
    88 src/app/routes/landing.tsx
    16 src/app/routes/not-found.tsx
    52 src/app/provider.tsx
    88 src/app/router.tsx
    10 src/app/index.tsx
    97 src/testing/test-utils.tsx
    10 src/testing/mocks/index.ts
   101 src/testing/mocks/db.ts
     5 src/testing/mocks/browser.ts
     5 src/testing/mocks/server.ts
   131 src/testing/mocks/handlers/comments.ts
    23 src/testing/mocks/handlers/index.ts
   104 src/testing/mocks/handlers/users.ts
    22 src/testing/mocks/handlers/teams.ts
   165 src/testing/mocks/handlers/auth.ts
   222 src/testing/mocks/handlers/discussions.ts
   110 src/testing/mocks/utils.ts
    76 src/testing/data-generators.ts
    27 src/testing/setup-tests.ts
     1 src/vite-env.d.ts
    88 src/index.css
     6 src/utils/cn.ts
     4 src/utils/format.ts
    41 src/config/env.ts
    46 src/config/paths.ts
    17 src/main.tsx
    18 src/components/errors/main.tsx
     1 src/components/seo/index.ts
    16 src/components/seo/__tests__/head.test.tsx
    20 src/components/seo/head.tsx
     2 src/components/layouts/index.ts
    24 src/components/layouts/content-layout.tsx
   205 src/components/layouts/dashboard-layout.tsx
    58 src/components/layouts/auth-layout.tsx
     1 src/components/ui/dropdown/index.ts
   203 src/components/ui/dropdown/dropdown.tsx
    27 src/components/ui/form/switch.tsx
     7 src/components/ui/form/index.ts
    24 src/components/ui/form/label.tsx
   217 src/components/ui/form/form.tsx
    17 src/components/ui/form/error.tsx
    69 src/components/ui/form/form-drawer.tsx
    41 src/components/ui/form/select.tsx
    74 src/components/ui/form/__tests__/form.test.tsx
    33 src/components/ui/form/textarea.tsx
    34 src/components/ui/form/input.tsx
    30 src/components/ui/form/field-wra
... [7974 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in testing/mocks/{utils,db,index}.ts testing/mocks/handlers/*.ts types/api.ts lib/{auth.tsx,api-client.ts,authorization.tsx,react-query.ts} config/*.ts; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/bt0fol1d8.txt

Preview (first 2KB):
=== testing/mocks/utils.ts
import Cookies from 'js-cookie';
import { delay } from 'msw';

import { db } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};

export const networkDelay = () => {
  const delayTime = import.meta.env.TEST
    ? 200
    : Math.floor(Math.random() * 700) + 300;
  return delay(delayTime);
};

const omit = <T extends object>(obj: T, keys: string[]): T => {
  const result = {} as T;
  for (const key in obj) {
    if (!keys.includes(key)) {
      result[key] = obj[key];
    }
  }

  return result;
};

export const sanitizeUser = <O extends object>(user: O) =>
  omit<O>(user, ['password', 'iat']);

export function authenticate({
  email,
  password,
}: {
  email: string;
  password: string;
}) {
  const user = db.user.findFirst({
    where: {
      email: {
        equals: email,
      },
    },
  });

  if (user?.password === hash(password)) {
    const sanitizedUser = sanitizeUser(user);
    const encodedToken = encode(sanitizedUser);
    return { user: sanitizedUser, jwt: encodedToken };
  }

  const error = new Error('Invalid username or password');
  throw error;
}

export const AUTH_COOKIE = `bulletproof_react_app_token`;

export function requireAuth(cookies: Record<string, string>) {
  try {
    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    if (!encodedToken) {
      return { error: 'Unauthorized', user: null };
    }
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in features/*/*/*.ts* app/*.tsx app/routes/*.tsx app/routes/*/*.tsx app/routes/app/discussions/*.tsx; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2161 chars</summary>

````
<persisted-output>
Output too large (56.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/b6swy3mpg.txt

Preview (first 2KB):
=== features/auth/components/login-form.tsx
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
=== features/auth/components/register-form.tsx
import * as React from 'react';
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/bt0fol1d8.txt",
 "allow_large": true
}
````
<details><summary>result, 36013 chars</summary>

````
1	=== testing/mocks/utils.ts
2	import Cookies from 'js-cookie';
3	import { delay } from 'msw';
4	
5	import { db } from './db';
6	
7	export const encode = (obj: any) => {
8	  const btoa =
9	    typeof window === 'undefined'
10	      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
11	      : window.btoa;
12	  return btoa(JSON.stringify(obj));
13	};
14	
15	export const decode = (str: string) => {
16	  const atob =
17	    typeof window === 'undefined'
18	      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
19	      : window.atob;
20	  return JSON.parse(atob(str));
21	};
22	
23	export const hash = (str: string) => {
24	  let hash = 5381,
25	    i = str.length;
26	
27	  while (i) {
28	    hash = (hash * 33) ^ str.charCodeAt(--i);
29	  }
30	  return String(hash >>> 0);
31	};
32	
33	export const networkDelay = () => {
34	  const delayTime = import.meta.env.TEST
35	    ? 200
36	    : Math.floor(Math.random() * 700) + 300;
37	  return delay(delayTime);
38	};
39	
40	const omit = <T extends object>(obj: T, keys: string[]): T => {
41	  const result = {} as T;
42	  for (const key in obj) {
43	    if (!keys.includes(key)) {
44	      result[key] = obj[key];
45	    }
46	  }
47	
48	  return result;
49	};
50	
51	export const sanitizeUser = <O extends object>(user: O) =>
52	  omit<O>(user, ['password', 'iat']);
53	
54	export function authenticate({
55	  email,
56	  password,
57	}: {
58	  email: string;
59	  password: string;
60	}) {
61	  const user = db.user.findFirst({
62	    where: {
63	      email: {
64	        equals: email,
65	      },
66	    },
67	  });
68	
69	  if (user?.password === hash(password)) {
70	    const sanitizedUser = sanitizeUser(user);
71	    const encodedToken = encode(sanitizedUser);
72	    return { user: sanitizedUser, jwt: encodedToken };
73	  }
74	
75	  const error = new Error('Invalid username or password');
76	  throw error;
77	}
78	
79	export const AUTH_COOKIE = `bulletproof_react_app_token`;
80	
81	export function requireAuth(cookies: Record<string, string>) {
82	  try {
83	    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
84	    if (!encodedToken) {
85	      return { error: 'Unauthorized', user: null };
86	    }
87	    const decodedToken = decode(encodedToken) as { id: string };
88	
89	    const user = db.user.findFirst({
90	      where: {
91	        id: {
92	          equals: decodedToken.id,
93	        },
94	      },
95	    });
96	
97	    if (!user) {
98	      return { error: 'Unautho
... [33513 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; head -c 28000 /root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/b6swy3mpg.txt
````
<details><summary>result, 27994 chars</summary>

````
=== features/auth/components/login-form.tsx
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
=== features/auth/components/register-form.tsx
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
  const redirectT
... [25494 more characters]
````
</details>

**9. Bash** 
````
tail -c +28001 /root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/b6swy3mpg.txt
````
<details><summary>result, 29728 chars</summary>

````
             // Prefetch the discussion data when the user hovers over the link
                  queryClient.prefetchQuery(getDiscussionQueryOptions(id));
                  onDiscussionPrefetch?.(id);
                }}
                to={paths.app.discussion.getHref(id)}
              >
                View
              </Link>
            );
          },
        },
        {
          title: '',
          field: 'id',
          Cell({ entry: { id } }) {
            return <DeleteDiscussion id={id} />;
          },
        },
      ]}
      pagination={
        meta && {
          totalPages: meta.totalPages,
          currentPage: meta.page,
          rootUrl: '',
        }
      }
    />
  );
};
=== features/discussions/components/update-discussion.tsx
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';

import { useDiscussion } from '../api/get-discussion';
import {
  updateDiscussionInputSchema,
  useUpdateDiscussion,
} from '../api/update-discussion';

type UpdateDiscussionProps = {
  discussionId: string;
};

export const UpdateDiscussion = ({ discussionId }: UpdateDiscussionProps) => {
  const { addNotification } = useNotifications();
  const discussionQuery = useDiscussion({ discussionId });
  const updateDiscussionMutation = useUpdateDiscussion({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Discussion Updated',
        });
      },
    },
  });

  const discussion = discussionQuery.data?.data;

  return (
    <>
      <FormDrawer
        isDone={updateDiscussionMutation.isSuccess}
        triggerButton={
          <Button icon={<Pen className="size-4" />} size="sm">
            Update Discussion
          </Button>
        }
        title="Update Discussion"
        submitButton={
          <Button
            form="update-discussion"
            type="submit"
            size="sm"
            isLoading={updateDiscussionMutation.isPending}
          >
            Submit
          </Button>
        }
      >
        <Form
          id="update-discussion"
          onSubmit={(values) => {
            updateDiscussionMutation.mutate({
              data: values,
              discussionId,
            });
          }}
          options={{
            defaultValues: {
              title: discussion?.titl
... [27228 more characters]
````
</details>

I've read the mock backend and all the features. Next: layouts, shared UI, tests and docs, then I'll write the spec.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cd src; cat components/layouts/{dashboard,auth,content}-layout.tsx components/ui/table/{table,pagination}.tsx components/ui/md-preview/md-preview.tsx components/seo/head.tsx utils/format.ts main.tsx components/errors/main.tsx
````
<details><summary>result, 20038 chars</summary>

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
... [17538 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat mock-server.ts e2e/tests/*.ts playwright.config.ts vite.config.ts index.html; cd src; cat components/ui/form/{form,form-drawer,select,field-wrapper,input}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/notifications/{notifications,notification}.tsx components/ui/notifications/notifications-store.ts components/ui/link/link.tsx testing/data-generators.ts
````
<details><summary>result, 26294 chars</summary>

````
import { createMiddleware } from '@mswjs/http-middleware';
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
  await page.goto('/a
... [23794 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react; cat docs/{application-overview,security,error-handling,deployment}.md README.md; grep -rn "it(\|test(" apps/react-vite/src --include=*.test.* | cut -c1-200
````
<details><summary>result, 14855 chars</summary>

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
... [12355 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react; cat apps/react-vite/.eslintrc.cjs; cat docs/{project-structure,testing,state-management,components-and-styling,api-layer,project-standards}.md; cat .gitignore
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (31.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/b3es009nf.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**14. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/721decdc-5684-4126-b653-c6cdc428d1ad/tool-results/b3es009nf.txt",
 "allow_large": true
}
````
<details><summary>result, 34573 chars</summary>

````
1	module.exports = {
2	  root: true,
3	  env: {
4	    node: true,
5	    es6: true,
6	  },
7	  parserOptions: { ecmaVersion: 'latest', sourceType: 'module' },
8	  ignorePatterns: [
9	    'node_modules/*',
10	    'public/mockServiceWorker.js',
11	    'generators/*',
12	  ],
13	  extends: ['eslint:recommended'],
14	  plugins: ['check-file'],
15	  overrides: [
16	    {
17	      files: ['**/*.ts', '**/*.tsx'],
18	      parser: '@typescript-eslint/parser',
19	      settings: {
20	        react: { version: 'detect' },
21	        'import/resolver': {
22	          typescript: {},
23	        },
24	      },
25	      env: {
26	        browser: true,
27	        node: true,
28	        es6: true,
29	      },
30	      extends: [
31	        'eslint:recommended',
32	        'plugin:import/errors',
33	        'plugin:import/warnings',
34	        'plugin:import/typescript',
35	        'plugin:@typescript-eslint/recommended',
36	        'plugin:react/recommended',
37	        'plugin:react-hooks/recommended',
38	        'plugin:jsx-a11y/recommended',
39	        'plugin:prettier/recommended',
40	        'plugin:testing-library/react',
41	        'plugin:jest-dom/recommended',
42	        'plugin:tailwindcss/recommended',
43	        'plugin:vitest/legacy-recommended',
44	      ],
45	      rules: {
46	        'import/no-restricted-paths': [
47	          'error',
48	          {
49	            zones: [
50	              // disables cross-feature imports:
51	              // eg. src/features/discussions should not import from src/features/comments, etc.
52	              {
53	                target: './src/features/auth',
54	                from: './src/features',
55	                except: ['./auth'],
56	              },
57	              {
58	                target: './src/features/comments',
59	                from: './src/features',
60	                except: ['./comments'],
61	              },
62	              {
63	                target: './src/features/discussions',
64	                from: './src/features',
65	                except: ['./discussions'],
66	              },
67	              {
68	                target: './src/features/teams',
69	                from: './src/features',
70	                except: ['./teams'],
71	              },
72	              {
73	                target: './src/features/users',
74	                from: './src/features',
75	                except: ['./users'],
76	              },
77	              // enforce unidirectional codebase:
78	
79	         
... [32073 more characters]
````
</details>

Reading is done. Now the branch and the spec.


**15. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp -r /work/ursus/template/ci . &&
cat > docs/spec/product/general.md <<'EOF'
# The product as a whole

A team collaboration app: people form teams, start discussions and comment on them.
This spec describes the app in `apps/react-vite`; the other apps in the repository are variants of it.

## Goals

As a developer I want to see a realistic React app built in a sound way, so that I can apply its practices to my own.

As a member of a team I want one place for our discussions, so that we can talk about our topics together.

## Rules

### The app is for signed-in users

The start page introduces the app, leads on to the dashboard or to signing in, and links to the source code.
A visitor who isn't signed in and opens a page of the app behind it is sent to the sign-in page.

### The menu leads to the dashboard, the discussions and the member list

The entry for the member list is shown only to an admin.
A further menu leads to the own profile and signs out.

### The dashboard says who you are

It greets the user by name, shows their role and lists things that this role can do.

### Actions on team content are confirmed by a message

Creating, changing and deleting a discussion, creating and deleting a comment, removing a member and changing the profile each show a success message.

### A refused request shows the reason

When the server refuses a request, an error message shows the reason it gave.
If the server says that the user is no longer signed in, the app loads the sign-in page instead.
If a page of the signed-in area can't load its data when it is opened, it says that something went wrong.

### Messages stay until they are closed

A message doesn't disappear by itself while the app stays loaded.

### Others' changes are not pushed to an open page

The app doesn't watch or regularly ask for changes that others make.

### Unknown addresses say so

An address that the app doesn't know shows a "not found" page with a link to the start page.
EOF
cat > docs/spec/product/accounts.md <<'EOF'
# Accounts

## Goals

As a visitor I want to create my own account and come back to it, so that what I write is known as mine.

## Rules

### Registering asks for name, email, password and a team

First name, last name, email address and password have to be filled in.
The user either names a new team or picks an existing one.
A successful registration signs the user in.

### Registering refuses an email address that is taken

An address that an account already has, written the same way, can't be registered again.

### A refused sign-in doesn't say which part was wrong

When the server refuses a sign-in, the message is the same for an unknown address and a wrong password.

### After signing in you arrive where you were going

A visitor who was sent to sign-in from a page returns to that page after signing in or registering, without 
... [10595 more characters]
````
<details><summary>result (error), 2293 chars</summary>

````
Exit code 1
# Checks that the spec in docs/spec and the app in apps/react-vite change together.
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
          CODE: "apps/react-vite :!*.md"
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 11 issues in 1 file
open.md:7 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "No": the spec will say "The..."]
open.md:14 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Shut out": the spec will sa..."]
open.md:21 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "No": the spec will say "A u..."]
open.md:27 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Private": the spec will say..."]
open.md:33 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Unique": the spec will say ..."]
open.md:39 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- A number: the spec will say ..."]
open.md:44 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Everyone": the spec will sa..."]
open.md:50 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Hide it": the spec will say..."]
open.md:56 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Following page": the spec w..."]
open.md:62 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- "Yes": the spec will say "On..."]
open.md:68 error MD032/blanks-around-lists Lists should be surrounded by blank lines [Context: "- All goals: the developer's f..."]
docs/spec/open.md has questions that the owner has to answer first
````
</details>

Only the open questions should fail the check once the blank lines are fixed. I'm also narrowing the sentences that my second pass showed to be too broad.


**16. Bash** 
````
python3 -I - <<'EOF'
import re
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
p='docs/spec/product/'
sub(p+'general.md','### The app is for signed-in users','### Past the start page, the app asks for a sign-in')
sub(p+'teams.md','Registration offers every existing team by name','Registration offers the existing teams by name')
sub(p+'teams.md',"It lists the members of the admin's team","After the app is loaded anew, it lists the members of the admin's team")
sub(p+'comments.md','### Members delete their own comments, admins any','### Members delete their own comments, admins also those of others')
sub('docs/spec/technical/backend.md','also applies the permissions.','also checks sign-ins and roles.')
s=open('docs/spec/open.md').read()
s=re.sub(r'([^\n])\n(- )(?!.*X)',lambda m: m.group(1)+('\n' if m.group(1) and not s else '')+'\n'+m.group(2),s,count=0) if False else s
out=[]
for line in s.split('\n'):
    if line.startswith('- ') and out and out[-1] and not out[-1].startswith('- '): out.append('')
    out.append(line)
open('docs/spec/open.md','w').write('\n'.join(out))
EOF
CODE="apps/react-vite :!*.md" sh ci/check-spec.sh main
git add docs/spec && git commit -qm "Add the first spec for the React Vite app

Code: none (first spec)

Spec: none (setup)
````
<details><summary>result, 1374 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
4c9b183 Set up the spec check and point agents to the spec
 .github/workflows/spec.yml | 17 ++++++++++++++++
 AGENTS.md                  |  4 ++++
 ci/check-spec.sh           | 50 ++++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 5 files changed, 87 insertions(+)
5b6185f Add the first spec for the React Vite app
 docs/spec/README.md              | 51 +++++++++++++++++++++++++
 docs/spec/open.md                | 82 ++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md    | 42 ++++++++++++++++++++
 docs/spec/product/comments.md    | 31 +++++++++++++++
 docs/spec/product/discussions.md | 41 ++++++++++++++++++++
 docs/spec/product/general.md     | 48 +++++++++++++++++++++++
 docs/spec/product/teams.md       | 36 ++++++++++++++++++
 docs/spec/technical/backend.md   | 14 +++++++
 docs/spec/technical/general.md   | 21 ++++++++++
 9 files changed, 366 insertions(+)
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The first spec for `apps/react-vite` is in `docs/spec/` on branch `spec`, in two local commits (spec, then setup), not pushed.

- **Described:** accounts, teams and members, discussions, comments, general behaviour, and a few constraints and decisions. **Left out:** the other two apps, UI components, tooling and tests.
- **Start with `docs/spec/open.md`:** first, can a member make themselves admin (the mock server saves any field sent), then access across teams, then old data showing after sign-out. It has 7 more fault questions and one on my guessed goals and reasons.
- **Check:** 1 of 20 sentences was wrong (registration may not list every team, because the list is cached); I narrowed it, and others that the open questions contradicted.
- **Other likely faults:** an edited title can stay old in the list for a minute; deleting a page's only discussion can leave you on an empty page; two tabs can overwrite each other's saved data.
- **Unsure:** whether editing moves a discussion in the list; that depends on a library that isn't installed, so the spec only says where new ones go.
- **Verification:** the app and its tests weren't run. `ci/check-spec.sh` fails only because of the open questions, so CI stays red until you answer them.
- **Setup:** `ci/`, `.github/workflows/spec.yml` (checks only `apps/react-vite`) and one line in `AGENTS.md`.
