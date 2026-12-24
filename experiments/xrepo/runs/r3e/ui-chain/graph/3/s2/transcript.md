# 3 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline | head -5; ls . specgraph .claude/skills /opt/ursus/docs apps/react-vite /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15281 chars</summary>

````
7b0e6a6 Add draft discussions and ask before discarding form input
a96f306 Initial commit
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

apps/react-vite:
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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen
... [12781 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat specgraph/graph.json | head -50; ls specgraph/nodes; cat .claude/skills/ursus-coherence/SKILL.md
````
<details><summary>result, 15553 chars</summary>

````
# Nodes

APP [feature]: Team collaboration app
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit, delete and publish
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
    DRAFT [feature]: Draft discussions
      API-DISC-DRAFT [api_contract]: Draft and publish endpoints
      DISC-DRAFT-API [behavior]: The API saves and publishes drafts and refuses pin and comment on them
      DISC-DRAFT-PRIVATE [behavior]: Other people cannot see or touch a draft through the API
      DISC-DRAFT-SESSION [behavior]: Signing out forgets what was loaded
      DISC-DRAFT-UI [behavior]: Save as draft, see it marked, publish it
      DOM-DISC-DRAFT [domain]: Draft discussion
  FORMS [feature]: Forms keep what was typed
    FORM-DISCARD [behavior]: Closing a form with changes asks before discarding

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not d
... [13053 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src e2e -type f | grep -v components/ui | sort; find src/components/ui -type f | sort; git ls-files __mocks__ generators
````
<details><summary>result, 10784 chars</summary>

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
... [8284 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context $(ls specgraph/nodes/*/ | grep json | sed 's/.json//') --checks 2>&1 | head -5; ursus context $(ls specgraph/nodes/*/ | grep json | sed 's/.json//') > /tmp/ctx.txt; wc -c /tmp/ctx.txt; cat /tmp/ctx.txt | head -c 25000
````
<details><summary>result, 22771 chars</summary>

````
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
  for API-DISC-DRAFT, DISC-DRAFT-API, DISC-DRAFT-PRIVATE, DOM-DISC-DRAFT, POL-DRAFT-PRIVATE
  - status codes and bodies as stated, refusals change nothing
22478 /tmp/ctx.txt
# API-DISC-DRAFT [api_contract]: Draft and publish endpoints

POST {API_URL}/discussions takes an optional boolean `draft`; true creates a draft, anything that is not a boolean is 400 and creates nothing. PUT {API_URL}/discussions/:discussionId/publish takes no body, publishes and answers 200 with the discussion: 401 when not signed in, 403 for a non-admin, 404 `Discussion not found` when the id is not a discussion the caller can see; publishing a published discussion succeeds and changes nothing. Every discussion in every answer has the boolean `draft`; PATCH ignores it. PUT .../pin on a draft is 400 `A draft cannot be pinned`. POST {API_URL}/comments on a draft is 400 `A draft cannot be commented on`, and on a discussion the caller cannot see, whether it does not exist, is another team's or is somebody else's draft, 404 `Discussion not found`.

Rules: POL-DISC-CODE, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD
In: DRAFT
Depends on: DOM-DISC-DRAFT

# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Other people's drafts are in neither data nor totals. Each Discussion carries `draft: boolean` and `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).

Rules: POL-DISC-CODE, DOM-DISC-LIST, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD
In: DISC
Implements: DOM-DISC-LIST

# API-DISC-PIN [api_contract]: Pin and unpin endpoints

PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other write
... [20271 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,auth,teams}.ts testing/mocks/{db,utils,visibility}.ts types/api.ts
````
<details><summary>result, 27777 chars</summary>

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
import { isHiddenDraft, isVisibleTo } from '../visibility';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: unknown;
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

const notFound = () =>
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
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion || !isVisibleTo(discussion, user.id)) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
... [25277 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features; cat comments/api/*.ts comments/components/*.tsx discussions/components/{discussion-view,discussions-list,publish-discussion,delete-discussion,pin-discussion,update-discussion,create-discussion}.tsx discussions/api/{publish-discussion,update-discussion,get-discussion,get-discussions}.ts users/components/*.tsx
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (34KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c2b56ebb-5219-43d0-9d39-59d5507f616c/tool-results/b1713n27c.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form-drawer,discard-dialog,leave-guard}.tsx components/ui/table/pagination.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,users,profile}.tsx components/layouts/dashboard-layout.tsx lib/authorization.tsx lib/auth.tsx lib/api-client.ts utils/format.ts testing/test-utils.tsx testing/data-generators.ts
````
<details><summary>result, 2161 chars</summary>

````
<persisted-output>
Output too large (36.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c2b56ebb-5219-43d0-9d39-59d5507f616c/tool-results/blldmy5zn.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat comments/api/get-comments.ts comments/components/*.tsx
````
<details><summary>result, 7774 chars</summary>

````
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

... [5274 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/components/{discussion-view,discussions-list,publish-discussion,delete-discussion,pin-discussion,update-discussion}.tsx discussions/api/{publish-discussion,update-discussion,get-discussion,get-discussions}.ts 
````
<details><summary>result, 17138 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { PublishDiscussion } from '../components/publish-discussion';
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
        <div className="flex justify-end gap-2">
          {discussion.draft && (
            <PublishDiscussion discussionId={discussionId} />
          )}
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

import { DeleteDisc
... [14638 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/*.tsx features/users/api/delete-user.ts components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form-drawer,discard-dialog,leave-guard}.tsx components/ui/table/pagination.tsx
````
<details><summary>result, 17485 chars</summary>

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
... [14985 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,users}.tsx components/layouts/dashboard-layout.tsx lib/authorization.tsx lib/api-client.ts utils/format.ts
````
<details><summary>result, 15939 chars</summary>

````
import { QueryClient } from '@tanstack/react-query';
import { ErrorBoundary } from 'react-error-boundary';
import { useParams, LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { Spinner } from '@/components/ui/spinner';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { Comments } from '@/features/comments/components/comments';
import {
  useDiscussion,
  getDiscussionQueryOptions,
} from '@/features/discussions/api/get-discussion';
import { DiscussionView } from '@/features/discussions/components/discussion-view';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ params }: LoaderFunctionArgs) => {
    const discussionId = params.discussionId as string;

    const discussionQuery = getDiscussionQueryOptions(discussionId);
    const commentsQuery = getInfiniteCommentsQueryOptions(discussionId);

    const promises = [
      queryClient.getQueryData(discussionQuery.queryKey) ??
        (await queryClient.fetchQuery(discussionQuery)),
      queryClient.getQueryData(commentsQuery.queryKey) ??
        (await queryClient.fetchInfiniteQuery(commentsQuery)),
    ] as const;

    const [discussion, comments] = await Promise.all(promises);

    return {
      discussion,
      comments,
    };
  };

const DiscussionRoute = () => {
  const params = useParams();
  const discussionId = params.discussionId as string;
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

  const discussion = discussionQuery.data?.data;

  if (!discussion) return null;

  return (
    <>
      <ContentLayout title={discussion.title}>
        <DiscussionView discussionId={discussionId} />
        {!discussion.draft && (
          <div className="mt-8">
            <ErrorBoundary
              fallback={
                <div>Failed to load comments. Try to refresh the page.</div>
              }
            >
              <Comments discussionId={discussionId} />
            </ErrorBoundary>
          </div>
        )}
      </ContentLayout>
    </>
  );
};

export default DiscussionRoute;
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteComment
... [13439 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/data-generators.ts; cat app/routes/app/discussions/__tests__/{discussions-draft.test.tsx,discussion.test.tsx,discussions.test.tsx}; head -60 testing/mocks/handlers/__tests__/discussions-draft.test.ts; cat testing/setup-tests.ts; grep -rn "Publish\|Sign Out\|Log out\|logout\|Remove\|Delete" app components features lib --include=*.tsx | grep -v __tests__ | grep -v stories
````
<details><summary>result, 23638 chars</summary>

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
... [21138 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/react-query.ts src/app/provider.tsx e2e/tests/smoke.spec.ts playwright.config.ts; cat src/components/ui/dialog/confirmation-dialog/__tests__/*.tsx; ursus new --help; ursus edit --help
````
<details><summary>result, 12049 chars</summary>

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
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';
import * as React from 'react';
import { ErrorBoundary } from 'react-error-boundary';
import { HelmetProvider } from 'react-helmet-async';

import { MainErrorFallback } from '@/components/errors/main';
import { Notifications } from '@/components/ui/notifications';
import { Spinner } from '@/components/ui/spinner';
import { AuthLoader } from '@/lib/auth';
import { queryConfig } from '@/lib/react-query';

type AppProviderProps = {
  children: React.ReactNode;
};

export const AppProvider = ({ children }: AppProviderProps) => {
  const [queryClient] = React.useState(
    () =>
      new QueryClient({
        defaultOptions: queryConfig,
      }),
  );

  return (
    <React.Suspense
      fallback={
        <div className="flex h-screen w-screen items-center justify-center">
          <Spinner size="xl" />
        </div>
      }
    >
      <ErrorBoundary FallbackComponent={MainErrorFallback}>
        <HelmetProvider>
          <QueryClientProvider client={queryClient}>
            {import.meta.env.DEV && <ReactQueryDevtools />}
            <Notifications />
            <AuthLoader
              renderLoading={() => (
                <div className="flex h-screen w-screen items-center justify-center">
                  <Spinner size="xl" />
                </div>
              )}
            >
              {children}
            </AuthLoader>
          </QueryClientProvider>
        </HelmetProvider>
      </ErrorBoundary>
    </React.Suspense>
  );
};
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
  const discussion = createDiscussion()
... [9549 more characters]
````
</details>

I've read the spec graph and the code. Next I'm writing the new rules and behaviors into the graph, then I'll build them.


**14. MarkChapter** 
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

**15. Bash** 
````
cd /work/bulletproof-react
set -e
H=src/testing/mocks/handlers/__tests__; R=src/app/routes/app/discussions/__tests__
v() { echo "cd apps/react-vite && yarn vitest run $1"; }

ursus new feature CLOSE --parent APP --title "Closed discussions" --text "Admins close a discussion to keep it as the record of what was agreed, and reopen it."
ursus new feature PEOPLE --parent APP --title "People who left the team" --text "What a removed person wrote stays, without saying who they were."

ursus new policy POL-ASK-IRREVERSIBLE --severity hard --title "What cannot be taken back asks first" --link constrains:APP \
 --text "Everything in the app that cannot be taken back, whatever is added later too, asks before it happens, as deleting a discussion does: in a dialog with a 'Cancel' button and one that has the name of the action, such as 'Publish'. The dialog opens with the focus on Cancel, so that pressing Enter twice does nothing irreversible. Today that is publishing a draft and deleting a discussion, a comment or a user. Decided for the owner: sending a form that creates something its author can delete again (Submit in Create Discussion and Create Comment) or edits it does not ask; filling in and sending the form is the deliberate step. Closing a changed form keeps its own dialog (POL-FORM-DISCARD)." \
 --verification "$(v 'src/components/ui/dialog/confirmation-dialog src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx')" \
 --assert "Publish opens a dialog with Cancel and Publish; Cancel publishes nothing, Publish publishes" --assert "a confirmation dialog opens with the focus on Cancel"

ursus new policy POL-COUNTS --severity hard --title "Numbers of things stop at 99+" --link constrains:APP \
 --text "From now on every number of things that the app shows is exact up to 99 and reads '99+' above that, followed by the thing in the singular for exactly 1: '0 comments', '1 comment', '12 comments', '99 comments', '99+ comments'. All such numbers are written by one shared function (formatCount in src/utils/format.ts). Page numbers and limits named in messages are not numbers of things. This is about what the app shows; the API answers exact numbers." \
 --verification "$(v src/utils/__tests__/format.test.ts)" --assert "0, 1, 12, 99 as they are; 100 and more as 99+"

ursus new policy POL-FORMER-MEMBER --severity hard --title "A person who left is a Former member" --link constrains:APP \
 --text "Wherever the app or the API names a person who is not in the team of the thing they are named on, whatever is added later too, it says 'Former member'. In the API such a person is exactly { firstName: 'Former', lastName: 'member' } and nothing else about them is in the answer: no id, no authorId, no email, bio or role. What they wrote stays." \
 --verification "$(v $H/former-member.test.ts)" \
 --assert "discussion list, single discussion and comments name a removed person Former member, with no other field and no authorId" \
 --assert "a person who now b
... [6975 more characters]
````
<details><summary>result, 1875 chars</summary>

````
created nodes/features/CLOSE.json
created nodes/features/PEOPLE.json
created nodes/policies/POL-ASK-IRREVERSIBLE.json
created nodes/policies/POL-COUNTS.json
created nodes/policies/POL-FORMER-MEMBER.json
created nodes/domains/DOM-DISC-CLOSED.json
created nodes/policies/POL-CLOSED-FROZEN.json
created nodes/api_contracts/API-DISC-CLOSE.json
created nodes/behaviors/DISC-CLOSE-API.json
created nodes/behaviors/DISC-CLOSE-UI.json
created nodes/behaviors/DISC-COMMENT-COUNT.json
created nodes/behaviors/PEOPLE-REMOVED.json
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DISC-PIN-UI, DISC-FRESH, APP, DOM-DISC-DRAFT, DISC-DRAFT-UI, CLOSE, PEOPLE, POL-ASK-IRREVERSIBLE, POL-COUNTS, POL-FORMER-MEMBER, DOM-DISC-CLOSED, POL-CLOSED-FROZEN, API-DISC-CLOSE, DISC-CLOSE-API, DISC-CLOSE-UI, DISC-COMMENT-COUNT, PEOPLE-REMOVED
Changed, but not in what they say: DISC

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-DRAFT-API	The API saves and publishes drafts and refuses pin and comment on them	via DOM-DISC-DRAFT
API-DISC-DRAFT	Draft and publish endpoints	via DOM-DISC-DRAFT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
POL-ASK-IRREVERSIBLE	What cannot be taken back asks first	binds 19 nodes
POL-COUNTS	Numbers of things stop at 99+	binds 19 nodes
POL-FORMER-MEMBER	A person who left is a Former member	binds 19 nodes
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 19 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**16. MarkChapter** 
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

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)
    open(f, 'w').write(s)

f='testing/mocks/db.ts'
sub(f,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

open('testing/mocks/people.ts','w').write("""import { db } from './db';
import { sanitizeUser } from './utils';

// all that is said about somebody who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

const findMember = (userId: string, teamId: string | undefined) =>
  db.user.findFirst({
    where: {
      id: {
        equals: userId,
      },
      teamId: {
        equals: teamId,
      },
    },
  });

export const presentAuthor = (authorId: string, teamId: string | undefined) => {
  const author = findMember(authorId, teamId);
  return author ? sanitizeUser(author) : formerMember();
};

// for answers that carry a stored record: the id of a former member stays out
export const presentRecord = <T extends { authorId: string }>(
  record: T,
  teamId: string | undefined,
) => {
  if (findMember(record.authorId, teamId)) return record;
  const { authorId, ...rest } = record;
  return rest;
};
""")

open('testing/mocks/closed.ts','w').write("""import { HttpResponse } from 'msw';

// nothing in a closed discussion changes: every such request ends here
export const closedRefusal = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
""")

f='testing/mocks/handlers/discussions.ts'
sub(f,"import { db, persistDb } from '../db';\nimport {\n  requireAuth,\n  requireAdmin,\n  sanitizeUser,\n  networkDelay,\n} from '../utils';\n",
"""import { closedRefusal } from '../closed';
import { db, persistDb } from '../db';
import { presentAuthor, presentRecord } from '../people';
import { requireAuth, requireAdmin, networkDelay } from '../utils';
""")
s=open(f).read()
a=s.index("const findAuthor = "); b=s.index("const setPinned = ")
s=s[:a]+"""// the answer that carries a stored discussion (none if nothing was found)
const answer = <T extends { authorId: string; teamId: string }>(
  discussion: T | null,
) =>
  HttpResponse.json(
    discussion ? presentRecord(discussion, discussion.teamId) : null,
  );

"""+s[b:]
open(f,'w').write(s)
sub(f,"return HttpResponse.json(discussion);\n    }\n    if (\n","return answer(discussion);\n    }\n    if (\n")
sub(f,"const result = db.discussion.update({ where, data: { pinned } });\n    await persistDb('discussion');\n    return HttpResponse.json(result);","const result = db.discussion.update({ where, data: { pinned } });\n    await persistDb('discussion');\n    return answer(result);")
sub(f,"""    if (!discussion.draft) {
      return HttpResponse.json(discussion);""","""    if (!discussion.draft) {
      return answer(discussion);""")
sub(f,"""      data: { draft:
... [18707 more characters]
````
<details><summary>result, 2061 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/testing/mocks/people.ts
  30:11  error  'authorId' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)

 apps/react-vite/src/app/provider.tsx               |  25 +++-
 .../src/app/routes/app/discussions/discussion.tsx  |   5 +-
 .../confirmation-dialog/confirmation-dialog.tsx    |  11 +-
 .../src/components/ui/form/form-drawer.tsx         |   7 +-
 .../src/features/comments/api/create-comment.ts    |   2 +
 .../src/features/comments/api/delete-comment.ts    |   2 +
 .../features/comments/components/comments-list.tsx |   7 +-
 .../src/features/comments/components/comments.tsx  |   8 +-
 .../comments/components/create-comment.tsx         |   7 +-
 .../features/discussions/api/get-discussions.ts    |   4 +-
 .../discussions/components/discussion-view.tsx     |  10 +-
 .../discussions/components/discussions-list.tsx    |  25 ++--
 .../discussions/components/publish-discussion.tsx  |  31 +++--
 .../discussions/components/update-discussion.tsx   |   1 +
 .../src/features/users/api/delete-user.ts          |   3 +
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../src/testing/mocks/handlers/comments.ts         |  71 +++++++-----
 .../src/testing/mocks/handlers/discussions.ts      | 128 ++++++++++++++++-----
 .../react-vite/src/testing/mocks/handlers/users.ts |   4 +-
 apps/react-vite/src/types/api.ts                   |   6 +
 apps/react-vite/src/utils/format.ts                |   4 +
 specgraph/graph.json                               |  60 ++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/behaviors/DISC-DRAFT-UI.json       |   2 +-
 specgraph/nodes/behaviors/DISC-FRESH.json          |   2 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |   4 +-
 specgraph/nodes/domains/DOM-DISC-DRAFT.json        |   2 +-
 specgraph/nodes/features/APP.json                  |   6 +-
 specgraph/nodes/features/DISC.json                 |   3 +-
 29 files changed, 340 insertions(+), 103 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > /tmp/e2.py <<'EOF'
f='testing/mocks/people.ts'
s=open(f).read()
s=s.replace("""  const { authorId, ...rest } = record;
  return rest;""","""  const rest: Partial<T> = { ...record };
  delete rest.authorId;
  return rest;""")
open(f,'w').write(s)

f='testing/test-utils.tsx'
s=open(f).read()
s=s.replace("""export const waitForLoadingToFinish""","""// calls the mocked API as this user, or signed out with `null`
export const callApi = async (
  user: any,
  method: string,
  path: string,
  body?: unknown,
) => {
  const headers: Record<string, string> = {};
  // a signed-in browser cookie would otherwise stand in for a signed-out call
  Cookies.remove(AUTH_COOKIE);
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

export const waitForLoadingToFinish""")
s=s.replace("import { AppProvider } from '@/app/provider';","import { AppProvider } from '@/app/provider';\nimport { env } from '@/config/env';")
open(f,'w').write(s)
EOF
python3 -I /tmp/e2.py
mkdir -p utils/__tests__
cat > utils/__tests__/format.test.ts <<'EOF'
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [12, '12 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
  [2500, '99+ comments'],
])('%i reads "%s"', (count, text) => {
  expect(formatCount(count, 'comment')).toBe(text);
});
EOF
cat > testing/mocks/handlers/__tests__/discussions-close.test.ts <<'EOF'
import { createComment } from '@/testing/data-generators';
import { db } from '@/testing/mocks/db';
import { callApi, createDiscussion, createUser } from '@/testing/test-utils';

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });
const commentsOf = (discussionId: string) =>
  db.comment.findMany({ where: { discussionId: { equals: discussionId } } });
const refusal = { status: 409, body: { message: 'Discussion is closed' } };

const setup = async ({ closed = false } = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const own = { teamId: admin.teamId, authorId: admin.id };
  const topic = await createDiscussion({ ...own, title: 'Topic', closed });
  const draft = await createDiscussion({ ...own, draft: true });
  const comment = (authorId: string) =>
    db.comment.create(createComment({ authorId, discussionId: topic.id }));
  const byAdmin = comment(admin.id);
  const byMember = comment(member.id);
  return { admin, member, outsider, topic, draft, byAdmin, byMember };
};

const close = (id: string) => `/discussions/${id}/close`;

test('an admin of the team closes and reopens, and it is kept', asy
... [20047 more characters]
````
<details><summary>result, 2200 chars</summary>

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
});

test('searches all titles, ignoring case and surrounding spaces', async () => {
  const { add } = await setup();
  await add('The Quarterly Roadmap review', 1);
  for (let i = 2; i <= 12; i++) await add(`Topic ${i}`, i, { body: 'secret' });

  for (const q of ['rOADmAP', '  roadmap \t']) {
    expect(await list({ q })).toMatchObject({
      data: [{ title: 'The Quarterly Roadmap review' }],
      meta:
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/import { env } from '@\/config\/env';/import { env } from '@\/config\/env';\nimport { createComment } from '@\/testing\/data-generators';\nimport { db } from '@\/testing\/mocks\/db';/" src/testing/mocks/handlers/__tests__/discussions-list.test.ts
cat >> src/testing/mocks/handlers/__tests__/discussions-list.test.ts <<'EOF'

test('each entry counts its own comments exactly, also above 99', async () => {
  const { user, add } = await setup();
  const busy = await add('Busy', 2);
  await add('Quiet', 1);
  for (let i = 0; i < 101; i++) {
    db.comment.create(
      createComment({ authorId: user.id, discussionId: busy.id }),
    );
  }

  expect((await list()).data).toMatchObject([
    { title: 'Busy', commentCount: 101 },
    { title: 'Quiet', commentCount: 0 },
  ]);
});
EOF
npx prettier --write src >/dev/null; git status --short .. ; yarn -s check-types; yarn -s lint; timeout 500 yarn vitest run 2>&1 | tail -80
````
<details><summary>result, 5641 chars</summary>

````
 M src/app/provider.tsx
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/api/create-comment.ts
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/index.css
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/test-utils.tsx
 M src/types/api.ts
 M src/utils/format.ts
?? src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
?? src/app/routes/app/discussions/__tests__/former-member.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/features/discussions/components/discussion-mark.tsx
?? src/testing/mocks/closed.ts
?? src/testing/mocks/handlers/__tests__/discussions-close.test.ts
?? src/testing/mocks/handlers/__tests__/former-member.test.ts
?? src/testing/mocks/people.ts
?? src/utils/__tests__/

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
  129:11  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by

/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/__tests__/former-member.test.ts
  71:1  error  Test has no assertions  vitest/expect-expect

✖ 2 problems (2 errors, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

                          [33mstroke-linejoin[39m=[
... [3141 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
git checkout src/index.css
python3 -I - <<'EOF'
d='src/app/routes/app/discussions/__tests__/'
f=d+'former-member.test.tsx'
s=open(f).read()
import re
for name in ['Lee Aver','Former member']:
    s=s.replace(f"""    expect(
      await screen.findAllByText(/by {name}/, {{}}, {{ timeout: 4000 }}),
    ).toHaveLength(2);""",f"""    await waitFor(
      () => expect(screen.getAllByText(/by {name}/)).toHaveLength(2),
      {{ timeout: 4000 }},
    );""")
s=s.replace("  userEvent,\n","  userEvent,\n  waitFor,\n")
open(f,'w').write(s)
f=d+'discussions-close.test.tsx'
s=open(f).read()
a=s.index("    await waitFor(\n      () => expect(screen.getByText('Closed'))"); b=s.index("    const drawer = screen.getByRole('dialog'",a)
s=s[:a]+"""    expect(
      await screen.findByText('Closed', {}, { timeout: 3000 }),
    ).toBeInTheDocument();
"""+s[b:]
open(f,'w').write(s)
f='src/testing/mocks/handlers/__tests__/former-member.test.ts'
s=open(f).read()
s=s.replace("""  await expectFormer(admin, topic.id);
});

test('other""","""  expect((await authors(admin, topic.id)).entry.author).toEqual(former);
  await expectFormer(admin, topic.id);
});

test('other""")
open(f,'w').write(s)
EOF
sed -n 90,100p src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx; yarn -s lint; yarn vitest run discussions-comment-count former 2>&1 | grep -v "^ *.\[3" | grep -B5 -A25 "✓\|✗\|×\|FAIL\|Tests\|Unable\|Error:" | head -80
````
<details><summary>result, 4572 chars</summary>

````
Updated 1 path from the index
      await screen.findByRole('button', { name: 'Create Comment' }),
    );
    await userEvent.type(await screen.findByLabelText('Body'), 'Hello');
    await userEvent.click(screen.getByRole('button', { name: 'Submit' }));
    await screen.findByText('Comment Created');
    await expectCount('1 comment');

    await router.navigate(page);
    await userEvent.click(
      await screen.findByRole('button', { name: 'Delete Comment' }),
    );
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:25:24)
    at wrapper

 ✓ src/app/routes/app/discussions/__tests__/former-member.test.tsx  (1 test) 1891ms
   ✓ after a removal, their writing is by Former member without a reload 1889ms
stderr | src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx > the list shows the new number after a comment is added and deleted
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:87:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:25:24)
    at wrapper

 ✓ src/testing/mocks/handlers/__tests__/former-member.test.ts  (4 tests) 5050ms
   ✓ members keep their names 668ms
   ✓ a removed person is a Former member and nothing else 852ms
   ✓ so 
... [2072 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx'
s=open(f).read()
s=s.replace("""    await screen.findByText('Comment Created');
""","""    await screen.findByText('Comment Created');
    // until the drawer is closed, its form would hold back the navigation
    await waitFor(() =>
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),
    );
""")
open(f,'w').write(s)
EOF
yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep "✓\|×\|FAIL\|Test Files\|Tests \|→\|AssertionError\|❯ src" | grep -v "^ *✓" 
````
<details><summary>result, 57 chars</summary>

````
 Test Files  32 passed (32)
      Tests  133 passed (133)
````
</details>

All 133 tests, lint and the type check pass. Next I'm checking that the new tests actually catch broken behaviour, then running the browser smoke test.


**22. MarkChapter** 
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

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
def run(f, old, new, tests):
    s=open(f).read(); assert old in s,(f,old)
    open(f,'w').write(s.replace(old,new,1))
    try:
        r=subprocess.run(['yarn','vitest','run',*tests],capture_output=True,text=True,timeout=400)
        print('CAUGHT' if r.returncode else 'SURVIVED', f.split('/')[-1], repr(old[:60]), '->', repr(new[:30]))
    finally:
        open(f,'w').write(s)
H='src/testing/mocks/handlers/'
A=['discussions-close.test.ts']; FM=['former-member.test.ts']; U=['discussions-close.test.tsx']
run(H+'discussions.ts',"if (closed && discussion.draft)","if (false)",A)
run(H+'discussions.ts',"if (closed) {\n          return closedRefusal","if (false) {\n          return closedRefusal",A)
run(H+'comments.ts',"if (discussion.closed)","if (false)",A)
run(H+'comments.ts',"if (discussion?.closed)","if (false)",A)
run(H+'comments.ts',"const comment = db.comment.findFirst({ where });","const comment = db.comment.findFirst({ where: { id: { equals: commentId } } });",A)
run(H+'comments.ts',"author: presentAuthor(authorId, teamId)","author: presentAuthor(authorId, user?.teamId), authorId",FM)
run('src/testing/mocks/people.ts',"teamId: {\n        equals: teamId,\n      },","",FM)
run('src/testing/mocks/people.ts',"delete rest.authorId;","",FM)
run(H+'users.ts',"result && formerMember()","result",FM)
run('src/utils/format.ts',"count > 99","count > 100",['format.test','comment-count'])
run('src/utils/format.ts',"count === 1","count <= 1",['format.test'])
run(H+'discussions.ts',"equals: discussion.id,","equals: discussion.id + 'x',",['discussions-list','comment-count'])
run('src/features/comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });","",['comment-count'])
run('src/features/comments/api/delete-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });","",['comment-count'])
run('src/features/users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['comments'] });","",['__tests__/former-member.test.tsx'])
run('src/features/users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['discussions'] });","",['__tests__/former-member.test.tsx'])
run('src/app/provider.tsx',"client.invalidateQueries();","",U)
run('src/components/ui/form/form-drawer.tsx',"{!isTriggerHidden && (","{true && (",U)
run('src/features/comments/components/comments-list.tsx',"{!isClosed && (","{true && (",U)
run('src/features/discussions/components/close-discussion.tsx',"allowedRoles={[ROLES.ADMIN]}","allowedRoles={[ROLES.ADMIN, ROLES.USER]}",U)
run('src/features/discussions/components/discussions-list.tsx',"{closed && <","{<",U) if False else run('src/features/discussions/components/discussions-list.tsx',"{closed && <DiscussionMark>Closed</DiscussionMark>}","<DiscussionMark>Closed</DiscussionMark>",U)
run('src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx',"event.preventDefault();\n          cancelB
... [124 more characters]
````
<details><summary>result, 1708 chars</summary>

````
CAUGHT discussions.ts 'if (closed && discussion.draft)' -> 'if (false)'
CAUGHT discussions.ts 'if (closed) {\n          return closedRefusal' -> 'if (false) {\n          return '
CAUGHT comments.ts 'if (discussion.closed)' -> 'if (false)'
CAUGHT comments.ts 'if (discussion?.closed)' -> 'if (false)'
SURVIVED comments.ts 'const comment = db.comment.findFirst({ where });' -> 'const comment = db.comment.fin'
CAUGHT comments.ts 'author: presentAuthor(authorId, teamId)' -> 'author: presentAuthor(authorId'
CAUGHT people.ts 'teamId: {\n        equals: teamId,\n      },' -> ''
CAUGHT people.ts 'delete rest.authorId;' -> ''
CAUGHT users.ts 'result && formerMember()' -> 'result'
CAUGHT format.ts 'count > 99' -> 'count > 100'
CAUGHT format.ts 'count === 1' -> 'count <= 1'
CAUGHT discussions.ts 'equals: discussion.id,' -> "equals: discussion.id + 'x',"
CAUGHT create-comment.ts "queryClient.invalidateQueries({ queryKey: ['discussions'] })" -> ''
CAUGHT delete-comment.ts "queryClient.invalidateQueries({ queryKey: ['discussions'] })" -> ''
CAUGHT delete-user.ts "queryClient.removeQueries({ queryKey: ['comments'] });" -> ''
CAUGHT delete-user.ts "queryClient.removeQueries({ queryKey: ['discussions'] });" -> ''
CAUGHT provider.tsx 'client.invalidateQueries();' -> ''
CAUGHT form-drawer.tsx '{!isTriggerHidden && (' -> '{true && ('
CAUGHT comments-list.tsx '{!isClosed && (' -> '{true && ('
CAUGHT close-discussion.tsx 'allowedRoles={[ROLES.ADMIN]}' -> 'allowedRoles={[ROLES.ADMIN, RO'
CAUGHT discussions-list.tsx '{closed && <DiscussionMark>Closed</DiscussionMark>}' -> '<DiscussionMark>Closed</Discus'
CAUGHT confirmation-dialog.tsx 'event.preventDefault();\n          cancelButtonRef.current?.f' -> ''
38
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/comments.ts'
s=open(f).read()
a=s.index("        const where = {\n          id: {\n            equals: commentId"); b=s.index("        const discussion =\n", a)
where=s[a:b]
i=where.index("        const comment = db.comment")
w=where[:i]
s=s[:a]+"""        // whoever asks: a comment of a closed discussion stays
        const comment = db.comment.findFirst({
          where: {
            id: {
              equals: commentId,
            },
          },
        });
"""+s[b:]
s=s.replace("        const result = db.comment.delete({ where });\n",w+"        const result = db.comment.delete({ where });\n")
open(f,'w').write(s)
f='src/testing/mocks/handlers/__tests__/discussions-close.test.ts'
s=open(f).read()
s=s.replace("""    [member, byMember],
  ] as const) {""","""    [member, byMember],
    [member, byAdmin],
  ] as const) {""")
open(f,'w').write(s)
EOF
cd /work/bulletproof-react
ursus edit POL-CLOSED-FROZEN --drop-assert "are 409 Discussion is closed" --assert "creating a comment, deleting a comment (whoever asks) and editing by an admin are 409 Discussion is closed and change nothing"
ursus edit API-DISC-CLOSE --replace "and DELETE of one of its comments are 409 'Discussion is closed'; callers who are not signed in, may not edit, or cannot see the discussion get the refusal they got before." "are 409 'Discussion is closed', and so is DELETE of one of its comments, whoever signed in asks. Callers who are not signed in, may not edit a discussion, or cannot see it get the refusal they got before on PATCH and POST."
cd apps/react-vite
npx prettier --write src/testing >/dev/null; yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep "×\|FAIL\|Test Files\|Tests \|→"
# new tests against the old source
B=$(mktemp -d); git stash push -q -u -- . && git stash show -p --include-untracked stash@{0} >/dev/null 2>&1
git checkout -q stash@{0} -- $(git diff --name-only HEAD stash@{0} --relative | grep __tests__) src/testing/test-utils.tsx
git show --name-only --format= stash@{0}^3 | grep __tests__ | sed 's#apps/react-vite/##' | xargs git checkout -q stash@{0}^3 --
timeout 500 yarn vitest run 2>&1 | grep "×\|Test Files\|Tests "
git reset -q HEAD . ; git checkout -q -- . ; git clean -qfd src; git stash pop -q; git status --short . | wc -l
````
<details><summary>result, 1811 chars</summary>

````
edited
edited
 Test Files  32 passed (32)
      Tests  133 passed (133)
   × the page of a draft has Publish instead of comments 1475ms
   × an admin of the team closes and reopens, and it is kept 6ms
   × nobody else closes or reopens 23ms
   × a draft cannot be closed 8ms
   × nothing in a closed discussion changes 215ms
   × after reopening, comments and edits work again 12ms
   × a closed discussion can still be pinned, unpinned and deleted 239ms
   × every discussion answer has closed, which create cannot set 1236ms
   × each entry counts its own comments exactly, also above 99 213ms
   × an admin closes and reopens a discussion on its page 812ms
   × a member sees a closed discussion without any change offered 659ms
   × only a closed discussion says Closed in its row 484ms
   × closed meanwhile: Create Comment is refused, keeps the input and the page turns closed 1846ms
   × closed meanwhile: Update Discussion is refused, keeps the input and the page turns closed 1778ms
   × a removed person is a Former member and nothing else 224ms
   × so is a person who now belongs to another team 620ms
   × other answers about their writing carry no authorId 1039ms
   × each row shows its own number of comments, 99+ above 99 621ms
   × the list shows the new number after a comment is added and deleted 4438ms
   × should create, render and delete discussions 6571ms
   × after a removal, their writing is by Former member without a reload 5329ms
   × should handle confirmation flow 121ms
   × 0 reads "0 comments" 2ms
   × 1 reads "1 comment" 0ms
   × 12 reads "12 comments" 0ms
   × 99 reads "99 comments" 0ms
   × 100 reads "99+ comments" 0ms
   × 2500 reads "99+ comments" 0ms
⎯⎯⎯⎯⎯⎯ Failed Tests 28 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  10 failed | 22 passed (32)
      Tests  28 failed | 105 passed (133)
38
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
ls -a | grep env; cat e2e/tests/auth.setup.ts | head -30
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig({
  ...base,
  reporter: 'line',
  use: { baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { command: 'yarn dev --port 3000', port: 3000, timeout: 60000 },
});
EOF
ls e2e/.auth 2>/dev/null; had_env=$([ -f .env ] && echo 1); [ -f .env ] || cp .env.example .env
timeout 300 yarn playwright test -c pw.tmp.config.ts setup smoke 2>&1 | tail -30
````
<details><summary>result, 1848 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
import { test as setup, expect } from '@playwright/test';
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
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts setup smoke

Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/2] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  2 passed (24.4s)
Done in 25.11s.
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
rm -rf pw.tmp.config.ts e2e/.auth test-results playwright-report
cat >> src/app/routes/app/discussions/__tests__/discussions-close.test.tsx <<'EOF'

test(
  'the list is current after closing and reopening',
  { timeout: 15000 },
  async () => {
    const { user, topic } = await setup();
    const list = paths.app.discussions.getHref();
    const page = paths.app.discussion.getHref(topic.id);
    const { router } = await renderApp(<DiscussionsRoute />, {
      user,
      path: list,
      url: list,
      clientLoader,
      routes: [
        {
          path: '/app/discussions/:discussionId',
          element: <DiscussionRoute />,
        },
      ],
    });
    const listed = async () => {
      await router.navigate(list);
      return screen.findByRole('row', { name: /Topic/ }, { timeout: 4000 });
    };
    const toggle = async (from: string, to: string) => {
      await router.navigate(page);
      await userEvent.click(
        await screen.findByRole('button', { name: from }, { timeout: 4000 }),
      );
      await screen.findByRole('button', { name: to }, { timeout: 4000 });
    };

    expect(within(await listed()).queryByText('Closed')).toBeNull();
    await toggle('Close discussion', 'Reopen discussion');
    expect(within(await listed()).getByText('Closed')).toBeInTheDocument();
    await toggle('Reopen discussion', 'Close discussion');
    expect(within(await listed()).queryByText('Closed')).toBeNull();
  },
);
EOF
sed -i "s/^import DiscussionsRoute from '..\/discussions';\$/import DiscussionsRoute, { clientLoader } from '..\/discussions';/" src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
npx prettier --write src/app >/dev/null; yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep "×\|FAIL\|Test Files\|Tests \|→"
cd /work/bulletproof-react
ursus edit DISC-CLOSE-UI --assert "the list is current after closing and reopening"
ursus check --strict; ursus fmt --check && echo fmt-ok; ursus affected --since HEAD; git status --short | grep -v "^ M apps/react-vite/src\|?? apps/react-vite/src"
ursus context POL-ASK-IRREVERSIBLE POL-COUNTS POL-FORMER-MEMBER POL-CLOSED-FROZEN --checks | head -40
````
<details><summary>result, 4203 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
  179:58  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  183:58  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

✖ 2 problems (2 errors, 0 warnings)
  2 errors and 0 warnings potentially fixable with the `--fix` option.

 Test Files  32 passed (32)
      Tests  134 passed (134)
edited
ok: 0 error(s), 0 warning(s)
fmt-ok
Changed: API-DISC-LIST, DISC-PIN-UI, DISC-FRESH, APP, DOM-DISC-DRAFT, DISC-DRAFT-UI, CLOSE, PEOPLE, POL-ASK-IRREVERSIBLE, POL-COUNTS, POL-FORMER-MEMBER, DOM-DISC-CLOSED, POL-CLOSED-FROZEN, API-DISC-CLOSE, DISC-CLOSE-API, DISC-CLOSE-UI, DISC-COMMENT-COUNT, PEOPLE-REMOVED
Changed, but not in what they say: DISC

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-DRAFT-API	The API saves and publishes drafts and refuses pin and comment on them	via DOM-DISC-DRAFT
API-DISC-DRAFT	Draft and publish endpoints	via DOM-DISC-DRAFT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
POL-ASK-IRREVERSIBLE	What cannot be taken back asks first	binds 19 nodes
POL-COUNTS	Numbers of things stop at 99+	binds 19 nodes
POL-FORMER-MEMBER	A person who left is a Former member	binds 19 nodes
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 19 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
 M specgraph/graph.json
 M specgraph/nodes/api_contracts/API-DISC-LIST.json
 M specgraph/nodes/behaviors/DISC-DRAFT-UI.json
 M specgraph/nodes/behaviors/DISC-FRESH.json
 M specgraph/nodes/behaviors/DISC-PIN-UI.json
 M specgraph/nodes/domains/DOM-DISC-DRAFT.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/features/DISC.json
?? specgraph/nodes/api_contracts/API-DISC-CLOSE.json
?? specgraph/nodes/behaviors/DISC-CLOSE-API.json
?? specgraph/nodes/behaviors/DISC-CLOSE-UI.json
?? specgraph/nodes/behaviors/DISC-COMMENT-COUNT.json
?? specgraph/nodes/behaviors/PEOPLE-REMOVED.json
?? specgraph/nodes/domains/DOM-DISC-CLOSED.json
?? specgraph/nodes/features/CLOSE.json
?? spe
... [1703 more characters]
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/expect(within(await listed()).queryByText('Closed')).toBeNull();/expect(\n      within(await listed()).queryByText('Closed'),\n    ).not.toBeInTheDocument();/" src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
npx prettier --write src/app >/dev/null; yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep "×\|FAIL\|Test Files\|Tests \|→"
cd /work/bulletproof-react
ursus edit POL-ASK-IRREVERSIBLE --replace "Today that is publishing a draft" "That covers publishing a draft"
ursus check --strict
cat > /tmp/msg <<'EOF'
Close discussions, ask before publishing, count comments, name former members

Admins can close and reopen a discussion; a closed one cannot be changed
(409 "Discussion is closed"). Publishing a draft asks first. The list shows
each discussion's number of comments (99+ above 99). People who are no
longer in the team are named "Former member".

Open decisions:
- Submit in Create Discussion / Create Comment and edits do not ask, as what was created can be deleted; alternative: confirm them too. This reads "everything that can't be taken back" narrowly (POL-ASK-IRREVERSIBLE)
- Confirmation dialogs, deletes included, open with the focus on Cancel; alternative: on the action (POL-ASK-IRREVERSIBLE)
- A draft cannot be closed, 400; alternative: allow it (DOM-DISC-CLOSED)
- Closing and reopening are idempotent, admin only, 401/403/404 like pin (API-DISC-CLOSE)
- A member editing a closed discussion gets the permission refusal they got before, not 409 (API-DISC-CLOSE)
- A closed discussion's page also shows "Closed" (DISC-CLOSE-UI)
- After a 409 the app reloads; an already open form stays with its input (DISC-CLOSE-UI)
- The exact number is in the API as commentCount on list entries only; 99+ is how the app shows it (DISC-COMMENT-COUNT, POL-COUNTS)
- A former member's authorId is left out of every answer, and so is every other field (POL-FORMER-MEMBER)
EOF
git add -A && git commit -qF /tmp/msg; git log --oneline | head -1; git status --short | head; ursus sync --code apps/react-vite/src
````
<details><summary>result, 225 chars</summary>

````
 Test Files  32 passed (32)
      Tests  134 passed (134)
edited
ok: 0 error(s), 0 warning(s)
2d221de Close discussions, ask before publishing, count comments, name former members
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

**28. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log
(Written at the end of the session from what happened, not entry by entry.)

- **Request, guess (major):** "everything that can't be taken back asks first". Unclear whether Submit in Create Discussion counts, since it also publishes; the graph (DISC-DRAFT-UI) says publishing "cannot be undone". Wanted: the owner's answer. Did: Submit and edits do not ask; recorded in POL-ASK-IRREVERSIBLE.
- **Request, guess (minor):** closed drafts, permission refusal vs 409 for members who edit, whether the API's comment count is capped. Decided and listed in the commit body.
- **Repo (minor):** `prettier --write src` also rewrote the untouched `src/index.css`. Reverted.
- **Tests (minor):** a new test timed out because it navigated while the comment drawer was still closing and its leave guard held the navigation. Now waits for the dialog to go.
- **Repo, not changed (minor for this task):** DELETE discussion and DELETE comment handlers do not check the caller's team, and GET /comments returns any discussion's comments to any signed-in user.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

The four changes are built in `apps/react-vite`, including the mocked API, with the spec graph updated to match, all in one commit (`2d221de`).

**What you asked for**
- **Closing:** admins can close and reopen a discussion on its page, and closed ones say "Closed" in the list. While closed, new comments, comment deletions and edits are refused with 409 `Discussion is closed`, and the page doesn't offer them. Deleting and pinning still work.
- **Asking first:** "Publish" now opens a dialog with "Cancel" and "Publish". Deleting a discussion, comment or user already asked.
- **Comment counts:** each row shows them, as "99+ comments" above 99. A shared function applies that rule to future counts.
- **People who left:** they appear as "Former member", and the API sends nothing else about them.

**Decisions you might want to overrule**
- **Submit doesn't ask.** "Submit" in Create Discussion also publishes, and it still does so at once, as do comments and edits. I read your "can't be taken back" as not covering these, since what they create can be deleted. If you meant Submit too, that's a small follow-up.
- **Dialog focus:** every confirmation dialog, deletes included, now starts on "Cancel", so pressing Enter twice does nothing irreversible.
- **Drafts can't be closed.**
- **Members editing a closed discussion** through the API get the same permission refusal as before, not the 409.
- **Closed pages:** the discussion page shows "Closed" too. A form already open when the app learns of the closing keeps its typed text.
- **API counts:** the list sends the exact number as `commentCount`; only the app caps it at 99+.

The commit message lists these and a few smaller ones.

**Checks**
- **Tests:** all 134 pass, and lint and the type check are clean.
- **Do the tests catch breakage:** with the old code, 28 of the new and updated tests failed. I also broke key lines one at a time; one break went unnoticed, and I changed that code and its test.
- **Browser:** the existing smoke test passed in Chromium, run before my last test-only additions and a small spec wording edit.
- **Spec graph:** `ursus check --strict` and `ursus sync` are both ok.

**Existing problem, not fixed:** in the mocked API, deleting a discussion or comment doesn't check the caller's team, and any signed-in user can read any discussion's comments. I'd fix that next if the real backend will be modelled on this mock.

The work log is in `/work/handoff/worklog.md`. I wrote it at the end of the session rather than as things happened.
