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
cd /work/bulletproof-react; git status --short; git branch -a; git log --oneline|head -20; ls -a . apps apps/react-vite /work/ursus/template; ls -R /work/ursus/template docs .claude .github 2>/dev/null
````
<details><summary>result, 1519 chars</summary>

````
* main
32adaf7 Start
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

/work/ursus/template:
.
..
ci
docs
skills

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

.github:
workflows

.github/workflows:
nextjs-app-ci.yml
nextjs-pages-ci.yml
react-vite-ci.yml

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

docs:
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

docs/assets:
logo.svg
unidirectional-codebase.png
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; 
````
<details><summary>result, 10698 chars</summary>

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
... [8198 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; cat .github/workflows/react-vite-ci.yml package.json .husky/* .gitignore; cd apps/react-vite; cat package.json .env.example* README.md; find src e2e mock-server.ts generators __mocks__ public -type f | xargs wc -l
````
<details><summary>result, 13472 chars</summary>

````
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
{
  "name": "bulletproof-react",
  "private": true,
  "version": "1.0.0",
  "description": "A simple, scalable, and powerful architecture for building production ready React applications.",
  "scripts": {
    "prepare": "cd ./apps/nextjs-app && yarn && cd ../nextjs-pages && yarn && cd ../react-vite && yarn"
  },
  "author": "alan2207",
  "license": "MIT"
}
yarn --cwd apps/nextjs-app lint-staged && yarn --cwd apps/nextjs-pages lint-staged && yarn --cwd apps/react-vite lint-staged# dependencies
/node_modules
/.pnp
.pnp.js

# misc
.DS_Store{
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
    "lint": "eslint src --ignore-path .gitigno
... [10972 more characters]
````
</details>

**5. Bash** 
````
cd src; for f in app/*.tsx app/routes/*.tsx app/routes/auth/* app/routes/app/*.tsx app/routes/app/discussions/*.tsx config/* lib/*.ts* types/* utils/* main.tsx hooks/*.ts; do echo "=== $f"; cat $f; done
````
<details><summary>result, 28151 chars</summary>

````
=== app/index.tsx
import { AppProvider } from './provider';
import { AppRouter } from './router';

export const App = () => {
  return (
    <AppProvider>
      <AppRouter />
    </AppProvider>
  );
};
=== app/provider.tsx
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
=== app/router.tsx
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
    Comp
... [25651 more characters]
````
</details>

**6. Bash** 
````
cd src; for f in $(find features -type f ! -path '*__tests__*') components/layouts/*.tsx components/errors/* components/seo/head.tsx; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (48.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/97f5c985-32b8-4c5a-99ef-ba657a37045c/tool-results/bx2du1gj0.txt

Preview (start and end):
/bin/bash: line 1: cd: src: No such file or directory
=== features/auth/components/register-form.tsx
import * as React from 'react';
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
import { paths } from '@/config/paths';
import { useRegister, registerInputSchema } from '@/lib/auth';
import { Team } from '@/types/api';

type RegisterFormProps = {
[… 46.8KB omitted …]
              <DropdownMenuItem
                className={cn('block px-4 py-2 text-sm text-gray-700 w-full')}
                onClick={() => logout.mutate({})}
              >
                Sign Out
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
        </header>
        <main className="grid flex-1 items-start gap-4 p-4 sm:px-6 sm:py-0 md:gap-8">
          {children}
        </main>
      </div>
    </div>
  );
}
=== components/errors/main.tsx
import { Button } from '../ui/button';

export const MainErrorFallback = () => {
  return (
    <div
      className="flex h-screen w-screen flex-col items-center justify-center text-red-500"
      role="alert"
    >
      <h2 className="text-lg font-semibold">Ooops, something went wrong :( </h2>
      <Button
        className="mt-4"
        onClick={() => window.location.assign(window.location.origin)}
      >
        Refresh
      </Button>
    </div>
  );
};
=== components/seo/head.tsx
import { Helmet, HelmetData } from 'react-helmet-async';

type HeadProps = {
  title?: string;
  description?: string;
};

const helmetData = new HelmetData({});

export const Head = ({ title = '', description = '' }: HeadProps = {}) => {
  return (
    <Helmet
      helmetData={helmetData}
      title={title ? `${title} | Bulletproof React` : undefined}
      defaultTitle="Bulletproof React"
    >
      <meta name="description" content={description} />
    </Helmet>
  );
};
</persisted-output>
````
</details>

**7. Bash** 
````
cd src; for f in testing/mocks/*.ts testing/mocks/handlers/* testing/data-generators.ts testing/test-utils.tsx testing/setup-tests.ts; do echo "=== $f"; cat $f; done; cat ../mock-server.ts
````
<details><summary>result, 27824 chars</summary>

````
/bin/bash: line 1: cd: src: No such file or directory
=== testing/mocks/browser.ts
import { setupWorker } from 'msw/browser';

import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
=== testing/mocks/db.ts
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
    const dataEntre
... [25324 more characters]
````
</details>

**8. Bash** 
````
cd src/components/ui; for f in form/{form,form-drawer,select,field-wrapper,error,input,textarea,switch}.tsx table/{table,pagination}.tsx notifications/{notifications,notification}.tsx notifications/notifications-store.ts md-preview/md-preview.tsx dialog/confirmation-dialog/confirmation-dialog.tsx drawer/drawer.tsx link/link.tsx button/button.tsx spinner/spinner.tsx; do echo "=== $f"; cat $f; done; cd ../../..; cat e2e/tests/*; cat index.html vite.config.ts public/_redirects public/robots.txt; cat src/app/routes/app/discussions/__tests__/*; cat src/lib/__tests__/*
````
<details><summary>result (error), 1974 chars</summary>

````
Exit code 1
/bin/bash: line 1: cd: src/components/ui: No such file or directory
=== form/form.tsx
cat: form/form.tsx: No such file or directory
=== form/form-drawer.tsx
cat: form/form-drawer.tsx: No such file or directory
=== form/select.tsx
cat: form/select.tsx: No such file or directory
=== form/field-wrapper.tsx
cat: form/field-wrapper.tsx: No such file or directory
=== form/error.tsx
cat: form/error.tsx: No such file or directory
=== form/input.tsx
cat: form/input.tsx: No such file or directory
=== form/textarea.tsx
cat: form/textarea.tsx: No such file or directory
=== form/switch.tsx
cat: form/switch.tsx: No such file or directory
=== table/table.tsx
cat: table/table.tsx: No such file or directory
=== table/pagination.tsx
cat: table/pagination.tsx: No such file or directory
=== notifications/notifications.tsx
cat: notifications/notifications.tsx: No such file or directory
=== notifications/notification.tsx
cat: notifications/notification.tsx: No such file or directory
=== notifications/notifications-store.ts
cat: notifications/notifications-store.ts: No such file or directory
=== md-preview/md-preview.tsx
cat: md-preview/md-preview.tsx: No such file or directory
=== dialog/confirmation-dialog/confirmation-dialog.tsx
cat: dialog/confirmation-dialog/confirmation-dialog.tsx: No such file or directory
=== drawer/drawer.tsx
cat: drawer/drawer.tsx: No such file or directory
=== link/link.tsx
cat: link/link.tsx: No such file or directory
=== button/button.tsx
cat: button/button.tsx: No such file or directory
=== spinner/spinner.tsx
cat: spinner/spinner.tsx: No such file or directory
cat: 'e2e/tests/*': No such file or directory
cat: index.html: No such file or directory
cat: vite.config.ts: No such file or directory
cat: public/_redirects: No such file or directory
cat: public/robots.txt: No such file or directory
cat: 'src/app/routes/app/discussions/__tests__/*': No such file or directory
cat: 'src/lib/__tests__/*': No such file or directory
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/docs; cat application-overview.md security.md error-handling.md deployment.md performance.md; cat testing.md api-layer.md state-management.md | head -80; cat ../README.md | head -60
````
<details><summary>result, 24135 chars</summary>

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
... [21635 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in $(find features -type f ! -path '*__tests__*' | sort); do echo "=== $f"; grep -v '^import ' $f; done
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (31.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/97f5c985-32b8-4c5a-99ef-ba657a37045c/tool-results/blnsy53lg.txt

Preview (start and end):
=== features/auth/components/login-form.tsx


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
[… 30KB omitted …]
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
=== features/users/components/users-list.tsx



export const UsersList = () => {
  const usersQuery = useUsers();

  if (usersQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const users = usersQuery.data?.data;

  if (!users) return null;

  return (
    <Table
      data={users}
      columns={[
        {
          title: 'First Name',
          field: 'firstName',
        },
        {
          title: 'Last Name',
          field: 'lastName',
        },
        {
          title: 'Email',
          field: 'email',
        },
        {
          title: 'Role',
          field: 'role',
        },
        {
          title: 'Created At',
          field: 'createdAt',
          Cell({ entry: { createdAt } }) {
            return <span>{formatDate(createdAt)}</span>;
          },
        },
        {
          title: '',
          field: 'id',
          Cell({ entry: { id } }) {
            return <DeleteUser id={id} />;
          },
        },
      ]}
    />
  );
};
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/*.tsx
````
<details><summary>result, 9117 chars</summary>

````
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
        <div className="mx-auto max-w-7xl px-4 sm:px-6 md:px-8">
          <h1 className="text-2xl font-semibold text-gray-900">{title}</h1>
        </div>
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8">
          {children}
        </div>
      </div>
    </>
  );
};
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } f
... [6617 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components/ui; for f in form/{form,form-drawer,select,field-wrapper,switch}.tsx table/{table,pagination}.tsx notifications/{notifications,notification}.tsx notifications/notifications-store.ts md-preview/md-preview.tsx dialog/confirmation-dialog/confirmation-dialog.tsx drawer/drawer.tsx link/link.tsx; do echo "=== $f"; grep -v '^import ' $f; done
````
<details><summary>result, 27285 chars</summary>

````
=== form/form.tsx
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
      className={cn(error && 'text-destructive', className)}
      htmlFor={formItemId}
      {...props}
    />
  );
});
FormLabel.displayName = 'FormLabel';

const FormControl = React.forwardRef<
  React.ElementRef<typeof Slot>,
  React.ComponentPropsWithoutRef<typeof Slot>
>(({ ...props }, ref
... [24785 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat e2e/tests/* index.html vite.config.ts public/_redirects public/robots.txt; cat src/app/routes/app/discussions/__tests__/* src/features/auth/components/__tests__/* src/lib/__tests__/*; cat ../../docs/project-standards.md ../../docs/project-structure.md ../../docs/state-management.md ../../docs/components-and-styling.md; cat .eslintrc.cjs
````
<details><summary>result, 2220 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/97f5c985-32b8-4c5a-99ef-ba657a37045c/tool-results/bknk0eaee.txt

Preview (start and end):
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
[… 39.8KB omitted …]
        'import/order': [
          'error',
          {
            groups: [
              'builtin',
              'external',
              'internal',
              'parent',
              'sibling',
              'index',
              'object',
            ],
            'newlines-between': 'always',
            alphabetize: { order: 'asc', caseInsensitive: true },
          },
        ],
        'import/default': 'off',
        'import/no-named-as-default-member': 'off',
        'import/no-named-as-default': 'off',
        'react/react-in-jsx-scope': 'off',
        'jsx-a11y/anchor-is-valid': 'off',
        '@typescript-eslint/no-unused-vars': ['error'],
        '@typescript-eslint/explicit-function-return-type': ['off'],
        '@typescript-eslint/explicit-module-boundary-types': ['off'],
        '@typescript-eslint/no-empty-function': ['off'],
        '@typescript-eslint/no-explicit-any': ['off'],
        'prettier/prettier': ['error', {}, { usePrettierrc: true }],
        'check-file/filename-naming-convention': [
          'error',
          {
            '**/*.{ts,tsx}': 'KEBAB_CASE',
          },
          {
            ignoreMiddleExtensions: true,
          },
        ],
      },
    },
    {
      plugins: ['check-file'],
      files: ['src/**/!(__tests__)/*'],
      rules: {
        'check-file/folder-naming-convention': [
          'error',
          {
            '**/*': 'KEBAB_CASE',
          },
        ],
      },
    },
  ],
};
</persisted-output>
````
</details>

