# 3 / s1


**1. Bash** 
````
git status --short && git log --oneline | head -3 && ls . specgraph .claude/skills /opt/ursus/docs && cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
ca4265c Initial commit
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
sed -n '/## 4\|^4\./,$p' .claude/skills/ursus-implement/SKILL.md | head -c 7000; 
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
cat .claude/skills/ursus-author/SKILL.md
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
ursus context --outline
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
cd /work/bulletproof-react/apps/react-vite && git ls-files src e2e | grep -v '\.stories' | tr '\n' ' '; cat package.json | head -30; cat /opt/ursus/docs/node-types.md | head -60
````
<details><summary>result, 9349 chars</summary>

````
e2e/.eslintrc.cjs e2e/tests/auth.setup.ts e2e/tests/profile.spec.ts e2e/tests/smoke.spec.ts src/app/index.tsx src/app/provider.tsx src/app/router.tsx src/app/routes/app/dashboard.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx src/app/routes/app/discussions/__tests__/discussions-links.test.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx src/app/routes/app/discussions/__tests__/discussions-search.test.tsx src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx src/app/routes/app/discussions/__tests__/discussions.test.tsx src/app/routes/app/discussions/discussion.tsx src/app/routes/app/discussions/discussions.tsx src/app/routes/app/profile.tsx src/app/routes/app/root.tsx src/app/routes/app/users.tsx src/app/routes/auth/login.tsx src/app/routes/auth/register.tsx src/app/routes/landing.tsx src/app/routes/not-found.tsx src/assets/logo.svg src/components/errors/main.tsx src/components/layouts/auth-layout.tsx src/components/layouts/content-layout.tsx src/components/layouts/dashboard-layout.tsx src/components/layouts/index.ts src/components/seo/__tests__/head.test.tsx src/components/seo/head.tsx src/components/seo/index.ts src/components/ui/button/button.tsx src/components/ui/button/index.ts src/components/ui/dialog/__tests__/dialog.test.tsx src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/components/ui/dialog/confirmation-dialog/index.ts src/components/ui/dialog/dialog.tsx src/components/ui/dialog/index.ts src/components/ui/drawer/__tests__/drawer.test.tsx src/components/ui/drawer/drawer.tsx src/components/ui/drawer/index.ts src/components/ui/dropdown/dropdown.tsx src/components/ui/dropdown/index.ts src/components/ui/form/__tests__/form.test.tsx src/components/ui/form/error.tsx src/components/ui/form/field-wrapper.tsx src/components/ui/form/form-drawer.tsx src/components/ui/form/form.tsx src/components/ui/form/index.ts src/components/ui/form/input.tsx src/components/ui/form/label.tsx src/components/ui/form/select.tsx src/components/ui/form/switch.tsx src/components/ui/form/textarea.tsx src/components/ui/link/index.ts src/components/ui/link/link.tsx src/components/ui/md-preview/index.ts src/components/ui/md-preview
... [6849 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts; cat testing/mocks/handlers/users.ts testing/mocks/handlers/teams.ts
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
cat components/ui/form/form.tsx components/ui/form/form-drawer.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/layouts/dashboard-layout.tsx
````
<details><summary>result, 23774 chars</summary>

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
... [21274 more characters]
````
</details>

**8. Bash** 
````
cat features/discussions/components/{create-discussion,update-discussion,discussion-view,discussions-list,delete-discussion}.tsx features/discussions/api/{create,update,get-discussion,pin}*.ts app/routes/app/discussions/{discussion,discussions}.tsx
````
<details><summary>result, 21817 chars</summary>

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
... [19317 more characters]
````
</details>

**9. Bash** 
````
cat features/users/components/update-profile.tsx features/comments/components/{create-comment,comments}.tsx features/auth/components/register-form.tsx; grep -rnE "FormDrawer|<Drawer|<Dialog[ >]|<form|<Form$|<Form " --include=*.tsx . | grep -v -E "stories|__tests__"
````
<details><summary>result, 11475 chars</summary>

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
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, 
... [8975 more characters]
````
</details>

**10. Bash** 
````
cat lib/auth.tsx lib/react-query.ts lib/api-client.ts testing/test-utils.tsx app/router.tsx app/provider.tsx | grep -v '^import'; cat components/ui/form/__tests__/form.test.tsx; ls components/ui/drawer/__tests__ components/ui/form; grep -rln "FormDrawer" --include=*.stories.tsx .; cat ../src/testing/mocks/handlers/__tests__/discussions-pin.test.ts | head -70; grep -rn "comments" --include=*.test.* . | head; grep -n discussion testing/data-generators.ts -i -A8; cat app/routes/app/dashboard.tsx | head -30
````
<details><summary>result, 15840 chars</summary>

````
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

export const queryConfig = {
  queries: {
    // throwOnError: true,
    refetchOnWindowFocus: false,
    retry: false,
    staleTime: 1000 * 60,
  },
} satisfies DefaultOptions;

export type ApiFnReturnType<FnType extends (...args: any) => Promise<any>> =
  Awaited<ReturnType<FnType>>;

export type QueryConfig<T extends (...args: any[]) => an
... [13340 more characters]
````
</details>

Still on track: I've read the graph, the skills and the code. Next I'll write the drafts, privacy, lost-text and messages rules into the spec graph, then implement them.


**11. Bash** 
````
cd /work/bulletproof-react && cat specgraph/graph.json; cd apps/react-vite/src; grep -rn -B1 "title: '.*\(Created\|Updated\|Deleted\|Pinned\|Saved\)'\|type: 'success'" --include=*.ts* features app lib | grep title; ursus show DISC-API-WRITE DISC-FRESH DISC-PIN-UI DOM-DISC-PIN --checks 2>&1 | head -60
````
<details><summary>result, 4490 chars</summary>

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
features/comments/components/delete-comment.tsx:22:          title: 'Comment Deleted',
features/comments/components/create-comment.tsx:24:          title: 'Comment Created',
features/discussions/components/update-discussion.tsx:26:          title: 'Discussion Updated',
features/discussions/components/delete-discussion.tsx:21:          titl
... [1990 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/g.sh <<'EOF'
set -x
T='cd apps/react-vite && yarn vitest run'
API="$T src/testing/mocks/handlers/__tests__/discussions-draft.test.ts"
UI="$T src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx"
FD="$T src/app/routes/app/__tests__/forms-discard.test.tsx"

ursus new feature APP --title "Team discussion app (apps/react-vite)" --text "The whole product: teams, users, discussions and comments."
ursus link APP contains DISC
ursus root APP
ursus new feature DRAFT --parent DISC --title "Prepare a discussion as a draft" --text "A discussion can be prepared before the team sees it."

ursus new policy POL-DRAFT-PRIVATE --severity hard --link constrains:APP --title "Nobody but its author learns that a draft exists" \
 --text "Until a discussion is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds every answer of the API, every screen and every cache, those added later too. A request by somebody else for a draft, at any address that names it, gets the same answer as for a discussion that does not exist. What one signed-in person loaded is not shown to the next one in the same tab: signing out drops all loaded data." \
 --verification "$API" --assert "list, totals, search and pages of another admin and of a user do not include the draft" --assert "GET, PATCH, DELETE, pin, unpin, publish and comment requests by others answer exactly as for an unknown id and change nothing" \
 --verification "$UI" --assert "after sign out the next person does not see the author's draft from loaded data"

ursus new policy POL-UNSAVED --severity hard --link constrains:APP --title "Nobody loses what they have typed" \
 --text "From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog \"Discard changes?\" with the buttons \"Discard\" and \"Keep editing\". A form without changes closes at once, and so does one that was sent. This goes for every form in the app that can be closed, those added later too. Every way of closing counts: close button, cross, Escape, click beside the form, browser back. Sent means the server accepted it; while sending, or after a refusal, the form still counts as unsent. A change is a difference from what the form opened with. Reloading or leaving the page with changes brings up the browser's own warning, which cannot carry these words. The sign-in and registration pages are pages, not forms that can be closed." \
 --verification "$FD" --assert "each of create discussion, update discussion, create comment and update profile asks when changed" --assert "Keep editing keeps the text, Discard closes and reopening starts fresh" --assert "close button, cross, Escape and browser back ask" --assert "unchanged or reverted closes at once, sent closes at once, pending or refused still asks" --assert "re
... [4710 more characters]
````
<details><summary>result, 3214 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/DRAFT.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-UNSAVED.json
created nodes/policies/POL-NO-SUCCESS.json
created nodes/domains/DOM-DISC-DRAFT.json
created nodes/api_contracts/API-DISC-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
edited
linked
edited
linked
edited
edited
edited
ok: 0 error(s), 0 warning(s)
# Nodes

DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging (in DISC, constrains API-DISC-LIST, constrains DISC-API-LIST, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-SEARCH, constrains DISC-SORT)
DOM-DISC-PIN [domain]: Pinned discussion (in DISC, constrains API-DISC-PIN, constrains DISC-API-PIN, constrains DISC-API-WRITE, constrains DISC-PIN-UI)
API-DISC-LIST [api_contract]: GET /discussions with search, sort and page (in DISC, constrains DISC-API-LIST, constrains DISC-API-PIN, constrains DISC-API-WRITE, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-PIN-UI, constrains DISC-SEARCH, constrains DISC-SORT, depends_on DOM-DISC-DRAFT, implements DOM-DISC-LIST)
API-DISC-PIN [api_contract]: Pin and unpin endpoints (in DISC, constrains DISC-API-PIN, constrains DISC-PIN-UI, depends_on DOM-DISC-DRAFT, implements DOM-DISC-PIN)
DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned (in DISC, depends_on DISC-API-PIN)
APP [feature]: Team discussion app (apps/react-vite) (no links)
DRAFT [feature]: Prepare a discussion as a draft (in DISC)
POL-DRAFT-PRIVATE [policy]: Nobody but its author learns that a draft exists (constrains APP)
POL-UNSAVED [policy]: Nobody loses what they have typed (constrains APP)
POL-NO-SUCCESS [policy]: No new success messages (constrains APP)
DOM-DISC-DRAFT [domain]: Draft discussion (no links)
API-DISC-DRAFT [api_contract]: Save drafts and publish them (depends_on DOM-DISC-DRAFT)
DRAFT-API [behavior]: The mocked API saves, hides and publishes drafts (in DRAFT, implements API-DISC-DRAFT, implements DOM-DISC-DRAFT)
DRAFT-UI [behavior]: Save as draft, see Draft, publish (in DRAFT, depends_on DRAFT-API, implements DOM-DISC-DRAFT)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all but APP, DOM-DISC-DRAFT, API-DISC-DRAFT)
- POL-DRAFT-PRIVATE [policy]: Nobody but its author learns tha
... [714 more characters]
````
</details>

**13. Bash** 
````
ursus link DRAFT contains DOM-DISC-DRAFT; ursus link DRAFT contains API-DISC-DRAFT; ursus show DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-FRESH DISC-PIN-UI; ursus check --strict
````
<details><summary>result, 5257 chars</summary>

````
linked
linked
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.
--- links out:
implements	API-DISC-LIST	GET /discussions with search, sort and page
implements	DOM-DISC-LIST	Discussion list: matching, ordering and paging
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	DOM-DISC-LIST	Discussion list: matching, ordering and paging
contains	DISC	Find and pin discussions
depends_on	DISC-API-PIN	Pin API enforces the admin rule and the limit of 3
depends_on	DISC-SEARCH	Search box filters the list after typing pauses
depends_on	DISC-SORT	Sort select orders the list

# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.
--- links out:
depends_on	DISC-API-LIST	List API searches, sorts and pages the team's discussions
implements	API-DISC-PIN	Pin and unpin endpoints
implements	DOM-DISC-PIN	Pinned discussion
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	API-DISC-PIN	Pin and unpin endpoints
constrains	DOM-DISC-PIN	Pinned discussion
contains	DISC	Find and pin discussions
depends_on	DISC-PIN-UI	Admins pin and unpin from the list; everyone sees Pinned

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
- `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the ol
... [2757 more characters]
````
</details>

**14. Bash** 
````
ursus edit DISC-API-WRITE --replace "Both handlers today spread the whole request body into the database; take only \`title\` and \`body\` from it, otherwise the limit and the pin endpoints can be bypassed." "Create takes only \`title\`, \`body\` and \`draft\` from the request body and edit only \`title\` and \`body\`, otherwise the limit and the pin endpoints can be bypassed." && ursus edit DISC-FRESH --replace "\`useUpdateDiscussion\` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too." "Editing invalidates all discussion lists, not only the discussion itself: a cached list would keep the old title, matches and order." && ursus check --strict
cat > /tmp/impl.py <<'EOF'
import re
root='/work/bulletproof-react/apps/react-vite/src/'
def sub(f,old,new,count=1):
    p=root+f; s=open(p).read()
    assert s.count(old)>=1,(f,old)
    s=s.replace(old,new,count); open(p,'w').write(s)

sub('types/api.ts','  pinned: boolean;\n','  pinned: boolean;\n  draft: boolean;\n')
sub('testing/mocks/db.ts','    pinned: Boolean,\n','    pinned: Boolean,\n    draft: Boolean,\n')

sub('testing/mocks/utils.ts',"""export function requireAdmin""","""// A draft exists for its author only. For everybody else it has to be
// indistinguishable from a discussion that does not exist, so every access to a
// discussion by id or in a list goes through this.
export const canSeeDiscussion = (
  discussion: { teamId: string; authorId: string; draft: boolean },
  user: any,
) =>
  discussion.teamId === user?.teamId &&
  (!discussion.draft || discussion.authorId === user?.id);

export const findVisibleDiscussion = (discussionId: string, user: any) => {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: discussionId } },
  });
  return discussion && canSeeDiscussion(discussion, user) ? discussion : null;
};

export function requireAdmin""")

h='testing/mocks/handlers/discussions.ts'
sub(h,"""  networkDelay,
} from '../utils';""","""  networkDelay,
  canSeeDiscussion,
  findVisibleDiscussion,
} from '../utils';""")
sub(h,"""  body: string;
};""","""  body: string;
  draft?: boolean;
};""")
sub(h,"""const findAuthor""","""const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor""")
sub(h,"""    const where = {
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
    if""","""    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You c
... [9526 more characters]
````
<details><summary>result, 713 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
10:  'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50',
11-  {
12-    variants: {
--
29:        icon: 'size-9',
30-      },
31-    },
--
42:    isLoading?: boolean;
43:    icon?: React.ReactNode;
44-  };
45-
--
54:      isLoading,
55:      icon,
56-      ...props
57-    },
--
67:        {isLoading && <Spinner size="sm" className="text-current" />}
68:        {!isLoading && icon && <span className="mr-2">{icon}</span>}
69-        <span className="mx-2">{children}</span>
70-      </Comp>
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat node_modules/react-query-auth/dist/index.js 2>/dev/null | head -80 || ls node_modules/react-query-auth/dist
````
<details><summary>result, 3276 chars</summary>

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
... [776 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > components/ui/form/form-guard.ts <<'EOF'
import * as React from 'react';

// how a form tells the drawer around it what closing it would lose
export type FormGuard = {
  setDirty: (formId: string, isDirty: boolean) => void;
  setSent: () => void;
};

export const FormGuardContext = React.createContext<FormGuard | null>(null);
EOF
cat > components/ui/form/discard-dialog.tsx <<'EOF'
import { useBlocker } from 'react-router';

import { Button } from '../button';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '../dialog';

type DiscardDialogProps = {
  isOpen: boolean;
  onDiscard: () => void;
  onKeepEditing: () => void;
};

export const DiscardDialog = ({
  isOpen,
  onDiscard,
  onKeepEditing,
}: DiscardDialogProps) => (
  <Dialog open={isOpen} onOpenChange={(open) => !open && onKeepEditing()}>
    <DialogContent className="sm:max-w-[425px]">
      <DialogHeader>
        <DialogTitle>Discard changes?</DialogTitle>
        <DialogDescription>What you have typed will be lost.</DialogDescription>
      </DialogHeader>
      <DialogFooter className="gap-2">
        {/* first, so that it has the focus and Enter loses nothing */}
        <Button variant="outline" onClick={onKeepEditing}>
          Keep editing
        </Button>
        <Button variant="destructive" onClick={onDiscard}>
          Discard
        </Button>
      </DialogFooter>
    </DialogContent>
  </Dialog>
);

// asks before the app navigates away (e.g. browser back) from a changed form
export const LeaveGuard = ({ onDiscard }: { onDiscard: () => void }) => {
  const blocker = useBlocker(
    ({ currentLocation, nextLocation }) =>
      currentLocation.pathname !== nextLocation.pathname,
  );

  return (
    <DiscardDialog
      isOpen={blocker.state === 'blocked'}
      onKeepEditing={() => blocker.reset?.()}
      onDiscard={() => {
        onDiscard();
        blocker.proceed?.();
      }}
    />
  );
};
EOF
python3 -I - <<'EOF'
def sub(f,old,new):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,1))
f='components/ui/form/form-drawer.tsx'
sub(f,"""import * as React from 'react';
""","""import * as React from 'react';
import { UNSAFE_DataRouterContext } from 'react-router';
""")
sub(f,"""} from '../drawer';
""","""} from '../drawer';

import { DiscardDialog, LeaveGuard } from './discard-dialog';
import { FormGuard, FormGuardContext } from './form-guard';
""")
s=open(f).read()
a=s.index("  const { close, open, isOpen }"); b=s.index("      <DrawerTrigger asChild>")
s=s[:a]+"""  const { close, open, isOpen } = useDisclosure();
  const [isAsking, setIsAsking] = React.useState(false);
  const [dirtyForms, setDirtyForms] = React.useState<string[]>([]);
  const hasForm = React.useRef(false);
  const isSent = React.useRef(false);
  // navigation can only be held up inside a data router
  const hasDataRouter = !!React.useContext(UNSAFE_Data
... [3912 more characters]
````
<details><summary>result, 5388 chars</summary>

````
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
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/features/DISC.json
?? src/components/ui/form/discard-dialog.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? ../../specgraph/nodes/api_contracts/API-DISC-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-UI.json
?? ../../specgraph/nodes/domains/DOM-DISC-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/policies/POL-NO-SUCCESS.json
?? ../../specgraph/nodes/policies/POL-UNSAVED.json
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m138[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m138[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0
... [2888 more characters]
````
</details>

The implementation is in and all 70 existing tests pass. I'm fixing one type error, then writing tests for drafts, privacy and the discard dialog.


**17. Bash** 
````
sed -i 's|  draft ? null : <PinDiscussion id={id} pinned={pinned} />;|  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;|' src/features/discussions/components/discussions-list.tsx && cd src && cat app/routes/app/discussions/__tests__/discussions-page.tsx app/routes/app/discussions/__tests__/discussions-pin.test.tsx | head -90; cat app/routes/app/discussions/__tests__/discussions.test.tsx testing/setup-tests.ts
````
<details><summary>result, 5341 chars</summary>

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
import { delay, http } from 'msw';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
import type { Mock } from 'vitest';

import { createDiscussion } from '@/testing/data-generators';
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@
... [2841 more characters]
````
</details>

**18. Bash** 
````
mkdir -p /work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__ && cd /work/bulletproof-react/apps/react-vite/src && cat > testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const notFound = { status: 404, body: { message: 'Discussion not found' } };

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  await loginAsUser(author);
  return { author, admin, member, add };
};

test('only draft: true makes a draft, and every answer says which it is', async () => {
  await setup();
  const post = (extra: object) =>
    request('POST', '/discussions', { title: 't', body: 'b', ...extra });

  const draft = await post({ draft: true });
  expect(draft.body.draft).toBe(true);
  expect((await post({})).body.draft).toBe(false);
  expect((await post({ draft: 'yes' })).body.draft).toBe(false);

  const { id } = draft.body;
  expect((await request('GET', `/discussions/${id}`)).body.data.draft).toBe(
    true,
  );
  const list = await request('GET', '/discussions');
  expect(list.body.data.map((d: any) => d.draft).sort()).toEqual([
    false,
    false,
    true,
  ]);
});

test('the author edits and deletes a draft but cannot publish it by editing', async () => {
  const { add } = await setup();
  const { id } = await add({ draft: true });

  const edited = await request('PATCH', `/discussions/${id}`, {
    title: 'new',
    draft: false,
    createdAt: 99,
  });
  expect(edited.body).toMatchObject({
    title: 'new',
    draft: true,
    createdAt: 1,
  });

  const deleted = await request('DELETE', `/discussions/${id}`);
  expect(deleted.body).toMatchObject({ id, draft: true });
  expect(find(id)).toBeNull();
});

test('publishing counts as creating, and happens once', async () => {
  const { add } = await setup();
  const { id } = await add({ draft: true });

  const before = Date.now();
  const published = await request('PUT', `/discussions/${id}/publish`);
  expect(published).toMatchObject({ status: 200, body: { draft: false } });
  expect(published.body.createdAt).toBeGreaterThanOrEqual(before);
  expect(published.body.createdAt).toBeLessThanOrEqual(Date.now());

  const again = await request(
... [14057 more characters]
````
<details><summary>result (error), 5784 chars</summary>

````
Exit code 1
WebSocket server error: Port is already in use

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stderr | src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > saves a draft, shows it as one and publishes it, without messages
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act

stderr | src/app/routes/app/__tests__/forms-discard.test.tsx > a click beside the form and browser back ask too
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act

stderr | src/app/routes/app/__tests__/forms-discard.test.tsx > a click beside the form and browser back ask too
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act

 ✓ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (2 tests) 3053ms
   ✓ saves a draft, shows it as one and publishes it, without messages 2180ms
   ✓ the next person in the same tab does not see the drafts loaded before 872ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (8 tests) 5899ms
   ✓ only draft: true makes a draft, and every answer says which it is 1109ms
   ✓ the author edits and deletes a draft but cannot publish it by editing 431ms
   ✓ publishing counts as creating, and happens once 415ms
   ✓ publishing needs a signed-in admin 408ms
   ✓ a draft can be neither pinned nor commented on 408ms
   ✓ lists, totals, search and pages of others leave drafts out 1430ms
   ✓ others get the same answers for a draft as for an unknown id 1086ms
   ✓ another team's discussion cannot be edited, del
... [3284 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/forms-discard.test.tsx'
s=open(f).read()
s=s.replace("import { UpdateDiscussion } from '@/features/discussions/components/update-discussion';","import { DiscussionView } from '@/features/discussions/components/discussion-view';")
s=s.replace("<UpdateDiscussion discussionId={id} />","<DiscussionView discussionId={id} />")
s=s.replace("  const drawer2","  const drawer2")
s=s.replace("""  await render(<CreateDiscussion />);
  let drawer""","""  await render(<CreateDiscussion />);
  const before = db.discussion.count();
  let drawer""")
s=s.replace("expect(db.discussion.count()).toBe(1), slow","expect(db.discussion.count()).toBe(before + 1), slow")
s=s.replace("""  await submit(drawer);
  await screen.findByText('Refused');""","""  await submit(drawer);
  await screen.findByText('Refused');
  expect(drawer).toBeInTheDocument();""")
s=s.replace("""  ).toBeInTheDocument();
  await asks();""","""  ).toBeInTheDocument();
  await asks();""")
s=s.replace("""    within(drawer).getAllByRole('button', { name: 'Close' })[0],
  );
  await asks();""","""    within(drawer).getAllByRole('button', { name: 'Close' })[0],
  );
  expect(await asks()).toBeInTheDocument();""")
open(f,'w').write(s)
EOF
npx eslint --fix src/app/routes/app/__tests__ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; yarn -s prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s vitest run draft forms-discard 2>&1 | grep -E "✓|×|→|Tests|Expected|Received" | head -40; yarn -s check-types; yarn -s lint
````
<details><summary>result, 1504 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (2 tests) 2905ms
   ✓ saves a draft, shows it as one and publishes it, without messages 2042ms
   ✓ the next person in the same tab does not see the drafts loaded before 862ms
 ✓ src/app/routes/app/__tests__/forms-discard.test.tsx  (8 tests) 4096ms
   ✓ 'Create Discussion' asks before a change is lost, and only then 675ms
   ✓ 'Update Discussion' asks before a change is lost, and only then 731ms
   ✓ 'Create Comment' asks before a change is lost, and only then 492ms
   ✓ 'Update Profile' asks before a change is lost, and only then 498ms
   ✓ a click beside the form and browser back ask too 362ms
   ✓ a sent form closes without asking 510ms
   ✓ a form that was refused still asks 313ms
   ✓ a form on its way still asks, and its late success spares the next one 513ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (8 tests) 5841ms
   ✓ only draft: true makes a draft, and every answer says which it is 1052ms
   ✓ the author edits and deletes a draft but cannot publish it by editing 415ms
   ✓ publishing counts as creating, and happens once 410ms
   ✓ publishing needs a signed-in admin 414ms
   ✓ a draft can be neither pinned nor commented on 411ms
   ✓ lists, totals, search and pages of others leave drafts out 1430ms
   ✓ others get the same answers for a draft as for an unknown id 1095ms
   ✓ another team's discussion cannot be edited, deleted or commented on 613ms
      Tests  18 passed (18)
````
</details>

**20. Bash** 
````
cat playwright.config.ts .env* e2e/tests/smoke.spec.ts e2e/tests/auth.setup.ts; ls node_modules/.bin | grep -E "playwright|pm2"; which playwright pm2; npm root -g
````
<details><summary>result, 7034 chars</summary>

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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { test, expect } from '@playwright/test';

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
  
... [4534 more characters]
````
</details>

**21. Bash** 
````
(CI= timeout 200 yarn playwright test --reporter=line 2>&1 | tail -30); git status --short --ignored . | grep -v "^ M" | head -20
````
<details><summary>result, 1777 chars</summary>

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
?? src/app/routes/app/__tests__/
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/discard-dialog.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
!! .env
!! node_modules/
!! test-results/
````
</details>

**22. Bash** 
````
ls /opt/pw-browsers/ && cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
cat > e2e/tests/tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp', async ({ page }) => {
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const ask = page.getByRole('dialog', { name: 'Discard changes?' });
  const open = () =>
    page.getByRole('button', { name: 'Create Discussion' }).click();
  await open();
  await page.getByLabel('Title').fill('Draft by enter');
  await page.getByLabel('Body').fill('b');
  await page.mouse.click(10, 300);
  await expect(ask).toBeVisible();
  await page.screenshot({ path: 'test-results/ask.png' });
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Draft by enter');
  await page.keyboard.press('Escape');
  await expect(ask).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(ask).toBeHidden();
  await page.goBack();
  await expect(ask).toBeVisible();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions/);
  await page.getByLabel('Title').press('Enter');
  await expect(page.getByRole('dialog')).toBeHidden();
  await expect(
    page.getByRole('row', { name: /Draft by enter Draft/ }),
  ).toBeVisible();
  await page.screenshot({ path: 'test-results/list.png' });
  await open();
  await page.getByLabel('Title').fill('x');
  await page.getByRole('button', { name: 'Close' }).first().click();
  await page.getByRole('button', { name: 'Discard' }).click();
  await expect(page.getByRole('dialog')).toBeHidden();
  expect(await page.evaluate(() => document.body.style.pointerEvents)).toBe('');
});
EOF
timeout 200 yarn -s playwright test -c pw.tmp.config.ts --workers=1 2>&1 | tail -40
````
<details><summary>result, 1763 chars</summary>

````
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh

Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/tmp.spec.ts:3:1 › tmp
[1A[2K  1) [chromium] › e2e/tests/tmp.spec.ts:3:1 › tmp ──────────────────────────────────────────────────

    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed

    Locator: getByRole('row', { name: /Draft by enter Draft/ })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('row', { name: /Draft by enter Draft/ })[22m


      27 |   await expect(
      28 |     page.getByRole('row', { name: /Draft by enter Draft/ }),
    > 29 |   ).toBeVisible();
         |     ^
      30 |   await page.screenshot({ path: 'test-results/list.png' });
      31 |   await open();
      32 |   await page.getByLabel('Title').fill('x');
        at /work/bulletproof-react/apps/react-vite/e2e/tests/tmp.spec.ts:29:5

    Error Context: test-results/tests-tmp-tmp-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/tmp.spec.ts:3:1 › tmp ───────────────────────────────────────────────────
  3 passed (41.5s)
````
</details>

The existing end-to-end tests pass in a real browser. One step of my temporary drafts check failed (Enter in the title field), so I'm looking at why.


**23. Bash** 
````
grep -nE "row|Draft|dialog|heading" test-results/tests-tmp-tmp-chromium/error-context.md | head -30
````
<details><summary>result, 941 chars</summary>

````
17:Locator: getByRole('row', { name: /Draft by enter Draft/ })
24:  - waiting for getByRole('row', { name: /Draft by enter Draft/ })
63:          - heading "Discussions" [level=1] [ref=e133]
81:                - rowgroup [ref=e151]:
82:                  - row "Title Created At" [ref=e152]:
88:                - rowgroup [ref=e158]:
89:                  - row "Draft by enterDraft December 25, 2026 7:25 AM View Delete Discussion" [ref=e159]:
90:                    - cell "Draft by enterDraft" [ref=e160]
115:  6  |   const ask = page.getByRole('dialog', { name: 'Discard changes?' });
119:  10 |   await page.getByLabel('Title').fill('Draft by enter');
125:  16 |   await expect(page.getByLabel('Title')).toHaveValue('Draft by enter');
135:  26 |   await expect(page.getByRole('dialog')).toBeHidden();
137:  28 |     page.getByRole('row', { name: /Draft by enter Draft/ }),
145:  35 |   await expect(page.getByRole('dialog')).toBeHidden();
````
</details>

The behaviour is right: Enter saved a draft. My selector was wrong, because the row's name has no space before "Draft". Rerunning with that fixed.


**24. Bash** 
````
sed -i 's|/Draft by enter Draft/|/Draft by enter\\s*Draft/|' e2e/tests/tmp.spec.ts && timeout 200 yarn -s playwright test -c pw.tmp.config.ts --workers=1 tmp 2>&1 | tail -12
````
<details><summary>result, 427 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/2] [chromium] › e2e/tests/tmp.spec.ts:3:1 › tmp
[1A[2K  2 passed (16.0s)
````
</details>

**25. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/test-results/ask.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**26. Bash** 
````
rm pw.tmp.config.ts e2e/tests/tmp.spec.ts && rm -rf test-results && cat > e2e/tests/drafts.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

// only a real browser decides which button Enter stands for
test('Enter in the title saves a draft instead of publishing', async ({
  page,
}) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Body').fill('body');
  await page.getByLabel('Title').fill('Entered');
  await page.getByLabel('Title').press('Enter');

  await expect(page.getByRole('dialog')).toBeHidden();
  await expect(
    page.getByRole('row', { name: /Entered\s*Draft/ }),
  ).toBeVisible();
});
EOF
cd /work/bulletproof-react && ursus edit DRAFT-UI --constraint "Enter in a field of the form saves a draft, so that nothing is published by accident." --constraint "Publishing asks no confirmation." --verification "cd apps/react-vite && yarn playwright test drafts.spec.ts" --assert "Enter in the title saves a draft" && ursus check --strict
cd apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
r='/work/bulletproof-react/apps/react-vite/'
m=[
('src/testing/mocks/utils.ts','(!discussion.draft || discussion.authorId === user?.id)','true','draft'),
('src/testing/mocks/handlers/discussions.ts','.filter((discussion) => canSeeDiscussion(discussion, user))','','draft'),
('src/testing/mocks/handlers/discussions.ts','data: { draft: false, createdAt: Date.now() }','data: { draft: false }','draft'),
('src/testing/mocks/handlers/discussions.ts','if (pinned && discussion.draft)','if (false)','draft'),
('src/testing/mocks/handlers/discussions.ts','if (!discussion.draft) {','if (false) {','draft'),
('src/testing/mocks/handlers/comments.ts','if (discussion.draft) {','if (false) {','draft'),
('src/lib/auth.tsx',"queryKey[0] !== 'authenticated-user'",'false','discussions-draft.test.tsx'),
('src/features/discussions/components/create-discussion.tsx','if (data.draft) return;','','discussions-draft.test.tsx'),
('src/components/ui/form/form-drawer.tsx','} else if (isDirty) {','} else if (false) {','forms-discard'),
('src/components/ui/form/form-drawer.tsx','(isSent.current || !hasForm.current)','true','forms-discard'),
('src/components/ui/form/form-drawer.tsx','{hasDataRouter && isDirty && <LeaveGuard onDiscard={discard} />}','','forms-discard'),
('src/components/ui/form/form-drawer.tsx',"window.addEventListener('beforeunload', warn);",'','forms-discard'),
]
for f,a,b,t in m:
    s=open(r+f).read(); assert a in s,a
    open(r+f,'w').write(s.replace(a,b,1))
    try:
        p=subprocess.run(['yarn','-s','vitest','run',t],cwd=r,capture_output=True,timeout=200)
        print('CAUGHT' if p.returncode else 'MISSED',a)
    finally: open(r+f,'w').write(s)
EOF
python3 -I /tmp/mut.py; git diff --stat | tail -1
````
<details><summary>result, 648 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
CAUGHT (!discussion.draft || discussion.authorId === user?.id)
CAUGHT .filter((discussion) => canSeeDiscussion(discussion, user))
CAUGHT data: { draft: false, createdAt: Date.now() }
CAUGHT if (pinned && discussion.draft)
CAUGHT if (!discussion.draft) {
CAUGHT if (discussion.draft) {
CAUGHT queryKey[0] !== 'authenticated-user'
CAUGHT if (data.draft) return;
CAUGHT } else if (isDirty) {
CAUGHT (isSent.current || !hasForm.current)
CAUGHT {hasDataRouter && isDirty && <LeaveGuard onDiscard={discard} />}
CAUGHT window.addEventListener('beforeunload', warn);
 22 files changed, 322 insertions(+), 75 deletions(-)
````
</details>

**27. Bash** 
````
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
timeout 200 yarn -s playwright test -c pw.tmp.config.ts 2>&1 | tail -6; rm -rf pw.tmp.config.ts test-results; yarn -s prettier --check "src/**/*.{ts,tsx}" "e2e/**/*.ts"; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | tail -6; cd /work/bulletproof-react; ursus check --strict; ursus fmt --check; ursus affected --since HEAD; git status --short
````
<details><summary>result, 4406 chars</summary>

````
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/drafts.spec.ts:4:1 › Enter in the title saves a draft instead of publishing
[1A[2K[3/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[4/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  4 passed (26.5s)
Checking formatting...
All matched files use Prettier code style!

 Test Files  25 passed (25)
      Tests  88 passed (88)
   Start at  07:28:24
   Duration  29.00s (transform 611ms, setup 6.69s, collect 7.04s, tests 63.68s, environment 5.16s, prepare 980ms)

ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, POL-DRAFT-PRIVATE, POL-UNSAVED, POL-NO-SUCCESS, DOM-DISC-DRAFT, API-DISC-DRAFT, DRAFT-API, DRAFT-UI
Changed, but not in what they say: DISC

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Nobody but its author learns that a draft exists	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-UNSAVED	Nobody loses what they have typed	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS	No new success messages	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/form.tsx

... [1906 more characters]
````
</details>

**28. Bash** 
````
python3 -I - <<'EOF'
f='apps/react-vite/src/testing/mocks/handlers/users.ts'
s=open(f).read()
s=s.replace("""      const data = (await request.json()) as ProfileBody;
""","""      // nothing but the profile: with another user's id one would get their drafts
      const { email, firstName, lastName, bio } =
        (await request.json()) as ProfileBody;
""").replace("""        data,
      });""","""        data: { email, firstName, lastName, bio },
      });""")
open(f,'w').write(s)
f='apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(f).read()
s+="""
test("nobody gets at a draft by taking over its author's id", async () => {
  const { author, admin, add } = await setup();
  const { id } = await add({ draft: true });
  db.user.delete({ where: { id: { equals: author.id } } });
  await loginAsUser(admin);

  await request('PATCH', '/users/profile', { id: author.id, bio: 'new' });

  expect(
    db.user.findFirst({ where: { id: { equals: admin.id } } })?.bio,
  ).toBe('new');
  expect(await request('GET', `/discussions/${id}`)).toEqual(notFound);
});
"""
open(f,'w').write(s)
EOF
ursus edit API-DISC-DRAFT --constraint "PATCH {API_URL}/users/profile changes only email, firstName, lastName and bio: with another user's id one would see their drafts." --assert "a profile update cannot change the user's id" 2>&1
ursus edit DOM-DISC-PIN --replace "A published discussion is pinned or not; a draft is never pinned" "A published discussion is pinned or not; a draft is never pinned. The flag is"
ursus show DOM-DISC-PIN | head -5
cd apps/react-vite; yarn -s prettier --write "src/testing/**/*.ts" >/dev/null; yarn -s vitest run 2>&1 | tail -6; yarn -s check-types; yarn -s lint; cd ../..; ursus check --strict; ursus fmt --check
````
<details><summary>result, 740 chars</summary>

````
edited
edited
# DOM-DISC-PIN [domain]: Pinned discussion

A published discussion is pinned or not; a draft is never pinned. The flag is (`pinned: boolean`, false when created, shared by everyone in the team). Only an ADMIN of the discussion's team can pin or unpin. A team has at most 3 pinned discussions at any time. Deleting a pinned discussion frees its place. The API enforces the admin rule and the limit; the UI hiding a button is not enforcement.
--- links out:
constrains	API-DISC-PIN	Pin and unpin endpoints

 Test Files  25 passed (25)
      Tests  89 passed (89)
   Start at  07:29:06
   Duration  30.22s (transform 911ms, setup 7.13s, collect 8.29s, tests 65.36s, environment 5.26s, prepare 1.06s)

ok: 0 error(s), 0 warning(s)
````
</details>

**29. Bash** 
````
ursus edit DOM-DISC-PIN --replace "The flag is (\`pinned: boolean\`, false when created, shared by everyone in the team)." "The flag (\`pinned: boolean\`) is false when created and shared by everyone in the team." && ursus context --since HEAD --checks | head -60; ursus check --strict
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- [minor] Graph: no `root` was set; the only feature was about find/pin. The new app-wide rules (lost text, messages, draft privacy) needed something to constrain. Added product feature `APP` containing `DISC` and made it root.
- [minor] Graph: DISC-API-WRITE and DISC-FRESH constraints described the code "today" and were already false. Reworded them.
- [minor] Playwright: `yarn playwright test` wants headless shell build 1217, the workstation has 1243. Ran with a temporary config setting `executablePath: /opt/pw-browsers/chromium` (not committed).
- [minor] Guessed: what "sent" means (accepted by the server), and whether browser back / reload count as closing (yes). Recorded in POL-UNSAVED.
- [minor] Found while doing privacy: profile PATCH wrote any field, including `id` and `role`. Limited to the profile fields (API-DISC-DRAFT).
EOF
````
<details><summary>result, 3763 chars</summary>

````
edited
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # DOM-DISC-LIST, API-DISC-LIST
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  # DOM-DISC-PIN, API-DISC-PIN
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts  # DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  # DISC-PIN-UI
  - admin: Pin on the oldest row moves it first, shows Pinned and Unpin
  - Unpin restores
  - with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no Pinned in that row
  - USER: sees Pinned in the pinned row and no Pin or Unpin button
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  # DISC-FRESH
  - with one shared queryClient / running app: load the list, edit a title via the update flow or useUpdateDiscussion, show the list again within 60 s and assert the new title
  - delete the only discussion on page 2 of a search and assert page 1 rows and no page parameter
  - create while sorted by title and assert it appears in place
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  # POL-DRAFT-PRIVATE, DOM-DISC-DRAFT, API-DISC-DRAFT, DRAFT-API
  - list, totals, search and pages of another admin and of a user do not include the draft
  - GET, PATCH, DELETE, pin, unpin, publish and comment requests by others answer exactly as for an unknown id and change nothing
  - only draft:true on create makes a draft
  - publish sets createdAt to the publish time and draft to false
  - PATCH cannot set draft or createdAt
  - the author edits and deletes a draft
  - draft field in POST, list, GET, PATCH, DELETE, pin and publish answers
  - 400 for pinning and commenting on a draft, nothing stored
  - publish twice keeps createdAt, 401 and 403
  - 404 for PATCH, DELETE and comment on unknown and other teams' ids, nothing changed
  - a profile update cannot change the user's id
  - the contract and the privacy rule hold
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.
... [1263 more characters]
````
</details>

All checks pass, so I'm committing now.


**30. Bash** 
````
ursus fmt --check && git add -A && git status --short | grep -v "^[AM] " ; git commit -q -F - <<'EOF'
feat(react-vite): drafts, discard confirmation for forms

Discussions can be saved as drafts that only their author can learn about,
and published later. Every closable form asks before unsaved text is lost.

Open decisions:
- Enter in the create form saves a draft, not publishes (was: Submit) (DRAFT-UI)
- Publish asks no confirmation (DRAFT-UI)
- Publishing twice succeeds and keeps createdAt (API-DISC-DRAFT)
- PATCH/DELETE/comment on a discussion the caller cannot see now answer 404;
  before: 200, and another team's discussion could be deleted (API-DISC-DRAFT)
- Profile update changes only email, names and bio (API-DISC-DRAFT)
- Signing out drops all loaded data (POL-DRAFT-PRIVATE)
- A form counts as sent once the server accepted it; browser back asks too,
  reload shows the browser's warning; sign-in/registration pages are not
  closable forms (POL-UNSAVED)
- The success messages that existed before stay, listed by action (POL-NO-SUCCESS)
EOF
git status --short; ursus sync --code apps/react-vite/src 2>&1 | tail -5; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 224 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-NO-SUCCESS.json       |  21 +++
 specgraph/nodes/policies/POL-UNSAVED.json          |  25 +++
 40 files changed, 1202 insertions(+), 77 deletions(-)
````
</details>

Drafts are built in `apps/react-vite`, with the spec graph updated to match, in one commit.

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit", draft rows say "Draft", and the draft's page has "Publish". A published discussion is dated at the moment of publishing. Drafts can't be pinned or commented on.
- **Privacy:** other people, admins included, don't see a draft in lists, totals or search. Requests to its address answer as for an unknown discussion, and signing out clears loaded data.
- **Lost text:** all four forms that can be closed (create discussion, edit discussion, comment, profile) now ask "Discard changes?".
- **Messages:** saving a draft and publishing show no success message.

**Decisions to check**
- **Enter key:** pressing Enter in the create form now saves a draft instead of submitting, so nothing is published by accident.
- **Publish:** it takes one click with no confirmation, although it can't be undone.
- **What "sent" means:** while a form is still sending, or after the server refuses it, closing it still asks.
- **Back and reload:** browser back shows the same dialog. Reload or closing the tab can only show the browser's own warning.
- **Sign-in and registration:** I treated these as pages rather than forms that can be closed.
- **Hidden or unknown discussions:** editing, deleting or commenting on one now returns 404. Before, an admin could delete another team's discussion.
- **Profile updates:** they now change only email, names and bio. Before, someone could take over another user's ID, and with it their drafts.

**Checks**
- **Unit and integration tests:** all 89 pass.
- **Type check, lint and graph checks:** all clean.
- **Browser tests:** all 4 passed, using a temporary config pointing at the installed Chromium because the project's Playwright expects a different build. The later profile and wording fixes came after that run.
- **Do the tests catch breakage:** I broke 12 key behaviours on purpose, and the tests failed each time.

**Still open**
- On the registration page, switching "Join Existing Team" on still drops a typed team name. It isn't closing a form, so I left it, but it is lost text.
- Draft privacy is only enforced in the mocked API, where sign-in tokens can be forged and data sits in the browser's storage. A real backend has to enforce it itself.

The work log is in `/work/handoff/worklog.md`.
