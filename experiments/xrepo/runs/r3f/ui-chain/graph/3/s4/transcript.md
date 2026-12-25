# 3 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -5; ls . specgraph specgraph/* .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16053 chars</summary>

````
2f548cc Add Activity page, muting of discussions and relative times
e175a6d Add closed discussions, comment counts, publish confirmation, Former member
16d1436 Add drafts, discard-changes question and no new success messages
b1d204c Initial commit
specgraph/graph.json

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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do no
... [13553 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/cli.md | head -60
````
<details><summary>result, 17601 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity
    ACTIVITY-API [behavior]: The API records and lists activity
    ACTIVITY-PAGE [behavior]: Activity page
    API-ACTIVITY [api_contract]: GET /activity
    API-MUTE [api_contract]: Mute and unmute endpoints
    DOM-ACTIVITY [domain]: Activity entry
    MUTE-API [behavior]: The API mutes per person
    MUTE-UI [behavior]: Mute and Unmute on the page of a discussion
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The API closes discussions and keeps them unchanged
    CLOSE-UI [behavior]: Admins close and reopen on the page; closed is marked and offers no changes
    DOM-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: The list shows how many comments each discussion has
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  DRAFT [feature]: Drafts of discussions
    API-DRAFT [api_contract]: Drafts in the discussions API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The API creates and publishes drafts
    DRAFT-HIDDEN [behavior]: Another user's draft is as if it did not exist
    DRAFT-SIGNOUT [behavior]: Signing out leaves no drafts behind in the browser
    DRAFT-UI-SAVE [behavior]: The create form saves a draft
    DRAFT-UI-VIEW [behavior]: A draft is marked and can be published from its page
    POL-DRAFT-PRIVAT
... [15101 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v __mocks; cat package.json | head -30
````
<details><summary>result, 8928 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/times.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/former-member-page.test.tsx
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
src/component
... [6428 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,discussions,users,activity}.ts testing/mocks/handlers/index.ts testing/mocks/{db,utils}.ts
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/e5bd2203-59ed-42e4-9791-51c010f871c7/tool-results/bcho5coty.txt

Preview (first 2KB):
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  discussionClosed,
  findPerson,
  findVisibleDiscussion,
  hideFormerAuthor,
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
          author: findPerson(authorId, teamId),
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{api,components}/*.ts* app/router.tsx app/routes/app/{discussions/discussion.tsx,users.tsx,activity.tsx} config/paths.ts
````
<details><summary>result, 17778 chars</summary>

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
      // the discussion lists count comments; by key, features do not import
      // from each other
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
      // the discussion lists count comments; by key, features do not import
      // from each other
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutat
... [15278 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat types/api.ts components/layouts/dashboard-layout.tsx lib/authorization.tsx features/discussions/components/{discussion-view,discussions-list,publish-discussion}.tsx features/activity/components/activity-list.tsx
````
<details><summary>result, 20724 chars</summary>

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

// a person who has left the team has a name (`Former member`) and nothing else
export type Author = Partial<User> & Pick<User, 'firstName' | 'lastName'>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: Author;
  pinned: boolean;
  draft: boolean;
  closed: boolean;
  muted: boolean;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: Author;
}>;

export type ActivityType =
  | 'discussion_created'
  | 'discussion_edited'
  | 'comment_added'
  | 'comment_deleted'
  | 'discussion_closed'
  | 'discussion_reopened'
  | 'discussion_pinned'
  | 'discussion_unpinned';

export type Activity = Entity<{
  type: ActivityType;
  actorName: string;
  discussionId: string;
  discussionTitle: string;
}>;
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
      <span className="text-sm
... [18224 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/form-drawer.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/table.tsx testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts testing/mocks/handlers/__tests__/mute.test.ts; sed -n 1,80p app/routes/app/discussions/__tests__/discussions-mute.test.tsx
````
<details><summary>result, 20963 chars</summary>

````
import * as React from 'react';
import { UNSAFE_DataRouterContext } from 'react-router';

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

import { DirtyFormsContext } from './dirty-forms';
import { DiscardChangesDialog } from './discard-changes-dialog';
import { LeaveGuard } from './leave-guard';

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

  const [isAsking, setIsAsking] = React.useState(false);
  // only a data router can hold back a navigation (stories have none)
  const hasDataRouter = !!React.useContext(UNSAFE_DataRouterContext);

  const dirtyForms = React.useRef(new Set<string>());
  const reportDirty = React.useCallback((id: string, isDirty: boolean) => {
    if (isDirty) dirtyForms.current.add(id);
    else dirtyForms.current.delete(id);
  }, []);
  const hasChanges = React.useCallback(() => dirtyForms.current.size > 0, []);

  const discard = () => {
    setIsAsking(false);
    close();
  };

  React.useEffect(() => {
    // what was sent is not lost: close without asking
    if (isDone) {
      setIsAsking(false);
      close();
    }
  }, [isDone, close]);

  React.useEffect(() => {
    if (!isOpen) return;
    const warn = (event: BeforeUnloadEvent) => {
      if (!hasChanges()) return;
      event.preventDefault();
      // older browsers ask only if this is set
      event.returnValue = true;
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [isOpen, hasChanges]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          if (hasChanges()) setIsAsking(true);
          else close();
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
          <DirtyFo
... [18463 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/comments.ts
````
<details><summary>result, 4485 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  discussionClosed,
  findPerson,
  findVisibleDiscussion,
  hideFormerAuthor,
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
          author: findPerson(authorId, teamId),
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
          { message: 'You cannot comm
... [1985 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/discussions.ts
````
<details><summary>result, 13769 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  discussionClosed,
  findPerson,
  discussionAnswer,
  isMuted,
  parsePage,
  recordActivity,
  setMuted,
  findVisibleDiscussion,
  isVisibleTo,
} from '../utils';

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

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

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
    const discussion = findVisibleDiscussion(discussionId, user);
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
      return HttpResponse.json(discussionAnswer(discussion, user));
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
      return HttpResponse.json(
        { message: `You can pin at most ${MAX_PI
... [11269 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat utils.ts db.ts handlers/index.ts handlers/users.ts handlers/__tests__/drafts-api.ts
````
<details><summary>result, 12379 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, delay } from 'msw';

import type { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};

export const networkDelay = () => {
  const delayTime = import.meta.env.TEST
    ? 200
    : Math.floor(Math.random() * 700) + 300;
  return delay(delayTime);
};

const omit = <T extends object>(obj: T, keys: string[]): T => {
  const result = {} as T;
  for (const key in obj) {
    if (!keys.includes(key)) {
      result[key] = obj[key];
    }
  }

  return result;
};

export const sanitizeUser = <O extends object>(user: O) =>
  omit<O>(user, ['password', 'iat']);

export function authenticate({
  email,
  password,
}: {
  email: string;
  password: string;
}) {
  const user = db.user.findFirst({
    where: {
      email: {
        equals: email,
      },
    },
  });

  if (user?.password === hash(password)) {
    const sanitizedUser = sanitizeUser(user);
    const encodedToken = encode(sanitizedUser);
    return { user: sanitizedUser, jwt: encodedToken };
  }

  const error = new Error('Invalid username or password');
  throw error;
}

export const AUTH_COOKIE = `bulletproof_react_app_token`;

export function requireAuth(cookies: Record<string, string>) {
  try {
    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    if (!encodedToken) {
      return { error: 'Unauthorized', user: null };
    }
    const decodedToken = decode(encodedToken) as { id: string };

    const user = db.user.findFirst({
      where: {
        id: {
          equals: decodedToken.id,
        },
      },
    });

    if (!user) {
      return { error: 'Unauthorized', user: null };
    }

    return { user: sanitizeUser(user) };
  } catch (err: any) {
    return { error: 'Unauthorized', user: null };
  }
}

// The one way to look a discussion up: another team's discussion and another
// user's
... [9879 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; ursus context CLOSE-API DRAFT-HIDDEN DISC-COMMENT-COUNT ACTIVITY-API DOM-ACTIVITY API-CLOSE MEMBER-FORMER --rule-titles
````
<details><summary>result, 11133 chars</summary>

````
# CLOSE-API [behavior]: The API closes discussions and keeps them unchanged

When a client closes or reopens a discussion, or tries to change a closed one, the mocked API stores and answers as API-CLOSE says.

Rules: the shared ones, POL-DISC-CODE
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED
Depends on: DRAFT-API

# DRAFT-HIDDEN [behavior]: Another user's draft is as if it did not exist

When anybody but the author, an admin of the same team included, asks the API for anything that concerns a draft, the answer is the one there would be if the draft did not exist.

Rules: the shared ones, POL-DISC-CODE
In: DRAFT
Implements: API-DRAFT, DOM-DRAFT
Depends on: DRAFT-API

# DISC-COMMENT-COUNT [behavior]: The list shows how many comments each discussion has

Each row of the discussion list has a column `Comments` with the number of comments of that discussion, as POL-COUNT-DISPLAY writes numbers (`0 comments` too). The list reflects comments that were added or deleted since it was last shown. In GET /discussions each discussion carries the exact number as `commentCount`.

Rules: the shared ones, POL-DISC-CODE
In: DISC
Implements: API-DISC-LIST, DOM-DISC-LIST
Depends on: DISC-API-LIST

# ACTIVITY-API [behavior]: The API records and lists activity

The mocked API records entries as POL-ACTIVITY-COMPLETE and DOM-ACTIVITY say and answers GET /activity as API-ACTIVITY says.

Rules: the shared ones
In: ACTIVITY
Implements: API-ACTIVITY, DOM-ACTIVITY
Depends on: CLOSE-API, DRAFT-API

# DOM-ACTIVITY [domain]: Activity entry

An entry says who did what in which discussion and when. Types: `discussion_created` (a discussion is created as published, or a draft is published), `discussion_edited` (title or text of a published discussion changes), `comment_added`, `comment_deleted`, `discussion_closed`, `discussion_reopened`, `discussion_pinned`, `discussion_unpinned`. Decided for the owner: pinning and unpinning are things done to a discussion and have entries. An entry keeps who did it and names that person and the discussion as they are called when the entry is read.

Rules: the shared ones
In: ACTIVITY

# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; success is 200 with the updated discussion, persisted. 401 when not signed in, 403 for a non-admin, 404 `Discussion not found` when the caller cannot see it, 400 `You cannot close a draft` for PUT on a draft. Closing a clos
... [8633 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/auth.tsx | sed -n 20,90p; cat lib/react-query.ts features/activity/api/get-activity.ts features/discussions/api/{close-discussion,delete-discussion,get-discussion}.ts features/discussions/components/create-discussion.tsx; grep -n "" lib/api-client.ts | sed -n 20,70p
````
<details><summary>result, 11145 chars</summary>

````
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

const userKey = ['authenticated-user'];

const auth = configureAuth({ ...authConfig, userKey });

export const { useUser, useLogin, useRegister, AuthLoader } = auth;

export const useLogout: typeof auth.useLogout = (options) => {
  const queryClient = useQueryClient();

  return auth.useLogout({
    ...options,
    onSuccess: (...args) => {
      // what was loaded for this user (their drafts) is not for the next one
      queryClient.removeQueries({
        predicate: ({ queryKey }) => queryKey[0] !== userKey[0],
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
  Muta
... [8645 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react; ursus context CLOSE-UI ACTIVITY-PAGE FORM-DISCARD TIMES-SHOWN DRAFT-SIGNOUT --rule-titles; ursus show ACTIVITY-PAGE CLOSE-UI --checks
````
<details><summary>result, 9783 chars</summary>

````
# CLOSE-UI [behavior]: Admins close and reopen on the page; closed is marked and offers no changes

On the page of a published discussion an admin has the button `Close discussion`, or `Reopen discussion` when it is closed; either acts at once, without a message, and the page and the list follow. A closed discussion has the word `Closed` in its list row and on its page. Its page offers nobody `Update Discussion`, `Create Comment` or `Delete Comment`; the comments stay readable with the same names and dates as before. Deleting and pinning it in the list work as before. A draft has no close button. Decided for the owner: a form that was open while somebody else closed the discussion is refused by the API with its message and keeps its text.

Rules: the shared ones, POL-DISC-CODE
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED
Depends on: CLOSE-API

# ACTIVITY-PAGE [behavior]: Activity page

Everyone signed in has `Activity` in the navigation, leading to /app/activity. It lists the entries newest first, 20 per page with the page as `page` in the address. Each entry reads as a sentence such as `Ann Lee commented on Summer party`, with the time, and the discussion's title links to the discussion. Verbs: started, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned. Without entries it says `No activity yet`. Opening the page loads it anew.

Rules: the shared ones
In: ACTIVITY
Depends on: ACTIVITY-API

# FORM-DISCARD [behavior]: Closing a changed form asks first

When the user closes a form drawer (Close, the X, Escape, a click outside) or leaves its page (Back) while the form differs from how it opened, the dialog `Discard changes?` appears. Discard closes the form (and leaves, if leaving); Keep editing, and dismissing the dialog, keep the form and its text.
- A field put back to its starting value counts as unchanged.
- Decided for the owner: reloading or closing the tab with a changed form open raises the browser's own leave warning, the only dialog a page can show there.
- Decided for the owner: the sign-in and registration pages are not forms that can be closed, and the search box and sort select are not forms.

Rules: the shared ones, POL-DISC-CODE
In: FORMS
Depends on: DISC-FRESH

# TIMES-SHOWN [behavior]: Lists, pages and comments show times that way

The discussion list, the page of a discussion, its comments, the user list and the activity show their times as POL-TIMES says, all through one shared formatter.

Rules: the shared ones
... [7283 more characters]
````
</details>

Sign-out already drops all cached data, so cached reports can't reach the next user. Now I'll write the spec nodes, including the small changes the older rules need.


**14. Bash** 
````
cd /work/bulletproof-react; ursus show POL-DISC-CODE POL-CLOSED-FROZEN APP DISC-COMMENT-COUNT DOM-CLOSED 2>&1 | grep -iv "^$" | cut -c1-200; ursus new --help | head -40; ursus edit --help | head -30
````
<details><summary>result, 6587 chars</summary>

````
# POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work
All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests_
--- links out:
constrains	CLOSE	Closed discussions
constrains	DISC	Find and pin discussions
constrains	DRAFT	Drafts of discussions
constrains	FORMS	Forms and messages
constrains	TEAM	People of the team
--- linked from:
# POL-CLOSED-FROZEN [policy, hard]: Nothing in a closed discussion changes
As long as a discussion is closed, nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits of title or text, nothing else in it either. The API refuses such a reque
--- links out:
constrains	APP	Team discussion app
--- linked from:
# APP [feature]: Team discussion app
The product: the React Vite app in apps/react-vite with its mocked API.
--- links out:
contains	ACTIVITY	Activity
contains	CLOSE	Closed discussions
contains	DISC	Find and pin discussions
contains	DRAFT	Drafts of discussions
contains	FORMS	Forms and messages
contains	TEAM	People of the team
contains	TIMES	Times
--- linked from:
constrains	POL-ACTIVITY-COMPLETE	Whatever anybody does in a discussion is in the activity
constrains	POL-CLOSED-FROZEN	Nothing in a closed discussion changes
constrains	POL-CONFIRM	What cannot be taken back asks first
constrains	POL-COUNT-DISPLAY	Numbers of things stop at 99+
constrains	POL-DRAFT-PRIVATE	Only its author can learn that a draft exists
constrains	POL-FORM-DISCARD	Nobody loses what they have typed by closing a form
constrains	POL-FORMER-MEMBER	People who left are named Former member
constrains	POL-MUTED-QUIET	A muted discussion does not make itself heard
constrains	POL-NO-SUCCESS	No new success messages
constrains	POL-TIMES	All times read Today, Yesterday or a date
# DISC-COMMENT-COUNT [behavior]: The list shows how many comments each discussion has
Each row of the discussion list has a column `Comments` with the number of comments of that discussion, as POL-COUNT-DISPLAY writes numbers (`0 comments` too). The list reflects comments that were add
--- links out:
depends_on	DISC-API-LIST	List API searches, sorts and pages the team's discussions
implements	API-DISC-LIST	GET /discussions with search, sort and page
--- linked from:
contains	DISC	Find and pin discussions
# DOM-CLOSED [domain]: Closed discussion
A discussion is open or closed (`closed: boolean`, open
... [4087 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/g.sh <<'EOF'
set -e
T=apps/react-vite
V(){ echo "cd $T && yarn vitest run $1"; }
ursus new feature ANSWERS --parent APP --title "Answers" --text "A comment can be marked as the answer to the discussion it is in."
ursus new feature REPORTS --parent APP --title "Reports" --text "A person can report somebody else's comment to the admins of the team."

ursus new domain DOM-ANSWER --parent ANSWERS --title "Answer" --text "A discussion has at most one of its comments marked as its answer; marking another one replaces it. Only the person who started the discussion and the admins of its team mark and unmark. A discussion is answered exactly while the marked comment exists; deleting that comment leaves it unanswered. The answer comes first among the comments, before all pages of them are cut; the others keep their order. Decided for the owner: the person who started the discussion may mark any comment of it, their own included." \
  --verification "$(V src/testing/mocks/handlers/__tests__/answers.test.ts)" --assert "at most one answer, the new mark replaces the old" --assert "answer is first, also when it would be on a later page" --assert "deleting the answer leaves the discussion unanswered"

ursus new api_contract API-ANSWER --parent ANSWERS --title "Answer endpoints" --link implements:DOM-ANSWER --text "PUT {API_URL}/comments/:id/answer marks and DELETE on the same URL unmarks; no body; success is 200 with the comment, persisted. 401 when not signed in; 404 \`Comment not found\` when the comment does not exist or the caller cannot see its discussion; 403 for a caller who is neither the discussion's author nor an admin; 409 \`Discussion is closed\` on a closed discussion. Marking the answer again and unmarking a comment that is not the answer succeed and change nothing. Every answer that holds a comment has \`isAnswer\`, every answer that holds a discussion has \`answered\`. Create and edit requests cannot set either." \
  --verification "$(V src/testing/mocks/handlers/__tests__/answers.test.ts)" --assert "status codes and messages, refusals change nothing" --assert "isAnswer and answered in every answer that holds a comment or discussion" --assert "create and edit cannot set the answer"

ursus new behavior ANSWER-API --parent ANSWERS --title "The API marks answers" --link implements:API-ANSWER --link implements:DOM-ANSWER --link depends_on:CLOSE-API --link depends_on:ACTIVITY-API --text "The mocked API stores, orders and answers answers as API-ANSWER and DOM-ANSWER say, and records marking and unmarking in the activity." \
  --verification "$(V src/testing/mocks/handlers/__tests__/answers.test.ts)" --assert "author and admin may mark, others and other teams may not" --assert "one activity entry per change, none for a request that changes nothing or is refused"

ursus new behavior ANSWER-UI --parent ANSWERS --title "Answers are marked on the page and seen in the list" --link implements:API-ANSWER --link implements
... [7346 more characters]
````
<details><summary>result, 5571 chars</summary>

````
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/domains/DOM-REPORT.json
created nodes/policies/POL-REPORT-PRIVATE.json
created nodes/api_contracts/API-REPORTS.json
created nodes/behaviors/REPORT-API.json
created nodes/behaviors/REPORT-UI.json
created nodes/behaviors/REPORTS-PAGE.json
linked
linked
edited
edited
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, POL-CLOSED-FROZEN, POL-CONFIRM, CLOSE-UI, POL-ACTIVITY-COMPLETE, POL-MUTED-QUIET, ACTIVITY-PAGE, DOM-ACTIVITY, ANSWERS, REPORTS, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, DOM-REPORT, POL-REPORT-PRIVATE, API-REPORTS, REPORT-API, REPORT-UI, REPORTS-PAGE
Changed, but not in what they say: POL-DISC-CODE, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-COMMENT-COUNT	The list shows how many comments each discussion has	via API-DISC-LIST
API-ACTIVITY	GET /activity	via DOM-ACTIVITY
ACTIVITY-API	The API records and lists activity	via DOM-ACTIVITY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 43 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 43 nodes
POL-ACTIVITY-COMPLETE	Whatever anybody does in a discussion is in the activity	binds 43 nodes
POL-MUTED-QUIET	A muted discussion does not make itself heard	binds 43 nodes
POL-REPORT-PRIVATE	A report is confidential	binds 43 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

API-DISC-LIST [api_contract]: GET /discussions with search, sort and page (in DISC, constrains DISC-API-LIST, constrains DISC-API-PIN, constrains DISC-API-WRITE, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-PIN-UI, constrains DISC-SEARCH, constrains DISC-SORT, implements DOM-DISC-LIST)
POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes (constrains APP)
POL-CONFIRM [poli
... [3071 more characters]
````
</details>

The graph passes `check --strict`. Now the code, starting with the mocked API.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/api.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f,old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)
M='src/testing/mocks/'
f=M+'db.ts'
sub(f,"    closed: Boolean,\n","    closed: Boolean,\n    // the comment marked as the answer, if any\n    answerId: String,\n")
sub(f,"    discussionId: String,\n  },\n};","""    discussionId: String,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    discussionId: String,
    teamId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
};""")
f=M+'utils.ts'
sub(f,"""// The one way to answer with a stored discussion: what the caller gets to see
export function discussionAnswer<T extends { id: string; authorId: string }>(
  discussion: T,
  user: { id?: string; teamId?: string } | null | undefined,
) {
  return {
    ...hideFormerAuthor(discussion, user?.teamId),
""","""// answered exactly while the marked comment exists
export const isAnswered = (discussionId: string, answerId: string) =>
  !!answerId &&
  db.comment.count({
    where: {
      id: { equals: answerId },
      discussionId: { equals: discussionId },
    },
  }) > 0;

// The one way to answer with a stored discussion: what the caller gets to see
export function discussionAnswer<
  T extends { id: string; authorId: string; answerId: string },
>(discussion: T, user: { id?: string; teamId?: string } | null | undefined) {
  const { answerId, ...rest } = discussion;
  return {
    ...hideFormerAuthor(rest, user?.teamId),
    answered: isAnswered(discussion.id, answerId),
""")
f=M+'handlers/discussions.ts'
sub(f,"  discussionAnswer,\n  isMuted,","  discussionAnswer,\n  isAnswered,\n  isMuted,")
sub(f,".map(({ authorId, ...discussion }) => ({",".map(({ authorId, answerId, ...discussion }) => ({")
sub(f,"          muted: isMuted(user?.id, discussion.id),\n","          muted: isMuted(user?.id, discussion.id),\n          answered: isAnswered(discussion.id, answerId),\n")
sub(f,"      return HttpResponse.json({ ...result, muted: false });","""      return HttpResponse.json({
        ...discussionAnswer(result, user),
        muted: false,
      });""")
sub(f,"""        db.mute.deleteMany(itsRecords);
""","""        db.mute.deleteMany(itsRecords);
        db.report.deleteMany(itsRecords);
""")
sub(f,"""        await persistDb('mute');
        return""","""        await persistDb('mute');
        await persistDb('report');
        return""")
f=M+'handlers/comments.ts'
sub(f,"""type CreateCommentBody = {
  body: string;
  discussionId: string;
};
""","""type CreateCommentBody = {
  body: string;
  discussionId: string;
};

const setAnswer = async (
  cookies: Record<string, string>,
  commentId: string,
  marked: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json
... [23460 more characters]
````
<details><summary>result, 2694 chars</summary>

````
      env: {
        browser: true,
        node: true,
        es6: true,
      },
      extends: [
        'eslint:recommended',
        'plugin:import/errors',
        'plugin:import/warnings',
        'plugin:import/typescript',
        'plugin:@typescript-eslint/recommended',
        'plugin:react/recommended',
        'plugin:react-hooks/recommended',
        'plugin:jsx-a11y/recommended',
        'plugin:prettier/recommended',
        'plugin:testing-library/react',
        'plugin:jest-dom/recommended',
        'plugin:tailwindcss/recommended',
        'plugin:vitest/legacy-recommended',
      ],
      rules: {
        'import/no-restricted-paths': [
          'error',
          {
            zones: [
              // disables cross-feature imports:
              // eg. src/features/discussions should not import from src/features/comments, etc.
              {
                target: './src/features/auth',
                from: './src/features',
                except: ['./auth'],
              },
              {
                target: './src/features/comments',
                from: './src/features',
                except: ['./comments'],
              },
              {
                target: './src/features/discussions',
                from: './src/features',
                except: ['./discussions'],
              },
              {
                target: './src/features/teams',
                from: './src/features',
                except: ['./teams'],
              },
              {
                target: './src/features/users',
                from: './src/features',
                except: ['./users'],
              },
              // enforce unidirectional codebase:

              // e.g. src/app can import from src/features but not the other way around
              {
                target: './src/features',
                from: './src/app',
              },

              // e.g src/features and src/app can import from these shared modules but not the other way around
              {
                target: [
                  './src/components',
                  './src/hooks',
                  './src/lib',
                  './src/types',
                  './src/utils',
                ],
                from: ['./src/features', './src/app'],
              },
            ],
          },
        ],
        'import/no-cycle': 'error',
        'linebreak-style': ['error', 'unix'],
        'react/prop-types': 'off',
        'i
... [194 more characters]
````
</details>

Adding the ESLint zone for the new feature folder, then writing the tests.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='.eslintrc.cjs'
s=open(f).read().replace("""              {
                target: './src/features/teams',""","""              {
                target: './src/features/reports',
                from: './src/features',
                except: ['./reports'],
              },
              {
                target: './src/features/teams',""")
open(f,'w').write(s)
EOF
mv src/features/comments/api/{mark,set}-answer.ts; sed -i 's#../api/mark-answer#../api/set-answer#' src/features/comments/components/answer-comment.tsx

cat > src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import { createUser, loginAsUser } from '@/testing/test-utils';

import { send, signInAdmin } from './drafts-api';

const setup = async () => {
  const admin = await signInAdmin();
  const author = await createUser({ role: 'USER', teamId: admin.teamId });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const discussion = await db.discussion.create({
    title: 'Question',
    body: 'Text',
    teamId: admin.teamId,
    authorId: author.id,
  });
  const comments = Array.from({ length: 12 }, (_, i) =>
    db.comment.create({
      body: `c${i}`,
      discussionId: discussion.id,
      authorId: member.id,
      createdAt: 1000 + i,
    }),
  );
  return { admin, author, member, discussion, comments };
};

const url = (id: string) => `/comments/${id}/answer`;

const page = async (discussionId: string, n = 1) => {
  const { body } = await send(
    'GET',
    `/comments?discussionId=${discussionId}&page=${n}`,
  );
  return body.data.map((c: any) => (c.isAnswer ? `*${c.body}` : c.body));
};

const answered = async (discussionId: string) => {
  const one = await send('GET', `/discussions/${discussionId}`);
  const list = await send('GET', '/discussions');
  const listed = list.body.data.find((d: any) => d.id === discussionId);
  expect(listed.answered).toBe(one.body.data.answered);
  expect(listed).not.toHaveProperty('answerId');
  expect(one.body.data).not.toHaveProperty('answerId');
  return one.body.data.answered;
};

const activity = async () =>
  (await send('GET', '/activity')).body.data.map((e: any) => e.type);

test('one answer, first before the pages are cut, replaced and unmarked', async () => {
  const { author, discussion, comments } = await setup();
  await loginAsUser(author);
  expect(await answered(discussion.id)).toBe(false);

  const marked = await send('PUT', url(comments[11].id));
  expect(marked).toMatchObject({
    status: 200,
    body: { id: comments[11].id, isAnswer: true },
  });
  expect((await send('PUT', url(comments[11].id))).status).toBe(200);
  expect(await answered(discussion.id)).toBe(true);
  expect(await page(discussion.id)).toEqual([
    '*c11',
    ...Array.from({ length: 9 }, (_, i) => `c${i}`),
  ]);
  expect(awa
... [20005 more characters]
````
<details><summary>result, 8352 chars</summary>

````
61:    ['discussion_unpinned', 'unpinned'],
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import ActivityRoute from '../activity';
import AppRoot from '../root';

const wait = { timeout: 4000 };

const setUp = async (role = 'USER') => {
  const user = await createUser({
    role,
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const { id } = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
  });
  const record = (type: string, createdAt: number) =>
    db.activity.create({
      type,
      actorId: user.id,
      discussionId: id,
      teamId: user.teamId,
      createdAt,
    });
  return { user, id, record };
};

const open = (user: object, url = '/app/activity') =>
  renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    routes: [{ path: '/elsewhere', element: <p>Elsewhere</p> }],
  });

const items = async () =>
  within(
    await screen.findByRole('list', { name: 'activity' }, wait),
  ).getAllByRole('listitem');

test('each entry says who did what where and when', async () => {
  const { user, id, record } = await setUp();
  const at = new Date(2026, 2, 3, 14, 5).getTime();
  const sentences = [
    ['discussion_created', 'started'],
    ['discussion_edited', 'edited'],
    ['comment_added', 'commented on'],
    ['comment_deleted', 'deleted a comment on'],
    ['discussion_closed', 'closed'],
    ['discussion_reopened', 'reopened'],
    ['discussion_pinned', 'pinned'],
    ['discussion_unpinned', 'unpinned'],
  ];
  sentences.forEach(([type], i) => record(type, at - i * 60_000));

  await open(user);

  const entries = await items();
  expect(entries).toHaveLength(sentences.length);
  sentences.forEach(([, verb], i) => {
    expect(entries[i]).toHaveTextContent(`Ann Lee ${verb} Summer party`);
  });
  expect(entries[0]).toHaveTextContent('3 Mar 2026, 14:05');
  expect(
    within(entries[0]).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', `/app/discussions/${id}`);
});

test('the address holds the page', async () => {
  const { user, record } = await setUp();
  record('discussion_created', 1);
  for (let i = 0; i < 20; i++) record('comment_added', 100 + i);

  await open(user, '/app/activity?page=2');

  const entries = await items();
  expect(entries).toHaveLength(1);
  expect(entries[0]).toHaveTextContent('started');
});

test('without entri
... [5852 more characters]
````
</details>

`check-types` and `lint` pass. Four tests fail; also, Prettier touched `src/index.css`, which I'll revert.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src/index.css
python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/activity.test.tsx'
s=open(f).read().replace("""    ['discussion_unpinned', 'unpinned'],
""","""    ['discussion_unpinned', 'unpinned'],
    ['answer_marked', 'marked an answer on'],
    ['answer_unmarked', 'unmarked the answer of'],
""")
open(f,'w').write(s)
EOF
yarn vitest run 2>&1 | grep -E "✓|✗|×|FAIL|Error:|Tests |Test Files|❯ src" | grep -v "✓" | head -30
````
<details><summary>result, 2261 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts  (4 tests | 2 failed) 6653ms
   × refused reports are not stored 1852ms
   × reports go with their comment or discussion, and only those 1234ms
 ❯ src/app/routes/app/__tests__/reports.test.tsx  (3 tests | 1 failed) 5757ms
   × opening the page again shows what was reported since 4450ms
 ❯ src/app/routes/app/discussions/__tests__/discussion-report.test.tsx  (4 tests | 1 failed) 2996ms
   × sending needs a reason, asks first and is silent 857ms
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 6889ms
   × should create, render and delete discussions 6887ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > opening the page again shows what was reported since
TestingLibraryElementError: Unable to find an element with the text: Reason: Later. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 ❯ src/app/routes/app/__tests__/reports.test.tsx:105:18
 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > refused reports are not stored
AssertionError: expected 1 to be +0 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:102:29
 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their comment or discussion, and only those
AssertionError: expected 4 to be 2 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:172:29
 FAIL  src/app/routes/app/discussions/__tests__/discussion-report.test.tsx > sending needs a reason, asks first and is silent
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 ❯ src/app/routes/app/discussions/__tests__/discussion-report.test.tsx:76:40
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
TestingLibraryElementError: Unable to find role="row" and name "Streamlined impactful alliance Today, 03:09 0 comments View Pin Delete Discussion"
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:58:30
 Test Files  4 failed | 40 passed (44)
      Tests  5 failed | 184 passed (189)
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 1,75p src/app/routes/app/discussions/__tests__/discussions.test.tsx; yarn vitest run discussions.test.tsx 2>&1 | grep -E "Tests |Unable|Here are|Name \"" | head
````
<details><summary>result, 1907 chars</summary>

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

import { confirmPublish } from './discussions-page';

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
    await confirmPublish();

    await waitFor(() => expect(drawer).not.toBeInTheDocument());

    const row = await screen.findByRole(
      'row',
      {
        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} 0 comments View Pin Delete Discussion`,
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
      Tests  1 passed (1)
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(f,o,n):
    s=open(f).read(); assert o in s,(f,o); open(f,'w').write(s.replace(o,n,1))
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
# the mock database keeps records between the tests of a file
sub(f,"const list = async () => (await send('GET', '/reports')).body.data;","""const list = async () => (await send('GET', '/reports')).body.data;

// the mock database keeps records between the tests of a file
const stored = (teamId: string) =>
  db.report.findMany({ where: { teamId: { equals: teamId } } });""")
sub(f,"expect(db.report.count()).toBe(0);","expect(stored(admin.teamId)).toEqual([]);")
sub(f,"expect(db.report.count()).toBe(2);","expect(stored(admin.teamId)).toHaveLength(2);")
sub(f,"expect(db.report.getAll().map((r) => r.commentId)).toEqual([kept.id]);","expect(stored(admin.teamId).map((r) => r.commentId)).toEqual([kept.id]);")
f='src/app/routes/app/__tests__/reports.test.tsx'
sub(f,"""    url: '/app/reports',
  });
  await screen""","""    url: '/app/reports',
    routes: [{ path: '/elsewhere', element: <p>Elsewhere</p> }],
  });
  await screen""")
sub(f,"await router.navigate('/');","""await router.navigate('/elsewhere');
  await screen.findByText('Elsewhere');""")
sub(f,"expect(db.report.count()).toBe(1);","expect(reportsOf(admin.teamId)).toBe(1);")
sub(f,"expect(db.report.count()).toBe(0);","expect(reportsOf(admin.teamId)).toBe(0);")
sub(f,"const render = (","""const reportsOf = (teamId: string) =>
  db.report.count({ where: { teamId: { equals: teamId } } });

const render = (""")
f='src/app/routes/app/discussions/__tests__/discussion-report.test.tsx'
sub(f,"await userEvent.click(within(drawer).getByRole('button', { name: 'Close' }));","await userEvent.keyboard('{Escape}');")
sub(f,"const setup = async (role: string, closed = false) => {","""const reportsOn = (id: string) =>
  db.report
    .findMany({ where: { discussionId: { equals: id } } })
    .map((report) => report.reason);

const setup = async (role: string, closed = false) => {""")
sub(f,"  await screen.findByText('Theirs', {}, wait);\n};","  await screen.findByText('Theirs', {}, wait);\n  return id;\n};")
sub(f,"await setup('USER');\n  await userEvent","const id = await setup('USER');\n  await userEvent")
sub(f,"expect(db.report.count()).toBe(0);","expect(reportsOn(id)).toEqual([]);")
sub(f,"expect(db.report.getAll()).toMatchObject([{ reason: 'Rude' }]);","expect(reportsOn(id)).toEqual(['Rude']);")
EOF
npx prettier --write 'src/**/__tests__/*' >/dev/null; yarn vitest run 2>&1 | grep -E "×|FAIL|Error:|Tests |Test Files|❯ src" | head -30; yarn check-types 2>&1|tail -3; yarn lint 2>&1|tail -5; git status --short | grep -v specgraph | grep -v '??'
````
<details><summary>result, 867 chars</summary>

````
 Test Files  44 passed (44)
      Tests  189 passed (189)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.39s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.39s.
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/app/routes/app/__tests__/activity.test.tsx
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
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat >> src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx <<'EOF'

test('a list seen before follows marking and deleting the answer', async () => {
  const { user, id } = await setup('ADMIN');
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });
  const row = () => screen.findByRole('row', { name: /Question/ }, wait);
  const open = async () => {
    await router.navigate(`/app/discussions/${id}`);
    await screen.findByText('Two', {}, wait);
  };
  expect(await row()).not.toHaveTextContent('Answered');

  await open();
  await userEvent.click(
    within(items()[0]).getByRole('button', { name: 'Mark as answer' }),
  );
  await screen.findByRole('button', { name: 'Unmark answer' }, wait);
  await router.navigate('/app/discussions');
  await waitFor(
    async () => expect(await row()).toHaveTextContent('Answered'),
    wait,
  );

  await open();
  await userEvent.click(
    within(items()[0]).getByRole('button', { name: 'Delete Comment' }),
  );
  await userEvent.click(
    within(await screen.findByRole('dialog')).getByRole('button', {
      name: 'Delete Comment',
    }),
  );
  await waitFor(() => expect(items()).toHaveLength(1), wait);
  await router.navigate('/app/discussions');
  await waitFor(
    async () => expect(await row()).not.toHaveTextContent('Answered'),
    wait,
  );
});
EOF
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
s=open(f).read().replace("""  await report(spam.id, 'Advert');

""","""  await report(spam.id, 'Advert');
  // the order goes by time, not by the order of storing
  db.report.update({
    where: { id: { equals: first.body.id } },
    data: { createdAt: 1000 },
  });

""")
open(f,'w').write(s)
EOF
npx prettier --write 'src/**/__tests__/*' >/dev/null
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
A='answers.test'; R='reports.test.ts'; UA='discussion-answer'; UR='discussion-report'; P='__tests__/reports.test.tsx'
M=[
 (H+'comments.ts',"Number(b.id === answerId) - Number(a.id === answerId)","0",A),
 (H+'comments.ts',"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",A),
 (H+'comments.ts',"user?.role !== 'ADMIN' && discussion","true && discussion",A),
 (H+'comments.ts',"if (discussion.closed) {\n      return discussionClosed();\n    }\n    const isMarked","const isMarked",A),
 (H+'comments.ts',"if (marked !== isMarked) {","if (true) {",A),
 (H+'comments.ts',"isAnswer: discussion?.answerId === result.id","isAnswer: false",A),
 (H+'comments.ts',"db.report.deleteMany({","db.report.count({",R),
 (H+'discussions.ts',"db.report.deleteMany(itsRecords);","",R),
 ('src/testing/mocks/utils.ts',"db.comment.count({\n    where: {\n      id: { equals: answerId },","1 || db.comment.count({\n    where: {\n      id
... [2013 more characters]
````
<details><summary>result, 1530 chars</summary>

````
caught comments.ts Number(b.id === answerId) - Number(a.id === answer
caught comments.ts user?.role !== 'ADMIN' && discussion.authorId !== 
caught comments.ts user?.role !== 'ADMIN' && discussion
caught comments.ts if (discussion.closed) {       return discussionCl
caught comments.ts if (marked !== isMarked) {
caught comments.ts isAnswer: discussion?.answerId === result.id
caught comments.ts db.report.deleteMany({
caught discussions.ts db.report.deleteMany(itsRecords);
caught utils.ts db.comment.count({     where: {       id: { equals
caught reports.ts typeof data.reason === 'string' ? data.reason.trim
caught reports.ts comment.authorId === user?.id
caught reports.ts if (user?.role !== 'ADMIN') {
caught reports.ts findMany({ where: { teamId: { equals: teamId } } }
caught reports.ts             teamId: { equals: teamId }, 
SURVIVED reports.ts .sort((a, b) => b.createdAt - a.createdAt)
caught authorization.tsx user.role === 'ADMIN' || discussion.author?.id ===
caught comments-list.tsx canAnswer && !isClosed
caught set-answer.ts queryClient.invalidateQueries({ queryKey: ['discus
caught comments-list.tsx comment.author?.id !== user.data?.id &&
caught create-report.ts z.string().trim().min(1, 'Required'), });
caught report-comment.tsx onSubmit={setToSend}
caught reports-list.tsx       triggerButton={
caught get-reports.ts gcTime: 0,
caught reports.tsx allowedRoles={[ROLES.ADMIN]}
caught dashboard-layout.tsx checkAccess({ allowedRoles: [ROLES.ADMIN] }) && { 
 28 files changed, 299 insertions(+), 29 deletions(-)
````
</details>

One property survived: no test would notice if reports stopped being ordered by time. I'll fix that test.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
import re
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
s=open(f).read()
a=s.index("  await report(spam.id, 'Advert');"); b=s.index("  db.user.delete({ where: { id: { equals: reporter.id } } });")
s=s[:a]+"""  const second = await report(spam.id, 'Advert');
  // the order goes by time, not by the order of storing
  db.report.update({
    where: { id: { equals: second.body.id } },
    data: { createdAt: 1000 },
  });

  await loginAsUser(admin);
  const data = await list();
  expect(data).toEqual([
    {
      id: first.body.id,
      reason: 'Insulting',
      reportedBy: 'Rea Test',
      commentAuthor: 'Wen Test',
      commentBody: 'Rude',
      discussionId: discussion.id,
      createdAt: expect.any(Number),
    },
    expect.objectContaining({ reason: 'Advert', commentBody: 'Spam' }),
  ]);

"""+s[b:]
s=s.replace("expect((await list())[1]).toMatchObject({","expect((await list())[0]).toMatchObject({")
open(f,'w').write(s)
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/reports.test.ts >/dev/null
yarn vitest run reports.test.ts 2>&1 | grep -E "Tests |×"
F=src/testing/mocks/handlers/reports.ts; cp $F /tmp/r; sed -i '/\.sort((a, b) => b.createdAt - a.createdAt)/d' $F; yarn vitest run reports.test.ts 2>&1 | grep -E "Tests |×"; cp /tmp/r $F
cat e2e/tests/smoke.spec.ts | head -30; cat playwright.config.ts; cat .env* 2>/dev/null; ls; ls -a
````
<details><summary>result, 3658 chars</summary>

````
      Tests  7 passed (7)
   × admins read exactly these facts, newest first, and remove reports 647ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 6 passed (7)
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
  await page.getByRole('button', { name: 'Publish' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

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
    
... [1158 more characters]
````
</details>

The ordering test now catches that break. Next, the real app in Chromium: the repository's e2e smoke test, then my own script through both features.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > zz-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  webServer: { ...(base.webServer as object), timeout: 60000 },
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
ls e2e; timeout 200 yarn playwright test -c zz-pw.config.ts 2>&1 | tail -30; git status --short | grep -v specgraph
````
<details><summary>result, 1812 chars</summary>

````
tests
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c zz-pw.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (25.1s)
Done in 25.75s.
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/app/routes/app/__tests__/activity.test.tsx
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
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-report.test.tsx
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/set-answer.ts
?? src/features/comments/components/answer-comment.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
?? src/testing/mocks/handlers/reports.ts
?? zz-pw.config.ts
````
</details>

The e2e suite passes (3/3). Now my own run through both features, with screenshots.


**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf zz-pw.config.ts test-results playwright-report e2e/.auth
(yarn dev --port 3000 >/tmp/dev.log 2>&1 &) ; sleep 6
cat > /tmp/walk.js <<'EOF'
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 1200, height: 800 } });
  await p.goto('http://localhost:3000/');
  await p.waitForTimeout(3000);
  const call = (m, path, data) => p.evaluate(async ([m, path, data]) => {
    const r = await fetch('https://api.bulletproofapp.com' + path, { method: m, credentials: 'include',
      headers: { 'Content-Type': 'application/json' }, body: data && JSON.stringify(data) });
    return r.json();
  }, [m, path, data]);
  const reg = (email, extra) => call('POST', '/auth/register', { email, firstName: email[0].toUpperCase(), lastName: 'Test', password: 'password1', ...extra });
  const admin = await reg('a@example.com', { teamName: 'Team' });
  const d = await call('POST', '/discussions', { title: 'Where do we eat?', body: 'Ideas?' });
  await reg('m@example.com', { teamId: admin.user.teamId });
  for (const body of ['Pizza', 'Sushi']) await call('POST', '/comments', { discussionId: d.id, body });
  await call('POST', '/auth/login', { email: 'a@example.com', password: 'password1' });
  await p.goto(`http://localhost:3000/app/discussions/${d.id}`);
  await p.getByRole('button', { name: 'Mark as answer' }).nth(1).click();
  await p.getByRole('button', { name: 'Unmark answer' }).waitFor();
  await p.getByRole('button', { name: 'Report' }).first().click();
  await p.getByLabel('Reason').fill('Off topic');
  await p.getByRole('button', { name: 'Send report' }).click();
  await p.getByRole('dialog', { name: 'Send report' }).getByRole('button', { name: 'Send report' }).click();
  await p.getByRole('dialog').first().waitFor({ state: 'detached' });
  await p.screenshot({ path: '/tmp/disc.png' });
  await p.getByRole('link', { name: 'Reports' }).click();
  await p.getByText('Reason: Off topic').waitFor();
  await p.screenshot({ path: '/tmp/reports.png' });
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByText('Answered').waitFor();
  console.log('ok');
  await b.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
EOF
NODE_PATH=$(npm root -g) timeout 90 node /tmp/walk.js; pkill -f "vite --port 3000"; git status --short | grep -c .
````
<details><summary>result, 5 chars</summary>

````
ok
50
````
</details>

**25. Read** 
````
{
 "file_path": "/tmp/disc.png"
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
 "file_path": "/tmp/reports.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react; git status --short | grep -v specgraph; ursus context --since HEAD --checks | head -60; ursus context ANSWER-UI REPORTS-PAGE REPORT-UI ANSWER-API REPORT-API --rule-titles | grep -c .
````
<details><summary>result, 5626 chars</summary>

````
 M apps/react-vite/.eslintrc.cjs
 M apps/react-vite/src/app/router.tsx
 M apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/layouts/dashboard-layout.tsx
 M apps/react-vite/src/config/paths.ts
 M apps/react-vite/src/features/activity/components/activity-list.tsx
 M apps/react-vite/src/features/comments/components/comments-list.tsx
 M apps/react-vite/src/features/comments/components/comments.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/lib/authorization.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/testing/mocks/utils.ts
 M apps/react-vite/src/types/api.ts
?? apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-report.test.tsx
?? apps/react-vite/src/app/routes/app/reports.tsx
?? apps/react-vite/src/features/comments/api/set-answer.ts
?? apps/react-vite/src/features/comments/components/answer-comment.tsx
?? apps/react-vite/src/features/reports/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/answers.test.ts
?? apps/react-vite/src/testing/mocks/handlers/__tests__/reports.test.ts
?? apps/react-vite/src/testing/mocks/handlers/reports.ts
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # API-DISC-LIST, DOM-DISC-LIST
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts  # POL-CLOSED-FROZEN, API-CLOSE, DOM-CLOSED
  - 409 Discussion is closed for edit, new comment and comment deletion, admins and comment authors included, nothing changed
  - delete, pin and unpin still work on a closed discussion
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx  # POL-CONFIRM
  - publishing a draft and submitting a new discussion happen only after the Publish button of the dialog
  - Cancel publishes nothing and keeps the typed text
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx  # CLOSE-UI
  - close and reopen o
... [3126 more characters]
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='src/testing/mocks/handlers/users.ts'
s=open(f).read()
o="""      const data = (await request.json()) as ProfileBody;
"""
n="""      // only what the profile form holds: nobody makes themselves an admin
      // or moves to another team, and so reads what is not theirs to read
      const { email, firstName, lastName, bio } =
        (await request.json()) as ProfileBody;
"""
assert o in s
s=s.replace(o,n).replace("""        data,
      });
      await persistDb('user');""","""        data: { email, firstName, lastName, bio },
      });
      await persistDb('user');""")
open(f,'w').write(s)
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
open(f,'a').write("""
test('a member cannot become an admin through the profile', async () => {
  const { admin, reporter } = await setup();
  await loginAsUser(reporter);
  await send('PATCH', '/users/profile', {
    bio: 'New',
    role: 'ADMIN',
    teamId: 'another',
  });
  const stored = db.user.findFirst({
    where: { id: { equals: reporter.id } },
  });
  expect(stored).toMatchObject({
    bio: 'New',
    role: 'USER',
    teamId: admin.teamId,
  });
  expect((await send('GET', '/reports')).status).toBe(403);
});

test('admins see reports of muted discussions and about themselves', async () => {
  const { admin, reporter, discussion } = await setup();
  const own = db.comment.create({
    body: 'By the admin',
    discussionId: discussion.id,
    authorId: admin.id,
  });
  await send('PUT', `/discussions/${discussion.id}/mute`);
  await loginAsUser(reporter);
  await report(own.id);
  await loginAsUser(admin);
  expect(await list()).toMatchObject([{ commentBody: 'By the admin' }]);
});
""")
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/reports.test.ts src/testing/mocks/handlers/users.ts >/dev/null
cd ../..
R="cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/reports.test.ts"
ursus edit POL-REPORT-PRIVATE --verification "$R" --assert "a member cannot make themselves an admin or change team through the profile" --constraint "PATCH /users/profile changes only email, firstName, lastName and bio; anything else sent with it, such as the role or the team, is ignored."
ursus edit DOM-REPORT --verification "$R" --assert "a person can report a comment again, closed discussions included, and admins see reports of muted discussions and about their own comments"
ursus edit ANSWER-UI --verification "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx" --assert "a list seen before follows marking and deleting the answer"
ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD | head -20
cd apps/react-vite; yarn vitest run 2>&1 | grep -E "×|Tests |Test Files"; yarn check-types 2>&1|tail -3; yarn lint 2>&1|tail -4; git status --short | grep -E "css|json|db" | grep -v specgraph; mkdir -p /work/handoff
````
<details><summary>result, 1883 chars</summary>

````
edited
edited
edited
ok: 0 error(s), 0 warning(s)
fmt=0
Changed: API-DISC-LIST, POL-CLOSED-FROZEN, POL-CONFIRM, CLOSE-UI, POL-ACTIVITY-COMPLETE, POL-MUTED-QUIET, ACTIVITY-PAGE, DOM-ACTIVITY, ANSWERS, REPORTS, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, DOM-REPORT, POL-REPORT-PRIVATE, API-REPORTS, REPORT-API, REPORT-UI, REPORTS-PAGE
Changed, but not in what they say: POL-DISC-CODE, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-COMMENT-COUNT	The list shows how many comments each discussion has	via API-DISC-LIST
API-ACTIVITY	GET /activity	via DOM-ACTIVITY
ACTIVITY-API	The API records and lists activity	via DOM-ACTIVITY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 43 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 43 nodes
POL-ACTIVITY-COMPLETE	Whatever anybody does in a discussion is in the activity	binds 43 nodes
POL-MUTED-QUIET	A muted discussion does not make itself heard	binds 43 nodes
POL-REPORT-PRIVATE	A report is confidential	binds 43 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 Test Files  44 passed (44)
      Tests  192 passed (192)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.22s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.08s.
 M src/testing/mocks/db.ts
````
</details>

**29. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. **Older rules met the request** (minor). Activity must record "whatever anybody does in a discussion", closed discussions allow no change "in it", muted discussions stay quiet, irreversible actions ask first. A confidential report cannot be in the activity. I wanted the request to settle these. I changed each rule no more than needed and listed it under Open decisions in the commit. `ursus context` made the clashes easy to find.
2. **"Send report" and POL-CONFIRM** (minor, guess). The request names a form with "Send report"; the rule says whatever cannot be taken back asks first. The sender cannot withdraw a report, so the form's button now opens a confirmation. The owner may prefer to drop that step.
3. **Mock database is not emptied between tests** (minor). `resetDb` only clears localStorage, so records stay for the rest of a test file. My first counts over all reports failed. I scoped them by team or discussion.
4. **`discussions.test.tsx` is flaky** (minor). It failed once in a full run: the expected row time is taken from the test's own `createdAt`, the shown one from the server, and they can fall in different minutes. It passed alone and in later runs. Left as is.
5. **`prettier --write src` rewrote `src/index.css`** (minor), a file I had not touched. Restored it.
6. **Playwright config** (minor). `yarn playwright test` needed the preinstalled Chromium's path and a longer server timeout than 10 s. Used a temporary config and removed it.
7. **Mocked profile endpoint stored any field** (major for this task). `PATCH /users/profile` accepted `role` and `teamId`, so a member could become admin and read reports. Restricted it to the form's four fields.
8. **Seen, not changed** (minor). `GET /comments` does not check the caller's team. In the comment list, the date and author show only to who may delete the comment. `.eslintrc.cjs` has no cross-feature zone for `activity`.
EOF
cd /work/bulletproof-react; git diff apps/react-vite/src/testing/mocks/db.ts | head -30; git add -A; git status --short | grep -v "^[AM] "; cat > /tmp/msg <<'EOF'
Add answers to discussions and confidential reports of comments

The discussion's author and admins mark one comment as the answer; it is
listed first and answered discussions say so. Everyone can report another
person's comment; admins handle open reports on /app/reports.

PATCH /users/profile of the mocked API now changes only the profile fields,
since a member could otherwise make themselves admin and read reports.

Open decisions:
- Sending a report asks first (the sender cannot withdraw it); alternative: send at once (POL-CONFIRM)
- "Done" asks first; alternative: remove at once (POL-CONFIRM)
- Reports and their removal are not in the activity. Old: "Not an entry: ..., muting and unmuting (...) and reading." New: adds "reporting a comment and removing a report" (POL-ACTIVITY-COMPLETE)
- Comments of closed discussions can be reported. Old exceptions: delete,
... [1183 more characters]
````
<details><summary>result, 907 chars</summary>

````
diff --git a/apps/react-vite/src/testing/mocks/db.ts b/apps/react-vite/src/testing/mocks/db.ts
index 34692fb..6bd82fb 100644
--- a/apps/react-vite/src/testing/mocks/db.ts
+++ b/apps/react-vite/src/testing/mocks/db.ts
@@ -28,6 +28,8 @@ const models = {
     pinned: Boolean,
     draft: Boolean,
     closed: Boolean,
+    // the comment marked as the answer, if any
+    answerId: String,
     createdAt: Date.now,
   },
   comment: {
@@ -50,6 +52,15 @@ const models = {
     userId: String,
     discussionId: String,
   },
+  report: {
+    id: primaryKey(nanoid),
+    commentId: String,
+    discussionId: String,
+    teamId: String,
+    reporterId: String,
+    reason: String,
+    createdAt: Date.now,
+  },
 };
 
 export const db = factory(models);
bb44f51 Add answers to discussions and confidential reports of comments
0
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Both features are built in `apps/react-vite` and its mocked API, with the spec graph updated, in one commit (`bb44f51`).

**Built**
- **Answers:** the discussion's author and admins can "Mark as answer" and "Unmark answer". The answer is listed first, even if it would have been on a later page, and carries "Answer". Answered discussions show "Answered" in the list.
- **Reports:** "Report" appears on other people's comments. Admins get a "Reports" page at `/app/reports` with "Done". Deleting a comment or its discussion removes its reports.
- **A fix you didn't ask for:** the mocked `PATCH /users/profile` accepted any field, so a member could make themselves admin and read reports. It now changes only name, email and bio.

**Decisions to check**
- **Extra confirmations:** "Send report" and "Done" both ask first, because the project requires it for anything that can't be undone. You may want to drop the one on sending.
- **Closed discussions:** answers can't be marked or unmarked, but comments can still be reported.
- **Activity:** marking and unmarking an answer are listed there; reports never are.
- **Muting:** admins see reports even from discussions they have muted.
- **Admins and repeats:** admins see reports about their own comments, and one person can report the same comment more than once.
- **Own comments:** the discussion's author can mark their own comment as the answer.

The commit message lists every decision with its alternative, including where I had to adjust an older project rule.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 192 of 192 passed |
| `yarn check-types`, `yarn lint` | clean |
| Playwright e2e (temporary config for the installed Chromium) | 3 of 3 passed, run before the profile fix |
| Own browser run: mark answer, send report, Reports page | worked |
| `ursus check --strict`, `ursus sync` | no errors or warnings |

I also broke 25 behaviours on purpose to see whether the tests notice. They missed one, the report ordering; I fixed that test and it now catches it.

**Noticed but left alone**
- `GET /comments` doesn't check the caller's team, so another team's comments can be read by discussion ID. It's worth fixing soon.
- Only people who can delete a comment see its date and author.
- One existing test, `discussions.test.tsx`, can fail when a run crosses a minute boundary; it did once.

The work log is in `/work/handoff/worklog.md`.
