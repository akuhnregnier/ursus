# 1 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 10232 chars</summary>

````
On branch main
nothing to commit, working tree clean
092afa4 Add team activity, muting and Today/Yesterday times
7d15602 Close discussions, ask before irreversible actions, name former members
cfdbbeb Add private drafts and ask before discarding form input
151e12d Initial commit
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
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and eac
... [7732 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json | head -c 6000; echo; ls specgraph/nodes; cd apps/react-vite; cat package.json | head -30; git ls-files src e2e | grep -v '\.svg$'
````
<details><summary>result, 14562 chars</summary>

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
    },
    {
      "id": "DOM-DISC-DRAFT",
      "path": "nodes/domains/DOM-DISC-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-DRAFT",
      "path": "nodes/api_contracts/API-DISC-DRAFT.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DISC-API-DRAFT",
      "path": "nodes/behaviors/DISC-API-DRAFT.js
... [12062 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat workflow.md cli.md; cat node-types.md | head -150
````
<details><summary>result, 2266 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/34f36aca-4f54-45f7-a2a8-48042e1a8817/tool-results/bxop8rkqt.txt

Preview (first 2KB):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once. If the code may lack some of what these depend on, `--basis` prints that in full too.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
...
</persisted-output>
Shell cwd was reset to /work/bulletproof-react
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "## $f"; jq -c 'del(.metadata)' $f; done
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/34f36aca-4f54-45f7-a2a8-48042e1a8817/tool-results/bx6fuhnhy.txt

Preview (start and end):
## api_contracts/API-ACT-LIST.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"API-ACT-LIST","type":"api_contract","title":"GET /activity","statement":"GET {API_URL}/activity?page=1: 200 `{ data: [{ id, type, actorName, discussionId, discussionTitle, createdAt }], meta: { page, total, totalPages } }` for the entries (POL-ACT-RECORD) of the discussions of the caller's team that the caller has not muted, the caller's own deeds included, newest first (equal createdAt: the one 
[… 47.5KB omitted …]
## policies/POL-SUCCESS-MSG.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"POL-SUCCESS-MSG","type":"policy","title":"No new success messages","statement":"The app shows no new message saying that something has worked: the person can see it. The success messages `Discussion Created` (for a published discussion), `Discussion Updated`, `Discussion Deleted`, `Discussion Pinned`, `Discussion Unpinned`, `Comment Created`, `Comment Deleted`, `Profile Updated` and `User Deleted` stay; saving a draft and publishing raise none. Error messages are fine.","severity":"hard","verification":["cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx"],"links":{"constrains":["DISC","FORMS","TEAM","ACT"]}}
## policies/POL-TIMES.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"POL-TIMES","type":"policy","title":"Times are today, yesterday or a date","statement":"Every time the app shows is written by `formatDate` in src/utils/format.ts in the viewer's local time, 24-hour: `Today, 14:05` for the current calendar day, `Yesterday, 14:05` for the one before, otherwise `3 Mar 2026, 14:05` (English month abbreviation, day without leading zero). The word is chosen when the time is rendered.","severity":"hard","verification":["cd apps/react-vite && yarn vitest run src/utils/__tests__/format-date.test.ts"],"links":{"constrains":["DISC","TEAM","FORMS","ACT"]}}
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; f=/root/.claude/projects/-work-bulletproof-react/34f36aca-4f54-45f7-a2a8-48042e1a8817/tool-results/bx6fuhnhy.txt; head -c 25000 $f
````
<details><summary>result, 25000 chars</summary>

````
## api_contracts/API-ACT-LIST.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"API-ACT-LIST","type":"api_contract","title":"GET /activity","statement":"GET {API_URL}/activity?page=1: 200 `{ data: [{ id, type, actorName, discussionId, discussionTitle, createdAt }], meta: { page, total, totalPages } }` for the entries (POL-ACT-RECORD) of the discussions of the caller's team that the caller has not muted, the caller's own deeds included, newest first (equal createdAt: the one recorded later first), 20 per page. page is a positive integer, anything else means 1; past the end `data` is empty with the true totals. `actorName` is first and last name, `Former member` for who is not in the team. `discussionTitle` is the title as it is now. 401 signed out.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts"]}
## api_contracts/API-DISC-CLOSE.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"API-DISC-CLOSE","type":"api_contract","title":"Close and reopen endpoints","statement":"`PUT {API_URL}/discussions/:discussionId/close` closes and `DELETE` on the same URL reopens; no body; 200 with the discussion. Closing a closed one and reopening an open one succeed and change nothing. Refusals: 401 signed out; 403 non-admin; 404 `Discussion not found` when not visible to the caller (API-DISC-DRAFT); 400 `You cannot close a draft`. Every answer that holds a discussion has `closed` (false by default, so stored mock data loads as open); no request body can set it. While a discussion is closed, PATCH of it, POST /comments on it and DELETE /comments/:id of one of its comments answer 409 `{ message: 'Discussion is closed' }` and change nothing. Non-admins still get the older refusals of PATCH first. The 409 for deleting a comment goes to every signed-in caller. PUT and DELETE pin, and DELETE of the discussion, work as for an open one.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts"],"links":{"implements":["DOM-DISC-CLOSED"]}}
## api_contracts/API-DISC-DRAFT.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"API-DISC-DRAFT","type":"api_contract","title":"Drafts in the discussion and comment endpoints","statement":"`POST /discussions` takes `draft` (any truthy value creates a draft, so a malformed request never publishes). `PUT /discussions/:discussionId/publish` takes no body and answers 200 w
... [22500 more characters]
````
</details>

**6. Bash** 
````
f=/root/.claude/projects/-work-bulletproof-react/34f36aca-4f54-45f7-a2a8-48042e1a8817/tool-results/bx6fuhnhy.txt; tail -c +25001 $f
````
<details><summary>result, 25544 chars</summary>

````
,"asserts":["more than 20 matching discussions: open ?q=..&sort=title&page=2 and assert box, select and rows","the link to page 3 has q, sort and page=3","the link to page 1 has q and sort and no page","following it shows page 1","with defaults the page 1 link has no query","calling the route clientLoader with that URL requests the same q, sort and page"]}],"constraints":["Today TablePagination (src/components/ui/table/pagination.tsx, shared) builds `?page=N` and drops other parameters. Its links must keep the current q and sort and omit `page` for page 1 (an empty relative link `to=\"\"` drops the whole query, which is correct only when nothing else is set). Its targets are otherwise unchanged (`Next` still goes to the last page).","The route clientLoader in src/app/routes/app/discussions/discussions.tsx prefetches with the same q, sort and page (DEC-DISC-URL)."],"links":{"depends_on":["DISC-SEARCH","DISC-SORT"]}}
## behaviors/DISC-MUTE-UI.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DISC-MUTE-UI","type":"behavior","title":"Mute and Unmute on the discussion page","expectation":"When a person clicks `Mute` or `Unmute` on a discussion's page, the discussion is muted or unmuted for them and the button offers the opposite.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx","asserts":["a USER mutes and unmutes a closed discussion, without a message or a question"]}],"constraints":["Shown to every role on every discussion page, drafts included. Both mutations invalidate all discussion queries (DEC-DISC-URL)."],"links":{"depends_on":["DISC-API-MUTE"]}}
## behaviors/DISC-PIN-UI.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DISC-PIN-UI","type":"behavior","title":"Admins pin and unpin from the list; everyone sees Pinned","expectation":"When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx","asserts":["admin: Pin on the oldest row moves it first, shows Pinned and Unpin","Unpin restores","with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no Pinned in that row","USER: sees Pinned in the pinned row and no Pin or Unpin button"]}],"constraints":["Columns: Title, Cre
... [23044 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/comments.ts testing/mocks/handlers/discussions.ts testing/mocks/utils.ts testing/mocks/db.ts types/api.ts
````
<details><summary>result, 27614 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  discussionClosed,
  findVisibleDiscussion,
  networkDelay,
  recordActivity,
  requireAuth,
  toPerson,
} from '../utils';

