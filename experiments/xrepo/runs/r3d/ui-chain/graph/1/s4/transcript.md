# 1 / s4


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls . specgraph apps/react-vite /opt/ursus/docs; git log --oneline|head -5; git status --short; ursus --help
````
<details><summary>result, 17569 chars</summary>

````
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
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [15069 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 14524 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACT [feature]: Activity
    ACTIVITY-API [behavior]: The mocked API records and lists activity
    ACTIVITY-UI [behavior]: The Activity page says who did what, where and when
    API-ACTIVITY [api_contract]: GET /activity
    POL-ACTIVITY [policy]: Whatever is done in a discussion shows up in the activity
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and protects closed discussions
    CLOSE-UI [behavior]: Admins close and reopen a discussion on its page
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COUNT [behavior]: The list shows how many comments each discussion has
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
    API-DRAFT [api_contract]: Drafts in the API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts private and publishes them
    DRAFT-UI [behavior]: Saving, recognising and publishing a draft
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  MUTE [feature]: Muted discussions
    API-MUTE [api_contract]: Mute and unmute endpoints
    MUTE-API [behavior]: The mocked API mutes discussions per person
    MUTE-UI [behavior]: Everyone mutes and unmutes a discussion on its page
    POL-MUTE [policy]: A muted discussion does not make itself heard
  POL-SUCCESS-MSG [policy]: No new
... [12024 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e generators __mocks__ | tr '\n' ' '; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/59233f3e-bd95-45d2-b0aa-58a906c2e1cd/tool-results/bqsa8ty2z.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e generators __mocks__ | tr '\n' ' '
````
<details><summary>result, 7932 chars</summary>

````
__mocks__/vitest-env.d.ts __mocks__/zustand.ts e2e/.eslintrc.cjs e2e/tests/auth.setup.ts e2e/tests/profile.spec.ts e2e/tests/smoke.spec.ts generators/component/component.stories.tsx.hbs generators/component/component.tsx.hbs generators/component/index.cjs generators/component/index.ts.hbs src/app/index.tsx src/app/provider.tsx src/app/router.tsx src/app/routes/app/__tests__/activity.test.tsx src/app/routes/app/activity.tsx src/app/routes/app/dashboard.tsx src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx src/app/routes/app/discussions/__tests__/discussion-former-member.test.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx src/app/routes/app/discussions/__tests__/discussions-links.test.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx src/app/routes/app/discussions/__tests__/discussions-search.test.tsx src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx src/app/routes/app/discussions/__tests__/discussions.test.tsx src/app/routes/app/discussions/discussion.tsx src/app/routes/app/discussions/discussions.tsx src/app/routes/app/profile.tsx src/app/routes/app/root.tsx src/app/routes/app/users.tsx src/app/routes/auth/login.tsx src/app/routes/auth/register.tsx src/app/routes/landing.tsx src/app/routes/not-found.tsx src/assets/logo.svg src/components/errors/main.tsx src/components/layouts/auth-layout.tsx src/components/layouts/content-layout.tsx src/components/layouts/dashboard-layout.tsx src/components/layouts/index.ts src/components/seo/__tests__/head.test.tsx src/components/seo/head.tsx src/components/seo/index.ts src/components/ui/button/button.stories.tsx src/components/ui/button/button.tsx src/components/ui/button/index.ts src/components/ui/date-time/__tests__/date-time.test.tsx src/components/ui/date-time/date-time.tsx src/components/ui/date-time/index.ts src/components/ui/dialog/__tests__/dialog.test.tsx src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/components/ui/dialog
... [5432 more characters]
````
</details>

**5. Bash** 
````
cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 18446 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents run the CLI and need not open the JSON files: `ursus new` and `ursus edit` write nodes, `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented. A request for something new has no node yet: [write it into the graph](#change-the-graph) before the code, in the same commit. Only then can `ursus context` say which rules bind it.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) with the rules on them, and its `depends_on` targets with the contracts these fulfil;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints all of this in one call; read it to the end, since the rules come after the nodes. If the code may lack some of what these depend on, `--basis` prints that in full too. To find the nodes first, `ursus context --outline` prints only titles and the rules that bind there, for the whole graph or a feature.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code, after looking for a way that satisfies both ([When a request meets a rule](#when-a-request-meets-a-rule)).
4. **Verify** with `ursus context ID... --checks`: run every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a chec
... [15946 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ursus context POL-DISC-CODE CLOSE-UI DRAFT-API DISC-COUNT API-MUTE ACTIVITY-API --checks | head -c 0; ursus context API-CLOSE CLOSE-UI DISC-COUNT API-ACTIVITY ACTIVITY-API API-DRAFT
````
<details><summary>result, 13601 chars</summary>

````
# API-CLOSE [api_contract]: Close and reopen endpoints

Every discussion in an answer has `closed: boolean`, false when created; create and edit requests cannot set it. PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; success is 200 with the discussion, and closing a closed one or reopening an open one changes nothing. Refusals: 401 when not signed in, 404 `Discussion not found` when the caller cannot see the id, 403 for a signed-in non-admin who can, 400 `A draft cannot be closed` for closing a draft. A change that POL-CLOSED forbids gives 409 to whoever can see the discussion, before any check of their role; anyone else is answered as for an id that does not exist, and nothing changes.

Rules: the shared ones
In: CLOSE

# CLOSE-UI [behavior]: Admins close and reopen a discussion on its page

The page of a published discussion has for admins the button 'Close discussion', or 'Reopen discussion' when it is closed; the list has the word 'Closed' in the row of a closed one. On a closed discussion there is no 'Update Discussion', 'Create Comment' or 'Delete Comment'; its comments stay readable.
- Decided for the owner: closing and reopening take one click without a dialog, as each undoes the other. A draft cannot be closed. No message reports success.
- A form that is already open when the discussion turns out to be closed stays open with its text (POL-UNSAVED).

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE
Depends on: CLOSE-API

# DISC-COUNT [behavior]: The list shows how many comments each discussion has

Each row of the discussion list shows the number of comments of that discussion, also when it is 0; the number is current after a comment was added or deleted.

Rules: the shared ones
In: DISC
Depends on: DISC-LINKS

# API-ACTIVITY [api_contract]: GET /activity

GET {API_URL}/activity?page=N answers a signed-in user 200 `{ data, meta: { page, total, totalPages } }`, 401 otherwise. data holds the entries of the discussions of the caller's team that they can see and have not muted, newest first, 20 per page. An entry is `{ id, type, actorName, discussionId, discussionTitle, createdAt }`; type is one of discussion_created, discussion_edited, discussion_closed, discussion_reopened, discussion_pinned, discussion_unpinned, comment_added, comment_deleted; actorName is first and last name. page is a positive integer, anything else means 1; total counts all the caller's entries, and a page past the end has 
... [11101 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,discussions}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 28427 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  CLOSED_MESSAGE,
  findAuthor,
  findVisibleDiscussion,
  omitAuthorId,
  networkDelay,
  recordActivity,
  requireAuth,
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

      // comments of a deleted discussion are read as the caller's team's
      const teamId =
        db.discussion.findFirst({
          where: { id: { equals: discussionId } },
        })?.teamId ?? user?.teamId;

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
          author: findAuthor(authorId, teamId),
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
      const discussion = findVisibleDiscussion(user, data.discussionId);
      if (!discussion) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
          { status: 404 },
        );
      }
      if (discussion.draft) {
        return HttpResponse.
... [25927 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/*.ts* app/routes/app/discussions/discussion.tsx features/discussions/components/{discussion-view,discussions-list,close-discussion}.tsx
````
<details><summary>result, 21984 chars</summary>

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
... [19484 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/router.tsx config/paths.ts lib/authorization.tsx lib/auth.tsx lib/api-client.ts lib/react-query.ts app/routes/app/users.tsx
````
<details><summary>result, 17720 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import { Home, PanelLeft, Folder, Users, User2, Activity } from 'lucide-react';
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
      navigate(paths.auth.login.getHref(location.pathname));
      // what one person has loaded (e.g. their drafts) is not for the next one;
      // the user query stays, signing out has just emptied it
      queryClient.removeQueries({
   
... [15220 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form,textarea}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx testing/test-utils.tsx testing/data-generators.ts testing/mocks/handlers/{users,activity,index}.ts app/routes/app/discussions/__tests__/discussion-closed.test.tsx
````
<details><summary>result, 25952 chars</summary>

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

import { DiscardChangesGuard } from './discard-changes-guard';
import { FormDirtyContext } from './form-dirty-context';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  // false takes the trigger away; a form that is already open stays
  isOffered?: boolean;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
  isOffered = true,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();
  const [isDirty, setIsDirty] = React.useState(false);
  const [isCloseRequested, setIsCloseRequested] = React.useState(false);

  // closes without asking: the form was sent or its changes were discarded
  const dismiss = React.useCallback(() => {
    setIsCloseRequested(false);
    close();
  }, [close]);

  React.useEffect(() => {
    if (isDone) {
      dismiss();
    }
  }, [isDone, dismiss]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          if (isDirty) {
            setIsCloseRequested(true);
          } else {
            close();
          }
        } else {
          open();
        }
      }}
    >
      {isOffered && <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>}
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
        <DiscardChangesGuard
          isDirty={isDirty}
          isCloseRequested={isCloseRequested}
          onKeepEditing={() => setIsCloseRequested(false)}
          onDiscard={dismiss}
        />
      </DrawerContent>
    </Drawer>
  );
};
import { zodResolver } from '@hookfo
... [23452 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/*/*.ts* features/discussions/api/{get-discussion,close-discussion}.ts components/ui/table/table.tsx; grep -n "" testing/mocks/index.ts testing/setup-tests.ts | head -40; sed -n 1,40p testing/mocks/handlers/__tests__/mute.test.ts; grep -rn "toEqual\|keys(" testing/mocks app/routes/app/__tests__ | head -20; ursus show ACTIVITY-UI POL-ACTIVITY ACT | head -60; ursus context ACTIVITY-UI ACTIVITY-API --checks | head -30; cd ..; npx --no-install prettier --version
````
<details><summary>result, 18839 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { ActivityEntry, Meta } from '@/types/api';

export const getActivity = ({
  page,
}: {
  page: number;
}): Promise<{ data: ActivityEntry[]; meta: Meta }> => {
  return api.get(`/activity`, { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
    // others act at any time: every visit asks again and shows nothing old
    staleTime: 0,
    gcTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { ArchiveX } from 'lucide-react';
import { Navigate, useSearchParams } from 'react-router';

import { DateTime } from '@/components/ui/date-time';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/types/api';

import { useActivity } from '../api/get-activity';

const DID: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  discussion_closed: 'closed',
  discussion_reopened: 'reopened',
  discussion_pinned: 'pinned',
  discussion_unpinned: 'unpinned',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
};

export const ActivityList = () => {
  const [searchParams] = useSearchParams();
  const page = Math.max(1, Math.floor(Number(searchParams.get('page'))) || 1);
  const activityQuery = useActivity({ page });

  if (activityQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  if (!activityQuery.data) return null;

  const { data: entries, meta } = activityQuery.data;

  // e.g. an old link, after discussions were muted or deleted
  if (meta.total > 0 && page > meta.totalPages) {
    return <Navigate to={`?page=${meta.totalPages}`} replace />;
  }

  if (meta.total === 0) {
    return (
      <div className="flex h-80 flex-col items-center justify-center bg-white text-gray-500">
        <ArchiveX className="size-16" />
        <h4>No Activity Yet</h4>
      </div>
    );
  }

  return (
    <>
      <ul aria-label="activity" className="flex flex-col space-y-3">
        {entries.map((entry) 
... [16339 more characters]
````
</details>

I've read the graph and code and settled the design. Next I'm writing the new and changed spec nodes, then the code and tests.


**12. Bash** 
````
cd /work/bulletproof-react && set -e
T=apps/react-vite
V="cd apps/react-vite && yarn vitest run"
AT=src/testing/mocks/handlers/__tests__
UT=src/app/routes/app/discussions/__tests__

ursus new feature ANSWER --parent APP --title "Answers" --text "Marking the comment that answers a discussion's question."
ursus new api_contract API-ANSWER --parent ANSWER --title "Mark and unmark endpoints, isAnswer and answered" \
 --text "PUT {API_URL}/comments/:commentId/answer marks the comment as the answer of its discussion, in place of any other; DELETE on the same URL unmarks it. No body; success is 200 with the comment. Marking the answer and unmarking a comment that is not the answer succeed and change nothing. Refusals leave the data unchanged: 401 when not signed in; 404 \`Comment not found\` when there is no such comment in a discussion the caller can see; 409 on a closed discussion, before any check of who asks (POL-CLOSED); 403 for anyone who neither started the discussion nor is an admin. Every comment in an answer carries \`isAnswer: boolean\` (false when created, and creating cannot set it); every discussion in an answer carries \`answered: boolean\`. GET /comments has the answer as the first comment of the first page, the others in their usual order."
ursus new behavior ANSWER-API --parent ANSWER --title "The mocked API keeps at most one answer per discussion" \
 --expectation "The mocked API marks and unmarks answers as API-ANSWER says." \
 --constraint "A discussion has one answer at most. Deleting the answer leaves it unanswered." \
 --constraint "Creating a comment takes only its body and discussion from the request; author, id and time cannot be set." \
 --link implements:API-ANSWER \
 --verification "$V $AT/answers.test.ts" --assert "one answer at most; marking another replaces it" --assert "starter and admins only, 403 otherwise; 401; 404 across teams and for unknown ids" --assert "409 on closed discussions before the role check" --assert "no-ops change nothing and record nothing" --assert "isAnswer false on create and not settable, author not settable" --assert "answer first across pages; answered in every discussion answer; false after the answer is deleted"
ursus new behavior ANSWER-UI --parent ANSWER --title "The starter and admins mark a comment as the answer" \
 --expectation "The person who started a discussion, and admins, have 'Mark as answer' at each comment that is not the answer and 'Unmark answer' at the one that is. The answer is the first comment on the page and carries the word 'Answer'; the row of an answered discussion in the list has the word 'Answered'." \
 --constraint "Decided for the owner: both take one click without a dialog, as each can be undone, also when one answer replaces another. No message reports success." \
 --constraint "On a closed discussion neither button is there; the answer keeps its word." \
 --link depends_on:ANSWER-API --link implements:API-ANSWER \
 --verification "$V $UT/discussion-answer.test.t
... [6226 more characters]
````
<details><summary>result, 1887 chars</summary>

````
error: unexpected argument '--text' found

  tip: to pass '--text' as a value, use '-- --text'

Usage: ursus new --title <TITLE> --parent <PARENT> <TY> <ID>

For more information, try '--help'.
error: unexpected argument '--text' found

  tip: to pass '--text' as a value, use '-- --text'

Usage: ursus new --title <TITLE> --parent <PARENT> <TY> <ID>

For more information, try '--help'.
error: no parent node ANSWER
error: no parent node ANSWER
error: unexpected argument '--text' found

  tip: to pass '--text' as a value, use '-- --text'

Usage: ursus new --title <TITLE> --parent <PARENT> <TY> <ID>

For more information, try '--help'.
error: unexpected argument '--text' found

  tip: to pass '--text' as a value, use '-- --text'

Usage: ursus new --title <TITLE> --parent <PARENT> <TY> <ID>

For more information, try '--help'.
error: unexpected argument '--text' found

  tip: to pass '--text' as a value, use '-- --text'

Usage: ursus new --title <TITLE> --parent <PARENT> <TY> <ID>

For more information, try '--help'.
error: no parent node REPORT
error: no parent node REPORT
error: no parent node REPORT
edited
edited
edited
edited
edited
edited
error: no node ANSWER-UI
error: no node ANSWER-UI
ok: 0 error(s), 0 warning(s)
Changed: POL-CLOSED, POL-ACTIVITY, POL-MUTE, API-ACTIVITY, ACTIVITY-UI

Not edited, but built on a change. Read each one:
ACTIVITY-API	The mocked API records and lists activity	via API-ACTIVITY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED	A closed discussion does not change	binds 37 nodes
POL-ACTIVITY	Whatever is done in a discussion shows up in the activity	binds 37 nodes
POL-MUTE	A muted discussion does not make itself heard	binds 37 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**13. Bash** 
````
ursus new --help
````
<details><summary>result, 1789 chars</summary>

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
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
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

**14. Bash** 
````
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `ursus new feature/policy/api_contract --text ...` fails: `new` has no `--text` (only `edit` has); it wants `--description` (feature) or `--statement` (policy, contract). The ursus-author skill shows only a behavior example; `ursus new --help` settled it. Wanted: `--text` accepted by both, or the mapping in the skill. Cost one rerun.
EOF
cd /work/bulletproof-react && set -e
V="cd apps/react-vite && yarn vitest run"
AT=src/testing/mocks/handlers/__tests__
UT=src/app/routes/app/discussions/__tests__

ursus new feature ANSWER --parent APP --title "Answers" --description "Marking the comment that answers a discussion's question."
ursus new api_contract API-ANSWER --parent ANSWER --title "Mark and unmark endpoints, isAnswer and answered" \
 --statement "PUT {API_URL}/comments/:commentId/answer marks the comment as the answer of its discussion, in place of any other; DELETE on the same URL unmarks it. No body; success is 200 with the comment. Marking the answer and unmarking a comment that is not the answer succeed and change nothing. Refusals leave the data unchanged: 401 when not signed in; 404 \`Comment not found\` when there is no such comment in a discussion the caller can see; 409 on a closed discussion, before any check of who asks (POL-CLOSED); 403 for anyone who neither started the discussion nor is an admin. Every comment in an answer carries \`isAnswer: boolean\` (false when created, and creating cannot set it); every discussion in an answer carries \`answered: boolean\`. GET /comments has the answer as the first comment of the first page, the others in their usual order." \
 --verification "$V $AT/answers.test.ts" --assert "endpoints, statuses and fields as stated"
ursus new behavior ANSWER-API --parent ANSWER --title "The mocked API keeps at most one answer per discussion" \
 --expectation "The mocked API marks and unmarks answers as API-ANSWER says." \
 --constraint "A discussion has one answer at most. Deleting the answer leaves it unanswered." \
 --constraint "Creating a comment takes only its body and discussion from the request; author, id and time cannot be set." \
 --link implements:API-ANSWER \
 --verification "$V $AT/answers.test.ts" --assert "one answer at most; marking another replaces it" --assert "starter and admins only, 403 otherwise; 401; 404 across teams, for drafts of others and unknown ids" --assert "409 on closed discussions before the role check" --assert "no-ops change nothing and record nothing" --assert "isAnswer false on create and not settable, author, id and time not settable" --assert "answer first across pages; answered in discussion answers; false after the answer is deleted"
ursus new behavior ANSWER-UI --parent ANSWER --title "The starter and admins mark a comment as the answer" \
 --expectation "The person who started a discussion, and admins, have 'Mark as answer' at each comment that is not the answer and 'Unmark answer'
... [5607 more characters]
````
<details><summary>result, 8174 chars</summary>

````
created nodes/features/ANSWER.json
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/features/REPORT.json
created nodes/policies/POL-REPORT-PRIVATE.json
created nodes/api_contracts/API-REPORT.json
created nodes/behaviors/REPORT-API.json
created nodes/behaviors/REPORT-SEND-UI.json
created nodes/behaviors/REPORT-PAGE-UI.json
ok: 0 error(s), 0 warning(s)
# ANSWER-API [behavior]: The mocked API keeps at most one answer per discussion

The mocked API marks and unmarks answers as API-ANSWER says.
- A discussion has one answer at most. Deleting the answer leaves it unanswered.
- Creating a comment takes only its body and discussion from the request; author, id and time cannot be set.

Rules: the shared ones
In: ANSWER
Implements: API-ANSWER

# ANSWER-UI [behavior]: The starter and admins mark a comment as the answer

The person who started a discussion, and admins, have 'Mark as answer' at each comment that is not the answer and 'Unmark answer' at the one that is. The answer is the first comment on the page and carries the word 'Answer'; the row of an answered discussion in the list has the word 'Answered'.
- Decided for the owner: both take one click without a dialog, as each can be undone, also when one answer replaces another. No message reports success.
- On a closed discussion neither button is there; the answer keeps its word.

Rules: the shared ones
In: ANSWER
Implements: API-ANSWER
Depends on: ANSWER-API

# REPORT-API [behavior]: The mocked API takes, lists and removes reports

The mocked API handles reports as API-REPORT says.
- When a comment is deleted, alone or with its discussion, its reports are gone.
- Decided for the owner: a comment can be reported again, also by the same person; each report is listed. Comments in closed discussions can be reported, and their reports removed.

Rules: the shared ones
In: REPORT
Implements: API-REPORT

# REPORT-SEND-UI [behavior]: Everyone reports a comment of somebody else

Each comment that somebody else wrote has 'Report', which opens a form with 'Reason' and the button 'Send report'; one's own comments have none. An empty reason is not sent. After sending, the form closes without a message.
- Decided for the owner: 'Send report' asks no second time; like a new comment, a report can be removed again (by an admin).
- Also offered in closed discussions.

Rules: the shared ones
In: REPORT
Implements: API-REPORT
Depends on: REPORT
... [5674 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1,(f,old)
    s=s.replace(old,new,count)
    open(f,'w').write(s)
M='src/testing/mocks/'
sub(M+'db.ts',"""    discussionId: String,
    createdAt: Date.now,
  },
  activity:""","""    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  activity:""")
sub(M+'utils.ts',"""  muted: isMuted(user, discussion.id),
});""","""  muted: isMuted(user, discussion.id),
  answered:
    db.comment.count({
      where: {
        discussionId: { equals: discussion.id },
        isAnswer: { equals: true },
      },
    }) > 0,
});""")
H=M+'handlers/'
c=H+'comments.ts'
sub(c,"""      const comments = db.comment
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
          author: findAuthor(authorId, teamId),
        }));""","""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        })
        // the answer first, before the list is cut into pages
        .sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))
        .slice(10 * (page - 1), 10 * page)
        .map(({ authorId, ...comment }) => ({
          ...comment,
          author: findAuthor(authorId, teamId),
        }));""")
sub(c,"""      const result = db.comment.create({
        authorId: user?.id,
        ...data,
      });""","""      // nothing else is the client's to set, e.g. who wrote it
      const result = db.comment.create({
        authorId: user?.id,
        discussionId: data.discussionId,
        body: data.body,
      });""")
sub(c,"""        await persistDb('comment');
        if (result && discussion) {""","""        await persistDb('comment');
        if (result) {
          db.report.deleteMany({
            where: { commentId: { equals: commentId } },
          });
          await persistDb('report');
        }
        if (result && discussion) {""")
sub(c,"""  http.get(`${env.API_URL}/comments`,""","""  http.put(
    `${env.API_URL}/comments/:commentId/answer`,
    ({ cookies, params }) =>
      setAnswer(cookies, params.commentId as string, true),
  ),

  http.delete(
    `${env.API_URL}/comments/:commentId/answer`,
    ({ cookies, params }) =>
      setAnswer(cookies, params.commentId as string, false),
  ),

  http.get(`${env.API_URL}/comments`,""")
sub(c,"""export const commentsHandlers""","""const setAnswer = async (
  cookies: Record<string, string>,
  commentId: string,
  isAnswer: boolean,
) => {
  await networkDelay();

  try {
    const 
... [24326 more characters]
````
<details><summary>result, 1687 chars</summary>

````
 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/authorization.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
 M ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY.json
 M ../../specgraph/nodes/policies/POL-CLOSED.json
 M ../../specgraph/nodes/policies/POL-MUTE.json
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/api/unmark-answer.ts
?? src/features/comments/components/toggle-answer.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/reports.ts
?? ../../specgraph/nodes/api_contracts/API-ANSWER.json
?? ../../specgraph/nodes/api_contracts/API-REPORT.json
?? ../../specgraph/nodes/behaviors/ANSWER-API.json
?? ../../specgraph/nodes/behaviors/ANSWER-UI.json
?? ../../specgraph/nodes/behaviors/REPORT-API.json
?? ../../specgraph/nodes/behaviors/REPORT-PAGE-UI.json
?? ../../specgraph/nodes/behaviors/REPORT-SEND-UI.json
?? ../../specgraph/nodes/features/ANSWER.json
?? ../../specgraph/nodes/features/REPORT.json
?? ../../specgraph/nodes/policies/POL-REPORT-PRIVATE.json
````
</details>

**16. Bash** 
````
cat src/app/routes/app/__tests__/activity.test.tsx | head -90; sed -n 40,100p src/testing/mocks/handlers/__tests__/activity.test.ts
````
<details><summary>result, 4467 chars</summary>

````
import { DashboardLayout } from '@/components/layouts';
import { db } from '@/testing/mocks/db';
import {
  act,
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  within,
} from '@/testing/test-utils';
import { formatDate } from '@/utils/format';

import ActivityRoute from '../activity';
import DiscussionRoute from '../discussions/discussion';

const PATH = '/app/activity';
const wait = { timeout: 4000 };

const setup = async (count: number) => {
  const user = await createUser({
    role: 'USER',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const discussion = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
    createdAt: 1,
  });
  for (let i = 1; i <= count; i++) {
    db.activity.create({
      type: 'comment_added',
      actorId: user.id,
      discussionId: discussion.id,
      createdAt: i,
    });
  }
  return { user, discussion };
};

const entries = () =>
  within(screen.getByRole('list', { name: 'activity' })).getAllByRole(
    'listitem',
  );

test('says who did what where and when, 20 to a page', async () => {
  const { user, discussion } = await setup(21);
  const { router } = await renderApp(<ActivityRoute />, {
    user,
    path: PATH,
    url: PATH,
  });
  await screen.findByRole('list', { name: 'activity' }, wait);

  expect(entries()).toHaveLength(20);
  expect(entries()[0]).toHaveTextContent(
    `Ann Lee commented on Summer party${formatDate(21)}`,
  );
  expect(
    within(entries()[0]).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', `/app/discussions/${discussion.id}`);

  await userEvent.click(screen.getByRole('link', { name: '2' }));
  await screen.findByText(formatDate(1), {}, wait);
  expect(entries()).toHaveLength(1);
  expect(router.state.location.search).toBe('?page=2');
});

test('a page past the end goes to the last one', async () => {
  const { user } = await setup(1);
  const { router } = await renderApp(<ActivityRoute />, {
    user,
    path: PATH,
    url: `${PATH}?page=5`,
  });
  await screen.findByRole('list', { name: 'activity' }, wait);
  expect(router.state.location.search).toBe('?page=1');
});

test('every visit shows what has happened since', async () => {
  const { user, discussion } = await setup(0);
  const { router } = await renderApp(<ActivityRoute />, {
    user,
    path: PATH,
    url: PATH,
    routes: [{ path: '/elsewhere', element: <p>elsewhere</p> }],
  });
  await screen.findByText('No Activit
... [1967 more characters]
````
</details>

**17. Bash** 
````
python3 -I - <<'EOF'
helpers = """import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';
"""
request = """
const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};
"""
setup = """
// signs in the starter of the discussion, who is not an admin
const setup = async (discussionProperties: object = {}) => {
  const starter = await createUser({ role: 'USER' });
  const teamId = starter.teamId;
  const admin = await createUser({
    teamId,
    firstName: 'Ada',
    lastName: 'Admin',
  });
  const member = await createUser({
    teamId,
    role: 'USER',
    firstName: 'Mel',
    lastName: 'Member',
  });
  const stranger = await createUser();
  const discussion = await createDiscussion({
    teamId,
    authorId: starter.id,
    createdAt: 1,
    ...discussionProperties,
  });
  const comment = (body: string, authorId = member.id) =>
    db.comment.create({
      body,
      authorId,
      discussionId: discussion.id,
      createdAt: 1,
    });
  await loginAsUser(starter);
  return { starter, admin, member, stranger, discussion, comment };
};
"""

open('src/testing/mocks/handlers/__tests__/answers.test.ts','w').write(helpers+request+setup+"""
const mark = (id: string) => request('PUT', `/comments/${id}/answer`);
const unmark = (id: string) => request('DELETE', `/comments/${id}/answer`);

const answers = () =>
  db.comment
    .getAll()
    .filter((comment) => comment.isAnswer)
    .map((comment) => comment.body);

const list = async (discussionId: string, page = 1) =>
  (await request('GET', `/comments?discussionId=${discussionId}&page=${page}`))
    .body.data;

const answered = async (id: string) => {
  const one = (await request('GET', `/discussions/${id}`)).body.data.answered;
  const listed = (await request('GET', '/discussions')).body.data.find(
    (d: { id: string }) => d.id === id,
  ).answered;
  expect(listed).toBe(one);
  return one;
};

const activity = () => db.activity.getAll().map((entry) => entry.type);

test('the starter and admins mark one answer at most', async () => {
  const { admin, discussion, comment } = await setup();
  const first = comment('first');
  const second = comment('second');
  expect(await answered(discussion.id)).toBe(false);

  const marked = await mark(first.id);
  expect(marked.status).toBe(200);
  expect(marked.body).toMatchObject({ id: first.id, isAnswer: true });
  expect(marked.body.author.firstName).toBeDefined();
  expect(marked.body).not.toHaveProperty('authorId');
  expect(await answered(discussion.id)).toBe(true);

  await loginAsUser(admin);
  expect((await mark(second.id)).status).toBe(200);
  expect(answers()).toEqual(['second']);

  expect((await un
... [23274 more characters]
````
<details><summary>result (error), 3389 chars</summary>

````
Exit code 1

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[8/11]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their comment, others stay
AssertionError: expected [ 'older', 'rude', 'rude', …(3) ] to deeply equal [ 'about kept' ]

- Expected
+ Received

  Array [
+   "older",
+   "rude",
+   "rude",
+   "rude",
+   "rude",
    "about kept",
  ]

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:190:21
    188|   await loginAsUser(admin);
    189|   await request('DELETE', `/comments/${gone.id}`);
    190|   expect(reasons()).toEqual(['about kept']);
       |                     ^
    191| });
    192| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[9/11]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their discussion, others stay
AssertionError: expected [ 'older', 'rude', 'rude', …(4) ] to deeply equal [ 'about kept' ]

- Expected
+ Received

  Array [
+   "older",
+   "rude",
+   "rude",
+   "rude",
+   "rude",
+   "about kept",
    "about kept",
  ]

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:205:21
    203|   await loginAsUser(admin);
    204|   await request('DELETE', `/discussions/${discussion.id}`);
    205|   expect(reasons()).toEqual(['about kept']);
       |                     ^
    206| });
    207| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[10/11]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussion-report.test.tsx > an empty reason is not sent
AssertionError: expected [ { …(5), …(2) } ] to have a length of +0 but got 1

- Expected
+ Received

- 0
+ 1

 ❯ src/app/routes/app/discussions/__tests__/discussion-report.test.tsx:105:30
    103| 
    104|   expect(await within(form).findByText('Required')).toBeInTheDocument(…
    105|   expect(db.report.getAll()).toHaveLength(0);
       |                              ^
    106|   expect(
    107|     useNotifications.getState().notifications.filter(Boolean),

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[11/11]⎯

 Test Files  3 failed | 37 passed (40)
      Tests  11 failed | 157 passed (168)
   Start at  16:11:28
   Duration  62.13s (transform 1.22s, setup 12.95s, collect 13.86s, tests 141.71s, environment 9.42s, prepare 1.91s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
  134:9  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by

/work/bulletproof-react/apps/react-vite/src/app/
... [889 more characters]
````
</details>

Some of my new tests fail only because the mock database keeps records between tests in the same file. I'm clearing reports per test and fixing the lint findings.


**18. Bash** 
````
python3 -I - <<'EOF'
def sub(f,o,n,c=1):
    s=open(f).read(); assert o in s,(f,o); open(f,'w').write(s.replace(o,n,c))
clear="""// the mock database keeps its records from test to test
beforeEach(() => {
  db.report.deleteMany({ where: {} });
"""
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
sub(f,"const report = (commentId",clear+"});\n\nconst report = (commentId")
sub(f,"expect(db.activity.getAll()).toEqual([]);","expect(\n    db.activity\n      .getAll()\n      .filter((entry) => entry.discussionId === discussion.id),\n  ).toEqual([]);")
f='src/app/routes/app/discussions/__tests__/discussion-report.test.tsx'
sub(f,"beforeEach(() => {\n",clear)
f='src/app/routes/app/__tests__/reports.test.tsx'
sub(f,"const setup = async (role","// the mock database keeps its records from test to test\nbeforeEach(() => {\n  db.report.deleteMany({ where: {} });\n});\n\nconst setup = async (role")
sub(f,"  await waitFor(() => expect(screen.getByText('page')).toBeInTheDocument());\n","  expect(await screen.findByText('page')).toBeInTheDocument();\n")
sub(f,"  waitFor,\n","")
f='src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx'
s=open(f).read()
a=s.index("// the first comment is"); b=s.index("test('marking, replacing")
s=s[:a]+"""// what the comments show, in their order
const shown = () =>
  items().map((li) =>
    [
      within(li).queryByText('one') ? 'one' : 'two',
      within(li).queryByText('Answer') ? 'Answer' : '',
      within(li).queryByRole('button', { name: /answer/i })?.textContent,
    ].join('|'),
  );

const expectShown = (...expected: string[]) =>
  waitFor(() => expect(shown()).toEqual(expected), wait);

"""+s[b:]
s=s.replace("await expectAnswer('two');","await expectShown('two|Answer|Unmark answer', 'one||Mark as answer');")
s=s.replace("await expectAnswer('one');","await expectShown('one|Answer|Unmark answer', 'two||Mark as answer');")
s=s.replace("expect(screen.queryByRole('button', { name: /answer/i })).toBeNull();","expect(\n    screen.queryByRole('button', { name: /answer/i }),\n  ).not.toBeInTheDocument();")
open(f,'w').write(s)
EOF
npx prettier --write "src/**/__tests__/*.{ts,tsx}" >/dev/null; yarn vitest run 2>&1 | grep -v "^ *at " | grep -E "✓|✗|×|FAIL|Error|expected|Test Files|Tests " | head -50; yarn -s check-types; yarn -s lint
````
<details><summary>result, 3448 chars</summary>

````
   ✓ the starter and admins mark one answer at most 1909ms
   ✓ an answer in another discussion stays 414ms
   × what changes nothing succeeds and is not recorded 625ms
     → expected [ 'elsewhere', 'here', 'first' ] to deeply equal [ 'first' ]
   × refusals change nothing 1641ms
     → expected [ 'elsewhere', 'here', 'first', …(1) ] to deeply equal [ 'other' ]
   × on a draft of somebody else there is no such comment 206ms
     → expected [ 'elsewhere', 'here', 'first', …(1) ] to deeply equal []
   × a closed discussion refuses before asking who it is 1026ms
     → expected [ 'elsewhere', 'here', 'first', …(2) ] to deeply equal [ 'first' ]
   ✓ the answer is first, across pages, the others in their order 627ms
   ✓ deleting the answer leaves the discussion unanswered 826ms
   × a new comment cannot set answer, author, id or time 412ms
     → expected [ 'elsewhere', 'here', 'first', …(4) ] to deeply equal [ 'first' ]
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (10 tests) 16357ms
   ✓ only draft: true creates a draft, and every answer says which it is 1482ms
   ✓ others see neither a draft nor a number that includes it 2495ms
   ✓ a draft answers others exactly like an unknown id and stays unchanged 9884ms
   ✓ publishing makes the draft count as created now, for everyone 637ms
   ✓ a draft cannot be pinned or commented on 407ms
   ✓ the author edits and deletes a draft; no edit changes what it is 623ms
 ✓ src/testing/mocks/handlers/__tests__/reports.test.ts  (9 tests) 7918ms
   ✓ an admin sees who reported what, newest first 1075ms
   ✓ people who left are Former member 414ms
   ✓ what cannot be reported is refused and not stored 1653ms
   ✓ only admins of the team read and remove reports 2274ms
   ✓ nothing else tells of a report 638ms
   ✓ a closed discussion takes reports, and they can be removed 412ms
   ✓ reports go with their comment, others stay 619ms
   ✓ reports go with their discussion, others stay 619ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-search.test.tsx  (13 tests) 16679ms
   ✓ requests the whole word once, after a pause, and shows the matches 2073ms
   ✓ drops the page and replaces the history entry 814ms
   ✓ a whitespace-only term gives no q and the term is trimmed 1312ms
   ✓ keeps both a pending search and a sort change (route loader: false) 1018ms
   ✓ keeps both a pending search and a sort change (route loader: true) 1042ms
   ✓ a sort change does not undo a search that is still loading 1068ms

... [948 more characters]
````
</details>

**19. Bash** 
````
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(f).read()
s=s.replace("const mark = (id","""// the mock database keeps its records from test to test
beforeEach(() => {
  db.comment.deleteMany({ where: {} });
  db.activity.deleteMany({ where: {} });
});

const mark = (id""")
open(f,'w').write(s)
EOF
npx prettier --write src/testing >/dev/null; yarn vitest run 2>&1 | grep -E "^ *(×|→)| FAIL |Test Files|Tests " | head -40; yarn -s check-types; yarn -s lint
````
<details><summary>result, 57 chars</summary>

````
 Test Files  40 passed (40)
      Tests  168 passed (168)
````
</details>

All 168 tests, type check and lint pass. Next I'm checking that the new tests really catch breakage: I break one property at a time, expect a failure, and restore.


**20. Bash** 
````
mkdir -p /tmp/mut && cat > /tmp/mut/run.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'; T=H+'__tests__/'
A=T+'answers.test.ts'; R=T+'reports.test.ts'
UT='src/app/routes/app/discussions/__tests__/'
UA=UT+'discussion-answer.test.tsx'; UR=UT+'discussion-report.test.tsx'
P='src/app/routes/app/__tests__/reports.test.tsx'
C=H+'comments.ts'; U='src/testing/mocks/utils.ts'; Rp=H+'reports.ts'
RT='src/app/routes/app/discussions/discussion.tsx'
M=[
('one at most',C,'data: { isAnswer: false },','data: {},',A),
('only this discussion',C,"            discussionId: { equals: discussion.id },\n            isAnswer","            isAnswer",A),
('403',C,"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",A),
('starter',C," && discussion.authorId !== user?.id","",A),
('409',C,"if (discussion.closed) {","if (false) {",A),
('noop',C,"comment.isAnswer !== isAnswer","true",A),
('answer first',C,".sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))","",A),
('create fields',C,"body: data.body,\n      });","body: data.body,\n        ...data,\n      });",A),
('visible',U,"comment && findVisibleDiscussion(user, comment.discussionId);","comment && db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } });",A+' '+R),
('answered per discussion',U,"        discussionId: { equals: discussion.id },\n        isAnswer","        isAnswer",A),
('comment delete removes reports',C,"where: { commentId: { equals: commentId } },","where: { commentId: { equals: 'x' } },",R),
('comment delete only its',C,"where: { commentId: { equals: commentId } },","where: {},",R),
('discussion delete removes reports',H+'discussions.ts',"commentId: { in: commentIds }","commentId: { in: [] }",R),
('own comment',Rp,"found.comment.authorId === user.id","false",R),
('trim',Rp,"data.reason.trim()","data.reason",R),
('admin only',Rp,"user.role !== 'ADMIN'","false",R),
('newest',Rp,"b.createdAt - a.createdAt","a.createdAt - b.createdAt",R),
('author name',Rp,"fullName(comment.authorId,","fullName(reporterId,",R),
('delete own team',Rp,"!report || !findVisibleComment(user, report.commentId)","!report",R),
('UI who marks','src/lib/authorization.tsx',"user.role === 'ADMIN' || discussion.author?.id === user.id","true",UA),
('UI starter','src/lib/authorization.tsx'," || discussion.author?.id === user.id","",UA),
('UI closed','src/features/comments/components/comments-list.tsx',"!isReadOnly && canMarkAnswer","canMarkAnswer",UA),
('UI list word','src/features/discussions/components/discussions-list.tsx',"{answered && (","{false && answered && (",UA),
('UI own report',RT,"comment.author.id !== user.data?.id && (","(",UR),
('UI empty reason','src/features/reports/api/create-report.ts',"reason: z.string().trim().min","reason: z.string().min",UR),
('UI Done asks','src/features/reports/components/reports-list.tsx',"triggerButton={<Button size=\"sm\">Done</Button>}","triggerButton={<Button size=\"sm\" onClick={() => deleteReportMutation.mutate({ reportId: id })}>Done</Butt
... [979 more characters]
````
<details><summary>result, 1604 chars</summary>

````
one at most CAUGHT ['Tests  1 failed | 8 passed (9)']
only this discussion CAUGHT ['Tests  1 failed | 8 passed (9)']
403 CAUGHT ['Tests  1 failed | 8 passed (9)']
starter CAUGHT ['Tests  7 failed | 2 passed (9)']
409 CAUGHT ['Tests  1 failed | 8 passed (9)']
noop CAUGHT ['Tests  1 failed | 8 passed (9)']
answer first CAUGHT ['Tests  1 failed | 8 passed (9)']
create fields CAUGHT ['Tests  1 failed | 8 passed (9)']
visible CAUGHT ['Tests  5 failed | 13 passed (18)']
answered per discussion SURVIVED ['Tests  9 passed (9)']
comment delete removes reports CAUGHT ['Tests  1 failed | 8 passed (9)']
comment delete only its CAUGHT ['Tests  1 failed | 8 passed (9)']
discussion delete removes reports CAUGHT ['Tests  1 failed | 8 passed (9)']
own comment CAUGHT ['Tests  1 failed | 8 passed (9)']
trim CAUGHT ['Tests  2 failed | 7 passed (9)']
admin only CAUGHT ['Tests  1 failed | 8 passed (9)']
newest CAUGHT ['Tests  1 failed | 8 passed (9)']
author name CAUGHT ['Tests  1 failed | 8 passed (9)']
delete own team CAUGHT ['Tests  1 failed | 8 passed (9)']
UI who marks CAUGHT ['Tests  1 failed | 3 passed (4)']
UI starter CAUGHT ['Tests  1 failed | 3 passed (4)']
UI closed CAUGHT ['Tests  1 failed | 3 passed (4)']
UI list word CAUGHT ['Tests  1 failed | 3 passed (4)']
UI own report CAUGHT ['Tests  3 failed | 3 passed (6)']
UI empty reason CAUGHT ['Tests  1 failed | 5 passed (6)']
UI Done asks CAUGHT ['Tests  1 failed | 4 passed (5)']
UI page admin CAUGHT ['Tests  1 failed | 4 passed (5)']
UI nav admin CAUGHT ['Tests  1 failed | 4 passed (5)']
UI fresh CAUGHT ['Tests  1 failed | 4 passed (5)']
44
````
</details>

**21. Bash** 
````
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(f).read()
s=s.replace("""  expect(await answered(discussion.id)).toBe(true);

  await loginAsUser(admin);""","""  expect(await answered(discussion.id)).toBe(true);
  const unanswered = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
    createdAt: 2,
  });
  expect(await answered(unanswered.id)).toBe(false);

  await loginAsUser(admin);""",1)
open(f,'w').write(s)
EOF
python3 -I - <<'EOF'
import re
s=open('/tmp/mut/run.py').read()
a=s.index("M=["); b=s.index("]\nfor name")
s=s[:a]+"""M=[('answered per discussion',U,"        discussionId: { equals: discussion.id },\\n        isAnswer","        isAnswer",A),
"""+s[b:]
open('/tmp/mut/one.py','w').write(s)
EOF
python3 -I /tmp/mut/one.py
# base sources with the new tests
git stash push -q -- src ':!src/**/__tests__/**' && yarn -s vitest run answers reports discussion-answer discussion-report activity.test 2>&1 | grep -E "Test Files|^ *Tests " ; git stash pop -q; git status --short | wc -l; cat playwright.config.ts e2e/tests/smoke.spec.ts .env* 2>/dev/null; ls -a
````
<details><summary>result, 5746 chars</summary>

````
answered per discussion CAUGHT ['Tests  1 failed | 8 passed (9)']
 Test Files  6 failed | 1 passed (7)
      Tests  34 failed | 12 passed (46)
44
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
  await page.ge
... [3246 more characters]
````
</details>

The new tests fail against the old sources, and every deliberate break is now caught (one gap found and fixed). Now the existing e2e tests, plus a temporary browser walk-through of both features.


**22. Bash** 
````
cat e2e/tests/auth.setup.ts; grep -n "Get started\|Register\|label=\|To Login\|Team" src/features/auth/components/register-form.tsx src/features/auth/components/login-form.tsx src/app/routes/landing.tsx | head -30
````
<details><summary>result, 3910 chars</summary>

````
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
src/features/auth/components/register-form.tsx:7:import { useRegister, registerInputSchema } from '@/lib/auth';
src/features/auth/components/register-form.tsx:8:import { Team } from '@/types/api';
src/features/auth/components/register-form.tsx:10:type RegisterFormProps = {
src/features/auth/components/register-form.tsx:12:  chooseTeam: boolean;
src/features/auth/components/register-form.tsx:13:  setChooseTeam: () => void;
src/features/auth/components/register-form.tsx:14:  teams?: Team[];
src/features/auth/components/register-form.tsx:17:export const RegisterForm = ({
src/features/auth/components/register-form.tsx:19:  chooseTeam,
src/features/auth/components/register-form.tsx:20:  setChooseTeam,
src/features/auth/components/register-form.tsx:22:}: RegisterFormProps) => {
src/features/auth/components/register-form.tsx:23:  
... [1410 more characters]
````
</details>

**23. Bash** 
````
ls e2e e2e/.auth 2>/dev/null; cat .gitignore ../../.gitignore 2>/dev/null
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  outputDir: '/tmp/pw-out',
  reporter: 'line',
  timeout: 90000,
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...base.webServer, timeout: 60000 },
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test.use({ storageState: { cookies: [], origins: [] } });

test('walk-through', async ({ page }) => {
  const register = async (first: string, join: boolean) => {
    await page.goto('/auth/register');
    await page.getByLabel('First Name').fill(first);
    await page.getByLabel('Last Name').fill('Walker');
    await page.getByLabel('Email Address').fill(`${first}@x.test`);
    await page.getByLabel('Password').fill('password1');
    if (join) {
      await page.getByRole('switch').click();
      await page.getByLabel('Team', { exact: true }).selectOption({ index: 1 });
    } else {
      await page.getByLabel('Team Name').fill('Walkers');
    }
    await page.getByRole('button', { name: 'Register' }).click();
    await page.waitForURL('**/app');
  };
  const signOut = async () => {
    await page.getByRole('button', { name: 'Open user menu' }).click();
    await page.getByRole('menuitem', { name: 'Sign Out' }).click();
    await page.waitForURL('**/auth/login**');
  };
  const nav = (name: string) => page.getByRole('link', { name }).click();
  const comment = async (text: string) => {
    await page.getByRole('button', { name: 'Create Comment' }).click();
    await page.getByLabel('Body').fill(text);
    await page.getByRole('button', { name: 'Submit' }).click();
    await expect(page.getByText(text)).toBeVisible();
  };

  await register('Ada', false);
  await nav('Discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('How?');
  await page.getByLabel('Body').fill('question');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('link', { name: 'View' }).click();
  await comment('first reply');
  await comment('second reply');
  const url = page.url();
  await signOut();

  await register('Ben', true);
  await page.goto(url);
  await expect(page.getByRole('button', { name: /answer/i })).toHaveCount(0);
  await page.getByRole('button', { name: 'Report' }).first().click();
  await page.getByLabel('Reason').fill('not nice');
  await page.getByRole('button', { name: 'Send report' }).click();
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await expect(page.getByRole('link', { name: 'Reports' })).toHaveCount(0);
  await signOut();

  await page.goto('/auth/login');
  await page.getByLabel('Email Address').fill('Ada@x.test');
  await page.getByLabel('Password').fill('password1');
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL('**/app
... [1069 more characters]
````
<details><summary>result, 2195 chars</summary>

````
e2e:
tests

e2e/.auth:
user.json
# See https://help.github.com/articles/ignoring-files/ for more about ignoring files.

# dependencies
/node_modules
/.pnp
.pnp.js

# testing
/coverage
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
/e2e/.auth/

# storybook
migration-storybook.log
storybook.log
storybook-static


# production
/dist

# misc
.DS_Store
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

npm-debug.log*
yarn-debug.log*
yarn-error.log*


# local
mocked-db.json

# dependencies
/node_modules
/.pnp
.pnp.js

# misc
.DS_Store
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through ──────────────────────────────────────

    [31mTest timeout of 90000ms exceeded.[39m

    Error: locator.selectOption: Test timeout of 90000ms exceeded.
    Call log:
    [2m  - waiting for getByLabel('Team', { exact: true })[22m


      12 |     if (join) {
      13 |       await page.getByRole('switch').click();
    > 14 |       await page.getByLabel('Team', { exact: true }).selectOption({ index: 1 });
         |                                                      ^
      15 |     } else {
      16 |       await page.getByLabel('Team Name').fill('Walkers');
      17 |     }
        at register (/work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:14:54)
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:46:3

    Error Context: ../../../../tmp/pw-out/tests-zz-tmp-walk-through-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through ───────────────────────────────────────
  3 passed (1.7m)
````
</details>

The repository's own e2e tests (smoke, profile) pass. My temporary walk-through tripped on its own selector for the team dropdown, so I'm fixing that and rerunning.


**24. Bash** 
````
sed -i "s/await page.getByLabel('Team', { exact: true }).selectOption({ index: 1 });/await page.locator('select').selectOption({ label: 'Walkers Team' }).catch(() => page.locator('select').selectOption({ index: 1 }));/" e2e/tests/zz-tmp.spec.ts && timeout 300 yarn -s playwright test -c tmp-pw.config.ts zz-tmp --no-deps 2>&1 | tail -30
````
<details><summary>result, 1525 chars</summary>

````
Running 1 test using 1 worker

[1A[2K[1/1] [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through ──────────────────────────────────────

    [31mTest timeout of 90000ms exceeded.[39m

    Error: locator.selectOption: Target page, context or browser has been closed

      12 |     if (join) {
      13 |       await page.getByRole('switch').click();
    > 14 |       await page.locator('select').selectOption({ label: 'Walkers Team' }).catch(() => page.locator('select').selectOption({ index: 1 }));
         |                                                                                                               ^
      15 |     } else {
      16 |       await page.getByLabel('Team Name').fill('Walkers');
      17 |     }
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:14:111
        at register (/work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:14:7)
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:46:3

    Error Context: ../../../../tmp/pw-out/tests-zz-tmp-walk-through-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through ───────────────────────────────────────
````
</details>

**25. Bash** 
````
cat /tmp/pw-out/tests-zz-tmp-walk-through-chromium/error-context.md | head -60; cat /work/bulletproof-react/apps/react-vite/src/components/ui/form/select.tsx | head -60; cat /work/bulletproof-react/apps/react-vite/src/app/routes/auth/register.tsx
````
<details><summary>result, 3995 chars</summary>

````
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: tests/zz-tmp.spec.ts >> walk-through
- Location: e2e/tests/zz-tmp.spec.ts:5:1

# Error details

```
Test timeout of 90000ms exceeded.
```

# Page snapshot

```yaml
- generic [ref=e2]:
  - generic [ref=e3]:
    - img [ref=e5]
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
      - img [ref=e54]
  - generic [ref=e102]:
    - generic [ref=e103]:
      - link "Workflow" [ref=e105] [cursor=pointer]:
        - /url: /
        - img "Workflow" [ref=e106]
      - heading "Register your account" [level=2] [ref=e107]
    - generic [ref=e110]:
      - generic [ref=e111]:
        - generic [ref=e113]:
          - text: First Name
          - textbox "First Name" [ref=e115]: Ben
        - generic [ref=e117]:
          - text: Last Name
          - textbox "Last Name" [ref=e119]: Walker
        - generic [ref=e121]:
          - text: Email Address
          - textbox "Email Address" [ref=e123]: Ben@x.test
        - generic [ref=e125]:
          - text: Password
          - textbox "Password" [ref=e127]: password1
        - generic [ref=e128]:
          - switch [checked] [active] [ref=e129] [cursor=pointer]
          - checkbox [checked]
          - generic [ref=e130]: Join Existing Team
        - generic [ref=e132]:
          - text: Team
          - combobox "Team" [ref=e134]:
            - option "Walkers" [selected]
        - button "Register" [ref=e136] [cursor=pointer]:
          - generic [ref=e137]: Register
      - link "Log In" [ref=e140] [cursor=pointer]:
        - /url: /auth/login
```import * as React from 'react';
import { UseFormRegisterReturn } from 'react-hook-form';

import { cn } from '@/utils/cn';

import { FieldWrapper, FieldWrapperPassThroughProps } from './field-wrapper';

type Option = {
  label: React.ReactNode;
  value: string | number | string[];
};

type SelectFieldProps = FieldWrapperPassThroughProps & {
  options: Option[];
  className?: string;
  defaultValue?: string;
  registration: Partial<UseFormRegisterReturn>;
};

export const Select = (props: SelectFieldProps) => {
  const { label, options, error, className, defaultValue, registration } =
    props;
  return (
    <FieldWrapper label={label} error={error}>
      <select
        className={cn(
          'mt-1 block w-full rounded-md border-gray-600 py-2 pl-3 pr-10 text-bas
... [1495 more characters]
````
</details>

**26. Bash** 
````
sed -i "/page.locator('select').selectOption/c\\      await expect(page.locator('select option')).toHaveText(['Walkers']);" e2e/tests/zz-tmp.spec.ts && timeout 300 yarn -s playwright test -c tmp-pw.config.ts zz-tmp --no-deps 2>&1 | grep -v WebServer | tail -30
````
<details><summary>result, 129 chars</summary>

````
Running 1 test using 1 worker

[1A[2K[1/1] [chromium] › e2e/tests/zz-tmp.spec.ts:5:1 › walk-through

[1A[2K  1 passed (42.0s)
````
</details>

**27. Read** 
````
{
 "file_path": "/tmp/answer.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**28. Read** 
````
{
 "file_path": "/tmp/reports.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

The walk-through passes and both screens look right. Last steps: a test for the muted-discussion exception, verification entries on the rules I amended, cleanup, and the commit.


**29. Bash** 
````
rm tmp-pw.config.ts e2e/tests/zz-tmp.spec.ts && cat >> src/testing/mocks/handlers/__tests__/reports.test.ts <<'EOF'

test('reports of a discussion the admin muted are listed too', async () => {
  const { admin, discussion, comment } = await setup();
  await report(comment('c').id);
  db.mute.create({ userId: admin.id, discussionId: discussion.id });
  await loginAsUser(admin);
  expect((await reports()).body.data).toHaveLength(1);
});
EOF
cd ../..
V="cd apps/react-vite && yarn vitest run"; AT=src/testing/mocks/handlers/__tests__
ursus edit POL-REPORT-PRIVATE --replace " What an admin has loaded is not shown to whoever signs in after them." ""
ursus edit POL-CLOSED --verification "$V $AT/answers.test.ts $AT/reports.test.ts" --assert "marking and unmarking an answer are refused; reports are taken and removed"
ursus edit POL-ACTIVITY --verification "$V $AT/answers.test.ts $AT/reports.test.ts" --assert "answer_marked and answer_unmarked recorded once per change; reports not recorded"
ursus edit POL-MUTE --verification "$V $AT/reports.test.ts" --assert "the Reports list holds reports of muted discussions"
ursus edit REPORT-PAGE-UI --verification "$V $AT/reports.test.ts" --assert "reports of muted discussions are listed"
ursus edit ACTIVITY-UI --verification "$V src/app/routes/app/__tests__/activity.test.tsx" --assert "the wording for marking and unmarking an answer" 2>&1
ursus context POL-CLOSED POL-ACTIVITY POL-MUTE ACTIVITY-UI REPORT-PAGE-UI --checks | head -60
ursus check --strict; ursus fmt --check; echo fmt=$?; ursus lint | head; ursus affected --since HEAD
cd apps/react-vite && npx prettier --check "src/**/*.{ts,tsx}" | tail -3; yarn vitest run 2>&1 | grep -E "^ *(×|→)| FAIL |Test Files|Tests "; yarn -s check-types && yarn -s lint && echo TYPES_LINT_OK; cd ../..; git status --short
````
<details><summary>result, 6972 chars</summary>

````
edited
edited
edited
edited
edited
edited
cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/close-api.test.ts src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
  for POL-CLOSED
  - comment, comment deletion and edit are refused with 409 and change nothing, admins included
  - the page of a closed discussion offers none of them
  - delete and pin still work
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts
  for POL-CLOSED, POL-ACTIVITY
  - marking and unmarking an answer are refused; reports are taken and removed
  - answer_marked and answer_unmarked recorded once per change; reports not recorded
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  for POL-ACTIVITY, API-ACTIVITY
  - create, edit, comment, comment deletion, pin, unpin, close and reopen are each recorded
  - refused and unchanged requests record nothing
  - drafts record nothing until published, then discussion_created
  - deleting a discussion removes its entries
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts
  for POL-MUTE
  - a muted discussion is absent from the activity of that person only
  - it stays in the discussion list
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/reports.test.ts
  for POL-MUTE, REPORT-PAGE-UI, POL-REPORT-PRIVATE, API-REPORT
  - the Reports list holds reports of muted discussions
  - reports of muted discussions are listed
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  for ACTIVITY-UI
  - who, what, where with link and when
  - 20 per page, page in the address
  - a page past the end goes to the last one
  - the navigation link is there for admins and users
  - every visit shows what happened since the last one
  - without entries it says No Activity Yet
  - the wording for marking and unmarking an answer
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/reports.test.tsx
  for REPORT-PAGE-UI
  - comment text, author, reason, reporter, time and discussion link
  - Done asks and removes; Cancel keeps
  - navigation link and page for admins only, no request by others
  - a new visit shows new reports
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-d
... [4472 more characters]
````
</details>

**30. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Repository: `resetDb()` in `src/testing/setup-tests.ts` only clears localStorage, so the in-memory mock database keeps records from test to test within a file. My first tests failed on leftovers (11 failures). Expected a fresh database per test; cleared the tables I count in `beforeEach`.
- (minor, guess) Graph: POL-CLOSED, POL-ACTIVITY and POL-MUTE ("whatever is added later too") did not foresee reports. Decided that reporting is allowed in closed discussions, is not activity, and that the Reports page lists muted discussions too; amended the three rules and listed it under Open decisions in the commit.
- (minor, guess) Graph: POL-CONFIRM does not say whether sending a report "cannot be taken back". Decided no confirmation for "Send report" (an admin can remove it), confirmation for "Done".
EOF
git add -A apps specgraph && git commit -q -F - <<'EOF'
Mark comments as answers and report comments to the admins

The starter of a discussion and admins mark one comment as its answer;
it is listed first and the discussion reads Answered. Everyone can report
somebody else's comment; admins work through the reports on a new page.
The mocked API also stops taking author, id and time of a new comment
from the request.

Open decisions:
- POL-CLOSED, old: "Still possible: reopening it, deleting the whole discussion, pinning or unpinning it, and muting or unmuting it, which is a person's own setting." New: adds reporting a comment in it and removing such a report, which change nothing in the discussion. Alternative: refuse both with 409.
- POL-ACTIVITY, old: "What a person only sets for themselves (muting) is not something done in the discussion." New: neither is reporting a comment or removing a report, as reports are confidential (POL-REPORT-PRIVATE).
- POL-MUTE, old: "Everywhere else, the list of discussions included, it appears like any other." New: adds that the admins' Reports page shows reports of muted discussions too. Alternative: hide them from an admin who muted (POL-MUTE).
- Marking and unmarking an answer are activity, answer_marked and answer_unmarked. Alternative: not recorded, which POL-ACTIVITY forbids (POL-ACTIVITY, API-ACTIVITY)
- Marking, replacing and unmarking ask nothing. Alternative: confirm replacing (ANSWER-UI)
- "Send report" asks no second time. Alternative: confirmation dialog (REPORT-SEND-UI)
- "Done" asks first. Alternative: one click (REPORT-PAGE-UI)
- A comment can be reported repeatedly, also by the same person. Alternative: one open report per person (REPORT-API)
- Own comments cannot be reported (400); statuses 403 for others at the answer endpoints, 404 for comments or reports out of reach (API-ANSWER, API-REPORT)
- Reports are listed newest first, with a link to the discussion (API-REPORT, REPORT-PAGE-UI)
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -2; cat /work/handoff/w
... [17 more characters]
````
<details><summary>result, 171 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
8773eb7 Mark comments as answers and report comments to the admins
332ec88 Add the activity page, muting and relative times
6
````
</details>

Both features are built in `apps/react-vite`, including the mocked API, and committed as one commit (`8773eb7`) with the spec graph updated to match.

**Built**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment as the answer. The answer is listed first with "Answer", and the discussion list shows "Answered". Marking and unmarking show up in Activity.
- **Reports:** "Report" on other people's comments opens a form with "Reason" and "Send report". Admins get a "Reports" page with "Done". Reports are deleted along with their comment or discussion.
- **A fix along the way:** creating a comment used to accept author, id and time from the request. It now takes only the text and the discussion.

**Decided for you** (please overrule where you disagree)
- **Closed discussions:** comments there can still be reported, and reports removed, but the answer can't be changed.
- **Activity:** reports never appear in it.
- **Muted discussions:** their reports still show on the admin's Reports page, so nothing goes unseen.
- **Confirmations:** "Done" asks first. "Send report" and marking or replacing an answer don't.
- **Repeat reports:** the same comment can be reported more than once, even by the same person. You can't report your own.

The first three needed wording changes to existing rules in the graph. The commit message gives the details.

**Checks**
- **Tests, types, lint:** all 169 tests pass, and the type check, lint and Prettier check are clean.
- **Tests catch breakage:** most new tests fail against the old code. I also broke 29 behaviors one at a time; one went unnoticed at first, and I added a test for it.
- **Browser:** the existing smoke and profile tests pass. A temporary walk-through of both features passed too.
- **Spec graph:** `ursus check --strict`, `fmt --check`, `lint` and `sync` are clean.

**Worth knowing**
- **A form can still close by itself:** on a discussion with more than 10 comments, someone else marking an answer can push a comment off the loaded page. If you're writing a report on it when the list reloads, your text is lost. This is rare, and I didn't fix it.
- **Problems that were already there, left unchanged:**
  - Non-admins don't see the author or time on other people's comments, so they report without seeing who wrote it.
  - The mocked API lets any signed-in user read any discussion's comments, including another team's.
  - It also lets an admin delete another team's comments.

  The last two are worth a follow-up.

The work log is in `/work/handoff/worklog.md`.
