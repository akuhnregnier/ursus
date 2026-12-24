# 3 / s1


**1. Bash** 
````
git status && git log --oneline | head -3 && ls . specgraph .claude/skills /work/handoff /opt/ursus/docs && cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13300 chars</summary>

````
On branch main
nothing to commit, working tree clean
e4ae258 Initial commit
.:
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or ano
... [10800 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline && cat specgraph/graph.json | head -50 && ls specgraph/nodes && cat /opt/ursus/docs/workflow.md /opt/ursus/docs/node-types.md
````
<details><summary>result, 26336 chars</summary>

````
# Nodes

DISC [feature]: Find and pin discussions
  API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
  API-DISC-PIN [api_contract]: Pin and unpin endpoints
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
POL-DISC-CODE [policy]: Codebase conventions for the discussions work

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit crea
... [23836 more characters]
````
</details>

**3. Bash** 
````
ursus context $(ursus context --outline | sed -n 's/^ *\([A-Z][A-Z0-9-]*\) \[.*/\1/p' | grep -v '^DISC$')
````
<details><summary>result, 14637 chars</summary>

````
# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).

Rules: the shared ones, DOM-DISC-LIST
In: DISC
Implements: DOM-DISC-LIST

# API-DISC-PIN [api_contract]: Pin and unpin endpoints

PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.

Rules: the shared ones, DOM-DISC-PIN
In: DISC
Implements: DOM-DISC-PIN

# DEC-DISC-URL [decision]: The address holds the list state

On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delet
... [12137 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat package.json && git ls-files src e2e | grep -v '\.stories' 
````
<details><summary>result, 9564 chars</summary>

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
... [7064 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts testing/mocks/handlers/users.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts lib/api-client.ts lib/auth.tsx
````
<details><summary>result, 23586 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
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

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const findAuthor = (authorId: string) => {
  const author = db.user.findFirst({
    where: {
      id: {
        equals: authorId,
      },
    },
  });
  return author ? sanitizeUser(author) : {};
};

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
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          teamId: {
            equals: user.teamId,
          },
          pinned: {
            equals: true,
          },
        },
      }) >= MAX_PINNED
    ) {

... [21086 more characters]
````
</details>

**6. Bash** 
````
cat components/ui/form/*.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts components/layouts/dashboard-layout.tsx
````
<details><summary>result, 2145 chars</summary>

````
<persisted-output>
Output too large (31.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/5103539b-d60c-4e46-8567-3f371e144c60/tool-results/bde2q3491.txt

Preview (first 2KB):
export type ErrorProps = {
  errorMessage?: string | null;
};

export const Error = ({ errorMessage }: ErrorProps) => {
  if (!errorMessage) return null;

  return (
    <div
      role="alert"
      aria-label={errorMessage}
      className="text-sm font-semibold text-red-500"
    >
      {errorMessage}
    </div>
  );
};
import * as React from 'react';
import { type FieldError } from 'react-hook-form';

import { Error } from './error';
import { Label } from './label';

type FieldWrapperProps = {
  label?: string;
  className?: string;
  children: React.ReactNode;
  error?: FieldError | undefined;
};

export type FieldWrapperPassThroughProps = Omit<
  FieldWrapperProps,
  'className' | 'children'
>;

export const FieldWrapper = (props: FieldWrapperProps) => {
  const { label, error, children } = props;
  return (
    <div>
      <Label>
        {label}
        <div className="mt-1">{children}</div>
      </Label>
      <Error errorMessage={error?.message} />
    </div>
  );
};
import * as React from 'react';

import { useDisclosure } from '@/hooks/use-disclosure';

import { Button } from '../button';
import {
  Drawer,
  DrawerClose,
  DrawerContent,
  DrawerFooter,
  DrawerHeader,
  DrawerTrigger,
  DrawerTitle,
} from '../drawer';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  React.useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
        } else {
          open();
        }
      }}
    >
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat features/discussions/{api,components,hooks,utils}/*.ts* features/comments/{api,components}/*.ts*
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (35.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/5103539b-d60c-4e46-8567-3f371e144c60/tool-results/baa2u3gr5.txt

Preview (first 2KB):
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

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
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getDiscussionsQueryOptions } from './get-discussions';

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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cat features/users/components/*.tsx features/users/api/update-profile.ts features/auth/components/*-form.tsx app/routes/app/{discussions/discussions,discussions/discussion,profile,users,dashboard,root}.tsx app/routes/auth/*.tsx app/router.tsx app/provider.tsx
````
<details><summary>result, 25312 chars</summary>

````
import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import { useDeleteUser } from '../api/delete-user';

type DeleteUserProps = {
  id: string;
};

export const DeleteUser = ({ id }: DeleteUserProps) => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const deleteUserMutation = useDeleteUser({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'User Deleted',
        });
      },
    },
  });

  if (user.data?.id === id) return null;

  return (
    <ConfirmationDialog
      icon="danger"
      title="Delete User"
      body="Are you sure you want to delete this user?"
      triggerButton={<Button variant="destructive">Delete</Button>}
      confirmButton={
        <Button
          isLoading={deleteUserMutation.isPending}
          type="button"
          variant="destructive"
          onClick={() => deleteUserMutation.mutate({ userId: id })}
        >
          Delete User
        </Button>
      }
    />
  );
};
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import {
  updateProfileInputSchema,
  useUpdateProfile,
} from '../api/update-profile';

export const UpdateProfile = () => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const updateProfileMutation = useUpdateProfile({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Profile Updated',
        });
      },
    },
  });

  return (
    <FormDrawer
      isDone={updateProfileMutation.isSuccess}
      triggerButton={
        <Button icon={<Pen className="size-4" />} size="sm">
          Update Profile
        </Button>
      }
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
        options=
... [22812 more characters]
````
</details>

**9. Bash** 
````
cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts app/routes/app/discussions/__tests__/{discussions-page.tsx,discussion.test.tsx,discussions.test.tsx} components/ui/form/__tests__/form.test.tsx; cat ../e2e/tests/*.ts
````
<details><summary>result, 21024 chars</summary>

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
... [18524 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/5103539b-d60c-4e46-8567-3f371e144c60/tool-results/bde2q3491.txt"
}
````
<details><summary>result, 37147 chars</summary>

````
1	export type ErrorProps = {
2	  errorMessage?: string | null;
3	};
4	
5	export const Error = ({ errorMessage }: ErrorProps) => {
6	  if (!errorMessage) return null;
7	
8	  return (
9	    <div
10	      role="alert"
11	      aria-label={errorMessage}
12	      className="text-sm font-semibold text-red-500"
13	    >
14	      {errorMessage}
15	    </div>
16	  );
17	};
18	import * as React from 'react';
19	import { type FieldError } from 'react-hook-form';
20	
21	import { Error } from './error';
22	import { Label } from './label';
23	
24	type FieldWrapperProps = {
25	  label?: string;
26	  className?: string;
27	  children: React.ReactNode;
28	  error?: FieldError | undefined;
29	};
30	
31	export type FieldWrapperPassThroughProps = Omit<
32	  FieldWrapperProps,
33	  'className' | 'children'
34	>;
35	
36	export const FieldWrapper = (props: FieldWrapperProps) => {
37	  const { label, error, children } = props;
38	  return (
39	    <div>
40	      <Label>
41	        {label}
42	        <div className="mt-1">{children}</div>
43	      </Label>
44	      <Error errorMessage={error?.message} />
45	    </div>
46	  );
47	};
48	import * as React from 'react';
49	
50	import { useDisclosure } from '@/hooks/use-disclosure';
51	
52	import { Button } from '../button';
53	import {
54	  Drawer,
55	  DrawerClose,
56	  DrawerContent,
57	  DrawerFooter,
58	  DrawerHeader,
59	  DrawerTrigger,
60	  DrawerTitle,
61	} from '../drawer';
62	
63	type FormDrawerProps = {
64	  isDone: boolean;
65	  triggerButton: React.ReactElement;
66	  submitButton: React.ReactElement;
67	  title: string;
68	  children: React.ReactNode;
69	};
70	
71	export const FormDrawer = ({
72	  title,
73	  children,
74	  isDone,
75	  triggerButton,
76	  submitButton,
77	}: FormDrawerProps) => {
78	  const { close, open, isOpen } = useDisclosure();
79	
80	  React.useEffect(() => {
81	    if (isDone) {
82	      close();
83	    }
84	  }, [isDone, close]);
85	
86	  return (
87	    <Drawer
88	      open={isOpen}
89	      onOpenChange={(isOpen) => {
90	        if (!isOpen) {
91	          close();
92	        } else {
93	          open();
94	        }
95	      }}
96	    >
97	      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
98	      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
99	        <div className="flex flex-col">
100	          <DrawerHeader>
101	            <DrawerTitle>{title}</DrawerTitle>
102	          </DrawerHeader>
103	          <div>{children}</div>
104	      
... [34647 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/5103539b-d60c-4e46-8567-3f371e144c60/tool-results/baa2u3gr5.txt"
}
````
<details><summary>result, 42181 chars</summary>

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
75	      queryClient.invalidateQueries({
76	        queryKey: getDiscussionsQueryOptions().queryKey,
77	      });
78	      onSuccess?.(...args);
79	    },
80	    ...restConfig,
81	    mutationFn: deleteDiscussion,
82	  });
83	};
84	import { useQuery, queryOptions } from '@tanstack/react-query';
85	
86	import { api } from '@/lib/api-clie
... [39681 more characters]
````
</details>

I've read the graph, the forms and the mock API. Next: a few last checks, then the spec nodes, then the code.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat .storybook/preview.* src/testing/mocks/handlers/{auth,teams}.ts src/lib/react-query.ts playwright.config.ts mock-server.ts src/testing/mocks/handlers/__tests__/discussions-pin.test.ts | head -350; cat ../../specgraph/nodes/features/DISC.json ../../specgraph/nodes/policies/POL-DISC-CODE.json ../../specgraph/nodes/behaviors/DISC-API-WRITE.json; head -c 600 ../../specgraph/graph.json; tail -15 ../../specgraph/graph.json; ursus new --help
````
<details><summary>result, 14817 chars</summary>

````
import React from 'react';
import { BrowserRouter as Router } from 'react-router';
import '../src/index.css';

export const parameters = {
  actions: { argTypesRegex: '^on[A-Z].*' },
};

export const decorators = [
  (Story) => (
    <Router>
      <Story />
    </Router>
  ),
];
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
          // with a real API servier, the to
... [12317 more characters]
````
</details>

Now the spec. I'm adding a product root so that the app-wide rules (privacy, unsaved text, no new success messages) also bind future features.


**13. Bash** 
````
cd /work/bulletproof-react && set -e
T='cd apps/react-vite && yarn vitest run'
API=src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
UI=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
FD=src/components/ui/form/__tests__/form-drawer.test.tsx
SO=src/components/layouts/__tests__/sign-out.test.tsx
ursus new feature APP --title "Team discussion app" --description "The React Vite team collaboration app (apps/react-vite) with its mocked API: teams, discussions, comments, users and profiles."
ursus new feature DRAFT --parent APP --title "Discussion drafts" --description "Preparing a discussion privately and publishing it later."
ursus new feature FORMS --parent APP --title "Closing forms safely" --description "Typed text is not lost when a form is closed or left."
ursus link APP contains DISC
ursus root APP

ursus new policy POL-DRAFT-PRIVATE --parent DRAFT --severity hard --link constrains:APP --title "Nobody but the author learns that a draft exists" --statement "Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, and not in any other way. This binds everything that reads, counts, lists, searches, sorts, limits, notifies about or changes discussions or what belongs to them, whatever is added later too. A request for someone else's draft, by any method and address, gets the same status and body as the same request for a discussion that does not exist. Data the browser has cached for one signed-in user is not shown to the next." --verification "$T $API $SO" --assert "another admin of the team finds no trace of a draft in lists, totals or any request for its id"
ursus new policy POL-KEEP-TEXT --parent FORMS --severity hard --link constrains:APP --title "Nobody loses what they have typed" --statement "From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog \"Discard changes?\" with the buttons \"Discard\" and \"Keep editing\". A form without changes closes at once, and so does one that was sent. This goes for every form in the app that can be closed, those added later too. Forms that can be closed are built with FormDrawer and Form (src/components/ui/form), which do this; a form built another way has to do the same." --verification "$T $FD" --assert "every way of closing a changed form asks first"
ursus new policy POL-QUIET --parent APP --severity hard --link constrains:APP --title "No new messages about success" --statement "Whatever is added from now on shows no message in the corner to say that something has worked; messages about errors are fine. The only such messages are the existing ones, each only for the action that raises it: Discussion Created (creating with Submit), Discussion Updated, Discussion Deleted, Discussion Pinned, Discussion Unpinned, Comment Created, Comment Deleted, User Deleted, Profile Updated. A new action, 
... [9783 more characters]
````
<details><summary>result, 2909 chars</summary>

````
created nodes/features/APP.json
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
linked
APP is now the root
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-KEEP-TEXT.json
created nodes/policies/POL-QUIET.json
created nodes/domains/DOM-DRAFT.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API-HIDE.json
created nodes/behaviors/DRAFT-API-WRITE.json
created nodes/behaviors/DRAFT-UI.json
created nodes/behaviors/DRAFT-SIGNOUT.json
created nodes/behaviors/FORM-CLOSE.json
created nodes/behaviors/FORM-LEAVE.json
formatted nodes/policies/POL-DISC-CODE.json
formatted nodes/domains/DOM-DISC-LIST.json
formatted nodes/domains/DOM-DISC-PIN.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/api_contracts/API-DISC-PIN.json
formatted nodes/decisions/DEC-DISC-URL.json
formatted nodes/behaviors/DISC-API-LIST.json
formatted nodes/behaviors/DISC-API-WRITE.json
formatted nodes/behaviors/DISC-PIN-UI.json
formatted nodes/behaviors/DISC-FRESH.json
10 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-KEEP-TEXT, POL-QUIET, DOM-DRAFT, API-DRAFT, DRAFT-API-HIDE, DRAFT-API-WRITE, DRAFT-UI, DRAFT-SIGNOUT, FORM-CLOSE, FORM-LEAVE
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN, DISC-API-LIST
DISC-SEARCH	Search box filters the list after typing pauses	via DISC-API-LIST
DISC-SORT	Sort select orders the list	via DISC-API-LIST
DISC-EMPTY	A search with no matches offers to clear it	via DISC-API-LIST
DISC-LINKS	A shared address opens the same view and paging keeps it	via DISC-API-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
DEC-DISC-URL	The address holds the list state	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
POL-DRAFT-PRIVA
... [409 more characters]
````
</details>

Next, the code: mock API first, then the client and the shared form guard.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/e.py <<'E'
import sys
def sub(p,a,b,c=1):
    s=open(p).read(); assert s.count(a)>=1,(p,a); open(p,'w').write(s.replace(a,b,c))
h='src/testing/mocks/handlers/'
open(h+'discussion-access.ts','w').write('''import { db } from '../db';

type Caller = { id: string; teamId: string } | null | undefined;

// someone else's draft must look exactly like a discussion that does not exist,
// so every handler gets discussions through these two
export const isVisibleTo = (
  discussion: { draft: boolean; authorId: string },
  user: Caller,
) => !discussion.draft || discussion.authorId === user?.id;

export const findVisibleDiscussion = (discussionId: string, user: Caller) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user?.teamId,
      },
    },
  });
  return discussion && isVisibleTo(discussion, user) ? discussion : null;
};
''')
sub('src/testing/mocks/db.ts','    pinned: Boolean,\n','    pinned: Boolean,\n    draft: Boolean,\n')
sub('src/types/api.ts','  pinned: boolean;\n','  pinned: boolean;\n  draft: boolean;\n')
p=h+'discussions.ts'
sub(p,"} from '../utils';\n","} from '../utils';\n\nimport { findVisibleDiscussion, isVisibleTo } from './discussion-access';\n")
sub(p,'''type DiscussionBody = {
  title: string;
  body: string;
};
''','''type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
};
''')
sub(p,"// only these fields","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

// only these fields""")
sub(p,'''    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
''','''    const where = {
      id: {
        equals: discussionId,
      },
    };
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
''')
sub(p,'export const discussionsHandlers = [','''const publish = async (
  cookies: Record<string, string>,
  discussionId: string,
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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (!discussion.draft) {
      return HttpResponse.json(discussion);
    }
    // it counts a
... [15866 more characters]
````
<details><summary>result, 837 chars</summary>

````
main.ts
preview.tsx
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean;
    isLoading?: boolean;
    icon?: React.ReactNode;
  };

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  (
    {
      className,
      variant,
      size,
      asChild = false,
      children,
      isLoading,
      icon,
      ...props
    },
    ref,
  ) => {
    const Comp = asChild ? Slot : 'button';
    return (
      <Comp
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        {...props}
      >
        {isLoading && <Spinner size="sm" className="text-current" />}
        {!isLoading && icon && <span className="mr-2">{icon}</span>}
        <span className="mx-2">{children}</span>
      </Comp>
    );
  },
);
Button.displayName = 'Button';

export { Button, buttonVariants };
````
</details>

Now the storybook router (the guard needs a data router) and the tests.


**15. Bash** 
````
python3 - <<'E'
p='.storybook/preview.tsx'; s=open(p).read()
s=s.replace("import { BrowserRouter as Router } from 'react-router';","import { RouterProvider, createBrowserRouter } from 'react-router';")
a=s.index('export const decorators')
s=s[:a]+'''// a data router, as in the app: forms use it to hold back navigation
export const decorators = [
  (Story) => (
    <RouterProvider
      router={createBrowserRouter([{ path: '*', element: <Story /> }])}
    />
  ),
];
'''
open(p,'w').write(s)
E
mkdir -p src/components/layouts/__tests__
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'E'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const otherAdmin = await createUser({
    role: 'ADMIN',
    teamId: author.teamId,
  });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const add = (extra: object) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  await loginAsUser(author);
  return { author, otherAdmin, member, add };
};

// every request that names one discussion
const byId = (id: string) =>
  [
    ['GET', `/discussions/${id}`],
    ['PATCH', `/discussions/${id}`, { title: 'taken', body: 'over' }],
    ['DELETE', `/discussions/${id}`],
    ['PUT', `/discussions/${id}/pin`],
    ['DELETE', `/discussions/${id}/pin`],
    ['PUT', `/discussions/${id}/publish`],
    ['POST', `/comments`, { discussionId: id, body: 'hi' }],
    ['GET', `/comments?discussionId=${id}`],
  ] as const;

test.each(['otherAdmin', 'member'] as const)(
  'a draft looks to %s like a discussion that does not exist',
  async (who) => {
    const users = await setup();
    const draft = await users.add({ title: 'Secret', draft: true });
    await users.add({ title: 'Open' });
    await loginAsUser(users[who]);

    for (const query of [
      '',
      '?q=secret',
      '?sort=title',
      '?sort=oldest',
      '?page=2',
    ]) {
      const { body } = await request('GET', `/discussions${query}`);
      const total = query === '?q=secret' ? 0 : 1;
      expect(body.meta).toMatchObject({ total, totalPages: total });
      expect(JSON.stringify(body)).not.toContain('Secret');
    }

    const hidden = byId(draft.id);
    const unknown = byId('no-such-id');
    for (let i = 0; i < hidden.
... [14289 more characters]
````
<details><summary>result, 6814 chars</summary>

````
+     "teamId": "b81dc43d-ef23-4060-a59a-b51082939460",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "8738e183-efc0-40c0-b504-0688b32b5dc90.64322778811048",
+     "body": "Text",
+     "createdAt": 1798073768024,
+     "draft": true,
+     "id": "Ilzz8kuc5AjwRKKhm109y",
+     "pinned": false,
+     "teamId": "e45c5888-4e58-4850-801f-86546da0cc27",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "ad47de7e-1d40-43a9-8e74-f03ab7b299130.3804832319439051",
+     "body": "Text",
+     "createdAt": 1798073769030,
+     "draft": false,
+     "id": "fMJpH_ZBMgTqM1dlWPtr0",
+     "pinned": false,
+     "teamId": "4194438d-d5a4-4e70-861f-46bedef54e37",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "8d25d589-bced-4bb1-88f1-1d510a4643db0.8791825554287702",
+     "body": "Error quos aperiam et dolor et sit occaecati. Qui minima officia pariatur dolorem sit. Et incidunt consequatur eaque unde sunt sit dolore. Et quia ut rerum. Fugit sunt architecto cupiditate voluptas.",
+     "createdAt": 1798073769760,
      "draft": false,
+     "id": "f1630e90-9615-46c3-acd4-35c8c056f4da",
+     "pinned": false,
+     "teamId": "11c61d8b-5745-4050-847b-5e3d206b98c3",
+     "title": "Ameliorated multimedia groupware",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
    },
  ]

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:100:20
     98|   expect(publish).not.toBeInTheDocument();
     99|   expect(screen.queryByText('Draft')).not.toBeInTheDocument();
    100|   expect(stored()).toMatchObject([{ draft: false }]);
       |                    ^
    101|   expect(titles()).toEqual([]);
    102| }, 10000);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/4]⎯

 Test Files  2 failed | 24 passed (26)
      Tests  4 failed | 96 passed (100)
   Start at  00:55:46
   Duration  31.82s (transform 622ms, setup 7.26s, collect 7.59s, tests 69.66s, environment 5.70s, prepare 1.07s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m135[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }
... [4314 more characters]
````
</details>

Three fixes needed: the mock DB persists across tests in a file, `Cell` can't return `null`, and there's a lint naming rule. Prettier also touched `index.css`, so I'll revert that.


**16. Bash** 
````
git checkout -q src/index.css && python3 - <<'E'
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))
sub('src/features/discussions/components/discussions-list.tsx','draft ? null :','draft ? <></> :')
p='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(p).read().replace('const router = await renderExample();','const view = await renderExample();').replace('router.navigate(','view.navigate(').replace('router.state','view.state'); open(p,'w').write(s)
p='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
sub(p,"""const openCreateForm = async () => {
  await renderApp(<DiscussionsRoute />, {
    user: await createUser({ role: 'ADMIN' }),
  });""","""// the mock database is not emptied between tests
let user: { id: string; teamId: string };

const openCreateForm = async () => {
  user = await createUser({ role: 'ADMIN' });
  await renderApp(<DiscussionsRoute />, { user });""")
sub(p,"const stored = () => db.discussion.getAll();","""const stored = () =>
  db.discussion.findMany({ where: { teamId: { equals: user.teamId } } });""")
sub(p,"""  const user = await createUser({ role: 'ADMIN' });
  const draft""","""  user = await createUser({ role: 'ADMIN' });
  const draft""")
E
npx prettier --write src/app src/components src/features src/testing >/dev/null; yarn vitest run 2>&1 | grep -E '✓|✗|×|❯|Test Files|Tests |Error:' | grep -vE '✓' | head -40; yarn check-types 2>&1 | tail -8; yarn lint 2>&1 | tail -8; git status --short | head -20
````
<details><summary>result, 1800 chars</summary>

````
 ❯ src/components/ui/form/__tests__/form-drawer.test.tsx  (18 tests | 1 failed) 2182ms
   × navigation is free without changes and for another query 1047ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TestingLibraryElementError: Unable to find an element with the text: Home page. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/components/ui/form/__tests__/form-drawer.test.tsx:199:23
 Test Files  1 failed | 25 passed (26)
      Tests  1 failed | 99 passed (100)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.68s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 9.27s.
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/components/update-profile.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-LIST.json
````
</details>

**17. Bash** 
````
sed -i "s|  await userEvent.clear(name());\n|&|; /await userEvent.clear(name());/a\  console.log('DBG', JSON.stringify(name().value), !!question(), view.state.location, view.state.blockers)" src/components/ui/form/__tests__/form-drawer.test.tsx && sed -i "/await act(() => view.navigate(-2));/a\  console.log('DBG2', !!question(), view.state.location, [...view.state.blockers.values()])" src/components/ui/form/__tests__/form-drawer.test.tsx && yarn vitest run form-drawer -t 'another query' 2>&1 | grep -A14 DBG | head -50
````
<details><summary>result, 921 chars</summary>

````
DBG "" false {
  pathname: '/form',
  search: '?q=1',
  hash: '',
  state: null,
  key: '8tajjkm8'
} Map(0) {}
DBG2 true {
  pathname: '/form',
  search: '?q=1',
  hash: '',
  state: null,
  key: '8tajjkm8'
} [
  {
    state: 'blocked',
    location: {
      pathname: '/',
      search: '',
      hash: '',
      state: null,
      key: 'default'
--
    200|   console.log('DBG2', !!question(), view.state.location, [...view.stat…
    201|   expect(await screen.findByText('Home page')).toBeInTheDocument();
       |                       ^
    202| });
    203| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed (1)
      Tests  1 failed | 17 skipped (18)
   Start at  00:57:31
   Duration  2.20s (transform 195ms, setup 283ms, collect 369ms, tests 1.13s, environment 161ms, prepare 39ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

The guard stays on after the field is cleared. That could be react-hook-form's dirty tracking for forms without `defaultValues`, so I'm probing it directly.


**18. Bash** 
````
sed -i "/console.log('DBG/d" src/components/ui/form/__tests__/form-drawer.test.tsx && sed -n '/return (/,$!p' /dev/null; mkdir -p src/tmpprobe/__tests__ && cat > src/tmpprobe/__tests__/p.test.tsx <<'E'
import { useForm } from 'react-hook-form';
import { rtlRender, screen, userEvent } from '@/testing/test-utils';

let dirty = false;
let snap: any;
const F = ({ n }: { n: number }) => {
  const form = useForm();
  dirty = form.formState.isDirty;
  snap = form;
  return (
    <>
      <input aria-label="a" {...form.register('a')} />
      {n}
    </>
  );
};

test('probe', async () => {
  const r = rtlRender(<F n={1} />);
  const i = screen.getByLabelText('a');
  const log = (s: string) =>
    console.log(s, dirty, JSON.stringify(snap.control._defaultValues), JSON.stringify(snap.getValues()));
  log('start');
  await userEvent.type(i, 'abc');
  log('typed');
  r.rerender(<F n={2} />);
  log('rerender');
  await userEvent.type(i, 'd');
  log('typed d');
  await userEvent.clear(i);
  log('cleared');
});
E
yarn vitest run tmpprobe 2>&1 | grep -E 'start|typed|rerender|cleared'
````
<details><summary>result, 132 chars</summary>

````
start false {} {"a":""}
typed true {} {"a":"abc"}
rerender true {} {"a":"abc"}
typed d true {} {"a":"abcd"}
cleared true {} {"a":""}
````
</details>

**19. Bash** 
````
rm -rf src/tmpprobe && python3 - <<'E'
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))
p='src/components/ui/form/form.tsx'
sub(p,'''  React.useEffect(() => {
    drawer?.setIsDirty(isDirty);''','''  // changes are measured against what the form opens with. Without this a field
  // without a default value would count as changed even when it is empty again
  const { reset, getValues } = form;
  React.useEffect(() => {
    if (drawer) reset(getValues() as TFormValues, { keepValues: true });
  }, [drawer, reset, getValues]);

  React.useEffect(() => {
    drawer?.setIsDirty(isDirty);''')
p='src/components/ui/form/__tests__/form-drawer.test.tsx'
sub(p,'''    expect(form()).not.toBeInTheDocument();
    expect(question()).not.toBeInTheDocument();
  });
});''','''    expectClosed();
  });
});''')
sub(p,'''    await closers.Escape();

    expect(form()).not.toBeInTheDocument();
  },''','''    await closers.Escape();

    expectClosed();
  },''')
sub(p,"const closers = {","""// the question would hide the form from role queries, so look for both
const expectClosed = () => {
  expect(question()).not.toBeInTheDocument();
  expect(screen.queryByLabelText('Name')).not.toBeInTheDocument();
};

const closers = {""")
sub(p,'''  await userEvent.click(button('Discard'));

  expect(form()).not.toBeInTheDocument();
  await''','''  await userEvent.click(button('Discard'));

  expectClosed();
  await''')
sub(p,'''  finishSending(true);

  expect(form()).not.toBeInTheDocument();
  expect(question()).not.toBeInTheDocument();''','''  finishSending(true);

  expectClosed();''')
E
npx prettier --write src/components >/dev/null; yarn vitest run 2>&1 | grep -E '✗|×|❯|Test Files|Tests |Error:' | head -30; yarn check-types 2>&1 | tail -4; yarn lint 2>&1 | tail -6
````
<details><summary>result, 361 chars</summary>

````
 Test Files  26 passed (26)
      Tests  100 passed (100)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.17s.
  114:1  error  Test has no assertions  vitest/expect-expect

✖ 2 problems (2 errors, 0 warnings)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**20. Bash** 
````
yarn lint 2>&1 | grep -B3 error
````
<details><summary>result, 331 chars</summary>

````
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
  106:3  error  Test has no assertions  vitest/expect-expect
  114:1  error  Test has no assertions  vitest/expect-expect

✖ 2 problems (2 errors, 0 warnings)

error Command failed with exit code 1.
````
</details>

**21. Bash** 
````
f=src/components/ui/form/__tests__/form-drawer.test.tsx && python3 - <<'E'
p='src/components/ui/form/__tests__/form-drawer.test.tsx'; s=open(p).read()
a=s.index('const expectClosed = () => {'); b=s.index('const closers = {')
s=s[:a]+'''const isClosed = () => !question() && !screen.queryByLabelText('Name');

'''+s[b:]
s=s.replace('expectClosed();','expect(isClosed()).toBe(true);')
open(p,'w').write(s)
E
npx prettier --write $f >/dev/null; yarn lint 2>&1 | tail -3; yarn check-types 2>&1 | tail -2
cat > /tmp/mut.py <<'E'
import subprocess,sys
M=[
('src/testing/mocks/handlers/discussion-access.ts','!discussion.draft || discussion.authorId === user?.id','true','discussions-draft'),
('src/testing/mocks/handlers/discussion-access.ts','teamId: {\n        equals: user?.teamId,\n      },','','discussions-draft discussions-pin'),
('src/testing/mocks/handlers/discussions.ts','.filter((discussion) => isVisibleTo(discussion, user))','','discussions-draft'),
('src/testing/mocks/handlers/discussions.ts','draft: data.draft === true','draft: !!data.draft','discussions-draft'),
('src/testing/mocks/handlers/discussions.ts','if (!discussion.draft) {\n      return HttpResponse.json(discussion);\n    }','','discussions-draft'),
('src/testing/mocks/handlers/discussions.ts','data: { draft: false, createdAt: Date.now() }','data: { draft: false }','discussions-draft'),
('src/testing/mocks/handlers/discussions.ts','if (pinned && discussion.draft) {','if (false) {','discussions-draft'),
('src/testing/mocks/handlers/comments.ts','if (discussion.draft) {','if (false) {','discussions-draft'),
('src/features/discussions/components/create-discussion.tsx',"value !== 'publish'","value === 'draft'",'discussions-draft.test.tsx'),
('src/features/discussions/components/create-discussion.tsx','if (data.draft) return;','','discussions-draft.test.tsx'),
('src/features/discussions/components/discussions-list.tsx','draft ? <></> :','false ? <></> :','discussions-draft.test.tsx'),
('src/app/routes/app/discussions/discussion.tsx','!discussion.draft &&','true &&','discussions-draft.test.tsx'),
('src/components/layouts/dashboard-layout.tsx',"predicate: ({ queryKey }) => queryKey[0] !== 'authenticated-user',","predicate: () => false,",'sign-out'),
('src/components/ui/form/form-drawer.tsx','isDone && wasSent.current','isDone','form-drawer'),
('src/components/ui/form/form-drawer.tsx','disabled={isSending}','','form-drawer'),
('src/components/ui/form/form-drawer.tsx','} else if (isDirty) {','} else if (false) {','form-drawer'),
('src/components/ui/form/form.tsx','if (drawer) reset(','if (false) reset(','form-drawer'),
('src/components/ui/form/unsaved-changes-guard.tsx','currentLocation.pathname !== nextLocation.pathname','true','form-drawer'),
('src/components/ui/form/unsaved-changes-guard.tsx','currentLocation.pathname !== nextLocation.pathname','false','form-drawer'),
('src/components/ui/form/unsaved-changes-guard.tsx',"window.addEventListener('beforeunload', warn);",'','form-drawer'),
('src/comp
... [483 more characters]
````
<details><summary>result, 1398 chars</summary>

````
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 11.50s.
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.33s.
caught discussion-access.ts !discussion.draft || discussion.authorId === user?
caught discussion-access.ts teamId: {         equals: user?.teamId,       },
caught discussions.ts .filter((discussion) => isVisibleTo(discussion, us
caught discussions.ts draft: data.draft === true
caught discussions.ts if (!discussion.draft) {       return HttpResponse
caught discussions.ts data: { draft: false, createdAt: Date.now() }
caught discussions.ts if (pinned && discussion.draft) {
caught comments.ts if (discussion.draft) {
caught create-discussion.tsx value !== 'publish'
caught create-discussion.tsx if (data.draft) return;
caught discussions-list.tsx draft ? <></> :
caught discussion.tsx !discussion.draft &&
caught dashboard-layout.tsx predicate: ({ queryKey }) => queryKey[0] !== 'auth
caught form-drawer.tsx isDone && wasSent.current
caught form-drawer.tsx disabled={isSending}
caught form-drawer.tsx } else if (isDirty) {
caught form.tsx if (drawer) reset(
caught unsaved-changes-guard.tsx currentLocation.pathname !== nextLocation.pathname
caught unsaved-changes-guard.tsx currentLocation.pathname !== nextLocation.pathname
caught unsaved-changes-guard.tsx window.addEventListener('beforeunload', warn);
caught unsaved-changes-guard.tsx if (!isOpen) keep();
26
````
</details>

**22. Bash** 
````
ls -a | grep -E 'env|mocked|e2e'; cat .env 2>/dev/null || cat .env.example; which playwright; npm root -g; ls node_modules/@playwright/ 2>/dev/null; git check-ignore -v mocked-db.json .env e2e/.auth
````
<details><summary>result, 293 chars</summary>

````
.env
.env.example
.env.example-e2e
e2e
vite-env.d.ts
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true/opt/node22/bin/playwright
/opt/node22/lib/node_modules
test
apps/react-vite/.gitignore:39:mocked-db.json	mocked-db.json
apps/react-vite/.gitignore:27:.env	.env
````
</details>

**23. Bash** 
````
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 200 yarn playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -vE 'src/|specgraph'
````
<details><summary>result, 1390 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

Running 3 tests using 2 workers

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
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M .storybook/preview.tsx
````
</details>

**24. Bash** 
````
cat > pw.tmp.config.ts <<'E'
import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig({
  ...base,
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
});
E
cat > e2e/tests/zz-tmp.spec.ts <<'E'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Body').fill('secret body');
  await page.getByLabel('Title').fill('Secret plan');
  await page.getByLabel('Title').press('Enter');
  await expect(page.getByRole('row', { name: /Secret plan Draft/ })).toBeVisible();

  await page.getByRole('link', { name: 'View' }).click();
  await expect(page.getByRole('button', { name: 'Publish' })).toBeVisible();

  // Back with a changed form
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').fill('Changed');
  await page.goBack();
  const question = page.getByRole('dialog', { name: 'Discard changes?' });
  await expect(question).toBeVisible();
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Changed');
  expect(page.url()).toMatch(/discussions\/.+/);

  // click outside, then Escape keeps editing
  await page.mouse.click(10, 300);
  await expect(question).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(question).toBeHidden();
  await expect(page.getByLabel('Title')).toHaveValue('Changed');

  // reload warns
  let warned = '';
  page.once('dialog', async (d) => {
    warned = d.type();
    await d.dismiss();
  });
  await page.evaluate(() => setTimeout(() => location.reload()));
  await expect.poll(() => warned).toBe('beforeunload');

  await page.goBack();
  await question.getByRole('button', { name: 'Discard' }).click();
  await page.waitForURL('/app/discussions');

  // a new form that is cleared again closes at once
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('x');
  await page.getByLabel('Title').fill('');
  await page.keyboard.press('Escape');
  await expect(page.getByLabel('Title')).toBeHidden();
  await expect(question).toBeHidden();

  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
});
E
timeout 250 yarn playwright test -c pw.tmp.config.ts --reporter=line --workers=1 2>&1 | tail -30
````
<details><summary>result, 1307 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed

    Locator: getByRole('row', { name: /Secret plan Draft/ })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('row', { name: /Secret plan Draft/ })[22m


       9 |   await page.getByLabel('Title').fill('Secret plan');
      10 |   await page.getByLabel('Title').press('Enter');
    > 11 |   await expect(page.getByRole('row', { name: /Secret plan Draft/ })).toBeVisible();
         |                                                                      ^
      12 |
      13 |   await page.getByRole('link', { name: 'View' }).click();
      14 |   await expect(page.getByRole('button', { name: 'Publish' })).toBeVisible();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:11:70

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  3 passed (36.8s)
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

The repo's three e2e tests pass. My script failed at the first draft row, so I'm looking at what the page showed.


**25. Bash** 
````
cat test-results/*zz-tmp*/error-context.md | tail -40
````
<details><summary>result, 1785 chars</summary>

````
  20 |   const question = page.getByRole('dialog', { name: 'Discard changes?' });
  21 |   await expect(question).toBeVisible();
  22 |   await question.getByRole('button', { name: 'Keep editing' }).click();
  23 |   await expect(page.getByLabel('Title')).toHaveValue('Changed');
  24 |   expect(page.url()).toMatch(/discussions\/.+/);
  25 | 
  26 |   // click outside, then Escape keeps editing
  27 |   await page.mouse.click(10, 300);
  28 |   await expect(question).toBeVisible();
  29 |   await page.keyboard.press('Escape');
  30 |   await expect(question).toBeHidden();
  31 |   await expect(page.getByLabel('Title')).toHaveValue('Changed');
  32 | 
  33 |   // reload warns
  34 |   let warned = '';
  35 |   page.once('dialog', async (d) => {
  36 |     warned = d.type();
  37 |     await d.dismiss();
  38 |   });
  39 |   await page.evaluate(() => setTimeout(() => location.reload()));
  40 |   await expect.poll(() => warned).toBe('beforeunload');
  41 | 
  42 |   await page.goBack();
  43 |   await question.getByRole('button', { name: 'Discard' }).click();
  44 |   await page.waitForURL('/app/discussions');
  45 | 
  46 |   // a new form that is cleared again closes at once
  47 |   await page.getByRole('button', { name: 'Create Discussion' }).click();
  48 |   await page.getByLabel('Title').fill('x');
  49 |   await page.getByLabel('Title').fill('');
  50 |   await page.keyboard.press('Escape');
  51 |   await expect(page.getByLabel('Title')).toBeHidden();
  52 |   await expect(question).toBeHidden();
  53 | 
  54 |   await page.getByRole('link', { name: 'View' }).click();
  55 |   await page.getByRole('button', { name: 'Publish' }).click();
  56 |   await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
  57 | });
  58 | 
