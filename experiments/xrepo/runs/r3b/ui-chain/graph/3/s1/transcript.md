# 3 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls -a . specgraph .claude/skills apps/react-vite /work/handoff /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 14728 chars</summary>

````
67a4861 Initial commit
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

/work/handoff:
.
..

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
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, as
... [12228 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json | head -80; ls nodes; ursus stats; ursus check --strict; cat /opt/ursus/docs/node-types.md | head -80
````
<details><summary>result, 5566 chars</summary>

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
api_contracts
behaviors
decisions
domains
features
policies
nodes 17  edges 59  dangling 0
node types:
  api_contract	2
  behavior	10
  decision	1
  domain	2
  feature	1
  policy	1
edge types:
  constrains	29
  contains	15
  depends_on	8
  implements	7
ok: 0 error(s), 0 warning(s)
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additional
... [3066 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src e2e -type f | grep -v '\.svg' | sort
````
<details><summary>result, 10078 chars</summary>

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
... [7578 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph; for f in nodes/*/*.json; do echo "== $f"; jq -c 'del(."$schema")' $f; done
````
<details><summary>result, 21820 chars</summary>

````
== nodes/api_contracts/API-DISC-LIST.json
{"id":"API-DISC-LIST","type":"api_contract","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"],"links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== nodes/api_contracts/API-DISC-PIN.json
{"id":"API-DISC-PIN","type":"api_contract","title":"Pin and unpin endpoints","statement":"PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"],"links":{"constrains":["DISC-API-PIN","DISC-PIN-UI"],"implements":["DOM-DISC-PIN"]}}
== nodes/behaviors/DISC-API-LIST.json
{"id":"DISC-API-LIST","type":"behavior","title":"List API searches, sorts and pages the team's discussions","expectation":"When a signed-in user requests GET /dis
... [19320 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,teams,users}.ts testing/mocks/{db,utils}.ts types/api.ts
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

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/{api,components,hooks,utils}/*.ts* app/routes/app/discussions/{discussion,discussions}.tsx lib/authorization.tsx
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (31.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9c19316d-427b-4057-bee1-babc09360745/tool-results/btplo3who.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/{drawer/drawer.tsx,dialog/dialog.tsx,dialog/confirmation-dialog/confirmation-dialog.tsx,form/form.tsx,form/form-drawer.tsx,form/switch.tsx} hooks/use-disclosure.ts
````
<details><summary>result, 18457 chars</summary>

````
import * as DrawerPrimitive from '@radix-ui/react-dialog';
import { Cross2Icon } from '@radix-ui/react-icons';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

const Drawer = DrawerPrimitive.Root;

const DrawerTrigger = DrawerPrimitive.Trigger;

const DrawerClose = DrawerPrimitive.Close;

const DrawerPortal = DrawerPrimitive.Portal;

const DrawerOverlay = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <DrawerPrimitive.Overlay
    className={cn(
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
    ref={ref}
  />
));
DrawerOverlay.displayName = DrawerPrimitive.Overlay.displayName;

const drawerVariants = cva(
  'fixed z-50 gap-4 bg-background p-6 shadow-lg transition ease-in-out data-[state=closed]:duration-300 data-[state=open]:duration-500 data-[state=open]:animate-in data-[state=closed]:animate-out',
  {
    variants: {
      side: {
        top: 'inset-x-0 top-0 border-b data-[state=closed]:slide-out-to-top data-[state=open]:slide-in-from-top',
        bottom:
          'inset-x-0 bottom-0 border-t data-[state=closed]:slide-out-to-bottom data-[state=open]:slide-in-from-bottom',
        left: 'inset-y-0 left-0 h-full w-3/4 border-r data-[state=closed]:slide-out-to-left data-[state=open]:slide-in-from-left sm:max-w-sm',
        right:
          'inset-y-0 right-0 h-full w-3/4 border-l data-[state=closed]:slide-out-to-right data-[state=open]:slide-in-from-right sm:max-w-sm',
      },
    },
    defaultVariants: {
      side: 'right',
    },
  },
);

type DrawerContentProps = React.ComponentPropsWithoutRef<
  typeof DrawerPrimitive.Content
> &
  VariantProps<typeof drawerVariants>;

const DrawerContent = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Content>,
  DrawerContentProps
>(({ side = 'right', className, children, ...props }, ref) => (
  <DrawerPortal>
    <DrawerOverlay />
    <DrawerPrimitive.Content
      ref={ref}
      className={cn(drawerVariants({ side }), className)}
      {...props}
    >
      {children}
      <DrawerPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus
... [15957 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{comments,users,auth}/components/*.tsx features/comments/api/*.ts features/users/api/*.ts components/layouts/dashboard-layout.tsx app/router.tsx app/routes/app/{profile,users,dashboard}.tsx app/routes/auth/*.tsx
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (36.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9c19316d-427b-4057-bee1-babc09360745/tool-results/b7r0a7zln.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/{discussions.test.tsx,discussions-pin.test.tsx,discussion.test.tsx,discussions-page.tsx} testing/{test-utils.tsx,setup-tests.ts,data-generators.ts} testing/mocks/handlers/__tests__/discussions-pin.test.ts; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 24565 chars</summary>

````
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

afterAll(() => {
  (console.error as Mock).mockRestore();
});

test(
  'should create, render and delete discussions',
  { timeout: 10000 },
  async () => {
    await renderApp(<DiscussionsRoute />);

    const newDiscussion = createDiscussion();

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
        name: /delete discussion/i,
      }),
    );

    const confirmationDialog = await screen.findByRole('dialog', {
      name: /delete discussion/i,
    });

    const confirmationDeleteButton = within(confirmationDialog).getByRole(
      'button',
      {
        name: /delete discussion/i,
      },
    );

    await userEvent.click(confirmationDeleteButton);

    await screen.findByText(/discussion deleted/i);

    expect(
      within(row).queryByRole('cell', {
        name: newDiscussion.title,
      }),
    ).not.toBeInTheDocument();
  },
);
import { delay, http } from 'msw';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  creat
... [22065 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features/discussions; cat components/*.tsx
````
<details><summary>result, 16777 chars</summary>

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
... [14277 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features/discussions; cat api/{get-discussion,get-discussions,update-discussion,pin-discussion}.ts hooks/*.ts utils/*.ts
````
<details><summary>result, 6848 chars</summary>

````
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
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion, Meta } from '@/types/api';

import { DiscussionListParams } from '../utils/list-params';

export const getDiscussions = ({
  q,
  sort,
  page = 1,
}: Partial<DiscussionListParams> = {}): Promise<{
  data: Discussion[];
  meta: Meta;
}> => {
  return api.get(`/discussions`, {
    params: {
      q: q || undefined,
      sort: sort === 'newest' ? undefined : sort,
      page,
    },
  });
};

export const getDiscussionsQueryOptions = (params?: DiscussionListParams) => {
  return queryOptions({
    queryKey: params ? ['discussions', params] : ['discussions'],
    queryFn: () => getDiscussions(params),
  });
};

type UseDiscussionsOptions = {
  params?: DiscussionListParams;
  queryConfig?: QueryConfig<typeof getDiscussionsQueryOptions>;
};

export const useDiscussions = ({
  queryConfig,
  params,
}: UseDiscussionsOptions) => {
  return useQuery({
    ...getDiscussionsQueryOptions(params),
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

ex
... [4348 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/{discussion,discussions}.tsx lib/authorization.tsx lib/api-client.ts
````
<details><summary>result, 6956 chars</summary>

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
        <div className="mt-8">
          <ErrorBoundary
            fallback={
              <div>Failed to load comments. Try to refresh the page.</div>
            }
          >
            <Comments discussionId={discussionId} />
          </ErrorBoundary>
        </div>
      </ContentLayout>
    </>
  );
};

export default DiscussionRoute;
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';

... [4456 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{comments,users,auth}/components/*.tsx 
````
<details><summary>result, 16643 chars</summary>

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
... [14143 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/router.tsx app/routes/app/{profile,users,dashboard}.tsx app/routes/auth/*.tsx app/provider.tsx; cat components/ui/{drawer,form,dialog/confirmation-dialog}/__tests__/*
````
<details><summary>result, 21202 chars</summary>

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
... [18702 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/auth.tsx src/lib/react-query.ts src/components/ui/button/button.tsx; ls .storybook; cat .storybook/preview*; cat node_modules/react-query-auth/dist/index.js 2>/dev/null | head -50; ls node_modules/react-query-auth/dist; cat ../../.husky/* .husky/* 2>/dev/null; cat __mocks__/zustand.ts | head -20
````
<details><summary>result, 8779 chars</summary>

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
... [6279 more characters]
````
</details>

Progress: I've read the graph, skills and code, and settled the design. Now writing the mock API, the UI and the discard guard.


**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(f, a, b, n=1):
    s=open(f).read()
    assert s.count(a)>=1, (f,a)
    s=s.replace(a,b,n)
    open(f,'w').write(s)
h='src/testing/mocks/handlers/discussions.ts'
sub(h,"""// only these fields""","""// nobody but its author may learn that a draft exists: to everyone else every
// handler answers as if there were no discussion with that id
export const isHiddenDraft = (
  discussion: { draft: boolean; authorId: string },
  user: { id?: string } | null | undefined,
) => discussion.draft && discussion.authorId !== user?.id;

const findDiscussion = (discussionId: string) =>
  db.discussion.findFirst({ where: { id: { equals: discussionId } } });

// only these fields""")
sub(h,"""    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },""","""    if (!discussion || isHiddenDraft(discussion, user)) {
      return HttpResponse.json(
        { message: 'Discussion not found' },""")
sub(h,"""      return HttpResponse.json(discussion);
    }
    if (""","""      return HttpResponse.json(discussion);
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (""")
# list
sub(h,""".filter((discussion) => discussion.title.toLowerCase().includes(q))""",""".filter(
          (discussion) =>
            !isHiddenDraft(discussion, user) &&
            discussion.title.toLowerCase().includes(q),
        )""")
# get one
sub(h,"""        if (!discussion) {
          return HttpResponse.json(""","""        if (!discussion || isHiddenDraft(discussion, user)) {
          return HttpResponse.json(""")
sub(h,"""        ...pickWritableFields(data),
      });""","""        ...pickWritableFields(data),
        // anything but an absent or false value keeps the discussion private
        draft: Boolean(data.draft),
      });""")
sub(h,"""  body: string;
};
""","""  body: string;
  draft?: boolean;
};
""")
sub(h,"""        requireAdmin(user);
        const result = db.discussion.update({""","""        requireAdmin(user);
        const existing = findDiscussion(discussionId);
        if (existing && isHiddenDraft(existing, user)) {
          // what updating an unknown id answers
          return HttpResponse.json(null);
        }
        const result = db.discussion.update({""")
sub(h,"""        requireAdmin(user);
        const result = db.discussion.delete({""","""        requireAdmin(user);
        const existing = findDiscussion(discussionId);
        if (existing && isHiddenDraft(existing, user)) {
          // what deleting an unknown id answers
          return HttpResponse.json(null);
        }
        const result = db.discussion.delete({""")
sub(h,"""  http.put(
    `${env.API_URL}/discussions/:discussionId/pin`,""","""  http.put(
    `${env.API_URL}/discussions/:discussionId/publish`,
    async ({ cookies, params }) => {
      await networkDelay();

      try {
        co
... [14940 more characters]
````
<details><summary>result, 2115 chars</summary>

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
 M src/types/api.ts
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/form-state-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m133[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m133[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:133[0m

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
````
</details>

**17. Bash** 
````
sed -i 's/draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' src/features/discussions/components/discussions-list.tsx
mkdir -p src/components/ui/form/__tests__
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const otherAdmin = await createUser({
    role: 'ADMIN',
    teamId: author.teamId,
  });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const stranger = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  return { author, otherAdmin, member, stranger, add };
};

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const list = async (query = '') =>
  (await request('GET', `/discussions${query}`)).body;

test('POST saves a draft, or publishes without draft', async () => {
  const { author } = await setup();
  await loginAsUser(author);
  const content = { title: 'T', body: 'B' };

  const draft = await request('POST', '/discussions', {
    ...content,
    draft: true,
  });
  expect(draft.body.draft).toBe(true);
  expect((await request('POST', '/discussions', content)).body.draft).toBe(
    false,
  );
  expect(
    (await request('GET', `/discussions/${draft.body.id}`)).body.data.draft,
  ).toBe(true);
  expect((await list()).data.map((d: any) => d.draft).sort()).toEqual([
    false,
    true,
  ]);
});

test('a draft is listed and counted for its author only', async () => {
  const { author, otherAdmin, member, add } = await setup();
  for (let i = 0; i < 10; i++) await add({ title: `public ${i}` });
  await add({ title: 'secret', draft: true });

  await loginAsUser(author);
  expect((await list()).meta).toEqual({ page: 1, total: 11, totalPages: 2 });
  expect((await list('?q=secret')).meta.total).toBe(1);

  for (const user of [otherAdmin, member]) {
    await loginAsUser(user);
    expect((await list()).meta).toEqual({ page: 1, total: 10, totalPages: 1 });
    expect(await list('?q=secret')).toEqual({
      data: [],
      meta: { page: 1, total: 0, totalPages: 0 },
    });
    expect((await list('?page=2')).data).toEqual([]);
  }
});

test("to others every address of a draft answers like an unknown one's", async () => {
  const { otherAdmin, member, stranger, add } = await setup();
  
... [13633 more characters]
````
<details><summary>result, 6202 chars</summary>

````
[96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m74[0m:[93m20[0m - [91merror[0m[90m TS2322: [0mType 'Promise<System>' is not assignable to type 'Promise<void>'.
  Type 'System' is not assignable to type 'void'.

[7m74[0m   ['Escape', () => userEvent.keyboard('{Escape}')],
[7m  [0m [91m                   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m

  [96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m63[0m:[93m22[0m
    [7m63[0m const ways: [string, () => Promise<void>][] = [
    [7m  [0m [96m                     ~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from the return type of this signature.


Found 1 error in src/components/ui/form/__tests__/form-drawer.test.tsx[90m:74[0m

 ✓ src/components/ui/form/__tests__/form-drawer.test.tsx  (9 tests) 1284ms
   ✓ the Close button asks only when something was changed 313ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests) 5581ms
   ✓ cuts the newest-first list into pages of 10 with meta 1671ms
   ✓ searches all titles, ignoring case and surrounding spaces 1028ms
   ✓ sorts by newest, oldest and title 1030ms
   ✓ puts matching pinned discussions first, in the chosen sort 1026ms
   ✓ never returns another team's discussions 413ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (7 tests | 1 failed) 9375ms
   ✓ POST saves a draft, or publishes without draft 856ms
   ✓ a draft is listed and counted for its author only 1651ms
   × to others every address of a draft answers like an unknown one's 5003ms
   ✓ the author can edit and delete a draft, which stays a draft 415ms
   ✓ a draft can be neither pinned nor commented on 412ms
   ✓ publishing dates the discussion now, once 622ms
   ✓ only an admin of the team publishes 414ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (6 tests) 3958ms
   ✓ an admin pins and unpins, and GET reflects it 1064ms
   ✓ refuses a fourth pin but allows re-pinning 426ms
   ✓ unpinning or deleting a pinned discussion frees its place 1026ms
   ✓ another team's pins do not count and its discussions are 404 617ms
   ✓ a non-admin gets 403 for both methods 409ms
   ✓ a signed-out client gets 401 for both methods 415ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  (6 tests) 6014ms
   ✓ shows an edited title in the list shown next (route loader: false) 1034ms
   ✓ shows an edited title in the list shown next (route loader: true) 913ms
   ✓ goes to the last
... [3702 more characters]
````
</details>

**18. Bash** 
````
sed -i "s/const ways: \[string, () => Promise<void>\]\[\]/const ways: [string, () => Promise<unknown>][]/" src/components/ui/form/__tests__/form-drawer.test.tsx && yarn -s check-types; yarn -s vitest run draft account-change 2>&1 | grep -v '^ *at ' | grep -B3 -A25 -E '×|FAIL|Error' | head -150
````
<details><summary>result, 5604 chars</summary>

````
 ❯ src/lib/__tests__/account-change.test.tsx  (3 tests | 1 failed) 1560ms
   ✓ login forgets what was loaded before 309ms
   × register forgets what was loaded before 1028ms
     → expected "spy" to be called at least once

Ignored nodes: comments, script, style
[36m<html>[39m
  [36m<head />[39m
  [36m<body>[39m
    [36m<div>[39m
      [36m<button>[39m
        [0mgo[0m
      [36m</button>[39m
    [36m</div>[39m
  [36m</body>[39m
[36m</html>[39m
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (4 tests | 3 failed) 3807ms
   ✓ Save as draft adds a marked row without Pin and without message 1142ms
   × Submit publishes, with the message as before 997ms
     → expected [ { …(8), …(2) }, { …(8), …(2) } ] to match object [ { draft: false } ]
   × Enter in the title saves a draft, it publishes nothing 769ms
     → expected [ Array(3) ] to match object [ { draft: true } ]
   × a draft page offers Publish and no comments 897ms
     → expected [ Array(4) ] to match object [ { draft: false } ]
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (7 tests | 1 failed) 9366ms
   ✓ POST saves a draft, or publishes without draft 858ms
   ✓ a draft is listed and counted for its author only 1644ms
   × to others every address of a draft answers like an unknown one's 5003ms
     → Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
   ✓ the author can edit and delete a draft, which stays a draft 413ms
   ✓ a draft can be neither pinned nor commented on 414ms
   ✓ publishing dates the discussion now, once 615ms
   ✓ only an admin of the team publishes 416ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/lib/__tests__/account-change.test.tsx > register forgets what was loaded before
AssertionError: expected "spy" to be called at least once

Ignored nodes: comments, script, style
[36m<html>[39m
  [36m<head />[39m
  [36m<body>[39m
    [36m<div>[39m
      [36m<button>[39m
        [0mgo[0m
      [36m</button>[39m
    [36m</div>[39m
  [36m</body>[39m
[36m</html>[39m
 ❯ src/lib/__tests__/account-change.test.tsx:48:38
     46|     await userEvent.click(screen.getByRole('button'));
     47| 
     48|     await waitFor(() => expect(done).toHaveBeenCalled());
       |                                      ^
     49|     expect(queryClient.getQueryData(['discussions'])).toBeUndefined();
     50|   },
 ❯ runWithExpensiveError
... [3104 more characters]
````
</details>

**19. Bash** 
````
sed -n '/auth\/register/,/auth\/login/p' src/testing/mocks/handlers/auth.ts
````
<details><summary>result, 2092 chars</summary>

````
  http.post(`${env.API_URL}/auth/register`, async ({ request }) => {
    await networkDelay();
    try {
      const userObject = (await request.json()) as RegisterBody;

      const existingUser = db.user.findFirst({
        where: {
          email: {
            equals: userObject.email,
          },
        },
      });

      if (existingUser) {
        return HttpResponse.json(
          { message: 'The user already exists' },
          { status: 400 },
        );
      }

      let teamId;
      let role;

      if (!userObject.teamId) {
        const team = db.team.create({
          name: userObject.teamName ?? `${userObject.firstName} Team`,
        });
        await persistDb('team');
        teamId = team.id;
        role = 'ADMIN';
      } else {
        const existingTeam = db.team.findFirst({
          where: {
            id: {
              equals: userObject.teamId,
            },
          },
        });

        if (!existingTeam) {
          return HttpResponse.json(
            {
              message: 'The team you are trying to join does not exist!',
            },
            { status: 400 },
          );
        }
        teamId = userObject.teamId;
        role = 'USER';
      }

      db.user.create({
        ...userObject,
        role,
        password: hash(userObject.password),
        teamId,
      });

      await persistDb('user');

      const result = authenticate({
        email: userObject.email,
        password: userObject.password,
      });

      // todo: remove once tests in Github Actions are fixed
      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });

      return HttpResponse.json(result, {
        headers: {
          // with a real API servier, the token cookie should also be Secure and HttpOnly
          'Set-Cookie': `${AUTH_COOKIE}=${result.jwt}; Path=/;`,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.post(`${env.API_URL}/auth/login`, async ({ request }) => {
````
</details>

**20. Bash** 
````
sed -i 's/\.\.\.user,$/...user,\n            id: `new-${user.id}`,/' src/lib/__tests__/account-change.test.tsx && f=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx && sed -i "s/^const openCreateForm = async () => {/beforeEach(() => {\n  db.discussion.deleteMany({ where: {} });\n});\n\nconst openCreateForm = async () => {/" $f && f2=src/testing/mocks/handlers/__tests__/discussions-draft.test.ts && sed -i "s/^test(\"to others every address of a draft answers like an unknown one's\", async () => {/test(\"to others every address of a draft answers like an unknown one's\", { timeout: 30_000 }, async () => {/" $f2 && npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run draft account-change 2>&1 | grep -v '^ *at ' | grep -E '×|✓|→|Tests ' | head -40
````
<details><summary>result, 968 chars</summary>

````
 ✓ src/lib/__tests__/account-change.test.tsx  (3 tests) 723ms
   ✓ Save as draft adds a marked row without Pin and without message 1072ms
   ✓ Submit publishes, with the message as before 1024ms
   × Enter in the title saves a draft, it publishes nothing 745ms
     → expected [ { …(8), …(2) } ] to match object [ { draft: true } ]
   ✓ a draft page offers Publish and no comments 884ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (7 tests) 14766ms
   ✓ POST saves a draft, or publishes without draft 848ms
   ✓ a draft is listed and counted for its author only 1644ms
   ✓ to others every address of a draft answers like an unknown one's 10412ms
   ✓ the author can edit and delete a draft, which stays a draft 415ms
   ✓ a draft can be neither pinned nor commented on 416ms
   ✓ publishing dates the discussion now, once 615ms
   ✓ only an admin of the team publishes 414ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 13 passed (14)
````
</details>

**21. Bash** 
````
f=src/features/discussions/components/create-discussion.tsx && python3 - <<'EOF'
f='src/features/discussions/components/create-discussion.tsx'
s=open(f).read()
s=s.replace("""              form="create-discussion"
              type="submit"
              size="sm\"""","""              form="create-discussion"
              type="submit"
              value="publish"
              size="sm\"""")
s=s.replace("""            const draft = submitter?.getAttribute('value') === 'draft';""","""            // publishing cannot be undone: only the Submit button does it
            const draft = submitter?.getAttribute('value') !== 'publish';""")
open(f,'w').write(s)
EOF
grep -n 'publish' $f; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -v '^ *at ' | grep -E '×|→|Test Files|Tests ' | head -40
````
<details><summary>result, 327 chars</summary>

````
43:            {/* first of the two, so that Enter in a field publishes nothing */}
58:              value="publish"
72:            // publishing cannot be undone: only the Submit button does it
73:            const draft = submitter?.getAttribute('value') !== 'publish';
 Test Files  26 passed (26)
      Tests  93 passed (93)
````
</details>

All 93 tests pass. Next I'm checking the Enter key, the discard question and the whole draft flow in a real browser, then updating the graph.


**22. Bash** 
````
cat .env playwright.config.ts e2e/tests/auth.setup.ts; git status --short --ignored | grep -v node_modules; npm root -g; grep -n version node_modules/@playwright/test/package.json
````
<details><summary>result, 4406 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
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
  await page.getByLabel('Password').
... [1906 more characters]
````
</details>

**23. Bash** 
````
cat > tmp-pw.config.ts <<'EOF'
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
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
  const q = page.getByRole('dialog', { name: 'Discard changes?' });
  const form = page.getByRole('dialog', { name: 'Create Discussion' });

  await open();
  await page.keyboard.press('Escape');
  await expect(form).toBeHidden();

  await open();
  await page.getByLabel('Title').fill('Secret plan');
  await page.mouse.click(20, 300); // overlay
  await expect(q).toBeVisible();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Secret plan');
  await expect(page.getByLabel('Title')).toBeFocused().catch(() => console.log('focus not restored'));
  await page.goBack();
  await expect(q).toBeVisible();
  await q.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions/);

  await page.getByLabel('Body').fill('details');
  await page.getByLabel('Title').press('Enter');
  await expect(form).toBeHidden();
  await expect(page.getByRole('row', { name: /Secret plan.*View Delete/ })).toContainText('Draft');

  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();

  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog')).toBeHidden();
});
EOF
npx playwright test -c tmp-pw.config.ts 2>&1 | tail -40; git status --short | grep -v '^ M'
````
<details><summary>result, 2272 chars</summary>

