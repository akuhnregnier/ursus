# 2 / s5


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls docs apps/react-vite /work/handoff; cat docs/product.md; cd apps/react-vite && find src -type f | grep -v node_modules && cat package.json
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (49.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/781452c6-c676-46c5-8067-282075a90f3a/tool-results/bpmkto01h.txt

Preview (start and end):
27d8139 Add answers to discussions and confidential reports of comments
bfe6821 Add the activity page, muting of discussions and relative times
90300bf Add closing of discussions, comment counts, publish confirmation and former members
16364d1 Add private discussion drafts and ask before discarding form changes
8132555 Initial commit
/work/handoff:

apps/react-vite:
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
mocked-db.json
node_modules
package.json
playwright.config.ts
[… 47.6KB omitted …]
    "@types/react": "^18.3.1",
    "@types/react-dom": "^18.3.0",
    "@typescript-eslint/eslint-plugin": "^7.8.0",
    "@typescript-eslint/parser": "^7.8.0",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.19",
    "cors": "^2.8.5",
    "eslint": "8",
    "eslint-config-prettier": "^9.1.0",
    "eslint-import-resolver-typescript": "^3.6.1",
    "eslint-plugin-import": "^2.29.1",
    "eslint-plugin-jest-dom": "^5.4.0",
    "eslint-plugin-jsx-a11y": "^6.8.0",
    "eslint-plugin-playwright": "^1.6.0",
    "eslint-plugin-prettier": "^5.1.3",
    "eslint-plugin-react": "^7.34.1",
    "eslint-plugin-react-hooks": "^4.6.2",
    "eslint-plugin-tailwindcss": "^3.15.1",
    "eslint-plugin-testing-library": "^6.2.2",
    "eslint-plugin-vitest": "^0.5.4",
    "express": "^4.19.2",
    "husky": "^9.0.11",
    "jest-environment-jsdom": "^29.7.0",
    "js-cookie": "^3.0.5",
    "jsdom": "^24.0.0",
    "lint-staged": "^15.2.2",
    "msw": "^2.2.14",
    "pino-http": "^10.1.0",
    "pino-pretty": "^11.1.0",
    "plop": "^4.0.1",
    "pm2": "^5.4.0",
    "postcss": "^8.4.38",
    "prettier": "^3.2.5",
    "storybook": "^8.0.9",
    "tailwindcss": "^3.4.3",
    "typescript": "^5.4.5",
    "vite": "^5.2.10",
    "vite-node": "^1.6.0",
    "vite-tsconfig-paths": "^4.3.2",
    "vitest": "^2.1.4"
  },
  "msw": {
    "workerDirectory": "public"
  },
  "lint-staged": {
    "*.+(ts|tsx)": [
      "yarn lint",
      "bash -c 'yarn check-types'"
    ]
  }
}
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react && cat docs/product.md; ls docs
````
<details><summary>result, 2080 chars</summary>

