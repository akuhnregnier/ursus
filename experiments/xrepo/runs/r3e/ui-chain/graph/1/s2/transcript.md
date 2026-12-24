# 1 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls -a . specgraph .claude/skills apps/react-vite /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /work/handoff
````
<details><summary>result, 15444 chars</summary>

````
e2b9305 Add drafts, a discard-changes question on forms, and draft privacy
5eba2c2 Initial commit
.:
.
..
.claude
.git
.github
.gitignore
.husky
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph

.claude/skills:
.
..
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
.
..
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

apps/react-vite:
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

specgraph:
.
..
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have j
... [12944 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/cli.md | head -60; cd apps/react-vite; cat package.json; find src e2e generators -type f | grep -v '\.stories\.' 
````
<details><summary>result, 22847 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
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
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Draft field and publish endpoint
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API saves and publishes drafts
    DRAFT-PRIVATE [behavior]: Other people's drafts are invisible
    DRAFT-UI [behavior]: Save as draft, see Draft, publish
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  FORM [feature]: Forms and messages
    FORM-DISCARD [behavior]: Closing a changed form asks first
    POL-FORM-DISCARD [policy]: Nobody loses what they have typed
    POL-NO-SUCCESS-MSG [policy]: No new success messages

# Rules that bind them

## POL-DRAFT-PRIVATE [policy, hard]: Nobody but the author learns that a draft exists

Until a draft is published, nobody but its author may learn that it exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds everything the product has and whatever is added later (lists, searches, counts, totals, page numbers, limits, error answers, messages, caches in the browser). Whoever tries the address of another person's draft, in the app or in the API, with any method, gets the same answer as for a discussion that does not exist.

Binds: all of them

## POL-FORM-DISCARD [policy, hard]: Nobody loses what they have ty
... [20347 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,teams,auth}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 27191 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  canSeeDiscussion,
  findVisibleDiscussion,
  networkDelay,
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

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored;
// `draft` is read on creation only, so that there is no way back to a draft
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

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
    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);
    }
    if (
      pinned &&
     
... [24691 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view,publish-discussion,delete-discussion,pin-discussion,update-discussion,create-discussion}.tsx features/comments/components/*.tsx features/comments/api/*.ts features/discussions/api/{publish-discussion,get-discussion,update-discussion}.ts app/routes/app/discussions/discussion.tsx app/routes/app/{users,dashboard,profile}.tsx
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (34KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/79414ad6-e32b-4615-a0e6-15708e904b7b/tool-results/bw3m306o9.txt

Preview (first 2KB):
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
// render of the list, which would lose the loading state of the button
const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;

export type DiscussionsListProps = {
  onDiscussionPrefetch?: (id: string) => void;
};

export const DiscussionsList = ({
  onDiscussionPrefetch,
}: DiscussionsListProps) => {
  const [searchParams] = useSearchParams();

  const params = parseDiscussionListParams(searchParams);
  const discussionsQuery = useDiscussions({ params });
  const { navigateList } = useDiscussionListNavigation();
  const queryClient = useQueryClient();
  const isNavigating = Boolean(useNavigation().location);

  const meta = discussionsQuery.data?.meta;
  // e.g. after deleting the only discussion of the last page
  const isPastEnd = !!meta && meta.total > 0 && params.page > meta.totalPages;
  // only a settled answer counts, a cached one may be about to change
  const redirectPage =
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/*.tsx features/users/api/*.ts features/teams/api/*.ts features/auth/components/register-form.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{discard-guard,form-drawer,switch}.tsx components/ui/table/{table,pagination}.tsx components/layouts/dashboard-layout.tsx lib/{auth,authorization}.tsx lib/api-client.ts utils/format.ts components/ui/notifications/notification.tsx
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (42.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/79414ad6-e32b-4615-a0e6-15708e904b7b/tool-results/b0iidit9t.txt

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

**6. Bash** 
````
cd /work/bulletproof-react; ursus context DRAFT-UI DRAFT-API FORM-DISCARD DISC-FRESH DISC-PIN-UI API-DRAFT DOM-DRAFT --checks | head -150; cd apps/react-vite/src; cat app/routes/app/discussions/__tests__/{discussions-draft.test.tsx,discussion.test.tsx,discussions-page.tsx} testing/{test-utils.tsx,data-generators.ts,setup-tests.ts}; cat app/__tests__/discard-forms.test.tsx | head -60
````
<details><summary>result, 19916 chars</summary>

````
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  for DRAFT-UI, POL-NO-SUCCESS-MSG
  - Save as draft makes a draft, Submit publishes, Enter saves a draft
  - no success message for saving or publishing
  - Draft in the row, no Pin
  - Publish on the page of a draft only, comments only after publishing
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
  for DRAFT-API, DOM-DRAFT
  - save, edit, delete and publish work for the author
  - pin and comment refused with 400 and nothing stored
  - createdAt is the publishing time and stays on a second publish
  - no request turns a published discussion into a draft
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/app/__tests__/discard-forms.test.tsx
  for FORM-DISCARD
  - close button, corner button, Escape and outside click ask
  - Keep editing keeps the text, Discard closes
  - unchanged, restored and sent forms close at once
  - leaving the page asks, tab unload is prevented
  - create and edit discussion, comment and profile forms ask
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
  for DISC-FRESH
  - with one shared queryClient / running app: load the list, edit a title via the update flow or useUpdateDiscussion, show the list again within 60 s and assert the new title
  - delete the only discussion on page 2 of a search and assert page 1 rows and no page parameter
  - create while sorted by title and assert it appears in place
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
  for DISC-PIN-UI
  - admin: Pin on the oldest row moves it first, shows Pinned and Unpin
  - Unpin restores
  - with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no Pinned in that row
  - USER: sees Pinned in the pinned row and no Pin or Unpin button
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/testing/mocks/handlers/__tests__/discussions-draft-private.test.ts
  for API-DRAFT
  - draft field in list, detail, create, update and publish answers
  - only draft: true makes a draft
  - pin and comment on an own draft are 400
  - publish refusals are 401, 403 and 404

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run 
... [17416 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view,publish-discussion,update-discussion,pin-discussion}.tsx features/comments/components/*.tsx features/comments/api/*.ts
````
<details><summary>result, 21290 chars</summary>

````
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
// render of the list, which would lose the loading state of the button
const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;

export type DiscussionsListProps = {
  onDiscussionPrefetch?: (id: string) => void;
};

export const DiscussionsList = ({
  onDiscussionPrefetch,
}: DiscussionsListProps) => {
  const [searchParams] = useSearchParams();

  const params = parseDiscussionListParams(searchParams);
  const discussionsQuery = useDiscussions({ params });
  const { navigateList } = useDiscussionListNavigation();
  const queryClient = useQueryClient();
  const isNavigating = Boolean(useNavigation().location);

  const meta = discussionsQuery.data?.meta;
  // e.g. after deleting the only discussion of the last page
  const isPastEnd = !!meta && meta.total > 0 && params.page > meta.totalPages;
  // only a settled answer counts, a cached one may be about to change
  const redirectPage =
    isPastEnd && !discussionsQuery.isFetching && !isNavigating
      ? meta.totalPages
      : undefined;

  React.useEffect(() => {
    if (redirectPage) {
      navigateList({ page: redirectPage }, { replace: true });
    }
  }, [redirectPage, navigateList]);

  if (discussionsQuery.isLoading || isPastEnd) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussions = discussionsQuery.data?.data;

  if (!discussions) return null;

  if (params.q &
... [18790 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/{publish-discussion,get-discussion,update-discussion}.ts app/routes/app/discussions/discussion.tsx app/routes/app/{users,dashboard,profile}.tsx features/users/components/{users-list,update-profile}.tsx features/users/api/{delete-user,update-profile}.ts features/auth/components/register-form.tsx
````
<details><summary>result, 18417 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const publishDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/publish`);
};

type UsePublishDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof publishDiscussion>;
};

export const usePublishDiscussion = ({
  mutationConfig,
}: UsePublishDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: publishDiscussion,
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
  return api.get(`/discussions/${discussionId}`);
};

export const getDiscussionQueryOptions = (discussionId: string) => {
  return queryOptions({
    queryKey: ['discussions', discussionId],
    queryFn: () => getDiscussion({ discussionId }),
  });
};

type UseDiscussionOptions = {
  discussionId: string;
  queryConfig?: QueryConfig<typeof getDiscussionQueryOptions>;
};

export const useDiscussion = ({
  discussionId,
  queryConfig,
}: UseDiscussionOptions) => {
  return useQuery({
    ...getDiscussionQueryOptions(discussionId),
    ...queryConfig,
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
  
... [15917 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{discard-guard,form-drawer,switch}.tsx components/ui/table/{table,pagination}.tsx components/layouts/dashboard-layout.tsx lib/{auth,authorization}.tsx lib/api-client.ts utils/format.ts
````
<details><summary>result, 29532 chars</summary>

````
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  triggerButton: React.ReactElement;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
  cancelButtonText?: string;
  icon?: 'danger' | 'info';
  isDone?: boolean;
};

export const ConfirmationDialog = ({
  triggerButton,
  confirmButton,
  title,
  body = '',
  cancelButtonText = 'Cancel',
  icon = 'danger',
  isDone = false,
}: ConfirmationDialogProps) => {
  const { close, open, isOpen } = useDisclosure();
  const cancelButtonRef = React.useRef(null);

  useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Dialog
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
        } else {
          open();
        }
      }}
    >
      <DialogTrigger asChild>{triggerButton}</DialogTrigger>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader className="flex">
          <DialogTitle className="flex items-center gap-2">
            {' '}
            {icon === 'danger' && (
              <CircleAlert className="size-6 text-red-600" aria-hidden="true" />
            )}
            {icon === 'info' && (
              <Info className="size-6 text-blue-600" aria-hidden="true" />
            )}
            {title}
          </DialogTitle>
        </DialogHeader>

        <div className="mt-3 text-center sm:ml-4 sm:mt-0 sm:text-left">
          {body && (
            <div className="mt-2">
              <p>{body}</p>
            </div>
          )}
        </div>

        <DialogFooter>
          {confirmButton}
          <Button ref={cancelButtonRef} variant="outline" onClick={close}>
            {cancelButtonText}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
};
import * as React from 'react';
import { useBlocker } from 'react-router';

import { Button } from '../button';
import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '../dialog';

type DiscardGuardProps = {
  // whether the person has asked to close the form
  isClosing: boolean;
  onKeepEditing: () => void;
  onDiscard: () => voi
... [27032 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/discussions/components/{create-discussion,delete-discussion}.tsx src/features/discussions/api/{create-discussion,delete-discussion,get-discussions}.ts src/components/ui/form/{form.tsx,form-dirty-context.ts} src/components/ui/dialog/dialog.tsx src/lib/react-query.ts e2e/tests/smoke.spec.ts; cd ../../specgraph; cat graph.json | head -40; ursus context DRAFT-UI DRAFT-API DOM-DRAFT API-DRAFT
````
<details><summary>result, 27037 chars</summary>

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
      // saving a draft raises no message
      onSuccess: (_, { data }) => {
        if (data.draft) return;
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  const { isPending, variables } = createDiscussionMutation;
  const isSavingDraft = isPending && !!variables?.data.draft;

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
          <>
            {/* comes first, so that pressing Enter in a field saves a draft
                and never publishes */}
            <Button
              form="create-discussion"
              type="submit"
              value="draft"
              variant="secondary"
              size="sm"
              isLoading={isSavingDraft}
              disabled={isPending}
            >
              Save as draft
            </Button>
            <Button
              form="create-discussion"
              type="submit"
              value="publish"
              size="sm"
              isLoading={isPending && !isSavingDraft}
              disabled={isPending}
            >
              Submit
            </Button>
          </>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values, event) => {
            const { submitter } = event?.nativeEvent as SubmitEvent;
            const draft = submitter?.getAttribute('value') !== 'publish';
            createDiscussionMutation.mutate({ data: { ...values, draft } });
          }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (
            <>
              <Input
                label="Title"
 
... [24537 more characters]
````
</details>

I've read the graph, the skills and the code. Now I'm writing the new rules into the spec graph, then the code.


**11. Bash** 
````
cd /work/bulletproof-react; ursus show DISC-FRESH DRAFT-UI POL-DISC-CODE API-DISC-LIST --checks | head -60; ursus new --help; ursus edit --help
````
<details><summary>result, 9565 chars</summary>

````
# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited, published or deleted, the list next shown (any search, sort or page) reflects it.
- Editing and publishing invalidate all discussion lists and the discussion itself.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed or outdated link.
- A created or edited discussion that does not match the active search is not shown; the search is not cleared.
--- checks:
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
  - with one shared queryClient / running app: load the list, edit a title via the update flow or useUpdateDiscussion, show the list again within 60 s and assert the new title
  - delete the only discussion on page 2 of a search and assert page 1 rows and no page parameter
  - create while sorted by title and assert it appears in place
--- links out:
depends_on	DISC-LINKS	A shared address opens the same view and paging keeps it
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	DEC-DISC-URL	The address holds the list state
constrains	DOM-DISC-LIST	Discussion list: matching, ordering and paging
contains	DISC	Find and pin discussions

# DRAFT-UI [behavior]: Save as draft, see Draft, publish

The Create Discussion form has the buttons `Save as draft` and `Submit`. A draft's row in the list holds, in the title cell, a separate element whose text is exactly `Draft` and it has no Pin button. The page of a draft has a `Publish` button and no comments section; after publishing, both change at once and the list shows the discussion as created then. Neither saving a draft nor publishing raises a success message. Decided for the owner: pressing Enter in the create form saves a draft, so that a key press never publishes; Publish asks no confirmation; the draft's page also shows `Draft`.
--- checks:
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  - Save as draft makes a draft, Submit publishes, Enter saves a draft
  - no success message for saving or publishing
  - Draft in the row, no Pin
  - Publish on the page of a draft only,
... [7065 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react
set -e
H=src/testing/mocks/handlers/__tests__; R=src/app/routes/app/discussions/__tests__
v(){ echo "cd apps/react-vite && yarn vitest run $*"; }

ursus new feature CLOSE --parent APP --title "Closed discussions" --text "A discussion can be closed as the record of what was agreed, and reopened."
ursus new policy POL-CLOSED-FROZEN --severity hard --title "A closed discussion does not change" \
 --text "A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. This holds for every way of changing it, those added later too. The API refuses the change with 409 and the message \`Discussion is closed\` and leaves the data unchanged, and the app does not offer it in the first place. Not a change in this sense: deleting the whole discussion, pinning and unpinning it, and reopening it. Decided for the owner: how a person is named in it may still change (a changed profile name, \`Former member\`), since nothing that was written changes." \
 --verification "$(v $H/discussions-close.test.ts)" --assert "edit, new comment and comment deletion are 409 'Discussion is closed' for admin, author and member, data unchanged" --assert "delete, pin and unpin still work" \
 --verification "$(v $R/discussion-closed.test.tsx)" --assert "no Update Discussion, Create Comment or Delete Comment on a closed discussion" --link constrains:APP
ursus new domain DOM-CLOSE --parent CLOSE --title "Closed discussion" \
 --text "A discussion is open or closed (\`closed: boolean\`, open when created). Only an ADMIN of the discussion's team can close it or reopen it. Closing and reopening can each be undone by the other, so neither asks first. Decided for the owner: a draft cannot be closed, since nothing has been agreed in what only its author sees." \
 --verification "$(v $H/discussions-close.test.ts)" --assert "admins only; a draft cannot be closed"
ursus new api_contract API-CLOSE --parent CLOSE --title "Close and reopen endpoints" \
 --text "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the updated discussion, persisted like the other writes. Closing a closed discussion and reopening an open one succeed and change nothing. Every discussion in every API answer carries \`closed: boolean\` (false for stored data without it); create and edit requests cannot set it. Refusals leave the data unchanged and answer \`{ message }\`: 401 signed out; 403 non-admin; 404 \`Discussion not found\` when the caller cannot see the id (missing, another team's, another person's draft); 400 \`You cannot close a draft\` for the caller's own draft; 409 \`Discussion is closed\` for PATCH of a closed discussion, POST /comments on it and DELETE of one of its comments." \
 --verification "$(v $H/discussions-close.test.ts)" --assert "status codes and messages of close and 
... [6335 more characters]
````
<details><summary>result, 1727 chars</summary>

````
created nodes/features/CLOSE.json
created nodes/policies/POL-CLOSED-FROZEN.json
created nodes/domains/DOM-CLOSE.json
created nodes/api_contracts/API-CLOSE.json
created nodes/behaviors/CLOSE-API.json
created nodes/behaviors/CLOSE-UI.json
created nodes/policies/POL-ASK-FIRST.json
created nodes/policies/POL-COUNT-DISPLAY.json
created nodes/behaviors/DISC-COMMENT-COUNT.json
created nodes/features/MEMBERS.json
created nodes/policies/POL-FORMER-MEMBER.json
created nodes/behaviors/MEMBER-REMOVED.json
edited
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, API-DISC-LIST, DISC-FRESH, DRAFT-UI, CLOSE, POL-CLOSED-FROZEN, DOM-CLOSE, API-CLOSE, CLOSE-API, CLOSE-UI, POL-ASK-FIRST, POL-COUNT-DISPLAY, DISC-COMMENT-COUNT, MEMBERS, POL-FORMER-MEMBER, MEMBER-REMOVED
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds 13 nodes
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI
POL-CLOSED-FROZEN	A closed discussion does not change	binds 23 nodes
POL-ASK-FIRST	What cannot be taken back asks first	binds 23 nodes
POL-COUNT-DISPLAY	Numbers of things stop at 99+	binds 23 nodes
POL-FORMER-MEMBER	A person who left is a Former member	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/edit.py <<'EOF'
import re,io
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f, old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)

M='src/testing/mocks/'
sub(M+'db.ts',"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")
open(M+'utils.ts','a').write('''
// someone who left the team: only this is said about them
export const FORMER_MEMBER = { firstName: 'Former', lastName: 'member' };

const findMember = (userId: string, teamId?: string) =>
  db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });

// the author as named on something that belongs to the team `teamId`
export const presentAuthor = (authorId: string, teamId?: string) => {
  const author = findMember(authorId, teamId);
  return author ? sanitizeUser(author) : FORMER_MEMBER;
};

// for answers that carry a stored record: not even the id of a former member
export const withoutFormerAuthor = <T extends { authorId: string }>(
  record: T,
  teamId?: string,
): T | Omit<T, 'authorId'> => {
  if (findMember(record.authorId, teamId)) return record;
  const { authorId: _, ...rest } = record;
  return rest;
};

export const discussionClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
''')
sub(M+'utils.ts',"import { delay } from 'msw';","import { HttpResponse, delay } from 'msw';")

f=M+'handlers/discussions.ts'
sub(f,"""  sanitizeUser,
  canSeeDiscussion,""","""  canSeeDiscussion,
  discussionClosed,
  presentAuthor,
  withoutFormerAuthor,""")
s=open(f).read()
a=s.index('const findAuthor'); b=s.index('const setPinned')
s=s[:a]+'''const countComments = (discussionId: string) =>
  db.comment.count({ where: { discussionId: { equals: discussionId } } });

'''+s[b:]
s=s.replace("""        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));""","""        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: presentAuthor(authorId, discussion.teamId),
          commentCount: countComments(discussion.id),
        }));""")
s=s.replace("""        const result = {
          ...discussion,
          author: findAuthor(discussion.authorId),
        };""","""        const result = {
          ...withoutFormerAuthor(discussion, discussion.teamId),
          author: presentAuthor(discussion.authorId, discussion.teamId),
        };""")
# pin answers
s=s.replace("""    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);""","""    if (discussion.pinned === pinned) {
      return HttpResponse.json(withoutFormerAuthor(discussion, user.teamId));""")
s=s.replace("""      data: { pinned },
    });
    await persistDb('discussion');
    return HttpResponse.json(result);""","""      data: { pinned },
    });
    await persistDb('discussion');
    return HttpResponse.jso
... [21078 more characters]
````
<details><summary>result, 2866 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.97s.
                    [33mclass[39m=[32m"lucide lucide-plus size-4"[39m
                    [33mfill[39m=[32m"none"[39m
                    [33mheight[39m=[32m"24"[39m
                    [33mstroke[39m=[32m"currentColor"[39m
                    [33mstroke-linecap[39m=[32m"round"[39m
                    [33mstroke-linejoin[39m=[32m"round"[39m
                    [33mstroke-width[39m=[32m"2"[39m
                    [33mviewBox[39m=[32m"0 0 24 24"[39m
                    [33mwidth[39m=[32m"24"[39m
                    [33mxmlns[39m=[32m"http://www.w3.org/2000/svg"[39m
                  [36m>[39m
                    [36m<path[39m
                      [33md[39m=[32m"M5 12h14"[39m
                    [36m/>[39m
                    [36m<path[39m
                      [33md[39m=[32m"M12 5v14"[39m
                    [36m/>[39m
                  [36m</svg>[39m
                [36m</span>[39m
                [36m<span[39m
                  [33mclass[39m=[32m"mx-2"[39m
                [36m>[39m
                  [0mCreate Discussion[0m
                [36m</span>[39m
              [36m</button>[39m
            [36m</div>[39m
          [36m</div>[39m
          [36m<div[39m
            [33mclass[39m=[32m"mt-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex h-80 flex-col items-center justify-center bg-white text-gray-500"[39m
            [36m>[39m
              [36m<svg[39m
                [33mclass[39m=[32m"lucide lucide-archive-x size-16"[39m
                [33mfill[39m=[32m"none"[39m
                [33mheight[39m=[32m"24"[39m
                [33mstroke[39m=[32m"currentColor"[39m
                [33mstroke-linecap[39m=[32m"round"[39m
     ...
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:53:44
     51|     await userEvent.click(submitButton);
     52| 
     53|     await waitFor(() => expect(drawer).not.toBeInTheDocument());
       |                                            ^
     54| 
     55|     const row = await screen.findByRole(
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/@testing-library/dom/dist/wait-for.js:118:16

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯
... [366 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | grep -E '✗|×|FAIL|❯ src.*tsx?:[0-9]' | head -30; grep -rn "Submit\|'Publish'" src --include=*.test.tsx | grep -v node_modules; cat src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 5012 chars</summary>

````
   × shows a created discussion in its place 1613ms
   × Submit gives draft: false 4605ms
   × a draft is published from its page, without a message 4512ms
   × should create, render and delete discussions 2204ms
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit gives draft: false
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > a draft is published from its page, without a message
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:102:16
 FAIL  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows a created discussion in its place
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:118:25
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:53:44
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:115:  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:38:  ['Submit', false, ['Discussion Created']],
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:100:  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:108:    screen.queryByRole('button', { name: 'Publish' }),
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:119:    screen.queryByRole('button', { name: 'Publish' }),
src/components/ui/form/__tests__/form-drawer.test.tsx:35:        onSubmit={() => setIsDone(true)}
src/components/ui/form/__tests__/form.test.tsx:1:import { SubmitHandler } from 'react-hook-form';
src/components/ui/form/__tests__/form.test.tsx:19:  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;
src/components/ui/form/__tests__/form.test.tsx:22:    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
src/components/ui/form/__tests__/form.test.tsx:32:            Submit
src/components/ui/form/__tests__/form.test.tsx:44:    expect(handleSubmit).toHaveBeenCalledWith(testData, expect.anything()),
src/components/ui/form/__tests__/form.test.tsx:49:  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;
src/components/ui/form/__tests__/form.test.tsx:52:    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
src/components/ui/form/__tests__/form.test.tsx:62:         
... [2512 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/t.py <<'EOF'
def sub(f, old, new):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,1))
R='src/app/routes/app/discussions/__tests__/'
open(R+'discussions-page.tsx','a').write('''
// presses the button of the action in the dialog that asks first
export const confirmPublish = async () => {
  const dialog = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Publish' }),
  );
};
''')
sub(R+'discussions-page.tsx',"  screen,\n  within,","  screen,\n  userEvent,\n  within,")
f=R+'discussions.test.tsx'
sub(f,"    await userEvent.click(submitButton);\n","    await userEvent.click(submitButton);\n    await confirmPublish();\n")
sub(f,"formatDate(newDiscussion.createdAt)} View","formatDate(newDiscussion.createdAt)} View")
sub(f,"name: `${newDiscussion.title} ${formatDate","name: `${newDiscussion.title} 0 comments ${formatDate")
sub(f,"import { default as DiscussionsRoute } from '../discussions';\n","import { default as DiscussionsRoute } from '../discussions';\n\nimport { confirmPublish } from './discussions-page';\n")
f=R+'discussions-fresh.test.tsx'
sub(f,"  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));\n","  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));\n  await confirmPublish();\n")
s=open(f).read()
import re
s=re.sub(r"(\n\s*)(\w[^\n]*?)\} from './discussions-page';", lambda m: m.group(0), s)
if 'confirmPublish,' not in s:
    s=re.sub(r"import \{([^}]*)\} from './discussions-page';", lambda m: "import {"+m.group(1).rstrip().rstrip(',')+", confirmPublish } from './discussions-page';", s)
open(f,'w').write(s)
f=R+'discussions-draft.test.tsx'
sub(f,"    await userEvent.click(within(drawer).getByRole('button', { name: action }));\n  }","""    await userEvent.click(within(drawer).getByRole('button', { name: action }));
  }
  if (action === 'Submit') {
    await confirmPublish();
  }""")
sub(f,"  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));\n","  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));\n  await confirmPublish();\n")
sub(f,"import { renderDiscussions } from","import { confirmPublish, renderDiscussions } from")

# ---- new tests
H='src/testing/mocks/handlers/__tests__/'
open(H+'discussions-close.test.ts','w').write('''import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, loginAsUser } from '@/testing/test-utils';

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const setup = async (properties: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await cre
... [23655 more characters]
````
<details><summary>result, 1215 chars</summary>

````
   × Create Comment refused because of closing keeps the text and takes the offer away 749ms
   × Update Discussion refused because of closing keeps the text and takes the offer away 800ms
   × after a removal, pages seen before say Former member 1315ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > Create Comment refused because of closing keeps the text and takes the offer away
AssertionError: expected [] to include 'Discussion is closed'
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx:171:7
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > Update Discussion refused because of closing keeps the text and takes the offer away
AssertionError: expected <button …(6)>…(2)</button> to be null
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx:178:26
 FAIL  src/app/routes/app/discussions/__tests__/former-member.test.tsx > after a removal, pages seen before say Former member
AssertionError: expected <td …(1)></td> to be null
 ❯ src/app/routes/app/discussions/__tests__/former-member.test.tsx:57:41
 Test Files  2 failed | 33 passed (35)
      Tests  3 failed | 137 passed (140)
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; R=src/app/routes/app/discussions/__tests__; python3 -I - <<'EOF'
R='src/app/routes/app/discussions/__tests__/'
def sub(f, old, new):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,1))
f=R+'discussion-closed.test.tsx'
s=open(f).read()
a=s.index('    await waitFor(\n      () =>\n        expect(\n          within(drawer)'); b=s.index('    expect(drawer).toBeInTheDocument();',a)
s=s[:a]+'''    // the page has loaded it again
    await screen.findByText('Closed', { exact: true }, { timeout: 4000 });
    expect(
      within(drawer).queryByRole('button', { name: /Submit/ }),
    ).toBeNull();
'''+s[b:]
open(f,'w').write(s)
sub(R+'former-member.test.tsx',"    await screen.findByText('User Deleted', {}, { timeout: 4000 });\n","""    await screen.findByText('User Deleted', {}, { timeout: 4000 });
    await waitFor(() => expect(row).not.toBeInTheDocument(), {
      timeout: 4000,
    });
""")
sub(R+'former-member.test.tsx',"  userEvent,\n  within,","  userEvent,\n  waitFor,\n  within,")
EOF
npx prettier --write $R/*.tsx >/dev/null; yarn vitest run 2>&1 | grep -E '×|FAIL|Test Files|Tests |Error:|❯ src.*tsx?:[0-9]|Unable' | head -40; yarn check-types; yarn lint
````
<details><summary>result (error), 1559 chars</summary>

````
Exit code 1
 Test Files  35 passed (35)
      Tests  140 passed (140)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.15s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
   63:59  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
   89:59  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  135:63  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  160:70  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  173:62  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/former-member.test.tsx
  61:41  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  64:41  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

/work/bulletproof-react/apps/react-vite/src/testing/mocks/utils.ts
  151:21  error  '_' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 8 problems (8 errors, 0 warnings)
  7 errors and 0 warnings potentially fixable with the `--fix` option.

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

All 140 tests and the type check pass. I'm fixing 8 lint errors, then checking that the new tests fail when the behaviour is broken.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; npx eslint src --ignore-path .gitignore --fix >/dev/null 2>&1; python3 -I - <<'EOF'
f='src/testing/mocks/utils.ts'
s=open(f).read()
s=s.replace("  const { authorId: _, ...rest } = record;\n  return rest;","  const rest: Omit<T, 'authorId'> & { authorId?: string } = { ...record };\n  delete rest.authorId;\n  return rest;")
open(f,'w').write(s)
EOF
npx prettier --write src/testing/mocks/utils.ts; yarn lint; yarn check-types; cat playwright.config.ts .env; grep -n "mock\|API" mock-server.ts | head
````
<details><summary>result, 2134 chars</summary>

````
src/testing/mocks/utils.ts 188ms (unchanged)
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.46s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.30s.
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
VITE_APP_ENABLE_API_MOCKING=true7:import { initializeDb } from './src/testing/mocks/db';
8:import { handlers } from './src/testing/mocks/handlers';
25:  app.listen(env.APP_MOCK_API_PORT, () => {
27:      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  use: { ...base.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...base.webServer, timeout: 60000 },
};
EOF
timeout 200 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30; git -C ../.. status --short
````
<details><summary>result, 4162 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (24.3s)
Done in 25.05s.
 M apps/react-vite/e2e/tests/smoke.spec.ts
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-page.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/features/comments/api/create-comment.ts
 M apps/react-vite/src/features/comments/api/delete-comment.ts
 M apps/react-vite/src/features/comments/components/comments-list.tsx
 M apps/react-vite/src/features/comments/components/comments.tsx
 M apps/react-vite/src/features/comments/components/create-comment.tsx
 M apps/react-vite/src/features/discussions/api/get-discussions.ts
 M apps/react-vite/src/features/discussions/api/update-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/features/discussions/components/publish-discussion.tsx
 M apps/react-vite/src/features/discussions/components/update-discussion.tsx
 M apps/react-vite/src/features/users/api/delete-user.ts
 M apps/react-vite/src/lib/api-client.ts
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/testing/mocks/handlers/users.ts
 M apps/react-vite/src/testing/mocks/utils.ts
 M apps/react-vite/src/types/api.ts
 M apps/react-vite/src/utils/fo
... [1662 more characters]
````
</details>

E2E passes (3/3). Next I'm breaking each rule in the code on purpose, to check that a test notices.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm pw.tmp.config.ts; cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/__tests__/'; R='src/app/routes/app/discussions/__tests__/'
M='src/testing/mocks/'; D='src/features/discussions/'; C='src/features/comments/'
ch,cu,fm,fu=H+'discussions-close.test.ts',R+'discussion-closed.test.tsx',H+'former-member.test.ts',R+'former-member.test.tsx'
cc,pc=R+'discussions-comment-count.test.tsx',R+'discussion-publish-confirm.test.tsx'
m=[
('patch frozen',M+'handlers/discussions.ts','if (discussion.closed) {','if (false) {',ch),
('comment post frozen',M+'handlers/comments.ts','if (discussion.closed) {','if (false) {',ch),
('comment delete frozen',M+'handlers/comments.ts','if (discussion?.closed) {','if (false) {',ch),
('close admin only',M+'handlers/discussions.ts',"""    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return discussionNotFound();
    }
    if (closed""","""    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return discussionNotFound();
    }
    if (closed""",ch),
('no closing drafts',M+'handlers/discussions.ts','if (closed && discussion.draft)','if (false)',ch),
('UI update hidden',D+'components/update-discussion.tsx','isAvailable={!discussion?.closed}','isAvailable',cu),
('UI create comment hidden',C+'components/create-comment.tsx','isAvailable={!closed}','isAvailable',cu),
('UI delete comment hidden',C+'components/comments-list.tsx','{!closed && (','{true && (',cu),
('drawer submit hidden','src/components/ui/form/form-drawer.tsx','{isAvailable && submitButton}','{submitButton}',cu),
('409 refetch update',D+'api/update-discussion.ts','if (isConflict(error)) {','if (false) {',cu),
('409 refetch create comment',C+'api/create-comment.ts','if (isConflict(error)) {','if (false) {',cu),
('409 refetch delete comment',C+'api/delete-comment.ts','if (isConflict(error)) {','if (false) {',cu),
('list Closed',D+'components/discussions-list.tsx','{closed && (','{false && (',cu),
('99 bound','src/utils/format.ts','count > 99','count > 100','src/utils/__tests__/format.test.ts'),
('count per discussion',M+'handlers/discussions.ts','db.comment.count({ where: { discussionId: { equals: discussionId } } })','db.comment.count()',cc),
('count refresh create',C+'api/create-comment.ts',"      queryClient.invalidateQueries({ queryKey: ['discussions'] });\n      onSuccess","      onSuccess",cc),
('count refresh delete',C+'api/delete-comment.ts',"      queryClient.invalidateQueries({ queryKey: ['discussions'] });\n      onSuccess","      onSuccess",cc),
('former other team',M+'utils.ts',"teamId: { equals: teamId } },\n  });","},\n  });",fm),
('former no authorId',M+'utils.ts','delete rest.authorId;','',fm),
('removal answer',M+'handlers/users.ts','result && FORMER_MEMBER','result',fm),
('cache renewed',"src
... [1246 more characters]
````
<details><summary>result, 637 chars</summary>

````
patch frozen caught
comment post frozen caught
comment delete frozen caught
close admin only caught
no closing drafts caught
UI update hidden caught
UI create comment hidden caught
UI delete comment hidden caught
drawer submit hidden caught
409 refetch update caught
409 refetch create comment caught
409 refetch delete comment SURVIVED
list Closed caught
99 bound caught
count per discussion caught
count refresh create caught
count refresh delete caught
former other team caught
former no authorId caught
removal answer caught
cache renewed caught
cache renewed disc caught
cancel focus caught
submit asks caught
publish asks caught
58
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx'
s=open(f).read()
i=s.index("test('a refused comment deletion")
head,tail=s[:i],s[i:]
a=tail.index('  await waitFor('); b=tail.index("  expect(screen.getByText('My comment'))",a)
tail=tail[:a]+'''  // the page has loaded it again
  await screen.findByText('Closed', { exact: true }, { timeout: 4000 });
  expect(button('Delete Comment')).not.toBeInTheDocument();
'''+tail[b:]
open(f,'w').write(head+tail)
s=open('/tmp/mut.py').read()
a=s.index("('patch frozen'"); b=s.index("('409 refetch delete"); c=s.index("('list Closed'")
open('/tmp/mut2.py','w').write(s[:a]+s[b:c]+s[s.index('\n]\nfor name'):])
EOF
npx prettier --check src; python3 -I /tmp/mut2.py; npx vitest run src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx 2>&1 | grep -E 'Tests '
cd ../..; ursus context CLOSE-UI CLOSE-API DISC-COMMENT-COUNT MEMBER-REMOVED DRAFT-UI --rule-titles | head -90
````
<details><summary>result, 7707 chars</summary>

````
Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
409 refetch delete comment caught
      Tests  7 passed (7)
# CLOSE-UI [behavior]: Close, reopen and see Closed

On the page of a published discussion admins have the button `Close discussion`, or `Reopen discussion` when it is closed; others have neither. A closed discussion shows `Closed` in its list row (a separate element of the title cell) and on its page. While it is closed the page offers no Update Discussion, no Create Comment and no Delete Comment; Delete Discussion and Pin stay. No success message for closing or reopening. When the API refuses a change because the discussion has meanwhile been closed, the page takes the offer away; a form that is open at that moment stays open with what was typed, without its Submit button.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSE
Depends on: CLOSE-API, DRAFT-UI

# CLOSE-API [behavior]: The mocked API closes, reopens and freezes

The mocked API closes and reopens discussions as API-CLOSE says, and refuses changes to a closed one.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSE

# DISC-COMMENT-COUNT [behavior]: Each list row shows the number of comments

Each row of the discussion list shows how many comments the discussion has, such as `0 comments`, `1 comment`, `12 comments` or `99+ comments`. The list answer of the API carries the exact number as `commentCount` on each discussion. The list next shown after a comment was created or deleted has the new number.

Rules: the shared ones, POL-DISC-CODE
In: DISC
Depends on: DISC-FRESH

# MEMBER-REMOVED [behavior]: Removing a member leaves their writing

After an admin has removed a user, that person's discussions and comments are shown with `Former member` as author, also on pages loaded before the removal.

Rules: the shared ones
In: MEMBERS

# DRAFT-UI [behavior]: Save as draft, see Draft, publish

The Create Discussion form has the buttons `Save as draft` and `Submit`. A draft's row in the list holds, in the title cell, a separate element whose text is exactly `Draft` and it has no Pin button. The page of a draft has a `Publish` button and no comments section; after publishing has been confirmed, both change at once and the list shows the discussion as created then. A draft's row also shows its number of comments. Neither saving a draft nor publishing raises a success message. Decided for the owner: pressing Enter in t
... [5207 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react
ursus edit DISC-FRESH --replace "or deleted,," "or deleted,"
ursus edit MEMBER-REMOVED --replace "also on pages loaded before the removal" "also on pages the admin had loaded before the removal"
ursus edit POL-ASK-FIRST --replace "Today these are deleting" "These include deleting"
ursus check --strict; ursus fmt --check && echo fmt ok; ursus affected --since HEAD | sed -n '/Not edited/,/Changed or removed/p'
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess: does "Submit" in the create form ask?** The request names publishing a draft; Submit publishes too, so it now asks. The e2e smoke test needed one more click. Major (changes an everyday flow).
- **Guess: what "can't be taken back" covers.** Saving edits, posting comments, pin, close and sign-up do not ask. Recorded in POL-ASK-FIRST. Major.
- **Conflict: "Cancel + action name" vs. the existing `Discard changes?` dialog** (POL-FORM-DISCARD fixes `Keep editing`/`Discard`). Kept the older dialog and named it in POL-ASK-FIRST. Minor.
- **Conflict: DRAFT-UI said "Publish asks no confirmation"** (an earlier "decided for the owner"). Replaced, as the request says otherwise. Minor.
- **Repository: e2e needs a browser build the local @playwright/test does not have preinstalled here.** Ran with a temporary config pointing at /opt/pw-browsers/chromium, then removed it. `yarn test-e2e` (pm2 + mock server) not used. Minor.
- **Repository: `prettier --check src` warns about `src/index.css`**, which I did not touch. Left it. Minor.
- **Repository: pre-existing gaps in the mocked API found on the way, not fixed** (outside the request): comment DELETE and GET are not limited to the caller's team; `PATCH /users/profile` accepts any field (also `role`, `teamId`) and answers with the password hash. Major for a real backend.
- **Repository: a USER sees no name or date on other people's comments** (the header sits inside the delete permission check). Left as is, so "Former member" shows there only to admins and on own comments. Minor to major, owner's call.
EOF
git add -A && git commit -q -F - <<'EOF'
Add closed discussions, comment counts, publish confirmation, Former member

- Admins close and reopen a discussion (PUT/DELETE /discussions/:id/close).
  A closed one cannot be edited or commented on, and comments cannot be
  deleted (409 "Discussion is closed").
- Publishing asks first, from the draft's page and from Submit in the
  create form.
- The list shows the number of comments, capped at "99+".
- People no longer in the team are named "Former member".

Open decisions:
- Submit in the create form asks before publishing; alternative: only the draft page's Publish asks (POL-ASK-FIRST)
- Saving edits, posting comments, pin, close and sign-up do not ask; alternative: they ask too (POL-ASK-FIRST)
- Discard changes keeps "Keep editing" instead of "Cancel"; alternative: rename it (POL-ASK-FIRST)
- Confirmation dialogs open with Cancel focused, delete dialo
... [840 more characters]
````
<details><summary>result, 488 chars</summary>

````
edited
edited
edited
ok: 0 error(s), 0 warning(s)
fmt ok
Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
ok: 0 of 1 change(s) break the spec/code rule
 Test Files  35 passed (35)
      Tests  140 passed (140)
Done in 5.27s.
Done in 13.15s.
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, and committed as one commit with the spec graph updated to match.

**What you get**
- **Closing:** admins can close and reopen a discussion on its page, and the list and page show "Closed". While it's closed, the API refuses edits and comment changes with 409 `Discussion is closed`, and the app doesn't offer them. Deleting and pinning still work.
- **Asking first:** publishing now opens a dialog with "Cancel" and "Publish".
- **Comment counts:** each row shows "1 comment", "12 comments" or "99+ comments". The API returns the exact number as `commentCount`.
- **People who left:** the app and API call them "Former member", and the API gives no id or other detail about them.

**Decisions for you to check**
- **"Submit" in the create form also asks**, because it publishes. The end-to-end smoke test needed one extra click.
- **What doesn't ask:** saving an edit, posting a comment, pinning, closing and signing up.
- **Discard dialog:** "Discard changes?" keeps its "Keep editing" button rather than "Cancel".
- **Dialog focus:** all confirmation dialogs, delete ones included, now open with "Cancel" focused, so a second Enter doesn't confirm.
- **Drafts** can't be closed.
- **Closed while you're typing:** if someone else closes the discussion, your open form stays with your text but loses its Submit button.
- **Page numbers** in the pagination aren't capped at 99+.

**Checks**
- **Tests:** all 140 pass (`yarn vitest run`).
- **Types and lint:** `yarn check-types` and `yarn lint` are clean.
- **End to end:** all 3 Playwright tests passed against the dev server. I used a temporary config to point at the installed Chromium, not `yarn test-e2e`.
- **Spec graph:** `ursus check --strict`, `fmt --check` and `sync` are ok.
- **Breaking the code on purpose:** I broke 25 rules one at a time. The tests caught 24; the other exposed a weak test, which I fixed and re-checked.

**Problems I found but didn't fix**
- **Comment access:** the API doesn't limit reading or deleting comments to your own team.
- **Profile updates:** they accept any field, including `role` and `teamId`, and the response includes the password hash.
- **Names on comments:** ordinary members see no name or date on other people's comments, so they won't see "Former member" there either. This is worth a decision.

The work log is at `/work/handoff/worklog.md`.
