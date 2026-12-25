# 1 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -3; ls . specgraph .claude/skills /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
f125420 Initial commit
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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose tex
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; sed -n '/^4\./,/^10\./p' .claude/skills/ursus-implement/SKILL.md | head -c 9000 | tail -c 6200
````
<details><summary>result, 2960 chars</summary>

````
4. **Verify.** `ursus context ID... --checks` (or `--since HEAD --checks` before the commit) lists what to run for the nodes and, below, for the rules and contracts that bind them. Run every one, and look yourself at what a `# By hand:` line names; each property listed below a command needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore. Do not skip the plain ones: a stated number (write it out in the test, never import it from the code), and whom or what something applies to (drop the filter that limits it to this user or item, and check that somebody else's data stays). A property whose change no test notices gets a test, or is named in your report.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `constraints`, or a new decision; skill `ursus-author`). List it under `Open decisions:` in the commit body too (one line each: choice, alternative, node), so that the person can overrule it; `Open decisions: none` if there were none.
    - A task that takes a behavior away also takes away its code, its tests and its node (`ursus remove`, skill `ursus-author`).
    - What you write into a node must still be true when your work is done and forgotten: no instructions, no "today", no "not yet". Remove such sentences from the nodes you implemented, too.
    - After editing nodes: `ursus affected --since HEAD` lists what your edits reach and you did not edit. Read each node it names, check the code against each changed rule, and act on it (docs `workflow.md#after-changing-any-node-run-affected`). Then run `ursus context` once more on the nodes of the task, whole, and go through it rule by rule: where does the code keep 
... [460 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 9204 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it; then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T --text TEXT --verification CMD --assert P ...`: `--text` is what the node says, for every type. **Every type except feature and layer needs a `--verification`**, so also a domain, a contract, a data model and a policy; a policy also needs `--severity`, a decision `--category` and `--rationale`. `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:

    ```bash
    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
      --text "When somebody orders with an empty cart, the answer is 400 and no order exists." \
      --constraint "A cart with only sold out goods counts as empty." --link depends_on:CART-01 \
      --verification "pytest tests/test_cart.py -k empty" --assert "400 and no order" --assert "sold out goods do not count"
    # ... all other nodes, links and edits of the task, then:
    ursus check --strict; ursus aff
... [6704 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 7260 chars</summary>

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
... [4760 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v -E '\.(svg|png)$'; cat package.json | head -30
````
<details><summary>result, 7224 chars</summary>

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
src/components/ui/form/
... [4724 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts testing/mocks/handlers/users.ts testing/mocks/handlers/teams.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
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

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/form.tsx components/ui/form/form-drawer.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts components/ui/form/switch.tsx
````
<details><summary>result, 18457 chars</summary>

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
... [15957 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/*.tsx features/discussions/api/*.ts features/comments/components/*.tsx features/comments/api/*.ts
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9ad2be51-05ef-4805-bdf9-96c23e92a4b0/tool-results/bhvat3vbk.txt

Preview (start and end):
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
[… 31.5KB omitted …]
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
  page?: number;
}): Promise<{ data: Comment[]; meta: Meta }> => {
  return api.get(`/comments`, {
    params: {
      discussionId,
      page,
    },
  });
};

export const getInfiniteCommentsQueryOptions = (discussionId: string) => {
  return infiniteQueryOptions({
    queryKey: ['comments', discussionId],
    queryFn: ({ pageParam = 1 }) => {
      return getComments({ discussionId, page: pageParam as number });
    },
    getNextPageParam: (lastPage) => {
      if (lastPage?.meta?.page === lastPage?.meta?.totalPages) return undefined;
      const nextPage = lastPage.meta.page + 1;
      return nextPage;
    },
    initialPageParam: 1,
  });
};

type UseCommentsOptions = {
  discussionId: string;
  page?: number;
  queryConfig?: QueryConfig<typeof getComments>;
};

export const useInfiniteComments = ({ discussionId }: UseCommentsOptions) => {
  return useInfiniteQuery({
    ...getInfiniteCommentsQueryOptions(discussionId),
  });
};
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/update-profile.tsx features/users/components/delete-user.tsx features/users/api/delete-user.ts features/auth/components/*.tsx app/routes/app/discussions/discussion.tsx app/routes/app/discussions/discussions.tsx app/router.tsx; cat testing/test-utils.tsx testing/setup-tests.ts app/routes/app/discussions/__tests__/discussions-page.tsx app/routes/app/discussions/__tests__/discussions-pin.test.tsx | head -400; grep -rnE "Drawer|Dialog|<Form\b|<textarea|<input" --include=*.tsx app features components/layouts
````
<details><summary>result, 28869 chars</summary>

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
import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/d
... [26369 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/components/{create,update,delete}-discussion.tsx discussions/components/{discussion-view,discussions-list,pin-discussion}.tsx
````
<details><summary>result, 13412 chars</summary>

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
... [10912 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/api/{create-discussion,pin-discussion,update-discussion,delete-discussion,get-discussion}.ts comments/components/{comments,comments-list,create-comment}.tsx comments/api/create-comment.ts; cat ../testing/data-generators.ts ../lib/api-client.ts ../lib/authorization.tsx; grep -n "useUser\|queryKey\|logout\|useLogout" -n ../lib/auth.tsx | head -30
````
<details><summary>result, 16298 chars</summary>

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
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const pinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/pin`);
};

type UsePinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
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
    mutationFn: pinDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export c
