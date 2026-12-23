# 2 / s1


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . docs /work/handoff; cat docs/product.md; cd apps/react-vite && cat package.json && git ls-files src e2e | grep -v '^src/components/ui/.*stories'
````
<details><summary>result, 25977 chars</summary>

````
8132555 Initial commit
.:
AGENTS.md
LICENSE
README.md
apps
docs
package.json

/work/handoff:

docs:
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
# Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of `apps/react-vite`.

Choices marked **(owner)** were decided for the owner.

## Scope and conventions

These are hard rules.

- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (`components`, `hooks`, `lib`, `types`, `utils`) never import from `features` or `app`.
- There is no real backend. Server behavior lives in the MSW handlers in `src/testing/mocks/handlers`, which also serve the browser and `mock-server.ts`.
- The full test suite, type check and lint pass.
- Existing tests keep passing. One that asserts something this feature changes (for example a table row's accessible name) is updated, not deleted or weakened.
- `e2e/tests/smoke.spec.ts` keeps working. It finds the drawer fields with `getByLabel('Title')` and `getByLabel('Body')` on the discussions page, clicks the buttons `Create Discussion` and `Delete Discussion` and the link `View`, and expects `No Entries Found` when the team has no discussions and no search is active. No new control may make those selectors match more than one element.

## Domain rules

### The discussion list

A team's discussion list is defined by a search term `q`, a sort and a page.

- **Matching:** leading and trailing whitespace is removed from `q`, and an empty result means no search. Otherwise a discussion matches when its title contains `q` as a literal substring (not a pattern), ignoring case. Only the title is searched.
- **Sort:** `newest` (`createdAt` descending), `oldest` (`createdAt` ascending) or `title` (title ascending, ignoring case). `newest` is the default, and any other value means `newest`. **(owner)** The `newest` default replaces the earlier order, which was the mock database insertion order (oldest first).
- **Order:** matching pinned discussions come first, then matching unpinned ones, each group in the chosen sort. **(owner)** The chosen sort, not pin time, app
... [23477 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/{discussions,comments,users,teams}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 20559 chars</summary>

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

... [18059 more characters]
````
</details>

**3. Bash** 
````
cat features/discussions/{api,components,hooks,utils}/* app/routes/app/discussions/*.tsx app/routes/app/dashboard.tsx
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/7ba1e4e4-0b87-469c-9bf1-e63891092ba7/tool-results/b89kmn6f9.txt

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

[… 29.5KB omitted …]
      <div className="mt-4">
        <DiscussionsList
          onDiscussionPrefetch={(id) => {
            // Prefetch the comments data when the user hovers over the link in the list
            queryClient.prefetchInfiniteQuery(
              getInfiniteCommentsQueryOptions(id),
            );
          }}
        />
      </div>
    </ContentLayout>
  );
};

export default DiscussionsRoute;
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
</persisted-output>
````
</details>

**4. Bash** 
````
cat components/ui/form/{form,form-drawer,switch,input,textarea}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts
````
<details><summary>result, 20769 chars</summary>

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
... [18269 more characters]
````
</details>

**5. Bash** 
````
cat features/comments/{api,components}/* features/users/components/* features/users/api/{update-profile,delete-user}.ts features/auth/components/{login,register}-form.tsx
````
<details><summary>result, 22074 chars</summary>

````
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
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteComment,
  });
};
import { infiniteQueryOptions, useInfiniteQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Comment, Meta } from '@/types/api';

export const getComments = ({
  discussionId,
  page = 1,
}: {
  discussionId: string;
  page
... [19574 more characters]
````
</details>

**6. Bash** 
````
cat app/router.tsx app/provider.tsx app/routes/app/{root,profile,users}.tsx app/routes/auth/*.tsx components/layouts/{dashboard-layout,content-layout}.tsx testing/{test-utils.tsx,data-generators.ts,setup-tests.ts} lib/{api-client,react-query,auth,authorization}.ts*
````
<details><summary>result, 27431 chars</summary>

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
import { QueryClient,
... [24931 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions.test.tsx,discussion.test.tsx} src/components/ui/{drawer,form,dialog}/__tests__/*.tsx e2e/tests/*.ts; cat ../../docs/state-management.md | head -80; ls generators; git -C .. status
````
<details><summary>result, 24169 chars</summary>

````
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute, { clientLoader } from '../discussions';

const PATH = '/app/discussions';

// titles are listed from the oldest to the newest
export const renderDiscussions = async ({
  titles,
  url = PATH,
  withLoader = false,
  routes = [],
}: {
  titles: string[];
  url?: string;
  withLoader?: boolean;
  routes?: object[];
}) => {
  const user = await createUser({ role: 'ADMIN' });
  for (const [index, title] of titles.entries()) {
    await createDiscussion({
      title,
      teamId: user.teamId,
      authorId: user.id,
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    });
  }

  const utils = await renderApp(<DiscussionsRoute />, {
    user,
    path: PATH,
    url,
    clientLoader: withLoader ? clientLoader : undefined,
    routes: [{ path: '/', element: <p>Home page</p> }, ...routes],
  });

  await screen.findByLabelText('Search discussions', {}, { timeout: 4000 });

  return utils;
};

export const numberedTitles = (prefix: string, count: number) =>
  Array.from(
    { length: count },
    (_, index) => `${prefix} ${String(index + 1).padStart(2, '0')}`,
  );

export const rowTitles = () => {
  const table = screen.queryByRole('table');
  if (!table) return [];
  return within(table)
    .getAllByRole('row')
    .slice(1)
    .map((row) => within(row).getAllByRole('cell')[0].textContent);
};

export const searchBox = () =>
  screen.getByLabelText<HTMLInputElement>('Search discussions');

export const sortSelect = () =>
  screen.getByRole<HTMLSelectElement>('combobox', { name: 'Sort by' });

// the query strings of all list requests from now on
export const recordListRequests = () => {
  const requests: URLSearchParams[] = [];
  server.events.on('request:start', ({ request }) => {
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname.endsWith('/discussions')) {
      requests.push(url.searchParams);
    }
  });
  return requests;
};
import type { Mock } from 'vitest';

import { createDiscussion } from '@/testing/data-generators';
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';
import { formatDate } from '@/utils/format';

import { default as DiscussionsRoute } from '../discussions';

beforeAll(() => {
  vi.spyOn(console, 'error').mockImplementation(() => {});
});

afterAll(() => 
... [21669 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features/discussions && cat api/*.ts
````
<details><summary>result, 7456 chars</summary>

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
... [4956 more characters]
````
</details>

**9. Bash** 
````
cat components/*.tsx hooks/* utils/*; cat ../../app/routes/app/discussions/*.tsx
````
<details><summary>result, 23534 chars</summary>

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
import { Trash } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { useDeleteDiscussion } from '../api/delete-discussion';

type DeleteDiscussionProps = {
  id: string;
};

export const DeleteDiscussion = ({ id }: DeleteDiscussionProps) => {
  const { addNotification } = useNotifications();
  const deleteDis
... [21034 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat components/ui/form/field-wrapper.tsx components/ui/form/select.tsx components/ui/md-preview/md-preview.tsx components/ui/link/link.tsx components/ui/table/table.tsx config/paths.ts testing/mocks/handlers/auth.ts; ls ../../../docs ..; cat ../.eslintrc.cjs | head -150; yarn --cwd .. vitest run 2>&1 | tail -30
````
<details><summary>result, 18865 chars</summary>

````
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
import { UseFormRegisterReturn } from 'react-hook-form';

import { cn } from '@/utils/cn';

import { FieldWrapper, FieldWrapperPassThroughProps } from './field-wrapper';

type Option = {
  label: React.ReactNode;
  value: string | number | string[];
};

type SelectFieldProps = FieldWrapperPassThroughProps & {
  options: Option[];
  className?: string;
  defaultValue?: string;
  registration: Partial<UseFormRegisterReturn>;
};

export const Select = (props: SelectFieldProps) => {
  const { label, options, error, className, defaultValue, registration } =
    props;
  return (
    <FieldWrapper label={label} error={error}>
      <select
        className={cn(
          'mt-1 block w-full rounded-md border-gray-600 py-2 pl-3 pr-10 text-base focus:border-blue-500 focus:outline-none focus:ring-blue-500 sm:text-sm',
          className,
        )}
        defaultValue={defaultValue}
        {...registration}
      >
        {options.map(({ label, value }) => (
          <option key={label?.toString()} value={value}>
            {label}
          </option>
        ))}
      </select>
    </FieldWrapper>
  );
};
import createDOMPurify from 'dompurify';
import { parse } from 'marked';

const DOMPurify = createDOMPurify(window);

export type MDPreviewProps = {
  value: string;
};

export const MDPreview = ({ value = '' }: MDPreviewProps) => {
  return (
    <div
      className="prose prose-slate w-full p-2"
      dangerouslySetInnerHTML={{
        __html: DOMPurify.sanitize(parse(value) as string),
      }}
    />
  );
};
import { Link as RouterLink, LinkProps } from 'react-router';

import { cn } from '@/utils/cn';

export const Link = ({ className, children, ...props }: LinkProps) => {
  return (
    <RouterLink
      className={cn('text-slate-600 hover:text-slate-900', classNa
... [16365 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat node_modules/react-query-auth/dist/index.js 2>/dev/null | head -60; ls node_modules/react-query-auth/dist; cat src/components/ui/button/button.tsx; ls src/components/ui/*/*stories* ; grep -rn "FormDrawer" src --include=*.stories.tsx; cat .storybook/preview.* 2>/dev/null; grep -rn "useLogout\|useLogin\|useRegister" src
````
<details><summary>result, 6588 chars</summary>

````
"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/index.tsx
var src_exports = {};
__export(src_exports, {
  configureAuth: () => configureAuth
});
module.exports = __toCommonJS(src_exports);
var import_react_query = require("@tanstack/react-query");
var import_react = __toESM(require("react"));
var import_jsx_runtime = require("react/jsx-runtime");
function configureAuth(config) {
  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
  const useUser = (options) => (0, import_react_query.useQuery)({
    queryKey: userKey,
    queryFn: userFn,
    ...options
  });
  const useLogin = (options) => {
    const queryClient = (0, import_react_query.useQueryClient)();
    const setUser = import_react.default.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return (0, import_react_query.useMutation)({
      mutationFn: loginFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuccess?.(user, ...rest);
      }
    });
  };
  const useRegister = (options) => {
    const queryClient = (0, import_react_query.useQueryClie
... [4088 more characters]
````
</details>

**12. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import sys
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)==count, (path, old, s.count(old))
    open(path,'w').write(s.replace(old,new))

p='src/testing/mocks/db.ts'
sub(p,"    pinned: Boolean,\n","    pinned: Boolean,\n    draft: Boolean,\n")
sub('src/types/api.ts',"  pinned: boolean;\n","  pinned: boolean;\n  draft: boolean;\n")

p='src/testing/mocks/utils.ts'
s=open(p).read()
s+='''
// a draft exists for its author only; whoever else asks for it has to get the
// same answer as for a discussion that does not exist
export const isDiscussionVisibleTo = (
  discussion: { teamId: string; authorId: string; draft: boolean },
  user: { id?: string; teamId?: string },
) =>
  discussion.teamId === user.teamId &&
  (!discussion.draft || discussion.authorId === user.id);

export const findVisibleDiscussion = (
  discussionId: string,
  user: { id?: string; teamId?: string },
) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
    },
  });
  return discussion && isDiscussionVisibleTo(discussion, user)
    ? discussion
    : null;
};
'''
open(p,'w').write(s)

p='src/testing/mocks/handlers/discussions.ts'
sub(p,"""  body: string;
};

const PAGE_SIZE""","""  body: string;
  draft?: boolean;
};

const PAGE_SIZE""")
sub(p,"""  sanitizeUser,
  networkDelay,
} from '../utils';""","""  sanitizeUser,
  networkDelay,
  findVisibleDiscussion,
  isDiscussionVisibleTo,
} from '../utils';""")
sub(p,"// only these fields may be set by clients, anything else (e.g. pinned) is ignored","""const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

// only these fields may be set by clients, anything else (e.g. pinned) is ignored""")
s=open(p).read()
a=s.index("    const where = {\n      id: {")
b=s.index("    if (discussion.pinned === pinned) {")
s=s[:a]+"""    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    const where = {
      id: {
        equals: discussionId,
      },
    };
"""+s[b:]
open(p,'w').write(s)

sub(p,""".filter((discussion) => discussion.title.toLowerCase().includes(q))""",""".filter(
          (discussion) =>
            isDiscussionVisibleTo(discussion, user ?? {}) &&
            discussion.title.toLowerCase().includes(q),
        )""")

# single discussion
s=open(p).read()
a=s.index("        const discussion = db.discussion.findFirst({\n          where: {\n            id")
b=s.index("        const result = {\n          ...discussion,")
s=s[:a]+"""        const discussion = findVisibleDiscussion(discussionId, user);

        if (!discussion) {
          return discussionNotFound();
        }

"""+s[b:]
open(p,'w').write(s)

sub(p,"""        ...p
... [16534 more characters]
````
<details><summary>result, 300 chars</summary>

````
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
````
</details>

I've added drafts, the privacy checks and the discard dialog. Next I'm fixing the Storybook setup, then writing tests and updating the notes.


**14. Bash** 
````
cat > .storybook/preview.tsx <<'EOF'
import React from 'react';
import { RouterProvider, createMemoryRouter } from 'react-router';
import '../src/index.css';

export const parameters = {
  actions: { argTypesRegex: '^on[A-Z].*' },
};

export const decorators = [
  (Story) => {
    // a data router: the form drawer blocks navigation, which needs one
    const router = createMemoryRouter([{ path: '*', element: <Story /> }]);
    return <RouterProvider router={router} />;
  },
];
EOF
cat > src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts <<'EOF'
import { api } from '@/lib/api-client';
import { createDiscussion, createUser, loginAsUser } from '@/testing/test-utils';
import { Discussion } from '@/types/api';

import { db } from '../../db';

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const draft = await createDiscussion({
    title: 'Delicate matter',
    teamId: author.teamId,
    authorId: author.id,
    draft: true,
    createdAt: 1000,
  });
  return { author, admin, member, draft };
};

const list = (params = {}): Promise<any> =>
  api.get('/discussions', { params });

// status and body, so that two answers can be compared as a whole
const answer = (request: Promise<unknown>) =>
  request.then(
    (body) => ({ status: 200, body }),
    (error) => ({
      status: error.response.status,
      body: error.response.data,
    }),
  );

const requests: [string, (id: string) => Promise<unknown>][] = [
  ['read', (id) => api.get(`/discussions/${id}`)],
  ['edit', (id) => api.patch(`/discussions/${id}`, { title: 'x' })],
  ['delete', (id) => api.delete(`/discussions/${id}`)],
  ['publish', (id) => api.put(`/discussions/${id}/publish`)],
  ['pin', (id) => api.put(`/discussions/${id}/pin`)],
  ['unpin', (id) => api.delete(`/discussions/${id}/pin`)],
  ['comment', (id) => api.post('/comments', { discussionId: id, body: 'x' })],
];

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

test('saves a draft only when asked to', async () => {
  const { author } = await setup();
  await loginAsUser(author);

  const draft: Discussion = await api.post('/discussions', {
    title: 'a',
    body: 'b',
    draft: true,
  });
  const published: Discussion = await api.post('/discussions', {
    title: 'a',
    body: 'b',
  });

  expect(draft.draft).toBe(true);
  expect(published.draft).toBe(false);
});

test('shows a draft to its author only, also in the numbers', async () => {
  const { author, admin, member, draft } = await setup();

  await loginAsUser(author);
  const own = await list();
  expect(own.data).toEqual([
    expect.objectContaining({ id: draft.id, draft: true }),
  ]);
  expect(own.meta.total).toBe(1);

  for (const other of [admin, member]) {
    await loginAsUser(other);
    for (const params of [{}, { q:
... [11646 more characters]
````
<details><summary>result, 9106 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx 50ms
src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts 21ms
    at /work/bulletproof-react/apps/react-vite/src/components/ui/drawer/drawer.tsx:53:59
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at $5d3850c4d0b4e6c7$export$3ddf2d174ce01153 (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dialog/dist/index.mjs:40:28)
    at FormDrawer (/work/bulletproof-react/apps/react-vite/src/components/ui/form/form-drawer.tsx:16:3)
    at TestForm (/work/bulletproof-react/apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx:22:53)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dismissable-layer/dist/index.mjs:30:42
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-primitive/dist/index.mjs:34:26
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-focus-scope/dist/index.mjs:22:19
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dialog/dist/index.mjs:237:28
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dial
... [6606 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/fix.py <<'EOF'
def sub(p,old,new,count=None):
    s=open(p).read(); assert old in s,(p,old); open(p,'w').write(s.replace(old,new))
p='src/testing/mocks/utils.ts'
sub(p,"user: { id?: string; teamId?: string },","user: { id?: string; teamId?: string } | null,")
sub(p,"""  discussion.teamId === user.teamId &&""","""  !!user &&
  discussion.teamId === user.teamId &&""")
for p in ['src/testing/mocks/handlers/discussions.ts','src/testing/mocks/handlers/comments.ts']:
    s=open(p).read().replace('user ?? {}','user'); open(p,'w').write(s)
p='src/components/ui/form/__tests__/form-drawer.test.tsx'
sub(p,"const closings: [string, () => Promise<void>][]","const closings: [string, () => Promise<unknown>][]")
p='src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx'
sub(p,"expect(db.discussion.getAll()[0].draft).toBe(true);","expect(stored('Quiet')?.draft).toBe(true);")
sub(p,"expect(db.discussion.getAll()[0].draft).toBe(false);","expect(stored('Loud')?.draft).toBe(false);")
sub(p,"""test('saves a draft from""","""// the mock database is kept from one test to the next
const stored = (title: string) =>
  db.discussion.findFirst({ where: { title: { equals: title } } });

test('saves a draft from""")
EOF
python3 -I /tmp/fix.py && npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; yarn -s vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL|Warning" | sort | uniq -c; yarn -s check-types; yarn -s lint; git status --short
````
<details><summary>result, 1695 chars</summary>

````
src/testing/mocks/handlers/comments.ts 14ms
      1       Tests  1 failed | 98 passed (99)
      1    × should create, render and delete discussions 7005ms
      1  FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
      1  Test Files  1 failed | 25 passed (26)
      4 Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
      4 Warning: An update to FocusScope inside a test was not wrapped in act(...).
     12 Warning: An update to Presence inside a test was not wrapped in act(...).
      1 ⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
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
 M src/testing/mocks/utils.ts
 M src/types/api.ts
?? src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-guard.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/discussion-badge.tsx
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
````
</details>

**16. Bash** 
````
for i in 1 2 3; do yarn -s vitest run src/app/routes/app/discussions/__tests__/discussions.test.tsx 2>&1 | grep -E "Tests |Error|expected|Unable|❯ src.*tsx:" | head -20; done
````
<details><summary>result, 77 chars</summary>

````
      Tests  1 passed (1)
      Tests  1 passed (1)
      Tests  1 passed (1)
````
</details>

**17. Bash** 
````
for i in 1 2 3; do yarn -s vitest run >/tmp/run$i.log 2>&1; grep -E "Tests |Test Files" /tmp/run$i.log; grep -A15 "Failed Tests" /tmp/run$i.log | head -30; done; nproc
````
<details><summary>result, 169 chars</summary>

````
 Test Files  26 passed (26)
      Tests  99 passed (99)
 Test Files  26 passed (26)
      Tests  99 passed (99)
 Test Files  26 passed (26)
      Tests  99 passed (99)
4
````
</details>

Three full runs in a row pass. Now I'll check the flows in a real browser, since jsdom only imitates Enter, Back and nested dialogs.


**18. Bash** 
````
ls -a . e2e; cat .env .env.example 2>/dev/null; cat playwright.config.ts vite.config.ts; which playwright; npm root -g
````
<details><summary>result, 2954 chars</summary>

````
.:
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

e2e:
.
..
.eslintrc.cjs
tests
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { defineConfig, devices } from '@playwright/test';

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
  }
... [454 more characters]
````
</details>

**19. Bash** 
````
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 200 yarn -s playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -v "^ M"; (yarn -s dev --port 3000 >/tmp/dev.log 2>&1 &) 
````
<details><summary>result, 1634 chars</summary>

````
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
?? src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-guard.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/discussion-badge.tsx
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
````
</details>

**20. Bash** 
````
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');
  const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
  const question = page.getByRole('dialog', { name: 'Discard changes?' });
  const drawer = page.getByRole('dialog', { name: 'Create Discussion' });

  await open();
  await page.keyboard.press('Escape');
  await expect(drawer).toBeHidden();

  await open();
  await page.getByLabel('Title').fill('Typed');
  await page.mouse.click(20, 300);
  await expect(question).toBeVisible();
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Typed');
  await page.goBack();
  await expect(question).toBeVisible();
  await page.screenshot({ path: 'tmp-question.png' });
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions$/);
  await expect(page.getByLabel('Title')).toHaveValue('Typed');
  await page.keyboard.press('Escape');
  await question.getByRole('button', { name: 'Discard' }).click();
  await expect(drawer).toBeHidden();

  // the page stays usable
  await open();
  await page.getByLabel('Body').fill('b');
  await page.getByLabel('Title').fill('Enter publishes');
  await page.getByLabel('Title').press('Enter');
  await expect(drawer).toBeHidden();
  await expect(page.getByRole('row', { name: /Enter publishes/ })).not.toContainText('Draft');

  await open();
  await page.getByLabel('Title').fill('Secret plan');
  await page.getByLabel('Body').fill('b');
  await page.getByRole('button', { name: 'Save as draft' }).click();
  await expect(drawer).toBeHidden();
  const row = page.getByRole('row', { name: /Secret plan/ });
  await expect(row).toContainText('Draft');
  await row.getByRole('link', { name: 'View' }).click();
  await expect(page.getByRole('button', { name: 'Publish' })).toBeVisible();
  await page.screenshot({ path: 'tmp-draft.png' });
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
  expect(errors).toEqual([]);
});
EOF
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 250 yarn -s playwright test -c tmp-pw.config.ts --reporter=line --workers=1 2>&1 | tail -30
````
<details><summary>result, 350 chars</summary>

````
Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  4 passed (42.8s)
````
</details>

**21. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-question.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-draft.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Browser checks pass, including the repository's own e2e tests. Now the product notes.


**23. Bash** 
````
rm tmp-pw.config.ts e2e/tests/zz-tmp.spec.ts tmp-question.png tmp-draft.png && rm -rf test-results playwright-report; pkill -f "vite --port 3000"; pkill -f "bin/vite"; cat > /tmp/doc.py <<'EOF'
p='../../docs/product.md'
s=open(p).read()
def sub(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)

sub("# Find and pin discussions\n\nSearch, sort, linkable list state and pinning on the Discussions page of `apps/react-vite`.",
"# Discussions\n\nSearch, sort, linkable list state, pinning and drafts on the Discussions page of `apps/react-vite`, and the app-wide rules for forms and messages.")

sub("""A team's discussion list is defined by a search term `q`, a sort and a page.
""","""A team's discussion list is defined by a search term `q`, a sort and a page. It holds the discussions the caller may see (see Drafts), so everything below, the counts included, leaves out other people's drafts.
""")
sub("""- A team has at most 3 pinned discussions at any time.""","""- A draft cannot be pinned.
- A team has at most 3 pinned discussions at any time.""")

sub("""## API

### `GET""","""### Drafts

- A discussion is a draft or published. A draft lets its author prepare it before the team sees it.
- Publishing makes it visible to the team and sets `createdAt` to that moment. There is no way back to a draft.
- The author edits and deletes a draft like any other discussion. It can be neither pinned nor commented on.

### Drafts are private

Until it is published, **nobody but its author may learn that a draft exists**, admins included: not through its title, not through a number that includes it, not in any other way.

- Every request that names another person's draft gets exactly the answer it gets for a discussion that does not exist.
- Lists, `total`, `totalPages` and every other count leave it out. Any new endpoint or number about discussions has to do the same (`findVisibleDiscussion` and `isDiscussionVisibleTo` in `src/testing/mocks/utils.ts`).
- Signing in, registering and signing out empty the query cache, so the next user of the same tab sees nothing the last one loaded.
- The mock's token is unsigned and its profile and registration endpoints store whatever fields they get, so the mock cannot stop someone who forges an identity. A real backend must.

## API

### `GET""")

sub("""### Pin and unpin
""","""### The `draft` field

Each `Discussion` also carries `draft: boolean` in every answer. In `db.ts`, `draft: Boolean` defaults to false, so previously stored mock data loads as published.

`POST {API_URL}/discussions` creates a draft when the body has `draft: true`.

### Publish

`PUT {API_URL}/discussions/:discussionId/publish`, without a body, publishes. Success is 200 with the updated discussion. **(owner)** Publishing a published discussion succeeds and changes nothing, `createdAt` included.

| Status | When |
| --- | --- |
| 401 | Not signed in |
| 403 | Signed in but not an admin |
| 404 `Discussion not found` | The id is no
... [5975 more characters]
````
<details><summary>result, 1643 chars</summary>

````
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
Checking formatting...
 Test Files  26 passed (26)
      Tests  99 passed (99)
tc=0
lint=0
M  apps/react-vite/.storybook/preview.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
A  apps/react-vite/src/components/ui/form/discard-changes-guard.tsx
M  apps/react-vite/src/components/ui/form/form-drawer.tsx
A  apps/react-vite/src/components/ui/form/form-guard.ts
M  apps/react-vite/src/components/ui/form/form.tsx
M  apps/react-vite/src/features/discussions/api/create-discussion.ts
A  apps/react-vite/src/features/discussions/api/publish-discussion.ts
M  apps/react-vite/src/features/discussions/components/create-discussion.tsx
A  apps/react-vite/src/features/discussions/components/discussion-badge.tsx
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/discussions/components/publish-discussion.tsx
A  apps/react-vite/src/lib/__tests__/auth-cache.test.tsx
M  apps/react-vite/src/lib/auth.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  docs/product.md
````
</details>

**24. Bash** 
````
git commit -q -F - <<'EOF'
Add private discussion drafts and ask before discarding form changes

- Drafts can be saved, edited, deleted and published; only their author
  can learn that they exist. Pinning and commenting on them is refused.
- PATCH, DELETE and POST /comments answer 404 for discussions the caller
  may not see; DELETE no longer reaches into other teams.
- The query cache is emptied on signing in, registering and signing out.
- Closing or leaving a changed drawer form asks "Discard changes?".
- docs/product.md describes the new state.
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 99 chars</summary>

````
16364d1 Add private discussion drafts and ask before discarding form changes
8132555 Initial commit
````
</details>

Drafts are built in `apps/react-vite` and committed as one commit (`16364d1`), with `docs/product.md` updated to match.

**What you get**
- **Drafts:** "Create Discussion" has a new "Save as draft" button. Drafts show "Draft" in the list and have a "Publish" button on their page. The mocked API handles saving, publishing and refusing pins and comments.
- **Privacy:** anyone but the author gets the same answer for a draft as for a discussion that doesn't exist, and drafts are left out of their lists and counts.
- **Lost text:** every closable form now asks "Discard changes?" if you changed something.
- **Messages:** saving a draft and publishing show no success message.

**Holes I closed on the way**
- An admin of another team could delete any discussion, and the reply included its contents.
- After signing out, the next user in the same tab could see what the previous one had loaded. Signing in, registering and signing out now clear that cache.

**Decided for you**
- **Publishing:** it takes one click with no confirmation, although it can't be undone. Add a confirmation if a misclick on a delicate draft worries you.
- **Enter key:** it still publishes, as before; saving a draft needs its button.
- **Missing discussions:** editing, deleting or commenting on one you can't see now returns 404.
- **Comments section:** it is hidden on a draft's page.
- **"Sent" forms:** a form counts as sent once the server accepts it, so closing it while it is still sending asks first. Text typed after sending keeps the form open.
- **Leaving the page:** Back and Forward ask too, and reloading or closing the tab shows the browser's own warning.
- **Login and registration:** these are pages you can't close, so they don't ask.
- **Existing messages:** "Discussion Updated" and "Discussion Deleted" still appear for drafts.

**Before there is a real backend:** the privacy rule holds for normal use, but not against someone who fakes their identity. The mock's login token is unsigned, and profile editing and registration accept any field, including the user ID. A real backend must prevent both.

**Checks**
- **Tests:** `yarn vitest run` passes (99 tests). One earlier full run had a single failure in an existing create-and-delete test, which did not recur in later runs; I don't know the cause.
- **Types and lint:** `yarn check-types` and `yarn lint` pass.
- **Browser:** the existing end-to-end tests and a temporary one for drafts and the discard dialog passed in Chromium. This needed a temporary setting to use the preinstalled browser.
- **Storybook:** I changed its setup so the form drawer still works there, but did not run it.

The work log is in `/work/handoff/worklog.md`.
