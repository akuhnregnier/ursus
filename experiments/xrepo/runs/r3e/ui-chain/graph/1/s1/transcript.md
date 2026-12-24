# 1 / s1


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls specgraph specgraph/* | head -100; ls /opt/ursus/docs; git status; git log --oneline | head -5; cat /work/handoff/worklog.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; sed -n 25,200p .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 2209 chars</summary>

````
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore. Do not skip the plain ones: a stated number (write it out in the test, never import it from the code), and whom or what something applies to (drop the filter that limits it to this user or item, and check that somebody else's data stays). A property whose change no test notices gets a test, or is named in your report.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `constraints`, or a new decision; skill `ursus-author`). List it under `Open decisions:` in the commit body too (one line each: choice, alternative, node), so that the person can overrule it; `Open decisions: none` if there were none.
    - A task that takes a behavior away also takes away its code, its tests and its node (`ursus remove`, skill `ursus-author`).
    - What you write into a node must still be true when your work is done and forgotten: no instructions, no "today", no "not yet". Remove such sentences from the nodes you implemented, too.
    - After editing nodes: `ursus affected --since HEAD` lists what your edits reach and you did not edit. Read each node it names, check the code against each changed rule, and act on it (docs `workflow.md#after-changing-any-node-run-affected`). Then run `ursus context` once more on the nodes of the task, whole, and go through it rule by rule: where does the code keep it?
    - If the commit edits no node, it needs a trailer: `Spec: ID[, ID...]` names the nodes it implements as written; `Spec: none (<reason>)` says that no behaviour changes.
    - The graph holds no status; the outcome lives in code and git.
6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories, relative to the root of the repository) must be ok as well.
````
</details>

**3. Bash** 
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

**4. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 8549 chars</summary>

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
2. **Create.** `ursus new TYPE ID --title T --text TEXT --verification CMD --assert P ...`: `--text` is what the node says, for every type. Features and layers have no verification; a policy also needs `--severity`, a decision `--category` and `--rationale`. `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:

    ```bash
    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
      --text "When somebody orders with an empty cart, the answer is 400 and no order exists." \
      --constraint "A cart with only sold out goods counts as empty." --link depends_on:CART-01 \
      --verification "pytest tests/test_cart.py -k empty" --assert "400 and no order" --assert "sold out goods do not count"
    ```

    Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or g
... [6049 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react; ursus context $(ursus context --outline | grep -oE '^ *[A-Z]+(-[A-Z]+)+' | tr -d ' ' | grep -E '^(DISC|API)') 
````
<details><summary>result, 14573 chars</summary>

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

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.

Rules: the shared ones, DOM-DISC-LIST, API-DISC-LIST
In: DISC
Implements: API-DISC-LIST, DOM-DISC-LIST

# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.

Rules: the shared ones, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN
In: DISC
Implements: API-DISC-PIN, D
... [12073 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e mock-server.ts | grep -v '\.png'; cat package.json
````
<details><summary>result, 10113 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
mock-server.ts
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
src/components/ui/fo
... [7613 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,teams,auth}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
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

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,input,textarea,switch,select,field-wrapper}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts
````
<details><summary>result, 22590 chars</summary>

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
... [20090 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/{create,update,delete,pin}-discussion.ts features/discussions/api/get-discussion*.ts features/discussions/components/{create,update}-discussion.tsx features/discussions/components/{discussion-view,discussions-list,pin-discussion,delete-discussion}.tsx app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 22117 chars</summary>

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
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const updateDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type UpdateDiscussionInput = z.infer<typeof updateDiscussionInputSchema>;

export const updateDiscussion = ({
  data,
  discussionId,
}: {
  data: UpdateDiscussionInput;
  discussionId: string;
}): Promise<Discussion> => {
  return api.patch(`/discussions/${discussionId}`, data);
};

type UseUpdateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof updateDiscussion>;
};

export const useUpdateDiscussion = ({
  mutationConfig,
}: UseUpdateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (data, ...args) => {
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(da
... [19617 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/*.tsx features/comments/api/*.ts features/users/components/update-profile.tsx features/users/components/delete-user.tsx features/auth/components/*.tsx features/users/api/update-profile.ts
````
<details><summary>result, 19906 chars</summary>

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
... [17406 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/provider.tsx app/routes/app/{dashboard,users,profile,root}.tsx app/routes/auth/*.tsx app/routes/app/discussions/discussions.tsx components/layouts/*.tsx components/ui/dropdown/dropdown.tsx testing/test-utils.tsx testing/data-generators.ts app/routes/app/discussions/__tests__/{discussion.test.tsx,discussions-page.tsx}; cat ../e2e/tests/smoke.spec.ts ../e2e/tests/profile.spec.ts
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f19835b2-68de-43c6-85c3-3962c87abfa9/tool-results/bvn9o98js.txt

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

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/f19835b2-68de-43c6-85c3-3962c87abfa9/tool-results/bvn9o98js.txt"
}
````
<details><summary>result, 48741 chars</summary>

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

... [46241 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/{api-client,auth,authorization}.ts* components/ui/table/{table,pagination}.tsx components/ui/link/link.tsx; cat ../mock-server.ts testing/setup-tests.ts config/paths.ts
````
<details><summary>result, 17433 chars</summary>

````
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotifications } from '@/components/ui/notifications';
import { env } from '@/config/env';
import { paths } from '@/config/paths';

function authRequestInterceptor(config: InternalAxiosRequestConfig) {
  if (config.headers) {
    config.headers.Accept = 'application/json';
  }

  config.withCredentials = true;
  return config;
}

export const api = Axios.create({
  baseURL: env.API_URL,
});

api.interceptors.request.use(authRequestInterceptor);
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    const message = error.response?.data?.message || error.message;
    useNotifications.getState().addNotification({
      type: 'error',
      title: 'Error',
      message,
    });

    if (error.response?.status === 401) {
      const searchParams = new URLSearchParams();
      const redirectTo =
        searchParams.get('redirectTo') ||
        window.location.pathname + window.location.search;
      window.location.href = paths.auth.login.getHref(redirectTo);
    }

    return Promise.reject(error);
  },
);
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
          teamName: z.string().min(1, 'Requi
... [14933 more characters]
````
</details>

Reading is done. Now I'm checking how the form drawer is used in tests and stories, then I'll write the spec nodes and the code.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rn "FormDrawer\|type: 'success'" src --include=*.tsx | grep -v "^src/components/ui/form/form-drawer.tsx"; cat .storybook/preview* ; cat src/components/ui/form/__tests__/form.test.tsx src/components/ui/button/button.tsx src/components/ui/form/index.ts src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
````
<details><summary>result, 11183 chars</summary>

````
src/components/ui/form/form.stories.tsx:7:import { FormDrawer } from './form-drawer';
src/components/ui/form/form.stories.tsx:72:export const AsFormDrawer: Story = {
src/components/ui/form/form.stories.tsx:74:    <FormDrawer
src/components/ui/form/form.stories.tsx:85:    </FormDrawer>
src/components/ui/notifications/notification.stories.tsx:33:      type: 'success',
src/features/comments/components/delete-comment.tsx:21:          type: 'success',
src/features/comments/components/create-comment.tsx:4:import { Form, FormDrawer, Textarea } from '@/components/ui/form';
src/features/comments/components/create-comment.tsx:23:          type: 'success',
src/features/comments/components/create-comment.tsx:31:    <FormDrawer
src/features/comments/components/create-comment.tsx:74:    </FormDrawer>
src/features/discussions/components/update-discussion.tsx:4:import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
src/features/discussions/components/update-discussion.tsx:25:          type: 'success',
src/features/discussions/components/update-discussion.tsx:36:      <FormDrawer
src/features/discussions/components/update-discussion.tsx:86:      </FormDrawer>
src/features/discussions/components/delete-discussion.tsx:20:          type: 'success',
src/features/discussions/components/create-discussion.tsx:4:import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
src/features/discussions/components/create-discussion.tsx:19:          type: 'success',
src/features/discussions/components/create-discussion.tsx:28:      <FormDrawer
src/features/discussions/components/create-discussion.tsx:70:      </FormDrawer>
src/features/discussions/components/pin-discussion.tsx:16:    addNotification({ type: 'success', title });
src/features/users/components/delete-user.tsx:19:          type: 'success',
src/features/users/components/update-profile.tsx:4:import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
src/features/users/components/update-profile.tsx:20:          type: 'success',
src/features/users/components/update-profile.tsx:28:    <FormDrawer
src/features/users/components/update-profile.tsx:89:    </FormDrawer>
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
import { SubmitHandler } from 'react-hook-fo
... [8683 more characters]
````
</details>

Storybook uses a non-data router, so a navigation blocker would crash the drawer story. I'll account for that. Next, the graph comes first, as the skill requires.


**15. Bash** 
````
cd /work/bulletproof-react; ursus show DISC-API-PIN DISC POL-DISC-CODE --checks; cat specgraph/graph.json | head -30; ursus new --help; ursus edit --help | head -30; ursus link --help
````
<details><summary>result, 8654 chars</summary>

````
# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.
--- checks:
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
  - admin pins and unpins and GET reflects it
  - fourth pin is 400 with `You can pin at most 3 discussions` and stays unpinned
  - re-pinning with 3 pinned succeeds
  - after unpinning or deleting one a new pin succeeds
  - another team's pins do not count
  - USER gets 403 for both methods
  - another team's discussion is 404
  - signed out is 401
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

# DISC [feature]: Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.
--- checks:
--- links out:
contains	API-DISC-LIST	GET /discussions with search, sort and page
contains	API-DISC-PIN	Pin and unpin endpoints
contains	DEC-DISC-URL	The address holds the list state
contains	DISC-API-LIST	List API searches, sorts and pages the team's discussions
contains	DISC-API-PIN	Pin API enforces the admin rule and the limit of 3
contains	DISC-API-WRITE	Create and edit requests cannot set the pinned state
contains	DISC-EMPTY	A search with no matches offers to clear it
contains	DISC-FRESH	The list is current after create, edit and delete
contains	DISC-LINK-LOGIN	A shared link survives signing in
contains	DISC-LINKS	A shared address opens the same view and paging keeps it
contains	DISC-PIN-UI	Admins pin and unpin from the list; everyone sees Pinned
contains	DISC-SEARCH	Search box filters the list after typing pauses
contains	DISC-SORT	Sort select orders the list
contains	DOM-DISC-LIST	Discussion list: matching, ordering and paging
contains	DOM-DISC-PIN	Pinned discussion
--- linked from:
constrains	POL-DISC-CODE	Codebase conventions for the discussions work

# POL-DISC-CODE [policy, hard]: Codebase conventions for 
... [6154 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/graph.sh <<'EOF'
set -e
U=ursus
T='cd apps/react-vite && yarn vitest run'

$U new feature APP --title "Team discussion app" --text "The team collaboration app in apps/react-vite: teams, discussions, comments and profiles, with the mocked API that stands in for the backend."
$U link APP contains DISC
$U root APP

$U new feature DRAFT --parent APP --title "Drafts" --text "A discussion can be prepared as a draft, seen only by its author, before it is published to the team."
$U new feature FORM --parent APP --title "Forms and messages" --text "What holds for every form of the app and for the messages in the corner."

$U new policy POL-DRAFT-PRIVATE --parent DRAFT --severity hard --title "Nobody but the author learns that a draft exists" \
 --text "Until a draft is published, nobody but its author may learn that it exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds everything the product has and whatever is added later (lists, searches, counts, totals, page numbers, limits, error answers, messages, caches in the browser). Whoever tries the address of another person's draft, in the app or in the API, with any method, gets the same answer as for a discussion that does not exist." \
 --link constrains:APP \
 --verification "$T src/testing/mocks/handlers/__tests__/discussions-draft-private.test.ts" --assert "another admin gets the same status and body for a foreign draft as for a missing id, on every method"

$U new domain DOM-DRAFT --parent DRAFT --title "Draft discussion" \
 --text "A discussion is a draft or published (\`draft: boolean\`). It becomes a draft only when it is saved as one at creation; it is published once, by its author, and there is no way back. At the moment of publishing its createdAt becomes that moment. A draft can be edited and deleted like other discussions, but is neither pinned nor commented on. Who can create, edit, delete and publish follows the discussion rules: an ADMIN of the team, and for a draft only its author. Decided for the owner: publishing a published discussion succeeds and changes nothing (createdAt stays)." \
 --verification "$T src/testing/mocks/handlers/__tests__/discussions-draft.test.ts" --assert "createdAt is the publishing time and stays on a second publish" --assert "no request turns a published discussion into a draft"

$U new api_contract API-DRAFT --parent DRAFT --title "Draft field and publish endpoint" \
 --text "Every discussion in every API answer carries \`draft: boolean\` (false for stored data without it). POST {API_URL}/discussions takes \`draft: true\` to save a draft; any other value or none publishes at once. PATCH ignores \`draft\`. PUT {API_URL}/discussions/:discussionId/publish takes no body and answers 200 with the discussion; refusals: 401 signed out, 403 non-admin, 404 \`Discussion not found\`. PATCH, DELETE and publish of an id that the caller cannot see (missing, another team's, or another person's draft) 
... [7932 more characters]
````
<details><summary>result, 1238 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/DRAFT.json
created nodes/features/FORM.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/domains/DOM-DRAFT.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-PRIVATE.json
created nodes/behaviors/DRAFT-UI.json
created nodes/policies/POL-FORM-DISCARD.json
error: behavior FORM-DISCARD must not implements policy POL-FORM-DISCARD (allowed: behavior -> domain, api_contract -> domain, behavior -> api_contract, behavior -> ui_contract); a policy binds a node by `POL-FORM-DISCARD constrains FORM-DISCARD`, or through a group that contains it
ok: 0 error(s), 0 warning(s)
Changed: APP, DRAFT, FORM, POL-DRAFT-PRIVATE, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-PRIVATE, DRAFT-UI, POL-FORM-DISCARD

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DRAFT-PRIVATE	Nobody but the author learns that a draft exists	binds 16 nodes
POL-FORM-DISCARD	Nobody loses what they have typed	binds 16 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**17. Bash** 
````
sed -i 's/ --link implements:POL-FORM-DISCARD \\$/ \\/' /tmp/graph.sh && sed -n '/^\$U new behavior FORM-DISCARD/,$p' /tmp/graph.sh > /tmp/graph2.sh && (echo 'set -e; U=ursus; T="cd apps/react-vite && yarn vitest run"'; cat /tmp/graph2.sh) > /tmp/graph3.sh && bash /tmp/graph3.sh; ursus check --strict; ursus fmt --check; echo $?
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log: Drafts
- (minor) ursus: `--link implements:<policy>` from a behavior is rejected (correct per docs, the error said what to do). It stopped my batch script halfway; I removed the link and relied on the policy constraining the root.
- (minor) graph: it described only the discussions list and pinning, with no product root and no nodes for create/edit/forms/messages. I added a root feature APP so app-wide rules (discard dialog, no success messages, draft privacy) bind future features.
EOF
````
<details><summary>result, 175 chars</summary>

````
created nodes/behaviors/FORM-DISCARD.json
created nodes/policies/POL-NO-SUCCESS-MSG.json
edited
edited
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
0
````
</details>

Graph is clean. Now the mocked API.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    open(f, 'w').write(s.replace(old, new, count))

sub('src/testing/mocks/db.ts', "    pinned: Boolean,\n", "    pinned: Boolean,\n    draft: Boolean,\n")
sub('src/types/api.ts', "  pinned: boolean;\n}>", "  pinned: boolean;\n  draft: boolean;\n}>")

u = 'src/testing/mocks/utils.ts'
s = open(u).read()
s += '''
// a draft exists for its author only: whoever else asks has to get the same
// answer as for an id that does not exist
export const canSeeDiscussion = (
  user: { id?: string; teamId?: string },
  discussion: { teamId: string; authorId: string; draft: boolean },
) =>
  discussion.teamId === user.teamId &&
  (!discussion.draft || discussion.authorId === user.id);

export const findVisibleDiscussion = (
  user: { id?: string; teamId?: string },
  discussionId: string,
) => {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: discussionId } },
  });
  return discussion && canSeeDiscussion(user, discussion) ? discussion : null;
};
'''
open(u,'w').write(s)

h = 'src/testing/mocks/handlers/discussions.ts'
sub(h, """  requireAdmin,
  sanitizeUser,""", """  requireAdmin,
  sanitizeUser,
  canSeeDiscussion,
  findVisibleDiscussion,""")
sub(h, """type DiscussionBody = {
  title: string;
  body: string;
};""", """type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
};""")
sub(h, """// only these fields may be set by clients, anything else (e.g. pinned) is ignored""", """// only these fields may be set by clients, anything else (e.g. pinned) is ignored;
// `draft` is read on creation only, so that there is no way back to a draft""")
sub(h, """const findAuthor = (authorId: string) => {""", """const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor = (authorId: string) => {""")
s = open(h).read()
start = s.index("    const where = {\n      id: {")
end = s.index("    if (discussion.pinned === pinned) {")
s = s[:start] + """    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
""" + s[end:]
s = s.replace("const result = db.discussion.update({ where, data: { pinned } });", """const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { pinned },
    });""")

# list
s = s.replace("""        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        .filter((discussion) =>""", """        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        // befor
... [16578 more characters]
````
<details><summary>result, 2907 chars</summary>

````
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/index.css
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
?? src/components/ui/form/discard-guard.tsx
?? src/components/ui/form/form-dirty-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? ../../specgraph/nodes/api_contracts/API-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-PRIVATE.json
?? ../../specgraph/nodes/behaviors/DRAFT-UI.json
?? ../../specgraph/nodes/behaviors/FORM-DISCARD.json
?? ../../specgraph/nodes/domains/DOM-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/features/FORM.json
?? ../../specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? ../../specgraph/nodes/policies/POL-NO-SUCCESS-MSG.json

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m290[0m:[93m36[0m - [91merror[0m[90m TS2345: [0mArgument of type 'Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; team: { ...; }; discussion: { ...; }; comment: { ...; }; }, "user"> | null' is not assignable to parameter of type '{ id?: string | undefined; teamId?: string | undefined; }'.
  Type 'null' is not assignable to type '{ id?: string | undefined; teamId?: string | undefined; }'.

[7m290[0m         if (!findVisibleDiscussion(user, discussionId)) {
[7m   [0m [9
... [407 more characters]
````
</details>

**19. Bash** 
````
git checkout -q src/index.css && sed -i 's/  user: { id?: string; teamId?: string },/  user: { id?: string; teamId?: string } | null,/; s/  discussion.teamId === user.teamId \&\&/  discussion.teamId === user?.teamId \&\&/; s/discussion.authorId === user.id);/discussion.authorId === user?.id);/' src/testing/mocks/utils.ts && npx prettier --write src/testing/mocks >/dev/null; yarn -s check-types; echo $?; yarn -s vitest run 2>&1 | tail -40
````
<details><summary>result, 2676 chars</summary>

````
0
   ✓ drops the page and replaces the history entry 786ms
   ✓ a whitespace-only term gives no q and the term is trimmed 1297ms
   ✓ keeps both a pending search and a sort change (route loader: false) 998ms
   ✓ keeps both a pending search and a sort change (route loader: true) 997ms
   ✓ a sort change does not undo a search that is still loading 1038ms
   ✓ a search during a loading sort change keeps both and the history 1627ms
   ✓ keeps a trailing space typed while the results load 1501ms
   ✓ does not navigate back after leaving within the pause (0 ms loader) 991ms
   ✓ does not navigate back after leaving within the pause (700 ms loader) 1675ms
   ✓ does not search while a navigation away is loading 1447ms
   ✓ shows the q of an address that changed from outside 983ms
   ✓ goes back to an address set by typing and shows its q 771ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 920ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 139ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 648ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 101ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2602ms
   ✓ offers to clear a search without matches and keeps the sort 838ms
   ✓ does not show the message while the results load 660ms
   ✓ shows the plain empty state without a search 441ms
   ✓ does not show the message on a page past the end of the matches 660ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 94ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1895ms
   ✓ orders the list by the chosen option and writes it to the address 1456ms
   ✓ labels the select from beside it 437ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 17ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 482ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 129ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 18ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 771ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 769ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 38ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 635ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 633ms

 Test Files  22
... [176 more characters]
````
</details>

Types, lint and the existing 70 tests pass. Now the new tests, API first.


**20. Bash** 
````
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });
  return { user, add };
};

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const create = (extra: object) =>
  request('POST', '/discussions', { title: 't', body: 'b', ...extra });

test('only draft: true makes a draft, and every answer says which', async () => {
  await setup();

  const draft = await create({ draft: true });
  expect(draft.body.draft).toBe(true);
  for (const extra of [{}, { draft: false }, { draft: 'true' }]) {
    expect((await create(extra)).body.draft).toBe(false);
  }

  const { id } = draft.body;
  expect((await request('GET', `/discussions/${id}`)).body.data.draft).toBe(
    true,
  );
  const list = await request('GET', '/discussions');
  expect(list.body.data.map((d: any) => d.draft).sort()).toEqual([
    false,
    false,
    false,
    true,
  ]);
});

test('the author edits and deletes a draft, which stays a draft', async () => {
  const { add } = await setup();
  const { id } = await add({ draft: true });

  const edited = await request('PATCH', `/discussions/${id}`, {
    title: 'new',
    body: 'new body',
    draft: false,
  });
  expect(edited).toMatchObject({
    status: 200,
    body: { title: 'new', draft: true },
  });

  expect((await request('DELETE', `/discussions/${id}`)).status).toBe(200);
  expect(stored(id)).toBeNull();
});

test('publishing sets createdAt once and there is no way back', async () => {
  const { add } = await setup();
  const { id } = await add({ draft: true });

  const before = Date.now();
  const published = await request('PUT', `/discussions/${id}/publish`);
  expect(published).toMatchObject({ status: 200, body: { draft: false } });
  expect(published.body.createdAt).toBeGreaterThanOrEqual(before);
  expect(published.body.createdAt).toBeLessThanOrEqual(Date.now());

  await new Promise((resolve) => setTimeout(resolve, 5));
  const again = await request('PUT', `/discussions/${id}/publish`);
  expect(again.status).toBe(200);
  expect(again.body.createdAt).toBe(published.body.createdAt);

  await request('PATCH', `/discussions/${id}`, {
    title: 
... [16855 more characters]
````
<details><summary>result, 3347 chars</summary>

````
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (5 tests | 1 failed) 4722ms
   × Submit gives draft: false 882ms
     → expected true to be false // Object.is equality
stderr | src/app/__tests__/discard-forms.test.tsx > Update Discussion asks before discarding, but not when unchanged
Warning: An update to UpdateDiscussion inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at UpdateDiscussion (/work/bulletproof-react/apps/react-vite/src/features/discussions/components/update-discussion.tsx:17:29)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/ap
... [847 more characters]
````
</details>

**21. Bash** 
````
grep -n "_activationBehavior" -A14 node_modules/jsdom/lib/jsdom/living/nodes/HTMLButtonElement-impl.js; grep -n "requestSubmit(\|_doRequestSubmit\|submitter\|formSubmission" -B2 -A8 node_modules/jsdom/lib/jsdom/living/nodes/HTMLFormElement-impl.js | head -60; grep '"version"' node_modules/jsdom/package.json
````
<details><summary>result, 1604 chars</summary>

````
19:  _activationBehavior() {
20-    const { form } = this;
21-    if (form && !isDisabled(this)) {
22-      if (this.type === "submit") {
23-        form._doRequestSubmit(this);
24-      }
25-      if (this.type === "reset") {
26-        form._doReset();
27-      }
28-    }
29-  }
30-
31-  _getValue() {
32-    const valueAttr = this.getAttributeNS(null, "value");
33-    return valueAttr === null ? "" : valueAttr;
85-  }
86-
87:  _doRequestSubmit(submitter) {
88-    if (!this.isConnected) {
89-      return;
90-    }
91-
92:    this.requestSubmit(submitter);
93-  }
94-
95-  submit() {
96-    notImplemented("HTMLFormElement.prototype.submit", this._ownerDocument._defaultView);
97-  }
98-
99:  requestSubmit(submitter = null) {
100:    if (submitter !== null) {
101:      if (!isSubmitButton(submitter)) {
102-        throw new TypeError("The specified element is not a submit button");
103-      }
104:      if (submitter.form !== this) {
105-        throw DOMException.create(this._globalObject, [
106-          "The specified element is not owned by this form element",
107-          "NotFoundError"
108-        ]);
109-      }
110-    }
111-
112-    // https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#form-submission-algorithm
--
116-    }
117-
118:    if (!fireAnEvent("submit", this, SubmitEvent, { bubbles: true, cancelable: true, submitter })) {
119-      return;
120-    }
121-
122-    notImplemented("HTMLFormElement.prototype.requestSubmit", this._ownerDocument._defaultView);
123-  }
124-
125-  _doReset() {
126-    if (!this.isConnected) {
  "version": "24.0.0",
````
</details>

The one failure is in my test: the in-memory mock DB survives between tests in a file, so it read the previous case's row. I'll give each case its own title.


**22. Bash** 
````
python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
s=s.replace("const fill = async () => {","const fill = async (title: string) => {")
s=s.replace("'Title'), 'Delicate');","'Title'), title);")
s=s.replace("""const stored = () =>
  db.discussion.findFirst({ where: { title: { equals: 'Delicate' } } });""","""const stored = (title: string) =>
  db.discussion.findFirst({ where: { title: { equals: title } } });""")
s=s.replace("const drawer = await fill();","""// the mock database is shared by the tests of a file
  const title = `Delicate ${action}`;
  const drawer = await fill(title);""")
s=s.replace("expect(stored()?.draft)","expect(stored(title)?.draft)")
s=s.replace("{ name: /Delicate/ }","{ name: (name) => name.includes(title) }")
open(f,'w').write(s)
EOF
npx prettier --write 'src/**/*.test.tsx' >/dev/null; yarn -s vitest run discussions-draft.test.tsx 2>&1 | grep -v '✓' | tail -30; echo "- (minor) repo tests: the MSW in-memory db is not reset between tests of one file (resetDb only clears localStorage), which made a new test read a previous test's row. Used distinct titles." >> /work/handoff/worklog.md
````
<details><summary>result, 1008 chars</summary>