... [13798 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/routes/app/dashboard.tsx; cat testing/mocks/handlers/auth.ts | head -80; cat ../.eslintrc.cjs | head -90; cat components/ui/form/input.tsx
````
<details><summary>result, 13576 chars</summary>

````
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } from '@/components/ui/button';
import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import { paths } from '@/config/paths';
import { useLogout } from '@/lib/auth';
import { ROLES, useAuthorization } from '@/lib/authorization';
import { cn } from '@/utils/cn';

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '../ui/dropdown';
import { Link } from '../ui/link';

type SideNavigationItem = {
  name: string;
  to: string;
  icon: (props: React.SVGProps<SVGSVGElement>) => JSX.Element;
};

const Logo = () => {
  return (
    <Link className="flex items-center text-white" to={paths.home.getHref()}>
      <img className="h-8 w-auto" src={logo} alt="Workflow" />
      <span className="text-sm font-semibold text-white">
        Bulletproof React
      </span>
    </Link>
  );
};

const Progress = () => {
  const { state, location } = useNavigation();

  const [progress, setProgress] = useState(0);

  useEffect(() => {
    setProgress(0);
  }, [location?.pathname]);

  useEffect(() => {
    if (state === 'loading') {
      const timer = setInterval(() => {
        setProgress((oldProgress) => {
          if (oldProgress === 100) {
            clearInterval(timer);
            return 100;
          }
          const newProgress = oldProgress + 10;
          return newProgress > 100 ? 100 : newProgress;
        });
      }, 300);

      return () => {
        clearInterval(timer);
      };
    }
  }, [state]);

  if (state !== 'loading') {
    return null;
  }

  return (
    <div
      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
      style={{ width: `${progress}%` }}
    ></div>
  );
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 
... [11076 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/auth.tsx lib/react-query.ts app/provider.tsx; cat components/ui/form/__tests__/form.test.tsx; cat app/routes/app/discussions/__tests__/discussion.test.tsx | head -70; cat ../node_modules/react-query-auth/dist/index.js 2>/dev/null | head -60; grep -rn "comments\b.*post\|api.post\|/comments" testing/mocks/handlers/__tests__ | head
````
<details><summary>result, 11052 chars</summary>

````
import { configureAuth } from 'react-query-auth';
import { Navigate, useLocation } from 'react-router';
import { z } from 'zod';

import { paths } from '@/config/paths';
import { AuthResponse, User } from '@/types/api';

import { api } from './api-client';

// api call definitions for auth (types, schemas, requests):
// these are not part of features as this is a module shared across features

const getUser = async (): Promise<User> => {
  const response = await api.get('/auth/me');

  return response.data;
};

const logout = (): Promise<void> => {
  return api.post('/auth/logout');
};

export const loginInputSchema = z.object({
  email: z.string().min(1, 'Required').email('Invalid email'),
  password: z.string().min(5, 'Required'),
});

export type LoginInput = z.infer<typeof loginInputSchema>;
const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
  return api.post('/auth/login', data);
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
import { UseMutationOptions, DefaultOptions } from '@tanstack/react-query';

export cons
... [8552 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ursus show DISC POL-DISC-CODE --checks | tail -20; ursus show DISC; ursus new --help; grep -n "root" /opt/ursus/docs/cli.md | head; ursus root --help
````
<details><summary>result, 8658 chars</summary>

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
# DISC [feature]: Find and pin discussions

none

# POL-DISC-CODE [policy]: Codebase conventions for the discussions work

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
# DISC [feature]: Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the
... [6158 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react; ursus show DISC-API-WRITE DISC-FRESH DISC-PIN-UI; ursus show DISC-API-WRITE DISC-FRESH --checks; grep -rn "type: 'success'" -A2 apps/react-vite/src --include=*.tsx | grep title; grep -n "useNotifications\|success" apps/react-vite/src/features/comments/components/delete-comment.tsx
````
<details><summary>result, 5695 chars</summary>

````
# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state

When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.
Constraints:
- Both handlers today spread the whole request body into the database; take only `title` and `body` from it, otherwise the limit and the pin endpoints can be bypassed.
--- links out:
implements	DOM-DISC-PIN	Pinned discussion
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	DOM-DISC-PIN	Pinned discussion
contains	DISC	Find and pin discussions

# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited or deleted, the list next shown (any search, sort or page) reflects it.
Constraints:
- `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed or outdated link.
- A created or edited discussion that does not match the active search is not shown; the search is not cleared.
--- links out:
depends_on	DISC-LINKS	A shared address opens the same view and paging keeps it
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	DEC-DISC-URL	The address holds the list state
constrains	DOM-DISC-LIST	Discussion list: matching, ordering and paging
contains	DISC	Find and pin discussions

# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.
Constraints:
- Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.
- The button's text and accessible name are exactly `Pin` or `Unpin`. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as DeleteDiscussion does). It shows a 
... [3195 more characters]
````
</details>

**16. MarkChapter** 
````
{
 "title": "Spec graph update"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react
T='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
U=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
D=src/components/ui/form/__tests__/discard-changes.test.tsx
ursus new feature APP --title "Team discussion app" --text "The product: the app in apps/react-vite, where a team discusses, with the mocked API that stands in for its backend."
ursus link APP contains DISC; ursus root APP
ursus new policy POL-APP-DISCARD --parent APP --severity hard --title "Nobody loses what they have typed" \
 --text "From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog \"Discard changes?\" with the buttons \"Discard\" and \"Keep editing\". This goes for every form in the app that can be closed, those added later too. A form without changes closes at once, and so does one that was sent." \
 --constraint "Every way of closing counts: the Close button, the X, Escape, a click beside the form and going back in the browser. Keep editing (also Escape or closing the dialog) leaves the form and its text as they are; Discard closes it and the text is gone." \
 --constraint "Reloading or closing the browser tab with a changed form makes the browser ask; its own dialog is used there, as a page cannot show ours." \
 --constraint "A form counts as sent once the server has accepted it: while the answer is pending or after a refusal, closing still asks. A field put back to what it was is unchanged." \
 --verification "$T $D" --assert "Close, X, Escape, outside click and browser back ask when something was typed or changed" --assert "Keep editing keeps the text, Discard closes and drops it" --assert "unchanged or restored forms close at once, sent forms close without asking" --assert "a refused submit still asks" --assert "tab close is guarded only while changed"
ursus new policy POL-APP-MESSAGES --parent APP --severity hard --title "No new messages for success" \
 --text "Messages in the corner that something has worked annoy people, who can see it anyway. Whatever is added from now on shows none. Messages about errors are fine. The only exceptions are the ones the app already had, each at its one place: creating, updating, deleting, pinning and unpinning a discussion, creating and deleting a comment, updating the profile and deleting a user." \
 --constraint "Saving a draft and publishing are new actions: they show no success message, also not the one for creating a discussion." \
 --verification "$T $U -t message" --assert "no success message after Save as draft" --assert "no success message after Publish"
ursus new policy POL-DISC-DRAFT-PRIVATE --parent APP --severity hard --title "A draft is known to its author only" \
 --text "People write drafts about delicate matters. Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its titl
... [4787 more characters]
````
<details><summary>result, 2729 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/policies/POL-APP-DISCARD.json
created nodes/policies/POL-APP-MESSAGES.json
created nodes/policies/POL-DISC-DRAFT-PRIVATE.json
created nodes/domains/DOM-DISC-DRAFT.json
created nodes/api_contracts/API-DISC-DRAFT.json
created nodes/behaviors/DISC-DRAFT-UI.json
linked
linked
linked
edited
edited
linked
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
# Nodes

DISC [feature]: Find and pin discussions (in APP)
DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging (in DISC, constrains API-DISC-LIST, constrains DISC-API-LIST, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-SEARCH, constrains DISC-SORT, depends_on DOM-DISC-DRAFT)
API-DISC-PIN [api_contract]: Pin and unpin endpoints (in DISC, constrains DISC-API-PIN, constrains DISC-PIN-UI, implements DOM-DISC-PIN)
DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state (in DISC, implements DOM-DISC-PIN)
DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned (in DISC, depends_on DISC-API-PIN)
DISC-FRESH [behavior]: The list is current after create, edit and delete (in DISC, depends_on DISC-LINKS)
APP [feature]: Team discussion app (no links)
POL-APP-DISCARD [policy]: Nobody loses what they have typed (in APP, constrains APP)
POL-APP-MESSAGES [policy]: No new messages for success (in APP, constrains APP)
POL-DISC-DRAFT-PRIVATE [policy]: A draft is known to its author only (in APP, constrains APP)
DOM-DISC-DRAFT [domain]: Draft discussion (in DISC)
API-DISC-DRAFT [api_contract]: Draft and publish in the API (in DISC, implements DOM-DISC-DRAFT)
DISC-DRAFT-UI [behavior]: Save as draft, see it marked, publish it (in DISC, implements API-DISC-DRAFT, implements DOM-DISC-DRAFT)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all but APP)
- POL-APP-DISCARD [policy]: Nobody loses what they have typed (binds all of them)
- POL-APP-MESSAGES [policy]: No new messages for success (binds all of them)
- POL-DISC-DRAFT-PRIVATE [policy]: A draft is known to its author only (binds all of them)
- DOM-DISC-PIN [domain]: Pinned discussion (binds only API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI)
- API-DISC-LIST [api_contract]: GET /discussions with search, sort and page (binds only DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH)
- API-DISC-PIN [api_contract]: Pin and unpin
... [229 more characters]
````
</details>

**18. MarkChapter** 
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

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > /tmp/impl.py <<'EOF'
import re
def sub(f,a,b,n=1):
    s=open(f).read(); assert s.count(a)>=1,(f,a); open(f,'w').write(s.replace(a,b,n))
sub('testing/mocks/db.ts',"    pinned: Boolean,\n","    pinned: Boolean,\n    draft: Boolean,\n")
sub('types/api.ts',"  pinned: boolean;\n","  pinned: boolean;\n  draft: boolean;\n")
sub('testing/mocks/utils.ts',"export function requireAdmin","""// a draft exists for its author only, to everybody else it is like an unknown id
export const canSeeDiscussion = (
  discussion: { draft: boolean; authorId: string },
  userId?: string,
) => !discussion.draft || discussion.authorId === userId;

export const findVisibleDiscussion = (
  discussionId: string,
  user: { id?: string; teamId?: string } | null,
) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: { equals: discussionId },
      teamId: { equals: user?.teamId },
    },
  });
  return discussion && canSeeDiscussion(discussion, user?.id)
    ? discussion
    : null;
};

export function requireAdmin""")
f='testing/mocks/handlers/discussions.ts'
sub(f,"""  sanitizeUser,
  networkDelay,
} from '../utils';""","""  sanitizeUser,
  networkDelay,
  canSeeDiscussion,
  findVisibleDiscussion,
} from '../utils';""")
sub(f,"""  body: string;
};
""","""  body: string;
  draft?: unknown;
};
""")
sub(f,"const findAuthor","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor""")
sub(f,"""    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
""","""    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
""")
sub(f,"""        .filter((discussion) => discussion.title.toLowerCase().includes(q))""","""        .filter((discussion) => canSeeDiscussion(discussion, user?.id))
        .filter((discussion) => discussion.title.toLowerCase().includes(q))""")
s=open(f).read()
a=s.index("        const discussion = db.discussion.findFirst({\n          where: {")
b=s.index("        const result = {\n          ...discussion,",a)
s=s[:a]+"""        const discussion = findVisibleDiscussion(discussionId, user);

        if (!discussion) {
          return notFound();
        }

"""+s[b:]
open(f,'w').write(s)
sub(f,"""        ...pickWritableFields(data),
      });""","""        ...pickWritableFields(data),
        draft: data.draft === true,
      });""")
sub(f,"""        requireAdmin(user);
        const result = db.discussion.update({""","""        requireAdmin(user);
        if (!findVisibleDiscussion(discussionId, user)) {
          return notFound();
        }
        const result = db.discuss
... [12129 more characters]
````
<details><summary>result, 2563 chars</summary>

````
npm notice
npm notice New major version of npm available! 10.9.9 -> 12.2.3
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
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

 .../src/app/routes/app/discussions/discussion.tsx  | 20 +++---
 .../src/components/layouts/dashboard-layout.tsx    | 10 ++-
 .../src/components/ui/form/form-drawer.tsx         | 34 +++++++++-
 apps/react-vite/src/components/ui/form/form.tsx    |  3 +
 .../features/discussions/api/create-discussion.ts  |  2 +-
 .../discussions/components/create-discussion.tsx   | 45 +++++++++----
 .../discussions/components/discussion-view.tsx     |  4 +-
 .../discussions/components/discussions-list.tsx    | 12 ++--
 apps/react-vite/src/testing/mocks/db.ts            |  1 +
 .../src/testing/mocks/handlers/comments.ts         | 20 +++++-
 .../src/testing/mocks/handlers/discussions.ts      | 76 +++++++++++++++++-----
 apps/react-vite/src/testing/mocks/utils.ts         | 21 ++++++
 apps/react-vite/src/types/api.ts                   |  1 +
 specgraph/graph.json                               | 36 ++++++++++
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |  2 +-
 specgraph/nodes/behaviors/DISC-API-WRITE.json      |  4 +-
 specgraph/nodes/behaviors/DISC-FRESH.json          |  2 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |  2 +-
 specgraph/nodes/domains/DOM-DISC-LIST.json         |  5 +-
 specgraph/nodes/features/DISC.json               
... [63 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i 's/  draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/  draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' src/features/discussions/components/discussions-list.tsx
mkdir -p src/components/ui/form/__tests__
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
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
  const base = { teamId: author.teamId, authorId: author.id, createdAt: 1000 };
  const published = await createDiscussion({ ...base, title: 'Public plan' });
  const draft = await createDiscussion({ ...base, title: 'Secret plan' });
  db.discussion.update({
    where: { id: { equals: draft.id } },
    data: { draft: true },
  });
  return { author, otherAdmin, member, published, draft };
};

const requests = (id: string) =>
  [
    ['GET', `/discussions/${id}`],
    ['PATCH', `/discussions/${id}`, { title: 'x', body: 'y' }],
    ['DELETE', `/discussions/${id}`],
    ['PUT', `/discussions/${id}/pin`],
    ['DELETE', `/discussions/${id}/pin`],
    ['PUT', `/discussions/${id}/publish`],
    ['POST', '/comments', { discussionId: id, body: 'hi' }],
  ] as [string, string, object?][];

test.each(['otherAdmin', 'member'] as const)(
  'a draft does not exist for %s',
  async (who) => {
    const users = await setup();
    await loginAsUser(users[who]);

    for (const q of ['', 'plan', 'secret']) {
      const { body } = await call('GET', `/discussions?q=${q}`);
      const total = q === 'secret' ? 0 : 1;
      expect(body.meta).toEqual({ page: 1, total, totalPages: total });
      expect(JSON.stringify(body)).not.toContain('Secret');
    }

    const unknown = requests('unknown');
    for (const [index, request] of requests(users.draft.id).entries()) {
      const answer = await call(...request);
      expect(answer).toEqual(await call(...unknown[index]));
    }
    expect(find(users.draft.id)).toMatchObject({
      title: 'Secret plan',
      draft: true,
      createdAt: 1000,
    });
    expect(db.comment.count()).toBe(0);
  },
);

test('unknown ids answer 404 to an admin', async () => {
  const { otherAdmin } = await setup();
  await loginAsUser(otherAdmin);
  for (const request of requests('unkno
... [12560 more characters]
````
<details><summary>result, 3649 chars</summary>

````
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
    },
  ]
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:71:17
     69| 
     70|   expect(await screen.findByText('Discussion Created')).toBeInTheDocum…
     71|   expect(all()).toMatchObject([{ draft: false }]);
       |                 ^
     72| });
     73| 
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[6/7]⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Publish on the page shows comments and no success message
AssertionError: expected [ Array(4) ] to match object [ { draft: false } ]
- Expected
+ Received
  Array [
    Object {
+     "authorId": "f3b138b2-b71c-429c-be8f-0c8c714ab83d0.8597421551515063",
+     "body": "Text",
+     "createdAt": 1798178376656,
+     "draft": true,
+     "id": "wSzZrMD0bNXafrzkRbwLZ",
+     "pinned": false,
+     "teamId": "4059654d-4eb5-4e0e-a8d9-e47b4e862787",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "e75f3be5-7c61-4a02-9623-c7b2ea21282c0.02402372011749976",
+     "body": "Text",
+     "createdAt": 1798178377657,
      "draft": false,
+     "id": "KzxTK91onxFq4yLU8uQYa",
+     "pinned": false,
+     "teamId": "298e0e16-799c-457e-af6e-2e8abfc37042",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "6dda0445-28dc-4298-8558-a415740dc1040.8019600224926671",
+     "body": "Text",
+     "createdAt": 1798178378469,
+     "draft": false,
+     "id": "yOWuZFBkZlLrCdAMq3Gvt",
+     "pinned": false,
+     "teamId": "3d17f39b-98d6-4219-8cd0-7374fa30e989",
+     "title": "Delicate",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "6d0e40f7-0d46-4257-a5e4-6539e66b3be20.707228905342431",
+     "body": "Possimus molestiae mollitia alias reprehenderit autem saepe est odio qui. Odit est quos. Corrupti similique harum reiciendis. Placeat est at aut quo. Laudantium qui voluptatem nemo accusamus minima. Perferendis quos architecto repellat sed id quae iusto.",
+     "createdAt": 1798178379191,
+     "draft": false,
+     "id": "4f178cad-7b47-4ff6-b548-8bb8487c58d0",
+     "pinned": false,
+     "teamId": "189c54fe-033a-4368-8d5f-07f65d6ab774",
+     "title": "Robust heuristic installation",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
    },
  ]
 ❯ src/app/routes/app/discussions/__tests__/discuss
... [1149 more characters]
````
</details>

Build and lint work; some new tests fail because the mock database keeps records between tests in one file. I'm scoping the assertions and checking the other failures.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
f=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
s=s.replace("const all = () => db.discussion.getAll();","""// the database keeps the rows of earlier tests
const all = () => db.discussion.getAll().slice(before);
let before = 0;
beforeEach(() => {
  before = db.discussion.count();
});""")
open(f,'w').write(s)
f='src/components/ui/form/__tests__/discard-changes.test.tsx'
s=open(f).read()
s=s.replace("onSubmit={({ title }) =>","onSubmit={({ title }: z.infer<typeof schema>) =>")
open(f,'w').write(s)
f='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(f).read()
s=s.replace("expect(db.comment.count()).toBe(0);","expect(\n    db.comment.count({ where: { discussionId: { equals: draftId } } }),\n  ).toBe(0);") if False else s
open(f,'w').write(s)
EOF
npx prettier --write src/components/ui/form/__tests__/discard* $f >/dev/null; yarn vitest run 2>&1 | grep -E "FAIL|Error:|✓ |×|Tests |Test Files|❯ src.*:[0-9]+:" | grep -v "✓" | head -60; yarn -s check-types; yarn -s lint
````
<details><summary>result, 1612 chars</summary>

````
   × a value put back counts as unchanged (defaults undefined) 1072ms
   × a value put back counts as unchanged (defaults { title: 'Stored' }) 1071ms
   × the browser asks on tab close only while changed 59ms
   × publishing needs a sign in 212ms
   × Enter saves a draft 790ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/components/ui/form/__tests__/discard-changes.test.tsx > a value put back counts as unchanged (defaults undefined)
Error: expect(element).not.toBeInTheDocument()
 ❯ src/components/ui/form/__tests__/discard-changes.test.tsx:130:45
 FAIL  src/components/ui/form/__tests__/discard-changes.test.tsx > a value put back counts as unchanged (defaults { title: 'Stored' })
Error: expect(element).not.toBeInTheDocument()
 ❯ src/components/ui/form/__tests__/discard-changes.test.tsx:130:45
 FAIL  src/components/ui/form/__tests__/discard-changes.test.tsx > the browser asks on tab close only while changed
AssertionError: expected true to be false // Object.is equality
 ❯ src/components/ui/form/__tests__/discard-changes.test.tsx:165:30
 FAIL  src/testing/mocks/handlers/__tests__/discussions-draft.test.ts > publishing needs a sign in
AssertionError: expected 404 to be 401 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts:164:27
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Enter saves a draft
AssertionError: expected [ { …(8), …(2) } ] to match object [ { draft: true } ]
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:66:17
 Test Files  3 failed | 22 passed (25)
      Tests  5 failed | 95 passed (100)
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/components/ui/form/form.tsx'
sub(f,"""  // a closable container asks before it drops what was typed
  useReportDirty(form.formState.isDirty);
""","""  // a closable container asks before it drops what was typed
  const values: Record<string, unknown> = form.watch();
  const defaults: Record<string, unknown> = form.formState.defaultValues ?? {};
  // `isDirty` alone stays true for an emptied field without a default value
  useReportDirty(
    form.formState.isDirty &&
      Object.keys(values).some(
        (name) => (values[name] ?? '') !== (defaults[name] ?? ''),
      ),
  );
""")
f='src/features/discussions/components/create-discussion.tsx'
sub(f,"""              type="submit"
              size="sm"
              isLoading={isPending && !isSaving}""","""              type="submit"
              name="intent"
              value="publish"
              size="sm"
              isLoading={isPending && !isSaving}""")
sub(f,"""            const draft = submitter?.getAttribute('value') === 'draft';""","""            // only a click on Submit publishes, as that cannot be undone
            const draft = submitter?.getAttribute('value') !== 'publish';""")
f='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
sub(f,"""test('publishing needs a sign in', async () => {
""","""test('publishing needs a sign in', async () => {
  Cookies.remove(AUTH_COOKIE);
""")
sub(f,"import { env }","import Cookies from 'js-cookie';\n\nimport { env }")
sub(f,"import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
EOF
npx prettier --write src/components/ui/form/form.tsx src/features/discussions/components/create-discussion.tsx >/dev/null; yarn vitest run 2>&1 | grep -E "FAIL|Error:|×|Tests |Test Files|❯ src.*:[0-9]+:" | head -40; yarn -s check-types; yarn -s lint
````
<details><summary>result, 57 chars</summary>

````
 Test Files  25 passed (25)
      Tests  100 passed (100)
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/components/ui/form/form-drawer.tsx'
sub(f,"""  // what was sent is not lost: close without asking
  React.useEffect(() => {
    if (isDone) {""","""  // whether the form that is open now has sent anything
  const hasSent = React.useRef(false);

  // what was sent is not lost: close without asking. A late answer for a form
  // that was discarded must not close the next one.
  React.useEffect(() => {
    if (isDone && hasSent.current) {""")
sub(f,"""        } else {
          open();""","""        } else {
          hasSent.current = false;
          open();""")
sub(f,"""            <div>{children}</div>""","""            <div onSubmit={() => (hasSent.current = true)}>{children}</div>""")
f='src/components/ui/form/__tests__/discard-changes.test.tsx'
sub(f,"onSubmit={({ title }: z.infer<typeof schema>) => setIsDone(title !== 'Refused')}" if "onSubmit={({ title }: z.infer<typeof schema>) => setIsDone(title !== 'Refused')}" in open(f).read() else re if False else open(f).read()[open(f).read().index("        onSubmit="):open(f).read().index("      >\n        {({ register })")],"""        onSubmit={({ title }: z.infer<typeof schema>) => {
          if (title === 'Refused') return;
          // `Slow` is accepted a moment later
          setTimeout(() => setIsDone(true), title === 'Slow' ? 300 : 0);
        }}
""")
s=open(f).read()+"""
test('a late answer does not close the next form', async () => {
  await open();
  await userEvent.type(title()!, 'Slow');
  await press('Send');
  await userEvent.keyboard('{Escape}');
  await press('Discard');
  await press('Open');
  await userEvent.type(title()!, 'New text');

  await act(() => new Promise((resolve) => setTimeout(resolve, 500)));

  expect(title()).toHaveValue('New text');
});
"""
open(f,'w').write(s)
EOF
npx prettier --write src/components/ui/form >/dev/null; yarn vitest run 2>&1 | grep -E "FAIL|×|Tests |Test Files" ; yarn -s check-types; yarn -s lint; cat playwright.config.ts e2e/tests/smoke.spec.ts; ls .env*
````
<details><summary>result, 5045 chars</summary>

````
 Test Files  25 passed (25)
      Tests  101 passed (101)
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
  await page.getByRole('button', { name: 'Submit
... [2545 more characters]
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
ls mocked-db.json e2e/.auth 2>&1
(yarn run-mock-server > /tmp/mock.log 2>&1 &) ; 
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig({ ...base, reporter: 'line', workers: 1,
  webServer: { ...(base.webServer as any), timeout: 60000 },
  projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })) });
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';
test('drafts and discard in a real browser', async ({ page }) => {
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const create = page.getByRole('button', { name: 'Create Discussion' });
  const title = page.getByLabel('Title');
  const ask = page.getByRole('dialog', { name: 'Discard changes?' });
  await create.click();
  await title.fill('Delicate');
  for (const leave of [
    () => page.keyboard.press('Escape'),
    () => page.mouse.click(20, 300),
    () => page.goBack(),
  ]) {
    await leave();
    await expect(ask).toBeVisible();
    await page.getByRole('button', { name: 'Keep editing' }).click();
    await expect(ask).toBeHidden();
    await expect(title).toHaveValue('Delicate');
  }
  await page.screenshot({ path: '/tmp/form.png' });
  await page.keyboard.press('Escape');
  await page.screenshot({ path: '/tmp/ask.png' });
  await page.getByRole('button', { name: 'Discard' }).click();
  await expect(title).toBeHidden();
  await create.click();
  await page.keyboard.press('Escape');
  await expect(title).toBeHidden();
  await create.click();
  await title.fill('Delicate');
  await page.getByLabel('Body').fill('Body');
  await title.press('Enter');
  await expect(title).toBeHidden();
  const row = page.getByRole('row', { name: /Delicate/ });
  await expect(row.getByText('Draft', { exact: true })).toBeVisible();
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('heading', { name: 'Comments:' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Publish' })).toBeHidden();
  await page.goBack();
  await expect(row).toBeVisible();
  await expect(row.getByText('Draft', { exact: true })).toBeHidden();
  await row.getByRole('button', { name: 'Delete Discussion' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Delete Discussion' }).click();
  await expect(row).toBeHidden();
});
EOF
sleep 4; timeout 200 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 843 chars</summary>

````
ls: cannot access 'mocked-db.json': No such file or directory
ls: cannot access 'e2e/.auth': No such file or directory
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:2:1 › drafts and discard in a real browser
[1A[2K  4 passed (43.3s)
Done in 44.18s.
````
</details>

**25. Read** 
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

**26. Read** 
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

**27. MarkChapter** 
````
{
 "title": "Verification and commit"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
rm -rf pw.tmp.config.ts e2e/tests/zz-tmp.spec.ts e2e/.auth mocked-db.json playwright-report test-results; pkill -f mock-server; pkill -f vite
git status --short
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'; U='src/testing/mocks/utils.ts'
F='src/components/ui/form/form-drawer.tsx'; D='src/components/ui/form/discard-changes.tsx'
CD='src/features/discussions/components/create-discussion.tsx'
tests='discussions-draft discard-changes'.split()
m=[(U,"!discussion.draft || discussion.authorId === userId","true"),
 (H,".filter((discussion) => canSeeDiscussion(discussion, user?.id))",""),
 (H,"if (pinned && discussion.draft)","if (false)"),
 (C,"if (discussion.draft)","if (false)"),
 (C,"if (!discussion) {","if (false) {"),
 (H,"if (!discussion.draft) {","if (false) {"),
 (H,"data: { draft: false, createdAt: Date.now() }","data: { draft: false }"),
 (H,"data.draft === true","Boolean(data.draft)"),
 (H,"const pickWritableFields = ({ title, body }: DiscussionBody) => ({","const pickWritableFields = ({ title, body, draft }: any) => ({ ...(draft !== undefined && { draft }),"),
 (F,"if (isDirty) {","if (false) {"),
 (F,"isDone && hasSent.current","isDone"),
 (F,"{isOpen && isDirty && <LeaveGuard onDiscard={discard} />}",""),
 (D,"window.addEventListener('beforeunload', ask);",""),
 (CD,"if (data.draft) return;",""),
 (CD,"!== 'publish'","=== 'draft'"),
 ('src/components/layouts/dashboard-layout.tsx',"queryKey[0] !== 'authenticated-user'","false"),
 ('src/features/discussions/components/discussions-list.tsx',"draft ? <></> :","false ? <></> :"),
 ('src/app/routes/app/discussions/discussion.tsx',"!discussion.draft &&","true &&"),
]
for f,a,b in m:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','vitest','run',*tests],capture_output=True,text=True)
    open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',a[:60])
EOF
python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 4026 chars</summary>

````
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/features/DISC.json
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/discard-changes.test.tsx
?? src/components/ui/form/discard-changes.tsx
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? ../../specgraph/nodes/api_contracts/API-DISC-DRAFT.json
?? ../../specgraph/nodes/behaviors/DISC-DRAFT-UI.json
?? ../../specgraph/nodes/domains/DOM-DISC-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/policies/POL-APP-DISCARD.json
?? ../../specgraph/nodes/policies/POL-APP-MESSAGES.json
?? ../../specgraph/nodes/policies/POL-DISC-DRAFT-PRIVATE.json
caught !discussion.draft || discussion.authorId === userId
caught .filter((discussion) => canSeeDiscussion(discussion, user?.i
caught if (pinned && discussion.draft)
caught if (discussion.draft)
caught if (!discussion) {
caught if (!discussion.draft) {
caught data: { draft: false, createdAt: Date.now() }
caught data.draft === true
caught const pickWritableFields = ({ title, body }: DiscussionBody)
caught if (isDirty) {
caught isDone && hasSent.current
caught {isOpen && isDirty && <LeaveGuard onDiscard={discard} />}
caught window.addEventListener('beforeunload', ask);
caught if (data.draft) return;
caught !== 'publish'
caught queryKey[0] !== 'authenticated-user'
caught draft ? <></> :
caught !discussion.draft &&
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form
... [1526 more characters]
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react
ursus edit POL-APP-DISCARD --constraint "A late answer to a form that was discarded does not close the form opened after it." --verification "cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/discard-changes.test.tsx" 2>&1 | tail -2; ursus show POL-APP-DISCARD --checks
````
<details><summary>result, 474 chars</summary>

````
edited
# POL-APP-DISCARD [policy]: Nobody loses what they have typed

cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/discard-changes.test.tsx
  - Close, X, Escape, outside click and browser back ask when something was typed or changed
  - Keep editing keeps the text, Discard closes and drops it
  - unchanged or restored forms close at once, sent forms close without asking
  - a refused submit still asks
  - tab close is guarded only while changed
````
</details>

**30. Bash** 
````
cd /work/bulletproof-react
ursus edit POL-APP-DISCARD --assert "a late answer for a discarded form does not close the next one" >/dev/null
ursus check --strict; ursus fmt --check && echo fmt ok; ursus affected --since HEAD; ursus context --since HEAD --checks
cd apps/react-vite; for a in "src/testing/mocks/handlers/__tests__/discussions-draft.test.ts" "src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t message" "src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t signing"; do yarn vitest run $a 2>&1 | grep -E "Tests "; done
````
<details><summary>result, 5322 chars</summary>

````
ok: 0 error(s), 0 warning(s)
fmt ok
Changed: DISC, DOM-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, POL-APP-DISCARD, POL-APP-MESSAGES, POL-DISC-DRAFT-PRIVATE, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-DRAFT-UI

Not edited, but built on a change. Read each one:
API-DISC-LIST	GET /discussions with search, sort and page	via DOM-DISC-LIST
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds API-DISC-LIST, DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-APP-DISCARD	Nobody loses what they have typed	binds DOM-DISC-PIN, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-APP-MESSAGES	No new messages for success	binds DOM-DISC-PIN, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-DISC-DRAFT-PRIVATE	A draft is known to its author only	binds DOM-DISC-PIN, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # DOM-DISC-LIST, API-DISC-LIST
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  # API-DISC-PIN, DOM-DISC-PIN
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts  # DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  # DISC-PIN-UI
  - admin: Pin on the oldest row moves it first, shows Pinned and Unpin
  - Unpin restores
  - with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no
... [2822 more characters]
````
</details>

Checks pass. I'm now writing the work log, then doing a final full run and committing.


**31. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- [minor] Graph had no product root. The new rules (lost text, messages, draft privacy) reach forms and pages outside the only feature, DISC. Wanted a place for product-wide rules; added feature APP containing DISC and made it the root (`ursus root`).
- [minor] `ursus affected --since HEAD` listed almost every existing node under each new product-wide rule. Wanted a short list of what needs a look; checked them as a group.
- [minor] react-hook-form `isDirty` stays true when a field without a default value is typed in and emptied again. Found by a new test; `Form` now also compares the values, treating missing and '' as equal.
- [minor] user-event's Enter submit ignores buttons tied to a form by the `form` attribute and sends no submitter; a real browser picks the first one. My first version would have published in that case. Now only an explicit Submit click publishes.
- [minor] Test setup keeps the mock database and the login cookie between tests of one file (`resetDb` only clears localStorage). New tests failed on leftovers; they now count only their own rows and clear the cookie.
- [minor] Guessed throughout where the request was silent; see "Open decisions" in the commit message.
EOF
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | grep -E "Tests |Test Files"; yarn -s check-types && yarn -s lint && echo types-lint-ok; ursus check --strict
cd ../..; git add -A; git status --short | wc -l
git commit -q -F - <<'EOF'
Add discussion drafts and ask before discarding typed text

- "Save as draft" next to "Submit", "Draft" mark in the list, "Publish" on
  the draft's page; the mocked API learns the same.
- Drafts are invisible to everyone but their author; cached data is dropped
  at sign out.
- Every closable form asks "Discard changes?" when it was changed.
- Graph: product root APP, rules for lost text, success messages and draft
  privacy, and nodes for drafts.

Open decisions:
- Enter in the create form saves a draft, not publishes (alternative: Enter submits as before) - DISC-DRAFT-UI
- Publishing has no confirmation step (alternative: ask first) - DISC-DRAFT-UI
- Publishing a published discussion succeeds and keeps its date (alternative: 400) - API-DISC-DRAFT
- Publish needs the admin role; 403 otherwise (alternative: author only, whatever the role) - API-DISC-DRAFT
- Unknown, other team's and hidden discussions now answer 404 on edit, delete and comment; before they answered 200, and another team's admin could delete (alternative: keep) - API-DISC-DRAFT
- The draft page shows no comment section (alternative: empty section without button) - DISC-DRAFT-UI
- Sign out drops cached data (alternative: rely on refetching) - POL-DISC-DRAFT-PRIVATE
- Browser back asks too; tab close and reload use the browser's own dialog - POL-APP-DISCARD
- A form counts as sent once the server accepts it; while pending, closing asks - POL-APP-DISCARD
... [132 more characters]
````
<details><summary>result, 352 chars</summary>

````
 Test Files  25 passed (25)
      Tests  101 passed (101)
types-lint-ok
ok: 0 error(s), 0 warning(s)
33
4fd4c82 Add discussion drafts and ask before discarding typed text
 .../__tests__/discussions-draft.test.tsx           | 135 +++++++++++++++
 .../src/app/routes/app/discussions/discussion.tsx  |  20 ++-
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Drafts are built in `apps/react-vite` and committed as one commit; the other two apps are unchanged.

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit", drafts show "Draft" in the list, and their page has "Publish" and no comments. The mocked API behaves the same way.
- **Privacy:** to everyone but the author, a draft is missing from lists and totals, and its address answers like an unknown one. Signing out also clears loaded data, so the next person in the same tab can't see it.
- **Lost text:** all four forms that can be closed now ask "Discard changes?". This also covers Escape, clicking outside and the browser's Back button. On reload or tab close, the browser shows its own warning instead.
- **Messages:** saving a draft and publishing show no success message.

**Decisions I made for you** (all are also in the commit message)
- **Enter saves a draft.** Publishing can't be undone, so it takes a click on "Submit". Before, Enter submitted.
- **No confirmation on Publish.**
- **Edit, delete and comment now answer "not found"** for unknown, hidden or other teams' discussions. Before, they reported success, and an admin of another team could delete a discussion.
- **A form counts as sent once the server accepts it.** Closing it while the answer is still pending asks first.

**Checks**
- All 101 tests, the type check and lint pass.
- The two existing browser tests passed, as did a temporary one for drafts and the discard dialog that I removed afterwards. I added the late-answer test to the form tests before these runs.
- I deliberately broke 18 key lines one at a time, and the new tests caught every one.
- `ursus check --strict`, `fmt --check` and `sync` are clean.

**Limits to know about**
- If you keep typing after pressing Submit, before the server answers, that extra text is lost when the form closes.
- If an author's account is deleted, their drafts remain stored but nobody can see or delete them.
- The mock backend keeps its data in the browser, so developer tools can read drafts there. A real backend has to enforce the same privacy rules.

The work log is in `/work/handoff/worklog.md`.
