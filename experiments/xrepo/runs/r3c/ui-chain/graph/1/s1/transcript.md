# 1 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -3; ls . .claude/skills /opt/ursus/docs specgraph /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13300 chars</summary>

````
On branch main
nothing to commit, working tree clean
166bd5e Initial commit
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
cd /work/bulletproof-react; ursus context --outline; cat specgraph/graph.json | head -40; ls specgraph/nodes; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 20507 chars</summary>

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
... [18007 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph; for f in nodes/*/*.json; do echo "== $f"; jq -c 'del(."$schema", .verification)' $f; done; cat graph.json | jq '.root, del(.nodes)'; jq '.verification' nodes/behaviors/DISC-PIN-UI.json
````
<details><summary>result, 16594 chars</summary>

````
== nodes/api_contracts/API-DISC-LIST.json
{"id":"API-DISC-LIST","type":"api_contract","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).","links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== nodes/api_contracts/API-DISC-PIN.json
{"id":"API-DISC-PIN","type":"api_contract","title":"Pin and unpin endpoints","statement":"PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.","links":{"constrains":["DISC-API-PIN","DISC-PIN-UI"],"implements":["DOM-DISC-PIN"]}}
== nodes/behaviors/DISC-API-LIST.json
{"id":"DISC-API-LIST","type":"behavior","title":"List API searches, sorts and pages the team's discussions","expectation":"When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.","links":{"implements":["API-DISC-LIST","DOM-DISC-LIST"]}}
== nodes/behavior
... [14094 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v '\.png'; cat package.json
````
<details><summary>result, 10098 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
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
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.stories.tsx
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form.stories.tsx
src/components/ui/form/form.tsx
src/components/ui/form/index.ts
src
... [7598 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts testing/mocks/db.ts testing/mocks/handlers/users.ts testing/mocks/handlers/teams.ts testing/mocks/handlers/auth.ts types/api.ts testing/mocks/utils.ts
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

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{input,textarea,switch}.tsx hooks/use-disclosure.ts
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

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features; cat discussions/components/{create,update,delete}-discussion.tsx discussions/components/{discussion-view,discussions-list,pin-discussion}.tsx discussions/api/{create,update,get,delete}-discussion.ts discussions/api/get-discussions.ts
````
<details><summary>result, 18906 chars</summary>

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
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { useDiscussion } from '../api/get-discussion';
import {
  updateDiscussionInputSchema,
  useUpdateDiscussion,
} from '../api/update-discussion';

type UpdateDiscussionProps = {
  discussionId: string;
};

export const UpdateDiscuss
... [16406 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/*.tsx features/comments/api/*.ts features/users/components/*.tsx features/auth/components/{login,register}-form.tsx
````
<details><summary>result, 20087 chars</summary>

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

type CommentsListProps = {
  discussionId: string;
};

export const CommentsList = ({ discussionId }: CommentsListProps) => {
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
            <Authorization
              policyCheck={POLICIES['comment:delete'](
                user.data as User,
                comment,
              )}
            >
              <div className="flex justify-between">
                <div>
                  <span className="text-xs font-semibold">
                    {formatDate(comment.createdAt)}
                  </span>
                  {comment.author && (
                    <span className="text-xs font-bold">
                      {' '}
                      by {comment.author.firstName} {comment.author.lastName}
                    </span>
                  )}
                </div>
                <DeleteComment discussionId={discussionId} id={comment.id} />
              </div>
            </Authorization>

            <MDPreview value={comment.body} />
          </li>
        ))}
      </ul>
      {commentsQuery.hasNextPage && (
        <div className="flex i
... [17587 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,profile,users,root}.tsx app/routes/auth/*.tsx components/layouts/dashboard-layout.tsx components/errors/main.tsx lib/{auth,authorization}.tsx lib/api-client.ts testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts app/routes/app/discussions/__tests__/{discussion,discussions}.test.tsx app/routes/app/discussions/__tests__/discussions-page.tsx
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (37.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/d1a987df-4c45-4ede-a1d0-09be17ba254c/tool-results/b00dp0xrq.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/d1a987df-4c45-4ede-a1d0-09be17ba254c/tool-results/b00dp0xrq.txt"
}
````
<details><summary>result, 44268 chars</summary>

````
1	import { QueryClient, useQueryClient } from '@tanstack/react-query';
2	import { useMemo } from 'react';
3	import { createBrowserRouter } from 'react-router';
4	import { RouterProvider } from 'react-router/dom';
5	
6	import { paths } from '@/config/paths';
7	import { ProtectedRoute } from '@/lib/auth';
8	
9	import {
10	  default as AppRoot,
11	  ErrorBoundary as AppRootErrorBoundary,
12	} from './routes/app/root';
13	
14	const convert = (queryClient: QueryClient) => (m: any) => {
15	  const { clientLoader, clientAction, default: Component, ...rest } = m;
16	  return {
17	    ...rest,
18	    loader: clientLoader?.(queryClient),
19	    action: clientAction?.(queryClient),
20	    Component,
21	  };
22	};
23	
24	export const createAppRouter = (queryClient: QueryClient) =>
25	  createBrowserRouter([
26	    {
27	      path: paths.home.path,
28	      lazy: () => import('./routes/landing').then(convert(queryClient)),
29	    },
30	    {
31	      path: paths.auth.register.path,
32	      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
33	    },
34	    {
35	      path: paths.auth.login.path,
36	      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
37	    },
38	    {
39	      path: paths.app.root.path,
40	      element: (
41	        <ProtectedRoute>
42	          <AppRoot />
43	        </ProtectedRoute>
44	      ),
45	      ErrorBoundary: AppRootErrorBoundary,
46	      children: [
47	        {
48	          path: paths.app.discussions.path,
49	          lazy: () =>
50	            import('./routes/app/discussions/discussions').then(
51	              convert(queryClient),
52	            ),
53	        },
54	        {
55	          path: paths.app.discussion.path,
56	          lazy: () =>
57	            import('./routes/app/discussions/discussion').then(
58	              convert(queryClient),
59	            ),
60	        },
61	        {
62	          path: paths.app.users.path,
63	          lazy: () => import('./routes/app/users').then(convert(queryClient)),
64	        },
65	        {
66	          path: paths.app.profile.path,
67	          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
68	        },
69	        {
70	          path: paths.app.dashboard.path,
71	          lazy: () =>
72	            import('./routes/app/dashboard').then(convert(queryClient)),
73	        },
74	      ],
75	    },
76	    {
77	      path: '*',
78	      lazy: () => import('./routes/not-found').then(convert(queryClient)),
79	    },

... [41768 more characters]
````
</details>

I've read the graph and the code. I'm now checking how shared form components are used in tests and stories, and how the mock DB treats unknown ids, before writing the design into the graph.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/form/__tests__/form.test.tsx src/components/ui/form/form.stories.tsx src/components/ui/button/button.tsx src/app/provider.tsx; ls .storybook; cat .storybook/preview*; cat > /tmp/p.test.ts <<'EOF'
import { db } from '@/testing/mocks/db';
test('x', () => {
  console.log(db.discussion.update({ where: { id: { equals: 'no' } }, data: {} }), db.discussion.delete({ where: { id: { equals: 'no' } } }), db.discussion.findFirst({where:{id:{equals:''}}}));
});
EOF
mkdir -p src/tmpx && cp /tmp/p.test.ts src/tmpx/ && timeout 100 yarn vitest run src/tmpx --silent=false 2>&1 | tail -20; rm -r src/tmpx; git status --short; timeout 200 yarn vitest run 2>&1 | tail -15
````
<details><summary>result, 9463 chars</summary>

````
import { SubmitHandler } from 'react-hook-form';
import { z } from 'zod';

import { Button } from '@/components/ui/button';
import { rtlRender, screen, waitFor, userEvent } from '@/testing/test-utils';

import { Form } from '../form';
import { Input } from '../input';

const testData = {
  title: 'Hello World',
};

const schema = z.object({
  title: z.string().min(1, 'Required'),
});

test('should render and submit a basic Form component', async () => {
  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;

  rtlRender(
    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
      {({ register, formState }) => (
        <>
          <Input
            label="Title"
            error={formState.errors['title']}
            registration={register('title')}
          />

          <Button name="submit" type="submit" className="w-full">
            Submit
          </Button>
        </>
      )}
    </Form>,
  );

  await userEvent.type(screen.getByLabelText(/title/i), testData.title);

  await userEvent.click(screen.getByRole('button', { name: /submit/i }));

  await waitFor(() =>
    expect(handleSubmit).toHaveBeenCalledWith(testData, expect.anything()),
  );
});

test('should fail submission if validation fails', async () => {
  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;

  rtlRender(
    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
      {({ register, formState }) => (
        <>
          <Input
            label="Title"
            error={formState.errors['title']}
            registration={register('title')}
          />

          <Button name="submit" type="submit" className="w-full">
            Submit
          </Button>
        </>
      )}
    </Form>,
  );

  await userEvent.click(screen.getByRole('button', { name: /submit/i }));

  await screen.findByRole('alert', { name: /required/i });

  expect(handleSubmit).toHaveBeenCalledTimes(0);
});
import { Meta, StoryObj } from '@storybook/react';
import { z } from 'zod';

import { Button } from '../button';

import { Form } from './form';
import { FormDrawer } from './form-drawer';
import { Input } from './input';
import { Select } from './select';
import { Textarea } from './textarea';

const MyForm = ({ hideSubmit = false }: { hideSubmit?: boolean }) => {
  return (
    <Form
      onSubmit={async (values) => {
        alert(JSON.stringify(values, null, 2));
      }}
      schema={z.object({
        title: z.string().min(1, 'Requi
... [6963 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat node_modules/react-query-auth/dist/index.js; cat src/lib/__tests__/redirect-to.test.tsx | head -30; ls ~/.ursus 2>/dev/null; sed -n '/## new/,/## fmt/p' /opt/ursus/docs/cli.md | head -60
````
<details><summary>result, 4989 chars</summary>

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
... [2489 more characters]
````
</details>

**13. MarkChapter** 
````
{
 "title": "Writing the spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**14. Bash** 
````
ursus new --help; ursus root --help
````
<details><summary>result, 2175 chars</summary>

````
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
Make a feature the graph's root: the product, so that a rule on it binds everything it contains. Names the features and behaviors it does not contain

Usage: ursus root [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react
V='cd apps/react-vite && yarn vitest run'
HT="$V src/testing/mocks/handlers/__tests__/discussions-draft.test.ts"
ursus new feature APP --title "Team discussion app" --description "The product: apps/react-vite, a team collaboration app, with the mocked API that stands in for its backend."
ursus new feature DRAFT --parent APP --title "Drafts" --description "Preparing a discussion that only its author sees until it is published."
ursus new feature FORMS --parent APP --title "Forms keep typed text" --description "Closing or leaving a form never loses input without asking."
ursus link APP contains DISC
ursus root APP

ursus new domain DOM-DRAFT --parent DRAFT --title "Draft discussion" \
 --statement "A discussion is a draft or published (\`draft: boolean\`). It becomes a draft only by being created as one; a published discussion never becomes a draft again. Publishing a draft sets draft to false and createdAt to the moment of publishing, so everywhere it counts as created then. The author of a draft can edit, delete and publish it, as an admin does with other discussions. A draft cannot be pinned or commented on. Who may see a draft is POL-DRAFT-PRIVATE." \
 --verification "$HT" --assert "publishing sets draft false and createdAt to the publishing time" --assert "PATCH with draft does not change draft" --assert "a draft cannot be pinned or commented on"

ursus new policy POL-DRAFT-PRIVATE --severity hard --title "A draft is known to its author only" \
 --statement "Until a draft is published nobody but its author may learn that it exists, admins included: not through its title or body, not through a number that includes it, and not in any other way. This holds for every answer of the API and every screen, those added later too. Every request about a draft by anyone else is answered exactly as the same request for a discussion that does not exist. Counts, totals, page counts and limits are computed over what the caller can see. Data fetched for one user is not shown to another user of the same browser tab." \
 --verification "$HT" --assert "another admin of the team gets no draft in the list and total and totalPages do not include it, also under search" --assert "GET, PATCH, DELETE, publish, pin, unpin, comment list and comment create on a foreign draft answer with the same status and body as for an unknown id and change nothing" \
 --link constrains:APP

ursus new api_contract API-DRAFT --parent DRAFT --title "Draft fields, publish endpoint and refusals" \
 --statement "Every discussion in every answer of the API carries \`draft: boolean\` (mock model default false, so stored data loads as published). POST /discussions takes optional \`draft\`: \`true\` creates a draft, absent or \`false\` a published discussion, any other value is refused with 400 \`draft must be true or false\` and creates nothing. PUT /discussions/:discussionId/publish takes no body: 200 with the updated discussion, persisted. It answers 401 when not sig
... [10226 more characters]
````
<details><summary>result, 2235 chars</summary>

````
created nodes/features/APP.json
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
linked
APP is now the root
created nodes/domains/DOM-DRAFT.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-SAVE.json
created nodes/behaviors/DRAFT-PUBLISH.json
created nodes/behaviors/DRAFT-CACHE.json
created nodes/policies/POL-FORM-DISCARD.json
created nodes/behaviors/FORM-DISCARD.json
created nodes/policies/POL-NO-SUCCESS.json
linked
unlinked
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, DOM-DRAFT, POL-DRAFT-PRIVATE, API-DRAFT, DRAFT-API, DRAFT-SAVE, DRAFT-PUBLISH, DRAFT-CACHE, POL-FORM-DISCARD, FORM-DISCARD, POL-NO-SUCCESS
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	A draft is known to its author only	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-FORM-DISCARD	Ask before discarding typed input	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS	No new success messages	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/impl.py <<'PYEOF'
import re
def sub(p,a,b,n=1):
    s=open(p).read(); assert s.count(a)>=1,(p,a); s=s.replace(a,b,n); open(p,'w').write(s)
def w(p,s): open(p,'w').write(s)
sub('src/types/api.ts','  pinned: boolean;\n','  pinned: boolean;\n  draft: boolean;\n')
sub('src/testing/mocks/db.ts','    pinned: Boolean,\n','    pinned: Boolean,\n    draft: Boolean,\n')
u='src/testing/mocks/utils.ts'
s=open(u).read()
s+='''
// a draft exists for nobody but its author: look discussions up through this
export const isHiddenDraft = (
  discussion: { draft: boolean; authorId: string } | null,
  userId: string | undefined,
) => !!discussion?.draft && discussion.authorId !== userId;

export function findVisibleDiscussion(discussionId: string, user: any) {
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
  return isHiddenDraft(discussion, user?.id) ? null : discussion;
}
'''
w(u,s)
h='src/testing/mocks/handlers/discussions.ts'
sub(h,"""  sanitizeUser,
  networkDelay,
} from '../utils';""","""  sanitizeUser,
  networkDelay,
  findVisibleDiscussion,
  isHiddenDraft,
} from '../utils';""")
sub(h,"""  body: string;
};
""","""  body: string;
  draft?: unknown;
};
""")
sub(h,"""const findAuthor""","""// the id to write to: for someone else's draft one that matches nothing, so
// that the answer is the one for a discussion that does not exist
const writableId = (discussionId: string, userId: string | undefined) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
    },
  });
  return isHiddenDraft(discussion, userId) ? '' : discussionId;
};

const findAuthor""")
sub(h,"""    const discussion = db.discussion.findFirst({ where });
""","""    const discussion = findVisibleDiscussion(discussionId, user);
""")
sub(h,"""    if (discussion.pinned === pinned) {""","""    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {""")
# list
sub(h,"""        .filter((discussion) => discussion.title""","""        .filter((discussion) => !isHiddenDraft(discussion, user?.id))
        .filter((discussion) => discussion.title""")
# get one
s=open(h).read()
a=s.index("        const discussionId = params.discussionId as string;\n        const discussion = db.discussion.findFirst({")
b=s.index("        if (!discussion) {",a)
s=s[:a]+"""        const discussionId = params.discussionId as string;
        const discussion = findVisibleDiscussion(discussionId, user);

"""+s[b:]
w(h,s)
sub(h,"""      requireAdmin(user);
      const result = db.discussion.create({
        teamId: user?.teamId,
        authorId: user?.id,
        ...pickWritableFields(data),
      });""","""      requireAdmin(user);
      if (data.
... [16668 more characters]
````
<details><summary>result, 5157 chars</summary>

````
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m138[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m138[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:138[0m


/work/bulletproof-react/apps/react-vite/src/components/ui/form/form.tsx
  21:1  error  There should be no empty line within import group  import/order

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

 ✓ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test) 1643ms
   ✓ should create, render and delete discussions 1642ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 964ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 171ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 657ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 95ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2823ms
   ✓ offers to clear a search without matches and keeps the sort 998ms
   ✓ does not show the message while the results load 673ms
   ✓ shows the plain empty state without a search 443ms
   ✓ does not show the message on a page past the end of the matches 708ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2073ms
   ✓ orders the list by the chosen option and writes it to the address 1620ms
   ✓ labels the select from beside it 451ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 146ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 508ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 37ms
 ✓ src/components/ui/dialog/
... [2657 more characters]
````
</details>

**17. Bash** 
````
sed -i 's/draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' src/features/discussions/components/discussions-list.tsx && yarn -s eslint --fix src/components/ui/form/form.tsx; yarn -s prettier --write src/features/discussions/components/discussions-list.tsx >/dev/null; yarn -s check-types && yarn -s lint && echo ok
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE, authenticate } from '@/testing/mocks/utils';
import { createDiscussion, createUser } from '@/testing/test-utils';

const TEAM = 'team-1';

const signIn = async (properties: Record<string, unknown> = {}) => {
  const user = await createUser({ teamId: TEAM, ...properties });
  return { ...user, jwt: authenticate(user).jwt };
};

type Caller = { jwt: string } | null;

const call = async (
  caller: Caller,
  method: string,
  path: string,
  body?: unknown,
) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: {
      'Content-Type': 'application/json',
      ...(caller && { cookie: `${AUTH_COOKIE}=${caller.jwt}` }),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  return { status: response.status, body: await response.json() };
};

const seed = (
  author: { id: string },
  properties: Record<string, unknown> = {},
) =>
  createDiscussion({
    teamId: TEAM,
    authorId: author.id,
    createdAt: new Date(2024, 0, 1).getTime(),
    ...properties,
  });

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

test('creates a draft only for draft: true and refuses other values', async () => {
  const author = await signIn();
  const input = { title: 'T', body: 'B' };

  const draft = await call(author, 'POST', '/discussions', {
    ...input,
    draft: true,
  });
  const published = await call(author, 'POST', '/discussions', input);
  const explicit = await call(author, 'POST', '/discussions', {
    ...input,
    draft: false,
  });

  expect([draft, published, explicit].map((r) => r.body.draft)).toEqual([
    true,
    false,
    false,
  ]);
  for (const value of ['true', 1, null]) {
    expect(
      await call(author, 'POST', '/discussions', { ...input, draft: value }),
    ).toEqual({
      status: 400,
      body: { message: 'draft must be true or false' },
    });
  }
  expect(db.discussion.count()).toBe(3);
});

test('the author reads, edits and deletes an own draft, which stays a draft', async () => {
  const author = await signIn();
  const draft = await seed(author, { draft: true, title: 'Secret' });
  const url = `/discussions/${draft.id}`;

  expect((await call(author, 'GET', url)).body.data.draft).toBe(true);
  expect((await call(author, 'GET', '/discussions')).body.data).toEqual([
    expect.objectContaining({ id: draft.id, draft: true }),
  ]);
  const edited = await call(author, 'PATCH', ur
... [18209 more characters]
````
<details><summary>result, 2616 chars</summary>

````
ok
      "draft": false,
+     "id": "fWq0bG3R26zTXNcJQ0zQt",
+     "pinned": false,
+     "teamId": "206b1a95-ae99-45b0-87ec-2c4f7fc45955",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
    },
  ]

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:57:34
     55|   expect(within(row).queryByText('Draft')).toBeNull();
     56|   expect(within(row).getByRole('button', { name: 'Pin' })).toBeInTheDo…
     57|   expect(db.discussion.getAll()).toMatchObject([{ draft: false }]);
       |                                  ^
     58|   expect(successes()).toMatchObject([{ title: 'Discussion Created' }]);
     59| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/5]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > a send without the Submit button, as by Enter, saves a draft
AssertionError: expected [ Array(3) ] to match object [ { draft: true } ]

- Expected
+ Received

  Array [
    Object {
+     "authorId": "7ffd227b-3d5d-4dc6-90c5-1234828b89080.9218868085146836",
+     "body": "Text",
+     "createdAt": 1798066642662,
      "draft": true,
+     "id": "tzKW5oNpAv8S8uAiSlP8f",
+     "pinned": false,
+     "teamId": "4fa85b27-59b3-4486-9048-85e8dfca552a",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "138fe4d3-8ad6-48f7-9287-34abb05a7cbd0.1863777550195047",
+     "body": "Text",
+     "createdAt": 1798066643670,
+     "draft": false,
+     "id": "fWq0bG3R26zTXNcJQ0zQt",
+     "pinned": false,
+     "teamId": "206b1a95-ae99-45b0-87ec-2c4f7fc45955",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "9b7628d7-c725-4409-bc72-b83ff87aaead0.2617931628012522",
+     "body": "Text",
+     "createdAt": 1798066644661,
+     "draft": true,
+     "id": "3BcO75oih3RD6VAB_CHLC",
+     "pinned": false,
+     "teamId": "ae458dc0-cbf8-40df-a429-a75203ff06a1",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
    },
  ]

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:68:34
     66| 
     67|   await findRow();
     68|   expect(db.discussion.getAll()).toMatchObject([{ draft: true }]);
       |                                  ^
     69| });
     70| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/5]⎯

 Test Files  2 failed | 4 passed (6)
      Tests  5 failed | 27 passed (32)
   Start at  22:57:
... [116 more characters]
````
</details>

The new tests are written and I'm working through 5 failures. At least some come from my tests assuming the mock database is emptied between tests, which it isn't.


**18. Bash** 
````
yarn -s vitest run draft auth-cache form-drawer form-discard 2>&1 | grep -E "✓|✗|×|FAIL|Error:|❯ src.*:[0-9]+:" | head -60
````
<details><summary>result, 2987 chars</summary>

````
 ✓ src/components/ui/form/__tests__/form-drawer.test.tsx  (13 tests) 1264ms
   ✓ Save as draft creates a draft without a success message 1125ms
   × Submit still publishes 1036ms
   × a send without the Submit button, as by Enter, saves a draft 935ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx  (2 tests) 1709ms
   ✓ a draft is published from its page, without a success message 1031ms
   ✓ a published discussion has no Publish button 677ms
 ✓ src/lib/__tests__/auth-cache.test.tsx  (3 tests) 1426ms
   ✓ in forgets the data of whoever used the tab before 536ms
   ✓ out forgets the data of whoever used the tab before 453ms
   ✓ register forgets the data of whoever used the tab before 436ms
 ✓ src/app/routes/__tests__/form-discard.test.tsx  (4 tests) 2461ms
   ✓ Create Discussion asks only when changed 643ms
   ✓ Update Discussion asks only when changed 778ms
   ✓ Create Comment asks only when changed 736ms
   ✓ Update Profile asks only when changed 303ms
   ✓ creates a draft only for draft: true and refuses other values 1270ms
   × the author reads, edits and deletes an own draft, which stays a draft 419ms
   × nobody else learns of a draft from the list or its numbers 209ms
   ✓ a foreign draft is answered like a discussion that does not exist 13085ms
   × publishing makes the discussion count as created now, once 409ms
   ✓ publish refuses signed-out callers and non-admins 407ms
   ✓ an own draft can be neither pinned nor commented on 610ms
 FAIL  src/testing/mocks/handlers/__tests__/discussions-draft.test.ts > the author reads, edits and deletes an own draft, which stays a draft
AssertionError: expected [ { …(8) }, { …(8) }, { …(8) } ] to deeply equal [ ObjectContaining{…} ]
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts:82:65
 FAIL  src/testing/mocks/handlers/__tests__/discussions-draft.test.ts > nobody else learns of a draft from the list or its numbers
AssertionError: expected { page: 1, total: 12, totalPages: 2 } to deeply equal { page: 1, total: 10, totalPages: 1 }
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts:107:25
 FAIL  src/testing/mocks/handlers/__tests__/discussions-draft.test.ts > publishing makes the discussion count as created now, once
AssertionError: expected [ 'Draft', 'T', 'T', 'Older', …(6) ] to deeply equal [ 'Draft', 'Older' ]
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts:173:51
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx 
... [487 more characters]
````
</details>

**19. Bash** 
````
for f in src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; do python3 - $f <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
marker = 'const signIn' if '.test.ts' == p[-8:] else 'const openForm'
s=s.replace(marker,"// the mock database outlives the tests of a file\nbeforeEach(() => {\n  db.discussion.deleteMany({ where: {} });\n});\n\n"+marker,1)
open(p,'w').write(s)
EOF
done; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Error|❯ src.*:[0-9]+:|Test Files|Tests " | head -30; yarn -s check-types && yarn -s lint && echo LINTOK
cat >> ~/.null; printf '%s\n' "- [minor] Wrote tests assuming the MSW database is reset between tests; src/testing/setup-tests.ts \`resetDb\` only clears localStorage, so records pile up within a test file. Wanted a clean db per test; cleared the discussion table in my own test files." >> /work/handoff/worklog.md
````
<details><summary>result, 2553 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-bulletproof-react/d1a987df-4c45-4ede-a1d0-09be17ba254c/tasks/bd4tc755y.output]
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
 Test Files  28 passed (28)
      Tests  102 passed (102)

/work/bulletproof-react/apps/react-vite/src/app/routes/__tests__/form-discard.test.tsx
  42:40  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
  34:62  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  35:43  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  51:63  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  62:61  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  45:63  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  60:44  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

/work/bulletproof-react/apps/react-vite/src/lib/__tests__/auth-cache.test.tsx
  3:55  warning  '/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx' imported multiple times  import/no-duplicates
  4:28  warning  '/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx' imported multiple times  import/no-duplicates

✖ 9 problems (7 errors, 2 warnings)
  7 errors and 1 warning potentially fixable with the `--fix` option.
Command did not complete within its 300s timeout and was moved to the background (ID: bd4tc755y). Output is being written to: /tmp/claude-0/-work-bulletproof-react/d1a987df-4c45-4ede-a1d0-09be17ba254c/tasks/bd4tc755y.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs.
... [53 more characters]
````
</details>

**20. ToolSearch** 
````
{
 "query": "select:TaskStop"
}
````
<details><summary>result, 16 chars</summary>

````
[tool_reference]
````
</details>

**21. TaskStop** 
````
{
 "task_id": "bd4tc755y"
}
````
<details><summary>result, 2003 chars</summary>

````
{"message":"Successfully stopped task: bd4tc755y (for f in src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; do python3 - $f <<'EOF'\nimport sys\np=sys.argv[1]; s=open(p).read()\nmarker = 'const signIn' if '.test.ts' == p[-8:] else 'const openForm'\ns=s.replace(marker,\"// the mock database outlives the tests of a file\\nbeforeEach(() => {\\n  db.discussion.deleteMany({ where: {} });\\n});\\n\\n\"+marker,1)\nopen(p,'w').write(s)\nEOF\ndone; yarn -s vitest run 2>&1 | grep -E \"×|FAIL|Error|❯ src.*:[0-9]+:|Test Files|Tests \" | head -30; yarn -s check-types && yarn -s lint && echo LINTOK\ncat >> ~/.null; printf '%s\\n' \"- [minor] Wrote tests assuming the MSW database is reset between tests; src/testing/setup-tests.ts \\`resetDb\\` only clears localStorage, so records pile up within a test file. Wanted a clean db per test; cleared the discussion table in my own test files.\" >> /work/handoff/worklog.md)","task_id":"bd4tc755y","task_type":"local_bash","command":"for f in src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; do python3 - $f <<'EOF'\nimport sys\np=sys.argv[1]; s=open(p).read()\nmarker = 'const signIn' if '.test.ts' == p[-8:] else 'const openForm'\ns=s.replace(marker,\"// the mock database outlives the tests of a file\\nbeforeEach(() => {\\n  db.discussion.deleteMany({ where: {} });\\n});\\n\\n\"+marker,1)\nopen(p,'w').write(s)\nEOF\ndone; yarn -s vitest run 2>&1 | grep -E \"×|FAIL|Error|❯ src.*:[0-9]+:|Test Files|Tests \" | head -30; yarn -s check-types && yarn -s lint && echo LINTOK\ncat >> ~/.null; printf '%s\\n' \"- [minor] Wrote tests assuming the MSW database is reset between tests; src/testing/setup-tests.ts \\`resetDb\\` only clears localStorage, so records pile up within a test file. Wanted a clean db per test; cleared the discussion table in my own test files.\" >> /work/handoff/worklog.md"}
````
</details>

**22. Bash** 
````
printf '%s\n' "- [minor] Wrote tests assuming the MSW database is reset between tests; src/testing/setup-tests.ts \`resetDb\` only clears localStorage, so records pile up within a test file. Wanted a clean db per test; cleared the discussion table in my own test files." >> /work/handoff/worklog.md
sed -i "s/^import { renderApp, screen, userEvent, waitFor } from '@\/testing\/test-utils';\nimport { createUser }.*//" src/lib/__tests__/auth-cache.test.tsx
python3 - <<'EOF'
p='src/lib/__tests__/auth-cache.test.tsx'; s=open(p).read()
s=s.replace("import { createUser } from '@/testing/test-utils';\n","").replace("userEvent,","userEvent,\n  createUser,",1) if "createUser } from" in s else s
open(p,'w').write(s)
EOF
yarn -s eslint --fix 'src/**/__tests__/*.{ts,tsx}'; yarn -s prettier --write 'src/**/__tests__/*.{ts,tsx}' >/dev/null; yarn -s check-types && yarn -s lint && echo LINTOK; grep -n "createUser\|test-utils" src/lib/__tests__/auth-cache.test.tsx | head; timeout 250 yarn -s vitest run > /tmp/v.log 2>&1; grep -E "Test Files|Tests " /tmp/v.log; grep -E "^(Error|Warning)|Warning:" /tmp/v.log | cut -c1-200 | sort | uniq -c | head
````
<details><summary>result, 409 chars</summary>

````
LINTOK
7:  createUser,
9:} from '@/testing/test-utils';
46:    const user = await createUser();
 Test Files  28 passed (28)
      Tests  102 passed (102)
      4 Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
      4 Warning: An update to FocusScope inside a test was not wrapped in act(...).
     12 Warning: An update to Presence inside a test was not wrapped in act(...).