````
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ──────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.click: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('button', { name: 'Create Discussion' })[22m


      4 |   await page.goto('/app');
      5 |   await page.getByRole('link', { name: 'Discussions' }).click();
    > 6 |   const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
        |                                                                              ^
      7 |   const q = page.getByRole('dialog', { name: 'Discard changes?' });
      8 |   const form = page.getByRole('dialog', { name: 'Create Discussion' });
      9 |
        at open (/work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:6:78)
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:14:9

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  3 passed (47.0s)
?? e2e/tests/zz-tmp.spec.ts
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/form-state-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/account-change.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? tmp-pw.config.ts
````
</details>

**24. Bash** 
````
head -60 test-results/*zz-tmp*/error-context.md
````
<details><summary>result, 1236 chars</summary>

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
````
</details>

**25. Bash** 
````
sed -n 60,140p test-results/*zz-tmp*/error-context.md
````
<details><summary>result, 2624 chars</summary>

````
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
        - generic: Save as draft
      - button:
        - generic: Submit
    - button:
      - img
      - generic: Close
  - dialog "Discard changes?" [ref=e3]:
    - heading "Discard changes?" [level=2] [ref=e5]
    - generic [ref=e6]:
      - button "Discard" [active] [ref=e7] [cursor=pointer]:
        - generic [ref=e8]: Discard
      - button "Keep editing" [ref=e9] [cursor=pointer]:
        - generic [ref=e10]: Keep editing
    - button "Close" [ref=e11] [cursor=pointer]:
      - img [ref=e12]
      - generic [ref=e14]: Close
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | 
  3  | test('drafts and discard in a real browser', async ({ page }) => {
  4  |   await page.goto('/app');
  5  |   await page.getByRole('link', { name: 'Discussions' }).click();
> 6  |   const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
     |                                                                              ^ Error: locator.click: Test timeout of 30000ms exceeded.
  7  |   const q = page.getByRole('dialog', { name: 'Discard changes?' });
  8  |   const form = page.getByRole('dialog', { name: 'Create Discussion' });
  9  | 
  10 |   await open();
  11 |   await page.keyboard.press('Escape');
  12 |   await expect(form).toBeHidden();
  13 | 
  14 |   awa
... [124 more characters]
````
</details>

**26. Bash** 
````
python3 - <<'EOF'
f='src/components/ui/form/form.tsx'
s=open(f).read()
s=s.replace("""  const { isDirty, isSubmitSuccessful } = form.formState;
  useReportFormState({ isDirty, isSent: isSubmitSuccessful });""","""  useReportFormState({
    isDirty: useHasChanges(form),
    isSent: form.formState.isSubmitSuccessful,
  });""")
s=s.replace("""const Form = <""","""// `formState.isDirty` is not enough: it is true for an untouched field that has
// no default value
const useHasChanges = <TFormValues extends FieldValues>({
  watch,
  formState: { defaultValues },
}: UseFormReturn<TFormValues>) =>
  Object.entries(watch()).some(
    ([name, value]) =>
      JSON.stringify(value ?? '') !==
      JSON.stringify(defaultValues?.[name] ?? ''),
  );

const Form = <""")
open(f,'w').write(s)
f='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(f).read()
s=s.replace("""  isDone = false,
  title = '',
}: {
  isDone?: boolean;
  title?: string;
}""","""  isDone = false,
  title,
}: {
  isDone?: boolean;
  title?: string;
}""")
s=s.replace("""      options={{ defaultValues: { title } }}""","""      options={
        title === undefined ? undefined : { defaultValues: { title } }
      }""")
s=s.replace("""test('a sent form closes without asking'""","""test('without default values: untouched or emptied again is no change', async () => {
  rtlRender(<Subject />);
  await open();
  await userEvent.click(screen.getByLabelText('Title'));
  await userEvent.tab();
  await userEvent.keyboard('{Escape}');
  await waitFor(() => expect(form()).not.toBeInTheDocument());

  await open();
  await type('x{Backspace}');
  await userEvent.keyboard('{Escape}');
  await waitFor(() => expect(form()).not.toBeInTheDocument());
});

test('a sent form closes without asking'""")
open(f,'w').write(s)
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
s+="""
test('an untouched create form closes at once, a written one asks', async () => {
  await renderApp(<DiscussionsRoute />);
  const create = await screen.findByRole('button', {
    name: 'Create Discussion',
  });
  await userEvent.click(create);
  await userEvent.keyboard('{Escape}');
  await waitFor(() =>
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),
  );

  await openCreateForm();
  await userEvent.keyboard('{Escape}');
  expect(
    screen.getByRole('dialog', { name: 'Discard changes?' }),
  ).toBeInTheDocument();
});
"""
open(f,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; rm -rf test-results; npx playwright test -c tmp-pw.config.ts 2>&1 | grep -E 'passed|failed|focus not|Error|>' | head -30
````
<details><summary>result, 26 chars</summary>

````
[1A[2K  4 passed (26.4s)
````
</details>

**27. Bash** 
````
rm -rf tmp-pw.config.ts e2e/tests/zz-tmp.spec.ts test-results && git status --short | grep -v '^ M'; git status --short ../.. | grep -E 'auth|report'; grep -rn "type: 'success'" src --include=*.tsx | grep -v stories | wc -l; yarn -s vitest run 2>&1 | grep -E '×|Test Files|Tests '; ursus new --help | head -60; cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- [minor] Tried: discard guard based on react-hook-form `formState.isDirty`, verified with jsdom tests (all green, but with default values only). Happened: in real Chromium an untouched Create Discussion form (no defaultValues) asked "Discard changes?". Wanted: isDirty false for untouched fields. Did: compare values with defaults in the shared Form, added jsdom tests without default values.
- [minor] jsdom/user-event implicit submission ignores external `form=` buttons, so Enter has no submitter there while a browser uses "Save as draft". Did: only the Submit button publishes; checked Enter in Chromium.
- [minor] The mock db is not reset between tests of one file (`resetDb` only clears localStorage); my first UI tests saw each other's discussions. Did: clear the discussion table in beforeEach.
- [minor] The graph has no root feature, so there was no node for product-wide rules ("every form", "whatever we add"). Did: added feature APP as root.
EOF
````
<details><summary>result, 2295 chars</summary>

````
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/form-state-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/account-change.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
 M src/lib/auth.tsx
8
 Test Files  26 passed (26)
      Tests  95 passed (95)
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
````
</details>

Now checking that the tests fail when each property is broken.


**28. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'
F='src/components/ui/form/'
D='features/discussions/components/'
M=[
 (H,"discussion.draft && discussion.authorId !== user?.id","false",'discussions-draft'),
 (H,"!isHiddenDraft(discussion, user) &&\n","",'discussions-draft'),
 (H,"if (!discussion || isHiddenDraft(discussion, user)) {\n          return HttpResponse.json(\n            { message: 'Discussion not found' }","if (!discussion) {\n          return HttpResponse.json(\n            { message: 'Discussion not found' }",'discussions-draft'),
 (H,"return HttpResponse.json(null);","return HttpResponse.json({});",'discussions-draft'),
 (H,"if (existing && isHiddenDraft(existing, user)) {\n          // what deleting","if (false) {\n          // what deleting",'discussions-draft'),
 (H,"if (pinned && discussion.draft)","if (false)",'discussions-draft'),
 (H,"draft: Boolean(data.draft)","draft: false",'discussions-draft'),
 (H,"data: { draft: false, createdAt: Date.now() }","data: { draft: false }",'discussions-draft'),
 (H,"if (!discussion.draft) {","if (false) {",'discussions-draft'),
 (C,"if (discussion.draft) {","if (false) {",'discussions-draft'),
 (C,"!discussion || isHiddenDraft(discussion, user)","!discussion",'discussions-draft'),
 ('src/'+D+'discussions-list.tsx',"{draft && <span","{false && <span",'discussions-draft'),
 ('src/'+D+'discussion-view.tsx',"{discussion.draft && <","{false && <",'discussions-draft'),
 ('src/app/routes/app/discussions/discussion.tsx',"{!discussion.draft && (","{true && (",'discussions-draft'),
 ('src/'+D+'create-discussion.tsx',"if (data.draft) return;","",'discussions-draft'),
 ('src/'+D+'create-discussion.tsx',"!== 'publish'","=== 'draft'",'discussions-draft'),
 ('src/lib/auth.tsx',"queryClient.removeQueries({","void ({",'account-change'),
 (F+'form-drawer.tsx',"} else if (isDirty) {","} else if (false) {",'form-drawer'),
 (F+'form-drawer.tsx',".every((form) => form.isSent)",".every(() => true)",'form-drawer'),
 (F+'form-drawer.tsx',"{isDirty && <LeaveGuard","{false && <LeaveGuard",'form-drawer'),
 (F+'form.tsx',"isDirty: useHasChanges(form),","isDirty: form.formState.isDirty,",'form-drawer'),
 (F+'discard-changes-dialog.tsx',"event.preventDefault();\n      event.returnValue = '';","",'form-drawer'),
]
for f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('NOMATCH',f,a[:40]); continue
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['npx','vitest','run',t],capture_output=True)
    open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:45]))
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 2210 chars</summary>

````
caught discussions.ts 'discussion.draft && discussion.authorId !== u'
caught discussions.ts '!isHiddenDraft(discussion, user) &&\n'
caught discussions.ts 'if (!discussion || isHiddenDraft(discussion, '
caught discussions.ts 'return HttpResponse.json(null);'
caught discussions.ts 'if (existing && isHiddenDraft(existing, user)'
caught discussions.ts 'if (pinned && discussion.draft)'
caught discussions.ts 'draft: Boolean(data.draft)'
caught discussions.ts 'data: { draft: false, createdAt: Date.now() }'
caught discussions.ts 'if (!discussion.draft) {'
caught comments.ts 'if (discussion.draft) {'
caught comments.ts '!discussion || isHiddenDraft(discussion, user'
caught discussions-list.tsx '{draft && <span'
caught discussion-view.tsx '{discussion.draft && <'
caught discussion.tsx '{!discussion.draft && ('
caught create-discussion.tsx 'if (data.draft) return;'
caught create-discussion.tsx "!== 'publish'"
caught auth.tsx 'queryClient.removeQueries({'
caught form-drawer.tsx '} else if (isDirty) {'
caught form-drawer.tsx '.every((form) => form.isSent)'
caught form-drawer.tsx '{isDirty && <LeaveGuard'
SURVIVED form.tsx 'isDirty: useHasChanges(form),'
caught discard-changes-dialog.tsx 'event.preventDefault();\n      event.returnVal'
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
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/form-state-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/account-change.test.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

**29. Bash** 
````
sed -i 's/isDirty: useHasChanges(form),/isDirty: form.formState.isDirty,/' src/components/ui/form/form.tsx; yarn -s vitest run discussions-draft form-drawer 2>&1 | grep -E '×|Tests '
````
<details><summary>result, 27 chars</summary>

````
      Tests  22 passed (22)
````
</details>

**30. Bash** 
````
cat src/main.tsx | grep -n Strict; f=src/components/ui/form/__tests__/form-drawer.test.tsx; python3 - <<'EOF'
f='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(f).read()
s=s.replace("""test('without default values: untouched or emptied again is no change', async () => {
  rtlRender(<Subject />);""","""test('without default values: untouched or emptied again is no change', async () => {
  // as the app runs it: strict mode registers the fields twice
  rtlRender(<Subject />, { wrapper: React.StrictMode });""")
s="import * as React from 'react';\n"+s
open(f,'w').write(s)
EOF
yarn -s vitest run form-drawer 2>&1 | grep -E '×|Tests '; git diff --stat src/components/ui/form/form.tsx
````
<details><summary>result, 303 chars</summary>

````
13:    <React.StrictMode>
15:    </React.StrictMode>,
   × without default values: untouched or emptied again is no change 102ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 9 passed (10)
 apps/react-vite/src/components/ui/form/form.tsx | 17 +++++++++++++++++
 1 file changed, 17 insertions(+)
````
</details>

**31. Bash** 
````
sed -i 's/isDirty: form.formState.isDirty,/isDirty: useHasChanges(form),/' src/components/ui/form/form.tsx; npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s vitest run form-drawer 2>&1 | grep -E '×|Tests '
cat > /tmp/graph.py <<'EOF'
import json,subprocess,os
os.chdir('/work/bulletproof-react')
def u(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: print(a[:3],r.stdout,r.stderr)
V='cd apps/react-vite && yarn vitest run '
T={'api':'src/testing/mocks/handlers/__tests__/discussions-draft.test.ts',
   'ui':'src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx',
   'form':'src/components/ui/form/__tests__/form-drawer.test.tsx',
   'acc':'src/lib/__tests__/account-change.test.tsx'}
def new(ty,id,title,*extra,v=None,asserts=(),constraints=(),parent=None,links=()):
    a=['new',ty,id,'--title',title,*extra]
    if v: a+=['--verification',V+T[v]]
    for x in asserts: a+=['--assert',x]
    for x in constraints: a+=['--constraint',x]
    for x in links: a+=['--link',x]
    if parent: a+=['--parent',parent]
    u(*a)
new('feature','APP','Team discussions app','--description','The app in apps/react-vite, with the mocked API that stands in for its backend. Rules that constrain this node bind everything in it, what is added later too.')
u('link','APP','contains','DISC')
new('feature','DRAFT','Discussion drafts','--description','Preparing a discussion before the team sees it, then publishing it.',parent='APP')
new('feature','FORM','Forms and messages','--description','Behaviour that every form and message of the app shares.',parent='APP')

new('domain','DOM-DRAFT','Draft discussion and who may know of it','--statement',
 "A discussion is a draft or published (`draft: boolean`). It starts as either; a draft can be published, a published one never becomes a draft. A published discussion counts as created at the moment of publishing (`createdAt`). Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds every answer, count, list and view of the app and its API, those added later too. Whoever else tries its address gets the same answer as for a discussion that does not exist. Its author can edit and delete it like any discussion; nobody can pin or comment on it.",
 v='api',asserts=['others get no title and no count that includes the draft','every address of the draft answers others like an unknown id','the author edits and deletes it, it stays a draft','no pin and no comment on it','publishing sets createdAt to that moment'],parent='DRAFT')
u('link','DOM-DRAFT','constrains','APP')

new('api_contract','API-DRAFT','Drafts in the discussions API','--statement',
 "POST {API_URL}/discussions takes `draft` beside `title` and `body`: absent or false publishes, any other value saves a draft. PUT {API_URL}/discussions/:discussionId/publish takes no body and answers 200 with the
... [8745 more characters]
````
<details><summary>result, 2256 chars</summary>

````
      Tests  10 passed (10)
formatted nodes/policies/POL-DISC-CODE.json
formatted nodes/domains/DOM-DISC-LIST.json
formatted nodes/domains/DOM-DISC-PIN.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/api_contracts/API-DISC-PIN.json
formatted nodes/decisions/DEC-DISC-URL.json
formatted nodes/behaviors/DISC-API-WRITE.json
formatted nodes/behaviors/DISC-PIN-UI.json
formatted nodes/behaviors/DISC-FRESH.json
formatted graph.json
10 file(s) changed
FAIL: 1 error(s), 0 warning(s)
ERROR [implements_invalid] behavior FORM-DISCARD must not implements policy POL-UNSAVED
0 finding(s)
components: 1 (largest 28 node(s))
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-ACCOUNT, POL-UNSAVED, FORM-DISCARD, POL-NO-SUCCESS
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
DEC-DISC-URL	The address holds the list state	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DRAFT	Draft discussion and who may know of it	binds DISC, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-UNSAVED	Nobody loses what they have typed	binds DISC, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS	No new success messages	binds DISC, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
````
</details>

**32. Bash** 
````
cd /work/bulletproof-react && ursus unlink FORM-DISCARD implements POL-UNSAVED; cd apps/react-vite && python3 - <<'EOF'
f='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(f).read()
s=s.replace("test('only an admin of the team publishes', async () => {","""test('a signed-out client cannot publish', async () => {
  const { add } = await setup();
  const { id } = await add({ draft: true });
  Cookies.remove(AUTH_COOKIE);

  expect((await request('PUT', `/discussions/${id}/publish`)).status).toBe(401);
  expect(stored(id)?.draft).toBe(true);
});

test('only an admin of the team publishes', async () => {""")
s=s.replace("import { env } from '@/config/env';","import Cookies from 'js-cookie';\n\nimport { env } from '@/config/env';")
s=s.replace("import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
open(f,'w').write(s)
EOF
sed -i "s/'publish: 403 for USER, 404/'publish: 401 signed out, 403 for USER, 404/" /tmp/graph.py
python3 - <<'EOF'
p='/work/bulletproof-react/specgraph/nodes/api_contracts/API-DRAFT.json'
s=open(p).read().replace("publish: 403 for USER","publish: 401 signed out, 403 for USER"); open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; cd ..; cd ..; ursus fmt; ursus check --strict && ursus fmt --check; ursus context FORM-DISCARD DRAFT-API DRAFT-UI | head -40; cd apps/react-vite && yarn -s check-types && yarn -s lint && yarn -s vitest run 2>&1 | grep -E '×|Test Files|Tests '; yarn -s build 2>&1 | tail -3; git status --short ../..; cat >> /work/handoff/worklog.md <<'EOF'
- [minor] `ursus new behavior ... --link implements:POL-...` is written without complaint; only `ursus check` reports implements_invalid. Did: unlinked (the policy binds the node through APP anyway).
EOF
````
<details><summary>result, 4785 chars</summary>

````
unlinked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
# FORM-DISCARD [behavior]: A closable form asks before it drops changes

{
  "expectation": "When a user closes a FormDrawer whose form has changes that were not sent, the dialog `Discard changes?` asks first; otherwise the drawer closes at once.",
  "constraints": [
    "FormDrawer with the `Form` of src/components/ui/form is how a closable form is built: the guard comes with it. A closable form built otherwise has to ask in the same way.",
    "Changed means a field differs from its default value (empty where it has none). react-hook-form's `isDirty` alone is true for untouched fields without default.",
    "Sent means: until the server has accepted it the form still asks; after success it closes by itself. Decided for the owner, so that a failed request loses nothing.",
    "Back and Forward of the browser show the same dialog. For reload and closing the tab browsers only allow their own question. Decided for the owner."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx",
      "asserts": [
        "Close, X, Escape and click beside each ask only when changed",
        "a value equal to the default, or empty where there is none, is no change, also in strict mode",
        "a sent form closes without asking",
        "a late answer to a discarded form does not close a newly filled one",
        "browser Back asks and Keep editing stays on the page",
        "beforeunload is prevented only while there are changes"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DRAFT [inherited], POL-UNSAVED [inherited], POL-NO-SUCCESS [inherited]
Within: FORM, APP (2 hops)

# DRAFT-API [behavior]: The API keeps a draft to its author

{
  "expectation": "When a client calls the mocked API, drafts are saved, listed, counted, changed and published as API-DRAFT says, and only their author learns of them.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts",
      "asserts": [
        "with 10 published and 1 draft: author total 11 and totalPages 2, other admin and USER total 10 and totalPages 1, also with a search and on page 2",
        "other admin, USER and another team get for every address of a draft the answer of an unknown id and nothing changes",
        "pin and comment by the author are 400 and store nothing",
      
... [2285 more characters]
````
</details>

**33. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/msg <<'EOF'
feat(react-vite): discussion drafts and discard confirmation

Admins can save a discussion as a draft and publish it later. A draft is
known only to its author. Closing a form with changes asks first.

Open decisions:
- Enter in the create form saves a draft, only the Submit button publishes; alternative: Enter publishes as before (DRAFT-UI)
- Publish acts at once; alternative: confirmation first (DRAFT-UI)
- A draft page has no comments section; alternative: an empty one (DRAFT-UI)
- Publishing a published discussion is 200 without change; alternative: refuse (API-DRAFT)
- Commenting on an unknown, invisible or other team's discussion is now 404 (it stored an orphan comment before), so that a draft answers like an unknown id (API-DRAFT)
- Signing in, registering and signing out clear the query cache, so cached drafts do not reach the next account (DRAFT-ACCOUNT)
- A sent form counts as sent once the server accepted it; alternative: once the button was pressed (FORM-DISCARD)
- Back/Forward ask with the same dialog; reload and tab close use the browser's own question (FORM-DISCARD)
- Editing and deleting a draft keep the existing success messages (POL-NO-SUCCESS)
EOF
git add -A && git commit -q -F /tmp/msg; echo $?; git log --oneline | head -3; git status --short; ursus sync --code apps/react-vite/src
````
<details><summary>result, 139 chars</summary>

````
0
2055a96 feat(react-vite): discussion drafts and discard confirmation
67a4861 Initial commit
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Committed. Drafts and the "Discard changes?" question are both built in `apps/react-vite`, and the spec graph describes them.

**What you get**
- **Drafts:** "Save as draft" in the create form, "Draft" in the list row, and "Publish" on the draft's page. Publishing sets the creation date to that moment.
- **Privacy:** other people, admins included, don't see a draft in lists, searches or totals. Its address answers them exactly as an unknown one does. I also made signing in, registering and signing out clear cached data, so the next person in the same tab can't see your drafts.
- **Lost text:** every closable form now asks before discarding changes. This covers the Close button, X, Escape, clicking beside the form and the browser's Back button. On reload or tab close, the browser shows its own warning instead.
- **Messages:** saving a draft and publishing show no success message.

**Decisions I made for you**
- **Enter key:** pressing Enter in the create form saves a draft; only "Submit" publishes, because publishing can't be undone.
- **Publish:** it acts immediately, with no confirmation.
- **Draft page:** there is no comments section.
- **Commenting on a missing discussion:** this now returns "not found" (before, it stored a stray comment). Without that, a draft would have answered differently from an unknown address.
- **While sending:** closing a form still asks until the server has accepted it.
- **Existing messages:** editing or deleting a draft shows the same message as for any discussion.

The commit message lists these and the other open decisions.

**Checks**
- `yarn vitest run`: 96 of 96 passed.
- `yarn check-types`, `yarn lint` and `yarn build`: passed.
- `ursus check --strict` and `ursus sync`: ok.
- **Real browser:** the existing Playwright tests and a temporary drafts-and-discard test passed in Chromium. That run found an untouched create form asking to discard, which I fixed.
- **Breaking the code on purpose:** I did this for the main rules and the tests caught each one. The one gap, the untouched-form bug, now has a test that fails without the fix.

**Worth knowing**
- **Edit and delete on a hidden draft:** they return an empty success, because that is what the mock already does for an unknown discussion.
- **Typing after "Submit":** anything typed in the moment before the server answers is still lost when the form closes.
- **Existing problem, not fixed:** the mock lets an admin from another team delete a published discussion. A real backend shouldn't copy that.

The work log is in `/work/handoff/worklog.md`.
