# 2 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16068 chars</summary>

````
On branch main
nothing to commit, working tree clean
338d58f Add answers to discussions and confidential comment reports
fe69d6c Add team activity page, muting and Today/Yesterday times
4761cb8 Add closed discussions, confirm publishing, comment counts, former members
1d16890 Add private discussion drafts and ask before discarding form input
37e556b Initial commit
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
.claude/skills:
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

specgraph:
graph.json
nodes
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them i
... [13568 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 16915 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity and muting
    ACTIVITY-API [behavior]: The mocked API records what is done and lists it
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    API-MUTE [api_contract]: Mute and unmute endpoints; muted
    MUTE-API [behavior]: The mocked API mutes per person
    MUTE-UI [behavior]: Mute and Unmute on the page of a discussion
  ANSWERS [feature]: Answers
    ANSWER-API [behavior]: The mocked API keeps one answer per discussion
    ANSWER-UI [behavior]: Mark the answer at the comment; the list says Answered
    API-ANSWER [api_contract]: Answer endpoints; isAnswer and answered
  CLOSED [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and protects closed discussions
    CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    COUNT-LIST [behavior]: Each row of the list shows its number of comments
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Draft requests and answers
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts private and publishes them
    DRAFT-SESSION [behavior]: Nothing cached outlives the session
    DRAFT-UI [behavior]: Save as draft, see the draft, publi
... [14415 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e vite.config.ts playwright.config.ts .env.example; 
````
<details><summary>result, 12483 chars</summary>

````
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
    "@testing-library/user-event": "^14.5.2",
    "@types/cors": "^2.8.17",
    "@types/dompurify": "^3.0.5",
    "@types/js-cookie": "^3.0.6",
    "@types/marked": "^6.0.0",
    "@types/node": "^20.12.7",
    "@types/react": "^18.3.1",
    "@types/react-dom":
... [9983 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context MUTE-API ACTIVITY-UI COUNT-LIST DRAFT-SESSION CLOSE-UI ANSWER-API FORMS-DRAWER
````
<details><summary>result, 20105 chars</summary>

````
# MUTE-API [behavior]: The mocked API mutes per person

The mocked API keeps who has muted what and serves the endpoints and the muted field of API-MUTE.
- Muting is possible on closed discussions too and on the own draft.
- Deleting a discussion also removes who had muted it.

Rules: the shared ones
In: ACTIVITY
Implements: API-MUTE

# ACTIVITY-UI [behavior]: The Activity page

'Activity' is in the navigation for everyone and opens /app/activity, which lists the activity newest first, 20 per page, the page in the address (?page=). Each entry says who did what in which discussion and when, such as 'Ann Lee commented on Summer party', the discussion title being a link to the discussion.
- The wording after the name is: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer on, unmarked the answer on, reported a comment on, removed a report on.
- The page is fetched anew each time it is opened; nothing kept from an earlier visit is shown.
- With nothing to show it reads 'No Entries Found'; an address past the last page leads to the last page.

Rules: the shared ones
In: ACTIVITY
Implements: API-ACTIVITY

# COUNT-LIST [behavior]: Each row of the list shows its number of comments

Each row of the discussion list shows how many comments the discussion has, as POL-COUNTS says. Each entry of GET /discussions carries the exact number as `commentCount`.
- The number is current after a comment is added or deleted in the app.

Rules: the shared ones
In: DISC
Depends on: DISC-API-LIST

# DRAFT-SESSION [behavior]: Nothing cached outlives the session

After signing out, signing in or registering, nothing the app had fetched for whoever was signed in before is shown.

Rules: the shared ones
In: DRAFT

# CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed

The page of a published discussion has for admins a button "Close discussion", or "Reopen discussion" when it is closed. In the list the title cell of a closed discussion has a separate element with the text "Closed".
- Decided for the owner: the page of a closed discussion shows "Closed" to everyone. A draft has no close button.
- When the API refuses a change because the discussion was closed meanwhile, the page catches up; a form that is open stays open with what was typed (POL-DISCARD).

Rules: the shared ones
In: CLOSED
Depends on: CLOSE-API

# ANSWER-API [behavior]: The mocked API keeps one answer per discussion

The mocked API marks and
... [17605 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/router.tsx features/comments/components/create-comment.tsx features/comments/components/comments.tsx features/comments/api/create-comment.ts features/comments/api/delete-comment.ts
````
<details><summary>result, 8988 chars</summary>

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
      path: paths.auth.register.path,
      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
    },
    {
      path: paths.auth.login.path,
      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
    },
    {
      path: paths.app.root.path,
      element: (
        <ProtectedRoute>
          <AppRoot />
        </ProtectedRoute>
      ),
      ErrorBoundary: AppRootErrorBoundary,
      children: [
        {
          path: paths.app.discussions.path,
          lazy: () =>
            import('
... [6488 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/{index,comments,activity,discussions,teams,users}.ts testing/mocks/utils.ts
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/68d8b668-c244-4364-b920-55be78da7a67/tool-results/br4iygkrh.txt

Preview (first 2KB):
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
    pinned: Boolean,
    draft: Boolean,
    closed: Boolean,
    createdAt: Date.now,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    // set on entries about reports: the reporter, who sees them besides admins
    privateTo: String,
    createdAt: Date.now,
  },
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,discard-guard,form-drawer,textarea,field-wrapper}.tsx components/ui/form/form-drawer-context.ts components/ui/link/link.tsx utils/format.ts lib/{react-query,auth,api-client}.ts* config/paths.ts
````
<details><summary>result, 20888 chars</summary>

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

import { FormDrawerContext } from './form-drawer-context';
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
  const { error, formItemId } = useFormField
... [18388 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts testing/mocks/handlers/__tests__/{call-api,activity-setup}.ts; cat app/routes/app/__tests__/activity.test.tsx; cat testing/__tests__/success-messages.test.ts; cat features/discussions/api/{create,delete,publish,close,mute,update}-discussion.ts features/comments/api/set-answer.ts features/users/api/{delete-user,update-profile}.ts
````
<details><summary>result, 23666 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import {
  render as rtlRender,
  screen,
  waitForElementToBeRemoved,
} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Cookies from 'js-cookie';
import { useState } from 'react';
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
  {
    user,
    url = '/',
    path = '/',
    // a route loader factory, such as the `clientLoader` of a route module
    clientLoader,
    routes = [],
    ...renderOptions
  }: Record<string, any> = {},
) => {
  // if you want to render the app unauthenticated then pass "null" as the user
  const initializedUser = await initializeUser(user);

  let router!: ReturnType<typeof createMemoryRouter>;

  // the loader needs the query client of the app, so the router is created inside
  const Router = () => {
    const queryClient = useQueryClient();
    const [memoryRouter] = useState(() =>
      createMemoryRouter(
        [
          {
            path: path,
            element: ui,
            loader: clientLoader?.(queryClient),
          },
          ...routes,
        ],
        {
          initialEntries: url ? ['/
... [21166 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; sed -n 60,300p db.ts; cat handlers/{index,activity,comments}.ts utils.ts
````
<details><summary>result, 17176 chars</summary>

````
    discussionId: String,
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
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { networkDelay } from '../utils';

import { activityHandlers } from './activity';
import { authHandlers } from './auth';
import { commentsHandlers } from './comments';
import { discussionsHandlers } from './discussions';
import { reportsHandlers } from './reports';
import { teamsHandlers } from './teams';
import { usersHandlers } from './users';

export const handlers = [
  ...activityHandlers,
  ...authHandlers,
  ...commentsHandlers,
  ...discussionsHandlers,
  ...reportsHandlers,
  ...teamsHandlers,
  ...usersHandlers,
  http.get(`${env.API_URL}/healthcheck`, async () => {
    await networkDelay();
   
... [14676 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers; cat discussions.ts teams.ts users.ts reports.ts
````
<details><summary>result, 21733 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  namedPerson,
  withoutAuthorId,
  CLOSED_MESSAGE,
  networkDelay,
  canSeeDiscussion,
  findVisibleDiscussion,
  recordActivity,
  isMuted,
  isAnswered,
  deleteReportsOf,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
};

const PAGE_SIZE = 10;
const MAX_PINNED = 3;

type ListedDiscussion = {
  title: string;
  createdAt: number;
  pinned: boolean;
};

const newestFirst = (a: ListedDiscussion, b: ListedDiscussion) =>
  b.createdAt - a.createdAt;

const compareBySort = (sort: string | null) => {
  if (sort === 'oldest') {
    return (a: ListedDiscussion, b: ListedDiscussion) =>
      a.createdAt - b.createdAt;
  }
  if (sort === 'title') {
    return (a: ListedDiscussion, b: ListedDiscussion) =>
      a.title.localeCompare(b.title, undefined, { sensitivity: 'accent' }) ||
      newestFirst(a, b);
  }
  return newestFirst;
};

export const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const byId = (discussionId: string) => ({ id: { equals: discussionId } });

// every answer with a discussion says whether it has an answer, and whether
// the caller has muted it
const forCaller = <T extends { id: string }>(
  user: { id?: string } | null | undefined,
  discussion: T,
) => ({
  ...withoutAuthorId(discussion),
  muted: isMuted(user?.id, discussion.id),
  answered: isAnswered(discussion.id),
});

const answer = (
  user: { id?: string } | null | undefined,
  discussion: { id: string } | null,
) => HttpResponse.json(discussion && forCaller(user, discussion));

const setPinned = async (
  cookies: Record<string, string>,
  discussionId: string,
  pinned: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const 
... [19233 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{comments-list,delete-comment,mark-answer}.tsx features/comments/api/{get-comments,report-comment}.ts features/discussions/components/discussion-view.tsx app/routes/app/{activity,discussions/discussion}.tsx features/activity/api/get-activity.ts features/activity/components/activity-list.tsx types/api.ts features/users/components/users-list.tsx
````
<details><summary>result, 20694 chars</summary>

````
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';
import { MarkAnswer } from './mark-answer';
import { ReportComment } from './report-comment';

type CommentsListProps = {
  discussionId: string;
  closed: boolean;
  canMarkAnswer: boolean;
  onChange: () => void;
};

export const CommentsList = ({
  discussionId,
  closed,
  canMarkAnswer,
  onChange,
}: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const comments = commentsQuery.data?.pages.flatMap((page) => page.data);

  if (!comments?.length)
    return (
      <div
        role="list"
        aria-label="comments"
        className="flex h-40 flex-col items-center justify-center bg-white text-gray-500"
      >
        <ArchiveX className="size-10" />
        <h4>No Comments Found</h4>
      </div>
    );

  return (
    <>
      <ul aria-label="comments" className="flex flex-col space-y-3">
        {comments.map((comment, index) => (
          <li
            aria-label={`comment-${comment.body}-${index}`}
            key={comment.id || index}
            className="w-full bg-white p-4 shadow-sm"
          >
            <div className="flex flex-wrap items-start justify-between gap-2">
              <div>
                {comment.isAnswer && (
                  <span className="mr-2 rounded-md border border-green-600 px-2 py-0.5 text-xs font-medium text-green-700">
                    Answer
                  </span>
                )}
                <Authorization
                  policyCheck={POLICIES['comment:delete'](
                    user.data as User,
                    comment,
                  )}
                >
                  <span className="text-xs font-semibold">
                    {formatDate(comment.createdAt)}
                  </span>
                  {comment.author && (
                    <span class
... [18194 more characters]
````
</details>

The graph's shared rules change what this page has to do (muted discussions, closed ones, drafts, former members, discard prompts, no success messages). I'll write the spec first.


**12. Bash** 
````
cd /work/bulletproof-react && 
ursus new feature HOME --parent APP --title "Home page" --text "The page behind Dashboard (/app) shows what is going on in the team." &&
ursus new api_contract API-HOME --parent HOME --title "GET /home" --text "GET {API_URL}/home answers a signed-in member 200 with { data: { news, numbers } } about their team; 401 when not signed in.
news holds at most 5 entries, one per discussion in which somebody other than the caller has commented within the last 7 days (7 times 24 hours), by the time of the latest such comment, newest first. An entry is exactly discussionId, title, lastCommentBy, lastCommentAt and closed: the current title, first and last name of who wrote the latest comment of somebody else ('Former member' once they have left), its time, and whether the discussion is closed. The caller's own comments neither add a discussion, move it, nor show in its entry. Drafts, discussions the caller has muted and other teams' discussions are left out before the 5 are chosen.
numbers is discussions, openQuestions, comments and members, exact. discussions are the team's published discussions, muted and closed ones included; drafts count for nobody, their author included. openQuestions are those of these discussions that have no answer. comments are the comments in these discussions, whoever wrote them. members are the people in the team now." \
  --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts" --assert "401 when not signed in" --assert "the entry has exactly these fields" --assert "at most 5, newest first, within 7 days" --assert "own comments neither add, move nor show" --assert "Former member" --assert "drafts, muted and other teams are left out before the 5 are chosen" --assert "muting concerns the caller only" --assert "the four numbers, without drafts and other teams" &&
ursus new behavior HOME-API --parent HOME --title "The mocked API serves the home page" --text "The mocked API answers GET /home as API-HOME says, from what is stored at the time of the request." --link implements:API-HOME \
  --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts" --assert "answers as API-HOME says" &&
ursus new behavior HOME-UI --parent HOME --title "The home page shows news and the team in numbers" --text "Below the greeting, the page behind Dashboard shows two parts. Under 'News' the entries of GET /home, each with the title as a link to the discussion, the name of who wrote last and when; with no entry it reads 'Nothing new'. Under 'Your team' the four numbers as '12 discussions', '3 open questions', '48 comments' and '5 members'." --link implements:API-HOME \
  --constraint "The page is fetched anew each time it is opened; nothing kept from an earlier visit is shown." \
  --verification "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home.test.tsx" --assert "title links, names and times in the order of th
... [1603 more characters]
````
<details><summary>result, 2042 chars</summary>

````
created nodes/features/HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
ok: 0 error(s), 0 warning(s)
# Nodes

HOME [feature]: Home page (in APP)
API-HOME [api_contract]: GET /home (in HOME)
HOME-API [behavior]: The mocked API serves the home page (in HOME, implements API-HOME)
HOME-UI [behavior]: The home page shows news and the team in numbers (in HOME, implements API-HOME)
HOME-REPLY [behavior]: Reply to a discussion from the news (in HOME, depends_on HOME-UI)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: A draft is known to its author only (binds all of them)
- POL-DISCARD [policy]: Closing a changed form asks first (binds all of them)
- POL-QUIET [policy]: New actions report no success message (binds all of them)
- POL-CLOSED [policy]: A closed discussion does not change (binds all of them)
- POL-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-COUNTS [policy]: Numbers of things stop at 99+ (binds all of them)
- POL-FORMER [policy]: People who left are named Former member (binds all of them)
- POL-ACTIVITY [policy]: Whatever is done in a discussion shows up in the activity (binds all of them)
- POL-MUTE [policy]: A muted discussion does not make itself heard (binds all of them)
- POL-TIMES [policy]: Times read Today, Yesterday or a date (binds all of them)
- POL-REPORT-PRIVATE [policy]: A report is confidential (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
- DOM-DISC-PIN [domain]: Pinned discussion
- API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
- API-DISC-PIN [api_contract]: Pin and unpin endpoints
- DEC-DISC-URL [decision]: The address holds the list state
````
</details>

**13. Bash** 
````
ursus edit API-HOME --replace "answers a signed-in member 200 with { data: { news, numbers } } about their team" "answers a signed-in member 200 with { news, numbers } about their team" && cd apps/react-vite/src && mkdir -p features/home/{api,components} &&
cat >> types/api.ts <<'EOF'

export type NewsEntry = {
  discussionId: string;
  title: string;
  // who of the others wrote the latest comment, and when
  lastCommentBy: string;
  lastCommentAt: number;
  closed: boolean;
};

export type Home = {
  news: NewsEntry[];
  numbers: {
    discussions: number;
    openQuestions: number;
    comments: number;
    members: number;
  };
};
EOF
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  canSeeDiscussion,
  isAnswered,
  isMuted,
  namedPerson,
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
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // drafts are not the team's yet, not even for their author
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user?.teamId } } })
        .filter((d) => !d.draft && canSeeDiscussion(user, d));
      const byId = new Map(discussions.map((d) => [d.id, d]));
      const comments = db.comment
        .getAll()
        .filter((comment) => byId.has(comment.discussionId));

      const since = Date.now() - NEWS_AGE;
      const latest = new Set<string>();
      const news = comments
        .filter(
          (comment) =>
            comment.authorId !== user?.id &&
            comment.createdAt >= since &&
            !isMuted(user?.id, comment.discussionId),
        )
        // stored oldest first: of two at the same moment the later one leads
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        // the first comment of each discussion is its latest
        .filter(({ discussionId }) => {
          if (latest.has(discussionId)) return false;
          latest.add(discussionId);
          return true;
        })
        .slice(0, NEWS_SIZE)
        .map((comment) => {
          const discussion = byId.get(comment.discussionId)!;
          const author = namedPerson(comment.authorId, user?.teamId) as {
            firstName: string;
            lastName: string;
          };
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: comment.createdAt,
            closed: discussion.closed,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.leng
... [11114 more characters]
````
<details><summary>result, 191 chars</summary>

````
edited
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
````
</details>

Simplifying how the list remembers an open entry, then writing the tests.


**14. Bash** 
````
python3 - <<'EOF'
p='features/home/components/news-list.tsx'
s=open(p).read()
a=s.index("  // the entry being replied to")
b=s.index("  return (\n    <>")
s=s[:a]+"""  // entries replied to, as they were when Reply was chosen
  const [chosen, setChosen] = React.useState<Record<string, NewsEntry>>({});

  // an open form stays, also when its discussion is no news any more
  const open = form.openKey ? chosen[form.openKey] : undefined;
  const dropped =
    open && !news.some((entry) => entry.discussionId === open.discussionId);
  const entries = dropped ? [...news, open] : news;

"""+s[b:]
s=s.replace("setWanted(entry);","setChosen((all) => ({\n                        ...all,\n                        [entry.discussionId]: entry,\n                      }));")
open(p,'w').write(s)
EOF
mkdir -p /tmp/x
cat > testing/mocks/handlers/__tests__/home.test.ts <<'EOF'
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { call } from './call-api';

const DAY = 24 * 60 * 60 * 1000;
const ago = (ms: number) => Date.now() - ms;

const setup = async () => {
  const me = await createUser({ role: 'USER' });
  const bo = await createUser({
    teamId: me.teamId,
    firstName: 'Bo',
    lastName: 'Ray',
  });
  const cy = await createUser({
    teamId: me.teamId,
    firstName: 'Cy',
    lastName: 'Fox',
  });
  const outsider = await createUser();
  const discussion = async (title: string, more: object = {}) =>
    (
      await createDiscussion({
        teamId: me.teamId,
        authorId: me.id,
        title,
        createdAt: ago(30 * DAY),
        ...more,
      })
    ).id;
  const comment = (
    discussionId: string,
    authorId: string,
    createdAt: number,
    more: object = {},
  ) =>
    db.comment.create({
      discussionId,
      authorId,
      body: 'x',
      createdAt,
      ...more,
    });
  await loginAsUser(me);
  return { me, bo, cy, outsider, discussion, comment };
};

const home = async () => (await call('GET', '/home')).body;
const titles = async () =>
  (await home()).news.map((entry: { title: string }) => entry.title);

test('401 when not signed in', async () => {
  expect((await call('GET', '/home')).status).toBe(401);
});

test('an entry says who of the others wrote last, and when', async () => {
  const { me, bo, cy, discussion, comment } = await setup();
  const id = await discussion('Party', { closed: true });
  const at = ago(60_000);
  comment(id, bo.id, ago(DAY));
  comment(id, cy.id, at);
  comment(id, me.id, ago(1000));

  expect((await home()).news).toEqual([
    {
      discussionId: id,
      title: 'Party',
      lastCommentBy: 'Cy Fox',
      lastCommentAt: at,
      closed: true,
    },
  ]);
});

test('the five commented most recently; my comments do not count', async () => {
  const { me, bo, discussion, comment } = await setup();
  for (let i = 1; i <= 6; i++) {
    comment(await discussion(`d${i}`), bo.id, ago(i * 60_000));
  }
... [12471 more characters]
````
<details><summary>result, 3543 chars</summary>

````
 ✓ src/testing/mocks/handlers/__tests__/home.test.ts  (7 tests) 1477ms
stderr | src/app/routes/app/__tests__/home-reply.test.tsx > an unchanged form closes at once
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper

stderr | src/app/routes/app/__tests__/home-reply.test.tsx > leaving the page asks when something was typed
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js
... [1043 more characters]
````
</details>

All 20 pass. Next I'll break each stated property in the source and check that a test notices.


**15. Bash** 
````
cat > /tmp/x/mutate.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'
U='src/components/ui/form/use-inline-form.tsx'; R='src/features/comments/components/reply-form.tsx'
D='src/app/routes/app/dashboard.tsx'; G='src/features/home/api/get-home.ts'; T='src/features/home/components/team-numbers.tsx'
M=[
(H,"if (error) {","if (error && 0) {"),
(H,"NEWS_SIZE = 5","NEWS_SIZE = 6"),
(H,"7 * 24","8 * 24"),
(H,"7 * 24","6 * 24"),
(H,"comment.authorId !== user?.id &&",""),
(H,"b.createdAt - a.createdAt","a.createdAt - b.createdAt"),
(H,"!isMuted(user?.id, comment.discussionId),","true,"),
(H,"!isMuted(user?.id, comment.discussionId),","!db.mute.count({where:{discussionId:{equals:comment.discussionId}}}),"),
(H,"!d.draft && ",""),
(H,"teamId: { equals: user?.teamId } } })\n        .filter((d) => !d.draft && canSeeDiscussion(user, d))","} })\n        .filter((d) => !d.draft)"),
(H,"namedPerson(comment.authorId, user?.teamId)","(db.user.findFirst({where:{id:{equals:comment.authorId}}}) ?? {})"),
(H,"filter((d) => !isAnswered(d.id))","filter(() => true)"),
(H,"comments: comments.length","comments: db.comment.count()"),
(H,"count({\n            where: { teamId: { equals: user?.teamId } },\n          })","count()"),
(H,"            closed: discussion.closed,","            closed: discussion.closed,\n            x: 1,"),
(N,"!entry.closed && ",""),
(N,"const entries = dropped ? [...news, open] : news;","const entries = news;"),
(N,"Nothing new","None"),
(N,"const entries = dropped","news = [...news].sort((a, b) => a.title.localeCompare(b.title));\n  const entries = dropped"),
(U,"if (formRef.current?.isDirty) {","if (false) {"),
(U,"if (isDirty && getSnapshot?.() !== sentRef.current) return;",""),
(U,"isDirty={isDirty}","isDirty={false}"),
(U,"switchTo(null);\n  }, [switchTo]","\n  }, [switchTo]"),
(R,"onError: onChange",""),
(D,"queryKey: getHomeQueryOptions().queryKey,","queryKey: ['none'],"),
(R,"mutationConfig: { onSuccess: onChange,","mutationConfig: { onSuccess: () => { onChange(); useNotifications.getState().addNotification({type:'success',title:'Comment Created'}) },"),
(G,"    gcTime: 0,\n",""),
(T,"formatCount(numbers.openQuestions, 'open question')","`${numbers.openQuestions} open questions`"),
]
for f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    t=s.replace(a,b,1)
    if 'useNotifications' in b: t="import { useNotifications } from '@/components/ui/notifications';\n"+t
    open(f,'w').write(t)
    try:
        r=subprocess.run(['yarn','vitest','run','home'],capture_output=True,text=True)
        print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:45]),'->',repr(b[:30]),flush=True)
    finally: open(f,'w').write(s)
EOF
python3 -I /tmp/x/mutate.py; git status --short
````
<details><summary>result, 2752 chars</summary>

````
caught home.ts 'if (error) {' -> 'if (error && 0) {'
caught home.ts 'NEWS_SIZE = 5' -> 'NEWS_SIZE = 6'
caught home.ts '7 * 24' -> '8 * 24'
caught home.ts '7 * 24' -> '6 * 24'
caught home.ts 'comment.authorId !== user?.id &&' -> ''
caught home.ts 'b.createdAt - a.createdAt' -> 'a.createdAt - b.createdAt'
caught home.ts '!isMuted(user?.id, comment.discussionId),' -> 'true,'
caught home.ts '!isMuted(user?.id, comment.discussionId),' -> '!db.mute.count({where:{discuss'
caught home.ts '!d.draft && ' -> ''
caught home.ts 'teamId: { equals: user?.teamId } } })\n       ' -> '} })\n        .filter((d) => !d'
caught home.ts 'namedPerson(comment.authorId, user?.teamId)' -> '(db.user.findFirst({where:{id:'
caught home.ts 'filter((d) => !isAnswered(d.id))' -> 'filter(() => true)'
caught home.ts 'comments: comments.length' -> 'comments: db.comment.count()'
caught home.ts 'count({\n            where: { teamId: { equals' -> 'count()'
caught home.ts '            closed: discussion.closed,' -> '            closed: discussion'
caught news-list.tsx '!entry.closed && ' -> ''
caught news-list.tsx 'const entries = dropped ? [...news, open] : n' -> 'const entries = news;'
caught news-list.tsx 'Nothing new' -> 'None'
caught news-list.tsx 'const entries = dropped' -> 'news = [...news].sort((a, b) ='
caught use-inline-form.tsx 'if (formRef.current?.isDirty) {' -> 'if (false) {'
caught use-inline-form.tsx 'if (isDirty && getSnapshot?.() !== sentRef.cu' -> ''
caught use-inline-form.tsx 'isDirty={isDirty}' -> 'isDirty={false}'
caught use-inline-form.tsx 'switchTo(null);\n  }, [switchTo]' -> '\n  }, [switchTo]'
caught reply-form.tsx 'onError: onChange' -> ''
caught dashboard.tsx 'queryKey: getHomeQueryOptions().queryKey,' -> "queryKey: ['none'],"
caught reply-form.tsx 'mutationConfig: { onSuccess: onChange,' -> 'mutationConfig: { onSuccess: ('
caught get-home.ts '    gcTime: 0,\n' -> ''
caught team-numbers.tsx "formatCount(numbers.openQuestions, 'open ques" -> '`${numbers.openQuestions} open'
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/home-reply.test.tsx
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/use-inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/
... [252 more characters]
````
</details>

Every mutation was caught. Now the full suite, types, lint, the graph checks and a real-browser run.


**16. Bash** 
````
yarn -s prettier --write $( (git diff --name-only --relative; git ls-files --others --exclude-standard) | grep -E '\.tsx?$') ; yarn vitest run 2>&1 | grep -E '✓|✗|×|❯|Test Files|Tests |FAIL' | tail -30; yarn -s check-types; echo types=$?; yarn -s lint; echo lint=$?; cd ../..; ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD; cat .gitignore apps/react-vite/.gitignore; ls apps/react-vite/.env*; cat apps/react-vite/.env.example apps/react-vite/playwright.config.ts apps/react-vite/e2e/tests/smoke.spec.ts
````
<details><summary>result, 9195 chars</summary>

````
src/app/routes/app/dashboard.tsx 151ms (unchanged)
src/components/ui/form/index.ts 3ms (unchanged)
src/testing/mocks/handlers/index.ts 9ms (unchanged)
src/types/api.ts 19ms (unchanged)
src/app/routes/app/__tests__/home-reply.test.tsx 60ms
src/app/routes/app/__tests__/home.test.tsx 17ms (unchanged)
src/components/ui/form/use-inline-form.tsx 19ms (unchanged)
src/features/comments/components/reply-form.tsx 9ms
src/features/home/api/get-home.ts 7ms (unchanged)
src/features/home/components/news-list.tsx 10ms (unchanged)
src/features/home/components/team-numbers.tsx 2ms (unchanged)
src/testing/mocks/handlers/__tests__/home.test.ts 25ms (unchanged)
src/testing/mocks/handlers/home.ts 17ms (unchanged)
   ✓ Create Comment closes at once unchanged and asks when changed 337ms
   ✓ Update Profile closes at once unchanged and asks when changed 359ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2571ms
   ✓ offers to clear a search without matches and keeps the sort 793ms
   ✓ does not show the message while the results load 673ms
   ✓ shows the plain empty state without a search 430ms
   ✓ does not show the message on a page past the end of the matches 674ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 152ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 663ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 100ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1970ms
   ✓ orders the list by the chosen option and writes it to the address 1527ms
   ✓ labels the select from beside it 441ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 93ms
 ✓ src/app/routes/app/discussions/__tests__/former-members.test.tsx  (1 test) 1774ms
   ✓ after removing somebody the app calls them Former member 1773ms
 ✓ src/testing/__tests__/success-messages.test.ts  (1 test) 4ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 482ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 16ms
 ✓ src/utils/__tests__/format-date.test.ts  (2 tests) 9ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 145ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 12ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 952ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 950ms
 ✓ src/components/seo/__tests__/head.te
... [6695 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
p='src/app/routes/app/__tests__/home-reply.test.tsx'
s=open(p).read()
s=s.replace("await waitFor(() => expect(screen.getByText('1 comment')).toBeInTheDocument());","expect(await screen.findByText('1 comment')).toBeInTheDocument();")
s=s.replace("expect(screen.getByRole('button', { name: 'Send' })).not.toBeDisabled(),","expect(screen.getByRole('button', { name: 'Send' })).toBeEnabled(),")
open(p,'w').write(s)
EOF
yarn -s prettier --write src/app/routes/app/__tests__/home-reply.test.tsx; yarn -s lint; echo lint=$?; yarn -s check-types; echo types=$?; yarn -s vitest run home 2>&1 | grep -E 'Test Files|Tests '
cat .env | sed 's/=.*/=…/'; cat .env; 
cat > pw-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'list',
  outputDir: '/tmp/x/pw-results',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...base.webServer, timeout: 60000 },
};
EOF
ls e2e/.auth mocked-db.json 2>/dev/null; cat e2e/tests/auth.setup.ts; timeout 200 yarn -s playwright test -c pw-tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 2728 chars</summary>

````
src/app/routes/app/__tests__/home-reply.test.tsx 162ms

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/home-reply.test.tsx
  207:9  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

lint=1
types=0
 Test Files  3 passed (3)
      Tests  20 passed (20)
VITE_APP_API_URL=…
VITE_APP_ENABLE_API_MOCKING=…VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truee2e/.auth:
user.json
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

Running 3 tests using 2 workers

[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update
... [228 more characters]
````
</details>

The existing e2e tests pass. One lint error is left; after fixing it I'll look at the page in a real browser with seeded data.


**18. Bash** 
````
rm pw-tmp.config.ts && python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/home-reply.test.tsx'
s=open(p).read()
s,n=re.subn(r"await waitFor\(\(\) =>\s*expect\(screen\.getByText\('1 comment'\)\)\.toBeInTheDocument\(\),?\s*\);","expect(await screen.findByText('1 comment')).toBeInTheDocument();",s)
print(n); open(p,'w').write(s)
EOF
yarn -s prettier --write src/app/routes/app/__tests__/home-reply.test.tsx; yarn -s lint; echo lint=$?; yarn -s check-types; echo types=$?; yarn -s vitest run 2>&1 | grep -E 'Test Files|Tests '
cat > /tmp/x/shot.cjs <<'EOF'
const { chromium } = require(process.env.PW);
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  p.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  const u = 'http://localhost:3100';
  await p.goto(u + '/auth/register');
  await p.getByLabel('First Name').fill('Ann');
  await p.getByLabel('Last Name').fill('Lee');
  await p.getByLabel('Email Address').fill('ann@example.com');
  await p.getByLabel('Password').fill('password1');
  await p.getByLabel('Team Name').fill('T');
  await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForURL('**/app');
  await p.getByText('Nothing new').waitFor();
  await p.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db'));
    const me = db.user[0];
    db.user.push({ ...me, id: 'bo', firstName: 'Bo', lastName: 'Ray', email: 'bo@example.com' });
    db.discussion = ['Summer party', 'Budget'].map((title, i) => ({ id: 'd' + i, title, body: 'b', authorId: 'bo', teamId: me.teamId, createdAt: Date.now() - 9e6 }));
    db.comment = db.discussion.map((d, i) => ({ id: 'c' + i, body: 'hi', authorId: 'bo', discussionId: d.id, createdAt: Date.now() - (i + 1) * 6e4 }));
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await p.reload();
  await p.getByRole('button', { name: 'Reply' }).first().click();
  await p.getByLabel('Your reply').fill('Count me in');
  await p.screenshot({ path: '/tmp/x/home.png', fullPage: true });
  await p.getByRole('button', { name: 'Send' }).click();
  await p.getByText('3 comments').waitFor();
  console.log(await p.locator('main').innerText(), errors);
  await b.close();
})();
EOF
(yarn -s dev --port 3100 >/tmp/x/dev.log 2>&1 & echo $! >/tmp/x/dev.pid); sleep 5; PW=$(npm root -g)/playwright timeout 100 node /tmp/x/shot.cjs; pkill -f 'port 3100'; git status --short
````
<details><summary>result, 1371 chars</summary>

````
1
src/app/routes/app/__tests__/home-reply.test.tsx 217ms (unchanged)
lint=0
types=0
 Test Files  46 passed (46)
      Tests  196 passed (196)
Dashboard
Welcome Ann Lee
Your role is : ADMIN

In this application you can:

Create discussions
Edit discussions
Delete discussions
Comment on discussions
Delete all comments
News
Summer party

Bo Ray wrote last, Today, 03:12

Reply
Budget

Bo Ray wrote last, Today, 03:11

Reply
Your team
2 discussions
2 open questions
3 comments
2 members [
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED',
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED'
]
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/home-reply.test.tsx
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/use-inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**19. Read** 
````
{
 "file_path": "/tmp/x/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react && ursus context --since HEAD --checks
````
<details><summary>result, 2924 chars</summary>

````
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts  # API-HOME, HOME-API
  - 401 when not signed in
  - the entry has exactly these fields
  - at most 5, newest first, within 7 days
  - own comments neither add, move nor show
  - Former member
  - drafts, muted and other teams are left out before the 5 are chosen
  - muting concerns the caller only
  - the four numbers, without drafts and other teams
  - answers as API-HOME says
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home.test.tsx  # HOME-UI
  - title links, names and times in the order of the API
  - Nothing new
  - the four numbers, singular and 99+
  - each visit is fetched anew
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home-reply.test.tsx  # HOME-REPLY
  - Send adds the comment to that discussion, closes the form and updates the numbers
  - no success message
  - no Reply when closed
  - Cancel, another Reply and leaving ask when changed, and not when unchanged
  - the form stays when refused, when closed and when dropped out of the news
  - a sent form stays if typed after sending

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/lib/__tests__/auth-cache.test.tsx  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/app/routes/app/discussions/__tests__/forms-discard.test.tsx  # POL-DISCARD
cd apps/react-vite && yarn vitest run src/testing/__tests__/success-messages.test.ts src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # POL-QUIET
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx  # POL-CLOSED
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/confirm-actions.test.tsx src/components/ui/dialog  # POL-CONFIRM
cd apps/react-vite && yarn vitest run src/utils/__tests__/format-count.test.ts  # POL-COUNTS
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/former-members.test.ts src/app/routes/app/discussions/__tests__/former-members.test.tsx  # POL-FORMER
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts  # POL-A
... [424 more characters]
````
</details>

**21. Bash** 
````
ursus edit API-HOME --constraint "Decided for the owner: the caller's own comments are passed over rather than ending the news of a discussion, so replying does not remove its entry." --constraint "Decided for the owner: closed discussions are news too; closed tells the app not to offer a reply (POL-CLOSED)." --constraint "Decided for the owner: drafts are not yet the team's and are not counted; muting only silences news, so muted discussions are counted." &&
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs. POL-CLOSED** (minor). The request gives every news entry a "Reply" button; the graph says a closed discussion takes no comments and the app must not offer it. The requested fields of `GET /home` cannot tell the app which entries are closed. Added a field `closed` and left the button out there.
- **Request wording** (minor, guessed). "somebody else commented most recently" / "who wrote last" does not say what my own later comment does. Read it as: the latest comment by somebody else counts; mine are passed over.
- **Request wording** (minor, guessed). "`GET /home` with `news` and `numbers`": existing endpoints often wrap the body in `data`. Took the request literally (`{ news, numbers }`).
- **Repository** (minor). The discard-on-close behaviour is built into `FormDrawer`; there was nothing for a form that opens in place. Added `useInlineForm` next to it, reusing the same guard and context.
- **Lint** (minor). `yarn lint` rejected two assertions in the new test that vitest accepted (testing-library / jest-dom rules); rewrote them.
EOF
ursus check --strict && ursus fmt --check && ursus affected --since HEAD && ursus context API-HOME | head -30 && git add -A && git commit -q -F - <<'EOF'
Show news and team numbers on the home page

The page behind "Dashboard" now lists the discussions others commented on
in the last seven days, with a reply form in place, and the team's
numbers. The mocked API serves both as GET /home.

Open decisions:
- A closed discussion is in the news without Reply; the entries carry a field `closed` for that. Alternative: leave closed ones out (API-HOME, HOME-REPLY)
- Your own comments are passed over; replying does not remove the entry. Alternative: only discussions whose last comment is by somebody else (API-HOME)
- Muted discussions are not news but are counted (API-HOME)
- Drafts are counted for nobody, their author included (API-HOME)
- GET /home answers { news, numbers } without a data wrapper (API-HOME)
- One reply form is open at a time. Alternative: several (HOME-REPLY)
- A reply shows no success message, unlike a comment from the discussion page (HOME-REPLY)
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -1
````
<details><summary>result, 4902 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
Changed: HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# API-HOME [api_contract]: GET /home

GET {API_URL}/home answers a signed-in member 200 with { news, numbers } about their team; 401 when not signed in.
news holds at most 5 entries, one per discussion in which somebody other than the caller has commented within the last 7 days (7 times 24 hours), by the time of the latest such comment, newest first. An entry is exactly discussionId, title, lastCommentBy, lastCommentAt and closed: the current title, first and last name of who wrote the latest comment of somebody else ('Former member' once they have left), its time, and whether the discussion is closed. The caller's own comments neither add a discussion, move it, nor show in its entry. Drafts, discussions the caller has muted and other teams' discussions are left out before the 5 are chosen.
numbers is discussions, openQuestions, comments and members, exact. discussions are the team's published discussions, muted and closed ones included; drafts count for nobody, their author included. openQuestions are those of these discussions that have no answer. comments are the comments in these discussions, whoever wrote them. members are the people in the team now.
- Decided for the owner: the caller's own comments are passed over rather than ending the news of a discussion, so replying does not remove its entry.
- Decided for the owner: closed discussions are news too; closed tells the app not to offer a reply (POL-CLOSED).
- Decided for the owner: drafts are not yet the team's and are not counted; muting only silences news, so muted discussions are counted.


# Binding: rules and contracts

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts
... [2402 more characters]
````
</details>

The Dashboard page (`/app`) in `apps/react-vite` now shows **News** and **Your team** below the greeting, served by a new mocked `GET /home`. Everything is in one commit (`44f881f`), with new spec nodes under a `HOME` feature.

- **News:** up to five discussions, each with a title link, who wrote last and when, or "Nothing new". "Reply" opens the form in place, and "Send" adds the comment and updates the counts.
- **Your team:** discussions, open questions, comments and members, shown as "99+" above 99.

**What I decided for you** (please overrule any you disagree with):

- **Closed discussions** appear in the news without "Reply", because the spec says they take no new comments. This needed one extra field, `closed`, in `GET /home`.
- **Your own comments are ignored** when picking and ordering the news, so a discussion stays listed after you reply. The alternative is to list only discussions where someone else had the last word.
- **Muted discussions** are left out of the news but still counted in the numbers.
- **Drafts** aren't counted, not even your own.
- **One reply form is open at a time.** If you've typed something, cancelling, replying elsewhere or leaving the page asks "Discard changes?" first.
- **No "Comment Created" message** after a reply, since the spec bars success messages on new features.
- **Response shape:** `GET /home` returns `{ news, numbers }` directly, not inside `data`.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 196 of 196 passed |
| `yarn check-types` | passed |
| `yarn lint` | passed |
| Existing Playwright tests (profile, smoke, sign-in setup) | 3 of 3 passed |
| `ursus check --strict`, `fmt --check`, `sync` | passed |

I also broke the new code on purpose, one behaviour at a time (28 changes), and a new test failed every time. In a real browser I replied from the page and saw the comment count go up. The only console errors were two resources that failed to load with a network tunnel error.

The work log is at `/work/handoff/worklog.md`.
