# 1 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16200 chars</summary>

````
4fd4c82 Add discussion drafts and ask before discarding typed text
f125420 Initial commit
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

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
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
    - You have 
... [13700 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cd apps/react-vite; git ls-files src server e2e __mocks__ 2>/dev/null | grep -v '/ui/.*stories'; cat package.json | head -40
````
<details><summary>result, 17556 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  DISC [feature]: Find and pin discussions
    API-DISC-DRAFT [api_contract]: Draft and publish in the API
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-DRAFT-UI [behavior]: Save as draft, see it marked, publish it
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-DRAFT [domain]: Draft discussion
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  POL-APP-DISCARD [policy]: Nobody loses what they have typed
  POL-APP-MESSAGES [policy]: No new messages for success
  POL-DISC-DRAFT-PRIVATE [policy]: A draft is known to its author only

# Rules that bind them

## POL-APP-DISCARD [policy, hard]: Nobody loses what they have typed

From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog "Discard changes?" with the buttons "Discard" and "Keep editing". This goes for every form in the app that can be closed, those added later too. A form without changes closes at once, and so does one that was sent.
Constraints:
- Every way of closing counts: the Close button, the X, Escape, a click beside the form and going back in the browser. Keep editing (also Escape or closing the dialog) leaves the form and its text as they are; Discard closes it and the text is gone.
- Reloading or closing the browser tab with a changed form makes the browser ask; its own dialog is used there, as a page cannot show ours.
- A form counts as sent once the server has accepted it: while the answer is pending or after a refus
... [15056 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat types/api.ts testing/mocks/db.ts testing/mocks/utils.ts testing/mocks/handlers/{comments,discussions,users,auth,teams}.ts
````
<details><summary>result, 27070 chars</summary>

````
// let's imagine this file is autogenerated from the backend
// ideally, we want to keep these api related types in sync
// with the backend instead of manually writing them out

export type BaseEntity = {
  id: string;
  createdAt: number;
};

export type Entity<T> = {
  [K in keyof T]: T[K];
} & BaseEntity;

export type Meta = {
  page: number;
  total: number;
  totalPages: number;
};

export type User = Entity<{
  firstName: string;
  lastName: string;
  email: string;
  role: 'ADMIN' | 'USER';
  teamId: string;
  bio: string;
}>;

export type AuthResponse = {
  jwt: string;
  user: User;
};

export type Team = Entity<{
  name: string;
  description: string;
}>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: User;
  pinned: boolean;
  draft: boolean;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: User;
}>;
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
    createdAt: Date.now,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    createdAt: Date.now,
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
    JSON.parse(window.localStorage.getItem('msw-db') || '{}')
... [24570 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view,update-discussion,publish-discussion,delete-discussion,pin-discussion}.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{users,dashboard,profile}.tsx
````
<details><summary>result, 20449 chars</summary>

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
... [17949 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/*.ts features/comments/components/*.tsx features/users/components/*.tsx features/users/api/*.ts features/discussions/api/{get-discussion,get-discussions,publish-discussion,update-discussion}.ts
````
<details><summary>result, 21806 chars</summary>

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
... [19306 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/*.tsx components/ui/form/{form-drawer,discard-changes,form,switch}.tsx components/layouts/dashboard-layout.tsx components/ui/table/{table,pagination}.tsx utils/format.ts lib/{authorization,auth,api-client}.tsx lib/api-client.ts 2>/dev/null; cat testing/{test-utils.tsx,data-generators.ts,setup-tests.ts}; cat app/routes/app/discussions/__tests__/{discussion.test.tsx,discussions-page.tsx,discussions-draft.test.tsx}
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (50.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/51b374fe-097a-4fa8-9ab7-d3fe251c726e/tool-results/b6za8pktl.txt

Preview (start and end):
import { Meta, StoryObj } from '@storybook/react';

import { Button } from '@/components/ui/button';

import { ConfirmationDialog } from './confirmation-dialog';

const meta: Meta<typeof ConfirmationDialog> = {
  component: ConfirmationDialog,
};

export default meta;

type Story = StoryObj<typeof ConfirmationDialog>;

export const Danger: Story = {
  args: {
    icon: 'danger',
    title: 'Confirmation',
    body: 'Hello World',
[… 48.7KB omitted …]
    url: `/app/discussions/${id}`,
  });
  const publish = await screen.findByRole('button', { name: 'Publish' });
  expect(screen.queryByText('Comments:')).not.toBeInTheDocument();
  expect(
    screen.queryByRole('button', { name: /create comment/i }),
  ).not.toBeInTheDocument();

  await userEvent.click(publish);

  expect(await screen.findByText('Comments:')).toBeInTheDocument();
  expect(publish).not.toBeInTheDocument();
  expect(all()).toMatchObject([{ draft: false }]);
  expect(screen.queryByRole('alert')).not.toBeInTheDocument();
});

test('signing out drops the cached discussions', async () => {
  let queryClient!: ReturnType<typeof useQueryClient>;
  const Page = () => {
    queryClient = useQueryClient();
    const discussions = useDiscussions({
      params: { q: '', sort: 'newest', page: 1 },
    });
    return <p>{discussions.data?.data.length} loaded</p>;
  };
  const cached = () =>
    queryClient.getQueriesData({ queryKey: ['discussions'] });
  await renderApp(
    <DashboardLayout>
      <Page />
    </DashboardLayout>,
    { routes: [{ path: '/auth/login', element: <p>Login page</p> }] },
  );
  await screen.findByText('0 loaded');
  expect(cached()).toHaveLength(1);

  await userEvent.click(
    screen.getByRole('button', { name: /open user menu/i }),
  );
  await userEvent.click(screen.getByRole('menuitem', { name: /sign out/i }));

  await screen.findByText('Login page');
  expect(cached()).toHaveLength(0);
});
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form-drawer,discard-changes}.tsx components/ui/table/{table,pagination}.tsx utils/format.ts lib/authorization.tsx lib/api-client.ts
````
<details><summary>result, 19277 chars</summary>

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

import { DirtyFormContext, DiscardDialog, LeaveGuard } from './discard-changes';

type FormDrawerProps = {
... [16777 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx components/ui/form/switch.tsx testing/{test-utils.tsx,data-generators.ts,setup-tests.ts}; cat app/routes/app/discussions/__tests__/{discussion.test.tsx,discussions-page.tsx,discussions-pin.test.tsx}; head -80 testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
<details><summary>result, 25532 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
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
  const queryClient = useQueryClient();
  const logout = useLogout({
    onSuccess: () => {
      // nothing loaded for this account may be seen by the next one
      queryClient.removeQueries({
        predicate: ({ queryKey }) => queryKey[0] !== 'authenticated-user',
      });
      navigate(paths.auth.login.getHref(location.pathname));
   
... [23032 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-DISC-DRAFT API-DISC-DRAFT DISC-DRAFT-UI DISC-API-WRITE --checks | tail -30; ursus show APP DISC API-DISC-DRAFT DOM-DISC-DRAFT DISC-DRAFT-UI; cat /opt/ursus/docs/node-types.md | head -80
````
<details><summary>result, 9745 chars</summary>

````
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  # DOM-DISC-DRAFT, API-DISC-DRAFT, POL-DISC-DRAFT-PRIVATE
  - publishing sets createdAt to the publish time and nothing turns a discussion into a draft again
  - create with and without draft:true
  - publish: 200, 401, 403, 404, repeated publish keeps createdAt
  - 400 on pinning and commenting on an own draft
  - PATCH cannot set draft
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # DISC-DRAFT-UI
  - Save as draft creates a draft, Submit and only a click on it publishes, Enter saves a draft
  - the row says Draft and has no Pin button
  - the draft page has Publish and no comments; publishing changes page and list
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts  # DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/discard-changes.test.tsx  # POL-APP-DISCARD
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t message  # POL-APP-MESSAGES
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t signing  # POL-DISC-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  # DOM-DISC-PIN
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # API-DISC-LIST, DOM-DISC-LIST
# APP [feature]: Team discussion app

The product: the app in apps/react-vite, where a team discusses, with the mocked API that stands in for its backend.
--- links out:
contains	DISC	Find and pin discussions
contains	POL-APP-DISCARD	Nobody loses what they have typed
contains	POL-APP-MESSAGES	No new messages for success
contains	POL-DISC-DRAFT-PRIVATE	A draft is known to its author only
--- linked from:
constrains	POL-APP-DISCARD	Nobody loses what they have typed
constrains	POL-APP-MESSAGES	No new messages for success
constrains	POL-DISC-DRAFT-PRIVATE	A draft is known to its author onl
... [7245 more characters]
````
</details>

**10. MarkChapter** 
````
{
 "title": "Spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react
cat apps/react-vite/src/lib/react-query.ts apps/react-vite/e2e/tests/smoke.spec.ts apps/react-vite/src/components/ui/button/button.tsx | head -150
T=src/testing/mocks/handlers/__tests__; A=src/app/routes/app/discussions/__tests__
V="cd apps/react-vite && yarn vitest run"
set -x
ursus new policy POL-APP-CLOSED --parent APP --severity hard --title "A closed discussion does not change" \
 --text "A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. The API refuses that with 409 and the message \`Discussion is closed\`, and the app does not offer it in the first place. This binds whatever is added later too. Deleting the whole discussion and pinning or unpinning it are still possible, and so is reopening it." \
 --constraint "A page that was loaded before the discussion was closed learns of it with the first refusal and stops offering; a form that is open then stays open with its text." \
 --verification "$V $T/discussions-close.test.ts" --assert "409 Discussion is closed for editing, commenting and deleting a comment, for admin, member and comment author, data unchanged" --assert "delete, pin and unpin of a closed discussion work" \
 --verification "$V $A/discussion-close.test.tsx" --assert "a closed page offers no edit, comment or comment deletion" --assert "a stale page stops offering after a refusal and keeps the typed text"
ursus new policy POL-APP-CONFIRM --parent APP --severity hard --title "What cannot be taken back asks first" \
 --text "From now on, everything in the app that cannot be taken back asks first, as deleting a discussion does: in a dialog with a \`Cancel\` button and one that has the name of the action, such as \`Publish\`. Publishing is such an action, whether it publishes a draft or a newly written discussion." \
 --constraint "Cancel changes nothing: nothing is sent, and a form keeps its text." \
 --constraint "What can be undone in the app (pin, unpin, close, reopen, saving a draft) does not ask. The question before closing a changed form keeps its own buttons (POL-APP-DISCARD)." \
 --verification "$V $A/discussion-confirm.test.tsx" --assert "publishing a draft and submitting a new discussion send nothing before Publish in the dialog" --assert "Cancel sends nothing and keeps the form text" --assert "deleting a discussion, comment and user ask with Cancel and the action name"
ursus new policy POL-APP-COUNTS --parent APP --severity hard --title "Numbers of things stop at 99+" \
 --text "Every number of things that the app shows, now or later, is exact up to 99 and reads \`99+\` above that, followed by the noun: \`1 comment\`, \`12 comments\`, \`99+ comments\`. Nobody needs it more exactly." \
 --constraint "The singular is used for exactly 1, so none reads 0 comments. The API keeps exact numbers. Page numbers and limits named in messages are not numbers of things sh
... [5198 more characters]
````
<details><summary>result, 17492 chars</summary>

````
import { UseMutationOptions, DefaultOptions } from '@tanstack/react-query';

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

export type QueryConfig<T extends (...args: any[]) => any> = Omit<
  ReturnType<T>,
  'queryKey' | 'queryFn'
>;

export type MutationConfig<
  MutationFnType extends (...args: any) => Promise<any>,
> = UseMutationOptions<
  ApiFnReturnType<MutationFnType>,
  Error,
  Parameters<MutationFnType>[0]
>;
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
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`$
... [14992 more characters]
````
</details>

I'm partway through: I've read the code and written the spec graph nodes for all four items. Now I'm implementing, starting with the mocked API.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/create-discussion.tsx features/discussions/api/create-discussion.ts
cat > /tmp/be.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f, old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)

f='testing/mocks/db.ts'
sub(f,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

f='testing/mocks/utils.ts'
sub(f,"import { delay } from 'msw';","import { HttpResponse, delay } from 'msw';")
open(f,'a').write('''
export const discussionClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });

const findMember = (userId: string, teamId?: string) =>
  db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });

// all that is ever said about a person who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

export const findAuthor = (authorId: string, teamId?: string) => {
  const member = findMember(authorId, teamId);
  return member ? sanitizeUser(member) : formerMember();
};

// for answers with a stored discussion or comment: the id of a former member
// is left out
export const hideFormerAuthorId = <T extends { authorId: string }>(
  entry: T,
  teamId?: string,
): T | Omit<T, 'authorId'> => {
  if (findMember(entry.authorId, teamId)) return entry;
  const { authorId: _, ...rest } = entry;
  return rest;
};
''')

f='testing/mocks/handlers/discussions.ts'
sub(f,"""  sanitizeUser,
  networkDelay,
""","""  networkDelay,
  discussionClosed,
  findAuthor,
  hideFormerAuthorId,
""")
s=open(f).read()
a=s.index("const findAuthor = ("); b=s.index("const setPinned")
s=s[:a]+'''const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
  closed: boolean,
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
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(hideFormerAuthorId(discussion, user.teamId));
    }
    const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { closed },
    });
    await persistDb('discussion');
    return HttpResponse.json(hideFormerAuthorId(result!, user.teamId));
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

'''+s[b:]
s=s.replac
... [18822 more characters]
````
<details><summary>result, 5992 chars</summary>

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
      onSuccess: (_, { data }) => {
        // saving a draft is silent
        if (data.draft) return;
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  const { isPending, variables } = createDiscussionMutation;
  const isSaving = isPending && Boolean(variables?.data.draft);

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
            {/* first in the form: pressing Enter saves a draft */}
            <Button
              form="create-discussion"
              type="submit"
              name="intent"
              value="draft"
              variant="secondary"
              size="sm"
              isLoading={isSaving}
              disabled={isPending}
            >
              Save as draft
            </Button>
            <Button
              form="create-discussion"
              type="submit"
              name="intent"
              value="publish"
              size="sm"
              isLoading={isPending && !isSaving}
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
            // only a click on Submit publishes, as that cannot be undone
            const draft = submitter?.getAttribute('value') !== 'publish';
            createDiscussionMutation.mutate({ data: { ...values, draft } });
          }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (

... [3492 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout src/index.css
python3 -I - <<'EOF'
f='src/features/discussions/components/create-discussion.tsx'
s=open(f).read()
a=s.index('        <Form\n'); b=s.index('        </Form>\n')+len('        </Form>\n')
s=s[:a]+'''        <CreateDiscussionForm
          onCreate={(data) => createDiscussionMutation.mutate({ data })}
        />
'''+s[b:]
s=s.replace('''export const CreateDiscussion = () => {''','''type CreateDiscussionFormProps = {
  onCreate: (data: CreateDiscussionInput & { draft: boolean }) => void;
};

// its own component: a question left open goes away together with the drawer
const CreateDiscussionForm = ({ onCreate }: CreateDiscussionFormProps) => {
  // what waits for the answer to "publish?"
  const [toPublish, setToPublish] = React.useState<CreateDiscussionInput>();

  return (
    <>
      <Form
        id="create-discussion"
        onSubmit={(values, event) => {
          const { submitter } = event?.nativeEvent as SubmitEvent;
          // only a click on Submit publishes, as that cannot be undone
          if (submitter?.getAttribute('value') === 'publish') {
            setToPublish(values);
          } else {
            onCreate({ ...values, draft: true });
          }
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
      <ConfirmationDialog
        isOpen={Boolean(toPublish)}
        onOpenChange={(isOpen) => !isOpen && setToPublish(undefined)}
        icon="info"
        title="Publish Discussion"
        body="The team will see this discussion. Publishing cannot be undone."
        confirmButton={
          <Button
            type="button"
            onClick={() => {
              setToPublish(undefined);
              if (toPublish) onCreate({ ...toPublish, draft: false });
            }}
          >
            Publish
          </Button>
        }
      />
    </>
  );
};

export const CreateDiscussion = () => {''')
s=s.replace("""import { Plus } from 'lucide-react';
""","""import { Plus } from 'lucide-react';
import * as React from 'react';
""").replace("""import { Button } from '@/components/ui/button';
""","""import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
""").replace("""import {
  createDiscussionInputSchema,""","""import {
  CreateDiscussionInput,
  createDiscussionInputSchema,""")
open(f,'w').write(s)

f='e2e/tests/smoke.spec.ts'
s=open(f).read()
old="""  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Created')"""
assert old in s
s=s
... [388 more characters]
````
<details><summary>result, 4151 chars</summary>

````
Updated 1 path from the index

/work/bulletproof-react/apps/react-vite/src/testing/mocks/utils.ts
  156:21  error  '_' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)

 ✓ src/components/ui/form/__tests__/discard-changes.test.tsx  (18 tests) 2347ms
   ✓ asks before closing with the Close button 334ms
   ✓ a late answer does not close the next form 647ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests) 5598ms
   ✓ cuts the newest-first list into pages of 10 with meta 1681ms
   ✓ searches all titles, ignoring case and surrounding spaces 1041ms
   ✓ sorts by newest, oldest and title 1032ms
   ✓ puts matching pinned discussions first, in the chosen sort 1024ms
   ✓ never returns another team's discussions 410ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (8 tests) 11599ms
   ✓ a draft does not exist for otherAdmin 3597ms
   ✓ a draft does not exist for member 3482ms
   ✓ unknown ids answer 404 to an admin 1431ms
   ✓ the author lists, reads and cannot pin or comment on the draft 830ms
   ✓ only draft: true creates a draft and editing cannot change it 1231ms
   ✓ publishing dates the discussion once 615ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (6 tests) 3976ms
   ✓ an admin pins and unpins, and GET reflects it 1068ms
   ✓ refuses a fourth pin but allows re-pinning 411ms
   ✓ unpinning or deleting a pinned discussion frees its place 1035ms
   ✓ another team's pins do not count and its discussions are 404 634ms
   ✓ a non-admin gets 403 for both methods 409ms
   ✓ a signed-out client gets 401 for both methods 417ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-search.test.tsx  (13 tests) 16592ms
   ✓ requests the whole word once, after a pause, and shows the matches 2102ms
   ✓ drops the page and replaces the history entry 841ms
   ✓ a whitespace-only term gives no q and the term is trimmed 1320ms
   ✓ keeps both a pending search and a sort change (route loader: false) 1036ms
   ✓ keeps both a pending search and a sort change (route loader: true) 999ms
   ✓ a sort change does not undo a search that is still loading 1076ms
   ✓ a search during a loading sort change keeps both and the history 1678ms
   ✓ keeps a trailing space typed while the results load 1505ms
   ✓ does not navigate back after leaving within the pause (0 ms loader) 984ms
   ✓ does not navigate back after leaving within the pause (700 ms loader) 1731ms
   ✓ 
