# 3 / s5


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . apps/react-vite specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16267 chars</summary>

````
bb44f51 Add answers to discussions and confidential reports of comments
2f548cc Add Activity page, muting of discussions and relative times
e175a6d Add closed discussions, comment counts, publish confirmation, Former member
16d1436 Add drafts, discard-changes question and no new success messages
b1d204c Initial commit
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it sho
... [13767 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f0a54f7f-d399-4f8a-859c-2a793fcb8faf/tool-results/bh5wmgxua.txt

Preview (start and end):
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
  ANSWERS [feature]: Answers
[… 32.4KB omitted …]
## 8. Dependencies are real

`depends_on` expresses "cannot work or be built without", not "related to". Keep it acyclic and layered: features depend on layers, layers on foundations, never the other way round ([rules](edge-types.md#checks-on-depends_on)).

## 9. Pins track what they derive from

A node derived from an artifact or another node carries a pin; a stale or missing pin is surfaced by the checker (`--strict` for the latter).

## Checklist for a reviewer

- [ ] Every new node is needed: removing it would let an implementation diverge or a check disappear.
- [ ] Every behavior has a runnable verification that is not weak (it fails if the behavior breaks).
- [ ] No rule is stated twice; shared rules are constrainers on a grouping node. A behavior that `implements` a domain node may restate the domain invariant it makes testable (with its own verification); that is not a second statement of the rule.
- [ ] A rule decides the next case too: no closed list of what exists where the person meant everything to come.
- [ ] Each decision has a rationale and does not compete with another active decision that reaches the same nodes; if it does, one supersedes the other.
- [ ] No text describes code that could change unnoticed from outside (signatures, file paths, build steps).
- [ ] No text is an instruction for one change or describes a state that has passed ("today", "not yet", "remove the ...").
- [ ] `check --strict` passes.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat package.json; find src e2e mock-server.ts -type f | grep -v node_modules | sort
````
<details><summary>result, 12470 chars</summary>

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
... [9970 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react && ursus context --outline > /tmp/outline.txt; wc -c /tmp/outline.txt; head -c 17500 /tmp/outline.txt
````
<details><summary>result, 16457 chars</summary>

````
16435 /tmp/outline.txt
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
  ANSWERS [feature]: Answers
    ANSWER-API [behavior]: The API marks answers
    ANSWER-UI [behavior]: Answers are marked on the page and seen in the list
    API-ANSWER [api_contract]: Answer endpoints
    DOM-ANSWER [domain]: Answer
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
    DRAFT-HIDDEN [behavior]: Another user's draft is as if it
... [13957 more characters]
````
</details>

**5. Bash** 
````
tail -c +17500 /tmp/outline.txt
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**6. Bash** 
````
ursus search dashboard Dashboard '/app' greeting; ursus context ACTIVITY-PAGE DOM-ANSWER MEMBER-FORMER TIMES-SHOWN ANSWER-API ACTIVITY-API REPORT-UI DOM-CLOSED --rule-titles; ursus show APP ACTIVITY ANSWERS
````
<details><summary>result, 15864 chars</summary>

````
DEC-DISC-URL	The address holds the list state	(only /app)
DISC-SEARCH	Search box filters the list after typing pauses	(only /app)
DISC-EMPTY	A search with no matches offers to clear it	(only /app)
DISC-SORT	Sort select orders the list	(only /app)
DISC-LINKS	A shared address opens the same view and paging keeps it	(only /app)
DISC-LINK-LOGIN	A shared link survives signing in	(only /app)
DISC-PIN-UI	Admins pin and unpin from the list; everyone sees Pinned	(only /app)
DISC-FRESH	The list is current after create, edit and delete	(only /app)
POL-NO-SUCCESS	No new success messages	(only /app)
DRAFT-UI-SAVE	The create form saves a draft	(only /app)
DRAFT-UI-VIEW	A draft is marked and can be published from its page	(only /app)
FORM-DISCARD	Closing a changed form asks first	(only /app)
POL-CONFIRM	What cannot be taken back asks first	(only /app)
CLOSE-UI	Admins close and reopen on the page; closed is marked and offers no changes	(only /app)
DISC-COMMENT-COUNT	The list shows how many comments each discussion has	(only /app)
MEMBER-FORMER	Removed people are named Former member	(only /app)
TIMES-SHOWN	Lists, pages and comments show times that way	(only /app)
ACTIVITY-PAGE	Activity page	(only /app)
MUTE-UI	Mute and Unmute on the page of a discussion	(only /app)
POL-TIMES	All times read Today, Yesterday or a date	(only /app)
ANSWER-UI	Answers are marked on the page and seen in the list	(only /app)
REPORT-UI	Report a comment	(only /app)
REPORTS-PAGE	Admins handle reports	(only /app)
no node contains dashboard and Dashboard and /app and greeting; these contain some:
# ACTIVITY-PAGE [behavior]: Activity page

Everyone signed in has `Activity` in the navigation, leading to /app/activity. It lists the entries newest first, 20 per page with the page as `page` in the address. Each entry reads as a sentence such as `Ann Lee commented on Summer party`, with the time, and the discussion's title links to the discussion. Verbs: started, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer on, unmarked the answer of. Without entries it says `No activity yet`. Opening the page loads it anew.

Rules: the shared ones
In: ACTIVITY
Depends on: ACTIVITY-API

# DOM-ANSWER [domain]: Answer

A discussion has at most one of its comments marked as its answer; marking another one replaces it. Only the person who started the discussion and the admins of its team mark and unmark. A discussion is answered exactly while the marked comment exists; deleting
... [13364 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat app/routes/app/dashboard.tsx app/router.tsx features/comments/components/create-comment.tsx features/comments/api/create-comment.ts features/comments/api/delete-comment.ts components/ui/form/form.tsx components/ui/form/form-drawer.tsx components/ui/form/leave-guard.tsx components/ui/form/dirty-forms.ts components/ui/form/index.ts
````
<details><summary>result, 18088 chars</summary>

````
import { ContentLayout } from '@/components/layouts';
import { useUser } from '@/lib/auth';
import { ROLES } from '@/lib/authorization';

const DashboardRoute = () => {
  const user = useUser();
  return (
    <ContentLayout title="Dashboard">
      <h1 className="text-xl">
        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
      </h1>
      <h4 className="my-3">
        Your role is : <b>{user.data?.role}</b>
      </h4>
      <p className="font-medium">In this application you can:</p>
      {user.data?.role === ROLES.USER && (
        <ul className="my-4 list-inside list-disc">
          <li>Create comments in discussions</li>
          <li>Delete own comments</li>
        </ul>
      )}
      {user.data?.role === ROLES.ADMIN && (
        <ul className="my-4 list-inside list-disc">
          <li>Create discussions</li>
          <li>Edit discussions</li>
          <li>Delete discussions</li>
          <li>Comment on discussions</li>
          <li>Delete all comments</li>
        </ul>
      )}
    </ContentLayout>
  );
};

export default DashboardRoute;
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
            import('
... [15588 more characters]
````
</details>

**8. Bash** 
````
cat testing/mocks/handlers/{comments,activity,index}.ts testing/mocks/db.ts; sed -n 1,140p testing/mocks/handlers/discussions.ts; cat testing/mocks/utils.ts testing/test-utils.tsx testing/setup-tests.ts
````
<details><summary>result, 25806 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  commentNotFound,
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

const setAnswer = async (
  cookies: Record<string, string>,
  commentId: string,
  marked: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    const comment = db.comment.findFirst({
      where: { id: { equals: commentId } },
    });
    const discussion =
      comment && findVisibleDiscussion(comment.discussionId, user);
    if (!comment || !discussion) {
      return commentNotFound();
    }
    if (user?.role !== 'ADMIN' && discussion.authorId !== user?.id) {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    if (discussion.closed) {
      return discussionClosed();
    }
    const isMarked = discussion.answerId === commentId;
    if (marked !== isMarked) {
      db.discussion.update({
        where: { id: { equals: discussion.id } },
        data: { answerId: marked ? commentId : '' },
      });
      await persistDb('discussion');
      await recordActivity(
        marked ? 'answer_marked' : 'answer_unmarked',
        discussion,
        user,
      );
    }
    return HttpResponse.json({
      ...hideFormerAuthor(comment, discussion.teamId),
      isAnswer: marked,
    });
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

export const commentsHandlers = [
  http.put(`${env.API_URL}/comments/:commentId/answer`, ({ cookies, params }) =>
    setAnswer(cookies, params.commentId as string, true),
  ),

  http.delete(
    `${env.API_URL}/comments/:commentId/answer`,
    ({ cookies, params }) =>
      setAnswer(cookies, params.commentId as string, false),
  ),

  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const url = new URL(request.url);
      const discussionId = url.searchParams.get('discussionId') || '';
   
... [23306 more characters]
````
</details>

**9. Bash** 
````
cat lib/react-query.ts lib/api-client.ts lib/auth.tsx utils/format.ts types/api.ts config/paths.ts app/routes/app/activity.tsx features/activity/api/get-activity.ts features/activity/components/activity-list.tsx
````
<details><summary>result, 11476 chars</summary>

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
import { useQueryClient } from '@tanstack/react-query';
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
  emai
... [8976 more characters]
````
</details>

**10. Bash** 
````
cat features/comments/components/{comments-list,delete-comment,answer-comment}.tsx features/discussions/components/{delete-discussion,publish-discussion,close-discussion}.tsx features/discussions/api/{create-discussion,delete-discussion,get-discussion,update-discussion,mute-discussion,publish-discussion}.ts features/users/api/delete-user.ts
````
<details><summary>result, 17062 chars</summary>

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

import { AnswerComment } from './answer-comment';
import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
  isClosed?: boolean;
  // whether the person signed in may mark and unmark the answer
  canAnswer?: boolean;
  // offered at comments that somebody else wrote
  renderReportAction?: (commentId: string) => React.ReactNode;
};

export const CommentsList = ({
  discussionId,
  isClosed,
  canAnswer,
  renderReportAction,
}: CommentsListProps) => {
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
            {comment.isAnswer && (
              <span className="mb-2 inline-block rounded-md border border-green-600 px-2 py-0.5 text-xs font-medium text-green-700">
                Answer
              </span>
            )}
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
       
... [14562 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && sed -n 1,80p src/app/routes/app/__tests__/activity.test.tsx; cat src/testing/mocks/handlers/__tests__/drafts-api.ts; sed -n 1,60p src/testing/mocks/handlers/__tests__/activity.test.ts; cat src/testing/data-generators.ts e2e/tests/smoke.spec.ts playwright.config.ts mock-server.ts; cat .env* | head -20; grep -rn "Dashboard\|Welcome" src e2e --include=*.ts* | grep -i test
````
<details><summary>result, 12844 chars</summary>

````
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
    ['answer_marked', 'marked an answer on'],
    ['answer_unmarked', 'unmarked the answer of'],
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
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createUser, loginAsUser } from '@/testing/test-utils';

export const send = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    me
... [10344 more characters]
````
</details>

**12. Bash** 
````
cat .eslintrc.cjs; cat src/components/ui/form/{textarea,field-wrapper,discard-changes-dialog}.tsx src/components/layouts/content-layout.tsx; grep -n "delete(\`\${env.API_URL}/discussions" -A45 src/testing/mocks/handlers/discussions.ts; cd ../..; grep -rn "" specgraph/graph.json | head -30; ursus new --help
````
<details><summary>result, 10604 chars</summary>

````
module.exports = {
  root: true,
  env: {
    node: true,
    es6: true,
  },
  parserOptions: { ecmaVersion: 'latest', sourceType: 'module' },
  ignorePatterns: [
    'node_modules/*',
    'public/mockServiceWorker.js',
    'generators/*',
  ],
  extends: ['eslint:recommended'],
  plugins: ['check-file'],
  overrides: [
    {
      files: ['**/*.ts', '**/*.tsx'],
      parser: '@typescript-eslint/parser',
      settings: {
        react: { version: 'detect' },
        'import/resolver': {
          typescript: {},
        },
      },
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
                target: './src/features/reports',
                from: './src/features',
                except: ['./reports'],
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

              // e.g. src/app can import from src/features but not the othe
... [8104 more characters]
````
</details>

**13. Bash** 
````
ursus show ACTIVITY-PAGE --checks; ursus show ACTIVITY-API --checks
````
<details><summary>result, 610 chars</summary>

````
# ACTIVITY-PAGE [behavior]: Activity page

cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  - navigation link for admin and user
  - sentence per type, time and link
  - page from the address
  - empty text
  - opening again shows what has happened since
# ACTIVITY-API [behavior]: The API records and lists activity

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  - the fields, and no others
  - newest first, 20 per page, with meta
  - only the caller's team
  - Former member for a removed actor
  - 401 when not signed in
````
</details>

**14. Bash** 
````
set -e
H='cd apps/react-vite && yarn vitest run'
ursus new feature HOME --title "Home page" --text "The page behind Dashboard (/app) shows people what is going on in their team." --parent APP
ursus link POL-DISC-CODE constrains HOME

ursus new domain DOM-HOME --parent HOME --title "News and the numbers of a team" \
 --text "News and numbers are about the published discussions of the person's team; drafts, their own included, are in neither. News: the discussions in which somebody other than the person commented within the last 7 days (168 hours up to now), ordered by the newest such comment, newest first, at most 5. That comment says who wrote last and when; the person's own comments neither bring a discussion into the news, nor move it, nor are named. A comment by somebody who has left the team counts as somebody else's. A discussion the person has muted is not news; a closed one can be. Numbers: discussions; open questions, the discussions that are not answered (closed ones included); the comments in these discussions, whoever wrote them; and the members of the team, the person included. Muting does not change the numbers." \
 --verification "$H src/testing/mocks/handlers/__tests__/home.test.ts" \
 --assert "only others' comments of the last 7 days make news" --assert "the newest of them orders and is named" --assert "at most 5" --assert "no drafts, not even own ones" --assert "muted is not news but is counted" --assert "open questions are discussions without an answer"

ursus new api_contract API-HOME --parent HOME --title "GET /home" \
 --text 'GET {API_URL}/home answers 401 when not signed in, else 200 `{ news, numbers }`, interpreted as in DOM-HOME. Each entry of `news` is exactly `{ discussionId, title, lastCommentBy, lastCommentAt, closed }`: `lastCommentBy` is first and last name, `Former member` for who is not in the team; `lastCommentAt` is the timestamp of that comment; `closed` says that the discussion takes no reply. `numbers` is exactly `{ discussions, openQuestions, comments, members }`, all exact.' \
 --verification "$H src/testing/mocks/handlers/__tests__/home.test.ts" \
 --assert "exactly these fields" --assert "Former member for a removed person" --assert "401 when not signed in" --assert "only the caller's team" --assert "exact numbers above 99"

ursus new behavior HOME-API --parent HOME --title "The API answers the home page" \
 --text "The mocked API answers GET /home as API-HOME and DOM-HOME say." \
 --link implements:API-HOME --link implements:DOM-HOME --link depends_on:DRAFT-API --link depends_on:ANSWER-API --link depends_on:MUTE-API \
 --verification "$H src/testing/mocks/handlers/__tests__/home.test.ts" --assert "the answer matches contract and domain"

ursus new behavior HOME-NEWS --parent HOME --title "The home page shows news" \
 --text 'Below the greeting, under the heading `News`, /app lists the news: each discussion with its title as a link to it, who wrote last and when. Without any it says `Nothing new`. Openin
... [2094 more characters]
````
<details><summary>result, 2402 chars</summary>

````
created nodes/features/HOME.json
linked
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-NEWS.json
created nodes/behaviors/HOME-REPLY.json
created nodes/behaviors/HOME-NUMBERS.json
ok: 0 error(s), 0 warning(s)
# Nodes

HOME [feature]: Home page (in APP)
DOM-HOME [domain]: News and the numbers of a team (in HOME)
API-HOME [api_contract]: GET /home (in HOME)
HOME-API [behavior]: The API answers the home page (in HOME, depends_on ANSWER-API, depends_on DRAFT-API, depends_on MUTE-API, implements API-HOME, implements DOM-HOME)
HOME-NEWS [behavior]: The home page shows news (in HOME, depends_on HOME-API)
HOME-REPLY [behavior]: Reply from the home page (in HOME, depends_on HOME-NEWS)
HOME-NUMBERS [behavior]: The home page shows the team in numbers (in HOME, depends_on HOME-API)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: Only its author can learn that a draft exists (binds all of them)
- POL-FORM-DISCARD [policy]: Nobody loses what they have typed by closing a form (binds all of them)
- POL-NO-SUCCESS [policy]: No new success messages (binds all of them)
- POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes (binds all of them)
- POL-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-COUNT-DISPLAY [policy]: Numbers of things stop at 99+ (binds all of them)
- POL-FORMER-MEMBER [policy]: People who left are named Former member (binds all of them)
- POL-ACTIVITY-COMPLETE [policy]: Whatever anybody does in a discussion is in the activity (binds all of them)
- POL-MUTED-QUIET [policy]: A muted discussion does not make itself heard (binds all of them)
- POL-TIMES [policy]: All times read Today, Yesterday or a date (binds all of them)
- POL-REPORT-PRIVATE [policy]: A report is confidential (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
- DOM-DISC-PIN [domain]: Pinned discussion
- API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
- API-DISC-PIN [api_contract]: Pin and unpin endpoints
- DEC-DISC-URL [decision]: The address holds the list state
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat components/layouts/dashboard-layout.tsx; cat app/routes/app/root.tsx
````
<details><summary>result, 7417 chars</summary>

````
import {
  Home,
  PanelLeft,
  Folder,
  Users,
  User2,
  Activity,
  Flag,
} from 'lucide-react';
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
    { name: 'Activity', to: paths.a
... [4917 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
import re
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))

def write(p,s):
    import os; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s)

write('src/testing/mocks/handlers/home.ts', """import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findPerson,
  isAnswered,
  isMuted,
  networkDelay,
  requireAuth,
} from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // drafts, the caller's own included, are not yet the team's
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user?.teamId } } })
        .filter((discussion) => !discussion.draft)
        .map((discussion) => ({
          discussion,
          comments: db.comment.findMany({
            where: { discussionId: { equals: discussion.id } },
          }),
        }));

      const since = Date.now() - NEWS_AGE;
      const news = discussions
        .filter(({ discussion }) => !isMuted(user?.id, discussion.id))
        .flatMap(({ discussion, comments }) => {
          const [latest] = comments
            .filter((c) => c.authorId !== user?.id && c.createdAt >= since)
            // reversed first: of equal times the later recorded comes first
            .reverse()
            .sort((a, b) => b.createdAt - a.createdAt);
          return latest ? [{ discussion, latest }] : [];
        })
        .sort((a, b) => b.latest.createdAt - a.latest.createdAt)
        .slice(0, NEWS_SIZE)
        .map(({ discussion, latest }) => {
          const author = findPerson(latest.authorId, discussion.teamId);
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: latest.createdAt,
            closed: discussion.closed,
          };
        });

      const numbers = {
        discussions: discussions.length,
        openQuestions: discussions.filter(
          ({ discussion }) =>
            !isAnswered(discussion.id, discussion.answerId),
        ).length,
        comments: discussions.reduce(
          (sum, { comments }) => sum + comments.length,
          0,
        ),
        members: db.user.count({
          where: { teamId: { equals: user?.teamId } },
        }),
      };

      return HttpResponse.json({ news, numbers });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
""")
p='src/testing/mocks/handlers/index.ts
... [21562 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**17. Bash** 
````
d=src/app/routes/app/__tests__
cat > $d/home-page.tsx <<'EOF'
import { DashboardLayout } from '@/components/layouts';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import DashboardRoute from '../dashboard';

export const wait = { timeout: 4000 };
export const HOUR = 60 * 60 * 1000;

export const setUp = async () => {
  const me = await createUser({ role: 'USER' });
  const ann = await createUser({
    teamId: me.teamId,
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const discussion = (title: string, extra: object = {}) =>
    createDiscussion({ title, teamId: me.teamId, authorId: me.id, ...extra });
  const comment = (discussionId: string, createdAt = Date.now() - HOUR) =>
    db.comment.create({
      discussionId,
      authorId: ann.id,
      body: 'Yes',
      createdAt,
    });
  return { me, ann, discussion, comment };
};

// the dashboard inside the real layout
export const openHome = (user: object) =>
  renderApp(
    <DashboardLayout>
      <DashboardRoute />
    </DashboardLayout>,
    {
      user,
      path: '/app',
      url: '/app',
      routes: [
        { path: '/app/discussions/:discussionId', element: <p>Elsewhere</p> },
        { path: '/auth/login', element: <p>Signed out</p> },
      ],
    },
  );

export const newsItems = async () =>
  within(
    await screen.findByRole('list', { name: 'news' }, wait),
  ).getAllByRole('listitem');

export const item = async (title: string) => {
  const items = await newsItems();
  return items.find((li) => within(li).queryByRole('link', { name: title }))!;
};
EOF
cat > $d/home.test.tsx <<'EOF'
import { db } from '@/testing/mocks/db';
import { screen, userEvent, waitFor, within } from '@/testing/test-utils';

import {
  HOUR,
  item,
  newsItems,
  openHome,
  setUp,
  wait,
} from './home-page';

const numbers = async () => {
  const heading = await screen.findByRole(
    'heading',
    { name: 'Your team' },
    wait,
  );
  return within(heading.parentElement!)
    .getAllByRole('listitem')
    .map((li) => li.textContent);
};

test('news shows title link, who wrote last and when, newest first', async () => {
  const { me, discussion, comment } = await setUp();
  const older = await discussion('Older');
  const newer = await discussion('Newer');
  const yesterday = new Date();
  yesterday.setDate(yesterday.getDate() - 1);
  yesterday.setHours(14, 5, 0, 0);
  comment(older.id, yesterday.getTime());
  comment(newer.id, Date.now());

  await openHome(me);

  const items = await newsItems();
  expect(screen.getByRole('heading', { name: 'News' })).toBeInTheDocument();
  expect(items).toHaveLength(2);
  expect(items[0]).toHaveTextContent('Newer');
  expect(items[0]).toHaveTextContent(/Ann Lee, Today, \d\d:\d\d/);
  expect(items[1]).toHaveTextContent('Ann Lee, Yesterday, 14:05');
  expect(
    within(items[1]).getByRole('link', { name: 'Older' }),
  ).toHaveAttribute('href', `/app/disc
... [9289 more characters]
````
<details><summary>result, 7584 chars</summary>

````
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-collection/dist/index.mjs:42:24
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at CollectionProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-collection/dist/index.mjs:26:24)
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-roving-focus/dist/index.mjs:39:22
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-primitive/dist/index.mjs:34:26
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dismissable-layer/dist/index.mjs:30:42
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-primitive/dist/index.mjs:34:26
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-focus-scope/dist/index.mjs:22:19
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at /work/bulletproof-react/apps/react-vite/node_modules/react-remove-scroll/dist/es5/UI.js:16:21
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:241:26
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:208:100
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-collection/dist/index.mjs:42:24
  
... [5084 more characters]
````
</details>

The new tests pass (26 of 26). Now I'm running the full suite, type check and lint, then breaking the code on purpose to confirm the tests catch it.


**18. Bash** 
````
yarn vitest run src/app/routes/app/__tests__/home-reply.test.tsx 2>&1 | grep -E "^Warning|Error:" | sort | uniq -c | head; yarn vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL" | head -30; yarn check-types 2>&1 | tail -15; yarn lint 2>&1 | tail -30
````
<details><summary>result, 3141 chars</summary>

````
      2 Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
      2 Warning: An update to FocusScope inside a test was not wrapped in act(...).
      2 Warning: An update to Menu inside a test was not wrapped in act(...).
      2 Warning: An update to PopperContent inside a test was not wrapped in act(...).
      4 Warning: An update to Presence inside a test was not wrapped in act(...).
 Test Files  47 passed (47)
      Tests  218 passed (218)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.79s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/home-reply.test.tsx
   44:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
   50:13  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
   57:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
   59:19  error  Avoid destructuring queries from `render` result, use `screen.findByText` instead      testing-library/prefer-screen-queries
   71:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
   76:13  error  Avoid destructuring queries from `render` result, use `screen.getByLabelText` instead  testing-library/prefer-screen-queries
   94:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
  104:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
  108:13  error  Avoid destructuring queries from `render` result, use `screen.getByLabelText` instead  testing-library/prefer-screen-queries
  110:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
  123:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` instead       testing-library/prefer-screen-queries
  128:13  error  Avoid destructuring queries from `render` result, use `screen.getByLabelText` instead  testing-library/prefer-screen-queries
  130:28  error  Avoid destructuring queries from `render` result, use `screen.getByRole` 
... [641 more characters]
````
</details>

**19. Bash** 
````
f=src/app/routes/app/__tests__/home-reply.test.tsx && perl -0pi -e 's/return within\(li\);\n\};/return li;\n};/; s/\b(li|sent|lunch|done)\.(getBy|findBy|queryBy)/within($1).$2/g; s/const done = within\(await item\(.Done.\)\);/const done = await item(\x27Done\x27);/; s/const lunch = within\(await item\(.Lunch.\)\);/const lunch = await item(\x27Lunch\x27);/; s/done\n    \.queryByRole/within(done)\n    .queryByRole/; s/done\.queryByRole/within(done).queryByRole/' $f && npx prettier --write $f >/dev/null; yarn -s lint; yarn -s check-types; yarn vitest run home 2>&1 | grep -E "Test Files|Tests |✗|×" 
````
<details><summary>result, 53 chars</summary>

````
 Test Files  3 passed (3)
      Tests  26 passed (26)
````
</details>

**20. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'; I='src/components/ui/form/inline-forms.tsx'
R='src/features/comments/components/reply-form.tsx'; T='src/features/home/components/team-numbers.tsx'
M=[
(H,'c.authorId !== user?.id &&',''),(H,'&& c.createdAt >= since',''),(H,'NEWS_SIZE = 5','NEWS_SIZE = 6'),
(H,'7 * 24 * 60','8 * 24 * 60'),(H,'.filter((discussion) => !discussion.draft)',''),
(H,'.filter(({ discussion }) => !isMuted(user?.id, discussion.id))',''),
(H,'.sort((a, b) => b.latest.createdAt - a.latest.createdAt)',''),
(H,'.sort((a, b) => b.createdAt - a.createdAt);',';'),
(H,'!isAnswered(discussion.id, discussion.answerId)','!discussion.answerId'),
(H,"where: { teamId: { equals: user?.teamId } } })\n        .filter","where: {} })\n        .filter"),
(H,"count({\n          where: { teamId: { equals: user?.teamId } },","count({\n          where: {},"),
(H,'closed: discussion.closed,','closed: false,'),
(H,'findPerson(latest.authorId, discussion.teamId)',"findPerson(latest.authorId, db.user.findFirst({where:{id:{equals:latest.authorId}}})?.teamId)"),
(N,'!news.closed && ',''),(N,'shown.splice(index, 0, news)','void index'),(N,'Nothing new','No news'),
(R,'disabled={createCommentMutation.isPending || isClosed}','disabled={createCommentMutation.isPending}'),
(I,'if (isDone) close.current();',''),
(I,'hasChanges() ? setIsAsking(true) : onClose()','onClose()'),
(I,'useWarnBeforeUnload(true, hasChanges);',''),
(I,'<LeaveGuard hasChanges={hasChanges} onDiscard={forget} />','<span />'),
(I,'reportToPage?.(id, isDirty);',''),
('src/components/layouts/dashboard-layout.tsx','if (hasUnsentInlineForms()) setIsAskingToSignOut(true);\n    else ','') ,
('src/features/comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['home'] });",''),
('src/features/home/api/get-home.ts','gcTime: 0,',''),
(T,"'open question'","'question'"),(T,'formatCount(numbers.comments, \'comment\')','`${numbers.comments} comments`'),
]
for f,a,b in M:
    s=open(f).read()
    if a not in s: print('MISSING',f,a); continue
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run('yarn vitest run home',shell=True,capture_output=True,text=True,timeout=200)
        print('caught ' if r.returncode else 'SURVIVED', f.split('/')[-1], a[:60].replace('\n',' '), flush=True)
    finally:
        open(f,'w').write(s)
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 2772 chars</summary>

````
caught  home.ts c.authorId !== user?.id &&
caught  home.ts && c.createdAt >= since
caught  home.ts NEWS_SIZE = 5
caught  home.ts 7 * 24 * 60
caught  home.ts .filter((discussion) => !discussion.draft)
caught  home.ts .filter(({ discussion }) => !isMuted(user?.id, discussion.id
caught  home.ts .sort((a, b) => b.latest.createdAt - a.latest.createdAt)
SURVIVED home.ts .sort((a, b) => b.createdAt - a.createdAt);
caught  home.ts !isAnswered(discussion.id, discussion.answerId)
caught  home.ts where: { teamId: { equals: user?.teamId } } })         .filt
caught  home.ts count({           where: { teamId: { equals: user?.teamId } 
caught  home.ts closed: discussion.closed,
SURVIVED home.ts findPerson(latest.authorId, discussion.teamId)
caught  news-list.tsx !news.closed && 
caught  news-list.tsx shown.splice(index, 0, news)
caught  news-list.tsx Nothing new
SURVIVED reply-form.tsx disabled={createCommentMutation.isPending || isClosed}
caught  inline-forms.tsx if (isDone) close.current();
caught  inline-forms.tsx hasChanges() ? setIsAsking(true) : onClose()
caught  inline-forms.tsx useWarnBeforeUnload(true, hasChanges);
caught  inline-forms.tsx <LeaveGuard hasChanges={hasChanges} onDiscard={forget} />
caught  inline-forms.tsx reportToPage?.(id, isDirty);
caught  dashboard-layout.tsx if (hasUnsentInlineForms()) setIsAskingToSignOut(true);     
caught  create-comment.ts queryClient.invalidateQueries({ queryKey: ['home'] });
caught  get-home.ts gcTime: 0,
caught  team-numbers.tsx 'open question'
caught  team-numbers.tsx formatCount(numbers.comments, 'comment')
 M .eslintrc.cjs
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/home-page.tsx
?? src/app/routes/app/__tests__/home-reply.test.tsx
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-forms-store.ts
?? src/components/ui/form/inline-forms.tsx
?? src/components/ui/form/use-dirty-forms.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/no
... [272 more characters]
````
</details>

**21. Bash** 
````
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
p='src/testing/mocks/handlers/__tests__/home.test.ts'
sub(p,"""  comment(id, 3 * HOUR);
  const newest = comment(id, 2 * HOUR, bob.id);
""","""  // recorded out of order: the time counts
  const newest = comment(id, 2 * HOUR, bob.id);
  comment(id, 3 * HOUR);
""")
sub(p,"""test('answers 401""","""test('who is in another team now is a Former member', async () => {
  const { discussion, comment } = await setUp();
  const gone = await createUser({ firstName: 'Gus', lastName: 'Gone' });
  comment((await discussion('Party')).id, HOUR, gone.id);

  expect((await home()).news).toMatchObject([
    { lastCommentBy: 'Former member' },
  ]);
});

test('answers 401""")
p='src/app/routes/app/__tests__/home-reply.test.tsx'
s=open(p).read()+"""
test('an open form offers no Send once its discussion is closed', async () => {
  const { party } = await withNews();
  const lunch = await openReply('Lunch', 'Keep me');
  const sent = await openReply('Party', 'Go');
  db.discussion.update({
    where: { title: { equals: 'Lunch' } },
    data: { closed: true },
  });

  await userEvent.click(within(sent).getByRole('button', { name: 'Send' }));

  await waitFor(
    () =>
      expect(
        within(lunch).getByRole('button', { name: 'Send' }),
      ).toBeDisabled(),
    { timeout: 4000 },
  );
  expect(within(lunch).getByLabelText('Your reply')).toHaveValue('Keep me');
  expect(comments(party.id)).toEqual(['Yes', 'Go']);
});
"""
if 'const openReply' not in s: s=s.replace('openReply(', 'reply(')
open(p,'w').write(s)
EOF
grep -n "const reply\|const openReply" src/app/routes/app/__tests__/home-reply.test.tsx
sed -i 's/where: { title: { equals: .Lunch. } },/where: { title: { equals: \x27Lunch\x27 } },/' src/app/routes/app/__tests__/home-reply.test.tsx
npx prettier --write src/app/routes/app/__tests__/home* src/testing/mocks/handlers/__tests__/home.test.ts >/dev/null
sed -i 's/^M=\[$/M=[/' /tmp/mut.py; python3 - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M=[')+3; b=s.index(']\nfor f,a,b')
s=s[:a]+"""
(H,'.sort((a, b) => b.createdAt - a.createdAt);',';'),
(H,'findPerson(latest.authorId, discussion.teamId)',"findPerson(latest.authorId, db.user.findFirst({where:{id:{equals:latest.authorId}}})?.teamId)"),
(R,'disabled={createCommentMutation.isPending || isClosed}','disabled={createCommentMutation.isPending}'),
"""+s[b:]
open('/tmp/mut.py','w').write(s)
EOF
python3 /tmp/mut.py; yarn -s lint; yarn -s check-types; yarn vitest run home 2>&1 | grep -E "Test Files|Tests |✗|×"
cd /work/bulletproof-react && ursus edit HOME-REPLY --replace "A form with text asks before it is closed or the page is left (POL-FORM-DISCARD)." "A form with text asks before it is closed, the page is left or the person signs out (POL-FORM-DISCARD)." --replace "when its discussion is not among the news any more." "when its discussion is not among the news any more; once the news says that the d
... [250 more characters]
````
<details><summary>result, 763 chars</summary>

````
23:const reply = async (title: string, text = '') => {
caught  home.ts .sort((a, b) => b.createdAt - a.createdAt);
caught  home.ts findPerson(latest.authorId, discussion.teamId)
caught  reply-form.tsx disabled={createCommentMutation.isPending || isClosed}
   × an open form offers no Send once its discussion is closed 4530ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  1 failed | 2 passed (3)
      Tests  1 failed | 27 passed (28)
edited
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-NEWS, HOME-REPLY, HOME-NUMBERS
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
ok: 0 error(s), 0 warning(s)
fmt ok
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && yarn vitest run home-reply -t "once its discussion is closed" 2>&1 | grep -v "^ *at " | grep -B5 -A40 "Failed Tests" | head -60
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**23. Bash** 
````
yarn vitest run home-reply -t "once its discussion is closed" > /tmp/v.txt 2>&1; grep -vE "^\s+at " /tmp/v.txt | grep -A30 -E "×|✓|FAIL|TestingLibrary|AssertionError" | head -50
````
<details><summary>result, 369 chars</summary>

````
 ✓ src/app/routes/app/__tests__/home-reply.test.tsx  (12 tests | 11 skipped) 1068ms
   ✓ an open form offers no Send once its discussion is closed 1066ms

 Test Files  1 passed (1)
      Tests  1 passed | 11 skipped (12)
   Start at  03:31:58
   Duration  2.20s (transform 279ms, setup 337ms, collect 474ms, tests 1.07s, environment 166ms, prepare 33ms)

Done in 2.56s.
````
</details>

**24. Bash** 
````
f=src/app/routes/app/__tests__/home-reply.test.tsx && sed -i "s/const { party } = await withNews();\n  const lunch = await/X/; /an open form offers no Send/,\$ { s/const { party } = await withNews();/const { party, lunch: other } = await withNews();/; s/where: { title: { equals: 'Lunch' } },/where: { id: { equals: other.id } },/ }" $f && npx prettier --write $f >/dev/null && yarn vitest run home 2>&1 | grep -E "Test Files|Tests |✗|×"
sed -i 's/^M=\[$/M=[/' /tmp/mut.py; python3 - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M=[')+3; b=s.index(']\nfor f,a,b')
s=s[:a]+"""
(R,'disabled={createCommentMutation.isPending || isClosed}','disabled={createCommentMutation.isPending}'),
"""+s[b:]
open('/tmp/mut.py','w').write(s)
EOF
python3 /tmp/mut.py
yarn vitest run 2>&1 | grep -E "Test Files|Tests |✗|×"; yarn -s lint; yarn -s check-types; git diff --stat
````
<details><summary>result, 967 chars</summary>

````
 Test Files  3 passed (3)
      Tests  28 passed (28)
caught  reply-form.tsx disabled={createCommentMutation.isPending || isClosed}
 Test Files  47 passed (47)
      Tests  220 passed (220)
 apps/react-vite/.eslintrc.cjs                      |  5 ++++
 apps/react-vite/src/app/routes/app/dashboard.tsx   | 18 +++++++++++
 .../src/components/layouts/dashboard-layout.tsx    | 21 ++++++++++++-
 .../src/components/ui/form/form-drawer.tsx         | 20 ++-----------
 apps/react-vite/src/components/ui/form/index.ts    |  3 ++
 .../src/features/comments/api/create-comment.ts    |  2 ++
 .../react-vite/src/testing/mocks/handlers/index.ts |  2 ++
 apps/react-vite/src/types/api.ts                   | 20 +++++++++++++
 specgraph/graph.json                               | 35 ++++++++++++++++++++++
 specgraph/nodes/features/APP.json                  |  3 +-
 specgraph/nodes/policies/POL-DISC-CODE.json        |  3 +-
 11 files changed, 112 insertions(+), 20 deletions(-)
````
</details>

**25. Bash** 
````
ls .env*; ls -a e2e; timeout 200 yarn playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -v "^ M\|??"
````
<details><summary>result, 1424 chars</summary>

````
.env
.env.example
.env.example-e2e
.
..
.eslintrc.cjs
tests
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
````
</details>

**26. Bash** 
````
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
cat > e2e/tests/zz-tmp-home.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test.use({ storageState: { cookies: [], origins: [] } });

const hash = (str: string) => {
  let h = 5381;
  let i = str.length;
  while (i) h = (h * 33) ^ str.charCodeAt(--i);
  return String(h >>> 0);
};

test('home page', async ({ page }) => {
  const now = Date.now();
  const user = (id: string, firstName: string, role: string) => ({
    id, firstName, lastName: 'Test', email: `${id}@example.com`,
    password: hash('password'), teamId: 't', role, bio: '', createdAt: now,
  });
  const disc = (id: string, title: string) => ({
    id, title, body: 'x', authorId: 'me', teamId: 't', createdAt: now,
  });
  const data = {
    team: [{ id: 't', name: 'T', description: '', createdAt: now }],
    user: [user('me', 'Me', 'ADMIN'), user('ann', 'Ann', 'USER')],
    discussion: [disc('a', 'Summer party'), disc('b', 'Lunch plans')],
    comment: [
      { id: 'c1', body: 'hi', authorId: 'ann', discussionId: 'a', createdAt: now - 3600000 },
      { id: 'c2', body: 'yo', authorId: 'ann', discussionId: 'b', createdAt: now - 90000000 },
    ],
  };
  await page.goto('/');
  await page.evaluate((d) => localStorage.setItem('msw-db', d), JSON.stringify(data));
  await page.goto('/auth/login');
  await page.getByLabel('Email Address').fill('me@example.com');
  await page.getByLabel('Password').fill('password');
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL('**/app');
  await expect(page.getByText('2 comments')).toBeVisible();
  const first = page.getByRole('list', { name: 'news' }).getByRole('listitem').first();
  await first.getByRole('button', { name: 'Reply' }).click();
  await first.getByLabel('Your reply').fill('See you there');
  await page.screenshot({ path: 'test-results-home.png', fullPage: true });
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(first.getByLabel('Your reply')).toHaveValue('See you there');
  await first.getByRole('button', { name: 'Send' }).click();
  await expect(page.getByText('3 comments')).toBeVisible();
  await expect(page.getByLabel('Your reply')).toBeHidden();
});
EOF
timeout 250 yarn -s playwright test -c tmp-pw.config.ts --reporter=line 2>&1 | tail -30
````
<details><summary>result, 573 chars</summary>

````
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp-home.spec.ts:12:1 › home page
[1A[2K  4 passed (23.5s)
````
</details>

**27. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/test-results-home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**28. Bash** 
````
rm -rf tmp-pw.config.ts e2e/tests/zz-tmp-home.spec.ts test-results-home.png && git status --short --ignored | grep -v node_modules; yarn -s lint && yarn -s check-types && echo CLEAN; cat > /work/handoff/worklog.md <<'EOF'
# Work log: home page

(Entries written together at the end of the work, not each at the moment it happened.)

- **Request vs. rule: Reply on closed discussions.** "Each has a button Reply", but POL-CLOSED-FROZEN forbids offering a comment there. Wanted: a word on closed discussions. Did: closed ones stay in the news without Reply. Major.
- **Request's API fields are not enough for that.** `news` has no way to say a discussion is closed. Did: added `closed` to each news entry. Major.
- **Guess: "somebody else commented most recently" / "who wrote last".** Read as the newest comment by somebody else; my own comments neither add, move nor get named. Major.
- **Guess: drafts and muting in the numbers.** DOM-DRAFT counts an author's own drafts in their lists; the home numbers leave all drafts out ("the team has"). So the home count can be lower than the list's. Muted discussions are not news but are counted. Minor.
- **Gap in existing forms code.** Discard protection lived only in `FormDrawer`; inline forms needed their own, including Sign Out, which a drawer covers but an inline form does not. A router allows one blocker, so one guard wraps all reply forms. Major.
- **Mock DB keeps records between tests of one file** (`resetDb` only clears localStorage). A lookup by title hit an earlier test's record; the test passed alone and failed in the file. Did: look up by id. Minor.
- **Playwright e2e does not start as configured**: the project's Playwright wants headless shell build 1217, which is not preinstalled. Did: temporary config with `executablePath=/opt/pw-browsers/chromium`, removed afterwards. Minor.
EOF
cd ..; cd ..; ursus context HOME-API HOME-NEWS HOME-REPLY HOME-NUMBERS --rule-titles --checks | head -60
````
<details><summary>result, 3720 chars</summary>

````
 M .eslintrc.cjs
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/home-page.tsx
?? src/app/routes/app/__tests__/home-reply.test.tsx
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-forms-store.ts
?? src/components/ui/form/inline-forms.tsx
?? src/components/ui/form/use-dirty-forms.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-NEWS.json
?? ../../specgraph/nodes/behaviors/HOME-NUMBERS.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
!! ../../.claude/
!! .env
!! e2e/.auth/
!! test-results/
CLEAN
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts  # HOME-API, API-HOME, DOM-HOME
  - the answer matches contract and domain
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home.test.tsx  # HOME-NEWS, HOME-NUMBERS
  - heading News, title link, name and time in the order of the API
  - Nothing new when empty
  - opening again shows what has happened since
  - the four numbers with singular and plural
  - 99+ above 99
  - a sent reply is counted
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home-reply.test.tsx  # HOME-REPLY
  - Send adds a comment to that discussion only, without a success message
  - empty is not sent
  - a refused reply keeps its text
  - no Reply on a closed discussion
  - Cancel with text asks, without text closes
  - leaving the page with text asks
  - open form survives its discussion leaving the news
  - signing out with text asks
  - reloading with text asks
  - no Send once the discussion is closed

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/han
... [1220 more characters]
````
</details>

**29. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Add news and team numbers to the home page

/app now lists the discussions others commented on in the last seven days,
with a reply form right there, and shows the team in numbers. The mocked
API answers GET /home. The discard protection of forms is shared with the
new inline forms and also covers signing out.

Open decisions:
- closed discussions stay in the news without Reply (alternative: leave them out); POL-CLOSED-FROZEN, HOME-REPLY
- news entries have a `closed` field beyond the requested four (alternative: the page asks per discussion); API-HOME
- "who wrote last" is the newest comment of somebody else; own comments neither add, move nor get named (alternative: the last writer, me included); DOM-HOME
- "last seven days" is 168 hours up to now (alternative: calendar days); DOM-HOME
- drafts, own ones included, are in neither news nor numbers (alternative: count own drafts like the list does); DOM-HOME
- muted discussions are not news but are counted (alternative: not counted either); DOM-HOME
- closed unanswered discussions count as open questions (alternative: leave them out); DOM-HOME
- several reply forms can be open, and they stay when their discussion leaves the news (alternative: one at a time); HOME-REPLY
- signing out with a typed reply asks first (alternative: sign out at once); HOME-REPLY
EOF
ursus check --strict; ursus sync --code apps/react-vite/src 2>&1 | tail; git status --short; git log --oneline | head -1
````
<details><summary>result, 125 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
8083ea0 Add news and team numbers to the home page
````
</details>

The Dashboard (`/app`) now shows News with inline replies and "Your team" in numbers below the greeting, backed by `GET /home` in the mocked API. The spec graph has a new `HOME` feature, and everything is in one commit (`8083ea0`).

**Checks**
- Full test suite: 220 of 220 passed.
- Type check and lint: clean.
- `ursus check --strict`: 0 errors, 0 warnings; `ursus sync --code apps/react-vite/src`: ok.
- Playwright: the existing tests and a temporary walk through the new page passed (4 of 4). This needed a temporary config pointing at the preinstalled Chromium, since the project's Playwright expects a browser build that isn't here.
- I broke the key lines on purpose to see the tests fail. Gaps this showed were closed.

**Decisions for you to overrule**
- **Closed discussions:** they can appear in News but have no "Reply" button, because an existing rule forbids offering comments on them.
- **One extra API field:** each news entry also has `closed`, so the page knows when to hide "Reply".
- **Who wrote last:** this means the latest comment by somebody else. Your own replies don't add, move or remove a discussion.
- **Seven days:** the last 168 hours, not calendar days.
- **Drafts:** they are left out of News and the numbers, including your own. The discussion count can therefore be lower than your discussion list's.
- **Muted discussions:** they are hidden from News but still counted.
- **Open questions:** closed discussions without an answer count.
- **Typed replies:** you are asked before losing one, including on sign-out. Several reply forms can be open, and they stay even if their discussion drops out of News.

The work log is in `/work/handoff/worklog.md`; I wrote its entries together at the end, not as each thing happened.
