# 1 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -3; ls . .claude/skills specgraph /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15781 chars</summary>

````
On branch main
nothing to commit, working tree clean
ab15bf4 Initial commit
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the con
... [13281 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/minimalism.md
````
<details><summary>result, 14697 chars</summary>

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
... [12197 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DISC-API-PIN DISC-API-LIST DISC-API-WRITE DISC-PIN-UI DISC-FRESH DISC-EMPTY; cd apps/react-vite; git ls-files src e2e | grep -v '\.stories' ; cat package.json
````
<details><summary>result, 22451 chars</summary>

````
# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.

Rules: the shared ones, DOM-DISC-PIN, API-DISC-PIN
In: DISC
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.

Rules: the shared ones, DOM-DISC-LIST
In: DISC
Implements: API-DISC-LIST, DOM-DISC-LIST

# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state

When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.
- Both handlers today spread the whole request body into the database; take only `title` and `body` from it, otherwise the limit and the pin endpoints can be bypassed.

Rules: the shared ones, DOM-DISC-PIN
In: DISC
Implements: DOM-DISC-PIN

# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.
- Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.
- The button's text and accessible name are exactly `Pin` or `Unpin`. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as DeleteDiscussion does). It shows a loading state while its request runs.
- The mutation hook lives in src/features/discussions/api and, on success, invalidates all discussion lists (DEC-DISC-URL).
- A refused pin shows the API's message to the admin. The api client interceptor already raises an error notification with that message: add no second one. The row stays unpinned.
- Decided for the owner: success raises a notification `Discussion Pinned` / `Discussion Unpinned`, like the other discussion mutations. The button stays enabled with 3 pinned, so that the refusal can explain why. Pinning is offered only in the list, not on the discussion page.
- The existing discussions.test.tsx expects the row name `<title> 
... [19951 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,teams}.ts testing/mocks/{db,utils}.ts types/api.ts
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

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{switch,input}.tsx hooks/use-disclosure.ts
````
<details><summary>result, 19651 chars</summary>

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
... [17151 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/{api,components}/*.tsx features/discussions/api/*.ts features/comments/{api,components}/*
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
cat: 'features/discussions/api/*.tsx': No such file or directory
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

export const DeleteDiscussion = ({ id }: DeleteDiscussionPr
... [7540 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/update-profile.tsx features/auth/components/*.tsx app/routes/app/discussions/discussion*.tsx app/routes/app/{dashboard,profile,users}.tsx app/routes/auth/*.tsx app/router.tsx components/layouts/dashboard-layout.tsx; cat testing/test-utils.tsx testing/setup-tests.ts app/routes/app/discussions/__tests__/discussions-page.tsx app/routes/app/discussions/__tests__/discussions.test.tsx; cat lib/api-client.ts lib/auth.tsx
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (37.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/af68fe2d-5428-4de7-a4e1-4069be342fdf/tool-results/bi9lnztxl.txt

Preview (start and end):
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
[… 35.6KB omitted …]
};

export const registerInputSchema = z
  .object({
    email: z.string().min(1, 'Required'),
    firstName: z.string().min(1, 'Required'),
    lastName: z.string().min(1, 'Required'),
    password: z.string().min(5, 'Required'),
  })
  .and(
    z
      .object({
        teamId: z.string().min(1, 'Required'),
        teamName: z.null().default(null),
      })
      .or(
        z.object({
          teamName: z.string().min(1, 'Required'),
          teamId: z.null().default(null),
        }),
      ),
  );

export type RegisterInput = z.infer<typeof registerInputSchema>;

const registerWithEmailAndPassword = (
  data: RegisterInput,
): Promise<AuthResponse> => {
  return api.post('/auth/register', data);
};

const authConfig = {
  userFn: getUser,
  loginFn: async (data: LoginInput) => {
    const response = await loginWithEmailAndPassword(data);
    return response.user;
  },
  registerFn: async (data: RegisterInput) => {
    const response = await registerWithEmailAndPassword(data);
    return response.user;
  },
  logoutFn: logout,
};

export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
  configureAuth(authConfig);

export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
      />
    );
  }

  return children;
};
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/*.ts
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
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,update-discussion,pin-discussion}.tsx features/comments/components/{comments,create-comment,delete-comment,comments-list}.tsx
````
<details><summary>result, 16473 chars</summary>

````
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
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussion = discussionQuery?.data?.data;

  if (!discussion) return null;

  return (
    <div>
      <span className="text-xs font-bold">
        {formatDate(discussion.createdAt)}
      </span>
      {discussion.author && (
        <span className="ml-2 text-sm font-bold">
          by {discussion.author.firstName} {discussion.author.lastName}
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end">
          <UpdateDiscussion discussionId={discussionId} />
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
              <div className="mt-1 max-w-2xl text-sm text-gray-500">
                <MDPreview value={discussion.body} />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatDate } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { DeleteDiscussion } from './delete-discussion';
import { PinDiscussion } from './pin-discussion';

// defined outside of the list: a cell defined inline is remounted on every
// render of the lis
... [13973 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/update-profile.tsx features/auth/components/{login,register}-form.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,profile,users}.tsx
````
<details><summary>result, 15482 chars</summary>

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
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button'
... [12982 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx components/layouts/dashboard-layout.tsx lib/api-client.ts lib/authorization.tsx
````
<details><summary>result, 12069 chars</summary>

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
import { Home, PanelL
... [9569 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions.test.tsx,discussion.test.tsx}
````
<details><summary>result, 11780 chars</summary>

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
... [9280 more characters]
````
</details>

I've read the code and graph. Next I'm checking the last pieces that shape the design (existing form tests, stories, graph root, notification call sites) before writing the spec.


**13. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ls specgraph/nodes; cd apps/react-vite; cat src/components/ui/button/button.tsx src/components/ui/form/__tests__/form.test.tsx src/components/ui/drawer/__tests__/drawer.test.tsx src/testing/data-generators.ts; ls .storybook; cat .storybook/preview*; git ls-files src | grep stories; grep -rn "addNotification\|FormDrawer\|useLogout\|logout\b" src --include=*.tsx --include=*.ts | grep -v __tests__ | grep -v stories
````
<details><summary>result, 14268 chars</summary>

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
api_contracts
behaviors
decisions
domains
features
policies
import { Slot } from '@radix-ui/react-slot';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

import { Spinner } from '../spinner';

const buttonVariants = cva(
  'inline-flex items-center justify
... [11768 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react; for n in specgraph/nodes/features/DISC.json specgraph/nodes/policies/*.json; do cat $n; done; ursus new --help; ursus root --help
````
<details><summary>result, 4541 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC",
  "type": "feature",
  "title": "Find and pin discussions",
  "description": "Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.",
  "links": {
    "contains": [
      "DISC-API-LIST",
      "DISC-API-PIN",
      "DISC-API-WRITE",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-LINK-LOGIN",
      "DISC-PIN-UI",
      "DISC-FRESH",
      "DOM-DISC-LIST",
      "DOM-DISC-PIN",
      "API-DISC-LIST",
      "API-DISC-PIN",
      "DEC-DISC-URL"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-DISC-CODE",
  "type": "policy",
  "title": "Codebase conventions for the discussions work",
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ],
  "links": {
    "constrains": [
      "DISC"
    ]
  }
}
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  N
... [2041 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/spec.sh <<'EOF'
set -e
V='cd apps/react-vite && yarn vitest run'
API=src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
UI=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
FD=src/components/ui/form/__tests__/form-drawer.test.tsx

ursus new feature APP --title "Team collaboration app" --text "The product: a team's discussions, comments and members, as apps/react-vite offers them, with the mocked API that stands in for the backend."
ursus new feature DRAFT --parent APP --title "Draft discussions" --text "A discussion can be prepared in private and published when it is ready."
ursus new feature FORMS --parent APP --title "Forms" --text "How every form of the app treats what people type into it."
ursus link APP contains DISC
ursus root APP
ursus unlink POL-DISC-CODE constrains DISC
ursus link POL-DISC-CODE constrains APP

ursus new policy POL-DRAFT-PRIVATE --severity hard --title "Nobody but its author may learn that a draft exists" \
 --text "Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its title or content, not through a number that includes it, not through an error, a status code or a limit, and not in any other way. This binds every request, page, count and message, also those added later. Whoever else uses the address of a draft, for any request, gets the same answer as for a discussion that does not exist. This includes what a browser still holds after the author has signed out." \
 --verification "$V $API" --assert "for another admin and for a member every request on a draft answers as for an unknown id" --assert "list titles and totals leave out other people's drafts" \
 --link constrains:APP

ursus new policy POL-NOTIFY --severity hard --title "Nothing new announces success" \
 --text "Whatever is added to the app from now on raises no notification that something has worked, because people can see it. Notifications about errors are fine. The success notifications that stay are exactly these actions: Submit of Create Discussion, update discussion, delete discussion, pin, unpin, create comment, delete comment, update profile and delete user. Another way to do one of them (such as saving a draft) is something new and raises none." \
 --verification "$V $UI -t notification" --assert "saving a draft and publishing raise no success notification" \
 --link constrains:APP

ursus new domain DOM-DISC-DRAFT --parent DRAFT --title "Draft discussion" \
 --text "A discussion is a draft or published (\`draft: boolean\`, false unless it was saved as a draft). The author of a draft is the admin who saved it. Publishing turns a draft into a published discussion that the team sees; its createdAt becomes the moment of publishing, which also is its place in every order. There is no way back to a draft. The author edits and deletes a draft like any other discussion; a draft can be neither pinned nor commented on." \
 --verification "$V $API" --assert "publis
... [6812 more characters]
````
<details><summary>result, 3329 chars</summary>

````
0
linked
APP is now the root
unlinked
linked
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-NOTIFY.json
created nodes/domains/DOM-DISC-DRAFT.json
created nodes/api_contracts/API-DISC-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
created nodes/behaviors/DRAFT-SIGNOUT.json
created nodes/policies/POL-DISCARD.json
created nodes/behaviors/FORM-DISCARD.json
edited
linked
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
# Nodes

DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging (in DISC, constrains API-DISC-LIST, constrains DISC-API-LIST, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-SEARCH, constrains DISC-SORT)
DOM-DISC-PIN [domain]: Pinned discussion (in DISC, constrains API-DISC-PIN, constrains DISC-API-PIN, constrains DISC-API-WRITE, constrains DISC-PIN-UI, depends_on DOM-DISC-DRAFT)
API-DISC-PIN [api_contract]: Pin and unpin endpoints (in DISC, constrains DISC-API-PIN, constrains DISC-PIN-UI, implements DOM-DISC-PIN)
DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state (in DISC, implements DOM-DISC-PIN)
DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned (in DISC, depends_on DISC-API-PIN)
DISC-FRESH [behavior]: The list is current after create, edit and delete (in DISC, depends_on DISC-LINKS)
APP [feature]: Team collaboration app (no links)
DRAFT [feature]: Draft discussions (in APP)
FORMS [feature]: Forms (in APP)
POL-DRAFT-PRIVATE [policy]: Nobody but its author may learn that a draft exists (constrains APP)
POL-NOTIFY [policy]: Nothing new announces success (constrains APP)
DOM-DISC-DRAFT [domain]: Draft discussion (in DRAFT)
API-DISC-DRAFT [api_contract]: Draft requests of the discussions and comments API (in DRAFT)
DRAFT-API [behavior]: The mocked API saves, publishes and protects drafts (in DRAFT, implements API-DISC-DRAFT, implements DOM-DISC-DRAFT, implements DOM-DISC-LIST)
DRAFT-UI [behavior]: Admins save drafts in the form and publish them on their page (in DRAFT, depends_on DRAFT-API)
DRAFT-SIGNOUT [behavior]: Signing out drops the data the browser holds (in DRAFT, depends_on DRAFT-API)
POL-DISCARD [policy]: Nobody loses what they have typed by closing a form (constrains APP)
FORM-DISCARD [behavior]: A form drawer with changes asks before it goes away (in FORMS)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase
... [829 more characters]
````
</details>

Spec is in and passes `check --strict`. Now the code.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/edit.py <<'EOF'
import re
def sub(p,a,b,c=1):
    s=open(p).read(); assert s.count(a)>=1,(p,a); open(p,'w').write(s.replace(a,b,c))
def w(p,s): open(p,'w').write(s)

H='src/testing/mocks/handlers/discussions.ts'
sub('src/testing/mocks/db.ts','    pinned: Boolean,\n','    pinned: Boolean,\n    draft: Boolean,\n')
sub('src/types/api.ts','  pinned: boolean;\n','  pinned: boolean;\n  draft: boolean;\n')
sub('src/testing/mocks/utils.ts','export function requireAdmin','''// a draft is shown to its author only; for anybody else it does not exist
export const canSeeDiscussion = (
  discussion: { draft: boolean; authorId: string },
  userId?: string,
) => !discussion.draft || discussion.authorId === userId;

export function requireAdmin''')
sub(H,'''  body: string;
};
''','''  body: string;
  draft?: boolean;
};
''')
sub(H,'''  sanitizeUser,
  networkDelay,
''','''  sanitizeUser,
  networkDelay,
  canSeeDiscussion,
''')
sub(H,'''const setPinned = async''','''// the discussion with this id, if it is a draft that the user must not see
const isHiddenDraft = (discussionId: string, userId?: string) => {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: discussionId } },
  });
  return !!discussion && !canSeeDiscussion(discussion, userId);
};

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const publish = async (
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
    if (!discussion || !canSeeDiscussion(discussion, user.id)) {
      return notFound();
    }
    if (!discussion.draft) {
      return HttpResponse.json(discussion);
    }
    const result = db.discussion.update({
      where,
      data: { draft: false, createdAt: Date.now() },
    });
    await persistDb('discussion');
    return HttpResponse.json(result);
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

const setPinned = async''')
sub(H,'''    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (discussion.pinned === pinned) {''','''    if (!discussion || !canSeeDiscussion(discussion, user.id)) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discus
... [14811 more characters]
````
<details><summary>result, 1139 chars</summary>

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

40:  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
p='src/features/discussions/components/discussions-list.tsx'
s=open(p).read().replace("draft ? null : <PinDiscussion id={id} pinned={pinned} />","draft ? <></> : <PinDiscussion id={id} pinned={pinned} />")
open(p,'w').write(s)
EOF
mkdir -p src/components/layouts/__tests__
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { db } from '../../db';
import { AUTH_COOKIE } from '../../utils';

const SAVED_AT = new Date(2024, 0, 1).getTime();

const request = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: {
      'Content-Type': 'application/json',
      Cookie: `${AUTH_COOKIE}=${Cookies.get(AUTH_COOKIE) ?? ''}`,
    },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const stored = (title: string, draft: boolean, teamId = author.teamId) =>
    createDiscussion({
      title,
      draft,
      teamId,
      authorId: author.id,
      createdAt: SAVED_AT,
    });
  const draft = await stored('Secret layoffs', true);
  const published = await stored('Public news', false);
  return { author, admin, member, draft, published, stored };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const titles = async (query = '') => {
  const { body } = await request('GET', `/discussions${query}`);
  return body.data.map((d: any) => d.title).sort();
};

test('POST saves a draft only with draft true', async () => {
  const { author } = await setup();
  await loginAsUser(author);

  const draft = await request('POST', '/discussions', {
    title: 'a',
    body: 'b',
    draft: true,
  });
  const plain = await request('POST', '/discussions', {
    title: 'c',
    body: 'd',
  });
  const truthy = await request('POST', '/discussions', {
    title: 'e',
    body: 'f',
    draft: 'yes',
  });

  expect(draft.body.draft).toBe(true);
  expect(plain.body.draft).toBe(false);
  expect(truthy.body.draft).toBe(false);
});

test('the author sees the draft in list and detail with draft true', async () => {
  const { author, draft } = await setup();
  await loginAsUser(author);

  const list = await request('GET', '/discussions');
  const detail = await request('GET', `/discussions/${draft.id}`);

  expect(list.body.meta.total).toBe(2);
  expect(list.body.data.map((d: any) => d.draft).sort()).toEqual([false, true]);
  expect(detail.status).toBe(200);
  expect(detail.body.data.draft).toBe(true);
});

test("list titles and totals leave out oth
... [18753 more characters]
````
<details><summary>result (error), 4917 chars</summary>

````
Exit code 1
 apps/react-vite/.storybook/preview.tsx             | 10 ++-
 .../src/app/routes/app/discussions/discussion.tsx  | 20 ++---
 .../react-vite/src/components/ui/dialog/dialog.tsx | 17 +++--
 .../src/components/ui/form/form-drawer.tsx         | 42 +++++++++--
 apps/react-vite/src/components/ui/form/form.tsx    | 10 +++
 .../features/discussions/api/create-discussion.ts  |  2 +-
 .../discussions/components/create-discussion.tsx   | 44 ++++++++---
 .../discussions/components/discussion-view.tsx     |  4 +-
 .../discussions/components/discussions-list.tsx    | 12 ++-
 apps/react-vite/src/index.css                      |  8 +-
 apps/react-vite/src/lib/auth.tsx                   | 22 +++++-
 apps/react-vite/src/testing/mocks/db.ts            |  1 +
 .../src/testing/mocks/handlers/comments.ts         | 29 +++++++-
 .../src/testing/mocks/handlers/discussions.ts      | 87 ++++++++++++++++++++--
 apps/react-vite/src/testing/mocks/utils.ts         |  6 ++
 apps/react-vite/src/types/api.ts                   |  1 +
 specgraph/graph.json                               | 61 +++++++++++++++
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |  2 +-
 specgraph/nodes/behaviors/DISC-API-WRITE.json      |  2 +-
 specgraph/nodes/behaviors/DISC-FRESH.json          |  2 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |  2 +-
 specgraph/nodes/domains/DOM-DISC-LIST.json         |  2 +-
 specgraph/nodes/domains/DOM-DISC-PIN.json          |  5 +-
 specgraph/nodes/policies/POL-DISC-CODE.json        |  2 +-
 24 files changed, 330 insertions(+), 63 deletions(-)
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

Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39
... [2417 more characters]
````
</details>

Prettier also rewrote `index.css`, so I'm reverting that. Then I'll look at the four failures.


**18. Bash** 
````
git checkout -q src/index.css; yarn -s vitest run src/app/routes/app/discussions/__tests__/discussions-draft 2>&1 | grep -E "✓|✗|×|Error:|FAIL|❯ src|Expected|Received" | head -40
````
<details><summary>result, 2262 chars</summary>

````
  data: 'Error: No route matches URL "/app/discussions/0c4779fb-46fa-4604-af09-9d61875c871b"',
  error: Error: No route matches URL "/app/discussions/0c4779fb-46fa-4604-af09-9d61875c871b"
  data: 'Error: No route matches URL "/app/discussions/ca969187-d497-4b49-91fb-b9984e07c9f9"',
  error: Error: No route matches URL "/app/discussions/ca969187-d497-4b49-91fb-b9984e07c9f9"
  data: 'Error: No route matches URL "discussions"',
  error: Error: No route matches URL "discussions"
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (5 tests | 4 failed) 8649ms
   ✓ Save as draft saves a draft and the row says Draft without Pin, with no success notification 1057ms
   × Submit still publishes 938ms
   × the draft page offers Publish and no comments 1221ms
   × Publish publishes and the page follows, with no success notification 1215ms
   × after publishing, the list shows the discussion without Draft 4217ms
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit still publishes
AssertionError: expected [ { …(8), …(2) }, { …(8), …(2) } ] to match object [ { draft: false } ]
- Expected
+ Received
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:101:34
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > the draft page offers Publish and no comments
TestingLibraryElementError: Unable to find role="button" and name "Publish"
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:105:3
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Publish publishes and the page follows, with no success notification
TestingLibraryElementError: Unable to find role="button" and name "Publish"
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:117:17
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > after publishing, the list shows the discussion without Draft
TestingLibraryElementError: Unable to find an element with the text: Draft. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:156:16
````
</details>

The failures are test mistakes: the mock DB carries over between tests in one file, and the route paths in `paths` are relative. Fixing both.


**19. Bash** 
````
python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(p).read()
s=s.replace("expect(db.discussion.getAll()).toMatchObject([{ draft: false }]);","expect(\n    db.discussion.findFirst({ where: { title: { equals: 'Open' } } })?.draft,\n  ).toBe(false);")
s=s.replace("expect(db.discussion.getAll()).toMatchObject([{ draft: true }]);","expect(\n    db.discussion.findFirst({ where: { title: { equals: 'Delicate' } } })\n      ?.draft,\n  ).toBe(true);")
s=s.replace("paths.app.discussions.path","LIST").replace("paths.app.discussion.path","PAGE")
s=s.replace("const successes","const LIST = '/app/discussions';\nconst PAGE = '/app/discussions/:discussionId';\n\nconst successes")
s=s.replace("const renderDraft = async () => {","const openDraftPage = async () => {").replace("await renderDraft();","await openDraftPage();").replace("const draft = await openDraftPage();","const { id } = await openDraftPage();").replace("where: { id: { equals: draft.id } } })?.draft","where: { id: { equals: id } } })?.draft")
s=s.replace("""  await waitFor(
    () => {
      expect(rowTitles()).toEqual(['Delicate']);
      expect(screen.getByRole('button', { name: 'Pin' })).toBeInTheDocument();
    },
    { timeout: 4000 },
  );""","""  await screen.findByRole('button', { name: 'Pin' }, { timeout: 4000 });
  expect(rowTitles()).toEqual(['Delicate']);""")
open(p,'w').write(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; yarn -s vitest run 2>&1 | grep -E "✓|×|Test Files|Tests |FAIL|❯ src|Error:" | grep -v "✓" | head -30; yarn -s check-types; yarn -s lint
````
<details><summary>result, 57 chars</summary>

````
 Test Files  26 passed (26)
      Tests  102 passed (102)
````
</details>

**20. Bash** 
````
ls -a | grep env; cat playwright.config.ts .env.example* 2>/dev/null; cat e2e/tests/auth.setup.ts; ls /usr/lib/node_modules /usr/local/lib/node_modules 2>/dev/null; which playwright; node_modules/.bin/playwright --version
````
<details><summary>result, 3587 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { test as setup, expect } from '@playwright/test';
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
  await page.ge
... [1087 more characters]
````
</details>

**21. Bash** 
````
git status --porcelain --ignored . | head -40; CI= timeout 250 yarn -s playwright test --reporter=line 2>&1 | tail -30
````
<details><summary>result, 2610 chars</summary>

````
 M apps/react-vite/.storybook/preview.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/ui/dialog/dialog.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/form.tsx
 M apps/react-vite/src/features/discussions/api/create-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/lib/auth.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/testing/mocks/utils.ts
 M apps/react-vite/src/types/api.ts
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? apps/react-vite/src/components/layouts/__tests__/
?? apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
?? apps/react-vite/src/components/ui/form/discard-changes-guard.tsx
?? apps/react-vite/src/components/ui/form/form-dirty-context.ts
?? apps/react-vite/src/features/discussions/api/publish-discussion.ts
?? apps/react-vite/src/features/discussions/components/publish-discussion.tsx
?? apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
!! apps/react-vite/.env
!! apps/react-vite/node_modules/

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
    [s
... [110 more characters]
````
</details>

The repo's Playwright wants a browser build that isn't installed. I'll point a temporary config at the preinstalled Chromium and add a temporary spec for the new flows, then delete both.


**22. Bash** 
````
cat > zz-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto('http://localhost:3000/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const open = page.getByRole('button', { name: 'Create Discussion' });
  const form = page.getByRole('dialog', { name: 'Create Discussion' });
  const ask = page.getByRole('dialog', { name: 'Discard changes?' });

  await open.click();
  await page.keyboard.press('Escape');
  await expect(form).toBeHidden();

  await open.click();
  await page.getByLabel('Title').fill('Secret');
  await page.mouse.click(20, 300); // outside
  await expect(ask).toBeVisible();
  await page.screenshot({ path: '/tmp/ask.png' });
  await page.mouse.click(20, 300); // outside the question keeps editing
  await expect(ask).toBeHidden();
  await expect(page.getByLabel('Title')).toHaveValue('Secret');

  await page.goBack();
  await expect(ask).toBeVisible();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions/);
  await expect(page.getByLabel('Title')).toHaveValue('Secret');
  await page.goBack();
  await page.getByRole('button', { name: 'Discard' }).click();
  await expect(page).toHaveURL(/app$/);

  // the page stays clickable after both layers are gone
  await page.getByRole('link', { name: 'Discussions' }).click();
  await open.click();
  await page.getByLabel('Title').fill('Secret');
  await page.getByRole('button', { name: 'Close' }).first().click();
  await page.getByRole('button', { name: 'Discard' }).click();
  await expect(form).toBeHidden();
  await open.click();
  await expect(page.getByLabel('Title')).toHaveValue('');
  await page.getByLabel('Title').fill('Secret');
  await page.getByLabel('Body').fill('matter');
  await page.screenshot({ path: '/tmp/form.png' });
  await page.getByRole('button', { name: 'Save as draft' }).click();
  await expect(form).toBeHidden();
  await expect(page.getByRole('cell', { name: /Secret Draft/ })).toBeVisible();
  await page.screenshot({ path: '/tmp/list.png' });
  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
  expect(errors).toEqual([]);
});
EOF
CI= timeout 280 yarn -s playwright test -c zz-tmp.config.ts 2>&1 | tail -40
````
<details><summary>result, 1466 chars</summary>

````
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[WebServer] Browserslist: caniuse-lite is outdated. Please run:
[WebServer]   npx update-browserslist-db@latest
[WebServer]   Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ──────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.click: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('button', { name: 'Create Discussion' })[22m


      14 |   await expect(form).toBeHidden();
      15 |
    > 16 |   await open.click();
         |              ^
      17 |   await page.getByLabel('Title').fill('Secret');
      18 |   await page.mouse.click(20, 300); // outside
      19 |   await expect(ask).toBeVisible();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:16:14

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  3 passed (45.4s)
````
</details>

The three existing e2e tests pass. My temporary spec couldn't find the button, so I'm checking why.


**23. Bash** 
````
head -40 test-results/*zz*/error-context.md
````
<details><summary>result, 746 chars</summary>

````
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: tests/zz-tmp.spec.ts >> drafts and discard in a real browser
- Location: e2e/tests/zz-tmp.spec.ts:3:1

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.click: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByRole('button', { name: 'Create Discussion' })

```

# Page snapshot

```yaml
- generic:
  - generic:
    - generic:
      - generic:
        - img
      - button:
        - img
    - generic:
      - complementary:
        - navigation:
          - generic:
            - link:
              - /url: /
````
</details>

**24. Bash** 
````
sed -n 40,140p test-results/*zz*/error-context.md
````
<details><summary>result, 3104 chars</summary>

````
              - /url: /
              - img
              - generic: Bulletproof React
          - link:
            - /url: /app
            - img
            - text: Dashboard
          - link:
            - /url: /app/discussions
            - img
            - text: Discussions
          - link:
            - /url: /app/users
            - img
            - text: Users
      - generic:
        - banner:
          - button:
            - generic:
              - generic: Open user menu
              - img
        - main:
          - generic:
            - generic:
              - heading [level=1]: Discussions
            - generic:
              - generic:
                - generic:
                  - generic:
                    - generic: Search discussions
                    - searchbox
                  - generic:
                    - generic: Sort by
                    - combobox
                - generic:
                  - button [expanded]:
                    - generic:
                      - img
                    - generic: Create Discussion
              - generic:
                - generic:
                  - img
                  - heading [level=4]: No Entries Found
  - dialog:
    - generic:
      - generic:
        - heading [level=2]: Create Discussion
      - generic:
        - generic:
          - generic:
            - generic:
              - text: Title
              - generic:
                - textbox
          - generic:
            - generic:
              - text: Body
              - generic:
                - textbox
    - generic:
      - button:
        - generic: Close
      - button:
        - generic: Submit
      - button:
        - generic: Save as draft
    - button:
      - img
      - generic: Close
  - dialog "Discard changes?" [ref=e3]:
    - generic [ref=e4]:
      - heading "Discard changes?" [level=2] [ref=e5]
      - paragraph [ref=e6]: What you have written will be lost.
    - generic [ref=e7]:
      - button "Keep editing" [active] [ref=e8] [cursor=pointer]:
        - generic [ref=e9]: Keep editing
      - button "Discard" [ref=e10] [cursor=pointer]:
        - generic [ref=e11]: Discard
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | 
  3  | test('drafts and discard in a real browser', async ({ page }) => {
  4  |   const errors: string[] = [];
  5  |   page.on('pageerror', (e) => errors.push(e.message));
  6  |   await page.goto('http://localhost:3000/app')
... [604 more characters]
````
</details>

**25. Bash** 
````
python3 - <<'EOF'
p='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(p).read()
s=s.replace("rtlRender(<RouterProvider router={router} />);","// strict like the app, which changes when react-hook-form looks for changes\n  rtlRender(\n    <React.StrictMode>\n      <RouterProvider router={router} />\n    </React.StrictMode>,\n  );")
s=s.replace("test.each(ways)('%s closes an unchanged form at once', async (_, leave) => {\n  await setup({ defaults: { title: 'as before', note: '' } });","test.each([\n  ...ways.map(([name, leave]) => [name, leave, undefined] as const),\n  ...ways.map(\n    ([name, leave]) =>\n      [name, leave, { title: 'as before', note: '' }] as const,\n  ),\n])('%s closes an unchanged form at once', async (_, leave, defaults) => {\n  await setup({ defaults });")
open(p,'w').write(s)
EOF
echo BEFORE; yarn -s vitest run src/components/ui/form/__tests__/form-drawer 2>&1 | grep -E "×|Tests " 
python3 - <<'EOF'
p='src/components/ui/form/form.tsx'
s=open(p).read()
s=s.replace("""  const { isDirty } = form.formState;
""","""  // not `formState.isDirty`: it counts an untouched field without a default
  // as changed
  const [openedWith] = React.useState<Record<string, unknown>>(
    () => ({ ...options?.defaultValues }) as Record<string, unknown>,
  );
  const isDirty =
    !!reportDirty && hasChanges(openedWith, form.watch() as object);
""")
s=s.replace("""const Form = <""","""// a field that was not there and one that is empty are the same
const hasChanges = (before: object, after: object) => {
  const [a, b] = [before, after] as Record<string, unknown>[];
  return Object.keys({ ...a, ...b }).some(
    (key) => JSON.stringify(a[key] ?? '') !== JSON.stringify(b[key] ?? ''),
  );
};

const Form = <""")
open(p,'w').write(s)
EOF
echo AFTER; yarn -s vitest run src/components/ui/form 2>&1 | grep -E "×|Tests "; yarn -s check-types; yarn -s lint
CI= timeout 280 yarn -s playwright test -c zz-tmp.config.ts 2>&1 | grep -vE "WebServer" | tail -30
````
<details><summary>result, 2040 chars</summary>

````
BEFORE
   × Close closes an unchanged form at once 73ms
   × the X closes an unchanged form at once 59ms
   × Escape closes an unchanged form at once 47ms
   × a click outside closes an unchanged form at once 47ms
   × tab unload warns only while the form is changed 28ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯
      Tests  5 failed | 16 passed (21)
AFTER
      Tests  23 passed (23)

/work/bulletproof-react/apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
  112:23  error  Delete `⏎·····`  prettier/prettier

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ──────────────

    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed

    Locator: getByRole('cell', { name: /Secret Draft/ })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('cell', { name: /Secret Draft/ })[22m


      46 |   await page.getByRole('button', { name: 'Save as draft' }).click();
      47 |   await expect(form).toBeHidden();
    > 48 |   await expect(page.getByRole('cell', { name: /Secret Draft/ })).toBeVisible();
         |                                                                  ^
      49 |   await page.screenshot({ path: '/tmp/list.png' });
      50 |   await page.getByRole('link', { name: 'View' }).click();
      51 |   await page.getByRole('button', { name: 'Publish' }).click();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:48:66

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  3 passed (24.3s)
````
</details>

The discard flows now work in the real browser. The last failure is at the list row, so I'm checking what's on the page there.


**26. Bash** 
````
npx prettier --write src/components/ui/form/__tests__/form-drawer.test.tsx >/dev/null; sed -n '/# Page snapshot/,/# Test source/p' test-results/*zz*/error-context.md | grep -iE -B2 -A3 "row|cell|dialog|Secret" | head -40
````
<details><summary>result, 1134 chars</summary>

````
            - generic [ref=e148]:
              - table [ref=e150]:
                - rowgroup [ref=e151]:
                  - row "Title Created At" [ref=e152]:
                    - columnheader "Title" [ref=e153]
                    - columnheader "Created At" [ref=e154]
                    - columnheader [ref=e155]
                    - columnheader [ref=e156]
                    - columnheader [ref=e157]
                - rowgroup [ref=e158]:
                  - row "SecretDraft December 25, 2026 12:54 AM View Delete Discussion" [ref=e159]:
                    - cell "SecretDraft" [ref=e160]
                    - cell "December 25, 2026 12:54 AM" [ref=e161]
                    - cell "View" [ref=e162]:
                      - link "View" [ref=e163] [cursor=pointer]:
                        - /url: /app/discussions/-w6VchUspoVgoYCF6R3qg
                    - cell [ref=e164]
                    - cell "Delete Discussion" [ref=e165]:
                      - button "Delete Discussion" [ref=e166] [cursor=pointer]:
                        - img [ref=e168]
                        - generic [ref=e171]: Delete Discussion
````
</details>

That was my selector: the cell reads "SecretDraft" with no space, the same as existing Pinned rows. Correcting it and rerunning.


**27. Bash** 
````
sed -i 's#/Secret Draft/#/Secret ?Draft/#' e2e/tests/zz-tmp.spec.ts && CI= timeout 280 yarn -s playwright test -c zz-tmp.config.ts 2>&1 | grep -vE "WebServer" | tail -25
````
<details><summary>result, 1009 chars</summary>

````
    Locator: getByRole('dialog', { name: 'Discard changes?' })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('dialog', { name: 'Discard changes?' })[22m


      17 |   await page.getByLabel('Title').fill('Secret');
      18 |   await page.mouse.click(20, 300); // outside
    > 19 |   await expect(ask).toBeVisible();
         |                     ^
      20 |   await page.screenshot({ path: '/tmp/ask.png' });
      21 |   await page.mouse.click(20, 300); // outside the question keeps editing
      22 |   await expect(ask).toBeHidden();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:19:21

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  3 passed (23.8s)
````
</details>

**28. Bash** 
````
sed -n '/# Page snapshot/,/# Test source/p' test-results/*zz*/error-context.md | grep -E "dialog|textbox|Secret|expanded|heading" -A1 | head -30
````
<details><summary>result, 157 chars</summary>

````
          - heading "Discussions" [level=1] [ref=e133]
          - generic [ref=e134]:
--
              - heading "No Entries Found" [level=4] [ref=e155]
```
````
</details>

**29. Bash** 
````
cat > e2e/tests/zz-race.spec.ts <<'EOF'
import { test } from '@playwright/test';

test('race', async ({ page }) => {
  test.setTimeout(90000);
  await page.goto('http://localhost:3000/app/discussions');
  const open = page.getByRole('button', { name: 'Create Discussion' });
  const out: string[] = [];
  for (const [reopenWait, clickWait] of [[1000, 500], [1000, 500], [1000, 0], [0, 500], [0, 500], [0, 0]]) {
    await open.click();
    await page.getByLabel('Title').waitFor();
    await page.waitForTimeout(600);
    await page.keyboard.press('Escape');
    await page.waitForTimeout(reopenWait);
    await open.click();
    await page.getByLabel('Title').fill('Secret');
    await page.waitForTimeout(clickWait);
    await page.mouse.click(20, 300);
    await page.waitForTimeout(700);
    const asked = await page.getByRole('heading', { name: 'Discard changes?' }).count();
    const fields = await page.locator('input[name=title]').count();
    out.push(`reopen=${reopenWait} click=${clickWait} asked=${asked} fields=${fields}`);
    if (asked) await page.getByRole('button', { name: 'Discard' }).click();
    else if (fields) await page.getByRole('button', { name: 'Close' }).first().click();
    await page.waitForTimeout(800);
  }
  console.log(out.join('\n'));
});
EOF
CI= timeout 280 yarn -s playwright test -c zz-tmp.config.ts zz-race 2>&1 | grep -E "reopen|passed|failed|Error" 
````
<details><summary>result, 247 chars</summary>

````
reopen=1000 click=500 asked=1 fields=1
reopen=1000 click=500 asked=1 fields=1
reopen=1000 click=0 asked=1 fields=1
reopen=0 click=500 asked=1 fields=1
reopen=0 click=500 asked=1 fields=1
reopen=0 click=0 asked=1 fields=1
[1A[2K  2 passed (31.6s)
````
</details>

**30. Bash** 
````
cat > e2e/tests/zz-race.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('race', async ({ page }) => {
  test.setTimeout(120000);
  await page.goto('http://localhost:3000/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const open = page.getByRole('button', { name: 'Create Discussion' });
  const form = page.getByRole('dialog', { name: 'Create Discussion' });
  const out: string[] = [];
  for (let i = 0; i < 8; i++) {
    await open.click();
    await page.keyboard.press('Escape');
    await expect(form).toBeHidden();
    await open.click();
    await page.getByLabel('Title').fill('Secret');
    const state = await page.evaluate(() => {
      const el = document.querySelector<HTMLElement>('[role=dialog]');
      const r = el?.getBoundingClientRect();
      return `${el?.dataset.state} x=${Math.round(r?.x ?? -1)} dialogs=${document.querySelectorAll('[role=dialog]').length}`;
    });
    await page.mouse.click(20, 300);
    await page.waitForTimeout(700);
    const asked = await page.getByRole('heading', { name: 'Discard changes?' }).count();
    const fields = await page.locator('input[name=title]').count();
    out.push(`i=${i} ${state} asked=${asked} fields=${fields}`);
    if (asked) await page.getByRole('button', { name: 'Discard' }).click();
    else if (fields) await page.getByRole('button', { name: 'Close' }).first().click();
    await page.waitForTimeout(800);
  }
  console.log(out.join('\n'));
});
EOF
CI= timeout 280 yarn -s playwright test -c zz-tmp.config.ts zz-race 2>&1 | grep -E "^i=|passed|failed|Error" 
````
<details><summary>result, 207 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeHidden[2m([22m[2m)[22m failed
    Error Context: test-results/tests-zz-race-race-chromium/error-context.md
[1A[2K  1 failed
  1 passed (29.9s)
````
</details>

**31. Bash** 
````
sed -n '/# Page snapshot/,/# Test source/p' test-results/*zz-race*/error-context.md | grep -E "dialog|textbox|Secret|heading|Keep" -A1 | head -30
````
<details><summary>result, 418 chars</summary>

````
              - heading [level=1]: Discussions
            - generic:
--
                  - heading [level=4]: No Entries Found
  - dialog "Create Discussion" [ref=e2]:
    - generic [ref=e3]:
      - heading "Create Discussion" [level=2] [ref=e5]
      - generic [ref=e7]:
--
          - textbox "Title" [active] [ref=e11]
        - generic [ref=e13]:
--
          - textbox "Body" [ref=e15]
    - generic [ref=e16]:
````
</details>

**32. Bash** 
````
python3 - <<'EOF'
p='e2e/tests/zz-race.spec.ts'
s=open(p).read()
s=s.replace("""    await page.keyboard.press('Escape');
    await expect(form).toBeHidden();""","""    await expect(page.getByLabel('Title')).toBeFocused();
    await page.waitForTimeout(i % 2 ? 0 : 100);
    await page.keyboard.press('Escape');
    await expect(form).toBeHidden();""").replace("i < 8","i < 16")
open(p,'w').write(s)
EOF
CI= timeout 280 yarn -s playwright test -c zz-tmp.config.ts zz-race 2>&1 | grep -E "^i=|passed|failed|Error|waiting" 
````
<details><summary>result, 720 chars</summary>

````
i=0 open x=1279 dialogs=1 asked=1 fields=1
i=1 open x=1279 dialogs=1 asked=1 fields=1
i=2 open x=1279 dialogs=1 asked=1 fields=1
i=3 open x=1280 dialogs=1 asked=1 fields=1
i=4 open x=1280 dialogs=1 asked=1 fields=1
i=5 open x=1280 dialogs=1 asked=1 fields=1
i=6 open x=1279 dialogs=1 asked=1 fields=1
i=7 open x=1280 dialogs=1 asked=1 fields=1
i=8 open x=1280 dialogs=1 asked=1 fields=1
i=9 open x=1280 dialogs=1 asked=1 fields=1
i=10 open x=1280 dialogs=1 asked=1 fields=1
i=11 open x=1280 dialogs=1 asked=1 fields=1
i=12 open x=1280 dialogs=1 asked=1 fields=1
i=13 open x=1280 dialogs=1 asked=1 fields=1
i=14 open x=1280 dialogs=1 asked=1 fields=1
i=15 open x=1280 dialogs=1 asked=1 fields=1
[1A[2K  2 passed (43.1s)
````
</details>

16 of 16 reopen-and-type cycles asked correctly. Now I'm repeating the full spec several times to see whether that failure recurs.


**33. Bash** 
````
rm e2e/tests/zz-race.spec.ts && CI= timeout 290 yarn -s playwright test -c zz-tmp.config.ts zz-tmp --repeat-each=8 --workers=1 --trace=retain-on-failure 2>&1 | grep -E "passed|failed|flaky|>.*\|" 
````
<details><summary>result, 25 chars</summary>

````
[1A[2K  9 passed (1.8m)
````
</details>

**34. Bash** 
````
CI= timeout 290 yarn -s playwright test -c zz-tmp.config.ts --repeat-each=6 --workers=4 --trace=retain-on-failure 2>&1 | grep -E "passed|failed|flaky|Error:|^ +> [0-9]+ \|" | head -20; ls test-results
````
<details><summary>result, 26 chars</summary>

````
[1A[2K  19 passed (1.2m)
````
</details>

**35. Bash** 
````
python3 - <<'EOF'
p='src/components/ui/form/form-drawer.tsx'
s=open(p).read()
a=s.index("  const [dirtyForms"); b=s.index("  const closeDrawer")
s=s[:a]+"""  // the ref answers a click that comes before the next render
  const dirtyForms = React.useRef(new Set<string>());
  const [hasChanges, setHasChanges] = React.useState(false);
  const isDirty = isOpen && hasChanges;

  const reportDirty = React.useCallback((formId: string, dirty: boolean) => {
    if (dirty) {
      dirtyForms.current.add(formId);
    } else {
      dirtyForms.current.delete(formId);
    }
    setHasChanges(dirtyForms.current.size > 0);
  }, []);

"""+s[b:]
s=s.replace("} else if (isDirty) {","} else if (dirtyForms.current.size > 0) {")
open(p,'w').write(s)
EOF
yarn -s vitest run 2>&1 | grep -E "×|Tests |Test Files"; yarn -s check-types; yarn -s lint; CI= timeout 250 yarn -s playwright test -c zz-tmp.config.ts --repeat-each=3 2>&1 | grep -E "passed|failed"
````

**36. Read** 
````
{
 "file_path": "/tmp/ask.png"
}
````
<details><summary>result, 85 chars</summary>

````
 Test Files  26 passed (26)
      Tests  106 passed (106)
[1A[2K  10 passed (57.3s)
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Now mutation checks: I'll break each stated property in turn and confirm a test fails.


**37. Bash** 
````
rm -rf zz-tmp.config.ts e2e/tests/zz-tmp.spec.ts test-results playwright-report e2e/.auth && cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'
A='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
U='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
F='src/components/ui/form/__tests__/form-drawer.test.tsx'
L='src/components/layouts/__tests__/dashboard-layout.test.tsx'
D='src/components/ui/form/form-drawer.tsx'; G='src/components/ui/form/discard-changes-guard.tsx'
CR='src/features/discussions/components/create-discussion.tsx'
M=[
 ('list filter',H,'.filter((discussion) => canSeeDiscussion(discussion, user?.id))','',A),
 ('detail hidden',H,'!discussion || !canSeeDiscussion(discussion, user?.id)','!discussion',A),
 ('patch/delete hidden',H,'return !!discussion && !canSeeDiscussion','return false && !canSeeDiscussion',A),
 ('publish hidden',H,'!discussion || !canSeeDiscussion(discussion, user.id)) {\n      return notFound();\n    }\n    if (!discussion.draft)','!discussion) {\n      return notFound();\n    }\n    if (!discussion.draft)',A),
 ('pin hidden',H,'!discussion || !canSeeDiscussion(discussion, user.id)) {\n      return notFound();\n    }\n    if (pinned &&','!discussion) {\n      return notFound();\n    }\n    if (pinned &&',A),
 ('pin draft',H,'if (pinned && discussion.draft)','if (false)',A),
 ('publish createdAt',H,'draft: false, createdAt: Date.now()','draft: false',A),
 ('publish noop',H,'if (!discussion.draft) {','if (false) {',A),
 ('publish team',H,'teamId: {\n        equals: user.teamId,\n      },\n    };\n    const discussion = db.discussion.findFirst({ where });\n    if (!discussion || !canSeeDiscussion(discussion, user.id)) {\n      return notFound();\n    }\n    if (!discussion.draft)','};\n    const discussion = db.discussion.findFirst({ where });\n    if (!discussion || !canSeeDiscussion(discussion, user.id)) {\n      return notFound();\n    }\n    if (!discussion.draft)',A),
 ('post draft strict',H,'data.draft === true','!!data.draft',A),
 ('comment hidden',C,'!discussion || !canSeeDiscussion(discussion, user?.id)','!discussion',A),
 ('comment draft',C,'if (discussion.draft)','if (false)',A),
 ('row Draft',  'src/features/discussions/components/discussions-list.tsx','{draft && (','{false && (',U),
 ('draft pin button','src/features/discussions/components/discussions-list.tsx','draft ? <></> :','false ? <></> :',U),
 ('comments hidden','src/app/routes/app/discussions/discussion.tsx','{!discussion.draft && (','{true && (',U),
 ('no draft notify',CR,'if (data.draft) return;','',U),
 ('disabled',CR,'disabled={isPending}','',U),
 ('publish invalidate','src/features/discussions/api/publish-discussion.ts','queryClient.invalidateQueries','void ({} as any).x; queryClient.getQueryData',U),
 ('logout','src/lib/auth.tsx',"query.queryKey[0] !== 'authenticated-user'",'false',L),
 ('dirty guard',D,'} else if (dirtyForms.curren
... [708 more characters]
````
<details><summary>result, 1541 chars</summary>

````
list filter CAUGHT
detail hidden CAUGHT
patch/delete hidden CAUGHT
publish hidden CAUGHT
pin hidden CAUGHT
pin draft CAUGHT
publish createdAt CAUGHT
publish noop CAUGHT
publish team CAUGHT
post draft strict CAUGHT
comment hidden CAUGHT
comment draft CAUGHT
row Draft CAUGHT
draft pin button CAUGHT
comments hidden CAUGHT
no draft notify CAUGHT
disabled CAUGHT
publish invalidate CAUGHT
logout CAUGHT
dirty guard CAUGHT
same page CAUGHT
navigation CAUGHT
unload CAUGHT
sent closes CAUGHT
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/dialog/dialog.tsx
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
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/layouts/__tests__/
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-guard.tsx
?? src/components/ui/form/form-dirty-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

All 24 mutations were caught. Now the graph pass: one wording correction, then `affected`, `check` and the checks listed in the nodes.


**38. Bash** 
````
cd /work/bulletproof-react && ursus edit POL-DRAFT-PRIVATE --replace "This includes what a browser still holds after the author has signed out." "This includes what the app has loaded in a tab in which the author then signs out." && ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD; ursus context --since HEAD --checks | head -80
````
<details><summary>result, 5395 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
fmt=0
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-NOTIFY, DOM-DISC-DRAFT, API-DISC-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, POL-DISCARD, FORM-DISCARD
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
API-DISC-LIST	GET /discussions with search, sort and page	via DOM-DISC-LIST
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds API-DISC-LIST, DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Nobody but its author may learn that a draft exists	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NOTIFY	Nothing new announces success	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-DISCARD	Nobody loses what they have typed by closing a form	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # DOM-DISC-LIST, API-DISC-LIST
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  # DOM-DISC-PIN, API-DISC-PIN
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts  # DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  # DISC-PIN-UI
  - admin: Pin on the oldest 
... [2895 more characters]
````
</details>

**39. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: drafts

1. **Mocked comments API accepts unknown discussions** (repo, minor). "Same answer as for a discussion that doesn't exist" had no sensible baseline: POST /comments on an unknown id answered 200 and stored an orphan. Wanted: a 404 to mirror. Did: unknown, other-team and hidden-draft ids now all answer 404.
2. **Sign-out keeps the React Query cache** (repo, major for this task). The next user in the same tab could be shown the author's drafts from cache. Did: `useLogout` now drops all queries but the user; added to the graph (DRAFT-SIGNOUT).
3. **Storybook used a non-data router** (repo, minor). `useBlocker` needs a data router. Did: changed `.storybook/preview.tsx`. Storybook itself was not started.
4. **`prettier --write src` rewrote src/index.css** (repo, minor). The file is not Prettier-clean. Reverted.
5. **react-hook-form `isDirty` under StrictMode** (library, major). An untouched form without default values counted as changed, so an empty Create Discussion asked "Discard changes?". The jsdom tests passed; only the real browser showed it. Did: `Form` compares values with what it opened with; the drawer tests now render in StrictMode.
6. **Repo's Playwright wants a browser that is not installed** (environment, minor). Used a temporary config pointing at /opt/pw-browsers/chromium, removed afterwards.
7. **One unexplained browser failure** (unresolved, unknown severity). Once, in my temporary Playwright spec, a click outside right after typing into a reopened Create Discussion drawer closed it without asking. It did not recur in about 30 repeats. I narrowed one timing window afterwards (the close handler reads a ref), but I have not shown that this was the cause.
8. **`ursus` graph had no product root** (graph, minor). Rules for "every form" and "whatever we add" had nowhere to attach. Did: added feature APP as root and moved POL-DISC-CODE onto it.
EOF
cd /work/bulletproof-react/apps/react-vite && yarn -s vitest run 2>&1 | grep -E "Tests |Test Files"; yarn -s check-types && echo types ok; yarn -s lint && echo lint ok; cd ../.. && git add -A && git commit -q -F - <<'EOF'
feat(react-vite): draft discussions and discard confirmation

- Save as draft / Publish, with `draft` on discussions and
  PUT /discussions/:id/publish in the mocked API
- Drafts are visible to their author only; signing out clears cached data
- POST /comments answers 404 for discussions the caller cannot see
- Closing a changed form drawer, or leaving its page, asks first
- Spec graph: APP root, DRAFT and FORMS features, privacy, notification
  and discard policies

Open decisions:
- Commenting on an unknown or other team's discussion now answers 404 (was 200 with an orphan comment), so it matches a hidden draft; alternative: 200 for both (API-DISC-DRAFT)
- Publish acts at once, without confirmation; alternative: confirm first (DRAFT-UI)
- Publishing a published discussion succeeds and changes n
... [805 more characters]
````
<details><summary>result, 448 chars</summary>

````
 Test Files  26 passed (26)
      Tests  106 passed (106)
types ok
lint ok
 specgraph/nodes/policies/POL-DISC-CODE.json        |   2 +-
 specgraph/nodes/policies/POL-DISCARD.json          |  21 ++
 specgraph/nodes/policies/POL-DRAFT-PRIVATE.json    |  22 ++
 specgraph/nodes/policies/POL-NOTIFY.json           |  21 ++
 43 files changed, 1427 insertions(+), 60 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

Drafts, the "Discard changes?" dialog and the no-new-success-messages rule are built in `apps/react-vite`, with the spec graph updated, in one commit.

**What you get**
- **Drafts:** "Save as draft" in the create form, "Draft" in the list row, and "Publish" on the draft's page. Drafts can be edited and deleted, but not pinned or commented on. The mocked API handles all of this.
- **Privacy:** other users, admins included, don't see drafts in lists or counts. Using a draft's address gets the same answer as an unknown one. Signing out now clears loaded data, so the next person in the same tab can't see it.
- **Lost text:** closing a changed form asks first. So does leaving its page, for example with Back.
- **Messages:** saving a draft and publishing show no success message.

**Decisions for you to check**
- **Comments on unknown discussions:** these, including other teams' discussions, now get 404. Before, the API accepted them, which would have let a draft be told apart from a missing one.
- **Publish:** it acts on one click with no confirmation, even though it can't be undone. For delicate drafts you may want a confirmation.
- **Enter key:** Enter in the create form still publishes, as before, rather than saving a draft.
- **Closing the tab or reloading:** this shows the browser's own warning, because a page can't show its own dialog there.
- **Login and register:** I didn't count these as closable forms, so clicking away from them still loses what was typed.
- **Failed or pending sends:** the form still asks before closing until the send has succeeded.

The commit message lists the remaining smaller choices.

**Checks**
- **Tests, types and lint:** 106 of 106 tests pass, and type check and lint are clean.
- **Mutation checks:** I broke 24 behaviours one at a time, and the tests caught each one.
- **Graph:** `ursus check --strict` and `ursus sync` are ok.
- **Real browser:** the three existing e2e tests and a temporary one for the new flows passed, using the preinstalled Chromium.
- **Not run:** I changed the Storybook setup so form drawers work there, but didn't start Storybook.

**One thing to watch:** in one browser run, clicking outside the create form just after typing closed it without asking. It didn't happen again in about 30 repeats. I closed one possible timing gap, but I can't show it was the cause.

The browser also caught a bug the tests had missed: an empty create form asked to discard changes. It's fixed and now tested. The work log is at `/work/handoff/worklog.md`.
