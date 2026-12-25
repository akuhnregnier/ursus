# 2 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16232 chars</summary>

````
488adc8 Add closing of discussions, confirmation for publishing, comment counts and Former member
34042d8 Add private discussion drafts and ask before discarding typed text
3450985 Initial commit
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
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a 
... [13732 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 12245 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes and reopens discussions
    CLOSE-UI [behavior]: Admins close and reopen on the discussion page
    DOM-CLOSED [domain]: Closed discussion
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
    API-DRAFT [api_contract]: Draft requests of the discussions API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts
    DRAFT-SESSION [behavior]: Signing in or out forgets loaded data
    DRAFT-UI [behavior]: Save as draft and publish in the UI
  FORMS [feature]: Forms
    FORM-GUARD [behavior]: Closing a changed form asks first
  TEAM [feature]: People in the team
    TEAM-LEFT [behavior]: What a removed person wrote stays, under Former member

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is
... [9745 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context CLOSE-API CLOSE-UI DOM-CLOSED API-CLOSE DRAFT-API DRAFT-UI DOM-DRAFT API-DRAFT TEAM-LEFT DISC-COUNT --rule-titles
````
<details><summary>result, 9177 chars</summary>

````
# CLOSE-API [behavior]: The mocked API closes and reopens discussions

The mocked API stores whether a discussion is closed and refuses changes to a closed one.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED

# CLOSE-UI [behavior]: Admins close and reopen on the discussion page

On the page of a published discussion an admin has the button 'Close discussion', or 'Reopen discussion' when it is closed. A closed discussion has the word 'Closed' on its page and in its row of the list. While it is closed the page has no 'Update Discussion', 'Create Comment' or 'Delete Comment' button. The list keeps Pin and Delete. When a change is refused because somebody else closed the discussion meanwhile, the page loads it anew and shows it as closed; a form that is open with typed text stays open.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSED
Depends on: CLOSE-API

# DOM-CLOSED [domain]: Closed discussion

A discussion is open or closed (closed: boolean, false when created, the same for everyone in the team). Only an ADMIN of its team can close or reopen it. A closed discussion can still be deleted, pinned and unpinned. Decided for the owner: a draft cannot be closed, because nothing has been agreed on in a text nobody else has seen. Decided for the owner: closing and reopening ask no confirmation, since each undoes the other.

Rules: the shared ones
In: CLOSE

# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the updated discussion, persisted. Every discussion in every answer carries closed: boolean (stored mock data without it loads as open; create and edit requests cannot set it). Refusals leave the data unchanged and answer { message }: 401 when not signed in; 403 for a signed-in non-admin; 404 'Discussion not found' when the id is no discussion of the caller's team that the caller can see; 400 'You cannot close a draft' for the caller's own draft. Closing a closed and reopening an open discussion succeed and change nothing. While a discussion is closed, PATCH of it, POST /comments for it and DELETE of one of its comments answer 409 'Discussion is closed'.

Rules: the shared ones
In: CLOSE
Depends on: DOM-CLOSED

# DRAFT-API [behavior]: The mocked API keeps drafts

The mocked API stores, hides and publishes drafts.

Rules: the shared ones
In: DRAFT
Implements: API-DRAFT, DOM-DRAFT

# DRAFT-UI [behavior
... [6677 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e mock-server.ts package.json | grep -v '/components/ui/.*stories'; cat package.json
````
<details><summary>result, 10802 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
mock-server.ts
package.json
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-publish-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/former-member.test.tsx
src/app/routes/app/discussions/__tests__/forms-discard.test.tsx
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
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form-drawer.test.tsx
src/components/ui/form/_
... [8302 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/utils.ts testing/mocks/discussion-access.ts testing/mocks/closed.ts testing/mocks/authors.ts testing/mocks/handlers/discussions.ts
````
<details><summary>result, 19492 chars</summary>

````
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
    closed: Boolean,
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
    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
  );
};

export const storeDb = async (data: string) => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { writeFile } = await import('fs/promises');
    await writeFile(dbFilePath, data);
  } else {
    // If we are running in a browser environment
    window.localStorage.setItem('msw-db', data);
  }
};

export const persistDb = async (model: Model) => {
  if (process.env.NODE_ENV === 'test') return;
  const data = await loadDb();
  data[model] = db[model].getAll();
  await storeDb(JSON.stringify(data));
};

export const initializeDb = async () => {
  const database = await loadDb();
  Object.entries(db).forEach(([key, model]) => {
    const dataEntres = database[key];
    if (dataEntres) {
      dataEntres?.forEach((entry: Record<string, any>) => {
        model.create(entry);
      });
    }
  });
};

export const resetDb 
... [16992 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,users,teams,auth,index}.ts types/api.ts config/paths.ts app/router.tsx
````
<details><summary>result, 16684 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { hideFormerAuthorId, nameAuthor } from '../authors';
import { discussionIsClosed } from '../closed';
import { db, persistDb } from '../db';
import { findVisibleDiscussion } from '../discussion-access';
import { networkDelay, requireAuth } from '../utils';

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

      // the team the authors have to be in to be named
      const teamId =
        db.discussion.findFirst({ where: { id: { equals: discussionId } } })
          ?.teamId ?? user!.teamId;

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
          author: nameAuthor(authorId, teamId),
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
      const discussion =
        data.discussionId && findVisibleDiscussion(data.discussionId, user);
      if (!discussion) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
          { status: 404 },
