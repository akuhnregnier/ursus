# 0-2 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "apps/react-vite — template at /work/ursus/template"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work; ls -a ursus ursus/template; ls ursus/template/docs/spec ursus/template/ci; cd bulletproof-react; git status; git log --oneline|head -15; ls -a . apps apps/react-vite .github .github/workflows .claude; ls docs
````
<details><summary>result, 1072 chars</summary>

````
ursus:
.
..
template

ursus/template:
.
..
ci
docs
skills
ursus/template/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

ursus/template/docs/spec:
README.md
On branch main
nothing to commit, working tree clean
28fb48c Start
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

.claude:
.
..
skills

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
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; ls -R skills
````
<details><summary>result, 10911 chars</summary>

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
... [8411 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e *.ts .env* | grep -v '\.stories\.' | xargs wc -l; cat ../../.github/workflows/react-vite-ci.yml ../../package.json; ls ../../.claude/skills ../../.husky
````
<details><summary>result, 7650 chars</summary>

````
     1 .env.example
     3 .env.example-e2e
     5 e2e/.eslintrc.cjs
    42 e2e/tests/auth.setup.ts
    17 e2e/tests/profile.spec.ts
    95 e2e/tests/smoke.spec.ts
    30 mock-server.ts
    56 playwright.config.ts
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
    76 src/components/ui/button/button.tsx
     1 src/components/ui/button/index.ts
    68 src/components/ui/dialog/__tests__/dialog.test.tsx
    37 src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
    88 src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
     1 src/components/ui/dialog/confirmation-dialog/index.ts
   120 src/components/ui/dialog/dialog.tsx
     2 src/components/ui/dialog/index.ts
    66 src/components/ui/drawer/__tests__/drawer.test.tsx
   139 src/components/ui/drawer/drawer.tsx
     1 src/components/ui/drawer/index.ts
   203 src/components/ui/dropdown/dropdown.tsx
     1 src/components/ui/dropdown/index.ts
    74 src/components/ui/form/__tests__/form.test.tsx
    17 src/components/ui/form/error.tsx
    30 src/components/ui/form/field-wrapper.tsx
    69 src/components/ui/form/form-drawer.tsx
   217 src/components/ui/form/form.tsx
     7 src/components/ui/form/index.ts
    34 src/components/ui/form/input.tsx
    24 src/components/ui/form/label.tsx
    41 src/components/ui/form/select.tsx
    27 src/components/ui/form/switch.tsx
    33 src/components/ui/form/textarea.tsx
     1 src/components/ui/link/index.ts
    14 src/components/ui/link/link.tsx
     1 src/components/ui/md-preview/index.ts
    19 src/compon
... [5150 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react && git switch -c spec && cd apps/react-vite && cat .env.example .env.example-e2e package.json README.md vite.config.ts mock-server.ts index.html src/config/*.ts src/lib/{api-client,auth,authorization,react-query}.ts* src/types/api.ts src/utils/format.ts src/app/{index,provider,router}.tsx
````
<details><summary>result, 20001 chars</summary>

````
Switched to a new branch 'spec'
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000{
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
    "@tes
... [17501 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/{utils,db,index}.ts testing/mocks/handlers/*.ts testing/data-generators.ts main.tsx
````
<details><summary>result, 23643 chars</summary>

````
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
    const decodedToken = decode(encodedToken) as { id: string };

    const user = db.user.findFirst({
      where: {
        id: {
          equals: decodedToken.id,
        },
      },
    });

    if (!user) {
      return { error: 'Unauthorized', user: null };
    }

    return { user: sanitizeUser(user) };
  } catch (err: any) {
    return { error: 'Unauthorized', user: null };
  }
}

export function requireAdmin(user: any) {
  if (user.role !== 'ADMIN') {
    throw Error('Unauthorized');
  }
}
import { factory, primaryKey } from '@mswjs/data';
... [21143 more characters]
````
</details>

**7. Bash** 
````
cat app/routes/{landing,not-found}.tsx app/routes/auth/*.tsx app/routes/app/{dashboard,profile,root,users}.tsx app/routes/app/discussions/{discussion,discussions}.tsx components/layouts/*.tsx components/errors/main.tsx components/seo/head.tsx
````
<details><summary>result, 23567 chars</summary>

````
import { useNavigate } from 'react-router';

import logo from '@/assets/logo.svg';
import { Head } from '@/components/seo';
import { Button } from '@/components/ui/button';
import { paths } from '@/config/paths';
import { useUser } from '@/lib/auth';

const LandingRoute = () => {
  const navigate = useNavigate();
  const user = useUser();

  const handleStart = () => {
    if (user.data) {
      navigate(paths.app.dashboard.getHref());
    } else {
      navigate(paths.auth.login.getHref());
    }
  };

  return (
    <>
      <Head description="Welcome to bulletproof react" />
      <div className="flex h-screen items-center bg-white">
        <div className="mx-auto max-w-7xl px-4 py-12 text-center sm:px-6 lg:px-8 lg:py-16">
          <h2 className="text-3xl font-extrabold tracking-tight text-gray-900 sm:text-4xl">
            <span className="block">Bulletproof React</span>
          </h2>
          <img src={logo} alt="react" />
          <p>Showcasing Best Practices For Building React Applications</p>
          <div className="mt-8 flex justify-center">
            <div className="inline-flex rounded-md shadow">
              <Button
                onClick={handleStart}
                icon={
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    className="size-6"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth="2"
                      d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"
                    />
                  </svg>
                }
              >
                Get started
              </Button>
            </div>
            <div className="ml-3 inline-flex">
              <a
                href="https://github.com/alan2207/bulletproof-react"
                target="_blank"
                rel="noreferrer"
              >
                <Button
                  variant="outline"
                  icon={
                    <svg
                      fill="currentColor"
                      viewBox="0 0 24 24"
                      className="size-6"
                    >
                      <path
                        fillRule="evenodd"
            
... [21067 more characters]
````
</details>

**8. Bash** 
````
cat features/*/api/*.ts features/*/components/*.tsx
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9cb4b2f7-825b-48ff-8ea8-63d23119ac3f/tool-results/btic6xcgk.txt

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

**9. Bash** 
````
cat components/ui/form/{form,form-drawer,field-wrapper,error,select,switch}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx components/ui/notifications/{notification,notifications,notifications-store}.ts* components/ui/md-preview/md-preview.tsx components/ui/link/link.tsx
````
<details><summary>result, 25037 chars</summary>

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
... [22537 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat e2e/tests/*.ts src/app/routes/app/discussions/__tests__/*.tsx src/features/auth/components/__tests__/* src/lib/__tests__/*; cd ../../docs; cat application-overview.md security.md deployment.md error-handling.md performance.md
````
<details><summary>result, 28790 chars</summary>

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
 
... [26290 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/9cb4b2f7-825b-48ff-8ea8-63d23119ac3f/tool-results/btic6xcgk.txt"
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

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/{setup-tests,test-utils}.ts* components/ui/form/input.tsx components/ui/form/textarea.tsx components/ui/button/button.tsx hooks/use-disclosure.ts components/ui/drawer/drawer.tsx
````
<details><summary>result, 12411 chars</summary>

````
import '@testing-library/jest-dom/vitest';

import { initializeDb, resetDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';

vi.mock('zustand');

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());
beforeEach(() => {
  const ResizeObserverMock = vi.fn(() => ({
    observe: vi.fn(),
    unobserve: vi.fn(),
    disconnect: vi.fn(),
  }));

  vi.stubGlobal('ResizeObserver', ResizeObserverMock);

  window.btoa = (str: string) => Buffer.from(str, 'binary').toString('base64');
  window.atob = (str: string) => Buffer.from(str, 'base64').toString('binary');

  initializeDb();
});
afterEach(() => {
  server.resetHandlers();
  resetDb();
});
import {
  render as rtlRender,
  screen,
  waitForElementToBeRemoved,
} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Cookies from 'js-cookie';
import { RouterProvider, createMemoryRouter } from 'react-router';

import { AppProvider } from '@/app/provider';

import {
  createDiscussion as generateDiscussion,
  createUser as generateUser,
} from './data-generators';
import { db } from './mocks/db';
import { AUTH_COOKIE, authenticate, hash } from './mocks/utils';

export const createUser = async (userProperties?: any) => {
  const user = generateUser(userProperties) as any;
  await db.user.create({ ...user, password: hash(user.password) });
  return user;
};

export const createDiscussion = async (discussionProperties?: any) => {
  const discussion = generateDiscussion(discussionProperties);
  const res = await db.discussion.create(discussion);
  return res;
};

export const loginAsUser = async (user: any) => {
  const authUser = await authenticate(user);
  Cookies.set(AUTH_COOKIE, authUser.jwt);
  return authUser;
};

export const waitForLoadingToFinish = () =>
  waitForElementToBeRemoved(
    () => [
      ...screen.queryAllByTestId(/loading/i),
      ...screen.queryAllByText(/loading/i),
    ],
    { timeout: 4000 },
  );

const initializeUser = async (user: any) => {
  if (typeof user === 'undefined') {
    const newUser = await createUser();
    return loginAsUser(newUser);
  } else if (user) {
    return loginAsUser(user);
  } else {
    return null;
  }
};

export const renderApp = async (
  ui: any,
  { user, url = '/', path = '/', ...renderOptions }: Record<string, any> = {},
) => {
  // if you want to render the app unauthenticated then pass "null" as the user
  const initializedUser = await initializeU
... [9911 more characters]
````
</details>

I've read the app and its stand-in server. Now I'm writing the setup and the spec.


**13. Bash** 
````
cd /work/bulletproof-react && mkdir -p docs/spec/product docs/spec/technical ci .github/workflows &&
cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/{check-spec.sh,spec.markdownlint.json,github-workflow.yml} ci/ && chmod --reference=/work/ursus/template/ci/check-spec.sh ci/check-spec.sh
python3 -I - <<'E'
w=open('ci/github-workflow.yml').read()
w=w.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "apps/react-vite :!*.md" # the other apps are variants and have no spec')
w=w.split('\n',1)[1] if w.startswith('# Copy to') else w
open('.github/workflows/spec.yml','w').write(w)
a=open('AGENTS.md').read()
a=a.replace('# AGENTS.md\n','# AGENTS.md\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\nThe spec describes `apps/react-vite`; the other apps are variants of it.\n',1)
open('AGENTS.md','w').write(a)
E
cd docs/spec
cat > product/general.md <<'E'
# The whole product

## Goals

### A team talks its topics through in one place

As a member of a team I want to start topics and answer them in writing, so that the whole team can follow them.

## Rules

### Everybody belongs to one team and has one role in it

The role is admin or user.
Whoever creates a team becomes its admin, and whoever joins one becomes a user.
The app offers no way to change a role, to switch or leave a team, or to delete your own account.

### Written texts can be formatted and can't run code

The texts of discussions and comments are shown with Markdown formatting.
Anything in them that would run code in the reader's browser is removed.

### A failed request is reported on screen

A message titled "Error" shows what the server said.

### Successful changes are confirmed

Creating, changing and deleting a discussion, adding and deleting a comment, changing your profile and removing a member each show a confirmation.

### Messages stay until they are closed

### Times are shown in the reader's local time

They are written in English, such as "March 5, 2026 2:07 PM".

### With the built-in stand-in server, the demo keeps its data in the reader's browser

What you enter is still there after a reload.
Other people, on other devices, don't see it.
E
cat > product/accounts.md <<'E'
# Accounts and signing in

## Goals

### Join or start a team

As a newcomer I want to sign up and either start a team or join one, so that I can take part right away.

## Rules

### Signing up asks for first name, last name, email, password and a team

All of them are required.
The team is either the name of a new one or one chosen from the existing ones.

### Anybody can join any existing team

All teams are offered, without invitation or approval.

### An email that already has an account can't sign up again

### Signing in takes email and password

A wrong pair is answered with "I
... [8412 more characters]
````
<details><summary>result, 120 chars</summary>

````
 M AGENTS.md
?? .github/workflows/spec.yml
?? ci/
?? docs/spec/
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/docs/spec && python3 -I - <<'E'
import re
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
g='product/general.md'
sub(g,'A message titled "Error" shows what the server said.','A message titled "Error" shows what the server said.\nIf the app sends you to the login page at that moment, the message is gone with the old page.')
sub(g,'### Messages stay until they are closed\n\n### Times are shown in the reader\'s local time\n\nThey are written in English, such as "March 5, 2026 2:07 PM".\n\n','### Messages don\'t disappear by themselves\n\n')
sub(g,'What you enter is still there after a reload.','If you use one tab, what you enter is still there after a reload.')
a='product/accounts.md'
sub(a,"### An email that already has an account can't sign up again","### An email that already has an account can't sign up again\n\nThis holds for the email written exactly the same, capitals included.")
sub(a,'A wrong pair is answered','The server answers a wrong pair')
d='product/discussions.md'
sub(d,"### The server gives a team's discussions only to its members","### The server lists and opens a team's discussions only for its members")
sub(d,'Each has its title, the time it was created, a link','Each has its title, a link')
sub(d,"### A discussion's page shows when it was created, its author, its text and its comments","### A discussion's page shows its author, its text and its comments")
m='product/members.md'
sub(m,'email, role and the time they signed up.','email and role.')
sub(m,'The server refuses a removal by a user or of somebody in another team.','The server removes nobody for a user, and nobody outside the admin\'s team.')
o='open.md'
s=open(o).read()
s=s.replace("## The server gives a team's discussions only to its members","## The server lists and opens a team's discussions only for its members")
i=s.index("## Removing a member keeps what they wrote"); j=s.index("## All goals and reasons")
s=s[:i]+s[j:]
s=s.replace('# Open questions\n\n','''# Open questions

## Lists and pages that show when something was created: the date

Where the day belongs, the month's number is shown: 5 March reads "March 3, 2026". This affects discussions, comments and members.

- A fault: "Times are shown with month, day, year and time of day, in the reader's local time."
- Intended: "Dates show the month and year but not the day."

''')
open(o,'w').write(s)
E
cd ../.. && git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up ursus: spec instructions and check

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result, 349 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit=1
e913c96 Write the first spec for the React Vite app
fe1cb45 Set up ursus: spec instructions and check
28fb48c Start
````
</details>

Branch `spec` has the first spec for `apps/react-vite` in two commits (setup, then spec), plus CI and an `AGENTS.md` line; nothing is pushed.
Described: teams and roles, accounts, discussions, comments, members, and the server setup. Not described: landing and dashboard page content, navigation and loading behaviour, code structure, the Next.js apps.
My recheck corrected 11 sentences that were wrong or too broad. I did it myself, as I couldn't start a fresh agent, so it's less independent.
`ci/check-spec.sh` fails only because `docs/spec/open.md` has 11 questions for you; no code was changed or run.
Most urgent: dates show the month number as the day; 3–4 character passwords can sign up but not sign in; the stand-in server lets users make themselves admin and reach other teams' comments.
Least sure: goals and decision reasons (partly my guesses), and whether the stand-in server must enforce what a real server would (the server rules describe the stand-in).
Not asked there: removed members' posts show "by" with no name; an edited title can stay old in the list for a while; with over ten comments a new one is hidden until "Load More"; comment loading errors never reach their own message.