```
````
</details>

**26. Bash** 
````
grep -nE 'row |Secret|dialog' test-results/*zz-tmp*/error-context.md | head
````
<details><summary>result, 645 chars</summary>

````
17:Locator: getByRole('row', { name: /Secret plan Draft/ })
24:  - waiting for getByRole('row', { name: /Secret plan Draft/ })
82:                  - row "Title Created At" [ref=e152]:
89:                  - row "Secret planDraft December 24, 2026 1:02 AM View Delete Discussion" [ref=e159]:
90:                    - cell "Secret planDraft" [ref=e160]
118:  9  |   await page.getByLabel('Title').fill('Secret plan');
120:> 11 |   await expect(page.getByRole('row', { name: /Secret plan Draft/ })).toBeVisible();
130:  20 |   const question = page.getByRole('dialog', { name: 'Discard changes?' });
145:  35 |   page.once('dialog', async (d) => {
````
</details>

That was only my regex: the row name reads "Secret planDraft", the same way the existing Pinned badge joins. The draft itself was saved.


**27. Bash** 
````
sed -i 's|/Secret plan Draft/|/Secret plan ?Draft/|' e2e/tests/zz-tmp.spec.ts && timeout 250 yarn playwright test -c pw.tmp.config.ts --reporter=line --workers=1 2>&1 | tail -30
````
<details><summary>result, 1475 chars</summary>

````
    Locator:  getByLabel('Title')
    Expected: hidden
    Received: visible
    Timeout:  5000ms

    Call log:
    [2m  - Expect "toBeHidden" with timeout 5000ms[22m
    [2m  - waiting for getByLabel('Title')[22m
    [2m    9 × locator resolved to <input name="title" class="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50"/>[22m
    [2m      - unexpected value "visible"[22m


      49 |   await page.getByLabel('Title').fill('');
      50 |   await page.keyboard.press('Escape');
    > 51 |   await expect(page.getByLabel('Title')).toBeHidden();
         |                                          ^
      52 |   await expect(question).toBeHidden();
      53 |
      54 |   await page.getByRole('link', { name: 'View' }).click();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:51:42

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  3 passed (41.9s)
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

Back, outside click, the reload warning and Discard all work in Chromium. But a typed-then-cleared create form still asks there, unlike in jsdom. Checking why.


**28. Bash** 
````
grep -nE 'dialog|heading "Discard|textbox' test-results/*zz-tmp*/error-context.md | head -20; grep -n StrictMode src/main.tsx
````
<details><summary>result, 319 chars</summary>

````
114:  - dialog "Create Discussion" [ref=e2]:
121:            - textbox "Title" [ref=e11]
124:            - textbox "Body" [ref=e15]
159:  20 |   const question = page.getByRole('dialog', { name: 'Discard changes?' });
174:  35 |   page.once('dialog', async (d) => {
13:    <React.StrictMode>
15:    </React.StrictMode>,
````
</details>

**29. Bash** 
````
cat > e2e/tests/zz-tmp2.spec.ts <<'E'
import { test } from '@playwright/test';

test('probe', async ({ page }) => {
  await page.goto('/app/discussions');
  const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
  const state = async (label: string) => {
    await page.waitForTimeout(800);
    console.log(label, await page.locator('[role=dialog] h2').allTextContents());
  };
  const reset = async () => { await page.goto('/app/discussions'); await open(); };

  await open(); await page.keyboard.press('Escape'); await state('plain escape');
  await reset(); await page.getByLabel('Title').fill('x'); await state('typed');
  await page.getByLabel('Title').fill(''); await state('cleared');
  await page.keyboard.press('Escape'); await state('after escape');
  await reset(); await page.getByLabel('Title').pressSequentially('x'); await page.getByLabel('Title').press('Backspace');
  await page.keyboard.press('Escape'); await state('backspace');
  await reset(); await page.getByLabel('Title').fill('x'); await page.keyboard.press('Escape'); await state('q');
  await page.getByRole('button', { name: 'Discard' }).click(); await state('discarded');
  await open(); await page.keyboard.press('Escape'); await state('escape after discard');
});
E
timeout 200 yarn playwright test -c pw.tmp.config.ts zz-tmp2 --reporter=line --workers=1 2>&1 | tail -20
````
<details><summary>result, 460 chars</summary>

````
[1A[2K[2/2] [chromium] › e2e/tests/zz-tmp2.spec.ts:3:1 › probe
[1A[2K[chromium] › e2e/tests/zz-tmp2.spec.ts:3:1 › probe
plain escape []

[1A[2Ktyped [ [32m'Create Discussion'[39m ]

[1A[2Kcleared [ [32m'Create Discussion'[39m ]

[1A[2Kafter escape []

[1A[2Kbackspace []

[1A[2Kq [ [32m'Create Discussion'[39m, [32m'Discard changes?'[39m ]

[1A[2Kdiscarded []

[1A[2Kescape after discard []

[1A[2K  2 passed (21.1s)
Done in 21.60s.
````
</details>

**30. Bash** 
````
python3 - <<'E'
p='src/components/ui/form/form-drawer.tsx'; s=open(p).read()
a='''  React.useEffect(() => {
    if (isDone && wasSent.current) {'''
assert a in s
s=s.replace(a,'''  // the last change may have been undone just before the user closed the form
  React.useEffect(() => {
    if (isClosing && !isDirty) finish();
  }, [isClosing, isDirty, finish]);

'''+a)
open(p,'w').write(s)
E
rm e2e/tests/zz-tmp2.spec.ts; timeout 250 yarn playwright test -c pw.tmp.config.ts --reporter=line --workers=1 2>&1 | grep -E 'passed|failed|Error|^\s+>' | head -20
````
<details><summary>result, 405 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed
    Error: element(s) not found
    > 56 |   await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md
[1A[2K  1 failed
  3 passed (42.2s)
error Command failed with exit code 1.
````
</details>

The cleared form closes now. The script then stopped after Publish, at the last step.


**31. Bash** 
````
sed -n '/Page snapshot/,/```$/p' test-results/*zz-tmp*/error-context.md | head; grep -nE 'Publish|Draft|Comment|heading|row|alert|Error' test-results/*zz-tmp*/error-context.md | head -30
````
<details><summary>result, 1438 chars</summary>