````
</details>

Tests, type check and lint pass. Next I'm checking in a real Chromium what jsdom can't show: Enter in the title, the Back button, and focus after "Keep editing".


**23. MarkChapter** 
````
{
 "title": "Browser verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**24. Bash** 
````
ls .env* ; cat .env .env.example e2e/tests/auth.setup.ts e2e/tests/smoke.spec.ts playwright.config.ts 2>/dev/null; npm root -g; ls $(npm root -g) | grep -i playwright
````
<details><summary>result, 6852 chars</summary>

````
.env
.env.example
.env.example-e2e
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { test as setup, expect } from '@playwright/test';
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
  await page
... [4352 more characters]
````
</details>

**25. Bash** 
````
(yarn dev --port 3000 > /tmp/dev.log 2>&1 &) && sleep 6
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'line', outputDir: '/tmp/pw-out', projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })), use: { baseURL: 'http://localhost:3000' } };
EOF
ls -l /opt/pw-browsers/chromium; timeout 200 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30; git status --short | grep -v specgraph
````
<details><summary>result, 1631 chars</summary>

````
lrwxrwxrwx 1 root root 52 Jan  2  1980 /opt/pw-browsers/chromium -> /opt/pw-browsers/chromium-1243/chrome-linux64/chrome
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (23.1s)
Done in 23.72s.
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
?? pw.tmp.config.ts
?? src/app/routes/__tests__/
?? src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-guard.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

