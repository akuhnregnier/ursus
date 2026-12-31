# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "apps/react-vite (template at /work/ursus/template; branch `spec`; no one can answer questions; dependencies not installed: read, don't run)"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status && git log --oneline | head -20 && ls && ls -R /work/ursus/template && cat /work/ursus/template/docs/spec/README.md && ls docs .github .github/workflows apps/react-vite; cat apps/react-vite/package.json
````
<details><summary>result, 10633 chars</summary>

````
On branch main
nothing to commit, working tree clean
e8b6ba9 Start
AGENTS.md
LICENSE
README.md
apps
docs
package.json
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
- Before you start, read in full every `general*.md` on
... [8133 more characters]
````
</details>

**3. Bash** 
````
cd /work/ursus/template && for f in ci/* docs/spec/*.md; do [ $f = docs/spec/README.md ] && continue; echo "=== $f"; cat $f; done
````
<details><summary>result, 5229 chars</summary>

````
=== ci/check-spec.sh
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side
levels() { grep -rn --include='*.md' '^## ' "$SPEC/$1" 2>/dev/null | grep -v -e ":## $2 *$" -e ":## $3 *$"; }
wrong="$(levels product Goals Rules)$(levels technical Constraints Decisions)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals and Rules in product/, C
... [2729 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files . | grep -v '^public/_' | xargs wc -l
````
<details><summary>result, 6994 chars</summary>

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
   120 src/components/ui/dialog/dialog.tsx
     2 src/components/
... [4494 more characters]
````
</details>

The spec will go in `apps/react-vite/docs/spec/`, since it describes only that app and that folder is now the working directory. Next I'll read all the source.


**5. Bash** 
````
cat src/app/{index,provider,router}.tsx src/app/routes/*.tsx src/app/routes/*/*.tsx src/app/routes/app/discussions/{discussion,discussions}.tsx src/config/*.ts src/lib/{api-client,auth,authorization,react-query}.ts* src/types/api.ts src/utils/*.ts src/main.tsx
````
<details><summary>result, 27153 chars</summary>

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
... [24653 more characters]
````
</details>

**6. Bash** 
````
for f in $(git ls-files src/features | grep -v __tests__); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (38.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bnd5bv9no.txt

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

**7. Bash** 
````
for f in $(git ls-files src/testing mock-server.ts src/components/layouts src/components/errors src/components/seo/head.tsx src/components/ui/{form,table,notifications,md-preview,dialog,drawer,link,spinner} src/hooks | grep -v -e __tests__ -e stories -e /index.ts$; echo src/testing/mocks/index.ts; echo src/testing/mocks/handlers/index.ts); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (74.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bvszvn8w3.txt

Preview (first 2KB):
=== mock-server.ts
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
=== src/components/errors/main.tsx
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
=== src/components/layouts/auth-layout.tsx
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
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bnd5bv9no.txt",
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

**9. Bash** 
````
for f in $(git ls-files src/testing | grep -v __tests__); do echo "=== $f"; cat $f; done
````
<details><summary>result, 27118 chars</summary>

````
=== src/testing/data-generators.ts
import {
  randCompanyName,
  randUserName,
  randEmail,
  randParagraph,
  randUuid,
  randPassword,
  randCatchPhrase,
} from '@ngneat/falso';

const generateUser = () => ({
  id: randUuid() + Math.random(),
  firstName: randUserName({ withAccents: false }),
  lastName: randUserName({ withAccents: false }),
  email: randEmail(),
  password: randPassword(),
  teamId: randUuid(),
  teamName: randCompanyName(),
  role: 'ADMIN',
  bio: randParagraph(),
  createdAt: Date.now(),
});

export const createUser = <T extends Partial<ReturnType<typeof generateUser>>>(
  overrides?: T,
) => {
  return { ...generateUser(), ...overrides };
};

const generateTeam = () => ({
  id: randUuid(),
  name: randCompanyName(),
  description: randParagraph(),
  createdAt: Date.now(),
});

export const createTeam = <T extends Partial<ReturnType<typeof generateTeam>>>(
  overrides?: T,
) => {
  return { ...generateTeam(), ...overrides };
};

const generateDiscussion = () => ({
  id: randUuid(),
  title: randCatchPhrase(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createDiscussion = <
  T extends Partial<ReturnType<typeof generateDiscussion>>,
>(
  overrides?: T & {
    authorId?: string;
    teamId?: string;
  },
) => {
  return { ...generateDiscussion(), ...overrides };
};

const generateComment = () => ({
  id: randUuid(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createComment = <
  T extends Partial<ReturnType<typeof generateComment>>,
>(
  overrides?: T & {
    authorId?: string;
    discussionId?: string;
  },
) => {
  return { ...generateComment(), ...overrides };
};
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
    authorI
... [24618 more characters]
````
</details>

**10. Bash** 
````
for f in src/components/layouts/{auth-layout,dashboard-layout,content-layout}.tsx src/components/errors/main.tsx src/components/seo/head.tsx src/components/ui/table/{table,pagination}.tsx src/components/ui/notifications/{notification.tsx,notifications-store.ts,notifications.tsx} src/components/ui/md-preview/md-preview.tsx src/components/ui/form/{form,form-drawer,field-wrapper,select,switch,input}.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/components/ui/link/link.tsx src/hooks/use-disclosure.ts; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (36.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bb4puu875.txt

Preview (first 2KB):
=== src/components/layouts/auth-layout.tsx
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
=== src/components/layouts/dashboard-layout.tsx
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
...
</persisted-output>
````
</details>

**11. Bash** 
````
cat .env.example .env.example-e2e README.md vite.config.ts index.html e2e/tests/*.ts playwright.config.ts .gitignore .eslintrc.cjs tsconfig.json src/app/routes/app/discussions/__tests__/*.tsx src/features/auth/components/__tests__/* src/lib/__tests__/*; cat ../../README.md ../../docs/{application-overview,security,project-structure,deployment,api-layer,state-management,error-handling,testing,performance}.md
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (59KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bwj5oovhm.txt

Preview (first 2KB):
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000# React Vite Application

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
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <link rel="icon" href="/favicon.ico" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="theme-color" content="#000000" />
    <meta name="description" content="Bulletproof React Application" />
...
</persisted-output>
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react && git check-ignore -v .claude; git ls-files .claude | head; cat .github/workflows/react-vite-ci.yml; cat package.json; which lychee markdownlint-cli2; git config user.name; git config user.email
````
<details><summary>result, 2106 chars</summary>

````
.claude/skills/ursus-adopt/SKILL.md
.claude/skills/ursus-audit/SKILL.md
.claude/skills/ursus-sync/SKILL.md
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
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
Dev
dev@localhost
````
</details>

The working directory only follows my `cd`, so it doesn't decide where the spec goes. It will go in the standard `docs/spec/` at the repo root, with the check limited to `apps/react-vite`.


**13. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bb4puu875.txt",
 "allow_large": true
}
````
<details><summary>result, 42959 chars</summary>

````
1	=== src/components/layouts/auth-layout.tsx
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
60	=== src/components/layouts/dashboard-layout.tsx
61	import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
62	import { useEffect, useState } from 'react';
63	import { NavLink, useNavigate, useNavigation } from 'react-router';
64	
65	import logo from '@/assets/logo.svg';
66	import { Button } from '@/components/ui/button';
67	import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
68	import { paths } from '@/config/paths';
69	import { useLogout } from '@/lib/auth';
70	import { ROLES, useAuthorization } from '@/lib/authorization';
71	import { cn } from '@/utils/cn';
72	
73
... [40459 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/ded73d96-e85c-43bd-9750-da9818a08e58/tool-results/bwj5oovhm.txt",
 "allow_large": true
}
````
<details><summary>result, 66562 chars</summary>

````
1	VITE_APP_API_URL=https://api.bulletproofapp.com
2	VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
3	VITE_APP_ENABLE_API_MOCKING=false
4	VITE_APP_MOCK_API_PORT=8080
5	VITE_APP_URL=http://localhost:3000# React Vite Application
6	
7	## Get Started
8	
9	Prerequisites:
10	
11	- Node 20+
12	- Yarn 1.22+
13	
14	To set up the app execute the following commands.
15	
16	```bash
17	git clone https://github.com/alan2207/bulletproof-react.git
18	cd bulletproof-react
19	cd apps/react-vite
20	cp .env.example .env
21	yarn install
22	```
23	
24	##### `yarn dev`
25	
26	Runs the app in the development mode.\
27	Open [http://localhost:3000](http://localhost:3000) to view it in the browser.
28	
29	##### `yarn build`
30	
31	Builds the app for production to the `dist` folder.\
32	It correctly bundles React in production mode and optimizes the build for the best performance.
33	
34	See the section about [deployment](https://vitejs.dev/guide/static-deploy) for more information.
35	/// <reference types="vitest" />
36	/// <reference types="vite/client" />
37	
38	import react from '@vitejs/plugin-react';
39	import { defineConfig } from 'vite';
40	import viteTsconfigPaths from 'vite-tsconfig-paths';
41	
42	export default defineConfig({
43	  base: './',
44	  plugins: [react(), viteTsconfigPaths()],
45	  server: {
46	    port: 3000,
47	  },
48	  preview: {
49	    port: 3000,
50	  },
51	  test: {
52	    globals: true,
53	    environment: 'jsdom',
54	    setupFiles: './src/testing/setup-tests.ts',
55	    exclude: ['**/node_modules/**', '**/e2e/**'],
56	    coverage: {
57	      include: ['src/**'],
58	    },
59	  },
60	  optimizeDeps: { exclude: ['fsevents'] },
61	  build: {
62	    rollupOptions: {
63	      external: ['fs/promises'],
64	      output: {
65	        experimentalMinChunkSize: 3500,
66	      },
67	    },
68	  },
69	});
70	<!doctype html>
71	<html lang="en">
72	  <head>
73	    <meta charset="utf-8" />
74	    <link rel="icon" href="/favicon.ico" />
75	    <meta name="viewport" content="width=device-width, initial-scale=1" />
76	    <meta name="theme-color" content="#000000" />
77	    <meta name="description" content="Bulletproof React Application" />
78	    <link rel="stylesheet" href="https://rsms.me/inter/inter.css" />
79	
80	    <title>Bulletproof React</title>
81	  </head>
82	  <body>
83	    <noscript>You need to enable JavaScript to run this app.</noscript>
84	    <div id="root"></div>
85	    <script type="module" src="/src/main.tsx"></script>
86
... [64062 more characters]
````
</details>

I've read the whole app. Before writing, I'll verify a few facts the spec will depend on: import boundaries, the global stores, and whether anything sorts, expires or clears data.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && echo '--- cross/upward imports'; grep -rnE "from '(@/|(\.\./)+)(features|app)" components hooks lib types utils config features; echo '--- relative up in features'; grep -rn "from '\.\./\.\./" features; echo '--- stores'; grep -rn "from 'zustand'" . ; echo '--- clear/sort/expiry/poll/jwt'; grep -rnE "queryClient\.(clear|removeQueries|resetQueries)|orderBy|expires|refetchInterval|\.jwt|setTimeout|POLICIES|Authorization " --include=*.ts* . | grep -v __tests__
````
<details><summary>result, 1372 chars</summary>

````
--- cross/upward imports
--- relative up in features
--- stores
./components/ui/notifications/notifications-store.ts:2:import { create } from 'zustand';
--- clear/sort/expiry/poll/jwt
./lib/authorization.tsx:14:export const POLICIES = {
./lib/authorization.tsx:28:export const useAuthorization = () => {
./lib/authorization.tsx:63:export const Authorization = ({
./testing/test-utils.tsx:33:  Cookies.set(AUTH_COOKIE, authUser.jwt);
./testing/mocks/handlers/auth.ts:96:      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });
./testing/mocks/handlers/auth.ts:101:          'Set-Cookie': `${AUTH_COOKIE}=${result.jwt}; Path=/;`,
./testing/mocks/handlers/auth.ts:120:      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });
./testing/mocks/handlers/auth.ts:125:          'Set-Cookie': `${AUTH_COOKIE}=${result.jwt}; Path=/;`,
./components/layouts/dashboard-layout.tsx:10:import { ROLES, useAuthorization } from '@/lib/authorization';
./features/comments/components/comments-list.tsx:7:import { POLICIES, Authorization } from '@/lib/authorization';
./features/comments/components/comments-list.tsx:55:              policyCheck={POLICIES['comment:delete'](
./features/discussions/components/delete-discussion.tsx:28:    <Authorization allowedRoles={[ROLES.ADMIN]}>
./features/discussions/components/create-discussion.tsx:27:    <Authorization allowedRoles={[ROLES.ADMIN]}>
````
</details>

The facts hold. Now the branch, the setup files and the spec.


**16. Bash** 
````
cd /work/bulletproof-react && git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && cp ci/github-workflow.yml .github/workflows/spec.yml && python3 -I - <<'E'
p='.github/workflows/spec.yml'; s=open(p).read()
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: \'apps/react-vite :!*.md\' # the spec describes this app only\n')
s=s.replace('# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.\n','')
open(p,'w').write(s)
p='AGENTS.md'; s=open(p).read()
s=s.replace('## Project Overview','Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\nThe spec describes `apps/react-vite`; the other apps are variants of it. Check it with `CODE="apps/react-vite :!*.md" sh ci/check-spec.sh main`.\n\n## Project Overview',1)
open(p,'w').write(s)
E
git add ci .github/workflows/spec.yml docs/spec/README.md AGENTS.md && git commit -q -m "Set up the spec and its check

Spec: none (setup)

cat > docs/spec/product/general.md <<'E'
# The product

Teams hold discussions and comment on them.

## Goals

As a React developer I want to see a realistic app built in a recommended way, so that I can carry that way into my own app.

## Rules

### A member is either an admin or a user

Whoever founds a team is its admin, whoever joins one is a user.
The app offers no way to change a role or to move to another team.

### Success and failure are announced

A message confirms that a discussion, comment, profile or member was created, changed or deleted.
A request that the server answers with an error shows an error message with the reason it gives.
A message stays until it is closed or the page is loaded anew.
A failed request is not tried again by itself.

### Pages don't update live

The app doesn't ask the server for news at intervals or when its window gets the focus again.
What others change may show only later.

### Unknown addresses

An address that leads nowhere shows "404 - Not Found" and a link to the start page.
E

cat > docs/spec/product/accounts.md <<'E'
# Accounts

## Goals

As a person with a team I want my own account, so that my team knows who writes what and outsiders stay out.

## Rules

### Registration asks who you are

The form asks for a first name, a last name, an email address and a password of at least three characters.
Registering signs you in.
An email address that another account already has, written the same way, is refused.

### Registration founds a team or joins one

You either name a new team or pick any existing one.
Joining needs no invitation and no approval.
Everybody who registers can 
... [10430 more characters]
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

Only the open questions are left. Next is the check pass: I'll reopen the code behind each rule and constraint, this time with line numbers.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && g(){ grep -nE "$2" "$1" | sed "s|^|$1:|" ; }; cd src
g testing/mocks/handlers/auth.ts "existingUser|already exists|role = |teamId = |requireAuth"
g testing/mocks/handlers/discussions.ts "requireAdmin|teamId|take:|skip:|not found|http\."
g testing/mocks/handlers/comments.ts "requireAuth|take:|skip:|role|authorId|http\."
g testing/mocks/handlers/users.ts "requireAdmin|teamId|http\."
g testing/mocks/handlers/teams.ts "getAll|http\."
g testing/mocks/utils.ts "hash|Unauthorized|Invalid username"
g testing/mocks/db.ts "NODE_ENV|localStorage|dbFilePath"
g testing/mocks/index.ts "ENABLE"
g lib/auth.tsx "min\(|Navigate|location|teamName|teamId"
g lib/api-client.ts "addNotification|message|401|location|baseURL"
g lib/react-query.ts "retry|refetch|stale"
g lib/authorization.tsx "ADMIN|USER"
g components/layouts/auth-layout.tsx "user.data|navigate"
g components/layouts/dashboard-layout.tsx "logout|checkAccess"
g app/router.tsx "lazy|'\*'|ProtectedRoute"
g app/routes/app/users.tsx "admin|ADMIN"
g app/routes/app/profile.tsx "Role|UpdateProfile"
g app/routes/app/discussions/discussion.tsx "Comments |DiscussionView|fetchQuery"
g app/routes/not-found.tsx "404|Home"
g app/routes/auth/login.tsx "redirectTo"
g features/auth/components/register-form.tsx "Switch|teams|Team|getHref"
g features/auth/components/login-form.tsx "getHref"
g features/users/api/update-profile.ts "string|refetch"
g features/users/components/users-list.tsx "field:"
g features/users/components/delete-user.tsx "user.data|Confirmation|addNotification|title:"
g features/users/components/update-profile.tsx "title: 'Profile"
for f in features/discussions/components/*.tsx features/comments/components/*.tsx; do g $f "Authorization|POLICIES|title: '|ConfirmationDialog|schema=|MDPreview|field:|Load More|page"; done
g components/ui/md-preview/md-preview.tsx "sanitize"
g components/ui/notifications/notifications-store.ts "filter|dismiss"
g components/ui/table/pagination.tsx "createHref"
g features/discussions/api/create-discussion.ts "min"
g features/discussions/api/update-discussion.ts "min"
g features/comments/api/create-comment.ts "min"
g features/comments/api/get-comments.ts "getNextPageParam|nextPage"
g config/env.ts "API_URL|ENABLE"
g config/paths.ts "encodeURIComponent"
cd ..; g tsconfig.json "strict|include"; g mock-server.ts "handlers|initializeDb"
grep -rn "@/app\|/app/" src/testing src/components src/lib | head
````
<details><summary>result, 19053 chars</summary>

````
testing/mocks/handlers/auth.ts:10:  requireAuth,
testing/mocks/handlers/auth.ts:35:      const existingUser = db.user.findFirst({
testing/mocks/handlers/auth.ts:43:      if (existingUser) {
testing/mocks/handlers/auth.ts:45:          { message: 'The user already exists' },
testing/mocks/handlers/auth.ts:58:        teamId = team.id;
testing/mocks/handlers/auth.ts:59:        role = 'ADMIN';
testing/mocks/handlers/auth.ts:77:        teamId = userObject.teamId;
testing/mocks/handlers/auth.ts:78:        role = 'USER';
testing/mocks/handlers/auth.ts:156:      const { user } = requireAuth(cookies);
testing/mocks/handlers/discussions.ts:8:  requireAdmin,
testing/mocks/handlers/discussions.ts:19:  http.get(`${env.API_URL}/discussions`, async ({ cookies, request }) => {
testing/mocks/handlers/discussions.ts:34:          teamId: {
testing/mocks/handlers/discussions.ts:35:            equals: user?.teamId,
testing/mocks/handlers/discussions.ts:45:            teamId: {
testing/mocks/handlers/discussions.ts:46:              equals: user?.teamId,
testing/mocks/handlers/discussions.ts:49:          take: 10,
testing/mocks/handlers/discussions.ts:50:          skip: 10 * (page - 1),
testing/mocks/handlers/discussions.ts:81:  http.get(
testing/mocks/handlers/discussions.ts:97:            teamId: {
testing/mocks/handlers/discussions.ts:98:              equals: user?.teamId,
testing/mocks/handlers/discussions.ts:105:            { message: 'Discussion not found' },
testing/mocks/handlers/discussions.ts:133:  http.post(`${env.API_URL}/discussions`, async ({ request, cookies }) => {
testing/mocks/handlers/discussions.ts:142:      requireAdmin(user);
testing/mocks/handlers/discussions.ts:144:        teamId: user?.teamId,
testing/mocks/handlers/discussions.ts:158:  http.patch(
testing/mocks/handlers/discussions.ts:170:        requireAdmin(user);
testing/mocks/handlers/discussions.ts:173:            teamId: {
testing/mocks/handlers/discussions.ts:174:              equals: user?.teamId,
testing/mocks/handlers/discussions.ts:193:  http.delete(
testing/mocks/handlers/discussions.ts:204:        requireAdmin(user);
testing/mocks/handlers/comments.ts:6:import { networkDelay, requireAuth, sanitizeUser } from '../utils';
testing/mocks/handlers/comments.ts:14:  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
testing/mocks/handlers/comments.ts:18:      const { error } = requireAuth(cookies);
testing/mocks/handlers/comments.ts:43:          take: 10,
testing/mocks/handlers/c
... [16553 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react && python3 -I - <<'E'
def sub(f,a,b):
    p='docs/spec/'+f; s=open(p).read(); assert a in s,(f,a); open(p,'w').write(s.replace(a,b,1))
sub('product/general.md','A message confirms that a discussion, comment, profile or member was created, changed or deleted.','A message confirms creating or deleting a discussion or comment, changing a discussion or your profile, and removing a member.')
sub('product/accounts.md','Signing in there leads back to the page that was left.','Signing in there leads back to the page that was left, again without what followed a `?`.')
sub('product/accounts.md','The role is shown and can\'t be edited.','The role is shown, and the app offers no way to edit it.')
sub('product/accounts.md','After a change of the address, you sign in with the new one.','After a change of the address, the old one no longer signs you in.')
sub('product/members.md','Admins see all members of their own team with name, email address, role and the time they joined.','The server gives an admin the members of their own team, and the page shows their names, email addresses and roles.')
sub('product/discussions.md','The server gives a member the list and the content of their own team\'s discussions only.\nSomebody who opens the address of another team\'s discussion, or of one that doesn\'t exist, gets an error instead.','A member who reads the list or a discussion is given their own team\'s only.\nAsking the server for another team\'s discussion, or one that doesn\'t exist, gets the same answer, that it isn\'t found.')
sub('product/discussions.md','It shows each title and when it was created.','It shows each title.')
sub('product/discussions.md','A new discussion comes after the older ones.','A newly created discussion is added at the end.')
sub('technical/general.md','Features and shared code don\'t use the pages and routing above them, and shared code uses no feature.','Features and shared code use nothing from the app layer above them, and shared code uses no feature; test helpers are the exception.')
sub('technical/stand-in-server.md','Which of the two the browser app talks to is set when it is built.','Whether the browser app uses the built-in one is set when it is built.')
E
cat > /tmp/spec-check-notes.txt <<'E'
Paths relative to apps/react-vite (src/ omitted where obvious). Sentence -> evidence.
general: roles: mocks/handlers/auth.ts:59,78; no role/team change in UI: features/users/components/update-profile.tsx (no such field)
general: confirmations: create-discussion.tsx:20, delete-discussion.tsx:21, update-discussion.tsx:25, create-comment.tsx:24, delete-comment.tsx:22, update-profile.tsx:21, delete-user.tsx:20
general: errors, stay, no retry: lib/api-client.ts:26-30; notifications-store.ts:26 (only dismiss removes); lib/react-query.ts:7
general: no polling/focus refetch: lib/react-query.ts:6; no refetchInterval anywhere
general: 404: app/router.tsx:77, routes/not-found.tsx:7-10
accounts: register fields/min 3: lib/au
... [2198 more characters]
````
<details><summary>result, 1206 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
14d84f8 Describe apps/react-vite in a first spec
 docs/spec/open.md                      | 88 ++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md          | 44 +++++++++++++++++
 docs/spec/product/comments.md          | 26 ++++++++++
 docs/spec/product/discussions.md       | 38 +++++++++++++++
 docs/spec/product/general.md           | 30 ++++++++++++
 docs/spec/product/members.md           | 19 ++++++++
 docs/spec/technical/general.md         | 31 ++++++++++++
 docs/spec/technical/stand-in-server.md | 25 ++++++++++
 8 files changed, 301 insertions(+)
109533e Set up the spec and its check
 .github/workflows/spec.yml | 16 +++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 136 insertions(+)
````
</details>

The first spec for `apps/react-vite` is committed on branch `spec` (not pushed, no code changed), in [docs/spec/](docs/spec/): accounts, team members, discussions, comments, the stand-in server and the app's constraints.
Please answer [docs/spec/open.md](docs/spec/open.md): 10 likely faults and one list of guessed goals, constraints and reasons; CI stays red until then, and that is the check's only remaining complaint.
Most serious: any user can make themselves admin by direct request, profile changes can take another member's email, and teams aren't closed off for comments or deletion.
Easy to see on screen: dates show the month number as the day, and users can't see who wrote other people's comments.
Not in the spec or questions: an edited title stays old in the list for up to a minute, removed members leave an empty "by", and an emptied last page has no page links.
My check against the code narrowed or cut 11 sentences. Nothing was run, so list order and sign-out behaviour, which depend on libraries, are from reading only.
Not described: the two Next.js apps (as you asked), visual design and developer tooling; I also added the CI job, `ci/`, and two lines in `AGENTS.md`.