... [1651 more characters]
````
</details>

Lint found one unused variable. The three test failures are the expected ones: publishing now asks first, so those tests need the extra click.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='src/testing/mocks/utils.ts'
s=open(f).read()
a=s.index("  const { authorId: _, ...rest } = entry;"); b=s.index("  return rest;\n",a)+len("  return rest;\n")
s=s[:a]+"  return omit<T>(entry, ['authorId']);\n"+s[b:]
s=s.replace("): T | Omit<T, 'authorId'> => {","): T => {")
open(f,'w').write(s)
EOF
grep -n -B3 -A22 "Submit publishes\|Publish on the page" src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; grep -n -B25 -A10 "shows a created discussion" src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx | grep -n -i submit; grep -rn "submit\|publish" -i src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 1366 chars</summary>

````
66-  expect(all()).toMatchObject([{ draft: true }]);
67-});
68-
69:test('Submit publishes', async () => {
70-  await renderApp(<DiscussionsRoute />);
71-  const drawer = await fillForm();
72-
73-  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
74-
75-  expect(await screen.findByText('Discussion Created')).toBeInTheDocument();
76-  expect(all()).toMatchObject([{ draft: false }]);
77-});
78-
79:test('Publish on the page shows comments and no success message', async () => {
80-  const user = await createUser({ role: 'ADMIN' });
81-  const { id } = await createDiscussion({
82-    teamId: user.teamId,
83-    authorId: user.id,
84-  });
85-  db.discussion.update({
86-    where: { id: { equals: id } },
87-    data: { draft: true },
88-  });
89-  await renderApp(<DiscussionRoute />, {
90-    user,
91-    path: '/app/discussions/:discussionId',
92-    url: `/app/discussions/${id}`,
93-  });
94-  const publish = await screen.findByRole('button', { name: 'Publish' });
95-  expect(screen.queryByText('Comments:')).not.toBeInTheDocument();
96-  expect(
97-    screen.queryByRole('button', { name: /create comment/i }),
98-  ).not.toBeInTheDocument();
99-
100-  await userEvent.click(publish);
101-
47:    const submitButton = within(drawer).getByRole('button', {
48:      name: /submit/i,
51:    await userEvent.click(submitButton);
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__; sed -n 30,70p discussions.test.tsx; grep -n -A30 "shows a created" discussions-fresh.test.tsx
````
<details><summary>result, 1919 chars</summary>

````
    expect(await screen.findByText(/no entries/i)).toBeInTheDocument();

    await userEvent.click(
      screen.getByRole('button', { name: /create discussion/i }),
    );

    const drawer = await screen.findByRole('dialog', {
      name: /create discussion/i,
    });

    const titleField = within(drawer).getByText(/title/i);
    const bodyField = within(drawer).getByText(/body/i);

    await userEvent.type(titleField, newDiscussion.title);
    await userEvent.type(bodyField, newDiscussion.body);

    const submitButton = within(drawer).getByRole('button', {
      name: /submit/i,
    });

    await userEvent.click(submitButton);

    await waitFor(() => expect(drawer).not.toBeInTheDocument());

    const row = await screen.findByRole(
      'row',
      {
        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,
      },
      { timeout: 5000 },
    );

    expect(
      within(row).getByRole('cell', {
        name: newDiscussion.title,
      }),
    ).toBeInTheDocument();

    await userEvent.click(
      within(row).getByRole('button', {
101:test('shows a created discussion in its place', async () => {
102-  await renderDiscussions({
103-    titles: ['Cherry', 'Apple'],
104-    url: '/app/discussions?sort=title',
105-    withLoader: true,
106-  });
107-  await waitFor(() => expect(rowTitles()).toEqual(['Apple', 'Cherry']));
108-
109-  await userEvent.click(
110-    screen.getByRole('button', { name: 'Create Discussion' }),
111-  );
112-  const drawer = await screen.findByRole('dialog');
113-  await userEvent.type(within(drawer).getByLabelText('Title'), 'Banana');
114-  await userEvent.type(within(drawer).getByLabelText('Body'), 'body');
115-  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
116-
117-  await waitFor(() =>
118-    expect(rowTitles()).toEqual(['Apple', 'Banana', 'Cherry']),
119-  );
120-});
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
d='src/app/routes/app/discussions/__tests__/'
pub="  await userEvent.click(await screen.findByRole('button', { name: 'Publish' }));\n"
def sub(f,old,new):
    s=open(d+f).read(); assert old in s,(f,old); open(d+f,'w').write(s.replace(old,new,1))
sub('discussions.test.tsx',"    await userEvent.click(submitButton);\n\n    await waitFor","    await userEvent.click(submitButton);\n  "+pub+"\n    await waitFor")
sub('discussions.test.tsx',"${newDiscussion.title} ${formatDate","${newDiscussion.title} 0 comments ${formatDate")
sub('discussions-draft.test.tsx',"{ name: 'Submit' }));\n\n  expect(await screen.findByText('Discussion Created')","{ name: 'Submit' }));\n"+pub+"\n  expect(await screen.findByText('Discussion Created')")
sub('discussions-draft.test.tsx',"  await userEvent.click(publish);\n","""  await userEvent.click(publish);
  const question = await screen.findByRole('dialog', {
    name: /publish discussion/i,
  });
  await userEvent.click(
    within(question).getByRole('button', { name: 'Publish' }),
  );
""")
sub('discussions-fresh.test.tsx',"{ name: 'Submit' }));\n","{ name: 'Submit' }));\n"+pub)
EOF
mkdir -p src/utils/__tests__
cat > src/utils/__tests__/format.test.ts <<'EOF'
import { formatCount } from '../format';

test('counts are exact up to 99 and read 99+ above', () => {
  expect(
    [0, 1, 2, 99, 100, 1234].map((count) => formatCount(count, 'comment')),
  ).toEqual([
    '0 comments',
    '1 comment',
    '2 comments',
    '99 comments',
    '99+ comments',
    '99+ comments',
  ]);
});
EOF
H=src/testing/mocks/handlers/__tests__
cat > $H/call.ts <<'EOF'
import { env } from '@/config/env';

export const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};
EOF
cat > $H/discussions-close.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { call } from './call';

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    title: 'Agreed',
    teamId: admin.teamId,
    authorId: admin.id,
  });
  const comment = db.comment.create({
    body: 'yes',
    discussionId: id,
    authorId: member.id,
  });
  await loginAsUser(admin);
  return { admin, member, outsider, id, commentId: comment.id };
};

const close = (id: string) => call('PUT', `/discussions/${id}
... [20814 more characters]
````
<details><summary>result, 4724 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
  119:9  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by
  136:9  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by

✖ 2 problems (2 errors, 0 warnings)
  2 errors and 0 warnings potentially fixable with the `--fix` option.

   × a refused comment keeps its text and the page stops offering 1263ms
   × publishing a draft asks first 514ms
   × who may not close 1069ms
   × a removed person is only ever a Former member 3173ms
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > who may not close
AssertionError: expected 5 to be 1 // Object.is equality
- Expected
+ Received
 FAIL  src/testing/mocks/handlers/__tests__/former-member.test.ts > a removed person is only ever a Former member
AssertionError: expected '[{"status":200,"body":{"firstName":"F…' not to contain 'Evgeniy.Sunday11'
Expected: "Evgeniy.Sunday11"
Received: "[{"status":200,"body":{"firstName":"Former","lastName":"member"}},{"id":"e905715b-1d2c-4610-97d0-4938dd841c77","title":"De-engineered dynamic frame","body":"Vel et molestiae quis ea modi quas tempore dolorum fuga. Aut dolore numquam et. Amet sit quibusdam ea blanditiis consectetur velit.","teamId":"e4963e64-8fde-4b07-a745-1f8ebc4c2c7f","pinned":false,"draft":false,"closed":false,"createdAt":1798179399925,"author":{"firstName":"Former","lastName":"member"},"commentCount":2},{"status":200,"body":{"data":{"id":"e905715b-1d2c-4610-97d0-4938dd841c77","title":"De-engineered dynamic frame","body":"Vel et molestiae quis ea modi quas tempore dolorum fuga. Aut dolore numquam et. Amet sit quibusdam ea blanditiis consectetur velit.","teamId":"e4963e64-8fde-4b07-a745-1f8ebc4c2c7f","pinned":false,"draft":false,"closed":false,"createdAt":1798179399925,"author":{"firstName":"Former","lastName":"member"}}}},{"id":"b1arjb-y-BuKOB_RVL48G","body":"Evgeniy.Sunday11","discussionId":"e905715b-1d2c-4610-97d0-4938dd841c77","createdAt":1798179399926,"author":{"firstName":"Former","lastName":"member"}},{"status":200,"body":{"id":"e905715b-1d2c-4610-97d0-4938dd841c77","title":"t","body":"b","teamId":"e4963e64-8fde-4b07-a745-1f8ebc4c2c7f","pinned":false,"draft":false,"closed":false,"createdAt":1798179399925}},{"status":200,"body":{"id":"e905715b-1d2c-4610-97d0-4938dd841c77","title":"t","body":"b","teamId":"e4963e64-8fde-4b07-a745-1f8ebc4c2c7f","p
... [2224 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(f,old,new,n=1):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,n))
H='src/testing/mocks/handlers/__tests__/'; A='src/app/routes/app/discussions/__tests__/'
sub(H+'former-member.test.ts',"""  const [first, second] = [gone, admin].map((author) =>
    db.comment.create({
      body: author.firstName,""","""  const [first, second] = [gone, admin].map((author) =>
    db.comment.create({
      body: 'a comment',""")
sub(H+'discussions-close.test.ts',"expect(db.comment.count()).toBe(1);","""expect(
    db.comment.count({ where: { discussionId: { equals: id } } }),
  ).toBe(1);""")
f=A+'discussion-confirm.test.tsx'
s=open(f).read()
s=s.replace("expect(db.discussion.getAll()).toMatchObject([{ draft: true }]);","""expect(
    db.discussion.findFirst({ where: { id: { equals: id } } }),
  ).toMatchObject({ draft: true });""")
open(f,'w').write(s)
f=A+'discussion-close.test.tsx'
sub(f,"await userEvent.click(within(drawer).getByRole('button', { name: 'Close' }));","""// the footer button and the X of the drawer are both named Close
  await userEvent.click(
    within(drawer).getAllByRole('button', { name: 'Close' })[0],
  );""") if "await userEvent.click(within(drawer).getByRole('button', { name: 'Close' }));" in open(f).read() else None
s=open(f).read()
import re
s,n=re.subn(r"await userEvent\.click\(\s*within\(drawer\)\.getByRole\('button', \{ name: 'Close' \}\),?\s*\);","""// the footer button and the X of the drawer are both named Close
  await userEvent.click(
    within(drawer).getAllByRole('button', { name: 'Close' })[0],
  );""",s)
s=s.replace("await waitFor(() => expect(screen.getByText('Closed')).toBeInTheDocument());","expect(await screen.findByText('Closed')).toBeInTheDocument();")
open(f,'w').write(s)
EOF
yarn -s prettier --write src >/dev/null; git checkout -q src/index.css; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E '×|FAIL|Test Files|Tests  |Error:|Expected|Received|Unhandled' | cut -c1-300 | head -30
````
<details><summary>result, 57 chars</summary>

````
 Test Files  32 passed (32)
      Tests  124 passed (124)
````
</details>

All 124 tests, the type check and lint pass. Next I'm checking that the new tests really catch breakage: I break one property at a time in the source and expect a failure.


**18. MarkChapter** 
````
{
 "title": "Verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/'; A='src/app/routes/app/discussions/__tests__/'; F='src/features/'
tc=H+'__tests__/discussions-close.test.ts'; tf=H+'__tests__/former-member.test.ts'
M=[
 ('edit409',H+'discussions.ts','if (discussion.closed) {','if (false) {',tc),
 ('comment409',H+'comments.ts','if (discussion.closed) {\n        return','if (false) {\n        return',tc),
 ('delc409',H+'comments.ts','if (discussion?.closed) {','if (false) {',tc),
 ('outsider',H+'comments.ts','discussion.teamId === user?.teamId','true',tc),
 ('admin',H+'discussions.ts',"""if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const discussion""","""if (false) {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const discussion""",tc),
 ('draftclose',H+'discussions.ts','if (closed && discussion.draft) {','if (false) {',tc),
 ('authorId',H+'../utils.ts',"return omit<T>(entry, ['authorId']);","return entry;",tf),
 ('formerAll',H+'../utils.ts','where: { id: { equals: userId }, teamId: { equals: teamId } },','where: { id: { equals: userId } },\n  ','src/testing/mocks/handlers/__tests__/former-member.test.ts'),
 ('removal',H+'users.ts','removed && formerMember()','removed',tf),
 ('nocache',F+'users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['discussions'] });","",A+'former-member.test.tsx'),
 ('nocacheC',F+'users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['comments'] });","",A+'former-member.test.tsx'),
 ('cap','src/utils/format.ts','count > 99','count > 100','src/utils/__tests__/format.test.ts '+A+'discussions-count.test.tsx'),
 ('countAll',H+'discussions.ts','where: { discussionId: { equals: discussion.id } },','',A+'discussions-count.test.tsx'),
 ('countFresh','src/app/routes/app/discussions/discussion.tsx','onCommentsChange={() =>\n                  queryClient','onCommentsChange={() =>\n                  null && queryClient',A+'discussions-count.test.tsx '+A+'discussion-close.test.tsx'),
 ('noEditHide',F+'discussions/components/discussion-view.tsx','isOffered={!discussion.closed}','isOffered',A+'discussion-close.test.tsx'),
 ('noCreateHide',F+'comments/components/comments.tsx','isOffered={!isClosed}','isOffered',A+'discussion-close.test.tsx'),
 ('noDelHide',F+'comments/components/comments-list.tsx','{!isClosed && (','{(',A+'discussion-close.test.tsx'),
 ('keepForm','src/components/ui/form/form-drawer.tsx','<Drawer\n      open={isOpen}','<Drawer\n      open={isOpen && isOffered}',A+'discussion-close.test.tsx'),
 ('editRefresh',F+'discussions/api/update-discussion.ts','onSettled: (...args) => {','onSuccess: (...args: any) => {',A+'discussion-close.test.tsx'),
 ('pubAsk',F+'discussions/components/create-discussion.tsx','setToPublish(values);','onCreate({ ...values, draft: false });',A+'discussion-confirm.test.tsx'),
 ('draftAsk',F+'discussions/componen
... [736 more characters]
````
<details><summary>result, 3124 chars</summary>

````
edit409 caught
comment409 caught
delc409 caught
outsider caught
admin caught
draftclose caught
authorId caught
formerAll SURVIVED
removal caught
nocache caught
nocacheC caught
cap caught
countAll caught
countFresh caught
noEditHide caught
noCreateHide caught
noDelHide caught
keepForm caught
editRefresh caught
pubAsk caught
draftAsk caught
badge caught
 M e2e/tests/smoke.spec.ts
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/comments/components/delete-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/api/update-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-DRAFT-UI.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-confirm.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-count.test.tsx
?? src/app/routes/app/discussions/__tests__/former-member.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/handlers/__tests__/call.ts
?? src/testing/mocks/handlers/__tests__/discussions-close.test.ts
?? src/testing/mocks/
... [624 more characters]
````
</details>

One check survived: nothing tested an author who still exists but belongs to another team. I'm adding that test, then running the Playwright smoke test.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat >> src/testing/mocks/handlers/__tests__/former-member.test.ts <<'EOF'

test('somebody who is now in another team is a Former member too', async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const moved = await createUser();
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: moved.id,
  });
  await loginAsUser(admin);

  const { body } = await call('GET', `/discussions/${id}`);

  expect(body.data.author).toEqual(former);
  expect(body.data).not.toHaveProperty('authorId');
});
EOF
sed -i "s/^M=\[/M=[x for x in [/; s/^for name,f,old,new,tests in M:/M=[m for m in M if m[0]=='formerAll']\nfor name,f,old,new,tests in M:/" /tmp/mut.py; sed -i "s/^M=\[x for x in \[/M=[/" /tmp/mut.py; python3 -I /tmp/mut.py; yarn -s vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts 2>&1 | grep 'Tests '; git status --short | grep utils.ts; cat playwright.config.ts; cat .env .env.example 2>/dev/null; cat e2e/tests/auth.setup.ts
````
<details><summary>result, 3510 chars</summary>

````
formerAll caught
      Tests  2 passed (2)
 M src/testing/mocks/utils.ts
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
  await page.getByLabel('Last Name').fill(user.las
... [1010 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > pw-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  webServer: { ...(base as any).webServer, timeout: 60000 },
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
timeout 250 yarn -s playwright test -c pw-tmp.config.ts e2e/tests/auth.setup.ts e2e/tests/smoke.spec.ts 2>&1 | tail -30
````
<details><summary>result, 431 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/2] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  2 passed (26.6s)
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm pw-tmp.config.ts; git status --short --untracked-files=all | grep -vE ' src/|specgraph|e2e/tests'; cd ../..
ursus edit CLOSE-UI --assert "closing shows no success message"
ursus edit POL-APP-FORMER --assert "an author who is now in another team is a Former member too"
ursus check --strict && ursus fmt --check; ursus affected --since HEAD | head -30
ursus context DOM-CLOSE API-CLOSE CLOSE-UI DISC-COUNT TEAM-FORMER API-DISC-LIST DISC-DRAFT-UI --rule-titles | head -90
````
<details><summary>result, 7945 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, API-DISC-LIST, DISC-DRAFT-UI, POL-APP-CLOSED, POL-APP-CONFIRM, POL-APP-COUNTS, POL-APP-FORMER, CLOSE, DOM-CLOSE, API-CLOSE, CLOSE-UI, DISC-COUNT, TEAM, TEAM-FORMER
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds 16 nodes
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# DOM-CLOSE [domain]: Closed discussion

A discussion is closed or open (`closed: boolean`, shared API field, false when created). Only an admin of its team closes or reopens it. A draft is never closed: it has no agreement to record, and closing it would block publishing. What closed means is POL-APP-CLOSED.

Rules: the shared ones
In: CLOSE
Depends on: DOM-DISC-DRAFT

# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the discussion. Every discussion in every answer has the field `closed`. Refusals answer `{ message }` and change nothing: 401 when not signed in, 403 for a non-admin, 404 `Discussion not found` for a discussion the caller may not see, 400 `You cannot close a draft` for the caller's own draft. Closing a closed and reopening an open discussion succeed and change nothing. A request that would change a closed discussion answers 409 `Discussion is closed`; deleting a comment of a closed discussion of another team answers 404.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSE

# CLOSE-UI [behavior]: Close and reopen on the page, Closed in the list

An admin closes a published discussion with the button `Close discussion` on its page and opens it again with `Reopen discussion`; in the list, a closed one has the word `Closed` in its row. Its page says `Closed` too. Page and list change w
... [5445 more characters]
````
</details>

The four new app-wide rules sit under `APP` but aren't linked to it, so they don't bind anything yet. I'm fixing that.


**23. Bash** 
````
cd /work/bulletproof-react; for p in POL-APP-CLOSED POL-APP-CONFIRM POL-APP-COUNTS POL-APP-FORMER; do ursus link $p constrains APP; done
ursus check --strict && ursus fmt --check && echo FMT; ursus context --since HEAD --titles | sed -n '/# Rules/,$p'; ursus affected --since HEAD | sed -n '/Not edited/,$p'
ursus context APP --checks 2>&1 | head -5; ursus context --since HEAD --checks | grep '^cd' | sort -u
printf '%s\n' '- ursus-author: `ursus new policy X --parent APP` only files the rule under APP; it binds nothing until `ursus link X constrains APP`. `check --strict` stayed ok, and I only noticed late from `context --rule-titles`. Wanted: a lint warning for a policy that binds nothing. Did: linked all four new rules. Minor.' >> /work/handoff/worklog.md
````
<details><summary>result, 3986 chars</summary>

````
linked
linked
linked
linked
ok: 0 error(s), 0 warning(s)
FMT
# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging (binds only API-DISC-LIST)
- POL-APP-DISCARD [policy]: Nobody loses what they have typed (binds all of them)
- POL-APP-MESSAGES [policy]: No new messages for success (binds all of them)
- POL-DISC-DRAFT-PRIVATE [policy]: A draft is known to its author only (binds all of them)
- POL-APP-CLOSED [policy]: A closed discussion does not change (binds all of them)
- POL-APP-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-APP-COUNTS [policy]: Numbers of things stop at 99+ (binds all of them)
- POL-APP-FORMER [policy]: Who left the team is a Former member (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-DISC-PIN [domain]: Pinned discussion
- API-DISC-PIN [api_contract]: Pin and unpin endpoints
- DEC-DISC-URL [decision]: The address holds the list state
Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds 16 nodes
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-APP-CLOSED	A closed discussion does not change	binds 19 nodes
POL-APP-CONFIRM	What cannot be taken back asks first	binds 19 nodes
POL-APP-COUNTS	Numbers of things stop at 99+	binds 19 nodes
POL-APP-FORMER	Who left the team is a Former member	binds 19 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

none

# Checks of the rules and contracts that bind them
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx  # POL-APP-CLOSED, CLOSE-UI
cd apps/react-vite && yarn vites
... [1486 more characters]
````
</details>

`API-DISC-LIST` now promises `commentCount`, but its own test file doesn't check it yet. I'm adding that, then doing the final run and commit.


**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/testing/mocks/handlers/__tests__/discussions-list.test.ts; sed -n 1,60p $f
````
<details><summary>result, 1789 chars</summary>

````
import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

type ListResponse = {
  data: { title: string; pinned: boolean }[];
  meta: { page: number; total: number; totalPages: number };
};

const setup = async () => {
  const user = await createUser();
  await loginAsUser(user);

  // createdAt is the age rank: a higher number is newer
  const add = (title: string, createdAt: number, extra: object = {}) =>
    createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...extra,
    });

  return { user, add };
};

const list = async (params: Record<string, string> = {}) => {
  const res = await fetch(
    `${env.API_URL}/discussions?${new URLSearchParams(params)}`,
  );
  expect(res.status).toBe(200);
  return (await res.json()) as ListResponse;
};

const titles = async (params?: Record<string, string>) =>
  (await list(params)).data.map((d) => d.title);

const numbered = (from: number, to: number) =>
  Array.from({ length: from - to + 1 }, (_, i) => `Topic ${from - i}`);

test('cuts the newest-first list into pages of 10 with meta', async () => {
  const { add } = await setup();
  for (let i = 1; i <= 12; i++) await add(`Topic ${i}`, i);

  const first = await list();
  expect(first.data.map((d) => d.title)).toEqual(numbered(12, 3));
  expect(first.data[0]).toMatchObject({ pinned: false });
  expect(first.meta).toEqual({ page: 1, total: 12, totalPages: 2 });

  expect(await titles({ page: '2' })).toEqual(numbered(2, 1));
  expect(await list({ page: '5' })).toEqual({
    data: [],
    meta: { page: 5, total: 12, totalPages: 2 },
  });
  for (const page of ['0', '-1', '1.5', 'abc', '']) {
    expect((await list({ page })).meta.page).toBe(1);
  }
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/testing/mocks/handlers/__tests__/discussions-list.test.ts
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/discussions-list.test.ts'
s=open(f).read()
s=s.replace("import { env } from '@/config/env';\n","import { env } from '@/config/env';\nimport { db } from '@/testing/mocks/db';\n")
s=s.replace("data: { title: string; pinned: boolean }[];","data: { title: string; pinned: boolean; commentCount: number }[];")
s+='''
test('gives the exact number of comments of each discussion', async () => {
  const { user, add } = await setup();
  for (const [title, createdAt, count] of [
    ['Busy', 2, 101],
    ['Quiet', 1, 0],
  ] as const) {
    const { id } = await add(title, createdAt);
    for (let i = 0; i < count; i++) {
      db.comment.create({ body: 'c', discussionId: id, authorId: user.id });
    }
  }

  const { data } = await list();

  expect(data.map((d) => [d.title, d.commentCount])).toEqual([
    ['Busy', 101],
    ['Quiet', 0],
  ]);
});
'''
open(f,'w').write(s)
EOF
yarn -s prettier --write $f >/dev/null; yarn -s check-types && yarn -s lint && yarn -s vitest run 2>&1 | grep -E '×|FAIL|Test Files|Tests  ' | head; cd ../..; ursus check --strict; git status --short | grep -v '^ M\|^??'; git add -A; git status --short | wc -l
git commit -q -F - <<'EOF'
Close discussions, confirm publishing, count comments, name former members

- Admins close and reopen a discussion (PUT/DELETE /discussions/:id/close,
  `closed` in answers). While closed, edits and adding or deleting comments
  answer 409 and are not offered.
- Publishing asks first, for a draft and for Submit on a new discussion.
- The list shows the number of comments, "99+" above 99.
- A person who left the team is "Former member" in the API and the app.

Open decisions:
- Submit on a new discussion also asks, as it publishes; alternative: only the Publish button of a draft (POL-APP-CONFIRM)
- "Discard changes?" keeps its "Keep editing" button instead of "Cancel" (POL-APP-CONFIRM, POL-APP-DISCARD)
- A draft cannot be closed, 400; alternative: allow it and block publishing (DOM-CLOSE)
- The closed discussion's page also says "Closed"; alternative: list only (CLOSE-UI)
- A form open when the discussion gets closed stays with its text; alternative: remove it (POL-APP-CLOSED)
- Deleting a comment of another team's closed discussion answers 404, not 409 (API-CLOSE)
- A discussion without comments reads "0 comments"; alternative: nothing (POL-APP-COUNTS)
- "99+" is display only, the API keeps exact numbers (POL-APP-COUNTS)
- Former members get no authorId either, and removing a user answers only the placeholder name (POL-APP-FORMER)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/e2e; git status --short; git log --stat --oneline -1 | tail -3; cat /work/handoff/worklog.md
````
<details><summary>result, 627 chars</summary>

````
 Test Files  32 passed (32)
      Tests  126 passed (126)
ok: 0 error(s), 0 warning(s)
55
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-APP-FORMER.json       |  26 ++++
 specgraph/nodes/policies/POL-DISC-CODE.json        |   6 +-
 55 files changed, 1535 insertions(+), 119 deletions(-)
- ursus-author: `ursus new policy X --parent APP` only files the rule under APP; it binds nothing until `ursus link X constrains APP`. `check --strict` stayed ok, and I only noticed late from `context --rule-titles`. Wanted: a lint warning for a policy that binds nothing. Did: linked all four new rules. Minor.
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, and committed together with the spec graph in one commit.

**What you get**
- **Closing:** admins can close and reopen a discussion on its page, and the list shows "Closed". While it's closed, edits, new comments and comment deletion aren't offered, and the API answers 409 `Discussion is closed`. Deleting and pinning still work.
- **Asking first:** publishing now asks, with "Cancel" and "Publish". Deleting a discussion, comment or user already did.
- **Comment counts:** each list row shows "1 comment", "12 comments" or "99+ comments".
- **People who left:** the API and the app say "Former member" and give nothing else about the person. The answer to removing someone used to return their whole stored record, password hash included; it now returns only the placeholder name.

**Decisions I made for you**
- **Submit on a new discussion also asks**, because it publishes straight away. I added the extra click to the Playwright smoke test.
- **"Discard changes?" keeps its "Keep editing" button** rather than "Cancel", as the earlier rule names it.
- **Drafts can't be closed**, since that would block publishing them.
- **The discussion page also says "Closed"**, so members can see why they can't comment.
- **A form that's open when someone else closes the discussion stays open with its text.** Submitting it is refused.
- **Zero reads "0 comments"**, and "99+" is display only; the API returns exact numbers.

**Checks**
- **Tests:** all 126 pass, and type check and lint are clean.
- **Smoke test:** the Playwright login setup and smoke test pass, run with a temporary config pointing at the preinstalled Chromium.
- **Breaking the code on purpose:** I broke key behaviours one at a time to see the new tests fail. One break went unnoticed (an author who now belongs to another team), so I added a test for it.
- **Spec graph:** `ursus check --strict` and `ursus sync` are ok.

**Existing problems I noticed and didn't change**
- **Names on comments:** regular members don't see the author or date on other people's comments, so they see no "Former member" there either. This is probably a bug worth fixing next.
- **Access across teams:** anyone signed in can read another team's comments if they know the discussion's ID. An admin can also delete another team's comments by ID, unless the discussion is closed.

The work log is in `/work/handoff/worklog.md`; it has one minor entry about new `ursus` rules not applying to anything until they're linked.