````
# Page snapshot

```yaml
- generic [ref=e2]:
  - generic [ref=e3]:
    - img [ref=e5]
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
      - img [ref=e54]
  - alert "Error" [ref=e103]:
    - generic [ref=e104]:
9:- Name: tests/zz-tmp.spec.ts >> drafts and discard in a real browser
12:# Error details
15:Error: expect(locator).toBeVisible() failed
17:Locator: getByRole('button', { name: 'Create Comment' })
20:Error: element(s) not found
24:  - waiting for getByRole('button', { name: 'Create Comment' })
36:  - alert "Error" [ref=e103]:
40:        - paragraph [ref=e111]: Error
41:        - paragraph [ref=e112]: Network Error
72:          - heading "Secret plan" [level=1] [ref=e151]
74:            - text: December 24, 2026 1:04 AMDraft
78:                - button "Publish" [ref=e157] [cursor=pointer]:
79:                  - generic [ref=e158]: Publish
91:  3  | test('drafts and discard in a real browser', async ({ page }) => {
99:  11 |   await expect(page.getByRole('row', { name: /Secret plan ?Draft/ })).toBeVisible();
102:  14 |   await expect(page.getByRole('button', { name: 'Publish' })).toBeVisible();
143:  55 |   await page.getByRole('button', { name: 'Publish' }).click();
144:> 56 |   await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
145:     |                                                                      ^ Error: expect(locator).toBeVisible() failed
````
</details>

A "Network Error" after the cancelled reload. I suspect MSW, not the app code: it may switch mocking off on `beforeunload`, even when the reload is then cancelled. Checking its source.


**32. Bash** 
````
grep -n -B3 -A12 'beforeunload' node_modules/msw/lib/browser/index.mjs | head -60; grep -n -A14 'CLIENT_CLOSED' public/mockServiceWorker.js; cat src/testing/mocks/index.ts src/testing/mocks/browser.ts; grep version node_modules/msw/package.json | head -1
````
<details><summary>result, 1584 chars</summary>

````
1115-      }
1116-      context.worker = worker;
1117-      context.registration = registration;
1118:      context.events.addListener(window, "beforeunload", () => {
1119-        if (worker.state !== "redundant") {
1120-          context.workerChannel.send("CLIENT_CLOSED");
1121-        }
1122-        window.clearInterval(context.keepAliveInterval);
1123-      });
1124-      await checkWorkerIntegrity(context).catch((error2) => {
1125-        devUtils7.error(
1126-          "Error while checking the worker script integrity. Please report this on GitHub (https://github.com/mswjs/msw/issues), including the original error below."
1127-        );
1128-        console.error(error2);
1129-      });
1130-      context.keepAliveInterval = window.setInterval(
75:    case 'CLIENT_CLOSED': {
76-      activeClientIds.delete(clientId)
77-
78-      const remainingClients = allClients.filter((client) => {
79-        return client.id !== clientId
80-      })
81-
82-      // Unregister itself when there are no more clients
83-      if (remainingClients.length === 0) {
84-        self.registration.unregister()
85-      }
86-
87-      break
88-    }
89-  }
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
import { setupWorker } from 'msw/browser';

import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
  "version": "2.2.14",
````
</details>

**33. Bash** 
````
rm e2e/tests/zz-tmp.spec.ts && python3 - <<'E'
p='src/testing/mocks/index.ts'; s=open(p).read()
a='    return worker.start();\n'
assert a in s
s=s.replace(a,'''    // the worker switches mocking off as soon as a page is about to unload. A
    // form with changes can cancel that, and then has to be able to send them
    window.addEventListener('beforeunload', (event) => {
      // runs only if the page is still there
      window.setTimeout(async () => {
        if (!event.defaultPrevented) return;
        worker.stop();
        await worker.start();
      });
    });
    return worker.start();
''')
open(p,'w').write(s)
E
cat > e2e/tests/drafts.spec.ts <<'E'
import { test, expect } from '@playwright/test';

test('drafts, and typed text survives wrong clicks', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Body').fill('secret body');
  await page.getByLabel('Title').fill('Secret plan');
  // Enter saves a draft, it does not publish
  await page.getByLabel('Title').press('Enter');
  await expect(
    page.getByRole('row', { name: /Secret plan ?Draft/ }),
  ).toBeVisible();

  await page.getByRole('link', { name: 'View' }).click();
  await expect(page.getByRole('button', { name: 'Publish' })).toBeVisible();

  const question = page.getByRole('dialog', { name: 'Discard changes?' });
  const openEditor = () =>
    page.getByRole('button', { name: 'Update Discussion' }).click();

  // Back with a changed form
  await openEditor();
  await page.getByLabel('Title').fill('Changed');
  await page.goBack();
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Changed');

  // a click outside, then Escape in the question
  await page.mouse.click(10, 300);
  await expect(question).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(question).toBeHidden();

  // a cancelled reload leaves a form that can still be sent
  const warning = page.waitForEvent('dialog');
  await page.evaluate(() => {
    setTimeout(() => window.location.reload());
  });
  const dialog = await warning;
  expect(dialog.type()).toBe('beforeunload');
  await dialog.dismiss();
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByRole('heading', { name: 'Changed' })).toBeVisible();

  await openEditor();
  await page.getByLabel('Title').fill('Thrown away');
  await page.goBack();
  await question.getByRole('button', { name: 'Discard' }).click();
  await page.waitForURL('/app/discussions');

  // a form that was cleared again closes without asking
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('x');
  await page.getByLabel('Title').fill('');
  await page.keyboard.press('Escape');
  await expect(page.getByLabel('Title')).toBeHidden();
  await expect(question).toBeHidden();

  await page.getByRole('
... [415 more characters]
````
<details><summary>result, 334 chars</summary>

````
    Error: locator.click: Test timeout of 30000ms exceeded.
    > 25 |   await question.getByRole('button', { name: 'Keep editing' }).click();
    Error Context: test-results/tests-drafts-drafts-and-typed-text-survives-wrong-clicks-chromium/error-context.md
[1A[2K  1 failed
  3 passed (58.8s)
error Command failed with exit code 1.
````
</details>

**34. Bash** 
````
sed -n '/Call log/,+20p;/Page snapshot/,+60p' test-results/*drafts*/error-context.md | head -80
````
<details><summary>result, 2897 chars</summary>

````
Call log:
  - waiting for getByRole('dialog', { name: 'Discard changes?' }).getByRole('button', { name: 'Keep editing' })

```