... [14184 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/routes/app/{dashboard,discussions/discussions,discussions/discussion,users}.tsx utils/format.ts
````
<details><summary>result, 13556 chars</summary>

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
... [11056 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/{get-discussion,get-discussions,delete-discussion,close-discussion,publish-discussion}.ts features/discussions/components/{discussion-view,discussions-list,close-discussion}.tsx
````
<details><summary>result, 13629 chars</summary>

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
  muta
... [11129 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/*.ts features/comments/components/comments-list.tsx features/users/components/users-list.tsx components/ui/table/{table,pagination}.tsx; grep -rn "formatDate\|dayjs\|toLocale\|createdAt" --include=*.ts* . ../e2e ../generators 2>/dev/null | grep -v "__tests__\|testing/mocks"
````
<details><summary>result, 19626 chars</summary>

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

  const { onSuccess, onError, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the list of discussions shows the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    // e.g. closed by somebody else meanwhile: show what is there now
    onError: (...args) => {
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onError?.(...args);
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

  const { onSuccess, onError, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the list of discussions shows the number of com
... [17126 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts app/routes/app/discussions/__tests__/discussions-close.test.tsx; head -80 testing/mocks/handlers/__tests__/discussions-close.test.ts; cat lib/react-query.ts lib/auth.tsx; cat ../vite.config.ts
````
<details><summary>result, 16977 chars</summary>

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
... [14477 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; ursus show CLOSE-API --checks; ursus show POL-COUNT-FORMAT --checks; ursus show CLOSE POL-CLOSED-FROZEN; cat apps/react-vite/src/utils/__tests__/format.test.ts apps/react-vite/mock-server.ts; grep -rn "formatDate\|2[0-9]:[0-9][0-9]\|, 20" apps/react-vite/src --include=*.test.ts* apps/react-vite/e2e | head; ursus new --help | head -40
````
<details><summary>result, 4824 chars</summary>

````
# CLOSE-API [behavior]: The mocked API closes and reopens discussions

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  - close and reopen as stated, after reopening edits and comments work again
  - a closed discussion can be deleted, pinned and unpinned
# POL-COUNT-FORMAT [policy]: How the app shows numbers of things

cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts
  - 0, 1, 2, 99 and 100 are shown as stated
# CLOSE [feature]: Closed discussions

A discussion can be closed as the record of what was agreed, and reopened.
--- links out:
contains	API-CLOSE	Close and reopen endpoints
contains	CLOSE-API	The mocked API closes and reopens discussions
contains	CLOSE-UI	Admins close and reopen on the discussion page
contains	DOM-CLOSED	Closed discussion
--- linked from:
contains	APP	Team discussion app

# POL-CLOSED-FROZEN [policy, hard]: Nothing in a closed discussion changes

A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds whatever changes a discussion or what hangs on it, including what is added later. The API refuses such a request with 409 and the message 'Discussion is closed', leaving the data as it was, and the app does not offer it in the first place. The exceptions are deleting the whole discussion, pinning and unpinning it, and reopening it.
--- links out:
constrains	APP	Team discussion app
--- linked from:
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [2, '2 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
  [1234, '99+ comments'],
])('shows %i as %s', (count, expected) => {
  expect(formatCount(count, 'comment')).toBe(expected);
});
import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } from './src/config/env';
import { initializeDb } from './src/testing/mocks/db';
import { handlers } from './src/testing/mocks/handlers';

const app = express();

app.use(
  cors({
    origin: env.APP_URL,
    credentials: true,
  }),
);

app.use(express.json());
app.use(logger());
app.use(createMiddleware(...handlers));

initializeDb().then(() => {
  console.log('Mock DB initialized');
  app.listen(env.APP_MOCK_API_PORT, () => {
    console.log(
      `Mock API server start
... [2324 more characters]
````
</details>

I've read the graph rules and the code. Now I'm writing the new activity, muting and time rules into the spec graph, before any code.


**12. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/g.sh <<'EOF'
set -x
T='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__
R=src/app/routes/app/__tests__
D=src/app/routes/app/discussions/__tests__
ursus new feature ACTIVITY --parent APP --title "Activity and muting" --text "One page that says what happened in the team's discussions, so that nobody has to ask what is new, and muting for what somebody does not care for."

ursus new policy POL-ACTIVITY-COMPLETE --severity hard --title "Whatever is done in a discussion shows up in the activity" --link constrains:APP \
 --text "The activity is complete: whatever anybody does in a discussion shows up there, including what is added later, which brings its own type of entry. Deleting a discussion is no entry: its entries go with it. Two things are no doing in a discussion: what concerns a draft (POL-DRAFT-PRIVATE), and what somebody sets for themselves only, such as muting. Nothing that happened before the activity existed has to be in it." \
 --verification "$T $H/activity.test.ts" --assert "each action on a published discussion adds its entry: create, publish, edit, comment, delete a comment, close, reopen, pin, unpin"

ursus new domain DOM-ACTIVITY --title "Activity entry" \
 --text "An entry says who did what in which discussion and when. The types are discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned and discussion_unpinned. A team sees the entries of its own discussions, the reader's own actions included, newest first, 20 per page. An entry names the discussion by its current title. Only what changed something is an entry: a refused request, closing a closed or pinning a pinned discussion, deleting a comment that is not deleted and saving an edit that leaves title and text as they were add none. Publishing a draft, like creating a published discussion, is discussion_created; what was done to the draft before is never an entry. When a discussion is deleted, its entries are removed. Decided for the owner: pinning and unpinning are entries of their own types, since they are done to a discussion." \
 --verification "$T $H/activity.test.ts" --assert "no entry for refused requests and for requests that change nothing" --assert "drafts leave no entry, publishing gives discussion_created" --assert "deleting a discussion removes its entries and no others"

ursus new api_contract API-ACTIVITY --title "GET /activity" --link depends_on:DOM-ACTIVITY \
 --text "GET {API_URL}/activity?page=1 answers 200 with { data, meta: { page, total, totalPages } } for the caller's team. Each entry has id, type, actorName (first and last name, or 'Former member'), discussionId, discussionTitle and createdAt, and nothing else about the person. Page is a positive integer; anything else means 1. A page past the end has data: [] with the true total and totalPages. total and totalPages (ceil(total / 20), 0 when empty) count only entries 
... [5614 more characters]
````
<details><summary>result, 15727 chars</summary>

````
+ T='cd apps/react-vite && yarn vitest run'
+ H=src/testing/mocks/handlers/__tests__
+ R=src/app/routes/app/__tests__
+ D=src/app/routes/app/discussions/__tests__
+ ursus new feature ACTIVITY --parent APP --title 'Activity and muting' --text 'One page that says what happened in the team'\''s discussions, so that nobody has to ask what is new, and muting for what somebody does not care for.'
created nodes/features/ACTIVITY.json
+ ursus new policy POL-ACTIVITY-COMPLETE --severity hard --title 'Whatever is done in a discussion shows up in the activity' --link constrains:APP --text 'The activity is complete: whatever anybody does in a discussion shows up there, including what is added later, which brings its own type of entry. Deleting a discussion is no entry: its entries go with it. Two things are no doing in a discussion: what concerns a draft (POL-DRAFT-PRIVATE), and what somebody sets for themselves only, such as muting. Nothing that happened before the activity existed has to be in it.' --verification 'cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts' --assert 'each action on a published discussion adds its entry: create, publish, edit, comment, delete a comment, close, reopen, pin, unpin'
created nodes/policies/POL-ACTIVITY-COMPLETE.json
+ ursus new domain DOM-ACTIVITY --title 'Activity entry' --text 'An entry says who did what in which discussion and when. The types are discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned and discussion_unpinned. A team sees the entries of its own discussions, the reader'\''s own actions included, newest first, 20 per page. An entry names the discussion by its current title. Only what changed something is an entry: a refused request, closing a closed or pinning a pinned discussion, deleting a comment that is not deleted and saving an edit that leaves title and text as they were add none. Publishing a draft, like creating a published discussion, is discussion_created; what was done to the draft before is never an entry. When a discussion is deleted, its entries are removed. Decided for the owner: pinning and unpinning are entries of their own types, since they are done to a discussion.' --verification 'cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts' --assert 'no entry for refused requests and for requests that change nothing' --assert 'drafts leave no entry, 
... [13227 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react; ursus new domain DOM-MUTE --title "Muted discussion" \
 --text "Each person mutes and unmutes discussions for themselves (muted: boolean, false until they mute). Muting changes nothing in the discussion and nothing for anybody else. Anybody who can see a discussion can mute it, whatever their role, a closed one and their own draft too. A muted discussion is in the list like any other. Muting is no activity entry. Unmuting brings the entries back, those from while it was muted too." \
 --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts" --assert "muted per person, for every role, closed and own draft too; no activity entry; unmuting brings entries back"; ursus link ACTIVITY contains DOM-MUTE; ursus check --strict; ursus affected --since HEAD | tail -5
````
<details><summary>result, 337 chars</summary>

````
created nodes/domains/DOM-MUTE.json
linked
ok: 0 error(s), 0 warning(s)
POL-DATE-FORMAT	How the app shows times	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
````
</details>

Graph is clean. Now the mocked API.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/api.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)
    open(f, 'w').write(s)

sub('testing/mocks/db.ts', "    createdAt: Date.now,\n  },\n};", """    createdAt: Date.now,
  },
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};""")

open('testing/mocks/activity.ts','w').write("""import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

// every handler that changes a discussion or what hangs on it calls this
export const recordActivity = async (
  type: ActivityType,
  discussion: { id: string; draft: boolean },
  actorId: string,
) => {
  // nobody may learn of what was done to a draft, not even after publishing
  if (discussion.draft) return;
  db.activity.create({ type, actorId, discussionId: discussion.id });
  await persistDb('activity');
};
""")

open('testing/mocks/mutes.ts','w').write("""import { db } from './db';

export const isMuted = (discussionId: string, userId: string) =>
  db.mute.count({
    where: {
      discussionId: { equals: discussionId },
      userId: { equals: userId },
    },
  }) > 0;

// for every list of what is new: leave out what this gives
export const mutedDiscussionIds = (userId: string) =>
  new Set(
    db.mute
      .findMany({ where: { userId: { equals: userId } } })
      .map((mute) => mute.discussionId),
  );
""")

open('testing/mocks/handlers/activity.ts','w').write("""import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { nameAuthor } from '../authors';
import { db } from '../db';
import { findVisibleDiscussion } from '../discussion-access';
import { mutedDiscussionIds } from '../mutes';
import { parsePage } from '../paging';
import { networkDelay, requireAuth } from '../utils';

const PAGE_SIZE = 20;

export const activityHandlers = [
  http.get(`${env.API_URL}/activity`, async ({ cookies, request }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const page = parsePage(new URL(request.url).searchParams.get('page'));
      const muted = mutedDiscussionIds(user!.id);

      // reversed first, so that of two at the same moment the later one leads
      const entries = db.activity
        .getAll()
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        .flatMap((entry) => {
          if (muted.has(entry.discussionId)) return [];
          // of the reader's team, and nothing they may not see
          const discussion = findVisibleDiscussion(entry.discussionId, user);
          return discussion ? [{ entry,
... [20428 more characters]
````
<details><summary>result, 3313 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/api.py", line 431, in <module>
    sub(f,"import { formatDate } from '@/utils/format';\n","")
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/api.py", line 4, in sub
    assert s.count(old) >= 1, (f, old)
           ^^^^^^^^^^^^^^^^^
AssertionError: ('features/discussions/components/discussions-list.tsx', "import { formatDate } from '@/utils/format';\n")
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m126[0m:[93m21[0m - [91merror[0m[90m TS2304: [0mCannot find name 'DateTime'.

[7m126[0m             return <DateTime date={createdAt} />;
[7m   [0m [91m                    ~~~~~~~~[0m


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:126[0m

error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/features/comments/components/comments-list.tsx
  4:1  error  `@/components/ui/button` import should occur before import of `@/components/ui/date-time`  import/order

/work/bulletproof-react/apps/react-vite/src/features/discussions/components/discussions-list.tsx
   11:23  error  'formatDate' is defined but never used  @typescript-eslint/no-unused-vars
  126:21  error  'DateTime' is not defined               react/jsx-no-undef

✖ 3 problems (3 errors, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
  [36m</div>[39m
[36m</body>[39m
 ❯ Cell src/features/discussions/components/discussions-list.tsx:126:21
    124|           field: 'createdAt',
    125|           Cell({ entry: { createdAt } }) {
    126|             return <DateTime date={createdAt} />;
       |                     ^
    127|           },
    128|         },
 ❯ renderWithHooks node_modules/react-dom/cjs/react-dom.development.js:15486:18
 ❯ mountIndeterminateComponent node_modules/react-dom/cjs/react-dom.development.js:20103:13
 ❯ beginWork node_modules/react-dom/cjs/react-dom.development.js:21626:16
 ❯ beginWork$1 node_modules/react-dom/cjs/react-dom.development.js:27465:14
 ❯ performUnitOfWork node_modules/react-dom/cjs/react-dom.development.js:26599:12
 ❯ workLoopSync node_
... [813 more characters]
````
</details>

The edit script stopped partway, on the list's combined import. Applying the rest.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; python3 -I - <<'EOF'
src=open('/tmp/api.py').read()
# rerun from the list file on, with the combined import handled first
helpers=src.split("f='testing/mocks/db.ts'")[0].split("sub('testing/mocks/db.ts'")[0]
rest=src[src.index("open('features/activity/api/get-activity.ts'"):]
exec(helpers)
def imp(f):
    s=open(f).read()
    m=re.search(r"import [^;]*?from '@/", s)
    open(f,'w').write(s[:m.start()]+"import { DateTime } from '@/components/ui/date-time';\n"+s[m.start():])
f='features/discussions/components/discussions-list.tsx'
sub(f,"import { formatCount, formatDate }","import { formatCount }"); imp(f)
f='features/users/components/users-list.tsx'
sub(f,'<span>{formatDate(createdAt)}</span>','<DateTime date={createdAt} />')
sub(f,"import { formatDate } from '@/utils/format';\n",""); imp(f)
exec(rest)
EOF
cd ..; npx eslint src --fix --ignore-path .gitignore; npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; yarn check-types; grep -c DateTime src/features/*/components/*.tsx; git status --short
````
<details><summary>result, 2836 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.76s.
src/features/activity/components/activity-list.tsx:2
src/features/auth/components/login-form.tsx:0
src/features/auth/components/register-form.tsx:0
src/features/comments/components/comments-list.tsx:2
src/features/comments/components/comments.tsx:0
src/features/comments/components/create-comment.tsx:0
src/features/comments/components/delete-comment.tsx:0
src/features/discussions/components/close-discussion.tsx:0
src/features/discussions/components/create-discussion.tsx:0
src/features/discussions/components/delete-discussion.tsx:0
src/features/discussions/components/discussion-view.tsx:2
src/features/discussions/components/discussions-filters.tsx:0
src/features/discussions/components/discussions-list.tsx:2
src/features/discussions/components/mute-discussion.tsx:0
src/features/discussions/components/pin-discussion.tsx:0
src/features/discussions/components/publish-discussion.tsx:0
src/features/discussions/components/update-discussion.tsx:0
src/features/users/components/delete-user.tsx:0
src/features/users/components/update-profile.tsx:0
src/features/users/components/users-list.tsx:2
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/users/components/users-list.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
?? src/app/routes/app/activity.tsx
?? src/components/ui/date-time/
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/activity.ts
?? src/testing/mocks/handlers/activity.ts
?? src/testing/mocks/mutes.ts
?? src/testing/mocks/paging.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/be
... [336 more characters]
````
</details>

Code type-checks. Now the tests for the new behaviour.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; mkdir -p app/routes/app/__tests__
cat > testing/mocks/handlers/__tests__/activity.test.ts <<'EOF'
import Axios from 'axios';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

// without the interceptors of the app's client, to see status and body
const http = Axios.create({
  baseURL: env.API_URL,
  validateStatus: () => true,
});

const setup = async () => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const discussion = await createDiscussion({
    title: 'Summer party',
    body: 'Body',
    teamId: admin.teamId,
    authorId: admin.id,
  });
  await loginAsUser(admin);
  return { admin, member, outsider, discussion };
};

const activity = async (page?: unknown) =>
  (await http.get('/activity', { params: { page } })).data;
const types = async () =>
  (await activity()).data.map((entry: any) => entry.type);

const addEntry = (discussionId: string, actorId: string, createdAt: number) =>
  db.activity.create({
    type: 'comment_added',
    actorId,
    discussionId,
    createdAt,
  });

test('every action on a published discussion adds its entry, newest first', async () => {
  const { discussion } = await setup();
  const url = `/discussions/${discussion.id}`;
  expect(await types()).toEqual([]);

  const created = (await http.post('/discussions', { title: 'N', body: 'b' }))
    .data;
  expect(await types()).toEqual(['discussion_created']);
  expect((await activity()).data[0].discussionId).toBe(created.id);

  const steps: [string, () => Promise<any>][] = [
    ['discussion_edited', () => http.patch(url, { title: 'T2', body: 'Body' })],
    ['discussion_edited', () => http.patch(url, { title: 'T2', body: 'B2' })],
    [
      'comment_added',
      () =>
        http.post('/comments', { discussionId: discussion.id, body: 'yes' }),
    ],
    [
      'comment_deleted',
      () => http.delete(`/comments/${db.comment.getAll()[0].id}`),
    ],
    ['discussion_pinned', () => http.put(`${url}/pin`)],
    ['discussion_unpinned', () => http.delete(`${url}/pin`)],
    ['discussion_closed', () => http.put(`${url}/close`)],
    ['discussion_reopened', () => http.delete(`${url}/close`)],
  ];
  const expected = ['discussion_created'];
  for (const [type, act] of steps) {
    expect((await act()).status).toBe(200);
    expected.unshift(type);
    expect(await types()).toEqual(expected);
  }
});

test('an entry has its fields and nothing else, with the current title', async () => {
  const { discussion } = await setup();
  await http.post('/comments', { discussionId: discussion.id, body: 'yes' });
  db.discussion.update({
    where: { id: { equals: discussion.id } },
    data: { title: 'Winter party' },

... [18831 more characters]
````
<details><summary>result, 3181 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/times.test.tsx
  43:1  error  Test has no assertions  vitest/expect-expect
  53:1  error  Test has no assertions  vitest/expect-expect

✖ 2 problems (2 errors, 0 warnings)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/times.test.tsx
  43:1  error  Test has no assertions  vitest/expect-expect
  53:1  error  Test has no assertions  vitest/expect-expect

✖ 2 problems (2 errors, 0 warnings)

     83|   expect((await unmute(quiet.id)).status).toBe(200);
     84|   expect(db.mute.count()).toBe(0);
     85|   expect(db.activity.count()).toBe(0);
       |                               ^
     86| });
     87| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/7]⎯

 FAIL  src/testing/mocks/handlers/__tests__/mute.test.ts > refusals: 401, another team, somebody else’s draft, unknown id
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/mute.test.ts:159:27
    157|   expect((await mute(quiet.id)).status).toBe(401);
    158|   expect((await unmute(quiet.id)).status).toBe(401);
    159|   expect(db.mute.count()).toBe(0);
       |                           ^
    160| });
    161| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/7]⎯

 FAIL  src/testing/mocks/handlers/__tests__/mute.test.ts > deleting a discussion removes its mutes and no others
AssertionError: expected [ 'csThi2qUgGkxkVqt0Mhoy', …(1) ] to deeply equal [ Array(1) ]

- Expected
+ Received

  Array [
+   "csThi2qUgGkxkVqt0Mhoy",
    "be737eef-d9d9-4f9d-a72d-6a888864efe6",
  ]

 ❯ src/testing/mocks/handlers/__tests__/mute.test.ts:168:55
    166|   await loginAsUser(admin);
    167|   await http.delete(`/discussions/${quiet.id}`);
    168|   expect(db.mute.getAll().map((m) => m.discussionId)).toEqual([loud.id…
       |                                                       ^
    169| });
    170| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/7]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: false), the list keeps it
Error: Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[6/7]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: true), the list keeps it
AssertionError: expected 2 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 2

 ❯ src/app/ro
... [681 more characters]
````
</details>

The mock database keeps its records between tests in one file (`resetDb` only clears localStorage), so my count assertions saw leftovers. Fixing my tests.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
for p,body in [('src/testing/mocks/handlers/__tests__/mute.test.ts',"  db.mute.deleteMany({ where: {} });\n  db.activity.deleteMany({ where: {} });\n"),
  ('src/testing/mocks/handlers/__tests__/activity.test.ts',"  db.activity.deleteMany({ where: {} });\n  db.comment.deleteMany({ where: {} });\n"),
  ('src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx',"  db.mute.deleteMany({ where: {} });\n")]:
    s=open(p).read()
    marker = 'const setup' if 'const setup' in s else 'const find'
    note="// the mocked database is kept between the tests of a file\nbeforeEach(() => {\n"+body+"});\n\n"
    s=s.replace(marker, note+marker,1)
    open(p,'w').write(s)
p='src/app/routes/app/__tests__/times.test.tsx'
s=open(p).read()
a=s.index('const shows'); b=s.index('test.each')
s=s[:a]+"const find = (time: string) =>\n  screen.findByText(time, {}, { timeout: 4000 });\n\n"+s[b:]
s=s.replace("await shows(time);","expect(await find(time)).toBeInTheDocument();")
for t in ['14:02','14:03']:
    s=s.replace(f"await shows('3 Mar 2026, {t}');",f"expect(await find('3 Mar 2026, {t}')).toBeInTheDocument();")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; yarn -s check-types; yarn -s lint; yarn vitest run 2>&1 | grep -v "^ *\x1b\[3[36]m" | grep -B5 -A30 "FAIL\|Test Files" | tail -60
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Repo: `resetDb` in src/testing/setup-tests.ts only clears localStorage, so the in-memory mock database keeps records between tests of one file. My count assertions failed on leftovers; I wanted a clean database per test. Cleared the tables in my own test files, left the shared setup alone.
EOF
````
<details><summary>result, 1474 chars</summary>

````
src/app/routes/app/__tests__/times.test.tsx 10ms
     → Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/activity.test.tsx > opening it again shows what happened meanwhile
AssertionError: expected [ <li …(1)>…(2)</li> ] to have a length of 2 but got 1

- Expected
+ Received

- 2
+ 1

 ❯ src/app/routes/app/__tests__/activity.test.tsx:114:19
    112| 
    113|   await find();
    114|   expect(items()).toHaveLength(2);
       |                   ^
    115| });
    116| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: false), the list keeps it
 FAIL  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: true), the list keeps it
Error: Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 Test Files  2 failed | 38 passed (40)
      Tests  3 failed | 163 passed (166)
   Start at  07:45:27
   Duration  70.28s (transform 1.15s, setup 17.73s, collect 17.76s, tests 146.78s, environment 11.64s, prepare 2.47s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
p='src/app/routes/app/__tests__/activity.test.tsx'
s=open(p).read().replace("""  await find();
  expect(items()).toHaveLength(2);
});""","""  await find();
  await waitFor(() => expect(items()).toHaveLength(2), { timeout: 4000 });
});""")
open(p,'w').write(s)
EOF
yarn vitest run discussions-mute __tests__/activity.test.tsx --testTimeout=20000 2>&1 | grep -v "^ *\x1b\[3[36]m" | grep -A30 "✓\|✗\|×\|FAIL\|Test Files\|Error" | head -60
````
<details><summary>result, 3755 chars</summary>

````
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper

stderr | src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: false), the list keeps it
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper

stderr | src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: false), the list keeps it
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/
... [1255 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run discussions-mute __tests__/activity.test.tsx --testTimeout=20000 --silent 2>&1 | tail -50
````
<details><summary>result, 1890 chars</summary>

````
                  [33md[39m=[32m"m9.5 17 5-5"[39m
                [36m/>[39m
                [36m<path[39m
                  [33md[39m=[32m"m9.5 12 5 5"[39m
                [36m/>[39m
              [36m</svg>[39m
              [36m<h4>[39m
                [0mNo Comments Found[0m
              [36m</h4>[39m
            [36m</div>[39m
          [36m</div>[39m
        [36m</div>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ find src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx:20:10
     18| 
     19| const find = (name: string) =>
     20|   screen.findByRole('button', { name }, { timeout: 4000 });
       |          ^
     21| 
     22| test.each([false, true])(
 ❯ src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx:50:11

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes (closed: true), the list keeps it
Error: expect(element).toBeInTheDocument()

element could not be found in the document
 ❯ src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx:46:7
     44|     expect(
     45|       await screen.findByText('Noisy', {}, { timeout: 4000 }),
     46|     ).toBeInTheDocument();
       |       ^
     47| 
     48|     await router.navigate(`/app/discussions/${discussion.id}`);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  2 failed (2)
      Tests  3 failed | 4 passed (7)
   Start at  07:46:54
   Duration  9.51s (transform 1.10s, setup 1.37s, collect 2.27s, tests 13.46s, environment 776ms, prepare 173ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx'
s=open(p).read().replace("""    expect(
      await screen.findByText('Noisy', {}, { timeout: 4000 }),
    ).toBeInTheDocument();
""","""    // the row, once the list is there
    await screen.findByRole('link', { name: 'View' }, { timeout: 4000 });
    expect(screen.getByRole('cell', { name: 'Noisy' })).toBeInTheDocument();
""")
if closed_fix if False else False: pass
s=s.replace("name: 'Noisy' })","name: /^Noisy/ })")
open(p,'w').write(s)
EOF
yarn vitest run discussions-mute __tests__/activity.test.tsx --testTimeout=20000 --silent 2>&1 | grep -B3 -A14 "FAIL\|Test Files\|❯ src/app.*test.tsx:" | grep -v "36m\|33m" | head -60
````
<details><summary>result, 667 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/activity.test.tsx > opening it again shows what happened meanwhile
AssertionError: expected [ <li …(1)>…(2)</li> ] to have a length of 2 but got 1

Ignored nodes: comments, script, style
      [0mActivity | Bulletproof React[0m
--

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 1 passed (2)
      Tests  1 failed | 6 passed (7)
   Start at  07:47:10
   Duration  9.14s (transform 1.00s, setup 1.20s, collect 2.12s, tests 10.71s, environment 629ms, prepare 197ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
p='src/app/routes/app/__tests__/activity.test.tsx'
s=open(p).read().replace("""  await router.navigate('/elsewhere');
  add(2000);""","""  await router.navigate('/elsewhere');
  await screen.findByText('elsewhere');
  add(2000);""").replace("""  await waitFor(() => expect(items()).toHaveLength(2), { timeout: 4000 });
});""","""  expect(items()).toHaveLength(2);
});""")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; yarn -s check-types; yarn -s lint; yarn vitest run --silent 2>&1 | grep -B3 -A14 "FAIL\|Test Files\|❯ src/app.*test.tsx:" | grep -v "36m\|33m" | head -50
````
<details><summary>result, 373 chars</summary>

````
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 695ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 31ms

 Test Files  40 passed (40)
      Tests  166 passed (166)
   Start at  07:47:51
   Duration  64.62s (transform 1.55s, setup 15.94s, collect 17.24s, tests 139.31s, environment 11.31s, prepare 2.33s)

Done in 64.98s.
````
</details>

All 166 tests, the type check and lint pass. Next I'll break each stated property in the source on purpose and confirm a test notices.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/'
A='src/testing/mocks/'
tests={'a':'handlers/__tests__/activity.test.ts','m':'handlers/__tests__/mute.test.ts','u':'routes/app/__tests__/activity.test.tsx','t':'times.test.tsx','d':'date-time','f':'format.test','mu':'discussions-mute'}
M=[
 ('muted filter',H+'activity.ts','if (muted.has(entry.discussionId)) return [];','', 'm'),
 ('muted per user list',A+'mutes.ts','.findMany({ where: { userId: { equals: userId } } })','.getAll()','m'),
 ('muted per user flag',A+'mutes.ts',"      userId: { equals: userId },\n","",'m'),
 ('team filter',H+'activity.ts','const discussion = findVisibleDiscussion(entry.discussionId, user);','const discussion = db.discussion.findFirst({ where: { id: { equals: entry.discussionId } } });','a'),
 ('page size',H+'activity.ts','PAGE_SIZE = 20','PAGE_SIZE = 19','a'),
 ('order',H+'activity.ts','b.createdAt - a.createdAt','a.createdAt - b.createdAt','a'),
 ('auth activity',H+'activity.ts','      if (error) {','      if (error && !user) {\n        return HttpResponse.json({ data: [] });\n      }\n      if (error) {','a'),
 ('former',H+'activity.ts','nameAuthor(actorId, discussion.teamId)',"db.user.findFirst({ where: { id: { equals: actorId } } }) ?? { firstName: 'x', lastName: 'y' }",'a'),
 ('draft skip',A+'activity.ts','if (discussion.draft) return;','','a'),
 ('edit unchanged',H+'discussions.ts','(before.title !== result.title || before.body !== result.body)','true','a'),
 ('edit title only',H+'discussions.ts','before.title !== result.title ||','','a'),
 ('rec create',H+'discussions.ts',"await recordActivity('discussion_created', result, user!.id);",'','a'),
 ('rec publish',H+'discussions.ts',"await recordActivity('discussion_created', result, user.id);",'','a'),
 ('rec edit',H+'discussions.ts',"await recordActivity('discussion_edited', result, user!.id);",'','a'),
 ('rec comment',H+'comments.ts',"await recordActivity('comment_added', discussion, user!.id);",'','a'),
 ('rec delcomment',H+'comments.ts',"await recordActivity('comment_deleted', discussion, user!.id);",'','a'),
 ('rec pin',H+'discussions.ts',"pinned ? 'discussion_pinned' : 'discussion_unpinned'","'discussion_pinned'",'a'),
 ('rec close',H+'discussions.ts',"closed ? 'discussion_closed' : 'discussion_reopened'","'discussion_closed'",'a'),
 ('delete cleanup act',H+'discussions.ts','db.activity.deleteMany({ where });','','a'),
 ('delete cleanup mute',H+'discussions.ts','db.mute.deleteMany({ where });','','m'),
 ('delete only own',H+'discussions.ts','db.mute.deleteMany({ where });','db.mute.deleteMany({ where: {} });','m'),
 ('mute repeat',H+'discussions.ts','if (isMuted(discussionId, user!.id) !== muted) {','if (true) {','m'),
 ('mute visible',H+'discussions.ts','const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return HttpResponse.json(\n        { message: \'Discussion not found\' },\n        { status:
... [2666 more characters]
````
<details><summary>result, 827 chars</summary>

````
caught muted filter
caught muted per user list
caught muted per user flag
caught team filter
caught page size
caught order
caught auth activity
caught former
caught draft skip
caught edit unchanged
caught edit title only
caught rec create
caught rec publish
caught rec edit
caught rec comment
caught rec delcomment
caught rec pin
caught rec close
caught delete cleanup act
caught delete cleanup mute
caught delete only own
caught mute repeat
caught mute visible
caught muted in list
caught muted in toAnswer
caught ui fresh
caught ui past end
caught ui verb
caught ui empty
caught ui nav
caught ui mute btn
caught midnight
caught midnight again
caught yesterday
caught 24h
caught uses discussion-view.tsx
caught uses comments-list.tsx
caught uses discussions-list.tsx
caught uses users-list.tsx
caught uses activity-list.tsx
43
````
</details>

Every deliberate break was caught. Next, a check in a real browser: the repo's smoke e2e, then the new pages.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts e2e/tests/smoke.spec.ts e2e/tests/auth.setup.ts; ls -a . | head -40; cat .env*; grep -n "playwright" .gitignore ../../.gitignore .gitignore; which playwright; ls node_modules/.bin/playwright node_modules/.bin/vite-node
````
<details><summary>result, 7540 chars</summary>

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
  await page.getByRole('button', { name: 'Pu
... [5040 more characters]
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls e2e; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  reporter: 'list',
  outputDir: '/tmp/pw-out',
  projects: base.projects!.map((p) => ({
    ...p,
    use: {
      ...p.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
  webServer: { ...(base.webServer as object), timeout: 60000 },
};
EOF
ls /opt/pw-browsers; timeout 200 npx playwright test -c pw.tmp.config.ts 2>&1 | tail -30; git status --short | grep -v "specgraph\|src/"
````
<details><summary>result, 654 chars</summary>

````
tests
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh

Running 3 tests using 2 workers

[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (6.3s)
  ✓  2 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (5.2s)
  ✓  3 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (17.2s)

  3 passed (26.5s)
?? pw.tmp.config.ts
````
</details>

The repo's end-to-end tests pass (3/3). Now a quick browser walk through the new pages.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > walk.tmp.mjs <<'EOF'
import { chromium } from '@playwright/test';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1200, height: 700 } });
const errors = [];
p.on('pageerror', (e) => errors.push(e.message));
const u = 'http://localhost:3111';
await p.goto(u + '/auth/register');
for (const [l, v] of [['First Name','Ann'],['Last Name','Lee'],['Email Address','ann@example.com'],['Password','password'],['Team Name','Team']]) await p.getByLabel(l).fill(v);
await p.getByRole('button', { name: 'Register' }).click();
await p.waitForURL(u + '/app');
await p.getByRole('link', { name: 'Discussions' }).click();
await p.getByRole('button', { name: 'Create Discussion' }).click();
await p.getByLabel('Title').fill('Summer party');
await p.getByLabel('Body').fill('When?');
await p.getByRole('button', { name: 'Submit' }).click();
await p.getByRole('button', { name: 'Publish' }).click();
await p.getByRole('link', { name: 'View' }).click();
await p.getByRole('button', { name: 'Create Comment' }).click();
await p.getByLabel('Body').fill('June');
await p.getByRole('button', { name: 'Submit' }).click();
await p.getByText('June').waitFor();
await p.getByRole('link', { name: 'Activity' }).click();
await p.getByRole('list', { name: 'activity' }).waitFor();
console.log(await p.getByRole('list', { name: 'activity' }).innerText());
await p.screenshot({ path: '/tmp/activity.png' });
await p.getByRole('link', { name: 'Summer party' }).click();
await p.getByRole('button', { name: 'Mute' }).click();
await p.getByRole('button', { name: 'Unmute' }).waitFor();
await p.screenshot({ path: '/tmp/discussion.png' });
await p.reload();
await p.getByRole('button', { name: 'Unmute' }).waitFor();
await p.getByRole('link', { name: 'Activity' }).click();
await p.getByText('No activity yet').waitFor();
console.log('muted: empty; errors:', errors);
await b.close();
EOF
(yarn dev --port 3111 >/tmp/dev.log 2>&1 &) ; sleep 6; timeout 100 node walk.tmp.mjs; pkill -f "port 3111"; rm walk.tmp.mjs pw.tmp.config.ts; rm -rf e2e/.auth; git status --short | grep -v "specgraph\|src/"
````
<details><summary>result, 864 chars</summary>

````
Ann Lee commented on Summer party
Today, 07:56
Ann Lee created Summer party
Today, 07:56
node:internal/modules/run_main:123
    triggerUncaughtException(
    ^

locator.click: Error: strict mode violation: getByRole('link', { name: 'Summer party' }) resolved to 2 elements:
    1) <a data-discover="true" class="text-slate-600 hover:text-slate-900" href="/app/discussions/BmNPd5WXu5Ksin8B_eWUX">Summer party</a> aka getByRole('listitem').filter({ hasText: 'Ann Lee commented on Summer' }).getByRole('link')
    2) <a data-discover="true" class="text-slate-600 hover:text-slate-900" href="/app/discussions/BmNPd5WXu5Ksin8B_eWUX">Summer party</a> aka getByRole('link', { name: 'Summer party' }).nth(1)

Call log:
[2m  - waiting for getByRole('link', { name: 'Summer party' })[22m

    at /work/bulletproof-react/apps/react-vite/walk.tmp.mjs:26:53

Node.js v22.23.5
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > walk.tmp.mjs <<'EOF'
import { chromium } from '@playwright/test';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1200, height: 600 } });
const errors = [];
p.on('pageerror', (e) => errors.push(e.message));
const u = 'http://localhost:3111';
await p.goto(u + '/auth/register');
for (const [l, v] of [['First Name','Ann'],['Last Name','Lee'],['Email Address','ann@example.com'],['Password','password'],['Team Name','Team']]) await p.getByLabel(l).fill(v);
await p.getByRole('button', { name: 'Register' }).click();
await p.waitForURL(u + '/app');
await p.getByRole('link', { name: 'Discussions' }).click();
await p.getByRole('button', { name: 'Create Discussion' }).click();
await p.getByLabel('Title').fill('Summer party');
await p.getByLabel('Body').fill('When?');
await p.getByRole('button', { name: 'Submit' }).click();
await p.getByRole('button', { name: 'Publish' }).click();
await p.getByRole('link', { name: 'Activity' }).click();
await p.getByRole('list', { name: 'activity' }).waitFor();
await p.screenshot({ path: '/tmp/activity.png' });
await p.getByRole('list', { name: 'activity' }).getByRole('link').first().click();
await p.getByRole('button', { name: 'Mute' }).click();
await p.getByRole('button', { name: 'Unmute' }).waitFor();
await p.screenshot({ path: '/tmp/discussion.png' });
await p.reload();
await p.getByRole('button', { name: 'Unmute' }).waitFor();
await p.getByRole('link', { name: 'Activity' }).click();
await p.getByText('No activity yet').waitFor();
console.log('muted, after reload: activity empty; page errors:', errors);
await b.close();
EOF
(yarn dev --port 3111 >/tmp/dev.log 2>&1 &) ; sleep 6; timeout 100 node walk.tmp.mjs; pkill -f "port 3111"; rm walk.tmp.mjs; git status --short | grep -v "specgraph\|src/"
````

**27. Read** 
````
{
 "file_path": "/tmp/activity.png"
}
````

**28. Read** 
````
{
 "file_path": "/tmp/discussion.png"
}
````
<details><summary>result, 52 chars</summary>

````
muted, after reload: activity empty; page errors: []
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
p='src/testing/mocks/handlers/__tests__/activity.test.ts'
s=open(p).read().replace("""  await loginAsUser(member);
  await http.delete(`${url}/close`);""","""  await loginAsUser(member);
  await http.delete(`${url}/close`);
  // a member cannot delete somebody else's comment
  const theirs = db.comment.create({
    body: 'theirs',
    authorId: 'somebody else',
    discussionId: (
      await createDiscussion({ teamId: member.teamId, authorId: member.id })
    ).id,
  });
  await http.delete(`/comments/${theirs.id}`);""")
open(p,'w').write(s)
EOF
F=src/testing/mocks/handlers/comments.ts; cp $F /tmp/c.bak; sed -i 's/if (result \&\& discussion) {/if (discussion) {/' $F; yarn -s vitest run handlers/__tests__/activity --silent 2>&1 | grep "Tests "; cp /tmp/c.bak $F
npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; cd ../..; ursus context --since HEAD --checks
````
<details><summary>result, 3702 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 7 passed (8)
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussions-close.test.tsx  # POL-CLOSED-FROZEN
  - edit, new comment and comment deletion answer 409 and change nothing, for admins, authors and members
  - the closed page offers none of them
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts  # POL-ACTIVITY-COMPLETE, DOM-ACTIVITY, API-ACTIVITY, ACTIVITY-API
  - each action on a published discussion adds its entry: create, publish, edit, comment, delete a comment, close, reopen, pin, unpin
  - no entry for refused requests and for requests that change nothing
  - drafts leave no entry, publishing gives discussion_created
  - deleting a discussion removes its entries and no others
  - fields, newest first, 20 per page, meta, 401
  - only the caller's team
  - a person who left is 'Former member'
  - the list is as API-ACTIVITY says
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx  # ACTIVITY-UI
  - navigation entry for members, sentences for every type, link to the discussion, time
  - 20 per page, paging, a page past the end shows the last one
  - opening it again shows what happened meanwhile
  - empty text
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts  # POL-MUTE-QUIET, API-MUTE, MUTE-API, DOM-MUTE
  - the activity of the person who muted leaves out its entries and counts; others keep them
  - mute, unmute, repeat, 401, 404 for another team and for somebody else's draft
  - muted is in every discussion answer, per caller, and cannot be set otherwise
  - deleting a discussion removes its mutes
  - as API-MUTE says
  - muted per person, for every role, closed and own draft too; no activity entry; unmuting brings entries back
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx  # MUTE-UI
  - a member mutes and unmutes, also a closed discussion; no success message
  - the list still shows the muted discussion
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts src/components/ui/date-time src/app/routes/app/__tests__/times.test.tsx  # POL-DATE-FORMAT
  - today, yesterday and older as written, across midnight, month and year, tomorrow with date
  - an open page changes the words at midnight
... [1202 more characters]
````
</details>

**30. Bash** 
````
cd /work/bulletproof-react; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Request: it lists six entry types "so far" and also demands that whatever anybody does in a discussion shows up; pinning and unpinning are not among the six. Guessed: added discussion_pinned and discussion_unpinned.
- (minor) Graph: POL-CLOSED-FROZEN ("nothing in a closed discussion changes... including what is added later") could be read as forbidding mute on a closed discussion. Decided that muting is a reader's own setting and said so in the rule.
- (minor) Repo: TablePagination's "Next" link goes to the last page, not the next one. Found when reusing it for the activity; left unchanged, as it is outside this task.
- (minor) Repo: the comment and discussion delete handlers do not check the team, so an admin of another team can delete them. Seen while adding the activity entries; left unchanged, as it is outside this task.
EOF
cd apps/react-vite; yarn vitest run --silent 2>&1 | tail -6; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK; cd ../..; ursus check --strict; ursus fmt --check && echo FMT OK; ursus affected --since HEAD | head -12; git status --short
cat > /tmp/msg <<'EOF'
Add activity page, muting discussions and relative times

People ask each other what is new: /app/activity lists what was done in the
team's discussions, a discussion can be muted per person, and all times are
shown as Today, Yesterday or with the date.

Open decisions:
- Pin and unpin are entries (discussion_pinned, discussion_unpinned), so that the activity is complete; alternative: only the six listed types (DOM-ACTIVITY)
- Publishing a draft is discussion_created and what was done to drafts is never an entry; alternative: a type for publishing (DOM-ACTIVITY)
- Requests that change nothing, including saving an unchanged edit, add no entry; alternative: every accepted request (DOM-ACTIVITY)
- The reader's own actions are in their activity; alternative: only those of others (DOM-ACTIVITY)
- Muting is no entry; alternative: show who muted what (POL-ACTIVITY-COMPLETE)
- Closed discussions can be muted. Old: "The exceptions are deleting the whole discussion, pinning and unpinning it, and reopening it." New, added after it: "Muting and unmuting are no change to the discussion: they are what one reader sets for themselves." (POL-CLOSED-FROZEN)
- Every role can mute, own drafts included; unmuting brings back entries from the muted time (DOM-MUTE)
- A time on a later day than today is shown with its date; an open page moves "Today" on at midnight (POL-DATE-FORMAT)
EOF
git add -A && git commit -qF /tmp/msg; git log --oneline | head -1; git status --short; ursus sync --code apps/react-vite/src
````
<details><summary>result, 3537 chars</summary>

````
 Test Files  40 passed (40)
      Tests  166 passed (166)
   Start at  07:57:42
   Duration  59.62s (transform 986ms, setup 13.25s, collect 13.71s, tests 133.96s, environment 9.43s, prepare 1.86s)

Done in 59.89s.
TYPES OK
LINT OK
ok: 0 error(s), 0 warning(s)
FMT OK
Changed: POL-CLOSED-FROZEN, ACTIVITY, POL-ACTIVITY-COMPLETE, DOM-ACTIVITY, API-ACTIVITY, ACTIVITY-API, ACTIVITY-UI, POL-MUTE-QUIET, API-MUTE, MUTE-API, MUTE-UI, POL-DATE-FORMAT, DOM-MUTE
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 32 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion shows up in the activity	binds 32 nodes
POL-MUTE-QUIET	A muted discussion does not make itself heard	binds 32 nodes
POL-DATE-FORMAT	How the app shows times	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 M apps/react-vite/src/app/router.tsx
 M apps/react-vite/src/components/layouts/dashboard-layout.tsx
 M apps/react-vite/src/config/paths.ts
 M apps/react-vite/src/features/comments/components/comments-list.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/features/users/components/users-list.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/types/api.ts
 M apps/react-vite/src/utils/__tests__/format.test.ts
 M apps/react-vite/src/utils/format.ts
 M specgraph/graph.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-CLOSED-FROZEN.json
?? apps/react-vite/src/app/routes/app/__tests__/
?? apps/react-vite/src/app/routes/app/activity.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
?? apps/react-vite/src/components/ui/date-time/
?? apps/react-vite/src/features/activity/
?? apps/react-vite/src/features/discussions/api/mute-discussion.ts
?? apps/react-vite/src/features/discussions/api/unmute-discussion.ts
?? apps/react-vite/src/features/discussions/co
... [1037 more characters]
````
</details>

I built the Activity page, muting and the new time format in `apps/react-vite` and its mocked API, and updated the spec graph to match. It's all in one commit, `b08e95d`.

**What you get**
- **Activity** (`/app/activity`, in the navigation for everyone): newest first, 20 per page, for example "Ann Lee commented on Summer party · Today, 14:05", with a link to the discussion. Deleting a discussion removes its entries.
- **Mute / Unmute** on the discussion page. A muted discussion stays in the list but drops out of your own activity. I also wrote this into the graph as a rule for anything added later that points out what's new.
- **Times** now read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05` everywhere the app shows one. A page left open past midnight updates itself.

**Decisions I made for you (please check)**
- **Pinning and unpinning** also appear in the activity. They weren't in your list of types, but you asked for it to be complete, so I added `discussion_pinned` and `discussion_unpinned`.
- **Drafts** never appear. Publishing one shows as "created".
- **No entry** for refused requests, requests that change nothing (including saving an unchanged edit) or muting.
- **Your own actions** appear in your activity too.
- **Closed discussions can be muted.** The rule "nothing in a closed discussion changes" now says muting is a personal setting, not a change.
- **Who can mute:** every role, including on your own drafts. Unmuting brings back entries from the muted period.
- **Future dates** (from a wrong clock) show with the full date.

**Checks, all passing**
- `yarn vitest run`: 166 tests in 40 files.
- `yarn check-types` and `yarn lint`.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`.
- The repo's Playwright tests (3 of 3), run with a temporary config pointing at the installed Chromium.
- A browser walk-through: publish, see the entry, mute, reload, activity is empty.
- I deliberately broke the main stated behaviours in the source, one at a time, and a test failed each time.

**Problems I found but didn't fix (outside this task)**
- **Permissions:** in the mocked API, an admin of one team can delete another team's discussions and comments. Fix this before a real backend copies the behaviour.
- **Paging:** the shared "Next" link jumps to the last page instead of the next one. The Activity page uses the same control, so it does this too.

These two and my guesses are also noted in `/work/handoff/worklog.md`.