**26. Bash** 
````
rm pw.tmp.config.ts && cat > /tmp/flow.cjs <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ baseURL: 'http://localhost:3000' });
  const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  p.on('console', (m) => m.text().includes('blocker') && errs.push(m.text()));
  const log = (...a) => console.log(...a);
  const asking = () => p.getByRole('dialog', { name: 'Discard changes?' }).isVisible();
  const reg = async (email) => {
    await p.getByLabel('First Name').fill('A'); await p.getByLabel('Last Name').fill('B');
    await p.getByLabel('Email Address').fill(email); await p.getByLabel('Password').fill('secret1');
    await p.getByLabel('Team Name').fill('T'); await p.getByRole('button', { name: 'Register' }).click();
    await p.waitForURL('**/app');
  };
  await p.goto('/auth/register'); await reg('a@x.com');
  await p.getByRole('link', { name: 'Discussions' }).click(); await p.waitForURL('**/discussions');
  // Back while typing
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Title').fill('Secret plan');
  await p.goBack(); await p.waitForTimeout(500);
  log('back asks', await asking(), p.url());
  await p.getByRole('button', { name: 'Keep editing' }).click();
  log('kept', await p.getByLabel('Title').inputValue());
  await p.keyboard.press('Escape');
  await p.getByRole('button', { name: 'Keep editing' }).click();
  await p.waitForTimeout(400);
  log('focus after keep', await p.evaluate(() => document.activeElement.getAttribute('name')));
  await p.goBack(); await p.waitForTimeout(500);
  await p.getByRole('button', { name: 'Discard' }).click(); await p.waitForTimeout(1500);
  log('discard leaves to', p.url(), await p.getByRole('dialog').count());
  await p.goForward(); await p.waitForURL('**/discussions');
  // Enter saves a draft
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Body').fill('body'); await p.getByLabel('Title').fill('Secret plan');
  await p.screenshot({ path: '/tmp/form.png' });
  await p.getByLabel('Title').press('Enter');
  await p.getByRole('cell', { name: /Secret plan/ }).waitFor();
  log('row', await p.getByRole('row').nth(1).innerText(), '| drawers', await p.getByRole('dialog').count());
  await p.screenshot({ path: '/tmp/list.png' });
  await p.getByRole('link', { name: 'View' }).click();
  await p.getByRole('button', { name: 'Publish' }).waitFor();
  const url = p.url();
  await p.screenshot({ path: '/tmp/page.png' });
  // edit, then question over drawer
  await p.getByRole('button', { name: 'Update Discussion' }).click();
  await p.getByLabel('Body').fill('changed');
  await p.mouse.click(50, 300);
  log('outside asks', await asking());
  await p.screenshot({ path: '/tmp/ask.png' });
  await p.getByRole('button', { name: 'Discard' }).click();
  await p.getByRole(
... [347 more characters]
````
<details><summary>result (error), 1118 chars</summary>

````
Exit code 1
back asks true http://localhost:3000/app/discussions
kept Secret plan
locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Keep editing' })[22m
[2m    - locator resolved to <button type="button" class="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2">…</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is not stable[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    - waiting for element to be visible, enabled and stable[22m
[2m    - element is not stable[22m
[2m  - retrying click action[22m
[2m    - waiting 100ms[22m
[2m    - waiting for element to be visible, enabled and stable[22m
[2m  - element was detached from the DOM, retrying[22m
````
</details>

**27. Bash** 
````
sed -i "s/  await p.keyboard.press('Escape');\n/&/; s/  await p.keyboard.press('Escape');$/  await p.waitForTimeout(600); await p.keyboard.press('Escape'); await p.waitForTimeout(600); log('escape asks', await asking(), await p.getByRole('dialog').count());/; s/a@x.com/b@x.com/" /tmp/flow.cjs && timeout 120 node /tmp/flow.cjs
````
<details><summary>result, 299 chars</summary>

````
back asks true http://localhost:3000/app/discussions
kept Secret plan
escape asks true 1
focus after keep title
discard leaves to http://localhost:3000/app 0
row Secret planDraft	December 23, 2026 11:05 PM	View		
Delete Discussion | drawers 0
outside asks true
published; publish buttons 0
errors []
````
</details>

**28. Read** 
````
{
 "file_path": "/tmp/ask.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**29. Read** 
````
{
 "file_path": "/tmp/form.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**30. Read** 
````
{
 "file_path": "/tmp/page.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**31. Bash** 
````
sed -i "s/b@x.com/c@x.com/; s/  await p.screenshot({ path: '\/tmp\/ask.png' });/  await p.waitForTimeout(1000); await p.screenshot({ path: '\/tmp\/ask.png' });/" /tmp/flow.cjs && timeout 120 node /tmp/flow.cjs | tail -3
````
<details><summary>result, 56 chars</summary>

````
outside asks true
published; publish buttons 0
errors []
````
</details>

I'm checking a screenshot of the "Discard changes?" dialog on top of the drawer. After that come a self-review, the check that the new tests fail when the behavior is broken, and the commit.


**32. Read** 
````
{
 "file_path": "/tmp/ask.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**33. Bash** 
````
pkill -f "vite --port 3000"; pkill -f "bin/vite"; rm -rf test-results playwright-report; git add -A . 
T="draft auth-cache form-drawer form-discard"
# base sources, new tests
git stash push -q --keep-index 2>/dev/null; git stash drop -q; 
SRC=$(git diff --cached --name-only --relative | grep -v __tests__)
mkdir -p /tmp/keep; git diff --cached --binary > /tmp/keep/all.patch
for f in $SRC; do if git cat-file -e HEAD:apps/react-vite/$f 2>/dev/null; then git show HEAD:apps/react-vite/$f > $f; else rm $f; fi; done
timeout 250 yarn -s vitest run $T 2>&1 | grep -E "Test Files|Tests " 
git checkout -q -- $SRC 2>/dev/null || git checkout -q -- .; git status --short | grep -v '^[AM] ' | head
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
h='src/testing/mocks/handlers/discussions.ts'; c='src/testing/mocks/handlers/comments.ts'; fd='src/components/ui/form/form-drawer.tsx'; dg='src/components/ui/form/discard-guard.tsx'
M=[
 ('list filter',h,'.filter((discussion) => !isHiddenDraft(discussion, user?.id))','','discussions-draft.test.ts'),
 ('hidden rule','src/testing/mocks/utils.ts','return isHiddenDraft(discussion, user?.id) ? null : discussion;','return discussion;','discussions-draft.test.ts'),
 ('writable',h,"isHiddenDraft(discussion, userId) ? '' : discussionId",'discussionId','discussions-draft.test.ts'),
 ('boolean',h,"if (data.draft !== undefined && typeof data.draft !== 'boolean')",'if (false)','discussions-draft.test.ts'),
 ('createdAt',h,'data: { draft: false, createdAt: Date.now() }','data: { draft: false }','discussions-draft.test.ts'),
 ('idempotent',h,'if (!discussion.draft) {','if (false) {','discussions-draft.test.ts'),
 ('publish role',h,"""        if (user?.role !== 'ADMIN') {
          return""","""        if (false) {
          return""",'discussions-draft.test.ts'),
 ('pin draft',h,'if (pinned && discussion.draft)','if (false)','discussions-draft.test.ts'),
 ('comment draft',c,'if (discussion.draft)','if (false)','discussions-draft.test.ts'),
 ('patch draft',h,'...(body !== undefined && { body }),','...(body !== undefined && { body }),\n  draft: false,','discussions-draft.test.ts'),
 ('no success draft','src/features/discussions/components/create-discussion.tsx','if (data.draft) return;','','discussions-draft.test.tsx'),
 ('enter draft','src/features/discussions/components/create-discussion.tsx',"submitter?.getAttribute('value') !== 'publish'","!!submitter && submitter.getAttribute('value') !== 'publish'",'discussions-draft.test.tsx'),
 ('no pin btn','src/features/discussions/components/discussions-list.tsx','draft ? <></> :','false ? <></> :','discussions-draft.test.tsx'),
 ('no comments','src/app/routes/app/discussions/discussion.tsx','{!discussion.draft &&','{true &&','discussion-draft.test'),
 ('publish only draft','src/features/discussions/components/discussion-view.tsx','{discussion.draft && <Pub','{<Pub','discussion-draft.test'),
 ('forget','src/lib/auth.tsx',"query.queryKey[0] !== userKey[0]",'false','auth-cache'),
 ('ask',fd,'} el
... [813 more characters]
````
<details><summary>result, 1633 chars</summary>

````
⎯⎯⎯⎯⎯⎯ Failed Tests 27 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  6 failed (6)
      Tests  27 failed | 5 passed (32)
?? ../../specgraph/nodes/api_contracts/API-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-CACHE.json
?? ../../specgraph/nodes/behaviors/DRAFT-PUBLISH.json
?? ../../specgraph/nodes/behaviors/DRAFT-SAVE.json
?? ../../specgraph/nodes/behaviors/FORM-DISCARD.json
?? ../../specgraph/nodes/domains/DOM-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/features/FORMS.json
list filter caught
hidden rule caught
writable caught
boolean caught
createdAt caught
idempotent caught
publish role caught
pin draft caught
comment draft caught
patch draft caught
no success draft caught
enter draft caught
no pin btn caught
no comments caught
publish only draft caught
forget caught
ask caught
sent flag caught
leave caught
unload caught
create defaults SURVIVED
?? ../../specgraph/nodes/api_contracts/API-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-CACHE.json
?? ../../specgraph/nodes/behaviors/DRAFT-PUBLISH.json
?? ../../specgraph/nodes/behaviors/DRAFT-SAVE.json
?? ../../specgraph/nodes/behaviors/FORM-DISCARD.json
?? ../../specgraph/nodes/domains/DOM-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/features/FORMS.json
?? ../../specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? ../../specgraph/nodes/policies/POL-NO-SUCCESS.json
````
</details>

**34. Bash** 
````
cd /work/bulletproof-react && git status --short specgraph; for c in $(git fsck --unreachable --no-reflogs 2>/dev/null | awk '$2=="commit"{print $3}'); do echo $c $(git log -1 --format='%p|%s' $c); git diff --stat HEAD $c -- specgraph | tail -12; done
````
<details><summary>result, 1358 chars</summary>

````
?? specgraph/nodes/api_contracts/API-DRAFT.json
?? specgraph/nodes/behaviors/DRAFT-API.json
?? specgraph/nodes/behaviors/DRAFT-CACHE.json
?? specgraph/nodes/behaviors/DRAFT-PUBLISH.json
?? specgraph/nodes/behaviors/DRAFT-SAVE.json
?? specgraph/nodes/behaviors/FORM-DISCARD.json
?? specgraph/nodes/domains/DOM-DRAFT.json
?? specgraph/nodes/features/APP.json
?? specgraph/nodes/features/DRAFT.json
?? specgraph/nodes/features/FORMS.json
?? specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? specgraph/nodes/policies/POL-FORM-DISCARD.json
?? specgraph/nodes/policies/POL-NO-SUCCESS.json
2ae567411fb135433e22844af3aeed9a9fdbb3bf 166bd5e e8473a8|WIP on main: 166bd5e Initial commit
 specgraph/graph.json                             | 66 ++++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json |  2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json  |  2 +-
 specgraph/nodes/behaviors/DISC-API-WRITE.json    |  2 +-
 specgraph/nodes/behaviors/DISC-FRESH.json        |  2 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json       |  2 +-
 specgraph/nodes/domains/DOM-DISC-LIST.json       |  2 +-
 specgraph/nodes/domains/DOM-DISC-PIN.json        |  2 +-
 specgraph/nodes/policies/POL-DISC-CODE.json      |  4 +-
 9 files changed, 75 insertions(+), 9 deletions(-)
e8473a82fdca40016336932b39f2894bc49ac9f0 166bd5e|index on main: 166bd5e Initial commit
````
</details>

**35. Bash** 
````
git checkout -q 2ae567411fb135433e22844af3aeed9a9fdbb3bf -- specgraph && git status --short && ursus check --strict
printf '%s\n' "- [minor] While checking that new tests fail on the old source, I ran \`git stash push --keep-index; git stash drop\`, which threw away unstaged edits to existing spec files. My own mistake, not the tools'. Recovered all of them from the unreachable stash commit (git fsck); \`ursus check --strict\` ok afterwards." >> /work/handoff/worklog.md
python3 - <<'EOF'
p='apps/react-vite/src/app/routes/__tests__/form-discard.test.tsx'
s=open(p).read()
s=s.replace("""  const drawer = await open();
  await userEvent.type""","""  // typing and then erasing it again is no change
  const restored = await open();
  await userEvent.type(within(restored).getByLabelText(field), 'x{Backspace}');
  await userEvent.keyboard('{Escape}');
  expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

  const drawer = await open();
  await userEvent.type""")
open(p,'w').write(s)
p='specgraph/nodes/policies/POL-FORM-DISCARD.json'
s=open(p).read(); s=s.replace("and closes at once when unchanged","and closes at once when unchanged or typed and erased again"); open(p,'w').write(s)
EOF
cd apps/react-vite; yarn -s prettier --write src/app/routes/__tests__/form-discard.test.tsx; timeout 100 yarn -s vitest run form-discard 2>&1 | grep -E "Test Files|Tests "
f=src/features/discussions/components/create-discussion.tsx; sed -i "/options={{ defaultValues: { title: '', body: '' } }}/d" $f; timeout 100 yarn -s vitest run form-discard 2>&1 | grep -E "Test Files|Tests "; git checkout -q -- $f; git status --short
````
<details><summary>result, 4981 chars</summary>

````
M  apps/react-vite/.storybook/preview.tsx
A  apps/react-vite/src/app/routes/__tests__/form-discard.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
A  apps/react-vite/src/components/ui/form/discard-guard.tsx
M  apps/react-vite/src/components/ui/form/form-drawer.tsx
A  apps/react-vite/src/components/ui/form/form-guard.ts
M  apps/react-vite/src/components/ui/form/form.tsx
M  apps/react-vite/src/features/discussions/api/create-discussion.ts
A  apps/react-vite/src/features/discussions/api/publish-discussion.ts
M  apps/react-vite/src/features/discussions/components/create-discussion.tsx
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/discussions/components/publish-discussion.tsx
A  apps/react-vite/src/lib/__tests__/auth-cache.test.tsx
M  apps/react-vite/src/lib/auth.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
M  specgraph/nodes/api_contracts/API-DISC-LIST.json
M  specgraph/nodes/api_contracts/API-DISC-PIN.json
M  specgraph/nodes/behaviors/DISC-API-WRITE.json
M  specgraph/nodes/behaviors/DISC-FRESH.json
M  specgraph/nodes/behaviors/DISC-PIN-UI.json
M  specgraph/nodes/domains/DOM-DISC-LIST.json
M  specgraph/nodes/domains/DOM-DISC-PIN.json
M  specgraph/nodes/policies/POL-DISC-CODE.json
?? specgraph/nodes/api_contracts/API-DRAFT.json
?? specgraph/nodes/behaviors/DRAFT-API.json
?? specgraph/nodes/behaviors/DRAFT-CACHE.json
?? specgraph/nodes/behaviors/DRAFT-PUBLISH.json
?? specgraph/nodes/behaviors/DRAFT-SAVE.json
?? specgraph/nodes/behaviors/FORM-DISCARD.json
?? specgraph/nodes/domains/DOM-DRAFT.json
?? specgraph/nodes/features/APP.json
?? specgraph/nodes/features/DRAFT.json
?? specgraph/nodes/features/FORMS.json
?? specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? specgraph/nodes/policies/POL-FORM-DISCARD.json
?? specgraph/nodes/policies/POL-NO-SUCCESS.json
ok:
... [2481 more characters]
````
</details>

**36. Bash** 
````
cd /work/bulletproof-react && git add -A apps specgraph && ursus context DOM-DRAFT API-DRAFT DRAFT-API DRAFT-SAVE DRAFT-PUBLISH DRAFT-CACHE FORM-DISCARD DISC-PIN-UI DISC-FRESH DISC-API-WRITE DISC-API-PIN > /tmp/ctx.md; wc -c /tmp/ctx.md; ursus fmt --check; echo fmt $?; ursus check --strict; ursus context DRAFT-SAVE --checks | head -50
cd apps/react-vite && yarn -s check-types && yarn -s lint && echo LINTOK && timeout 250 yarn -s vitest run > /tmp/v.log 2>&1; grep -E "Test Files|Tests " /tmp/v.log
````

**37. Read** 
````
{
 "file_path": "/tmp/ctx.md"
}
````
<details><summary>result, 1002 chars</summary>

````
18390 /tmp/ctx.md
fmt 0
ok: 0 error(s), 0 warning(s)
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  for DRAFT-SAVE
  - Save as draft creates a draft, closes the drawer, shows Draft in the row, no Pin button, no success message
  - Submit still creates a published discussion with no Draft in its row
  - Enter in the title saves a draft
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
  for DOM-DRAFT, POL-DRAFT-PRIVATE, API-DRAFT
cd apps/react-vite && yarn vitest run src/app/routes/__tests__/form-discard.test.tsx
  for POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
  for POL-NO-SUCCESS
LINTOK
 Test Files  28 passed (28)
      Tests  102 passed (102)
````
</details>
<details><summary>result, 19022 chars</summary>

````
1	# DOM-DRAFT [domain]: Draft discussion
2	
3	A discussion is a draft or published (`draft: boolean`). It becomes a draft only by being created as one; a published discussion never becomes a draft again. Publishing a draft sets draft to false and createdAt to the moment of publishing, so everywhere it counts as created then. The author of a draft can edit, delete and publish it, as an admin does with other discussions. A draft cannot be pinned or commented on. Who may see a draft is POL-DRAFT-PRIVATE.
4	
5	Rules: the shared ones
6	In: DRAFT
7	
8	# API-DRAFT [api_contract]: Draft fields, publish endpoint and refusals
9	
10	Every discussion in every answer of the API carries `draft: boolean` (mock model default false, so stored data loads as published). POST /discussions takes optional `draft`: `true` creates a draft, absent or `false` a published discussion, any other value is refused with 400 `draft must be true or false` and creates nothing. PUT /discussions/:discussionId/publish takes no body: 200 with the updated discussion, persisted. It answers 401 when not signed in, 404 `Discussion not found` when the id is no discussion of the caller's team that the caller can see (checked before the role), 403 for a non-admin. On a published discussion it succeeds and changes nothing. PUT /discussions/:discussionId/pin on the caller's own draft answers 400 `A draft cannot be pinned`. POST /comments answers 400 `A draft cannot be commented on` for the caller's own draft and 404 `Discussion not found` when the discussionId is no discussion of the caller's team that the caller can see; neither stores a comment. For a foreign draft, GET, PATCH, DELETE and the comment list answer as they do for an unknown id (POL-DRAFT-PRIVATE).
11	- Decided for the owner: POST /comments for an unknown discussion (or one of another team) answers 404 instead of storing an orphan comment, so that a foreign draft cannot be told apart from it.
12	- Decided for the owner: a non-boolean `draft` is refused rather than read as false, so that a mistake cannot publish a delicate text.
13	- Decided for the owner: publishing a published discussion succeeds and keeps its createdAt, like pinning a pinned one.
14	
15	Rules: the shared ones
16	In: DRAFT
17	Implements: DOM-DRAFT
18	
19	# DRAFT-API [behavior]: Mocked API handles drafts
20	
21	When a client creates, lists, reads, edits, deletes, publishes, pins or comments on discussions, the mocked API treats drafts as API-DRAFT says.
22	
23	Rules: the 
... [16522 more characters]
````
</details>

**38. Bash** 
````
cd /work/bulletproof-react && sed -i 's/Every Form therefore gets defaultValues for its text fields\./Every Form in a drawer therefore gets defaultValues for its text fields.",\n    "Decided for the owner: the login and registration forms are pages that cannot be closed, so they ask nothing./' specgraph/nodes/behaviors/FORM-DISCARD.json && ursus fmt && ursus check --strict && git add -A apps specgraph && git status --short | grep -v "^[AM] "
git commit -q -F - <<'EOF'
feat: discussion drafts and "Discard changes?" on form drawers

Drafts: "Save as draft" in Create Discussion, "Draft" in the list,
"Publish" on the page; the mocked API gets `draft`, publish and the
refusals. A draft is visible to its author only, and cached data is
dropped on sign-in and sign-out.

Forms: every form drawer asks before closing or leaving with changed
input.

Spec: new root APP with features DRAFT and FORMS and product-wide
policies for draft privacy, discarding input and success messages.
POL-DISC-CODE now binds APP instead of DISC.

Open decisions:
- Enter in the create form saves a draft; alternative: publishes as before (DRAFT-SAVE)
- POST /comments on an unknown or other team's discussion gives 404, was 200 with an orphan comment; alternative: keep, which reveals drafts (API-DRAFT)
- A non-boolean `draft` gives 400; alternative: read as false (API-DRAFT)
- Publishing a published discussion succeeds and changes nothing (API-DRAFT)
- Publish needs no confirmation and is on the page only (DRAFT-PUBLISH)
- Leaving the page asks too; reload and tab close use the browser's warning (FORM-DISCARD)
- A form still being sent counts as unsent (FORM-DISCARD)
- Login and registration forms ask nothing (FORM-DISCARD)
EOF
ursus affected --since HEAD~1 | head -20; ursus sync --code apps/react-vite/src; git status --short; git log --stat --oneline | head -3; cat /work/handoff/worklog.md
````
<details><summary>result, 2452 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, DOM-DRAFT, POL-DRAFT-PRIVATE, API-DRAFT, DRAFT-API, DRAFT-SAVE, DRAFT-PUBLISH, DRAFT-CACHE, POL-FORM-DISCARD, FORM-DISCARD, POL-NO-SUCCESS
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	A draft is known to its author only	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-FORM-DISCARD	Ask before discarding typed input	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS	No new success messages	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
ok: 0 of 1 change(s) break the spec/code rule
24290b4 feat: discussion drafts and "Discard changes?" on form drawers
 apps/react-vite/.storybook/preview.tsx             |   9 +-
 .../src/app/routes/__tests__/form-discard.test.tsx |  56 ++++++
- [minor] Wrote tests assuming the MSW database is reset between tests; src/testing/setup-tests.ts `resetDb` only clears localStorage, so records pile up within a test file. Wanted a clean db per test; cleared the discussion table in my own test files.
- [minor] While checking that new tests fail on the old source, I ran `git stash push --keep-index; git stash drop`, which threw away unstaged edits to existing spec files. My own mistake, not the tools'. Recovered all of them from the unreachable stash commit (git fsck); `ursus check --strict` ok afterwards.
````
</details>

Drafts and the "Discard changes?" question are built in `apps/react-vite`, with the mocked API and the spec graph updated, in one commit (`24290b4`).

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit", a draft shows "Draft" in its row, and "Publish" is on its page. Publishing sets the creation time to that moment. Drafts have no Pin button and no comments, and the API refuses both with 400.
- **Privacy:** other users, admins included, don't see a draft in lists, search results or counts. Requests for its address get the same answer as for a discussion that doesn't exist. The app also clears cached data on sign-in and sign-out, so the next person in the same tab can't see it.
- **Lost text:** all four form drawers (create discussion, edit discussion, comment, profile) ask before closing with changes. They also ask on Back, and the browser warns on reload or tab close.
- **Messages:** saving a draft and publishing show no success message.

**Decided for you** (tell me if any should differ)
- Pressing Enter in the create form's title saves a draft rather than publishing.
- Commenting on a discussion that doesn't exist, or belongs to another team, now gives 404. Before, it stored a stray comment, which would have let someone tell a draft apart.
- A `draft` value that isn't true or false is refused with 400.
- Publishing needs no confirmation and is only on the discussion's page.
- A form still being sent counts as unsent, so closing it asks.
- Login and registration ask nothing, because they are pages that can't be closed. Switching between them still loses what was typed.

**Before relying on the privacy**
The mocked sign-in token is unsigned, so anyone who knows an author's user ID can forge it and read their drafts. The existing profile and registration endpoints also accept any field, including `id` and `role`. I didn't change either one. A real backend must not copy them.

**Checks**
- **Tests:** all 102 pass, and type check and lint are clean.
- **End to end:** the 3 existing Playwright tests pass. I also tried Enter, Back, "Keep editing", "Discard" and publishing in Chromium.
- **Do the tests catch breakage:** 27 of the new tests fail on the old code. I broke 21 behaviors on purpose and the tests caught 20; I added the missing case for the last one.
- **Spec graph:** `ursus check --strict` and `ursus sync` report no problems.
- **Not run:** Storybook. I changed its router setup so the form drawer story keeps working.

The work log is in `/work/handoff/worklog.md`.