````
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (5 tests | 1 failed) 4368ms
   × {Enter} gives draft: true 758ms
     → expected undefined to be true // Object.is equality

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > {Enter} gives draft: true
AssertionError: expected undefined to be true // Object.is equality

- Expected: 
true

+ Received: 
undefined

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:58:32
     56|   });
     57|   expect(screen.queryByText('Discard changes?')).not.toBeInTheDocument…
     58|   expect(stored(title)?.draft).toBe(draft);
       |                                ^
     59|   const row = await screen.findByRole(
     60|     'row',

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed (1)
      Tests  1 failed | 4 passed (5)
   Start at  20:33:10
   Duration  5.89s (transform 425ms, setup 364ms, collect 609ms, tests 4.37s, environment 211ms, prepare 99ms)
````
</details>

**23. Bash** 
````
sed -i 's/const title = `Delicate ${action}`;/\/\/ braces would be read as keys by userEvent\n  const title = `Delicate ${action.replace(\/[{}]\/g, '\'''\'')}`;/' src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx && npx prettier --write 'src/**/*.test.tsx' >/dev/null; yarn -s vitest run 2>&1 | grep -E '×|Test Files|Tests |Unhandled|blocker' | head; yarn -s check-types; echo tsc $?; yarn -s lint; echo lint $?
````
<details><summary>result, 813 chars</summary>

````
 Test Files  28 passed (28)
      Tests  109 passed (109)
[96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m84[0m:[93m20[0m - [91merror[0m[90m TS2322: [0mType 'Promise<System>' is not assignable to type 'Promise<void>'.
  Type 'System' is not assignable to type 'void'.

[7m84[0m   ['Escape', () => userEvent.keyboard('{Escape}')],
[7m  [0m [91m                   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m

  [96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m69[0m:[93m22[0m
    [7m69[0m const ways: [string, () => Promise<void>][] = [
    [7m  [0m [96m                     ~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from the return type of this signature.


Found 1 error in src/components/ui/form/__tests__/form-drawer.test.tsx[90m:84[0m

tsc 2
lint 0
````
</details>

**24. Bash** 
````
sed -i 's/const ways: \[string, () => Promise<void>\]\[\]/const ways: [string, () => Promise<unknown>][]/' src/components/ui/form/__tests__/form-drawer.test.tsx && yarn -s check-types; echo tsc $?; yarn -s vitest run form-drawer 2>&1 | grep -E 'Tests '; cat playwright.config.ts; ls .env* ; cat .env.example*
````
<details><summary>result, 1901 chars</summary>

````
tsc 0
      Tests  13 passed (13)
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
.env
.env.example
.env.example-e2e
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000
````
</details>

Everything passes. Now the skill's mutation check: break each stated property in turn and confirm a test notices.


**25. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'; U='src/testing/mocks/utils.ts'
CR='src/features/discussions/components/create-discussion.tsx'; FD='src/components/ui/form/form-drawer.tsx'; G='src/components/ui/form/discard-guard.tsx'
M=[
('list filter',H,'.filter((discussion) => canSeeDiscussion(user, discussion))','','draft'),
('author only',U,'(!discussion.draft || discussion.authorId === user?.id)','true','draft'),
('publish createdAt',H,'data: { draft: false, createdAt: Date.now() }','data: { draft: false }','draft'),
('republish',H,'if (!discussion.draft) {','if (false) {','draft'),
('patch draft',H,'data: pickWritableFields(data),','data: data,','draft'),
('draft===true',H,'draft: data.draft === true,','draft: !!data.draft,','draft'),
('pin draft',H,'if (pinned && discussion.draft) {','if (false) {','draft'),
('comment draft',C,'if (discussion.draft) {','if (false) {','draft'),
('comment visible',C,'if (!discussion) {','if (false) {','draft'),
('publish role',H,"""return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
        }
        const discussionId = params.discussionId as string;
        const discussion = findVisible""","""}
        const discussionId = params.discussionId as string;
        const discussion = findVisible""",'draft'),
('patch visible',H,'if (!findVisibleDiscussion(user, discussionId)) {','if (false) {','draft'),
('logout','src/components/layouts/dashboard-layout.tsx',"queryClient.removeQueries({ queryKey: ['discussions'] });",'','dashboard-layout'),
('draft msg',CR,'if (data.draft) return;','','discussions-draft.test.tsx'),
('enter/submitter',CR,"!== 'publish'","=== 'draft-x'",'discussions-draft.test.tsx'),
('pin cell','src/features/discussions/components/discussions-list.tsx','draft ? null :','false ? null :','discussions-draft.test.tsx'),
('comments hidden','src/app/routes/app/discussions/discussion.tsx','{!discussion.draft && (','{true && (','discussions-draft.test.tsx'),
('publish only draft','src/features/discussions/components/discussion-view.tsx','{discussion.draft && <PublishDiscussion','{<PublishDiscussion','discussions-draft.test.tsx'),
('never ask',FD,'if (isDirty) {','if (false) {','form-drawer discard-forms'),
('always ask',FD,'if (isDirty) {','if (true) {','form-drawer discard-forms'),
('sent asks',FD,'      closeNow();\n    }\n  }, [isDone','      setIsAsking(true);\n    }\n  }, [isDone','form-drawer'),
('blocker',G,'currentLocation.pathname !== nextLocation.pathname','false && currentLocation && nextLocation','form-drawer'),
('unload',G,'event.preventDefault();','','form-drawer'),
('discard keeps',G,'onDiscard();','','form-drawer'),
]
for name,f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('MISSING',name); continue
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run('yarn -s vitest run '+t,shell=True,capture_output=True,text=True,timeout=200)
        print(name, 'c
... [158 more characters]
````
<details><summary>result, 1548 chars</summary>

````
list filter caught
author only caught
publish createdAt caught
republish caught
patch draft caught
draft===true caught
pin draft caught
comment draft caught
comment visible caught
publish role caught
patch visible caught
logout caught
draft msg caught
enter/submitter caught
pin cell caught
comments hidden caught
publish only draft caught
never ask caught
always ask caught
sent asks caught
blocker caught
unload SURVIVED
discard keeps caught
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
?? src/app/__tests__/
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/layouts/__tests__/
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-guard.tsx
?? src/components/ui/form/form-dirty-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft-private.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

**26. Bash** 
````
set -a && . ./.env.example-e2e; set +a; export VITE_APP_APP_URL=$VITE_APP_URL; ls mocked-db.json 2>/dev/null; 
(yarn -s vite-node mock-server.ts > /tmp/mock.log 2>&1 &); (yarn -s vite --port 3000 > /tmp/vite.log 2>&1 &); sleep 8
cat > e2e/tmp-drafts.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Secret plan');
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog', { name: 'Discard changes?' })).toBeVisible();
  await page.screenshot({ path: '/tmp/discard.png' });
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Secret plan');
  await page.mouse.click(10, 300);
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await page.goBack();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions/);
  await page.getByLabel('Body').fill('text');
  await page.getByLabel('Title').press('Enter');
  const row = page.getByRole('row', { name: /Secret plan/ });
  await expect(row.getByText('Draft', { exact: true })).toBeVisible();
  await page.screenshot({ path: '/tmp/list.png' });
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Publish' })).toBeHidden();
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Public');
  await page.getByLabel('Body').fill('text');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByLabel('Discussion Created')).toBeVisible();
  await expect(page.getByRole('row', { name: /Public/ }).getByText('Draft')).toBeHidden();
});
EOF
cat > /tmp/pw.config.ts <<'EOF'
import base from '../work/bulletproof-react/apps/react-vite/playwright.config';
export default base;
EOF
sed "s/\.\.\.devices\['Desktop Chrome'\],/&\n        launchOptions: { executablePath: process.env.CHROME },/; s/reporter: 'html',/reporter: 'line',/; s/name: 'setup', testMatch: \/.\*\\\\.setup\\\\.ts\//&, use: { launchOptions: { executablePath: process.env.CHROME } }/" playwright.config.ts > tmp.playwright.config.ts
export CHROME=$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1); echo $CHROME
timeout 250 yarn -s playwright test -c tmp.playwright.config.ts --workers=1 2>&1 | tail -40
````
<details><summary>result, 2377 chars</summary>

````
/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser ────────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.click: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('button', { name: 'Keep editing' })[22m
    [2m    - locator resolved to <button class="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2">…</button>[22m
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


      11 |   await expect(page.getByLabel('Title')).toHaveValue('Secret plan');
      12 |   await page.mouse.click(10, 300);
    > 13 |   await page.getByRole('button', { name: 'Keep editing' }).click();
         |                                                            ^
      14 |   await page.goBack();
      15 |   await page.getByRole('button', { name: 'Keep editing' }).click();
      16 |   await expect(page).toHaveURL(/discussions/);
        at /work/bulletproof-react/apps/react-vite/e2e/tmp-drafts.spec.ts:13:60

    Error Context: test-results/tmp-drafts-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser ─────────────────
  3 passed (57.8s)
````
</details>

The existing smoke and profile tests pass in Chromium. My script shows a real problem the jsdom tests missed: after clicking outside, the question appears and then vanishes. Investigating.


**27. Bash** 
````
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
cat > e2e/tmp-probe.spec.ts <<'EOF'
import { test } from '@playwright/test';

test('probe', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('x');
  await page.waitForTimeout(800);
  const q = page.getByRole('dialog', { name: 'Discard changes?' });
  await page.mouse.move(10, 300);
  await page.mouse.down();
  await page.waitForTimeout(500);
  console.log('after down', await q.count());
  await page.mouse.up();
  await page.waitForTimeout(500);
  console.log('after up', await q.count(), await page.getByRole('dialog', { includeHidden: true }).count());
});
EOF
timeout 200 yarn -s playwright test -c tmp.playwright.config.ts --workers=1 tmp-probe 2>&1 | grep -E 'after|passed|fail|Error'
````
<details><summary>result, 90 chars</summary>

````
after down [33m1[39m
[1A[2Kafter up [33m1[39m [33m2[39m
[1A[2K  2 passed (10.2s)
````
</details>

**28. Bash** 
````
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
cat > e2e/tmp-probe.spec.ts <<'EOF'
import { test } from '@playwright/test';

test('probe', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('x');
  await page.waitForTimeout(800);
  const q = page.getByRole('dialog', { name: 'Discard changes?' });
  const count = async (l: string) => { await page.waitForTimeout(700); console.log(l, await q.count()); };
  await page.keyboard.press('Escape'); await count('escape');
  await page.getByRole('button', { name: 'Keep editing' }).click(); await count('keep');
  await page.mouse.click(10, 300); await count('outside quick');
  console.log('focused', await page.evaluate(() => document.activeElement?.textContent?.slice(0, 40)));
});
EOF
timeout 200 yarn -s playwright test -c tmp.playwright.config.ts --workers=1 tmp-probe 2>&1 | grep -E 'escape|keep|outside|focused|passed|fail|Error'
````
<details><summary>result, 121 chars</summary>

````
escape [33m1[39m
[1A[2Kkeep [33m0[39m
[1A[2Koutside quick [33m1[39m
[1A[2Kfocused 
[1A[2K  2 passed (10.3s)
````
</details>

**29. Bash** 
````
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
rm e2e/tmp-probe.spec.ts
sed -i "s/await page.getByRole('button', { name: 'Keep editing' }).click();$/await page.getByRole('button', { name: 'Keep editing' }).click();\n  await expect(page.getByRole('dialog', { name: 'Discard changes?' })).toHaveCount(0);/" e2e/tmp-drafts.spec.ts
timeout 250 yarn -s playwright test -c tmp.playwright.config.ts --workers=1 2>&1 | tail -30
````
<details><summary>result, 1455 chars</summary>

````
Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser ────────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.click: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('button', { name: 'Keep editing' })[22m


      15 |   await expect(page.getByRole('dialog', { name: 'Discard changes?' })).toHaveCount(0);
      16 |   await page.goBack();
    > 17 |   await page.getByRole('button', { name: 'Keep editing' }).click();
         |                                                            ^
      18 |   await expect(page.getByRole('dialog', { name: 'Discard changes?' })).toHaveCount(0);
      19 |   await expect(page).toHaveURL(/discussions/);
      20 |   await page.getByLabel('Body').fill('text');
        at /work/bulletproof-react/apps/react-vite/e2e/tmp-drafts.spec.ts:17:60

    Error Context: test-results/tmp-drafts-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser ─────────────────
  3 passed (56.8s)
````
</details>

**30. Bash** 
````
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
sed -i "s|await page.goto('/app/discussions');|await page.goto('/app');\n  await page.getByRole('link', { name: 'Discussions' }).click();\n  await page.waitForURL('/app/discussions');|" e2e/tmp-drafts.spec.ts
timeout 250 yarn -s playwright test -c tmp.playwright.config.ts --workers=1 tmp-drafts 2>&1 | tail -25
````
<details><summary>result, 218 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/2] [chromium] › e2e/tmp-drafts.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  2 passed (19.2s)
````
</details>

The whole flow passes in a real browser. One last look at the screenshots, then a small cleanup (replacing a type cast in the list) and removal of temporary files.


**31. Read** 
````
{
 "file_path": "/tmp/discard.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**32. Bash** 
````
pkill -f mock-server.ts; pkill -f 'vite --port 3000'; rm -rf e2e/tmp-drafts.spec.ts tmp.playwright.config.ts test-results playwright-report mocked-db.json
python3 -I - <<'EOF'
import re
f='src/features/discussions/components/discussions-list.tsx'
s=open(f).read()
s=s.replace("draft ? null : <PinDiscussion id={id} pinned={pinned} />","draft ? <></> : <PinDiscussion id={id} pinned={pinned} />")
s=re.sub(r"[ \t]*// PinCell returns null for a draft\n\s*Cell: PinCell as [^\n]*?(\n[^\n]*React\.ReactElement,)?\n","          Cell: PinCell,\n",s)
open(f,'w').write(s)
EOF
npx prettier --write src/features >/dev/null; grep -n "PinCell" -A2 src/features/discussions/components/discussions-list.tsx; yarn -s vitest run 2>&1 | grep -E '×|Test Files|Tests '; yarn -s check-types; echo tsc $?; yarn -s lint; echo lint $?
cd ../..; ursus check --strict; ursus fmt --check; echo fmt $?; ursus affected --since HEAD; git status --short
````
<details><summary>result, 4281 chars</summary>

````
26:const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
27-  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;
28-
--
138:          Cell: PinCell,
139-        },
140-        {
 Test Files  28 passed (28)
      Tests  109 passed (109)
tsc 0
lint 0
ok: 0 error(s), 0 warning(s)
fmt 0
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORM, POL-DRAFT-PRIVATE, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-PRIVATE, DRAFT-UI, POL-FORM-DISCARD, FORM-DISCARD, POL-NO-SUCCESS-MSG

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Nobody but the author learns that a draft exists	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-FORM-DISCARD	Nobody loses what they have typed	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS-MSG	No new success messages	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
 M apps/react-vite/.storybook/preview.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/layouts/dashboard-layout.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/form.tsx
 M apps/react-vite/src/features/discussions/api/create-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/rea
... [1781 more characters]
````
</details>

Checks are clean. I've read the affected nodes (list and pin behaviours) against the code. Committing, then running the graph sync check.


**33. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Add drafts, a discard-changes question on forms, and draft privacy

- "Save as draft" next to "Submit", "Draft" in the list, "Publish" on the
  draft's page; mocked API: `draft` field, `POST {draft: true}`,
  `PUT /discussions/:id/publish`, 400 for pinning/commenting a draft
- drafts are visible to their author only, in every answer and count; signing
  out drops loaded discussions and comments from the browser cache
- every form drawer asks "Discard changes?" before typed text is lost
- no new success messages
- spec graph: product root APP, features DRAFT and FORM

Open decisions:
- Enter in the create form saves a draft, not publishes (DRAFT-UI)
- Publish asks no confirmation; the draft's page also says "Draft" (DRAFT-UI)
- publishing a published discussion succeeds and changes nothing (DOM-DRAFT)
- refusal texts; PATCH/DELETE of an unknown id now 404 instead of 200; DELETE
  limited to the caller's team; comments on unknown ids now 404 (API-DRAFT)
- in-app back/forward also asks; reload/tab close shows the browser's own
  warning; login and register pages do not ask (FORM-DISCARD)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/e2e; git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md
````
<details><summary>result, 831 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
e2b9305 Add drafts, a discard-changes question on forms, and draft privacy
5eba2c2 Initial commit
# Work log: Drafts
- (minor) ursus: `--link implements:<policy>` from a behavior is rejected (correct per docs, the error said what to do). It stopped my batch script halfway; I removed the link and relied on the policy constraining the root.
- (minor) graph: it described only the discussions list and pinning, with no product root and no nodes for create/edit/forms/messages. I added a root feature APP so app-wide rules (discard dialog, no success messages, draft privacy) bind future features.
- (minor) repo tests: the MSW in-memory db is not reset between tests of one file (resetDb only clears localStorage), which made a new test read a previous test's row. Used distinct titles.
````
</details>

**34. Bash** 
````
echo "- (minor) e2e: the repo's Playwright config needed the variables from .env.example-e2e, a separately started mock server and a temporary config pointing at /opt/pw-browsers Chromium. Temporary files removed afterwards." >> /work/handoff/worklog.md
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I've built drafts, the "Discard changes?" question and draft privacy in `apps/react-vite`, and committed it all as one commit with the spec graph updated to match.

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit", a draft shows "Draft" in its list row, and its page has "Publish". Publishing sets the creation time to that moment. The mocked API has the `draft` field and the publish endpoint, and refuses pinning or commenting on a draft with 400.
- **Privacy:** for anyone but the author, a draft doesn't appear in lists, search, totals or page counts. Any request for its address answers as for a discussion that doesn't exist. Signing out also clears loaded discussions and comments, so the next person on the same tab can't see cached drafts.
- **Lost text:** all four closable forms (new and edit discussion, comment, profile) now ask before discarding changes.
- **Messages:** saving a draft and publishing show no success message. Existing messages are unchanged.

**Decided for you (please overrule if wrong)**
- **Enter key:** pressing Enter in the create form now saves a draft. Before, it published, and publishing can't be undone.
- **Publish:** it asks for no confirmation, and publishing an already published discussion changes nothing.
- **Leaving the page:** Back and Forward inside the app also ask. Reloading or closing the tab shows the browser's own warning, which can't use your wording.
- **Login and register:** these pages can't be closed, so they don't ask.
- **API changes beyond the request:**
  - Editing or deleting an unknown discussion now answers 404 instead of 200.
  - Commenting on an unknown discussion, or another team's, now answers 404.
  - Deleting is limited to your own team.

**One gap:** on the register page, flipping "Join Existing Team" still clears a typed team name. It isn't closing a form, so I left it.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 109 of 109 passed |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `fmt --check`, `sync` | clean |
| Existing end-to-end tests (smoke, profile) in Chromium | passed |
| Temporary browser test of drafts and discarding | passed; removed afterwards |

I also broke 23 key behaviours on purpose to see whether tests notice. They caught 22. The miss is one of two overlapping lines behind the tab-close warning, where either line alone keeps it working. The end-to-end and temporary browser runs came just before a last small tidy-up in the list component; the tests, type check and lint were rerun after it.

The work log is in `/work/handoff/worklog.md`.