````
<persisted-output>
Output too large (37.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/781452c6-c676-46c5-8067-282075a90f3a/tool-results/byo4v5xor.txt

Preview (start and end):
# Discussions

Search, sort, linkable list state, pinning, drafts, closing and muting of discussions, answers, reports and the activity page in `apps/react-vite`, and the app-wide rules for forms, messages, irreversible actions, numbers, times and people who left.

Choices marked **(owner)** were decided for the owner.

## Scope and conventions

These are hard rules.

[… 35.4KB omitted …]
- In the app: the entry with its link and time, paging, past the end, the empty page, `Mute` and `Unmute`.

### Answers (`answers.test.ts`, `discussion-answers.test.tsx`)

- The answer is first across pages and there is one at most; `answered` follows, also after deleting the answer.
- Who may not mark; closed discussions; only changes are recorded; a new comment cannot mark itself.
- In the app: mark, replace and unmark; nothing offered to others or when closed.

### Reports (`reports.test.ts`, `src/app/routes/app/__tests__/reports.test.tsx`, `discussion-answers.test.tsx`)

- Admins of the team read and dismiss; everyone else gets 403 and nothing is recorded in the activity.
- Empty reason, own comment, unknown or foreign comment; closed discussions; reports go with the comment or discussion; former members.
- In the app: the form, no `Report` on own comments, the page with `Done`, navigation and page for admins only.

### Sign-in redirect (`src/lib/__tests__/redirect-to.test.tsx`)

- Render `ProtectedRoute` signed out at `/app/discussions?q=a&page=2`: `redirectTo` decodes to that.
- Make the API client receive a 401 with `window.location` stubbed to that path and query: the assigned `href` holds the same.
additional-resources.md
api-layer.md
application-overview.md
assets
components-and-styling.md
deployment.md
error-handling.md
performance.md
product.md
project-standards.md
project-structure.md
security.md
state-management.md
testing.md
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && find src -type f | sort; ls e2e e2e/*
````
<details><summary>result, 8219 chars</summary>

````
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion-answers.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-former-member.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/reports.tsx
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
src/components/ui/badge/badge.tsx
src/components/ui/badge/index.ts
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
src/componen
... [5719 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/bulletproof-react/docs/product.md"
}
````
<details><summary>result, 39696 chars</summary>

````
1	# Discussions
2	
3	Search, sort, linkable list state, pinning, drafts, closing and muting of discussions, answers, reports and the activity page in `apps/react-vite`, and the app-wide rules for forms, messages, irreversible actions, numbers, times and people who left.
4	
5	Choices marked **(owner)** were decided for the owner.
6	
7	## Scope and conventions
8	
9	These are hard rules.
10	
11	- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
12	- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (`components`, `hooks`, `lib`, `types`, `utils`) never import from `features` or `app`.
13	- There is no real backend. Server behavior lives in the MSW handlers in `src/testing/mocks/handlers`, which also serve the browser and `mock-server.ts`.
14	- The full test suite, type check and lint pass.
15	- Existing tests keep passing. One that asserts something this feature changes (for example a table row's accessible name) is updated, not deleted or weakened.
16	- `e2e/tests/smoke.spec.ts` keeps working. It finds the drawer fields with `getByLabel('Title')` and `getByLabel('Body')` on the discussions page, clicks the buttons `Create Discussion` and `Delete Discussion` and the link `View`, and expects `No Entries Found` when the team has no discussions and no search is active. No new control may make those selectors match more than one element.
17	
18	## Domain rules
19	
20	### The discussion list
21	
22	A team's discussion list is defined by a search term `q`, a sort and a page. It holds the discussions the caller may see (see Drafts), so everything below, the counts included, leaves out other people's drafts.
23	
24	- **Matching:** leading and trailing whitespace is removed from `q`, and an empty result means no search. Otherwise a discussion matches when its title contains `q` as a literal substring (not a pattern), ignoring case. Only the title is searched.
25	- **Sort:** `newest` (`createdAt` descending), `oldest` (`createdAt` ascending) or `title` (title ascending, ignoring case). `newest` is the default, and any other value means `newest`. **(owner)** The `newest` default replaces the earlier order, which was the mock database insertion order (oldest first).
26	- **Order:** matching pinned discussions come first, then matching unpinned ones, each group in the chosen sort. **(owner)** The chosen sort, not pi
... [37196 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat app/routes/app/dashboard.tsx app/routes/app/activity.tsx app/router.tsx features/activity/api/get-activity.ts features/activity/components/activity-list.tsx features/comments/api/create-comment.ts features/comments/components/create-comment.tsx lib/react-query.ts
````
<details><summary>result, 12874 chars</summary>

````
import { ContentLayout } from '@/components/layouts';
import { useUser } from '@/lib/auth';
import { ROLES } from '@/lib/authorization';

const DashboardRoute = () => {
  const user = useUser();
  return (
    <ContentLayout title="Dashboard">
      <h1 className="text-xl">
        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
      </h1>
      <h4 className="my-3">
        Your role is : <b>{user.data?.role}</b>
      </h4>
      <p className="font-medium">In this application you can:</p>
      {user.data?.role === ROLES.USER && (
        <ul className="my-4 list-inside list-disc">
          <li>Create comments in discussions</li>
          <li>Delete own comments</li>
        </ul>
      )}
      {user.data?.role === ROLES.ADMIN && (
        <ul className="my-4 list-inside list-disc">
          <li>Create discussions</li>
          <li>Edit discussions</li>
          <li>Delete discussions</li>
          <li>Comment on discussions</li>
          <li>Delete all comments</li>
        </ul>
      )}
    </ContentLayout>
  );
};

export default DashboardRoute;
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getActivityQueryOptions } from '@/features/activity/api/get-activity';
import { ActivityList } from '@/features/activity/components/activity-list';
import { parsePageParam } from '@/features/activity/utils/page-param';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const page = parsePageParam(new URL(request.url).searchParams);

    // others act at any time, so every visit asks the API again
    return queryClient.fetchQuery({
      ...getActivityQueryOptions(page),
      staleTime: 0,
    });
  };

const ActivityRoute = () => {
  const queryClient = useQueryClient();
  return (
    <ContentLayout title="Activity">
      <ActivityList
        onDiscussionOpen={(discussionId) => {
          // the page must show what the entry tells of, not an older copy
          queryClient.removeQueries({
            queryKey: ['discussions', discussionId],
          });
          queryClient.removeQueries({ queryKey: ['comments', discussionId] });
        }}
      />
    </ContentLayout>
  );
};

export default ActivityRoute;
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { useMemo } from 'react';
import { createBrowserRou
... [10374 more characters]
````
</details>

**6. Bash** 
````
cd components/ui/form && cat form.tsx form-drawer.tsx form-guard.ts discard-changes-guard.tsx textarea.tsx index.ts; cat ../../layouts/content-layout.tsx
````
<details><summary>result, 12426 chars</summary>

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

import { FormGuardContext } from './form-guard';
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

  ret
... [9926 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cd testing && cat mocks/utils.ts mocks/db.ts mocks/handlers/activity.ts mocks/handlers/comments.ts mocks/handlers/index.ts test-utils.tsx data-generators.ts setup-tests.ts; cat ../utils/format.ts
````
<details><summary>result, 24528 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, delay } from 'msw';

import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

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
    throw Error('Un
... [22028 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/app/routes/app/__tests__/activity.test.tsx; head -80 src/testing/mocks/handlers/__tests__/activity.test.ts; cat e2e/tests/smoke.spec.ts; cat src/features/users/api/delete-user.ts; grep -rn "activity\|reports'" src/features/users src/features/discussions/api/delete-discussion.ts src/features/comments/api/delete-comment.ts; grep -rn "dashboard\|paths.app.root\|Welcome to" src e2e --include=*.ts* | head -40
````
<details><summary>result, 11198 chars</summary>

````
import { paths } from '@/config/paths';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import ActivityRoute, { clientLoader } from '../activity';
import DiscussionRoute from '../discussions/discussion';

const setup = async (entries: number) => {
  const user = await createUser({
    role: 'USER',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const discussion = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
  });
  for (let i = 0; i < entries; i++) {
    db.activity.create({
      type: 'comment_added',
      actorId: user.id,
      discussionId: discussion.id,
    });
  }
  return { user, discussion };
};

const open = (user: unknown, url = paths.app.activity.getHref()) =>
  renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    clientLoader,
  });

const findItems = async () => {
  const list = await screen.findByRole(
    'list',
    { name: 'Activity' },
    { timeout: 4000 },
  );
  return within(list).getAllByRole('listitem');
};

test('says who did what where and when, with a link', async () => {
  const { user, discussion } = await setup(1);
  await open(user);

  const [item] = await findItems();

  expect(item).toHaveTextContent(/Ann Lee commented on Summer party/);
  expect(item).toHaveTextContent(/Today, \d\d:\d\d/);
  expect(
    within(item).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', paths.app.discussion.getHref(discussion.id));
});

test('shows 20 per page', async () => {
  const { user } = await setup(21);
  const { router } = await open(user);

  expect(await findItems()).toHaveLength(20);

  await userEvent.click(screen.getByRole('link', { name: 'Go to next page' }));

  await waitFor(() => expect(router.state.location.search).toBe('?page=2'), {
    timeout: 4000,
  });
  await waitFor(async () => expect(await findItems()).toHaveLength(1));
});

test('goes to the last page from past the end', async () => {
  const { user } = await setup(1);
  const { router } = await open(user, '/app/activity?page=5');

  expect(await findItems()).toHaveLength(1);
  expect(router.state.location.search).toBe('');
});

test('says so when there is nothing', async () => {
  const { user } = await setup(0);
  await open(user);

  expect(
    await screen.findByText('No Entries Found', {}, { timeout: 4000 }),
  ).toBeInTheDoc
... [8698 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && python3 - <<'EOF'
import os
def w(p,c):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(c)
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))

sub('types/api.ts', open('types/api.ts').read()[-1:], '\n') if False else None
open('types/api.ts','a').write('''
export type HomeNews = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
  // a closed discussion takes no reply
  closed: boolean;
};

export type TeamNumbers = {
  discussions: number;
  openQuestions: number;
  comments: number;
  members: number;
};

export type Home = {
  news: HomeNews[];
  numbers: TeamNumbers;
};
''')

w('testing/mocks/handlers/home.ts','''import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  describePerson,
  isAnswered,
  mutedDiscussionIds,
  networkDelay,
  requireAuth,
} from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error || !user) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // drafts are nobody's business, and their authors' is not the team's
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user.teamId } } })
          .filter((discussion) => !discussion.draft)
          .map((discussion) => [discussion.id, discussion]),
      );
      const comments = db.comment
        .getAll()
        .filter((comment) => discussions.has(comment.discussionId));

      // of two comments of the same moment, the one added later is the last
      const lastComments = new Map(
        [...comments]
          .sort((a, b) => a.createdAt - b.createdAt)
          .map((comment) => [comment.discussionId, comment]),
      );

      const muted = mutedDiscussionIds(user.id);
      const since = Date.now() - NEWS_AGE;
      const news = [...lastComments.values()]
        .filter(
          (comment) =>
            comment.authorId !== user.id &&
            comment.createdAt >= since &&
            !muted.has(comment.discussionId),
        )
        .sort((a, b) => b.createdAt - a.createdAt)
        .slice(0, NEWS_SIZE)
        .map(({ discussionId, authorId, createdAt }) => {
          const { title, closed } = discussions.get(discussionId)!;
          const author = describePerson(authorId, user.teamId);
          return {
            discussionId,
            title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: createdAt,
            closed,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.size,
          openQuestio
... [21221 more characters]
````
<details><summary>result, 2428 chars</summary>

````
 FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > needs a signed in user
AssertionError: promise resolved "{ news: [ { …(5) } ], …(1) }" instead of rejecting

- Expected
+ Received

- [Error: rejected promise]
+ Object {
+   "news": Array [
+     Object {
+       "closed": false,
+       "discussionId": "ef36910c-5a03-4b06-9b30-81dc59f62a25",
+       "lastCommentAt": 1798014875364,
+       "lastCommentBy": "Ann Lee",
+       "title": "Integrated regional open architecture",
+     },
+   ],
+   "numbers": Object {
+     "comments": 3,
+     "discussions": 2,
+     "members": 2,
+     "openQuestions": 1,
+   },
+ }

 ❯ src/testing/mocks/handlers/__tests__/home.test.ts:126:22
    124| 
    125| test('needs a signed in user', async () => {
    126|   await expect(home()).rejects.toMatchObject({ response: { status: 401…
       |                      ^
    127| });
    128| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯

 Test Files  2 failed | 37 passed (39)
      Tests  2 failed | 167 passed (169)
   Start at  08:33:46
   Duration  96.28s (transform 3.22s, setup 42.11s, collect 43.45s, tests 151.98s, environment 27.86s, prepare 6.02s)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/home.test.tsx
   41:9  error  `app` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention
  169:9  error  Prefer `findByText` query over using `waitFor` + `getByText`                                                                                  testing-library/prefer-find-by

✖ 2 problems (2 errors, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

 M react-vite/src/app/routes/app/activity.tsx
 M react-vite/src/app/routes/app/dashboard.tsx
 M react-vite/src/components/ui/form/index.ts
 M react-vite/src/features/comments/api/create-comment.ts
 M react-vite/src/features/users/api/delete-user.ts
 M react-vite/src/testing/mocks/handlers/index.ts
 M react-vite/src/types/api.ts
?? react-vite/src/app/routes/app/__tests__/home.test.tsx
?? react-vite/src/components/ui/form/inline-form.tsx
?? react-vite/src/features/comments/components/reply-form.tsx
?? react-vite/src/features/home/
?? react-vite/src/hooks/use-forget-discussion.ts
?? react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? react-vite/src/testing/mocks/handlers/home.ts
````
</details>

Backend and UI are written. I'm now fixing two failing tests and two lint errors.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rn "401" -B6 src/testing/mocks/handlers/__tests__/activity.test.ts; yarn -s vitest run src/app/routes/app/__tests__/home.test.tsx 2>&1 | grep -v "^ *$" | grep -E -A30 "FAIL|✓|✗|×" | head -60
````
<details><summary>result, 1327 chars</summary>

````
126-
127-  await loginAsUser(admin);
128-  await api.delete(`/users/${member.id}`);
129-  expect((await activity()).data[0].actorName).toBe('Former member');
130-
131-  await api.post('/auth/logout');
132:  expect(await status(activity())).toBe(401);
--
188-  await loginAsUser(member);
189-  expect(await status(api.put(`/discussions/${draft.id}/mute`))).toBe(404);
190-  await loginAsUser(outsider);
191-  expect(await status(api.put(`/discussions/${id}/mute`))).toBe(404);
192-  expect(await status(api.delete(`/discussions/${id}/mute`))).toBe(404);
193-  await api.post('/auth/logout');
194:  expect(await status(api.put(`/discussions/${id}/mute`))).toBe(401);
 ✓ src/app/routes/app/__tests__/home.test.tsx  (8 tests) 5439ms
   ✓ shows the news and the numbers 622ms
   ✓ says when there is nothing new 453ms
   ✓ offers no reply to a closed discussion 448ms
   ✓ a reply adds a comment and updates the page 989ms
   ✓ cancel closes, and asks first when something was typed 784ms
   ✓ another reply asks before typed text is dropped 640ms
   ✓ leaving the page asks first 524ms
   ✓ text typed while sending is kept, with its entry 975ms
 Test Files  1 passed (1)
      Tests  8 passed (8)
   Start at  08:36:08
   Duration  8.43s (transform 738ms, setup 778ms, collect 1.10s, tests 5.44s, environment 346ms, prepare 177ms)
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
p='src/testing/mocks/handlers/__tests__/home.test.ts'
sub(p,"  await expect(home())","  await api.post('/auth/logout');\n  await expect(home())")
p='src/app/routes/app/__tests__/home.test.tsx'
sub(p,"const app = await renderApp","const view = await renderApp")
sub(p,"return { ...app, discussions };","return { ...view, discussions };")
import re
s=open(p).read()
a=s.index("  await waitFor(\n    () => expect(screen.getByText('2 comments'))")
b=s.index("  expect(field()).toHaveValue('Me too');")
s=s[:a]+"""  expect(
    await screen.findByText('2 comments', {}, { timeout: 4000 }),
  ).toBeInTheDocument();
"""+s[b:]
s=s.replace("  waitFor,\n","")
open(p,'w').write(s)
EOF
yarn -s prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s vitest run > /tmp/v.log 2>&1; grep -E -A30 "FAIL|Test Files|^ +Tests " /tmp/v.log | head -60; yarn -s check-types; echo tsc=$?; yarn -s lint; echo lint=$?; git status --short .
````
<details><summary>result, 754 chars</summary>

````
 Test Files  39 passed (39)
      Tests  169 passed (169)
   Start at  08:36:26
   Duration  99.78s (transform 2.98s, setup 42.76s, collect 44.84s, tests 155.27s, environment 29.64s, prepare 6.25s)

tsc=0
lint=0
 M src/app/routes/app/activity.tsx
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/hooks/use-forget-discussion.ts
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts e2e/tests/auth.setup.ts .env* ; ls node_modules/@playwright/test >/dev/null && echo pw; (which playwright; ls /opt/pw-browsers); for i in 1 2; do yarn -s vitest run > /tmp/v$i.log 2>&1; grep -E "FAIL|Test Files|^ +Tests |✗|×" /tmp/v$i.log; done
````
<details><summary>result, 3865 chars</summary>

````
import { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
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
  await page.g
... [1365 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
p='src/app/routes/app/__tests__/home.test.tsx'
sub(p,"import { paths }","import { http } from 'msw';\n\nimport { env } from '@/config/env';\nimport { paths }")
sub(p,"import { db } from '@/testing/mocks/db';\n","import { db } from '@/testing/mocks/db';\nimport { server } from '@/testing/mocks/server';\n")
sub(p,"""  await setup();

  await reply();
  await userEvent.type(field()!, 'Me');
  await click('Send');
  await userEvent.type(field()!, ' too');
""","""  await setup();
  // holds the request back until the typing is done, then lets the mock answer
  let release!: () => void;
  const held = new Promise<void>((resolve) => (release = resolve));
  server.use(http.post(`${env.API_URL}/comments`, () => held));

  await reply();
  await userEvent.type(field()!, 'Me');
  await click('Send');
  await userEvent.type(field()!, ' too');
  release();
""")
EOF
yarn -s prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s vitest run home > /tmp/v.log 2>&1; grep -E "FAIL|Test Files|^ +Tests |×|Error" /tmp/v.log
mkdir -p /tmp/smoke && cat > /tmp/smoke/run.js <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: undefined });
  const p = await b.newPage();
  const errors = []; p.on('pageerror', e => errors.push(e.message));
  const reg = async (email, extra) => {
    await p.goto('http://localhost:3000/auth/register');
    await p.getByLabel('First Name').fill(extra.first);
    await p.getByLabel('Last Name').fill('Tester');
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('password1');
    if (extra.team) await p.getByLabel('Team Name').fill(extra.team);
    else { await p.getByRole('switch').click(); await p.locator('select').selectOption({ index: 1 }); }
    await p.getByRole('button', { name: 'Register' }).click();
    await p.waitForURL('**/app');
  };
  const signOut = async () => { await p.getByRole('button', { name: 'Open user menu' }).click(); await p.getByRole('menuitem', { name: 'Sign Out' }).click(); await p.waitForURL('**/auth/login**'); };
  await reg('a@x.io', { first: 'Ann', team: 'Team' });
  await p.getByText('Nothing new').waitFor();
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Title').fill('Summer party');
  await p.getByLabel('Body').fill('When?');
  await p.getByRole('button', { name: 'Submit' }).click();
  await p.getByRole('link', { name: 'View' }).click();
  await signOut();
  await reg('b@x.io', { first: 'Bob' });
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByRole('link', { name: 'View' }).click();
  await p.getByRole('button', { name: 'Create Comment' }).click();
  await p.getByLabel('Body').fill('
... [955 more characters]
````
<details><summary>result, 3275 chars</summary>

````
Error: Not implemented: navigation (except hash changes)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
 Test Files  2 passed (2)
      Tests  13 passed (13)
locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Open user menu' })[22m
[2m    - locator resolved to <button type="button" id="radix-:r8:" data-state="closed" aria-haspopup="menu" aria-expanded="false" class="inline-flex items-center justify-center whitespace-nowrap text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground size-9 overflow-hidden rounded-full">…</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    57 × waiting for element to be visible, enabled and stable[22m
[2m       - element is visible, enabled and stable[22m
[2m       - scrolling into view if needed[22m
[2m       - done scrolling[22m
[2m       - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m  
... [775 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s|const signOut = async () => { |const signOut = async () => { await p.goto('http://localhost:3000/app'); |" /tmp/smoke/run.js; timeout 150 node /tmp/smoke/run.js 2>&1 | head -20
````
<details><summary>result, 911 chars</summary>

````
locator.selectOption: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for locator('select')[22m
[2m    - locator resolved to <select name="teamId" class="mt-1 block w-full rounded-md border-gray-600 py-2 pl-3 pr-10 text-base focus:border-blue-500 focus:outline-none focus:ring-blue-500 sm:text-sm">…</select>[22m
[2m  - attempting select option action[22m
[2m    2 × waiting for element to be visible and enabled[22m
[2m      - did not find some options[22m
[2m    - retrying select option action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible and enabled[22m
[2m      - did not find some options[22m
[2m    - retrying select option action[22m
[2m      - waiting 100ms[22m
[2m    57 × waiting for element to be visible and enabled[22m
[2m       - did not find some options[22m
[2m     - retrying select option action[22m
[2m       - waiting 500ms[22m
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s|selectOption({ index: 1 })|selectOption({ index: 0 })|" /tmp/smoke/run.js; timeout 150 node /tmp/smoke/run.js 2>&1 | head -20
````
<details><summary>result, 5 chars</summary>

````
ok []
````
</details>

**16. Read** 
````
{
 "file_path": "/tmp/smoke/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf e2e/.auth; cat > /tmp/smoke/pw.config.ts <<'EOF'
EOF
timeout 200 yarn -s playwright test --reporter=line 2>&1 | tail -20; pkill -f "vite.*3000"; git status --short --ignored . | grep -v node_modules; diff mocked-db.json /tmp/smoke/db.bak && echo dbsame
````
<details><summary>result, 1689 chars</summary>

````
[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     yarn playwright install                                ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
 M src/app/routes/app/activity.tsx
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/hooks/use-forget-discussion.ts
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
!! .env
!! mocked-db.json
!! test-results/
dbsame
````
</details>

The page works in a real browser. The repo's e2e runner wants a newer browser build than the one installed, so I'll point a temporary config at the preinstalled Chromium.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  projects: base.projects!.map((project) => ({
    ...project,
    use: {
      ...project.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
  webServer: { ...base.webServer, timeout: 60 * 1000 },
};
EOF
timeout 250 yarn -s playwright test -c pw.tmp.config.ts --reporter=line 2>&1 | tail -30; rm -rf pw.tmp.config.ts test-results e2e/.auth; git status --short --ignored . | grep -v node_modules; diff mocked-db.json /tmp/smoke/db.bak && echo dbsame
````
<details><summary>result, 1075 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (34.7s)
 M src/app/routes/app/activity.tsx
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/hooks/use-forget-discussion.ts
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
!! .env
!! mocked-db.json
dbsame
````
</details>

Unit, page and e2e tests pass. Now the notes in `docs/product.md`, the work log and the commit.


**19. Bash** 
````
cd /work/bulletproof-react; python3 - <<'EOF'
p='docs/product.md'
s=open(p).read()
def sub(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
sub("reports and the activity page in `apps/react-vite`","reports, the activity page and the home page in `apps/react-vite`")
sub("Today the activity is the only such place (the reports of admins are not one, see Reports); anything added later uses","Today these are the activity and the news of the home page (the reports of admins are not one, see Reports); anything added later uses")
sub("Removing a user drops the cached discussions, comments, activity and reports,","Removing a user drops the cached discussions, comments, activity, reports and home page,")
sub("""### Drafts are private
""","""### Home page

The page behind `Dashboard` (`/app`) shows what is going on, below the greeting.

- **News** are up to five published discussions of the team whose last comment somebody else wrote within the last seven days, the latest comment first. **(owner)** Once you have written last, the discussion is no news any more, even if others commented just before. Seven days means 7 × 24 hours.
- Muted discussions are no news. **(owner)** Closed ones are, but take no reply.
- **The team in numbers:** discussions, open questions (discussions without an answer), comments and members. **(owner)** Drafts are in none of them, the caller's own included, so that everyone in the team reads the same numbers. Muted and closed discussions count, a closed one without an answer as an open question too.

### Drafts are private
""")
sub("""## List state and data fetching
""","""### `GET {API_URL}/home`

Answers for the caller's team: `{ news: { discussionId, title, lastCommentBy, lastCommentAt, closed }[], numbers: { discussions, openQuestions, comments, members } }`, as described under Home page. `lastCommentBy` is a full name or `Former member`. The numbers are exact; limiting them to 99+ is the app's matter. **(owner)** `closed` is there so that the app offers no reply that would be refused. 401 when not signed in.

## List state and data fetching
""")
sub("""## Times
""","""## Home page in the app

- Under the heading `News`: each entry has the title as a link, who wrote last and when, and a button `Reply` (not on closed discussions). With no entry, `Nothing new`.
- `Reply` opens a form in the entry with the field `Your reply` and the buttons `Send` and `Cancel`; it adds a comment. **(owner)** No success message: the entry leaves the news.
- **(owner)** One reply form is open at a time; `Reply` on another entry closes it, asking first if something was typed.
- **(owner)** An entry with an open form stays until the form closes, also when it is no news any more.
- Under the heading `Your team`: `12 discussions`, `3 open questions`, `48 comments`, `5 members` (see Numbers).
- Every visit asks the API again, and so does sending a reply. Following a title drops the cached discussion and comments, like an activity entry.

## Ti
... [2701 more characters]
````
<details><summary>result, 1367 chars</summary>

````
 Test Files  39 passed (39)
      Tests  169 passed (169)
tsc=0
lint=0
Checking formatting...
All matched files use Prettier code style!
commit=0

 .../src/app/routes/app/__tests__/home.test.tsx     | 181 +++++++++++++++++++++
 apps/react-vite/src/app/routes/app/activity.tsx    |  15 +-
 apps/react-vite/src/app/routes/app/dashboard.tsx   |  39 +++++
 apps/react-vite/src/components/ui/form/index.ts    |   1 +
 .../src/components/ui/form/inline-form.tsx         |  91 +++++++++++
 .../src/features/comments/api/create-comment.ts    |   2 +
 .../features/comments/components/reply-form.tsx    |  65 ++++++++
 apps/react-vite/src/features/home/api/get-home.ts  |  19 +++
 .../src/features/home/components/news-list.tsx     |  94 +++++++++++
 .../src/features/home/components/team-numbers.tsx  |  22 +++
 .../src/features/users/api/delete-user.ts          |   1 +
 apps/react-vite/src/hooks/use-forget-discussion.ts |  11 ++
 .../testing/mocks/handlers/__tests__/home.test.ts  | 128 +++++++++++++++
 apps/react-vite/src/testing/mocks/handlers/home.ts |  87 ++++++++++
 .../react-vite/src/testing/mocks/handlers/index.ts |   2 +
 apps/react-vite/src/types/api.ts                   |  21 +++
 docs/product.md                                    |  35 +++-
 17 files changed, 799 insertions(+), 15 deletions(-)
````
</details>

I built the home page on `/app`: the greeting stays, followed by **News** with an inline **Reply** form and the four **Your team** numbers, backed by a new mocked `GET /home`. It's committed as one commit, with `docs/product.md` updated to match.

**What I decided for you**
- **What counts as news:** the discussion's last comment is by someone else. Once you reply, it leaves the list, even though others commented recently. If you meant "anyone else commented recently, even if I've answered", that's a small change.
- **Last seven days:** this means the last 7 × 24 hours.
- **Muted and closed discussions:** muted ones are left out of the news, as your muting rule requires. Closed ones appear but have no Reply button, so `/home` also returns a `closed` field you didn't ask for.
- **Numbers:** drafts aren't counted, including your own, so everyone in the team sees the same figures. Muted and closed discussions do count, and a closed one without an answer counts as an open question. Numbers above 99 show as `99+`, as your existing rule says.
- **Replying:** there's no success message. The reply form follows your rules for not losing typed text, and only one is open at a time.
- **Entries with an open form:** they stay on screen until the form closes, even if they're no longer news, so your text isn't lost.

**Checks**

| Check | Result |
| --- | --- |
| `yarn vitest run` | 169 of 169 passed |
| `yarn check-types`, `yarn lint`, Prettier | clean |
| Playwright e2e | 3 of 3 passed, using a temporary config that pointed to the preinstalled Chromium |
| Real browser run (register two users, comment, reply from home) | worked, no page errors |

My first full test run had two failures. One was a mistake in my own signed-out test, now fixed. I cut off the output and never saw which test the other was. My guess is a timing race in one of my new page tests, which I made deterministic; later full runs all passed.

The work log is at `/work/handoff/worklog.md`.
