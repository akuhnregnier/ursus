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
git status && git log --oneline | head -5 && ls -a . apps/react-vite /work/ursus /work/ursus/template && find /work/ursus/template -type f | head -60
````
<details><summary>result, 887 chars</summary>

````
On branch main
nothing to commit, working tree clean
543d8bb Start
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
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/check-spec.sh ci/github-workflow.yml ci/spec.markdownlint.json; cd /work/bulletproof-react; ls -a .claude .claude/skills docs .github .github/workflows .husky; cat package.json .husky/*; cat .github/workflows/*
````
<details><summary>result, 16368 chars</summary>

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
... [13868 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat README.md package.json .env.example .env.example-e2e mock-server.ts vite.config.ts index.html playwright.config.ts; ls -R src e2e public __mocks__ generators .storybook; 
````
<details><summary>result, 12594 chars</summary>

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
    "@playwright
... [10094 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat config/*.ts lib/*.ts* types/api.ts utils/*.ts hooks/*.ts main.tsx app/*.tsx app/routes/*.tsx app/routes/auth/*.tsx app/routes/app/*.tsx app/routes/app/discussions/*.tsx
````
<details><summary>result, 27540 chars</summary>

````
import * as z from 'zod';

const createEnv = () => {
  const EnvSchema = z.object({
    API_URL: z.string(),
    ENABLE_API_MOCKING: z
      .string()
      .refine((s) => s === 'true' || s === 'false')
      .transform((s) => s === 'true')
      .optional(),
    APP_URL: z.string().optional().default('http://localhost:3000'),
    APP_MOCK_API_PORT: z.string().optional().default('8080'),
  });

  const envVars = Object.entries(import.meta.env).reduce<
    Record<string, string>
  >((acc, curr) => {
    const [key, value] = curr;
    if (key.startsWith('VITE_APP_')) {
      acc[key.replace('VITE_APP_', '')] = value;
    }
    return acc;
  }, {});

  const parsedEnv = EnvSchema.safeParse(envVars);

  if (!parsedEnv.success) {
    throw new Error(
      `Invalid env provided.
The following variables are missing or invalid:
${Object.entries(parsedEnv.error.flatten().fieldErrors)
  .map(([k, v]) => `- ${k}: ${v}`)
  .join('\n')}
`,
    );
  }

  return parsedEnv.data;
};

export const env = createEnv();
export const paths = {
  home: {
    path: '/',
    getHref: () => '/',
  },

  auth: {
    register: {
      path: '/auth/register',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/register${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
    login: {
      path: '/auth/login',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/login${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
  },

  app: {
    root: {
      path: '/app',
      getHref: () => '/app',
    },
    dashboard: {
      path: '',
      getHref: () => '/app',
    },
    discussions: {
      path: 'discussions',
      getHref: () => '/app/discussions',
    },
    discussion: {
      path: 'discussions/:discussionId',
      getHref: (id: string) => `/app/discussions/${id}`,
    },
    users: {
      path: 'users',
      getHref: () => '/app/users',
    },
    profile: {
      path: 'profile',
      getHref: () => '/app/profile',
    },
  },
} as const;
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
  baseURL: en
... [25040 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/*.ts testing/mocks/handlers/*.ts; cat testing/data-generators.ts
````
<details><summary>result, 23496 chars</summary>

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
      
... [20996 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in $(find features -type f ! -path '*__tests__*'); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (38.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f8b8f4c3-8df0-4ded-93f2-5d94c61d411f/tool-results/bkekvb5yz.txt

Preview (start and end):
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
[… 36.7KB omitted …]
      title="Update Profile"
      submitButton={
        <Button
          form="update-profile"
          type="submit"
          size="sm"
          isLoading={updateProfileMutation.isPending}
        >
          Submit
        </Button>
      }
    >
      <Form
        id="update-profile"
        onSubmit={(values) => {
          updateProfileMutation.mutate({ data: values });
        }}
        options={{
          defaultValues: {
            firstName: user.data?.firstName ?? '',
            lastName: user.data?.lastName ?? '',
            email: user.data?.email ?? '',
            bio: user.data?.bio ?? '',
          },
        }}
        schema={updateProfileInputSchema}
      >
        {({ register, formState }) => (
          <>
            <Input
              label="First Name"
              error={formState.errors['firstName']}
              registration={register('firstName')}
            />
            <Input
              label="Last Name"
              error={formState.errors['lastName']}
              registration={register('lastName')}
            />
            <Input
              label="Email Address"
              type="email"
              error={formState.errors['email']}
              registration={register('email')}
            />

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
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in components/layouts/*.tsx components/errors/*.tsx components/seo/head.tsx components/ui/{md-preview,table,drawer,link,notifications}/*.ts* components/ui/form/{form,form-drawer,field-wrapper,select,switch,error}.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; do case $f in *stories*|*index.ts) ;; *) echo "=== $f"; cat $f;; esac; done
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (43.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f8b8f4c3-8df0-4ded-93f2-5d94c61d411f/tool-results/bd4u5kky2.txt

Preview (start and end):
=== components/layouts/auth-layout.tsx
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

[… 41.3KB omitted …]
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
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react; cat apps/react-vite/e2e/tests/* apps/react-vite/public/_redirects apps/react-vite/public/robots.txt; cat docs/application-overview.md docs/security.md docs/deployment.md docs/error-handling.md README.md; cat apps/react-vite/src/app/routes/app/discussions/__tests__/*
````
<details><summary>result, 23733 chars</summary>

````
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
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
 
... [21233 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/f8b8f4c3-8df0-4ded-93f2-5d94c61d411f/tool-results/bkekvb5yz.txt",
 "allow_large": true
}
````
<details><summary>result, 45832 chars</summary>

````
1	=== features/auth/components/register-form.tsx
2	import * as React from 'react';
3	import { Link, useSearchParams } from 'react-router';
4	
5	import { Button } from '@/components/ui/button';
6	import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
7	import { paths } from '@/config/paths';
8	import { useRegister, registerInputSchema } from '@/lib/auth';
9	import { Team } from '@/types/api';
10	
11	type RegisterFormProps = {
12	  onSuccess: () => void;
13	  chooseTeam: boolean;
14	  setChooseTeam: () => void;
15	  teams?: Team[];
16	};
17	
18	export const RegisterForm = ({
19	  onSuccess,
20	  chooseTeam,
21	  setChooseTeam,
22	  teams,
23	}: RegisterFormProps) => {
24	  const registering = useRegister({ onSuccess });
25	  const [searchParams] = useSearchParams();
26	  const redirectTo = searchParams.get('redirectTo');
27	
28	  return (
29	    <div>
30	      <Form
31	        onSubmit={(values) => {
32	          registering.mutate(values);
33	        }}
34	        schema={registerInputSchema}
35	        options={{
36	          shouldUnregister: true,
37	        }}
38	      >
39	        {({ register, formState }) => (
40	          <>
41	            <Input
42	              type="text"
43	              label="First Name"
44	              error={formState.errors['firstName']}
45	              registration={register('firstName')}
46	            />
47	            <Input
48	              type="text"
49	              label="Last Name"
50	              error={formState.errors['lastName']}
51	              registration={register('lastName')}
52	            />
53	            <Input
54	              type="email"
55	              label="Email Address"
56	              error={formState.errors['email']}
57	              registration={register('email')}
58	            />
59	            <Input
60	              type="password"
61	              label="Password"
62	              error={formState.errors['password']}
63	              registration={register('password')}
64	            />
65	
66	            <div className="flex items-center space-x-2">
67	              <Switch
68	                checked={chooseTeam}
69	                onCheckedChange={setChooseTeam}
70	                className={`${
71	                  chooseTeam ? 'bg-blue-600' : 'bg-gray-200'
72	                } relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2`}
73	                id="choose-te
... [43332 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/f8b8f4c3-8df0-4ded-93f2-5d94c61d411f/tool-results/bd4u5kky2.txt",
 "allow_large": true
}
````
<details><summary>result, 51079 chars</summary>

````
1	=== components/layouts/auth-layout.tsx
2	import * as React from 'react';
3	import { useEffect } from 'react';
4	import { useNavigate, useSearchParams } from 'react-router';
5	
6	import logo from '@/assets/logo.svg';
7	import { Head } from '@/components/seo';
8	import { Link } from '@/components/ui/link';
9	import { paths } from '@/config/paths';
10	import { useUser } from '@/lib/auth';
11	
12	type LayoutProps = {
13	  children: React.ReactNode;
14	  title: string;
15	};
16	
17	export const AuthLayout = ({ children, title }: LayoutProps) => {
18	  const user = useUser();
19	  const [searchParams] = useSearchParams();
20	  const redirectTo = searchParams.get('redirectTo');
21	
22	  const navigate = useNavigate();
23	
24	  useEffect(() => {
25	    if (user.data) {
26	      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
27	        replace: true,
28	      });
29	    }
30	  }, [user.data, navigate, redirectTo]);
31	
32	  return (
33	    <>
34	      <Head title={title} />
35	      <div className="flex min-h-screen flex-col justify-center bg-gray-50 py-12 sm:px-6 lg:px-8">
36	        <div className="sm:mx-auto sm:w-full sm:max-w-md">
37	          <div className="flex justify-center">
38	            <Link
39	              className="flex items-center text-white"
40	              to={paths.home.getHref()}
41	            >
42	              <img className="h-24 w-auto" src={logo} alt="Workflow" />
43	            </Link>
44	          </div>
45	
46	          <h2 className="mt-3 text-center text-3xl font-extrabold text-gray-900">
47	            {title}
48	          </h2>
49	        </div>
50	
51	        <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
52	          <div className="bg-white px-4 py-8 shadow sm:rounded-lg sm:px-10">
53	            {children}
54	          </div>
55	        </div>
56	      </div>
57	    </>
58	  );
59	};
60	=== components/layouts/content-layout.tsx
61	import * as React from 'react';
62	
63	import { Head } from '../seo';
64	
65	type ContentLayoutProps = {
66	  children: React.ReactNode;
67	  title: string;
68	};
69	
70	export const ContentLayout = ({ children, title }: ContentLayoutProps) => {
71	  return (
72	    <>
73	      <Head title={title} />
74	      <div className="py-6">
75	        <div className="mx-auto max-w-7xl px-4 sm:px-6 md:px-8">
76	          <h1 className="text-2xl font-semibold text-gray-900">{title}</h1>
77	        </div>
78	        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8">

... [48579 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react; cat docs/project-structure.md docs/state-management.md docs/api-layer.md; cat apps/react-vite/.eslintrc.cjs; cat apps/react-vite/src/components/ui/button/button.tsx; command -v lychee markdownlint-cli2; ls apps/react-vite/node_modules 2>&1 | head -2; git -C . log -1 --format=%an; git remote -v
````
<details><summary>result, 19724 chars</summary>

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
... [17224 more characters]
````
</details>

I've read the whole app and its stand-in server; now writing the spec and the list of likely faults.


**13. Bash** 
````
git checkout -q -b spec && T=/work/ursus/template && mkdir -p docs/spec .github/workflows && cp $T/docs/spec/README.md docs/spec/ && cp -r $T/ci ci && cp ci/github-workflow.yml .github/workflows/spec.yml && python3 -I - <<'EOF'
p='.github/workflows/spec.yml'; s=open(p).read()
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md" # the other apps are variants of this one and have no spec of their own')
s=s.replace("# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.\n","")
open(p,'w').write(s)
p='AGENTS.md'; s=open(p).read()
s=s.replace("# AGENTS.md\n","# AGENTS.md\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n",1)
open(p,'w').write(s)
EOF
git add -A && git commit -q -m "Set up the spec folder and its check

Spec: none (setup)
mkdir -p docs/spec/product/{accounts,teams,discussions} docs/spec/technical
cat > docs/spec/product/general.md <<'EOF'
# The product as a whole

A team discussion app, as built in `apps/react-vite`.
The other apps in this repository are variants of it.

## Goals

As a React developer I want a complete example app that shows good practice, so that I can take its patterns into my own work.

As a team member I want one place for my team's discussions, so that we can talk about topics together.

## Rules

### The app itself needs an account

Without signing in, a visitor gets the start page, sign-in and registration.
Every page of the app behind them sends a visitor to sign-in.

### The app does not follow what others do

Nothing tells an open page that somebody else added, changed or removed something.
It shows when the data is loaded again, at the latest after reloading the page.

### Changes are confirmed

After you create or delete a discussion or a comment, change a discussion or your profile, or remove a member, a message says that it worked.
An error that the server answers with is shown as a message with the server's text.
Messages stay until you close them or leave or reload the app.

### Deleting asks first

Deleting a discussion, a comment or a member happens only after you confirm it.

### Written text cannot run code

Discussion texts and comments can be formatted with Markdown.
Scripts in them are removed before they are shown.

### The built-in demo keeps data in your browser

When the app runs with its stand-in server inside the browser, accounts and content exist only in that browser.
Other people and other devices do not see them.
EOF
cat > docs/spec/product/accounts/registration.md <<'EOF'
# Registration

## Goals

As a visitor I want to start a team or join one, so that I can take part without being set up by somebody else.

## Ru
... [10839 more characters]
````
<details><summary>result (error), 239 chars</summary>

````
Exit code 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

Now the check pass. I have no tool here for starting a fresh agent, so I'm re-testing each sentence against the code myself.


**14. Bash** 
````
python3 -I - <<'EOF'
def sub(f, a, b):
    p='docs/spec/'+f; s=open(p).read(); assert s.count(a)==1, (f,a); open(p,'w').write(s.replace(a,b))
sub('product/general.md','''Without signing in, a visitor gets the start page, sign-in and registration.
Every page of the app behind them sends a visitor to sign-in.''','''The start page, sign-in and registration are open to anyone.
The dashboard, discussions, members and profile send a visitor who is not signed in to sign-in.''')
sub('product/accounts/registration.md','''### One account for each email address

Registering with an address that already has an account is refused.''','''### Registering twice is refused

An address that already has an account, written the same way, cannot register again.''')
sub('product/accounts/sign-in.md','Reloading the page keeps you signed in, and the sign-in has no time limit of its own.','Reloading the page keeps you signed in, and the sign-in does not run out while the browser stays open.')
sub('product/teams/members.md','### Only admins get the list of members','### Only admins are shown the members')
sub('product/discussions/discussions.md','This holds for new and for changed discussions.','The app asks for both, for new and for changed discussions.')
sub('product/discussions/discussions.md','It shows title and time of creation, the oldest first, 10 to a page.','It shows title and time of creation, 10 to a page.\nA new discussion comes at the end.')
sub('product/discussions/discussions.md',"It shows title, time of creation, the author's name, the text and the comments.","It shows title, time of creation, the text and the comments, and the author's name while their account exists.")
sub('product/discussions/comments.md','A comment must not be empty.','The app does not send an empty comment.')
sub('technical/stand-in-server.md','The only server in this repository is',"The app's only server in this repository is")
sub('open.md','## "One account for each email address": does it hold for profile changes?','## "Registering twice is refused": may a profile change take a used address?')
EOF
sh ci/check-spec.sh main; git add docs/spec && git commit -q -m "Add the first spec for the React Vite app

Code: none (first spec)
````
<details><summary>result, 1635 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
1
96c46fd Add the first spec for the React Vite app
 docs/spec/open.md                            | 85 ++++++++++++++++++++++++++++
 docs/spec/product/accounts/profile.md        | 17 ++++++
 docs/spec/product/accounts/registration.md   | 20 +++++++
 docs/spec/product/accounts/sign-in.md        | 29 ++++++++++
 docs/spec/product/discussions/comments.md    | 25 ++++++++
 docs/spec/product/discussions/discussions.md | 30 ++++++++++
 docs/spec/product/general.md                 | 42 ++++++++++++++
 docs/spec/product/teams/members.md           | 22 +++++++
 docs/spec/product/teams/membership.md        | 18 ++++++
 docs/spec/technical/general.md               | 29 ++++++++++
 docs/spec/technical/stand-in-server.md       | 14 +++++
 11 files changed, 331 insertions(+)
57d279b Set up the spec folder and its check
 .github/workflows/spec.yml | 16 +++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 135 insertions(+)
````
</details>

The first spec for `apps/react-vite` is committed on `spec` (not pushed): accounts, teams and members, discussions, comments, constraints and four decisions.
**Answer first:** [docs/spec/open.md](docs/spec/open.md) has 10 likely faults, the worst being that a crafted profile request can change your own role or team, plus one question to confirm my guessed goals and reasons. CI stays red until then.
Not described: the other two apps, start page and dashboard contents, mobile layout, developer tools (Storybook, generators).
My check narrowed 9 sentences that were wrong or too broad. I had no tool for a fresh agent, so I checked my own work, which is weaker.
Nothing in the app was run. The local spec check reports only the open questions; the new CI job (limited to `apps/react-vite`) hasn't run.
Unsure: an edited discussion may move to the end of the list (library behaviour), and the redirect question comes from reading only.
Other faults: the server gives any member the member list; removed members' posts show "by" with no name; an admin can remove themself by request; an edited title can stay old in the list for a while.