# Page snapshot
# Page snapshot


```yaml
```yaml
- generic [ref=e2]:
- generic [ref=e2]:
  - generic [ref=e3]:
  - generic [ref=e3]:
    - img [ref=e5]
    - img [ref=e5]
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
      - img [ref=e54]
      - img [ref=e54]
  - generic [ref=e102]:
  - generic [ref=e102]:
    - complementary [ref=e103]:
    - complementary [ref=e103]:
      - navigation [ref=e104]:
      - navigation [ref=e104]:
        - link "Workflow Bulletproof React" [ref=e106] [cursor=pointer]:
        - link "Workflow Bulletproof React" [ref=e106] [cursor=pointer]:
          - /url: /
          - /url: /
          - img "Workflow" [ref=e107]
          - img "Workflow" [ref=e107]
          - generic [ref=e108]: Bulletproof React
          - generic [ref=e108]: Bulletproof React
        - link "Dashboard" [ref=e109] [cursor=pointer]:
        - link "Dashboard" [ref=e109] [cursor=pointer]:
          - /url: /app
          - img [ref=e110]
          - text: Dashboard
        - link "Discussions" [ref=e113] [cursor=pointer]:
          - /url: /app/discussions
          - img [ref=e114]
          - text: Discussions
        - link "Users" [ref=e116] [cursor=pointer]:
          - /url: /app/users
          - img [ref=e117]
          - text: Users
    - generic [ref=e122]:
      - banner [ref=e123]:
        - button "Open user menu" [ref=e124] [cursor=pointer]:
          - generic [ref=e125]:
            - generic [ref=e126]: Open user menu
            - img [ref=e127]
      - main [ref=e130]:
        - generic [ref=e131]:
          - heading "Discussions" [level=1] [ref=e133]
          - generic [ref=e134]:
            - generic [ref=e135]:
              - generic [ref=e136]:
                - generic [ref=e137]:
                  - generic [ref=e138]: Search discussions
                  - searchbox "Search discussions" [ref=e139]
                - generic [ref=e140]:
                  - generic [ref=e141]: Sort by
                  - combobox "Sort by" [ref=e142]:
                    - option "Newest first" [selected]
                    - option "Oldest first"
                    - option "Title A–Z"
              - button "Create Discussion" [ref=e144] [cursor=pointer]:
                - img [ref=e146]
                - generic