type CreateCommentBody = {
  body: string;
  discussionId: string;
};

export const commentsHandlers = [
  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const url = new URL(request.url);
      const discussionId = url.searchParams.get('discussionId') || '';
      const page = Number(url.searchParams.get('page') || 1);

      const total = db.comment.count({
        where: {
          discussionId: {
            equals: discussionId,
          },
        },
      });

      const totalPages = Math.ceil(total / 10);

      const discussion = db.discussion.findFirst({
        where: { id: { equals: discussionId } },
      });
      const teamId = discussion?.teamId ?? user?.teamId;

      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map(({ authorId, ...comment }) => ({
          ...comment,
          author: toPerson(authorId, teamId),
        }));
      return HttpResponse.json({
        data: comments,
        meta: {
          page,
          total,
          totalPages,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as CreateCommentBody;
      const discussion = findVisibleDiscussion(data.discussionId, user);
      if (!discussion) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
          { status: 404 },
        );
      }
      if (discussion.draft) {
        return HttpResponse.json(
          { message: 'You cannot comment on a draft' },
     
... [25114 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{api,components}/*.ts* features/discussions/components/{discussions-list,discussion-view,draft-badge,pin-discussion}.tsx app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 21944 chars</summary>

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
      // the discussion lists show the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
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
      // the discussion lists show the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteComment,
  });
};
import { infiniteQueryOptions, useInfiniteQuery } from '@
... [19444 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/users.tsx lib/authorization.tsx lib/auth.tsx features/users/api/delete-user.ts features/discussions/api/delete-discussion.ts testing/mocks/handlers/{index,users}.ts testing/test-utils.tsx testing/data-generators.ts
````
<details><summary>result, 26431 chars</summary>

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
          path: paths.app.activity.path,
          lazy: () =>
            import('./routes/app/activity').then(convert(queryClient)),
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
  const queryClient = useQueryCl
... [23931 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form,textarea}.tsx; cat app/routes/app/discussions/__tests__/discussion-former-member.test.tsx; head -80 testing/mocks/handlers/__tests__/activity.test.ts
````
<details><summary>result, 11946 chars</summary>

````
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

import { FormDirtyContext } from './dirty-context';
import { DiscardDialog } from './discard-dialog';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [isDirty, setIsDirty] = React.useState(false);
  const [isClosing, setIsClosing] = React.useState(false);

  const closeForGood = React.useCallback(() => {
    setIsClosing(false);
    close();
  }, [close]);

  // a sent form has nothing to lose
  React.useEffect(() => {
    if (isDone) {
      closeForGood();
    }
  }, [isDone, closeForGood]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          // Close button, X, Escape and a click outside all end up here
          if (isDirty) {
            setIsClosing(true);
          } else {
            close();
          }
        } else {
          open();
        }
      }}
    >
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <div>
            <FormDirtyContext.Provider value={setIsDirty}>
              {children}
            </FormDirtyContext.Provider>
          </div>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {submitButton}
        </DrawerFooter>
        {isDirty && (
          <DiscardDialog
            isClosing={isClosing}
            onDiscard={closeForGood}
            onKeepEditing={() => setIsClosing(false)}
          />
        )}
      </DrawerContent>
    </Drawer>
  );
};
import { zodResolver } from '@hookform/resolvers/zod';
import * as LabelPrimitive from '@radix-ui/react-label';
import { Slot } from '@radix-ui/react-slot';
import * 
... [9446 more characters]
````
</details>

I've read the graph and the code. Existing rules shape both features (closed discussions, activity entries, confirmations), so I'm writing the mock API first.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 20,110p src/testing/mocks/handlers/auth.ts; cat src/features/activity/components/activity-list.tsx src/features/activity/api/get-activity.ts src/app/routes/app/activity.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
````
<details><summary>result, 7733 chars</summary>

````
  teamId?: string;
  teamName?: string;
};

type LoginBody = {
  email: string;
  password: string;
};

export const authHandlers = [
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
import { ArchiveX } from 'lucide-react';
import { Navigate, useSearchParams } from 'react-router';

import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/type
... [5233 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/edit.py <<'EOF'
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)
    open(path, 'w').write(s)

p='testing/mocks/db.ts'
sub(p,"""    discussionId: String,
    createdAt: Date.now,
  },
  // what somebody did""","""    discussionId: String,
    // the answer of its discussion, at most one comment per discussion
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  // what somebody did""")
sub(p,"""    discussionId: String,
  },
};""","""    discussionId: String,
  },
  // one person telling the admins that something is wrong with a comment
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
};""")

p='types/api.ts'
sub(p,"""  muted: boolean;
}>;""","""  muted: boolean;
  // whether one of its comments is marked as the answer
  answered: boolean;
}>;""")
sub(p,"""  author: Person;
}>;

export type ActivityType""","""  author: Person;
  isAnswer: boolean;
}>;

export type Report = Entity<{
  reason: string;
  reportedBy: string;
  commentAuthor: string;
  commentBody: string;
  discussionId: string;
}>;

export type ActivityType""")
sub(p,"""  | 'comment_added'
  | 'comment_deleted';""","""  | 'comment_added'
  | 'comment_deleted'
  | 'answer_marked'
  | 'answer_unmarked';""")

p='features/activity/components/activity-list.tsx'
sub(p,"""  comment_deleted: 'deleted a comment on',
""","""  comment_deleted: 'deleted a comment on',
  answer_marked: 'marked an answer on',
  answer_unmarked: 'unmarked the answer on',
""")

p='testing/mocks/utils.ts'
sub(p,"""// every answer that holds a discussion says whether the caller muted it
export const withMuted = <T extends { id: string }>(""","""export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;

// every answer that holds a discussion says whether it is answered and whether
// the caller muted it
export const withState = <T extends { id: string }>(""")
sub(p,"""  muted: mutedDiscussionIds(user?.id).has(discussion.id),
});""","""  muted: mutedDiscussionIds(user?.id).has(discussion.id),
  answered: isAnswered(discussion.id),
});

export const deleteReportsOfComments = async (commentIds: string[]) => {
  db.report.deleteMany({ where: { commentId: { in: commentIds } } });
  await persistDb('report');
};""")

p='testing/mocks/handlers/discussions.ts'
s=open(p).read().replace('withMuted','withState')
open(p,'w').write(s)
sub(p,"""  findVisibleDiscussion,
  mutedDiscussionIds,""","""  findVisibleDiscussion,
  deleteReportsOfComments,
  isAnswered,
  mutedDiscussionIds,""")
sub(p,"""          muted: muted.has(discussion.id),
""","""          muted: muted.has(discussion.id),
          answered: isAnswered(discussion.id),
""")
... [24777 more characters]
````
<details><summary>result, 861 chars</summary>

````
 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/index.css
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/api/unmark-answer.ts
?? src/features/comments/components/answer-comment.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/reports.ts
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src/index.css
cat > src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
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
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const setup = async ({ comments = 2, ...extra }: Record<string, any> = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const starter = await createUser({ role: 'USER', teamId: admin.teamId });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const stranger = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: starter.id,
    ...extra,
  });
  const ids = Array.from(
    { length: comments },
    (_, i) =>
      db.comment.create({
        discussionId: id,
        authorId: member.id,
        body: `comment ${i}`,
        createdAt: i + 1,
      }).id,
  );
  await loginAsUser(admin);
  return { admin, starter, member, stranger, id, ids };
};

const page = async (id: string, n = 1) =>
  (await request('GET', `/comments?discussionId=${id}&page=${n}`)).body.data;

const marked = (id: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: id } } })
    .filter((comment) => comment.isAnswer)
    .map((comment) => comment.id);

const types = (id: string) =>
  db.activity
    .findMany({ where: { discussionId: { equals: id } } })
    .map((entry) => entry.type);

const answered = async (id: string) => {
  const single = (await request('GET', `/discussions/${id}`)).body.data;
  const list = (await request('GET', '/discussions')).body.data;
  return [single.answered, list.find((d: any) => d.id === id).answered];
};

test('the answer is replaced, leads the first page and can be unmarked', async () => {
  const { id, ids } = await setup({ comments: 12 });
  expect(await answered(id)).toEqual([false, false]);
  expect((await page(id))[0].isAnswer).toBe(false);

  await request('PUT', `/comments/${ids[1]}/answer`);
  const put = await request('PUT', `/comments/${ids[11]}/answer`);

  expect(put.status).toBe(200);
  expect(put.body.isAnswer).toBe(true);
  expect(marked(id)).toEqual([ids[11]]);
  const first = await page(id);
  expect(first.map((c: any) => c.id)).toEqual([ids[11], ...ids.slice(0, 9)]);
  expect((await page(id, 2)).map((c: any) => c.id)).toEqual(ids.slice(9, 11));
  expect(await answered(id)).toEqual([true, true]);

  // unmarking a comment that is not the answer leaves the answer alone
  await request('DELETE', `/comments/${ids[0]}/answer`);
  expect(marked(id)).toEqual([ids[11]]);
  await request('PUT', `/comments/${ids[11]}/answer`);
  await request('DELETE', `/comments/${
... [16535 more characters]
````
<details><summary>result, 2682 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussions-answered.test.tsx  (1 test) 856ms
   ✓ only answered discussions say Answered in their row 854ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1164ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1163ms
 ✓ src/utils/__tests__/format-date.test.ts  (1 test) 13ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 18ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-former-member.test.tsx  (2 tests) 1759ms
   ✓ a ADMIN sees people who left as Former member 909ms
   ✓ a USER sees people who left as Former member 849ms
 ✓ src/testing/mocks/__tests__/keep-mocking.test.ts  (1 test) 4ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 1477ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 1476ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 104ms
 ✓ src/utils/__tests__/format.test.ts  (1 test) 3ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/testing/mocks/handlers/__tests__/answers.test.ts > signed out is 401
AssertionError: expected 404 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 404

 ❯ src/testing/mocks/handlers/__tests__/answers.test.ts:122:22
    120| test('signed out is 401', async () => {
    121|   const res = await request('PUT', '/comments/none/answer');
    122|   expect(res.status).toBe(401);
       |                      ^
    123| });
    124| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > signed out is 401
AssertionError: expected 403 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 403

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:130:53
    128| 
    129| test('signed out is 401', async () => {
    130|   expect((await request('GET', '/reports')).status).toBe(401);
       |                                                     ^
    131|   expect((await report('x')).status).toBe(401);
    132|   expect((await request('DELETE', '/reports/x')).status).toBe(401);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯

 Test Files  2 failed | 41 passed (43)
      Tests  2 failed | 164 passed (166)
   Start at  08:04:35
   Duration  73.26s (transform 2.02s, setup 25.61s, collect 27.25s, tests 132.40s, environment 18.69s, prepare 3.97s)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
  2:1  error  `@/utils/for
... [182 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
for f in ['answers','reports']:
    p=f'src/testing/mocks/handlers/__tests__/{f}.test.ts'
    s=open(p).read()
    s=s.replace("import { env }","import Cookies from 'js-cookie';\n\nimport { env }",1)
    s=s.replace("import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
    s=s.replace("test('signed out is 401', async () => {\n","test('signed out is 401', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
    open(p,'w').write(s)
EOF
npx eslint --fix src >/dev/null; npx prettier --write "src/**/__tests__/*.ts*" >/dev/null; git checkout -q src/index.css; yarn -s vitest run src/testing/mocks/handlers 2>&1 | tail -6; yarn -s check-types; yarn -s lint
````
<details><summary>result, 189 chars</summary>

````
 Test Files  9 passed (9)
      Tests  61 passed (61)
   Start at  08:06:48
   Duration  25.07s (transform 773ms, setup 6.13s, collect 5.64s, tests 53.51s, environment 3.90s, prepare 872ms)
````
</details>

Code, tests, types and lint pass. Now the spec graph.


**15. Bash** 
````
cd /work/bulletproof-react; ursus new --help; ursus link --help | head -20
````
<details><summary>result, 1397 chars</summary>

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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
Add a link: `ursus link FROM depends_on TO`

Usage: ursus link [OPTIONS] <FROM> <EDGE> <TO>

Arguments:
  <FROM>  
  <EDGE>  
  <TO>    

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/graph.py <<'EOF'
import json, subprocess, glob
def run(*a):
    r = subprocess.run(['ursus', *a], capture_output=True, text=True)
    if r.returncode: raise SystemExit(f'{a}: {r.stdout}{r.stderr}')
def load(i):
    p = glob.glob(f'specgraph/nodes/*/{i}.json')[0]
    return p, json.load(open(p))
def save(p, n):
    json.dump(n, open(p, 'w'), indent=2, ensure_ascii=False); open(p,'a').write('\n')

A = 'cd apps/react-vite && yarn vitest run '
H = A + 'src/testing/mocks/handlers/__tests__/'
R = A + 'src/app/routes/app/'

def new(ty, i, title, parent, cmd, asserts=(), constraints=None, links=(), **kw):
    args = ['new', ty, i, '--title', title, '--parent', parent, '--verification', cmd]
    for a in asserts: args += ['--assert', a]
    for k, v in kw.items(): args += ['--' + k, v]
    run(*args)
    if constraints:
        p, n = load(i); n['constraints'] = constraints; save(p, n)

run('new','feature','REPORT','--title','Reporting comments','--description','People report comments of others to the admins of their team, in apps/react-vite including the mocked API.')

new('domain','DOM-DISC-ANSWER','Answer of a discussion','DISC', H+'answers.test.ts',
    statement="A comment can be marked as the answer of its discussion; a discussion has at most one answer, and is answered while it has one. The person who started the discussion and the admins of its team can mark and unmark it, nobody else. Marking another comment replaces the answer. Deleting the answer leaves the discussion unanswered. Marking and unmarking change the discussion: they are refused while it is closed (DOM-DISC-CLOSED) and are activity (POL-ACT-RECORD). Decided for the owner: the person who started it may mark their own comment too.")
new('api_contract','API-DISC-ANSWER','Answer endpoints','DISC', H+'answers.test.ts',
    statement="`PUT {API_URL}/comments/:id/answer` marks the comment and unmarks any other of its discussion; `DELETE` on the same URL unmarks that comment and no other; no body; 200 with the comment. Repeating changes nothing. Refusals, in this order: 401 signed out; 404 `Comment not found` when there is no such comment in a discussion visible to the caller; 403 for who is neither an admin nor the person who started the discussion; 409 `Discussion is closed`. Every comment in an answer of GET /comments has `isAnswer` (false by default, so stored mock data loads unmarked). GET /comments gives the answer first on page 1 and the other comments in their order after it, across pages. Every answer that holds a discussion has `answered: boolean`.")
new('behavior','DISC-API-ANSWER','The API keeps one answer per discussion','DISC', H+'answers.test.ts',
    ['marking replaces the answer of that discussion only; unmarking a comment that is not the answer changes nothing; both repeatable','the answer is first on page 1 and no comment is lost or doubled across pages','get and list say answered; deleting the answer ends it','the starter and admins
... [8413 more characters]
````
<details><summary>result, 951 chars</summary>

````
('new', 'behavior', 'DISC-API-ANSWER', '--title', 'The API keeps one answer per discussion', '--parent', 'DISC', '--verification', 'cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts', '--assert', 'marking replaces the answer of that discussion only; unmarking a comment that is not the answer changes nothing; both repeatable', '--assert', 'the answer is first on page 1 and no comment is lost or doubled across pages', '--assert', 'get and list say answered; deleting the answer ends it', '--assert', 'the starter and admins may; another USER is 403, another team 404, signed out 401', '--assert', 'a closed discussion is 409 and keeps its answer', '--assert', 'POST /comments cannot set isAnswer or authorId'): error: not a valid behavior node:
  : "expectation" is a required property

Changed: REPORT, DOM-DISC-ANSWER, API-DISC-ANSWER
Changed only in what binds no other node: DISC
Nothing else is reached.
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react; python3 -I - <<'EOF'
s=open('/tmp/graph.py').read()
import re
a=s.index("run('new','feature'"); b=s.index("new('behavior','DISC-API-ANSWER'")
s=s[:a]+s[b:]
s=s.replace("""['marking replaces""","""['marking replaces""")
s=s.replace("""anything else would let a comment mark itself as the answer or claim another author."])""","""anything else would let a comment mark itself as the answer or claim another author."],
    expectation="When a client marks or unmarks a comment, the mocked API answers as DOM-DISC-ANSWER and API-DISC-ANSWER say.")""")
s=s.replace("""could make themselves an admin and read the reports."])""","""could make themselves an admin and read the reports."],
    expectation="When a client sends, lists or removes reports, the mocked API answers as DOM-REPORT and API-REPORT say.")""")
s=s.replace("sub('DISC-PIN-UI' ,'title','','')\n","")
open('/tmp/graph2.py','w').write(s)
EOF
python3 -I /tmp/graph2.py && ursus fmt && ursus check --strict; ursus affected --since HEAD
````
<details><summary>result, 4680 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DISC, POL-DISC-CODE, API-DISC-LIST, POL-SUCCESS-MSG, DOM-DISC-CLOSED, API-DISC-CLOSE, POL-COUNTS, POL-CONFIRM, POL-FORMER-MEMBER, POL-ACT-RECORD, POL-TIMES, ACT-PAGE, REPORT, DOM-DISC-ANSWER, API-DISC-ANSWER, DISC-API-ANSWER, DISC-ANSWER-UI, DOM-REPORT, API-REPORT, REPORT-API, REPORT-SEND, REPORT-PAGE
Changed only in what binds no other node: DISC-CLOSE-UI, ACT-API

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-API-CLOSE	The API closes discussions and keeps closed ones unchanged	via DOM-DISC-CLOSED, API-DISC-CLOSE

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-DRAFT-SIGNIN, FORMS, FORMS-DISCARD, TEAM, DISC-API-CLOSE, DISC-COMMENT-COUNT, TEAM-FORMER-MEMBER, ACT, POL-MUTE-QUIET, API-ACT-LIST, API-DISC-MUTE, DISC-API-MUTE, DISC-MUTE-UI
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-SUCCESS-MSG	No new success messages	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-DRAFT-SIGNIN, FORMS, FORMS-DISCARD, TEAM, DISC-API-CLOSE, DISC-COMMENT-COUNT, TEAM-FORMER-MEMBER, ACT, POL-MUTE-QUIET, API-ACT-LIST, API-DISC-MUTE, DISC-API-MUTE, DISC-MUTE-UI
DOM-DISC-CLOSED	Closed discussion	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-DRAFT-SIGNIN, DISC-API-CLOSE, DISC-COMMENT-COUNT
POL-COUNTS	Numbers of things are shown up to 99	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN,
... [2180 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react; python3 -I - <<'EOF'
import json
def edit(path, fn):
    n=json.load(open(path)); fn(n); open(path,'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def close(n):
    v=n['verification'][0]; v['command']+=' src/testing/mocks/handlers/__tests__/answers.test.ts'; v['asserts'].append('marking and unmarking an answer on a closed one is 409 and changes nothing')
edit('specgraph/nodes/behaviors/DISC-API-CLOSE.json', close)
def pin(n):
    n['constraints']=[c.replace('the accessible name of a published row is','the accessible name of a published row without marks such as `Closed` or `Answered` is') for c in n['constraints']]
edit('specgraph/nodes/behaviors/DISC-PIN-UI.json', pin)
EOF
ursus fmt; ursus check --strict
cd apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
M=[
 (H+'comments.ts',"          discussionId: { equals: discussion.id },\n          isAnswer","          isAnswer",'answers'),
 (H+'comments.ts',".sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))","",'answers'),
 (H+'comments.ts',"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",'answers'),
 (H+'comments.ts',"if (discussion.closed) {\n      return discussionClosed();\n    }\n    const {","const {",'answers'),
 (H+'comments.ts',"body: data.body,","...data,",'answers'),
 (H+'comments.ts',"await deleteReportsOfComments([result.id]);","",'reports'),
 (H+'comments.ts',"if (result) {\n          await deleteReportsOfComments([result.id]);","if (true) {\n          await deleteReportsOfComments([commentId]);",'reports'),
 (H+'discussions.ts',"await deleteReportsOfComments(","await (async (_: string[]) => _)(",'reports'),
 (H+'reports.ts',".reverse()\n        .sort((a, b) => b.createdAt - a.createdAt)","",'reports'),
 (H+'reports.ts',"found.comment.authorId === user?.id","false",'reports'),
 (H+'reports.ts',"!report || !findComment(report.commentId, user)","!report",'reports'),
 (H+'reports.ts',"typeof data.reason === 'string' ? data.reason.trim() : undefined","data.reason",'reports'),
 (H+'users.ts',"data: { email, firstName, lastName, bio },","data: { email, firstName, lastName, bio, role: 'ADMIN' },",'reports'),
 ('src/app/routes/app/discussions/discussion.tsx',"discussion.author.id === user.data?.id","false",'discussion-answer'),
 ('src/app/routes/app/discussions/discussion.tsx',"comment.author.id !== user.data?.id && (","true && (",'discussion-report'),
 ('src/features/comments/components/comments-list.tsx',"canMarkAnswer && !isClosed","canMarkAnswer",'discussion-answer'),
]
for f,a,b,t in M:
    s=open(f).read()
    assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','-s','vitest','run',t],capture_output=True)
    open(f,'w').write(s)
    print('CAUGHT' if r.returncode else 'SURVIVED',t,a[:60].replace('\n',' '))
EOF
timeout 590 python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 3689 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
CAUGHT answers           discussionId: { equals: discussion.id },          
CAUGHT answers .sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))
CAUGHT answers user?.role !== 'ADMIN' && discussion.authorId !== user?.id
CAUGHT answers if (discussion.closed) {       return discussionClosed();   
CAUGHT answers body: data.body,
CAUGHT reports await deleteReportsOfComments([result.id]);
CAUGHT reports if (result) {           await deleteReportsOfComments([resul
CAUGHT reports await deleteReportsOfComments(
SURVIVED reports .reverse()         .sort((a, b) => b.createdAt - a.createdAt
CAUGHT reports found.comment.authorId === user?.id
CAUGHT reports !report || !findComment(report.commentId, user)
CAUGHT reports typeof data.reason === 'string' ? data.reason.trim() : undef
CAUGHT reports data: { email, firstName, lastName, bio },
CAUGHT discussion-answer discussion.author.id === user.data?.id
CAUGHT discussion-report comment.author.id !== user.data?.id && (
CAUGHT discussion-answer canMarkAnswer && !isClosed
 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-CLOSE.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/ACT-API.json
 M ../../specgraph/nodes/behaviors/ACT-PAGE.json
 M ../../specgraph/nodes/behaviors/DISC-API-CLOSE.json
 M ../../specgraph/nodes/behaviors/DISC-CLOSE-UI.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-CLOSED.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/policies/POL-ACT-RECORD.json
 M ../../specgraph/nodes/policies/POL-CONFIRM.json
 M ../../specgraph/nodes/policies/POL-COUNTS.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-FORMER-MEMBER.json
 M ../../specgraph/nodes/policies/POL-SUCCESS-MSG.json
 M ../../sp
... [1189 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat >> src/testing/mocks/handlers/__tests__/reports.test.ts <<'EOF'

test('newest first, also in closed discussions, muted or reported twice', async () => {
  const { admin, reporter, id, comment } = await setup();
  const commentId = comment();
  db.discussion.update({
    where: { id: { equals: id } },
    data: { closed: true },
  });
  db.mute.create({ userId: admin.id, discussionId: id });
  const add = (reason: string, createdAt: number) =>
    db.report.create({
      commentId,
      reporterId: reporter.id,
      reason,
      createdAt,
    });
  add('middle', 2);
  add('newest', 3);
  add('oldest', 1);
  await loginAsUser(reporter);
  expect((await report(commentId, 'again')).status).toBe(200);
  expect((await report(commentId, 'and again')).status).toBe(200);

  await loginAsUser(admin);
  const reasons = (await listed()).map((r: any) => r.reason);

  expect(reasons).toEqual([
    'and again',
    'again',
    'newest',
    'middle',
    'oldest',
  ]);
});
EOF
cat src/app/routes/app/__tests__/activity.test.tsx | head -60
````
<details><summary>result, 1647 chars</summary>

````
import { DashboardLayout } from '@/components/layouts';
import { paths } from '@/config/paths';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import ActivityRoute from '../activity';

const PATH = '/app/activity';

const setup = async (count: number, url = PATH) => {
  const user = await createUser({
    role: 'USER',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const discussion = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
  });
  const start = new Date(2024, 0, 1, 14, 5).getTime();
  for (let i = 0; i < count; i++) {
    db.activity.create({
      type: i === count - 1 ? 'comment_added' : 'discussion_edited',
      discussionId: discussion.id,
      actorId: user.id,
      createdAt: start + i * 60_000,
    });
  }
  const utils = await renderApp(<ActivityRoute />, {
    user,
    path: PATH,
    url,
    routes: [{ path: '/', element: <p>Home page</p> }],
  });
  return { ...utils, discussionId: discussion.id as string };
};

const items = () =>
  within(screen.getByRole('list', { name: 'activity' })).getAllByRole(
    'listitem',
  );

test('says who did what in which discussion and when, with a link', async () => {
  const { discussionId } = await setup(2);

  await screen.findByRole('list', { name: 'activity' });

  expect(items()[0]).toHaveTextContent('Ann Lee commented on Summer party');
  expect(items()[0]).toHaveTextContent('1 Jan 2024, 14:06');
  expect(items()[1]).toHaveTextContent('Ann Lee edited Summer party');
  expect(
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat >> src/app/routes/app/__tests__/activity.test.tsx <<'EOF'

test('says who marked and unmarked an answer', async () => {
  const user = await createUser({ firstName: 'Ann', lastName: 'Lee' });
  const { id } = await createDiscussion({
    title: 'Which date?',
    teamId: user.teamId,
    authorId: user.id,
  });
  ['answer_marked', 'answer_unmarked'].forEach((type, i) =>
    db.activity.create({
      type,
      discussionId: id,
      actorId: user.id,
      createdAt: i + 1,
    }),
  );

  await renderApp(<ActivityRoute />, { user, path: PATH, url: PATH });
  await screen.findByRole('list', { name: 'activity' });

  expect(items()[0]).toHaveTextContent(
    'Ann Lee unmarked the answer on Which date?',
  );
  expect(items()[1]).toHaveTextContent(
    'Ann Lee marked an answer on Which date?',
  );
});
EOF
python3 -I - <<'EOF'
import json
def edit(path, fn):
    n=json.load(open(path)); fn(n); open(path,'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
B='../../specgraph/nodes/behaviors/'
def page(n):
    n['verification'][0]['asserts'].append('marking and unmarking an answer read `marked an answer on` and `unmarked the answer on`')
edit(B+'ACT-PAGE.json', page)
def api(n):
    n['verification'][0]['asserts'].append('reports are newest first; a muted or closed discussion\'s reports are accepted and listed; a repeated report is listed too')
edit(B+'REPORT-API.json', api)
EOF
npx prettier --write "src/**/__tests__/*.ts*" >/dev/null; git checkout -q src/index.css; ursus fmt; ursus check --strict
python3 -I - <<'EOF'
import subprocess
s=open('/tmp/mut.py').read()
a=s.index('M=['); b=s.index(']\nfor f,a,b,t')
H='src/testing/mocks/handlers/'
s=s[:a]+'''M=[(H+'reports.ts',".reverse()\\n        .sort((a, b) => b.createdAt - a.createdAt)","",'reports'),
('src/features/activity/components/activity-list.tsx',"'marked an answer on'","'x'",'activity.test.tsx'),
'''+s[b:]
open('/tmp/mut2.py','w').write(s)
EOF
python3 -I /tmp/mut2.py
cat > /tmp/smoke.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME });
  const p = await b.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  const base = 'http://localhost:3000';
  await p.goto(base + '/auth/register');
  await p.getByLabel('First Name').fill('Ada'); await p.getByLabel('Last Name').fill('Min');
  await p.getByLabel('Email Address').fill('ada@example.com'); await p.getByLabel('Password').fill('password1');
  await p.getByLabel('Team Name').fill('T'); await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForURL('**/app**');
  await p.getByRole('link', { name: 'Discussions' }).first().click();
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Title').fill('Q'); await p.getByLabel('Body').fill('b');
  await p.ge
... [1195 more characters]
````
<details><summary>result, 180 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
CAUGHT reports .reverse()         .sort((a, b) => b.createdAt - a.createdAt
CAUGHT activity.test.tsx 'marked an answer on'
.env
ok []
````
</details>

The app works in a real browser and the deliberately broken versions are caught. I'll look at the screenshot, run the full checks once more and commit.


**21. Read** 
````
{
 "file_path": "/tmp/discussion.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git status --short --ignored . | grep -v '^ M\|??' | head; yarn -s vitest run 2>&1 | tail -6; yarn -s check-types && echo TYPES-OK; yarn -s lint && echo LINT-OK; npx prettier --check src; ursus context REPORT DOM-DISC-ANSWER DISC-ANSWER-UI | grep -c . 
````
<details><summary>result, 374 chars</summary>

````
!! .env
!! e2e/.auth/
!! node_modules/

 Test Files  43 passed (43)
      Tests  168 passed (168)
   Start at  08:12:05
   Duration  95.34s (transform 2.90s, setup 43.86s, collect 42.15s, tests 149.97s, environment 27.46s, prepare 5.75s)

TYPES-OK
LINT-OK
Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
124
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts; ls node_modules/.bin/playwright; cp -r e2e/.auth /tmp/auth.bak; ls -a; 
````
<details><summary>result, 1977 chars</summary>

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
node_modules/.bin/playwright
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
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'line', outputDir: '/tmp/pw-out', projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })) };
EOF
timeout 250 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | tail -30; rm tmp-pw.config.ts; git status --short --ignored . | grep -v '^ M\|??'
````
<details><summary>result, 538 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (29.4s)
!! .env
!! e2e/.auth/
!! node_modules/
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react; cp -r /tmp/auth.bak/. apps/react-vite/e2e/.auth/
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor, guess:** "Done" removes a report for good; the request does not mention a question, but POL-CONFIRM requires one for anything irreversible. Added the dialog. "Send report" does not ask again.
- **minor, guess:** POL-SUCCESS-MSG forbids a new success message, so a sent report is confirmed only by the form closing.
- **minor, guess:** the request is silent on closed discussions. DOM-DISC-CLOSED ("nothing in it changes") made marking an answer a 409; reporting stays possible.
- **minor, guess:** POL-MUTE-QUIET could be read as hiding reports from an admin who muted the discussion. Decided it does not and wrote that into DOM-REPORT.
- **minor, repo:** `PATCH /users/profile` stored any field (also `role`, `teamId`), and `POST /comments` spread the whole body (author could be forged). Both would undermine the new rules; restricted both.
- **minor, repo:** the graph (DISC-PIN-UI) stated an accessible row name that already did not hold for rows marked `Closed`. Reworded.
- **minor, ursus:** `ursus new behavior` refused for a missing `--expectation`; the skill points to `ursus new --help` for per-type required flags, but the help does not mark any. Wanted: the required flags per type in the help. Added the flag and reran.
- **minor, ursus:** linking existing policies to a new feature makes `ursus affected` list every node each policy binds (dozens), which buries the two nodes that needed reading.
- **minor, repo:** `prettier --write src` rewrites the already unformatted `src/index.css`; restored it.
- **minor, repo:** the auth cookie survives between tests of one file, so "signed out" tests have to remove it.
EOF
git add -A; git status --short | grep -v 'src/\|specgraph'
git commit -q -F - <<'EOF'
Add comment answers and comment reports

The person who started a discussion, and admins, can mark one comment as
the answer. It leads the comments and the list says Answered. Everyone can
report another person's comment; admins read and remove the open reports on
the new Reports page.

Also restrict PATCH /users/profile and POST /comments to their own fields:
a chosen role or team would have opened the reports to anyone.

Open decisions:
- Closed discussion: marking/unmarking an answer is refused (409), not allowed (DOM-DISC-ANSWER)
- Closed discussion: comments can still be reported, not refused (DOM-REPORT)
- Answer changes are activity entries, not silent (POL-ACT-RECORD)
- The starter may mark their own comment, not only others' (DOM-DISC-ANSWER)
- "Done" asks first, not at once (POL-CONFIRM)
- "Send report" does not ask again (REPORT-SEND)
- No success message after a report, not a confirmation toast (REPORT-SEND)
- Muting does not hide reports from an admin (DOM-REPORT)
- Admins also see reports about their own comments, not only others (DOM-REPORT)
- A person may report a comment repeatedly, not once (DOM-REPORT)
- Re
... [310 more characters]
````
<details><summary>result, 251 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/policies/POL-SUCCESS-MSG.json      |   3 +-
 specgraph/nodes/policies/POL-TIMES.json            |   3 +-
 60 files changed, 1711 insertions(+), 56 deletions(-)
````
</details>

Both features are built in `apps/react-vite`, including the mocked API, with the spec graph updated, in one commit.

**What you get**
- **Answers:** "Mark as answer" and "Unmark answer" for the person who started the discussion and for admins. The answer leads the comments and says "Answer", and the list row says "Answered".
- **Reports:** "Report" on other people's comments, with a reason form. Admins get a "Reports" page with "Done". Deleting a comment or its discussion removes its reports.

**What I decided for you**
- **Closed discussions:** the answer can't be marked or unmarked, because nothing in a closed discussion may change. Comments there can still be reported.
- **Activity:** marking and unmarking an answer appear there. Reports never do, so they stay confidential.
- **"Done":** it asks first, because the project requires that for anything that can't be undone. "Send report" doesn't ask again.
- **After sending a report:** the form just closes, because the project forbids new success messages.
- **Admins:** they see reports even for discussions they muted, and reports about their own comments, including who reported them. If the reported admin shouldn't see those, that needs changing.
- **Details:** you can't report your own comment, the same comment can be reported twice, and the starter can mark their own comment as the answer. Reports are listed newest first, without pages.

**Two holes I closed along the way**
- Anyone could make themselves an admin, or switch teams, through the profile update, and then read reports.
- A new comment could be posted under someone else's name.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 168 of 168 passed |
| `yarn check-types`, `yarn lint` | clean |
| Playwright end-to-end tests | 3 of 3 passed |
| `ursus check --strict`, `ursus sync` | ok |
| Browser walk-through | marking an answer survived a reload, and the empty Reports page opened |

I also broke key rules in the code on purpose to confirm the tests notice. The one gap this showed, report ordering, now has a test.

`prettier --check` still flags `src/index.css`, which I didn't change. The work log is at `/work/handoff/worklog.md`.