I'm still reading the React Vite app (features, tests, project docs) before writing the spec.


**14. Bash** 
````
cd src; cat features/auth/components/*.tsx features/comments/{api,components}/*.ts* 
````
<details><summary>result, 15222 chars</summary>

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
... [12722 more characters]
````
</details>

**15. Bash** 
````
cd src; for f in features/discussions/*/*.ts* features/users/*/*.ts* features/teams/api/*; do echo "=== $f"; grep -v '^import ' $f; done
````
<details><summary>result, 19481 chars</summary>

````
/bin/bash: line 1: cd: src: No such file or directory
=== features/discussions/api/create-discussion.ts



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
=== features/discussions/api/delete-discussion.ts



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
=== features/discussions/api/get-discussion.ts


export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${discussionId}`);
};

export const getDiscussionQueryOptions = (discussionId: string) => {
  return queryOptions({
    queryKey: ['discussions', discussionId],
    queryFn: () => getDiscussion({ discussionId }),
  });
};

type UseDiscussionOptions = {
  discussionId: string;
  queryConfig?: QueryConfig<typeof getDiscussionQueryOptions>;
};

export const useDiscussion = ({
  discussionId,
  queryConfig,
}: UseDiscussionOptions) => {
  return useQuery({
    ...getDiscussionQueryOptions(discussionId),
    ...quer
... [16981 more characters]
````
</details>

**16. Bash** 
````
cat e2e/tests/smoke.spec.ts e2e/tests/profile.spec.ts index.html public/_redirects; grep -v '^import' src/app/routes/app/discussions/__tests__/discussion.test.tsx; cat ../../docs/project-standards.md ../../docs/components-and-styling.md | grep -v '^$' 
````
<details><summary>result, 433 chars</summary>

````
cat: e2e/tests/smoke.spec.ts: No such file or directory
cat: e2e/tests/profile.spec.ts: No such file or directory
cat: index.html: No such file or directory
cat: public/_redirects: No such file or directory
grep: src/app/routes/app/discussions/__tests__/discussion.test.tsx: No such file or directory
cat: ../../docs/project-standards.md: No such file or directory
cat: ../../docs/components-and-styling.md: No such file or directory
````
</details>

**17. Bash** 
````
A=/work/bulletproof-react/apps/react-vite; cat $A/e2e/tests/smoke.spec.ts $A/e2e/tests/profile.spec.ts $A/index.html $A/public/_redirects $A/public/robots.txt; for f in $A/src/app/routes/app/discussions/__tests__/*; do grep -v '^import' $f; done; cat $A/src/lib/__tests__/authorization.test.tsx | sed -n 1,83p; cat /work/bulletproof-react/docs/{project-standards,components-and-styling}.md | grep -v '^$' | head -80; grep -rn "restrict\|zone" $A/.eslintrc.cjs | head
````
<details><summary>result, 18378 chars</summary>

````
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
  const discussion = createDiscussion();
  const comment = createComment();

  await page.goto('/');
  await page.getByRole('button', { name: 'Get started' }).click();
  await page.waitForURL('/app');

  // create discussion:
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');

  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(discussion.title);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(discussion.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`${discussion.body} - updated`)).toBeVisible();

  // create comment:
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(comment.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText(comment.body)).toBeVisible();
  await page
    .getByLabel('Comment Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // delete comment:
  await page.getByRole('button', { name: 'Delete Comment' }).click();
  await expect(
    page.getByText('Are you sure you want to delete this comment?'),
  ).toBeVisible();
  await page
... [15878 more characters]
````
</details>

**18. MarkChapter** 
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

**19. Bash** 
````
cd /work/bulletproof-react && git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ 
sed -e 's|      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"|      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md" # the spec describes this app; the others are variants of it|' ci/github-workflow.yml > .github/workflows/spec.yml
sed -i '0,/^## Project Overview/s||Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\nThe spec describes `apps/react-vite`; the other apps are variants of it.\n\n## Project Overview|' AGENTS.md
cat .github/workflows/spec.yml; git diff AGENTS.md; which lychee markdownlint-cli2
git add ci .github/workflows/spec.yml AGENTS.md docs/spec/README.md && git commit -q -m "Set up the ursus spec and its CI check

Spec: none (setup)

cd docs/spec
cat > product/general.md <<'EOF'
# The whole product

## Goals

- As a developer I want to see a realistic React application that shows good practice, so that I can build my own the same way.
- As a member of a team I want to discuss topics with my team in one place, so that everybody can follow and take part.

## Rules

### There are two roles, admin and member

Everybody who has an account belongs to one team and has one of the two roles in it.
The role is shown as `ADMIN` or `USER`; a member is a `USER`.
Each team starts with one admin, the person who created it.

### A team sees only its own discussions and members

The list of discussions, a single discussion and the list of members show only what belongs to the team of the person who is signed in.
A discussion of another team is reported as not found.

### Everything inside the app needs a signed-in user

The home page, the sign-in page and the registration page are open to everybody.
Somebody who is not signed in and opens any other page of the app is sent to the sign-in page and, after signing in, back to that page.

### The user is told what happened

Creating, changing and deleting discussions, comments, members or the own profile is confirmed by a message.
A request that fails shows an error message with the reason.
Messages stay until the user closes them.
A failed request is not repeated by itself.

### Deleting asks first

A discussion, a comment or a member is only deleted after the user confirms it in a dialog.

### Text written by users can't run code

Discussions and comments are written in Markdown and shown formatted.
Anything in them that would run code in a reader's browser is removed before it is shown.

### Changes by others don't appear by themselves

What was loaded is treated as current for a minute, and returning to the browser window loads nothing anew.
A reload of the page shows the cu
... [8818 more characters]
````
<details><summary>result, 1317 chars</summary>

````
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
          CODE: "apps/react-vite :!*.md" # the spec describes this app; the others are variants of it
diff --git a/AGENTS.md b/AGENTS.md
index d64deab..26c77fa 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -1,5 +1,8 @@
 # AGENTS.md
 
+Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
+The spec describes `apps/react-vite`; the other apps are variants of it.
+
 ## Project Overview
 
 Bulletproof React is a scalable React application architecture that provides opinionated guidelines and best practices for building production-ready React applications. The project includes three different implementations:
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react; grep -rn "from '@/features\|from '\.\./\.\./" apps/react-vite/src/features; python3 -I - <<'EOF'
import re
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
g='docs/spec/product/general.md'
sub(g,"after signing in, back to that page.","after signing in, back to that page; a list then starts at its first page.")
sub(g,"Messages stay until the user closes them.","Messages stay until the user closes them or the page is loaded anew.")
s=open(g).read()
a=s.index("### When something goes wrong"); b=s.index("### It works on phones")
s=s[:a]+"""### An unknown address is not a dead end

An address that doesn't exist shows a "not found" page with a link to the home page.

"""+s[b:]
open(g,'w').write(s)
sub('docs/spec/product/team.md',"Admins can't delete themselves.","The app doesn't offer admins to delete themselves.")
sub('docs/spec/product/team.md',"Role and team are shown or implied but not offered for change.","The app offers no way to change the role or the team.")
o='docs/spec/open.md'
s=open(o).read()
a=s.index("## An admin can delete members"); b=s.index("## The list shows the team's")
s=s[:a]+s[b:]
a=s.index("## Signing out")
s=s[:a]+"""## When a page can't be loaded

The spec says nothing yet: a discussion that is gone or a failed request leaves only "Something went wrong!", without navigation or a way back.
This also happens if only the comments can't be loaded.
Should the user keep the navigation and get a way on (fix), or is the bare message enough?

"""+s[a:]
open(o,'w').write(s)
sub(o,"A profile change can take an address that another account uses; one of the two people then can't sign in.","A profile change can take an address that another account uses; one of the two people then can't sign in.\nRegistration also takes the same address again if it differs in capital letters.")
sub(o,"anybody can join any team, discussions stand oldest first, and signing out remembers the page for whoever signs in next.","anybody can join any team, discussions stand oldest first, a list starts at its first page after signing in,\nand signing out remembers the page for whoever signs in next.\nNot tried: whether a changed discussion moves to the end of the list in the stand-in server.")
EOF
sh ci/check-spec.sh main
````
<details><summary>result (error), 238 chars</summary>

````
Exit code 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react && git add docs/spec && git commit -q -m "Write the first spec for apps/react-vite

Code: none (first spec)
````
<details><summary>result, 1235 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
f7f80e6 Write the first spec for apps/react-vite
 docs/spec/open.md                      | 65 ++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md          | 38 ++++++++++++++++++++
 docs/spec/product/comments.md          | 21 +++++++++++
 docs/spec/product/discussions.md       | 22 ++++++++++++
 docs/spec/product/general.md           | 53 +++++++++++++++++++++++++++
 docs/spec/product/team.md              | 33 +++++++++++++++++
 docs/spec/technical/general.md         | 25 +++++++++++++
 docs/spec/technical/stand-in-server.md | 19 ++++++++++
 8 files changed, 276 insertions(+)
dd541dc Set up the ursus spec and its CI check
 .github/workflows/spec.yml | 17 ++++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 137 insertions(+)
````
</details>

I wrote the spec for `apps/react-vite` on branch `spec`, in two local commits (setup, then spec); no code changed, and nothing was installed, run or pushed.
**Described:** accounts, team and profile, discussions, comments, app-wide behaviour, the separate server and the stand-in. **Not:** developer tooling (generators, Storybook) or the other two apps.
**Answer first, in [`docs/spec/open.md`](docs/spec/open.md):** other teams' content can be deleted or commented on by hand-made requests, members can make themselves admin, and profile edits can duplicate email addresses.
It has 10 fault questions and one to confirm guessed goals and reasons. The spec check reports only these, so CI stays red until you answer.
**Other faults:** deleted members' posts show "by" with no name; a renamed discussion keeps its old title in the list for up to a minute; the phone menu seems to stay open after tapping a link.
**Also:** a list page past the end has no way back, and the admin's dashboard leaves out deleting members.
**Check:** I re-tried more than twenty sentences against the code; 5 were wrong or too broad and are corrected.
**Unsure:** behaviour that depends on libraries (data kept after sign-out, list order after an edit) is from reading and memory, so try it in the running app.