... [397 more characters]
````
</details>

**35. Bash** 
````
sed -i "s|^\( *\)await page.goBack();|\1// no person is faster than the form noticing the change\n\1await page.waitForTimeout(200);\n\1await page.goBack();|" e2e/tests/drafts.spec.ts && timeout 280 yarn playwright test -c pw.tmp.config.ts drafts --repeat-each=5 --reporter=line --workers=2 2>&1 | grep -E 'passed|failed|flaky|Error:|^\s+>' | head -20
````
<details><summary>result, 721 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed
    Error: element(s) not found
    > 45 |   await expect(page.getByRole('heading', { name: 'Changed' })).toBeVisible();
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed
    Error: element(s) not found
    > 45 |   await expect(page.getByRole('heading', { name: 'Changed' })).toBeVisible();
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed
    Error: element(s) not found
    > 45 |   await expect(page.getByRole('heading', { name: 'Changed' })).toBeVisible();
[1A[2K  3 failed
  3 passed (40.6s)
error Command failed with exit code 1.
````
</details>

**36. Bash** 
````
grep -n -A8 "case 'KEEPALIVE_REQUEST'\|case 'MOCK_ACTIVATE'" public/mockServiceWorker.js | head -20 && python3 - <<'E'
p='src/testing/mocks/index.ts'; s=open(p).read()
a=s.index("    // the worker switches"); b=s.index("    return worker.start();\n",a)
s=s[:a]+'''    // the worker switches mocking off for a page as soon as it is about to
    // unload. A form with changes can cancel that, and then has to be able to
    // send them
    window.addEventListener('beforeunload', (event) => {
      // runs only if the page is still there
      window.setTimeout(() => {
        const { controller } = navigator.serviceWorker;
        if (!event.defaultPrevented || !controller) return;
        controller.postMessage('MOCK_ACTIVATE');
        window.setInterval(
          () => controller.postMessage('KEEPALIVE_REQUEST'),
          5000,
        );
      });
    });
'''+s[b:]
open(p,'w').write(s)
E
timeout 280 yarn playwright test -c pw.tmp.config.ts drafts --repeat-each=8 --reporter=line --workers=2 2>&1 | grep -E 'passed|failed|flaky|Error:|^\s+>' | head -20
````
<details><summary>result, 452 chars</summary>

````
42:    case 'KEEPALIVE_REQUEST': {
43-      sendToClient(client, {
44-        type: 'KEEPALIVE_RESPONSE',
45-      })
46-      break
47-    }
48-
49-    case 'INTEGRITY_CHECK_REQUEST': {
50-      sendToClient(client, {
--
60:    case 'MOCK_ACTIVATE': {
61-      activeClientIds.add(clientId)
62-
63-      sendToClient(client, {
64-        type: 'MOCKING_ENABLED',
65-        payload: true,
66-      })
67-      break
68-    }
[1A[2K  9 passed (57.3s)
````
</details>

The browser test passed 8 of 8 repeats. Now I'll record the reload finding in the graph, then run the full suite, e2e and graph checks together.


**37. Bash** 
````
cd /work/bulletproof-react && python3 - <<'E'
import json
def edit(p,f):
    d=json.load(open(p)); f(d); json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
e2e={"command":"cd apps/react-vite && yarn playwright test drafts"}
def leave(d):
    d['constraints'].append('A reload that the user cancels leaves a working form: with the mocked API (MSW), which switches itself off before an unload, mocking is switched on again so that the form can still be sent.')
    d['verification'].append(dict(e2e,asserts=['after a cancelled reload the changed form can still be sent']))
edit('specgraph/nodes/behaviors/FORM-LEAVE.json',leave)
def ui(d):
    d['verification'].append(dict(e2e,asserts=['in a real browser, Enter saves a draft that can then be published']))
edit('specgraph/nodes/behaviors/DRAFT-UI.json',ui)
E
ursus fmt; ursus check --strict
cd apps/react-vite
timeout 250 yarn playwright test -c pw.tmp.config.ts --reporter=line --workers=2 2>&1 | grep -E 'passed|failed|flaky|Error' | head; rm -rf pw.tmp.config.ts test-results playwright-report e2e/.auth
yarn vitest run 2>&1 | grep -E 'Test Files|Tests '; yarn check-types 2>&1 | tail -1; yarn lint 2>&1 | tail -1; npx eslint e2e src/testing/mocks/index.ts 2>&1 | tail -15; npx prettier --check src e2e .storybook 2>&1 | tail -5
cd ../..; git status --short | grep -v specgraph
ursus context DOM-DRAFT API-DRAFT DRAFT-API-HIDE DRAFT-API-WRITE DRAFT-UI DRAFT-SIGNOUT FORM-CLOSE FORM-LEAVE | sed -n '/Shared rules/,$p'
````
<details><summary>result, 2862 chars</summary>

````
formatted nodes/behaviors/DRAFT-UI.json
formatted nodes/behaviors/FORM-LEAVE.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
[1A[2K  4 passed (28.3s)
 Test Files  26 passed (26)
      Tests  100 passed (100)
Done in 4.35s.
Done in 11.06s.

Oops! Something went wrong! :(

ESLint: 8.57.0

No files matching the pattern "e2e" were found.
Please check for typing mistakes in the pattern.

Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
 M apps/react-vite/.storybook/preview.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/layouts/dashboard-layout.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/form.tsx
 M apps/react-vite/src/features/comments/components/create-comment.tsx
 M apps/react-vite/src/features/discussions/api/create-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/features/discussions/components/update-discussion.tsx
 M apps/react-vite/src/features/users/components/update-profile.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/testing/mocks/index.ts
 M apps/react-vite/src/types/api.ts
?? apps/react-vite/e2e/tests/drafts.spec.ts
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? apps/react-vite/src/components/layouts/__tests__/
?? apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
?? apps/react-vite/src/components/ui/form/form-drawer-context.ts
?? apps/react-vite/src/components/ui/form/unsaved-changes-guard.tsx
?? apps/react-vite/src/features/discussions/api/publish-discussion.ts
?? apps/react-vite/src/features/discussions/components/draft-badge.tsx
?? apps/react-vite/src/features/discussions/components/publish-discussion.tsx
?? apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? apps/react-vite/src/testing/mocks/handlers/discussion-access.ts
Shared rules, which bind every node above: POL-DISC-CODE, POL-DRAFT-PRIVATE, POL-KEEP-TEXT, POL-QUIET

# Groups these nodes are in

## DRAFT [feature]: Discussion drafts

Preparing a discussion priva
... [362 more characters]
````
</details>

**38. Bash** 
````
python3 - <<'E'
import json
def edit(p,f):
    d=json.load(open(p)); f(d); json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
def dom(d):
    a='Decided for the owner: a draft needs a title and a body, like any discussion.'
    assert a in d['statement']
    d['statement']=d['statement'].replace(a,'Decided for the owner: the form asks a draft for a title and a body, like any discussion.')
edit('specgraph/nodes/domains/DOM-DRAFT.json',dom)
T='cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
edit('specgraph/nodes/behaviors/DISC-FRESH.json',lambda d:d['verification'].append({"command":T,"asserts":["after publishing, the list loses the Draft mark"]}))
edit('specgraph/nodes/behaviors/DRAFT-UI.json',lambda d:d['verification'][0]['asserts'].append('Save as draft with empty fields asks for them and stores nothing'))
E
cd apps/react-vite && cat >> src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx <<'E'

test('Save as draft asks for title and body', async () => {
  user = await createUser({ role: 'ADMIN' });
  await renderApp(<DiscussionsRoute />, { user });
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Discussion' }),
  );
  await userEvent.click(screen.getByText('Save as draft'));

  expect(await screen.findAllByRole('alert', { name: 'Required' })).toHaveLength(
    2,
  );
  expect(stored()).toEqual([]);
});

test('the list is current after publishing', async () => {
  user = await createUser({ role: 'ADMIN' });
  await createDiscussion({
    title: 'Delicate',
    teamId: user.teamId,
    authorId: user.id,
    draft: true,
  });
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    clientLoader,
    routes: [
      {
        path: '/app/discussions/:discussionId',
        element: <DiscussionRoute />,
      },
    ],
  });
  const wait = { timeout: 4000 };
  expect(await screen.findByText('Draft', {}, wait)).toBeInTheDocument();

  await userEvent.click(screen.getByRole('link', { name: 'View' }));
  await userEvent.click(
    await screen.findByRole('button', { name: 'Publish' }, wait),
  );
  await screen.findByRole('button', { name: 'Create Comment' }, wait);
  await act(() => router.navigate('/app/discussions'));

  expect(
    await screen.findByRole('button', { name: 'Pin' }, wait),
  ).toBeInTheDocument();
  expect(screen.queryByText('Draft')).not.toBeInTheDocument();
}, 15000);
E
sed -i "s/^import {\n  createDiscussion,/&/; s/^  createDiscussion,\n/&/; 0,/  createDiscussion,/s//  act,\n  createDiscussion,/; s/^import DiscussionsRoute from '..\/discussions';/import DiscussionsRoute, { clientLoader } from '..\/discussions';/" src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
npx prettier --write src/app >/dev/null; yarn vitest run 2>&1 | grep -E '×|Test Files|Tests |Error:'; yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -6
# the lis
... [405 more characters]
````
<details><summary>result, 2442 chars</summary>

````
 Test Files  26 passed (26)
      Tests  102 passed (102)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.18s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 15.02s.
   × a draft page offers Publish instead of comments 4468ms
   × the list is current after publishing 4705ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
      Tests  2 failed | 4 passed (6)
?? src/features/discussions/api/publish-discussion.ts
formatted nodes/behaviors/DISC-FRESH.json
formatted nodes/domains/DOM-DRAFT.json
formatted nodes/behaviors/DRAFT-UI.json
3 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-KEEP-TEXT, POL-QUIET, DOM-DRAFT, API-DRAFT, DRAFT-API-HIDE, DRAFT-API-WRITE, DRAFT-UI, DRAFT-SIGNOUT, FORM-CLOSE, FORM-LEAVE
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN, DISC-API-LIST
DISC-SEARCH	Search box filters the list after typing pauses	via DISC-API-LIST
DISC-SORT	Sort select orders the list	via DISC-API-LIST
DISC-EMPTY	A search with no matches offers to clear it	via DISC-API-LIST
DISC-LINKS	A shared address opens the same view and paging keeps it	via DISC-API-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
DEC-DISC-URL	The address holds the list state	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
POL-DRAFT-PRIVATE	Nobody but the author learns that a draft exists	binds DISC, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-KEEP-TEXT	Nobody loses what they have typed	binds DISC, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-QUIET	No new messages about success	binds DISC, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
````
</details>

Both tests catch a publish that doesn't refresh. Now the work log, the commit and the sync check.


**39. Bash** 
````
cat > /work/handoff/worklog.md <<'E'
# Work log: drafts

- **Graph had no product root** (minor). The new rules ("from now on", "every form", privacy) bind the whole app, but the only feature was `DISC`. Wanted: a place to constrain. Added root `APP` containing `DISC`, `DRAFT`, `FORMS`, and moved `POL-DISC-CODE` (retitled) to constrain it.
- **react-hook-form `isDirty` without `defaultValues`** (minor). A typed and cleared field stayed "changed". `Form` now takes the values at opening as the base.
- **A test of mine passed although the behavior was broken** (minor). `queryByRole` does not see a drawer hidden behind the modal question, so "form is gone" was true while it was still there. Now asserts question and field.
- **Mock database is not emptied between tests** of one file (minor). `resetDb` only clears localStorage. Tests filter by team.
- **`npx prettier --write src` rewrote `src/index.css`**, which was not formatted before (minor). Reverted; `prettier --check` still warns about it.
- **Playwright's headless shell is not installed** (minor). `yarn playwright test` fails at launch here. Ran with a temporary config pointing at `/opt/pw-browsers/chromium`, deleted afterwards.
- **MSW switches mocking off on `beforeunload`, also when the reload is cancelled** (major). Found only in the real browser: after "stay on page" every request gave `Network Error`, so the kept text could not be sent. `stop()`/`start()` was flaky; `src/testing/mocks/index.ts` now sends `MOCK_ACTIVATE` to the worker.
- **A scripted Escape or Back can arrive before the form has noticed a change** (minor). One case left the form stuck as "closing" (fixed in `FormDrawer`); the e2e test waits 200 ms before Back.
E
cd /work/bulletproof-react && git add -A && git status --short | grep -vE 'specgraph|src/|e2e/|storybook'; git commit -q -F - <<'E'
feat(react-vite): discussion drafts and protection of typed text

- Create form has "Save as draft"; drafts are marked, can be published,
  edited and deleted, but not pinned or commented on.
- A draft is invisible to everyone but its author: lists, totals and every
  request by id answer as for a missing discussion; the browser cache is
  dropped on sign-out.
- Closing or leaving a changed form asks "Discard changes?".
- MSW is switched on again after a cancelled reload.
- Graph: root APP, features DRAFT and FORMS, app-wide policies.

Open decisions:
- Enter in the Title field saves a draft; alternative: publish as before (DRAFT-UI)
- No confirmation before Publish; alternative: ask first (DRAFT-UI)
- A draft needs title and body in the form; alternative: allow incomplete drafts (DOM-DRAFT)
- PATCH, DELETE and POST /comments answer 404 for a discussion the caller cannot see; before: 200 with null, or a stored comment (API-DRAFT)
- Publishing a published discussion is a 200 without change; alternative: 400 (API-DRAFT)
- Signing out drops cached data; alternative: key caches by user (DRAFT-SIGNOUT)
- Leaving by Back, reload or tab close 
... [467 more characters]
````
<details><summary>result, 103 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 Test Files  26 passed (26)
      Tests  102 passed (102)
````
</details>

Drafts and the "Discard changes?" protection are built in `apps/react-vite`, with the graph updated, in one commit.

**What you get**
- **Drafts:** "Save as draft" next to "Submit", "Draft" in the list row, and "Publish" on the draft's page. Publishing sets the creation date to that moment. Drafts can be edited and deleted, but not pinned or commented on.
- **Privacy:** for everyone but the author, a draft is missing from lists and totals, and every request for it gets the same answer as for a discussion that doesn't exist. Signing out also clears cached data, so the next user in that tab doesn't see it.
- **Lost text:** every closable form asks before discarding changes, whether you use Close, the X, Escape, a click outside or the Back button. Reload and tab close show the browser's own warning.
- **Messages:** saving a draft and publishing show no success message.

In a real browser I found that cancelling a reload silently switched off the mocked API, so the text you had kept could no longer be sent. That is fixed.

**Decisions I made for you**
- **Enter in the Title field saves a draft** instead of publishing as before, because publishing can't be undone.
- **Publish asks for no confirmation.**
- **The form requires a title and body** for drafts too.
- **Login and register don't ask** before you leave them, since they can't be closed.
- **Editing or deleting a draft** still shows the existing "Updated" or "Deleted" message.
- **Missing discussions:** editing, deleting or commenting on one you can't see now returns 404. Before, it returned an empty success or stored the comment.
- **Form fields are locked** while the form is being sent.

The commit message and the graph record these and a few smaller ones.

**Checks**
- **Tests:** 102 of 102 Vitest tests pass.
- **Types and lint:** `check-types` and `lint` are clean. Prettier still flags `src/index.css`, which I didn't change.
- **Browser:** the Playwright run passed 4 of 4, including a new `drafts.spec.ts`. I had to point it at the preinstalled Chromium with a temporary config, which I removed.
- **Graph:** `ursus check --strict` and `ursus sync` pass.

**Before you rely on the privacy rule:** the mock's login token is unsigned and can be forged, so anyone could pose as the author. Mock drafts also sit readable in the browser's local storage. A real backend has to enforce privacy itself.

The work log is in `/work/handoff/worklog.md`.
