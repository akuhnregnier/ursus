# 3 / s1


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline|head -5; git status --short; ursus --help
````
<details><summary>result, 17286 chars</summary>

````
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [14786 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 18270 chars</summary>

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
... [15770 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e | head -200
````
<details><summary>result, 10098 chars</summary>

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
... [7598 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,teams,users,auth}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 24511 chars</summary>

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

... [22011 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts
````
<details><summary>result, 17302 chars</summary>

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
... [14802 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/{api,components}/* features/comments/{api,components}/*
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/7751eb2a-6761-4151-a9be-a9c4de471ddf/tool-results/bw38pn0c8.txt

Preview (start and end):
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

[… 31.6KB omitted …]
          />
        )}
      </Form>
    </FormDrawer>
  );
};
import { Trash } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';

import { useDeleteComment } from '../api/delete-comment';

type DeleteCommentProps = {
  id: string;
  discussionId: string;
};

export const DeleteComment = ({ id, discussionId }: DeleteCommentProps) => {
  const { addNotification } = useNotifications();
  const deleteCommentMutation = useDeleteComment({
    discussionId,
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Comment Deleted',
        });
      },
    },
  });

  return (
    <ConfirmationDialog
      isDone={deleteCommentMutation.isSuccess}
      icon="danger"
      title="Delete Comment"
      body="Are you sure you want to delete this comment?"
      triggerButton={
        <Button
          variant="destructive"
          size="sm"
          icon={<Trash className="size-4" />}
        >
          Delete Comment
        </Button>
      }
      confirmButton={
        <Button
          isLoading={deleteCommentMutation.isPending}
          type="button"
          variant="destructive"
          onClick={() => deleteCommentMutation.mutate({ commentId: id })}
        >
          Delete Comment
        </Button>
      }
    />
  );
};
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/* features/users/api/update-profile.ts features/auth/components/*form.tsx app/router.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,profile,users,root}.tsx components/layouts/dashboard-layout.tsx app/provider.tsx
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/7751eb2a-6761-4151-a9be-a9c4de471ddf/tool-results/ba42umfpo.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts app/routes/app/discussions/__tests__/{discussions.test,discussion.test}.tsx app/routes/app/discussions/__tests__/discussions-page.tsx components/ui/form/__tests__/form.test.tsx lib/api-client.ts lib/react-query.ts lib/authorization.tsx; cat ../e2e/tests/*.ts
````
<details><summary>result, 24423 chars</summary>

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
... [21923 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/api/{create-discussion,delete-discussion,get-discussion,get-discussions,update-discussion,pin-discussion}.ts
````
<details><summary>result, 6467 chars</summary>

````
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
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteDiscussion,
  });
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${dis
... [3967 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/components/{create,discussion-view,discussions-list,update,pin}*.tsx discussions/components/discussions-filters.tsx discussions/hooks/*
````
<details><summary>result, 16765 chars</summary>

````
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import {
  createDiscussionInputSchema,
  useCreateDiscussion,
} from '../api/create-discussion';

export const CreateDiscussion = () => {
  const { addNotification } = useNotifications();
  const createDiscussionMutation = useCreateDiscussion({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <FormDrawer
        isDone={createDiscussionMutation.isSuccess}
        triggerButton={
          <Button size="sm" icon={<Plus className="size-4" />}>
            Create Discussion
          </Button>
        }
        title="Create Discussion"
        submitButton={
          <Button
            form="create-discussion"
            type="submit"
            size="sm"
            isLoading={createDiscussionMutation.isPending}
          >
            Submit
          </Button>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values) => {
            createDiscussionMutation.mutate({ data: values });
          }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (
            <>
              <Input
                label="Title"
                error={formState.errors['title']}
                registration={register('title')}
              />

              <Textarea
                label="Body"
                error={formState.errors['body']}
                registration={register('body')}
              />
            </>
          )}
        </Form>
      </FormDrawer>
    </Authorization>
  );
};
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

export const DiscussionView = ({ discussionId }: { discussionId: string }) => {
  const discussionQuery = useDiscussion({
    discussionId,
  });

  if (discussionQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center ju
... [14265 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{comments,create-comment,comments-list}.tsx features/comments/api/create-comment.ts
````
<details><summary>result, 6369 chars</summary>

````
import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
};

export const Comments = ({ discussionId }: CommentsProps) => {
  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <h3 className="text-xl font-bold">Comments:</h3>
        <CreateComment discussionId={discussionId} />
      </div>
      <CommentsList discussionId={discussionId} />
    </div>
  );
};
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';

import {
  useCreateComment,
  createCommentInputSchema,
} from '../api/create-comment';

type CreateCommentProps = {
  discussionId: string;
};

export const CreateComment = ({ discussionId }: CreateCommentProps) => {
  const { addNotification } = useNotifications();
  const createCommentMutation = useCreateComment({
    discussionId,
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Comment Created',
        });
      },
    },
  });

  return (
    <FormDrawer
      isDone={createCommentMutation.isSuccess}
      triggerButton={
        <Button size="sm" icon={<Plus className="size-4" />}>
          Create Comment
        </Button>
      }
      title="Create Comment"
      submitButton={
        <Button
          isLoading={createCommentMutation.isPending}
          form="create-comment"
          type="submit"
          size="sm"
          disabled={createCommentMutation.isPending}
        >
          Submit
        </Button>
      }
    >
      <Form
        id="create-comment"
        onSubmit={(values) => {
          createCommentMutation.mutate({
            data: values,
          });
        }}
        schema={createCommentInputSchema}
        options={{
          defaultValues: {
            body: '',
            discussionId: discussionId,
          },
        }}
      >
        {({ register, formState }) => (
          <Textarea
            label="Body"
            error={formState.errors['body']}
            registration={register('body')}
          />
        )}
      </Form>
    </FormDrawer>
  );
};
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/comp
... [3869 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/update-profile.tsx features/users/components/users-list.tsx features/users/api/update-profile.ts features/auth/components/*form.tsx
````
<details><summary>result, 10027 chars</summary>

````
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
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
impo
... [7527 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,profile}.tsx app/routes/auth/*.tsx components/layouts/dashboard-layout.tsx components/layouts/auth-layout.tsx app/provider.tsx lib/auth.tsx; ls components/ui/form; cat components/ui/form/{switch,select}.tsx
````
<details><summary>result, 26343 chars</summary>

````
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
            import('./routes/app/discussions/discussions').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.discussion.path,
          lazy: () =>
            import('./routes/app/discussions/discussion').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.users.path,
          lazy: () => import('./routes/app/users').then(convert(queryClient)),
        },
        {
          path: paths.app.profile.path,
          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
        },
        {
          path: paths.app.dashboard.path,
          lazy: () =>
            import('./routes/app/dashboard').then(convert(queryClient)),
        },
      ],
    },
    {
      path: '*',
      lazy: () => import('./routes/not-found').then(convert(queryClient)),
    },
  ]);

export const AppRouter = () => {
  const queryClient = useQueryClient();

  const router = useMemo(() => createAppRouter(queryClient), [queryClient]);

  return <RouterProvider router={router} />;
};
import { QueryClient 
... [23843 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/form/form.stories.tsx | grep -n FormDrawer; ls .storybook; cat .storybook/preview*; grep -rn "FormDrawer\|useBlocker" src --include=*.tsx -l; cat src/components/ui/notifications/notifications-store.ts; cat src/components/ui/table/table.tsx src/components/ui/table/pagination.tsx | head -60; cat src/app/routes/app/root.tsx src/components/layouts/content-layout.tsx; cat .eslintrc.cjs | head -80
````
<details><summary>result, 6403 chars</summary>

````
7:import { FormDrawer } from './form-drawer';
72:export const AsFormDrawer: Story = {
74:    <FormDrawer
85:    </FormDrawer>
main.ts
preview.tsx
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
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form.stories.tsx
src/features/comments/components/create-comment.tsx
src/features/discussions/components/update-discussion.tsx
src/features/discussions/components/create-discussion.tsx
src/features/users/components/update-profile.tsx
import { nanoid } from 'nanoid';
import { create } from 'zustand';

export type Notification = {
  id: string;
  type: 'info' | 'warning' | 'success' | 'error';
  title: string;
  message?: string;
};

type NotificationsStore = {
  notifications: Notification[];
  addNotification: (notification: Omit<Notification, 'id'>) => void;
  dismissNotification: (id: string) => void;
};

export const useNotifications = create<NotificationsStore>((set) => ({
  notifications: [],
  addNotification: (notification) =>
    set((state) => ({
      notifications: [
        ...state.notifications,
        { id: nanoid(), ...notification },
      ],
    })),
  dismissNotification: (id) =>
    set((state) => ({
      notifications: state.notifications.filter(
        (notification) => notification.id !== id,
      ),
    })),
}));
import { ArchiveX } from 'lucide-react';
import * as React from 'react';

import { BaseEntity } from '@/types/api';
import { cn } from '@/utils/cn';

import { TablePagination, TablePaginationProps } from './pagination';

const TableElement = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div className="relative w-full overflow-auto">
    <table
      ref={ref}
      className={cn('w-full caption-bottom text-sm', className)}
      {...props}
    />
  </div>
));
TableElement.displayName = 'Table';

const TableHeader = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <thead ref={ref} className={cn('[&_tr]:border-b', className)} {...props} />
));
TableHeader.displayName = 'TableHeader';

const TableBody = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionEl
... [3903 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react; ursus context DISC-API-WRITE DISC-API-LIST DISC-API-PIN DISC-FRESH --checks; ursus new --help; ursus edit --help
````
<details><summary>result, 6121 chars</summary>

````
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts
  for DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts
  for DISC-API-LIST, API-DISC-LIST, DOM-DISC-LIST
  - call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1
  - a term like `.*` matches only literally
  - a term found only in a body does not match
  - surrounding spaces in q are ignored
  - newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders
  - a pinned discussion that is last in the sort comes first on page 1 and is absent when it does not match
  - total and totalPages count matches
  - another team's discussions never appear
  - equal titles are ordered newest first
  - two pinned discussions follow the chosen sort among themselves
  - a page past the end returns empty data with the true meta
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
  for DISC-API-PIN, DOM-DISC-PIN, API-DISC-PIN
  - admin pins and unpins and GET reflects it
  - fourth pin is 400 with `You can pin at most 3 discussions` and stays unpinned
  - re-pinning with 3 pinned succeeds
  - after unpinning or deleting one a new pin succeeds
  - another team's pins do not count
  - USER gets 403 for both methods
  - another team's discussion is 404
  - signed out is 401
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
  for DISC-FRESH
  - with one shared queryClient / running app: load the list, edit a title via the update flow or useUpdateDiscussion, show the list again within 60 s and assert the new title
  - delete the only discussion on page 2 of a search and assert page 1 rows and no page parameter
  - create while sorted by title and assert it appears in place

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  # DEC-DISC-URL
Create a node 
... [3621 more characters]
````
</details>

I've read the graph, the skills and the code. Next I'll check the graph's structure, then write the spec nodes before the code.


**16. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ursus check --strict; ursus lint; cat /opt/ursus/docs/node-types.md | head -80; cat /opt/ursus/docs/constraints.md; ursus show POL-DISC-CODE DISC --checks; cat apps/react-vite/node_modules/react-query-auth/dist/*.js | head -60; cat apps/react-vite/src/components/ui/button/button.tsx | sed -n 40,80p
````
<details><summary>result, 17348 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "DISC",
      "path": "nodes/features/DISC.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DISC-CODE",
      "path": "nodes/policies/POL-DISC-CODE.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-DISC-LIST",
      "path": "nodes/domains/DOM-DISC-LIST.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-DISC-PIN",
      "path": "nodes/domains/DOM-DISC-PIN.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-LIST",
      "path": "nodes/api_contracts/API-DISC-LIST.json",
      "expectedType": "api_contract"
    },
    {
      "id": "API-DISC-PIN",
      "path": "nodes/api_contracts/API-DISC-PIN.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DEC-DISC-URL",
      "path": "nodes/decisions/DEC-DISC-URL.json",
      "expectedType": "decision"
    },
    {
      "id": "DISC-API-LIST",
      "path": "nodes/behaviors/DISC-API-LIST.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-PIN",
      "path": "nodes/behaviors/DISC-API-PIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-WRITE",
      "path": "nodes/behaviors/DISC-API-WRITE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SEARCH",
      "path": "nodes/behaviors/DISC-SEARCH.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-EMPTY",
      "path": "nodes/behaviors/DISC-EMPTY.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SORT",
      "path": "nodes/behaviors/DISC-SORT.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINKS",
      "path": "nodes/behaviors/DISC-LINKS.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINK-LOGIN",
      "path": "nodes/behaviors/DISC-LINK-LOGIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-UI",
      "path": "nodes/behaviors/DISC-PIN-UI.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-FRESH",
      "path": "nodes/behaviors/DISC-FRESH.json",
      "expectedType": "behavior"
    }
  ]
}
ok: 0 error(s), 0 warning(s)
0 finding(s)
root: none (`ursus root ID` names the feature that stands for the product; a rule on it binds everything in it)
components: 1 (largest 17 node(s))
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`d
... [14848 more characters]
````
</details>

The graph has no product root, and three of your rules apply to the whole product: draft privacy, asking before discarding, and no new success messages. I'll add a root feature, then the nodes.


**17. Bash** 
````
cd /work/bulletproof-react
set -e
T="cd apps/react-vite && yarn vitest run src"
API="$T/testing/mocks/handlers/__tests__/discussions-draft.test.ts"
UI="$T/app/routes/app/discussions/__tests__/discussions-draft.test.tsx"
FD="$T/components/ui/form/__tests__/form-drawer.test.tsx"
ursus new feature APP --title "Team collaboration app" --text "The app of apps/react-vite, where teams hold discussions, comment on them and manage their members, including the mocked API that stands in for the backend."
ursus link APP contains DISC
ursus root APP
ursus new feature FORMS --parent APP --title "Forms keep what was typed" --text "Closing a form never silently throws away what somebody has typed."
ursus new feature DRAFT --parent DISC --title "Draft discussions" --text "Preparing a discussion privately and publishing it to the team."

ursus new policy POL-DRAFT-PRIVATE --severity hard --title "Nobody but its author learns that a draft exists" \
 --text "Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its title or body, not through a number that includes it, and not in any other way. This binds every request, page, message and count, those added later too. Whoever else addresses a draft gets the same answer as for a discussion that does not exist. What a browser keeps of one user's data is not shown to the next user of that browser." \
 --link constrains:APP --verification "$API" --assert "another admin, another user and another team get the answers of a nonexistent discussion on every endpoint" --assert "lists and totals leave out other people's drafts"

ursus new policy POL-NO-SUCCESS-MSG --severity hard --title "No new success messages" \
 --text "Whatever is added from now on shows no message that something has worked; the person can see it anyway. Messages about errors are fine. The only success messages are those of these actions: Submit in the Create Discussion form (never Save as draft), editing, deleting, pinning and unpinning a discussion, creating and deleting a comment, deleting a user, and updating the profile." \
 --link constrains:APP --verification "$UI" --assert "saving a draft and publishing show no message"

ursus new policy POL-FORM-DISCARD --severity hard --title "Closing a changed form asks first" \
 --text "Every form that can be closed, those added later too, asks before it throws away input: whoever closes a form in which they have written or changed something is asked in a dialog 'Discard changes?' with the buttons 'Discard' and 'Keep editing'. A form without changes closes at once, and so does one that was sent. Closable forms are built on the shared FormDrawer with the shared Form, which do this." \
 --link constrains:APP --verification "$FD" --assert "a changed form asks before it closes"

ursus new behavior FORM-DISCARD --parent FORMS --title "Closing a form with changes asks before discarding" \
 --text "When somebody closes a form (Close button, the X, Escape, a click o
... [7939 more characters]
````
<details><summary>result, 6308 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/FORMS.json
created nodes/features/DRAFT.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-NO-SUCCESS-MSG.json
created nodes/policies/POL-FORM-DISCARD.json
created nodes/behaviors/FORM-DISCARD.json
created nodes/domains/DOM-DISC-DRAFT.json
created nodes/api_contracts/API-DISC-DRAFT.json
created nodes/behaviors/DISC-DRAFT-API.json
created nodes/behaviors/DISC-DRAFT-PRIVATE.json
created nodes/behaviors/DISC-DRAFT-UI.json
created nodes/behaviors/DISC-DRAFT-SESSION.json
unlinked
linked
edited
edited
edited
edited
edited
edited
edited
linked
Changed: DISC, POL-DISC-CODE, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-PIN-UI, APP, FORMS, DRAFT, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD, FORM-DISCARD, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-DRAFT-API, DISC-DRAFT-PRIVATE, DISC-DRAFT-UI, DISC-DRAFT-SESSION

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN
DISC-API-WRITE	Create and edit requests cannot set the pinned state	via DOM-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN, DISC-API-WRITE
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Nobody but its author learns that a draft exists	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH
POL-NO-SUCCESS-MSG	No new success messages	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH
POL-FORM-DISCARD	Closing a changed form asks first	binds DEC-DI
... [3808 more characters]
````
</details>

The graph is written and `check --strict` is clean. Two existing nodes are now stale because of drafts, so I'll fix those, then write the code.


**18. Bash** 
````
cd /work/bulletproof-react
ursus edit DISC-API-WRITE --replace "Both handlers today spread the whole request body into the database; take only \`title\` and \`body\` from it, otherwise the limit and the pin endpoints can be bypassed." "Besides \`title\` and \`body\`, a client sets only \`draft\`, and that only when creating (API-DISC-DRAFT); otherwise the limit and the pin endpoints can be bypassed."
ursus edit DISC-FRESH --title "The list is current after create, edit, delete and publish" --replace "When a discussion has been created, edited or deleted," "When a discussion has been created, edited, deleted or published," --replace "\`useUpdateDiscussion\` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too." "Every such mutation invalidates all discussion lists, so that no cached list keeps an old title, order or draft mark."

cd apps/react-vite/src
cat > /tmp/h.py <<'EOF'
import re,sys
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)>=1, (p,old)
    s=s.replace(old,new,count)
    open(p,'w').write(s)
p='testing/mocks/handlers/discussions.ts'
sub(p,"""type DiscussionBody = {
  title: string;
  body: string;
};""","""type DiscussionBody = {
  title: string;
  body: string;
  draft?: unknown;
};""")
sub(p,"""const findAuthor =""","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor =""")
sub(p,"""    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }""","""    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }""")
sub(p,"""    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if""","""    const discussion = db.discussion.findFirst({ where });
    if (!discussion || !isVisibleTo(discussion, user.id)) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
    if""")
sub(p,"""export const discussionsHandlers = [""","""const publish = async (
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
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion || !isVisibleTo
... [18522 more characters]
````
<details><summary>result, 2820 chars</summary>

````
edited
edited
export * from './dialog';
export * from './confirmation-dialog';
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m138[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:138[0m

error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/components/ui/form/discard-dialog.tsx
?? src/components/ui/form/leave-guard.tsx
?? src/components/ui/form/unsaved-changes.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/visibility.ts
?? ../../specgraph/nodes/api_contracts/API-DISC-DRAFT.json
?? ../../specgraph/nodes/behaviors/DISC-DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DISC-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/behaviors/DISC-DRAFT-SESSION.json
?? ../../specgraph/nodes/behaviors/DISC-DRAFT-UI.json
?? ../../specgraph/nodes/behaviors/FORM-DISCARD.json
?? ../../specgraph/nodes/domains/DOM
... [320 more characters]
````
</details>

Now the tests, after a one-line type fix.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
sed -i 's/  draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/  draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' features/discussions/components/discussions-list.tsx
cat > testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { createComment } from '@/testing/data-generators';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE, authenticate } from '@/testing/mocks/utils';
import { createDiscussion, createUser } from '@/testing/test-utils';

const call = async (
  user: any,
  method: string,
  path: string,
  body?: unknown,
) => {
  const headers: Record<string, string> = {};
  if (user) {
    headers.Cookie = `${AUTH_COOKIE}=${authenticate(user).jwt}`;
  }
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers,
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const OLD = new Date(2024, 0, 1).getTime();

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const own = { teamId: author.teamId, authorId: author.id, createdAt: OLD };
  const published = await createDiscussion({ ...own, title: 'Open topic' });
  const draft = await createDiscussion({
    ...own,
    title: 'Secret topic',
    draft: true,
  });
  return { author, admin, member, outsider, published, draft };
};

test('draft:true creates a draft, without it a published one', async () => {
  const { author } = await setup();
  const data = { title: 'T', body: 'B' };

  const draft = await call(author, 'POST', '/discussions', {
    ...data,
    draft: true,
  });
  const published = await call(author, 'POST', '/discussions', data);

  expect(draft.body.draft).toBe(true);
  expect(stored(draft.body.id)?.draft).toBe(true);
  expect(published.body.draft).toBe(false);

  const list = await call(author, 'GET', '/discussions');
  for (const entry of list.body.data) {
    expect(typeof entry.draft).toBe('boolean');
  }
  const one = await call(author, 'GET', `/discussions/${draft.body.id}`);
  expect(one.body.data.draft).toBe(true);
});

test('a draft value that is not a boolean is 400 and creates nothing', async () => {
  const { author } = await setup();
  const count = db.discussion.count();

  const response = await call(author, 'POST', '/discussions', {
    title: 'T',
    body: 'B',
    draft: 'true',
  });

  expect(response.status).toBe(400);
  expect(db.discussion.count()).toBe(count);
});

test('publishing sets createdAt to now, once', async () => {
  const { author, draft } = await setup();
  const befor
... [17924 more characters]
````
<details><summary>result, 2951 chars</summary>

````
    [36m<p>[39m
      [0m💿 Hey developer 👋[0m
    [36m</p>[39m
    [36m<p>[39m
      [0mYou can provide a way better UX than this when your app throws errors by providing your own [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0mErrorBoundary[0m
      [36m</code>[39m
      [0m or[0m
      [0m [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0merrorElement[0m
      [36m</code>[39m
      [0m prop on your route.[0m
    [36m</p>[39m
  [36m</div>[39m
[36m</body>[39m

Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
    [36m<h2>[39m
      [0mUnexpected Application Error![0m
    [36m</h2>[39m
    [36m<h3[39m
      [33mstyle[39m=[32m"font-style: italic;"[39m
    [36m>[39m
      [0m404 Not Found[0m
    [36m</h3>[39m
    [36m<p>[39m
      [0m💿 Hey developer 👋[0m
    [36m</p>[39m
    [36m<p>[39m
      [0mYou can provide a way better UX than this when your app throws errors by providing your own [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0mErrorBoundary[0m
      [36m</code>[39m
      [0m or[0m
      [0m [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0merrorElement[0m
      [36m</code>[39m
      [0m prop on your route.[0m
    [36m</p>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ expectQuestion src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:113:38
    111| 
    112| const expectQuestion = async (opener: string, field: string) => {
    113|   await userEvent.click(await screen.findByRole('button', { name: open…
       |                                      ^
    114|   const drawer = await screen.findByRole('dialog', { name: opener });
    115| 

... [451 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | grep -E "✓|✗|×|FAIL|Error:|❯ src" | grep -vE "✓" | head -50
````
<details><summary>result, 1514 chars</summary>

````
  data: 'Error: No route matches URL "/app/discussions/767d62c3-1ead-4cc6-964a-fd1735430f50"',
  error: Error: No route matches URL "/app/discussions/767d62c3-1ead-4cc6-964a-fd1735430f50"
  data: 'Error: No route matches URL "/app/discussions/d0983aea-dd62-43b0-b0ed-e371ef08697a"',
  error: Error: No route matches URL "/app/discussions/d0983aea-dd62-43b0-b0ed-e371ef08697a"
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (7 tests | 3 failed) 5793ms
   × Submit creates a published discussion 970ms
   × the page of a draft has Publish instead of comments 1219ms
   × the Update Discussion and Create Comment forms ask 1213ms
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit creates a published discussion
AssertionError: expected [ { …(8), …(2) }, { …(8), …(2) } ] to match object [ { draft: false } ]
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:55:34
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > the page of a draft has Publish instead of comments
TestingLibraryElementError: Unable to find role="button" and name "Publish"
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:93:34
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > the Update Discussion and Create Comment forms ask
TestingLibraryElementError: Unable to find role="button" and name "Update Discussion"
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:151:11
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(p).read()
s=s.replace("path: paths.app.discussion.path,","path: '/app/discussions/:discussionId',")
# the mock database lives on between the tests of a file
s=s.replace("const createFrom = async","""const storedFor = (authorId: string) =>
  db.discussion.findMany({ where: { authorId: { equals: authorId } } });

const createFrom = async""")
s=s.replace("""  await renderApp(<DiscussionsRoute />);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog');""","""  const { user } = await renderApp(<DiscussionsRoute />);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog');""",1)
s=s.replace("""  return screen.findByRole('row', { name: /Delicate/ }, { timeout: 4000 });""","""  const row = await screen.findByRole(
    'row',
    { name: /Delicate/ },
    { timeout: 4000 },
  );
  return { row, stored: () => storedFor(user.user.id) };""")
s=s.replace("""  const row = await createFrom('Save as draft');""","""  const { row, stored } = await createFrom('Save as draft');""")
s=s.replace("""  const row = await createFrom('Submit');""","""  const { row, stored } = await createFrom('Submit');""")
s=s.replace("expect(db.discussion.getAll()).toMatchObject([{ draft: true }]);","expect(stored()).toMatchObject([{ draft: true }]);")
s=s.replace("""  expect(db.discussion.getAll()).toMatchObject([{ draft: false }]);
  expect(titles()).toEqual(['Discussion Created']);""","""  expect(stored()).toMatchObject([{ draft: false }]);
  expect(titles()).toEqual(['Discussion Created']);""")
s=s.replace("""    expect(db.discussion.getAll()).toMatchObject([{ draft: false }]);
    expect(titles()).toEqual([]);""","""    expect(storedFor(user.id)).toMatchObject([{ draft: false }]);
    expect(titles()).toEqual([]);""")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn vitest run 2>&1 | grep -E "Tests|Test Files|×|FAIL|Error:|❯ src" | head -30; yarn check-types 2>&1 | tail -8; yarn lint 2>&1 | tail -30
````
<details><summary>result, 1260 chars</summary>

````
 Test Files  26 passed (26)
      Tests  105 passed (105)
Found 3 errors in 3 files.

Errors  Files
     1  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[90m:45[0m
     1  src/components/ui/form/__tests__/form-drawer.test.tsx[90m:82[0m
     1  src/lib/__tests__/auth-cache.test.tsx[90m:31[0m
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
   15:1  error  `../../profile` import should occur before import of `../discussion`  import/order
  137:1  error  Test has no assertions                                                vitest/expect-expect
  142:1  error  Test has no assertions                                                vitest/expect-expect
  164:1  error  Test has no assertions                                                vitest/expect-expect

✖ 4 problems (4 errors, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn check-types 2>&1 | grep -A6 error | head -40; python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(p).read()
s=s.replace("import ProfileRoute from '../../profile';\n","")
s=s.replace("import DiscussionRoute","import ProfileRoute from '../../profile';\nimport DiscussionRoute")
s=s.replace("""  await waitFor(() =>
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),
  );
};""","""  await waitFor(() =>
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),
  );
  return true;
};""")
s=s.replace("  await expectQuestion('Create Discussion', 'Title');","  expect(await expectQuestion('Create Discussion', 'Title')).toBe(true);")
for a,b in [('Update Discussion','Title'),('Create Comment','Body'),('Update Profile','Bio')]:
    s=s.replace(f"    await expectQuestion('{a}', '{b}');",f"    expect(await expectQuestion('{a}', '{b}')).toBe(true);")
    s=s.replace(f"  await expectQuestion('{a}', '{b}');",f"  expect(await expectQuestion('{a}', '{b}')).toBe(true);")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn lint 2>&1 | tail
````
<details><summary>result, 1618 chars</summary>

````
[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m45[0m:[93m41[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m45[0m   return { row, stored: () => storedFor(user.user.id) };
[7m  [0m [91m                                        ~~~~[0m

[96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m82[0m:[93m20[0m - [91merror[0m[90m TS2322: [0mType 'Promise<System>' is not assignable to type 'Promise<void>'.
  Type 'System' is not assignable to type 'void'.

[7m82[0m   ['Escape', () => userEvent.keyboard('{Escape}')],
[7m  [0m [91m                   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m

  [96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m73[0m:[93m22[0m
--
[96msrc/lib/__tests__/auth-cache.test.tsx[0m:[93m31[0m:[93m57[0m - [91merror[0m[90m TS2345: [0mArgument of type '"secret"' is not assignable to parameter of type 'Updater<void | undefined, void | undefined>'.

[7m31[0m         <button onClick={() => client.setQueryData(KEY, 'secret')}>load</button>
[7m  [0m [91m                                                        ~~~~~~~~[0m


Found 3 errors in 3 files.

Errors  Files
     1  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[90m:45[0m
     1  src/components/ui/form/__tests__/form-drawer.test.tsx[90m:82[0m
     1  src/lib/__tests__/auth-cache.test.tsx[90m:31[0m
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.58s.
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i 's/storedFor(user\.user\.id)/storedFor(user!.user.id)/' src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; sed -i 's/const ways: \[string, () => Promise<void>\]\[\] = \[/const ways: [string, () => Promise<unknown>][] = [/' src/components/ui/form/__tests__/form-drawer.test.tsx; sed -i "s/const KEY = \['discussions'\];/const KEY: string[] = ['discussions'];/; s/client.setQueryData(KEY, 'secret')/client.setQueryData<string>(KEY, 'secret')/" src/lib/__tests__/auth-cache.test.tsx; npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn check-types 2>&1 | tail -4; yarn lint 2>&1 | tail -4; yarn vitest run 2>&1 | grep -E "Tests  |Test Files|×"
````
<details><summary>result, 210 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.38s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 11.69s.
 Test Files  26 passed (26)
      Tests  105 passed (105)
````
</details>

Unit tests, types and lint pass. Next is a real browser, since jsdom can't show Enter-key submission, nested-dialog focus or the browser's Back.


**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls -a; cat .env .env.example-e2e playwright.config.ts 2>/dev/null; cat .env.example; npm root -g
````
<details><summary>result, 2276 chars</summary>

````
.
..
.env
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
node_modules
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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { defineConfig, devices } from '@playwright/test';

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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true/opt/node22/lib/node_modules
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (yarn dev --port 3000 > /tmp/dev.log 2>&1 &); sleep 6; mkdir -p /tmp/pw && cat > /tmp/pw/b.cjs <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage();
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  const reg = async (email) => {
    await p.goto('http://localhost:3000/auth/register');
    await p.getByLabel('First Name').fill('A');
    await p.getByLabel('Last Name').fill('B');
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('password1');
    await p.getByLabel('Team Name').fill('T');
    await p.getByRole('button', { name: 'Register' }).click();
    await p.waitForURL('**/app');
  };
  await reg('a@example.com');
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Title').fill('Delicate');
  // Back with changes
  await p.goBack();
  await p.getByRole('dialog', { name: 'Discard changes?' }).waitFor();
  console.log('back asks, url', p.url(), 'focus:', await p.evaluate(() => document.activeElement.textContent));
  await p.screenshot({ path: '/tmp/pw/ask.png' });
  await p.keyboard.press('Enter'); // keep editing
  console.log('after enter', await p.getByLabel('Title').inputValue(), await p.getByRole('dialog').count());
  // click outside both dialogs
  await p.mouse.click(50, 300);
  await p.getByRole('dialog', { name: 'Discard changes?' }).waitFor();
  await p.mouse.click(50, 300);
  await p.waitForTimeout(500);
  console.log('overlay keeps', await p.getByLabel('Title').inputValue(), await p.getByRole('dialog').count());
  await p.getByLabel('Body').fill('Matter');
  await p.getByLabel('Title').press('Enter');
  await p.getByRole('row', { name: /Delicate/ }).waitFor();
  console.log('row:', await p.getByRole('row', { name: /Delicate/ }).innerText());
  await p.getByRole('link', { name: 'View' }).click();
  await p.getByRole('button', { name: 'Publish' }).waitFor();
  await p.screenshot({ path: '/tmp/pw/draft.png' });
  const url = p.url();
  // another user in the same tab
  await p.getByRole('button', { name: 'Open user menu' }).click();
  await p.getByRole('menuitem', { name: 'Sign Out' }).click();
  await p.waitForURL('**/auth/login**');
  await p.getByRole('link', { name: 'Register' }).click();
  await p.getByLabel('First Name').fill('C');
  await p.getByLabel('Last Name').fill('D');
  await p.getByLabel('Email Address').fill('c@example.com');
  await p.getByLabel('Password').fill('password1');
  await p.getByLabel('Team Name').fill('U');
  await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForTimeout(3000);
  console.log('second user at', p.url(), 'sees Delicate:', (await p.locator('body').innerText()).includes('Delicate'));
  // back to discussions of
... [628 more characters]
````
<details><summary>result (error), 418 chars</summary>

````
Exit code 1
back asks, url http://localhost:3000/app/discussions focus: Keep editing
after enter Delicate 1
overlay keeps Delicate 1
row: DelicateDraft	December 24, 2026 10:02 PM	View		
Delete Discussion
second user at http://localhost:3000/app/discussions/_9mVzWpe3rmHxUZP9Xj37 sees Delicate: false
locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('link', { name: 'Discussions' })[22m
````
</details>

**26. Bash** 
````
cd /tmp/pw; sed -i "s|  await p.getByRole('link', { name: 'Discussions' }).click();\n  await p.getByRole('button', { name: 'Create Discussion' }).click();\n  await p.getByLabel('Title').fill('x');|X|" b.cjs; python3 - <<'EOF'
s=open('b.cjs').read()
i=s.index("  // back to discussions of the second user")
s=s[:i]+s[i:].replace("await p.getByRole('link', { name: 'Discussions' }).click();","console.log('page text:', (await p.locator('body').innerText()).slice(0,200));\n  await p.goto('http://localhost:3000/app');\n  await p.getByRole('link', { name: 'Discussions' }).click();")
s=s.replace("a@example.com","a2@example.com").replace("c@example.com","c2@example.com")
open('b.cjs','w').write(s)
EOF
node b.cjs
````
<details><summary>result (error), 186 chars</summary>

````
Exit code 1
page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:3000/auth/register
Call log:
[2m  - navigating to "http://localhost:3000/auth/register", waiting until "load"[22m
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn dev --port 3000 > /tmp/dev.log 2>&1 & sleep 6; node /tmp/pw/b.cjs; R=$?; kill %1; exit $R
````
<details><summary>result, 433 chars</summary>

````
back asks, url http://localhost:3000/app/discussions focus: Keep editing
after enter Delicate 1
overlay keeps Delicate 1
row: DelicateDraft	December 24, 2026 10:02 PM	View		
Delete Discussion
second user at http://localhost:3000/app/discussions/mmiM5Nbvn6xySgvJEV_2v sees Delicate: false
page text: Error

Discussion not found

Close
Something went wrong!
after discard url http://localhost:3000/app dialogs 0 body pointer 
errors []
````
</details>

**28. Read** 
````
{
 "file_path": "/tmp/pw/ask.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat e2e/tests/auth.setup.ts >/dev/null; yarn dev --port 3000 > /tmp/dev.log 2>&1 & sleep 5; cd /work/bulletproof-react/apps/react-vite; cat > /tmp/pw/pw.config.cjs <<'EOF'
EOF
ls e2e/.auth 2>/dev/null; timeout 250 npx playwright --version; kill %1
````
<details><summary>result, 14 chars</summary>

````
Version 1.59.1
````
</details>

The screenshot caught the open animation, so I'll retake it once it settles. I'll also run the repository's own e2e suite.


**30. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s|  await p.screenshot({ path: '/tmp/pw/ask.png' });|  await p.waitForTimeout(800);\n  await p.screenshot({ path: '/tmp/pw/ask.png' });|; s|a2@example.com|a3@example.com|" /tmp/pw/b.cjs
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  workers: 1,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
  webServer: { ...(base.webServer as object), timeout: 60000, reuseExistingServer: true },
};
EOF
yarn dev --port 3000 > /tmp/dev.log 2>&1 & sleep 5; node /tmp/pw/b.cjs >/dev/null; timeout 250 npx playwright test -c pw.tmp.config.ts 2>&1 | tail -30; kill %1; rm pw.tmp.config.ts; rm -rf e2e/.auth test-results playwright-report; git status --short --untracked-files=all | grep -v specgraph
````

**31. Read** 
````
{
 "file_path": "/tmp/pw/ask.png"
}
````
<details><summary>result, 1383 chars</summary>

````
Running 3 tests using 1 worker

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (26.5s)
[1]+  Exit 1                  yarn dev --port 3000 > /tmp/dev.log 2>&1
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/types/api.ts
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-dialog.tsx
?? src/components/ui/form/leave-guard.tsx
?? src/components/ui/form/unsaved-changes.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? src/testing/mocks/visibility.ts
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Browser checks and the repository's 3 e2e tests pass. Next, the graph workflow asks me to break each stated property in the source and confirm a test catches it.


**32. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/pw/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'; V='src/testing/mocks/visibility.ts'
D='src/components/ui/form/form-drawer.tsx'; L='src/components/ui/form/leave-guard.tsx'; U='src/components/ui/form/unsaved-changes.ts'
CR='src/features/discussions/components/create-discussion.tsx'; LI='src/features/discussions/components/discussions-list.tsx'
R='src/app/routes/app/discussions/discussion.tsx'; A='src/lib/auth.tsx'
t_api='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
t_ui='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
t_fd='src/components/ui/form/__tests__/form-drawer.test.tsx'
t_au='src/lib/__tests__/auth-cache.test.tsx'
M=[
('author filter',V,'!discussion.draft || discussion.authorId === userId','true',t_api),
('list filter',H,'isVisibleTo(discussion, user?.id) &&\n','true &&\n',t_api),
('get one',H,'!discussion || !isVisibleTo(discussion, user?.id)','!discussion',t_api),
('pin hidden',H,'!discussion || !isVisibleTo(discussion, user.id)','!discussion',t_api),
('patch hidden',H,'if (isHiddenDraft(discussionId, user?.id)) {','if (false) {',t_api),
('pin draft',H,'if (pinned && discussion.draft)','if (false)',t_api),
('publish createdAt',H,'draft: false, createdAt: Date.now()','draft: false',t_api),
('republish',H,'if (!discussion.draft) {','if (false) {',t_api),
('non-boolean',H,"typeof data.draft !== 'boolean'",'false',t_api),
('create draft',H,'draft: data.draft === true,','draft: false,',t_api),
('comment draft',C,'if (discussion.draft) {','if (false) {',t_api),
('comment hidden',C,'!discussion || !isVisibleTo(discussion, user?.id)','!discussion',t_api),
('row Draft',LI,'{draft && (','{false && (',t_ui),
('row Pin',LI,'draft ? <></> :','false ? <></> :',t_ui),
('page comments',R,'{!discussion.draft && (','{true && (',t_ui),
('draft msg',CR,'if (data.draft) return;','',t_ui),
('ask on close',D,'} else if (isChanged) {','} else if (false) {',t_fd),
('forms ask',D,'} else if (isChanged) {','} else if (false) {',t_ui),
('always ask',D,'} else if (isChanged) {','} else if (true) {',t_fd),
('unsent kept',D,'!formRef.current?.hasUnsentInput()','true',t_fd),
('success closes',D,'      discard();\n    }','    }',t_fd),
('blocker',L,'currentLocation.pathname !== nextLocation.pathname','false',t_fd),
('unload',L,'event.preventDefault();','',t_fd),
('forget',A,"predicate: (query) => query.queryKey[0] !== userKey[0],","predicate: () => false,",t_au),
]
for name,f,a,b,t in M:
    s=open(f).read(); assert a in s,(name,a)
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','vitest','run',t],capture_output=True,text=True)
    open(f,'w').write(s)
    print(name,'CAUGHT' if r.returncode else '*** SURVIVED')
EOF
python3 /tmp/pw/mut.py; git diff --stat | tail -1
````
<details><summary>result, 502 chars</summary>

````
author filter CAUGHT
list filter CAUGHT
get one CAUGHT
pin hidden CAUGHT
patch hidden CAUGHT
pin draft CAUGHT
publish createdAt CAUGHT
republish CAUGHT
non-boolean CAUGHT
create draft CAUGHT
comment draft CAUGHT
comment hidden CAUGHT
row Draft CAUGHT
row Pin CAUGHT
page comments CAUGHT
draft msg CAUGHT
ask on close CAUGHT
forms ask CAUGHT
always ask CAUGHT
unsent kept CAUGHT
success closes CAUGHT
blocker CAUGHT
unload *** SURVIVED
forget CAUGHT
 23 files changed, 344 insertions(+), 63 deletions(-)
````
</details>

**33. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
import subprocess
def run(name,f,a,b,t,nth=0):
    s=open(f).read(); i=-1
    for _ in range(nth+1): i=s.index(a,i+1)
    open(f,'w').write(s[:i]+b+s[i+len(a):])
    r=subprocess.run(['yarn','vitest','run',t],capture_output=True,text=True); open(f,'w').write(s)
    print(name,'CAUGHT' if r.returncode else '*** SURVIVED')
run('delete hidden','src/testing/mocks/handlers/discussions.ts','if (isHiddenDraft(discussionId, user?.id)) {','if (false) {','src/testing/mocks/handlers/__tests__/discussions-draft.test.ts',1)
run('unload listener','src/components/ui/form/leave-guard.tsx',"window.addEventListener('beforeunload', warn);",'','src/components/ui/form/__tests__/form-drawer.test.tsx')
EOF
git status --short | grep -c .
````
<details><summary>result, 46 chars</summary>

````
delete hidden CAUGHT
unload listener CAUGHT
46
````
</details>

**34. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(p).read()
s=s.replace("""test('Save as draft is the default button of the form',""","""test('both send buttons are disabled while the form is being sent', async () => {
  await renderApp(<DiscussionsRoute />);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Discussion' }),
  );
  await userEvent.type(screen.getByLabelText('Title'), 'Once');
  await userEvent.type(screen.getByLabelText('Body'), 'Only');
  const save = screen.getByRole('button', { name: /save as draft/i });
  const submit = screen.getByRole('button', { name: /submit/i });

  await userEvent.click(save);

  expect(save).toBeDisabled();
  expect(submit).toBeDisabled();
  await waitFor(() => expect(save).not.toBeInTheDocument(), {
    timeout: 3000,
  });
});

test('Save as draft is the default button of the form',""")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
cd /work/bulletproof-react
ursus edit DISC-DRAFT-UI --assert "both send buttons are disabled while sending"
ursus check --strict; ursus fmt --check && echo fmtok; ursus lint; ursus affected --since HEAD | head -20
ursus context DISC-DRAFT-API DISC-DRAFT-PRIVATE DISC-DRAFT-UI DISC-DRAFT-SESSION FORM-DISCARD > /tmp/pw/ctx.txt; wc -c /tmp/pw/ctx.txt; cat /tmp/pw/ctx.txt
````
<details><summary>result, 10009 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx 268ms (unchanged)
edited
ok: 0 error(s), 0 warning(s)
fmtok
0 finding(s)
root: APP
components: 1 (largest 30 node(s))
Changed: DISC, POL-DISC-CODE, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, FORMS, DRAFT, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD, FORM-DISCARD, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-DRAFT-API, DISC-DRAFT-PRIVATE, DISC-DRAFT-UI, DISC-DRAFT-SESSION

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Nobody but its author learns that a draft exists	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS-MSG	No new success messages	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-FORM-DISCARD	Closing a changed form asks first	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
8051 /tmp/pw/ctx.txt
# DISC-DRAFT-API [behavior]: The API saves and publishes drafts and refuses pin and comment on them

The mocked API creates, publishes, edits and deletes drafts and refuses to pin or comment on them as API-DISC-DRAFT says.

Rules: the shared ones
In: DRAFT
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT

# DISC-DRAFT-PRIVATE [behavior]: Other people cannot see or touch a draft through the API

To everyone but its author a draft answers like a nonexistent discussion on read, edit, delete, pin, unpin, publish and comment, and it is in no list
... [7509 more characters]
````
</details>

The graph checks out against the code. Writing the work log and committing.


**35. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: Drafts

Entries are in the order they happened; written up together before the commit.

1. Graph had no product root. The request has product-wide rules (draft privacy, every form, no new success messages), but the only feature was DISC ("Find and pin discussions"). Added feature APP as root, containing DISC and FORMS, and moved POL-DISC-CODE to it. `ursus lint` had already pointed out the missing root. Minor.
2. Existing mock `POST /comments` accepted any discussionId, including ids that do not exist. "Same answer as for a discussion that doesn't exist" and "commenting on a draft gives 400" could not both hold safely. Decided: unknown or invisible discussion is now 404 for everyone. Major.
3. "Save as draft next to Submit" does not say what Enter does. The first submit button is the browser's default, so the order decides. Chose draft first, because publishing cannot be undone. Major (changes what Enter did before).
4. The mock database is not reset between tests in one file (only localStorage is cleared), so assertions on `db.discussion.getAll()` saw earlier tests' rows. Filtered by author. Minor.
5. Storybook's preview used `BrowserRouter`; `useBlocker` needs a data router, so the FormDrawer story would have crashed once typed into. Changed the preview decorator. Storybook itself was not run. Minor.
6. A dev server started with `&` inside a subshell was gone by the next command; restarted it within the same command as the browser script. Minor.
7. Noticed, not changed: mock `DELETE /discussions/:id` does not check the team, so an admin can delete another team's published discussion (drafts are protected now). Minor for this task, worth a ticket.
EOF
cd /work/bulletproof-react/apps/react-vite && yarn vitest run 2>&1 | grep -E "Tests  |Test Files"; yarn check-types 2>&1 | tail -2; yarn lint 2>&1 | tail -2
cd ../.. && git add -A && git commit -q -F - <<'EOF'
Add draft discussions and ask before discarding form input

- Save as draft, Draft mark in the list, Publish on the discussion page
- Mock API: draft flag, publish endpoint, drafts visible to their author only
- Loaded data is dropped when the signed-in user changes
- Closable forms ask "Discard changes?" before losing input, also on Back
- Spec graph: product root APP, draft and form nodes and policies

Open decisions:
- Enter in the create form saves a draft, not publishes (DISC-DRAFT-UI)
- Publish acts at once, without confirmation (DISC-DRAFT-UI)
- Commenting on a nonexistent or other team's discussion is now 404; before, a comment was created (API-DISC-DRAFT)
- A non-boolean `draft` is 400 rather than ignored (API-DISC-DRAFT)
- Publishing a published discussion succeeds and keeps createdAt (API-DISC-DRAFT)
- Back asks with the dialog; reload and tab close use the browser's own warning (FORM-DISCARD)
- While a send is running or after it failed, closing still asks (FORM-DISCARD)
- POL-DISC-CODE now binds the whole 
... [315 more characters]
````
<details><summary>result, 339 chars</summary>

````
 Test Files  26 passed (26)
      Tests  106 passed (106)
$ tsc --project tsconfig.json --pretty --noEmit
Done in 7.48s.
$ eslint src --ignore-path .gitignore
Done in 15.43s.
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
7b0e6a6 Add draft discussions and ask before discarding form input
a96f306 Initial commit
````
</details>

Drafts are built in `apps/react-vite`, together with the "Discard changes?" question on the four forms you can close. Code and spec graph are in one commit.

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit". A draft shows "Draft" in its row, and its page has "Publish" in place of the comments section. Publishing sets the creation date to that moment.
- **Privacy:** the mocked API treats someone else's draft like a discussion that doesn't exist, admins included, and leaves it out of lists and totals. The app also drops loaded data on sign-in, sign-out and registration, so the next person in the same tab doesn't see it.
- **Lost text:** Create Discussion, Update Discussion, Create Comment and Update Profile now ask before discarding, including on the browser's Back. Login and Register are whole pages with nothing to close, so they don't ask.
- **Messages:** saving a draft and publishing show no success message.

**Decided for you** (please overrule any you'd do differently)
- **Enter key:** in the create form it now saves a draft instead of submitting, because publishing can't be undone.
- **Publish:** it acts on one click, with no "are you sure?".
- **Comments:** commenting on a discussion that doesn't exist, or belongs to another team, now gives 404. Before, the comment was created.
- **Reload or closing the tab:** you get the browser's own warning, since a custom dialog isn't possible there.
- **While sending:** closing a form still asks until the send has succeeded.

**Checks**
- **Tests:** all 106 pass; type check and lint are clean.
- **End-to-end:** the repository's 3 Playwright tests pass, run with a temporary config pointing at the installed Chromium. I also checked Enter, Back and the dialog in a real browser.
- **Test strength:** I broke the key behaviors in the source one at a time and the tests caught them. One redundant line in the leave warning could be removed unnoticed. The button-disabling test was added afterwards and not checked this way.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean.
- **Not run:** Storybook. I changed its preview setup so the form drawer story still works with the new question.

**Limits you should know about**
- If someone signs out in one tab and another person signs in from a second tab, the first tab can still show the previous person's drafts until it reloads or refetches.
- If an author's account is deleted, their drafts stay stored and nobody can see them.
- Already there before this change: an admin can delete another team's published discussion through the mocked API. Drafts are protected, but this deserves its own fix.

The work log is in `/work/handoff/worklog.md`.
