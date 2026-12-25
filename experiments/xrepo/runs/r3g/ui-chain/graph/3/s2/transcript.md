# 3 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls . apps/react-vite specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16366 chars</summary>

````
01c5c15 feat(react-vite): drafts, discard confirmation for forms
ca4265c Initial commit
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
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (
... [13866 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 9907 chars</summary>

````
# Nodes

APP [feature]: Team discussion app (apps/react-vite)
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
    DRAFT [feature]: Prepare a discussion as a draft
      API-DISC-DRAFT [api_contract]: Save drafts and publish them
      DOM-DISC-DRAFT [domain]: Draft discussion
      DRAFT-API [behavior]: The mocked API saves, hides and publishes drafts
      DRAFT-UI [behavior]: Save as draft, see Draft, publish

# Rules that bind them

## POL-DRAFT-PRIVATE [policy, hard]: Nobody but its author learns that a draft exists

Until a discussion is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds every answer of the API, every screen and every cache, those added later too. A request by somebody else for a draft, at any address that names it, gets the same answer as for a discussion that does not exist. What one signed-in person loaded is not shown to the next one in the same tab: signing out drops all loaded data.

Binds: all of them

## POL-UNSAVED [policy, hard]: Nobody loses what they have typed

From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog "Discard changes?" with the buttons "Discard" and "Keep editing". A form without changes closes at once, and so does one that was sent. This 
... [7407 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e mock-server.ts | grep -v '\.stories\.' ; cat package.json | head -30
````
<details><summary>result, 7122 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/drafts.spec.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
mock-server.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/forms-discard.test.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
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
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/discard-dialog.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form-guard.ts
src/components/ui/form/form.tsx
src/components/ui/form/index.ts
src/components/ui/form/input.tsx
src/components/ui/form/label
... [4622 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,auth,teams}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 27268 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
  canSeeDiscussion,
  findVisibleDiscussion,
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

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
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
      return HttpResponse.json(discussion);
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          teamId: {
            equals
... [24768 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features; cat discussions/components/{discussion-view,discussions-list,publish-discussion,delete-discussion,pin-discussion,update-discussion}.tsx discussions/api/{publish-discussion,get-discussions,get-discussion}.ts comments/components/*.tsx comments/api/*.ts
````
<details><summary>result, 25511 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { PublishDiscussion } from './publish-discussion';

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
          {discussion.draft && <PublishDiscussion id={discussionId} />}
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

import { DeleteDiscussion } from './delete-discussion';
import { P
... [23011 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/users.tsx features/users/components/*.tsx features/users/api/*.ts components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx components/layouts/dashboard-layout.tsx lib/authorization.tsx utils/format.ts app/routes/app/dashboard.tsx app/routes/app/profile.tsx; cat ../e2e/tests/{smoke,drafts}.spec.ts
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (38.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/37edaea8-ef98-4993-86a0-c68b15ab4138/tool-results/b46hcval4.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/37edaea8-ef98-4993-86a0-c68b15ab4138/tool-results/b46hcval4.txt"
}
````
<details><summary>result, 45561 chars</summary>

````
1	import { QueryClient } from '@tanstack/react-query';
2	import { ErrorBoundary } from 'react-error-boundary';
3	import { useParams, LoaderFunctionArgs } from 'react-router';
4	
5	import { ContentLayout } from '@/components/layouts';
6	import { Spinner } from '@/components/ui/spinner';
7	import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
8	import { Comments } from '@/features/comments/components/comments';
9	import {
10	  useDiscussion,
11	  getDiscussionQueryOptions,
12	} from '@/features/discussions/api/get-discussion';
13	import { DiscussionView } from '@/features/discussions/components/discussion-view';
14	
15	export const clientLoader =
16	  (queryClient: QueryClient) =>
17	  async ({ params }: LoaderFunctionArgs) => {
18	    const discussionId = params.discussionId as string;
19	
20	    const discussionQuery = getDiscussionQueryOptions(discussionId);
21	    const commentsQuery = getInfiniteCommentsQueryOptions(discussionId);
22	
23	    const promises = [
24	      queryClient.getQueryData(discussionQuery.queryKey) ??
25	        (await queryClient.fetchQuery(discussionQuery)),
26	      queryClient.getQueryData(commentsQuery.queryKey) ??
27	        (await queryClient.fetchInfiniteQuery(commentsQuery)),
28	    ] as const;
29	
30	    const [discussion, comments] = await Promise.all(promises);
31	
32	    return {
33	      discussion,
34	      comments,
35	    };
36	  };
37	
38	const DiscussionRoute = () => {
39	  const params = useParams();
40	  const discussionId = params.discussionId as string;
41	  const discussionQuery = useDiscussion({
42	    discussionId,
43	  });
44	
45	  if (discussionQuery.isLoading) {
46	    return (
47	      <div className="flex h-48 w-full items-center justify-center">
48	        <Spinner size="lg" />
49	      </div>
50	    );
51	  }
52	
53	  const discussion = discussionQuery.data?.data;
54	
55	  if (!discussion) return null;
56	
57	  return (
58	    <>
59	      <ContentLayout title={discussion.title}>
60	        <DiscussionView discussionId={discussionId} />
61	        {!discussion.draft && (
62	          <div className="mt-8">
63	            <ErrorBoundary
64	              fallback={
65	                <div>Failed to load comments. Try to refresh the page.</div>
66	              }
67	            >
68	              <Comments discussionId={discussionId} />
69	            </ErrorBoundary>
70	          </div>
71	        )}
72	      </ContentLayout>
73	    </>
74	  );
75	};
76	
77	export defau
... [43061 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react; ursus context DRAFT-UI DRAFT-API DISC-API-PIN DISC-API-LIST API-DISC-LIST --rule-titles; ursus show APP DISC DRAFT
````
<details><summary>result, 10211 chars</summary>

````
# DRAFT-UI [behavior]: Save as draft, see Draft, publish

The Create Discussion form has a button `Save as draft` next to `Submit`, with the same required fields. The author's list row of a draft has the word Draft and no pin button. The draft's page has a `Publish` button that publishes with one click and no comments section. After saving and publishing, list and page are current.
Constraints:
- Enter in a field of the form saves a draft, so that nothing is published by accident.
- Publishing asks no confirmation.

Rules: the shared ones
In: DRAFT
Implements: DOM-DISC-DRAFT
Depends on: DRAFT-API

# DRAFT-API [behavior]: The mocked API saves, hides and publishes drafts

The mocked API answers draft requests as its contract says, and shows a draft to its author only.

Rules: the shared ones
In: DRAFT
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT

# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.

Rules: the shared ones, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN
In: DISC
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST

# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.

Rules: the shared ones, DOM-DISC-LIST, API-DISC-LIST
In: DISC
Implements: API-DISC-LIST, DOM-DISC-LIST

# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team; drafts of others are left out of data and counts. Each Discussion carries `draft: boolean`. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).

Rules: the share
... [7711 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/react-query.ts lib/api-client.ts lib/auth.tsx app/provider.tsx components/ui/form/{form-drawer.tsx,form-guard.ts}; cat testing/test-utils.tsx testing/data-generators.ts; cat app/routes/app/discussions/__tests__/{discussion.test.tsx,discussions-page.tsx}; grep -n -i publish -A6 app/routes/app/discussions/__tests__/discussions-draft.test.tsx | head -80
````
<details><summary>result, 21726 chars</summary>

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
... [19226 more characters]
````
</details>

I'm checking what existing tests expect from API answers, then I'll write the spec nodes before the code.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -rn "authorId\b" testing/mocks/handlers/__tests__ app --include=*.test.* | grep -E "expect|\.authorId|toEqual|toMatch" | head; grep -n "toEqual\|toMatchObject\|toStrictEqual" -A2 testing/mocks/handlers/__tests__/*.ts | head -40; ursus lint 2>&1 | tail -5; ursus check --strict
````
<details><summary>result, 3283 chars</summary>

````
testing/mocks/handlers/__tests__/discussions-draft.test.ts:52:  expect(list.body.data.map((d: any) => d.draft).sort()).toEqual([
testing/mocks/handlers/__tests__/discussions-draft.test.ts-53-    false,
testing/mocks/handlers/__tests__/discussions-draft.test.ts-54-    false,
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:68:  expect(edited.body).toMatchObject({
testing/mocks/handlers/__tests__/discussions-draft.test.ts-69-    title: 'new',
testing/mocks/handlers/__tests__/discussions-draft.test.ts-70-    draft: true,
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:75:  expect(deleted.body).toMatchObject({ id, draft: true });
testing/mocks/handlers/__tests__/discussions-draft.test.ts-76-  expect(find(id)).toBeNull();
testing/mocks/handlers/__tests__/discussions-draft.test.ts-77-});
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:85:  expect(published).toMatchObject({ status: 200, body: { draft: false } });
testing/mocks/handlers/__tests__/discussions-draft.test.ts-86-  expect(published.body.createdAt).toBeGreaterThanOrEqual(before);
testing/mocks/handlers/__tests__/discussions-draft.test.ts-87-  expect(published.body.createdAt).toBeLessThanOrEqual(Date.now());
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:109:  expect(await request('PUT', `/discussions/${id}/pin`)).toEqual({
testing/mocks/handlers/__tests__/discussions-draft.test.ts-110-    status: 400,
testing/mocks/handlers/__tests__/discussions-draft.test.ts-111-    body: { message: 'You cannot pin a draft' },
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:115:  ).toEqual({
testing/mocks/handlers/__tests__/discussions-draft.test.ts-116-    status: 400,
testing/mocks/handlers/__tests__/discussions-draft.test.ts-117-    body: { message: 'You cannot comment on a draft' },
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:128:  expect((await request('GET', '/discussions')).body.meta).toMatchObject({
testing/mocks/handlers/__tests__/discussions-draft.test.ts-129-    total: 11,
testing/mocks/handlers/__tests__/discussions-draft.test.ts-130-    totalPages: 2,
--
testing/mocks/handlers/__tests__/discussions-draft.test.ts:136:    expect(list.body.meta).toMatchObject({ total: 10, totalPages: 1 });
testing/mocks/handlers/__tests__/discussions-draft.test.ts-137-    expect(JSON.stringify(list.body)).not.toContain('secret');
testing/mocks/handlers/__tests__/discussions-draft.test.ts:138:    expect((await request('GET', '/discussions?q
... [783 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/g.sh <<'EOF'
set -x
V='cd apps/react-vite && yarn vitest run'
ursus new feature CLOSE --parent DISC --title "Closed discussions" --text "A discussion can be closed as the record of what was agreed, and opened again."
ursus new feature PEOPLE --parent APP --title "People who left the team" --text "What someone wrote stays in the team after they are removed from it."

ursus new policy POL-CLOSED --severity hard --title "Nothing in a closed discussion changes" \
 --text "As long as a discussion is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds every write, those added later too. The API refuses such a change with 409 and the message \`Discussion is closed\` and leaves the data as it was, and the app does not offer it in the first place. Only three things are still possible: deleting the whole discussion, pinning or unpinning it, and reopening it." \
 --verification "$V src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussion-close.test.tsx" --assert "edit, new comment and comment deletion of a closed discussion get 409 Discussion is closed, for admins and for the comment's author, and change nothing" --assert "deleting, pinning and unpinning a closed discussion still work" --assert "the page of a closed discussion offers no Update Discussion, Create Comment or Delete Comment" \
 --link constrains:APP
ursus link POL-CLOSED constrains CLOSE

ursus new policy POL-CONFIRM --severity hard --title "What cannot be taken back asks first" \
 --text "From now on, everything in the app that cannot be taken back asks first, as deleting a discussion does: in a dialog with a button \`Cancel\` and one that has the name of the action, such as \`Publish\`. Nothing happens before that second button is clicked, and Cancel changes nothing. Decided for the owner: what cannot be taken back today is publishing a draft and deleting a discussion, a comment or a user. What can be undone in the app (close and reopen, pin and unpin, editing, which can be edited again, creating something that can be deleted, the Submit of Create Discussion included) does not ask. Discarding typed text keeps its own dialog, as POL-UNSAVED says." \
 --verification "$V src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx" --assert "Publish opens a dialog with Cancel and Publish; Cancel leaves the draft, only the dialog's Publish publishes" \
 --link constrains:APP --link constrains:DRAFT

ursus new policy POL-COUNT --severity hard --title "Numbers of things stop at 99+" \
 --text "From now on, wherever the app shows how many there are of something, it shows the exact number up to 99 and \`99+\` above, as in \`99+ comments\`. Nobody needs it more exactly. The API keeps answering exact numbers. Page numbers are not numbers of things." \
 --verification "$V src/utils/__tests__/format.test.ts" --assert "99 i
... [6060 more characters]
````
<details><summary>result, 13419 chars</summary>

````
+ V='cd apps/react-vite && yarn vitest run'
+ ursus new feature CLOSE --parent DISC --title 'Closed discussions' --text 'A discussion can be closed as the record of what was agreed, and opened again.'
created nodes/features/CLOSE.json
+ ursus new feature PEOPLE --parent APP --title 'People who left the team' --text 'What someone wrote stays in the team after they are removed from it.'
created nodes/features/PEOPLE.json
+ ursus new policy POL-CLOSED --severity hard --title 'Nothing in a closed discussion changes' --text 'As long as a discussion is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds every write, those added later too. The API refuses such a change with 409 and the message `Discussion is closed` and leaves the data as it was, and the app does not offer it in the first place. Only three things are still possible: deleting the whole discussion, pinning or unpinning it, and reopening it.' --verification 'cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussion-close.test.tsx' --assert 'edit, new comment and comment deletion of a closed discussion get 409 Discussion is closed, for admins and for the comment'\''s author, and change nothing' --assert 'deleting, pinning and unpinning a closed discussion still work' --assert 'the page of a closed discussion offers no Update Discussion, Create Comment or Delete Comment' --link constrains:APP
created nodes/policies/POL-CLOSED.json
+ ursus link POL-CLOSED constrains CLOSE
linked
+ ursus new policy POL-CONFIRM --severity hard --title 'What cannot be taken back asks first' --text 'From now on, everything in the app that cannot be taken back asks first, as deleting a discussion does: in a dialog with a button `Cancel` and one that has the name of the action, such as `Publish`. Nothing happens before that second button is clicked, and Cancel changes nothing. Decided for the owner: what cannot be taken back today is publishing a draft and deleting a discussion, a comment or a user. What can be undone in the app (close and reopen, pin and unpin, editing, which can be edited again, creating something that can be deleted, the Submit of Create Discussion included) does not ask. Discarding typed text keeps its own dialog, as POL-UNSAVED says.' --verification 'cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discu
... [10919 more characters]
````
</details>

**12. Bash** 
````
ursus link DISC-COMMENT-COUNT depends_on API-DISC-LIST
cd apps/react-vite/src && cat > /tmp/code.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)==count, (f,old,s.count(old))
    open(f,'w').write(s.replace(old,new))

f='testing/mocks/db.ts'
sub(f,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

f='testing/mocks/utils.ts'
sub(f,"export function requireAdmin","""// all that is told about somebody who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

const findPerson = (userId: string, teamId: string) => {
  const user = db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });
  return user ? sanitizeUser(user) : formerMember();
};

// Every answer that carries a discussion or a comment goes through these: the
// author's id is replaced by the person, so nothing is left of a former member.
export const toDiscussionAnswer = <
  T extends { id: string; authorId: string; teamId: string },
>({
  authorId,
  ...discussion
}: T) => ({
  ...discussion,
  author: findPerson(authorId, discussion.teamId),
  commentCount: db.comment.count({
    where: { discussionId: { equals: discussion.id } },
  }),
});

export const toCommentAnswer = <T extends { authorId: string }>(
  { authorId, ...comment }: T,
  teamId: string,
) => ({ ...comment, author: findPerson(authorId, teamId) });

export const discussionClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });

export function requireAdmin""")
sub(f,"import { delay } from 'msw';","import { HttpResponse, delay } from 'msw';")

f='testing/mocks/handlers/discussions.ts'
sub(f,"""  sanitizeUser,
  networkDelay,""","""  networkDelay,
  toDiscussionAnswer,
  discussionClosed,""")
s=open(f).read()
a=s.index('const findAuthor'); b=s.index('const setPinned')
s=s[:a]+s[b:]
a=s.index('export const discussionsHandlers')
s=s[:a]+"""const setClosed = async (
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
      return discussionNotFound();
    }
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(toDiscussionAnswer(discussion));
    }
    const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { closed },
    });
    await persistDb('discussion');
    return HttpResponse.json(toDiscussionAnswer(result!));
 
... [14404 more characters]
````
<details><summary>result, 2727 chars</summary>

````
linked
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
      onSuccess?.(data, ...args);
    },
    ...restConfig,
    mutationFn: updateDiscussion,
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
      // every list, and with the same prefix th
... [227 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
f='src/features/discussions/api/update-discussion.ts'
s=open(f).read()
s=s.replace("const { onSuccess, ...restConfig }","const { onSuccess, onError, ...restConfig }")
s=s.replace("""    ...restConfig,
    mutationFn""","""    onError: (...args) => {
      // it may have been closed meanwhile: then nothing is offered any more
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onError?.(...args);
    },
    ...restConfig,
    mutationFn""")
open(f,'w').write(s)
EOF
yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | tail -60
````
<details><summary>result, 3698 chars</summary>

````
[96msrc/app/routes/app/__tests__/forms-discard.test.tsx[0m:[93m76[0m:[93m27[0m - [91merror[0m[90m TS2741: [0mProperty 'isOffered' is missing in type '{ discussionId: string; }' but required in type 'CreateCommentProps'.

[7m76[0m     render: () => render(<CreateComment discussionId="some" />),
[7m  [0m [91m                          ~~~~~~~~~~~~~[0m

  [96msrc/features/comments/components/create-comment.tsx[0m:[93m14[0m:[93m3[0m
    [7m14[0m   isOffered: boolean;
    [7m  [0m [96m  ~~~~~~~~~[0m
    'isOffered' is declared here.


Found 1 error in src/app/routes/app/__tests__/forms-discard.test.tsx[90m:76[0m


/work/bulletproof-react/apps/react-vite/src/features/comments/components/comments-list.tsx
  20:31  error  Replace `⏎··discussionId,⏎··isClosed,⏎` with `·discussionId,·isClosed·`  prettier/prettier

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

        [36m>[39m
          [0mDiscussions[0m
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"flex flex-wrap items-end justify-between gap-4"[39m
        [36m>[39m
          [36m<div[39m
            [33mclass[39m=[32m"flex flex-wrap items-end gap-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[39m
                [33mfor[39m=[32m"discussions-search"[39m
              [36m>[39m
                [0mSearch discussions[0m
              [36m</label>[39m
              [36m<input[39m
                [33mclass[39m=[32m"h-9 rounded-md border border-input bg-white px-3 py-1 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"[39m
                [33mid[39m=[32m"discussions-search"[39m
                [33mtype[39m=[32m"search"[39m
                [33mvalue[39m=[32m""[39m
              [36m/>[39m
            [36m</div>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none p
... [1198 more characters]
````
</details>

**14. Bash** 
````
sed -i 's/^  isOffered: boolean;$/  isOffered?: boolean;/' src/features/comments/components/create-comment.tsx src/features/discussions/components/update-discussion.tsx; npx prettier --write src/features >/dev/null; git status --short; yarn -s vitest run 2>&1 | grep -E "✗|×|FAIL|Error:|Unable|Tests  |❯ src" | head -30; sed -n 30,75p src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 4154 chars</summary>

````
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/api/create-comment.ts
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/discussions/api/update-discussion.ts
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
 M ../../specgraph/nodes/behaviors/DRAFT-UI.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? ../../specgraph/nodes/api_contracts/API-DISC-CLOSE.json
?? ../../specgraph/nodes/behaviors/CLOSE-API.json
?? ../../specgraph/nodes/behaviors/CLOSE-UI.json
?? ../../specgraph/nodes/behaviors/DISC-COMMENT-COUNT.json
?? ../../specgraph/nodes/behaviors/FORMER-MEMBER.json
?? ../../specgraph/nodes/domains/DOM-DISC-CLOSE.json
?? ../../specgraph/nodes/features/CLOSE.json
?? ../../specgraph/nodes/features/PEOPLE.json
?? ../../specgraph/nodes/policies/POL-CLOSED.json
?? ../../specgraph/nodes/policies/POL-CONFIRM.json
?? ../../specgraph/nodes/policies/POL-COUNT.json
?? ../../specgraph/nodes/policies/POL-FORMER.json
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (2 tests | 1 failed) 5915ms
   × saves a draft, shows it as one and publishes it, without messages 5012ms
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 6338ms
   × should create, render and delete discussions 6336ms
     → Unable to find role="row" and name "Re-contextualized grid-enabled portal December 25, 2026 7:34 AM View Pin Delete Discussion"
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > saves a draft, shows it as one and publishes it, without
... [1654 more characters]
````
</details>

Two expected failures: the row's accessible name now includes the comment count, and Publish now asks first. I'll update those two tests and write the new ones.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && sed -n 1,30p testing/mocks/handlers/__tests__/discussions-draft.test.ts; sed -n 20,52p app/routes/app/discussions/__tests__/discussions-draft.test.tsx; sed -n 75,130p app/routes/app/discussions/__tests__/discussions-draft.test.tsx
````
<details><summary>result, 3384 chars</summary>

````
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const notFound = { status: 404, body: { message: 'Discussion not found' } };

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,

test('saves a draft, shows it as one and publishes it, without messages', async () => {
  const user = await createUser({ role: 'ADMIN' });
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    routes: [
      {
        path: '/app/discussions/:discussionId',
        element: <DiscussionRoute />,
      },
    ],
  });

  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog');
  await userEvent.type(within(drawer).getByLabelText('Title'), 'Delicate');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'Matter');
  await userEvent.click(
    within(drawer).getByRole('button', { name: 'Save as draft' }),
  );

  await waitFor(() => expect(drawer).not.toBeInTheDocument(), slow);
  const row = await screen.findByRole('row', { name: /delicate/i }, slow);
  expect(within(row).getByText('Draft')).toBeInTheDocument();
  expect(
    within(row).queryByRole('button', { name: 'Pin' }),
  ).not.toBeInTheDocument();
  expect(screen.queryByText('Discussion Created')).not.toBeInTheDocument();

});

test('the next person in the same tab does not see the drafts loaded before', async () => {
  const author = await createUser({ role: 'ADMIN' });
  const next = await createUser({ role: 'ADMIN', teamId: author.teamId });
  await createDiscussion({
    title: 'Secret plan',
    teamId: author.teamId,
    authorId: author.id,
    draft: true,
  });

  const Sessi
... [884 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/t.py <<'EOF'
def sub(f, old, new):
    s=open(f).read(); assert s.count(old)==1,(f,old); open(f,'w').write(s.replace(old,new))
f='app/routes/app/discussions/__tests__/discussions.test.tsx'
sub(f,"name: `${newDiscussion.title} ${formatDate","name: `${newDiscussion.title} 0 comments ${formatDate")
f='app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
sub(f,"""  await userEvent.click(publish);
  await screen.findByRole""","""  // publishing cannot be undone: it asks first, and Cancel leaves the draft
  await userEvent.click(publish);
  const asking = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(asking).getByRole('button', { name: 'Cancel' }),
  );
  await waitFor(() => expect(asking).not.toBeInTheDocument(), slow);
  expect(db.discussion.getAll()[0].draft).toBe(true);

  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
  expect(db.discussion.getAll()[0].draft).toBe(true);
  await userEvent.click(
    within(await screen.findByRole('dialog')).getByRole('button', {
      name: 'Publish',
    }),
  );
  await screen.findByRole""")
s=open(f).read()
i=s.index("test('saves a draft"); j=s.index("\ntest('the next person")
block=s[i:j].rstrip()
assert block.endswith('});')
block=block[:-3]+"}, 20_000);\n"
block=block.replace("test('saves a draft, shows it as one and publishes it, without messages', async","test('saves a draft, shows it as one and publishes it, without messages', async",1)
s=s[:i]+block+s[j:]
s=s.replace("} from '@/testing/test-utils';","} from '@/testing/test-utils';",1)
import re
s=s.replace("from '@/testing/test-utils';","from '@/testing/test-utils';",1)
s="\n".join(s.split("\n"))
s=s.replace("import {\n","import { db } from '@/testing/mocks/db';\nimport {\n",1) if "mocks/db'" not in s else s
open(f,'w').write(s)

open('utils/__tests__/format.test.ts' if __import__('os').makedirs('utils/__tests__',exist_ok=True) is None else '', 'w').write("""import { formatCount } from '../format';

test('numbers of things are exact up to 99 and 99+ above', () => {
  expect([0, 1, 99, 100, 1234].map(formatCount)).toEqual([
    '0',
    '1',
    '99',
    '99+',
    '99+',
  ]);
});
""")

open('testing/mocks/handlers/__tests__/request.ts','w').write("""import { env } from '@/config/env';

export const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};
""")

open('testing/mocks/handlers/__tests__/discussions-close.test.ts','w').write("""import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { request } from './request';

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });
const comments = () => db.comment.getAll().map((c) => c.body);

const cl
... [18085 more characters]
````
<details><summary>result, 5069 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts  (8 tests | 3 failed) 6277ms
   × refuses every change to what a closed discussion holds 1030ms
   × after reopening it can be edited and commented again 828ms
   × signed out people are refused 208ms
 ❯ src/app/routes/app/discussions/__tests__/discussion-close.test.tsx  (7 tests | 2 failed) 7654ms
   × Create Comment on a discussion closed meanwhile keeps the text and stops offering 1295ms
   × Update Discussion on a discussion closed meanwhile keeps the text and stops offering 1236ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx  (2 tests | 1 failed) 2743ms
   × each row shows its own number of comments, at most 99+ 597ms
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > refuses every change to what a closed discussion holds
AssertionError: expected [ 'yes', 'yes' ] to deeply equal [ 'yes' ]
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts:87:22
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > after reopening it can be edited and commented again
AssertionError: expected [ 'yes', 'yes', 'yes', 'more' ] to deeply equal [ 'more' ]
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts:111:22
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > signed out people are refused
AssertionError: expected 404 to be 401 // Object.is equality
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts:142:72
 FAIL  src/app/routes/app/discussions/__tests__/discussion-close.test.tsx > Create Comment on a discussion closed meanwhile keeps the text and stops offering
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 ❯ src/app/routes/app/discussions/__tests__/discussion-close.test.tsx:132:22
 FAIL  src/app/routes/app/discussions/__tests__/discussion-close.test.tsx > Update Discussion on a discussion closed meanwhile keeps the text and stops offering
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 ❯ src/app/routes/app/discussions/__tests__/discussion-close.test.tsx:132:22
 FAIL  src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx > each row shows its own number of comments, at most 99+
TestingLibraryElementError: Found multiple elements with the role "row" and name `/one/`
 ❯ src/app/routes/app/discussion
... [2569 more characters]
````
</details>

**17. Bash** 
````
git checkout -q src/index.css && python3 - <<'EOF'
def sub(f, old, new):
    s=open(f).read(); assert s.count(old)==1,(f,old); open(f,'w').write(s.replace(old,new))
f='src/testing/mocks/handlers/__tests__/discussions-close.test.ts'
sub(f,"const comments = () => db.comment.getAll().map((c) => c.body);","""const comments = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((c) => c.body);""")
sub(f,"expect(comments()).toEqual(['yes']);","expect(comments(id)).toEqual(['yes']);")
sub(f,"expect(comments()).toEqual(['more']);","expect(comments(id)).toEqual(['more']);")
sub(f,"import { db } from","import Cookies from 'js-cookie';\n\nimport { db } from")
sub(f,"} from '@/testing/test-utils';","} from '@/testing/test-utils';\n\nimport { AUTH_COOKIE } from '../../utils';")
s=open(f).read()
s=s.replace("import { AUTH_COOKIE } from '../../utils';\n\nimport { request }","import { AUTH_COOKIE } from '../../utils';\n\nimport { request }")
open(f,'w').write(s)
sub(f,"  const { id } = await createDiscussion({ teamId: 'team' });","  const { id } = await createDiscussion({ teamId: 'team' });\n  Cookies.remove(AUTH_COOKIE);")
f='src/app/routes/app/discussions/__tests__/discussion-close.test.tsx'
s=open(f).read()
a=s.index("    await userEvent.click(\n      within(drawer).getByRole('button', { name: 'Close' }"); b=s.index("    await userEvent.click(\n      await screen.findByRole('button', { name: 'Discard' })")
s=s[:a]+"    await userEvent.keyboard('{Escape}');\n"+s[b:]
open(f,'w').write(s)
f='src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx'
sub(f,"new RegExp(title)","new RegExp(`^${title} `)")
EOF
npx eslint --fix src --ext ts,tsx >/dev/null; npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Error:|Unable|Tests  |❯ src|Expected|Received" | head -40; git status --short | grep css
````
<details><summary>result, 29 chars</summary>

````
      Tests  110 passed (110)
````
</details>

All 110 tests, type check and lint pass. Next I'll break each stated property on purpose and confirm that a test catches it.


**18. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
T='src/testing/mocks/handlers/__tests__/'; A='src/app/routes/app/discussions/__tests__/'
H='src/testing/mocks/handlers/'; F='src/features/'
close=[T+'discussions-close.test.ts']; ui=[A+'discussion-close.test.tsx']; former=[T+'former-member.test.ts',A+'former-member.test.tsx']
cnt=[A+'discussions-comment-count.test.tsx','src/utils/__tests__/format.test.ts']
M=[
 (H+'discussions.ts',"if (discussion.closed) {","if (false) {",close),
 (H+'comments.ts',"if (discussion.closed) {","if (false) {",close),
 (H+'comments.ts',"if (discussion?.closed) {","if (false) {",close),
 (H+'discussions.ts',"if (closed && discussion.draft)","if (false)",close),
 (H+'discussions.ts',"""const setClosed = async (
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
    if (user?.role !== 'ADMIN') {""","""const setClosed = async (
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
    if (false) {""",close),
 (H+'discussions.ts',"...(body !== undefined && { body }),","...(body !== undefined && { body }),\n  ...(arguments as any),",[]),
 ('src/testing/mocks/utils.ts',"where: { id: { equals: userId }, teamId: { equals: teamId } },","where: { id: { equals: userId } },",former),
 ('src/testing/mocks/utils.ts',"({ firstName: 'Former', lastName: 'member' })","({ firstName: 'Former', lastName: 'member', id: 'x' })",former),
 ('src/testing/mocks/utils.ts',"where: { discussionId: { equals: discussion.id } },","",close+cnt),
 (H+'users.ts',"result && formerMember()","result",former),
 (F+'users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['discussions'] });","",former),
 (F+'users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['comments'] });","",former),
 (F+'discussions/components/discussion-view.tsx',"isOffered={!discussion.closed}","isOffered",ui),
 (F+'comments/components/comments.tsx',"isOffered={!isClosed}","isOffered",ui),
 (F+'comments/components/comments-list.tsx',"!isClosed &&","",ui),
 (F+'discussions/components/close-discussion.tsx',"[ROLES.ADMIN]","[ROLES.ADMIN, ROLES.USER]",ui),
 ('src/components/ui/form/form-drawer.tsx',"!isOffered && !isOpen","!isOffered",ui),
 (F+'discussions/api/update-discussion.ts',"""      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onError""","""      onError""",ui),
 (F+'comments/api/create-comment.ts',"""      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onError""","""      onError""",ui),
 (F+'comments/api/delete-comment.ts',"""      queryClient.invalidateQueries({ queryKey: ['di
... [1226 more characters]
````
<details><summary>result, 1562 chars</summary>

````
caught  discussions.ts 'if (discussion.closed) {'
caught  comments.ts 'if (discussion.closed) {'
caught  comments.ts 'if (discussion?.closed) {'
caught  discussions.ts 'if (closed && discussion.draft)'
caught  discussions.ts "}, { status: 401 });\n    }\n    if (user?.role !== 'ADMIN') {"
caught  utils.ts 'ere: { id: { equals: userId }, teamId: { equals: teamId } },'
caught  utils.ts "({ firstName: 'Former', lastName: 'member' })"
caught  utils.ts 'where: { discussionId: { equals: discussion.id } },'
caught  users.ts 'result && formerMember()'
caught  delete-user.ts "queryClient.removeQueries({ queryKey: ['discussions'] });"
caught  delete-user.ts "queryClient.removeQueries({ queryKey: ['comments'] });"
caught  discussion-view.tsx 'isOffered={!discussion.closed}'
caught  comments.tsx 'isOffered={!isClosed}'
caught  comments-list.tsx '!isClosed &&'
caught  close-discussion.tsx '[ROLES.ADMIN]'
caught  form-drawer.tsx '!isOffered && !isOpen'
caught  update-discussion.ts 'tDiscussionsQueryOptions().queryKey,\n      });\n      onError'
caught  create-comment.ts "alidateQueries({ queryKey: ['discussions'] });\n      onError"
caught  delete-comment.ts "alidateQueries({ queryKey: ['discussions'] });\n      onError"
caught  create-comment.ts "idateQueries({ queryKey: ['discussions'] });\n      onSuccess"
caught  delete-comment.ts "idateQueries({ queryKey: ['discussions'] });\n      onSuccess"
caught  format.ts 'count > 99'
caught  discussions-list.tsx '{closed && ('
caught  publish-discussion.tsx 'triggerButton={\n          <Button size="sm"'
49
````
</details>

Every deliberate break was caught. Now the end-to-end tests in a real browser.


**19. Bash** 
````
rm -f /tmp/mut.py /tmp/code.py /tmp/t.py /tmp/g.sh; cat playwright.config.ts e2e/tests/auth.setup.ts; ls -a . | grep -E "env|mocked"; ls node_modules/@playwright/test/package.json; which playwright; node -e "console.log(require('./node_modules/@playwright/test/package.json').version)"
````
<details><summary>result, 3403 chars</summary>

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
  await page.g
... [903 more characters]
````
</details>

**20. Bash** 
````
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 300 yarn -s playwright test --reporter=line 2>&1 | tail -40; git status --short --ignored . | grep -v node_modules | grep -E '!!|report|results'
````
<details><summary>result, 1168 chars</summary>

````
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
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
  3 did not run
!! .env
!! e2e/.auth/
!! test-results/
````
</details>

The project's Playwright expects a different browser build than the one installed. I'll point it at the installed Chromium with a temporary config, and add a browser test for close and publish.


**21. Bash** 
````
cat > e2e/tests/close.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('publishing asks first; a closed discussion offers no changes', async ({
  page,
}) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Agreed');
  await page.getByLabel('Body').fill('body');
  await page.getByRole('button', { name: 'Save as draft' }).click();
  await page
    .getByRole('row', { name: /Agreed/ })
    .getByRole('link', { name: 'View' })
    .click();

  await page.getByRole('button', { name: 'Publish' }).click();
  const dialog = page.getByRole('dialog', { name: 'Publish Discussion' });
  await dialog.getByRole('button', { name: 'Cancel' }).click();
  await expect(dialog).toBeHidden();
  await page.getByRole('button', { name: 'Publish' }).click();
  await dialog.getByRole('button', { name: 'Publish' }).click();

  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(
    page.getByRole('button', { name: 'Reopen discussion' }),
  ).toBeVisible();
  await expect(
    page.getByRole('button', { name: 'Update Discussion' }),
  ).toBeHidden();
  await expect(
    page.getByRole('button', { name: 'Create Comment' }),
  ).toBeHidden();

  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(
    page.getByRole('row', { name: /Agreed\s*Closed\s*0 comments/ }),
  ).toBeVisible();
});
EOF
cat > pw-tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig(base, {
  use: { launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
});
EOF
timeout 300 yarn -s playwright test -c pw-tmp.config.ts --reporter=line 2>&1 | tail -30
````
<details><summary>result, 988 chars</summary>

````
Running 5 tests using 2 workers

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: page.goto: Protocol error (Page.navigate): Cannot navigate to invalid URL
    Call log:
    [2m  - navigating to "/", waiting until "load"[22m


       7 |   const user = createUser();
       8 |
    >  9 |   await page.goto('/');
         |              ^
      10 |   await page.getByRole('button', { name: 'Get started' }).click();
      11 |   await page.waitForURL('/auth/login');
      12 |   await page.getByRole('link', { name: 'Register' }).click();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/auth.setup.ts:9:14

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  4 did not run
````
</details>

**22. Bash** 
````
sed -i "s#use: { launchOptions#use: { baseURL: 'http://localhost:3000', launchOptions#" pw-tmp.config.ts && timeout 300 yarn -s playwright test -c pw-tmp.config.ts --reporter=line 2>&1 | tail -30
````
<details><summary>result, 730 chars</summary>

````
Running 5 tests using 2 workers

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [chromium] › e2e/tests/drafts.spec.ts:4:1 › Enter in the title saves a draft instead of publishing
[1A[2K[3/5] [chromium] › e2e/tests/close.spec.ts:3:1 › publishing asks first; a closed discussion offers no changes
[1A[2K[4/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[5/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  5 passed (32.7s)
````
</details>

All 5 browser tests pass. Now I'll clean up, finish the graph, and check the code against the rules once more.


**23. Bash** 
````
cd /work/bulletproof-react && rm -rf apps/react-vite/pw-tmp.config.ts apps/react-vite/test-results apps/react-vite/e2e/.auth apps/react-vite/playwright-report
ursus edit CLOSE-UI --verification 'cd apps/react-vite && yarn playwright test close.spec.ts' --assert 'in a browser: publishing asks first, and a closed discussion offers no changes and says Closed in the list'
ursus edit DRAFT-UI --verification 'cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx' 2>&1 | tail -3
ursus show DRAFT-UI --checks
ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD; ursus context --since HEAD --checks | head -80; git status --short
````
<details><summary>result, 7915 chars</summary>

````
edited
no change
# DRAFT-UI [behavior]: Save as draft, see Draft, publish

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  - Save as draft creates a draft and closes the form
  - row says Draft and has no Pin button
  - page has Publish and no Create Comment
  - after Publish the button and Draft are gone and comments are offered
cd apps/react-vite && yarn playwright test drafts.spec.ts
  - Enter in the title saves a draft
ok: 0 error(s), 0 warning(s)
fmt=0
Changed: DRAFT-UI, CLOSE, PEOPLE, POL-CLOSED, POL-CONFIRM, POL-COUNT, POL-FORMER, DOM-DISC-CLOSE, API-DISC-CLOSE, CLOSE-API, CLOSE-UI, DISC-COMMENT-COUNT, FORMER-MEMBER
Changed, but not in what they say: DISC, POL-DISC-CODE, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED	Nothing in a closed discussion changes	binds 19 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 19 nodes
POL-COUNT	Numbers of things stop at 99+	binds 19 nodes
POL-FORMER	People who left are Former member	binds 19 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # DRAFT-UI, POL-CONFIRM, POL-DRAFT-PRIVATE, POL-NO-SUCCESS
  - Save as draft creates a draft and closes the form
  - row says Draft and has no Pin button
  - page has Publish and no Create Comment
  - after Publish the button and Draft are gone and comments are offered
  - Publish opens a dialog with Cancel and Publish; Cancel leaves the draft, only the dialog's Publish publishes
cd apps/react-vite && yarn playwright test drafts.spec.ts  # DRAFT-UI
  - Enter in the title saves a draft
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussion-close.test.tsx  # POL-CLOSED
  - edit, new comment and comment deletion of a closed discussion get 409 Discussion is closed, for admins and for the comment's author, and change nothing
  - deleting, pinning and unpinning a closed discussion still work
  - the page of a closed discussion offers no Update Discussion, Create Comment or Delete Comment
cd apps/react-
... [5415 more characters]
````
</details>

**24. Bash** 
````
ursus edit CLOSE-UI --constraint "Every comment shows its date and author to everyone who sees it, also where they cannot delete it." && ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log

(Entries were written down together near the end, not at the moment each happened.)

- **minor, repo:** `yarn playwright test` could not launch: the project's Playwright wants `chromium_headless_shell-1217`, which is not installed. Wanted: run e2e as is. Did: temporary config with `executablePath: /opt/pw-browsers/chromium`, removed afterwards.
- **minor, repo:** next, `page.goto('/')` failed with "invalid URL" because `baseURL` is commented out in `playwright.config.ts`. Did: set it in the same temporary config; left the repo config alone.
- **minor, repo:** `prettier --write src` also reformatted `src/index.css`, which lint does not cover. Did: reverted it.
- **minor, repo:** an existing comment list wrapped date and author in the "may delete" check, so members saw neither on others' comments. A closed discussion would have lost them for everyone. Did: moved the check to the delete button only; recorded in CLOSE-UI.
- **minor, own slip:** I wrote throwaway helper scripts to `/tmp`, outside the working directory; removed them.
- **guess:** "can't be taken back" = publish (new dialog) and the three deletes (had one). Submit of Create Discussion also publishes at once but can be deleted, so it does not ask (POL-CONFIRM). Most likely point to be overruled.
- **guess:** drafts cannot be closed (400) (DOM-DISC-CLOSE).
- **not fixed, noticed:** the mocked API lets an admin delete comments of another team, lets any signed-in user read any discussion's comments by id, and lets POST /comments override `authorId`. Older than this task.
EOF
git add -A apps specgraph && git commit -q -F - <<'EOF'
feat(react-vite): close discussions, confirm publishing, comment counts, former members

- Admins close and reopen a discussion; a closed one refuses every change
  to it with 409 and the app offers none. The list says "Closed".
- Publishing asks first.
- The list shows the number of comments, "99+" above 99.
- People no longer in the team are named "Former member".
- Comment date and author are shown to everyone, not only to those who
  may delete the comment.

Open decisions:
- Submit of Create Discussion does not ask; alternative: confirm it as publishing (POL-CONFIRM)
- Closing, pinning and editing do not ask, being reversible; alternative: confirm editing too (POL-CONFIRM)
- A draft cannot be closed (400); alternative: allow it (DOM-DISC-CLOSE)
- Closing or reopening twice succeeds and changes nothing; alternative: refuse (API-DISC-CLOSE)
- A refused change to a closed discussion keeps an open form and its text; alternative: close it (CLOSE-UI)
- A discussion without comments says "0 comments"; alternative: nothing (DISC-COMMENT-COUNT)
- API answers carry `author` and no `authorId`; alternative: drop it only for former members (POL-FORMER)
- DELETE /users
... [384 more characters]
````
<details><summary>result, 278 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule

 Test Files  31 passed (31)
      Tests  110 passed (110)
   Start at  07:42:41
   Duration  41.13s (transform 1.08s, setup 10.03s, collect 11.33s, tests 88.33s, environment 7.38s, prepare 1.41s)
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, and committed as one commit with the spec graph updated to match.

**What you get**
- **Closing:** admins have "Close discussion" and "Reopen discussion" on the page, and the list row says "Closed". While closed, the API answers edits, new comments and comment deletions with 409 `Discussion is closed`, and the app doesn't offer them. Deleting and pinning still work. If someone else closes it while you're typing, your text stays in the form.
- **Asking first:** "Publish" now opens a dialog with "Cancel" and "Publish". The three delete actions already asked.
- **Comment counts:** each row shows the count, "99+ comments" above 99. The 99+ rule is in the spec for all counts from now on.
- **People who left:** the app and API call them "Former member", with nothing else about them. That includes the API's answer to removing them.

**Decisions for you to check**
- **Create Discussion:** its "Submit" publishes at once but doesn't ask, because the discussion can still be deleted. This is the one you're most likely to want changed.
- **Other actions that don't ask:** closing, pinning and editing can be redone or reversed.
- **Drafts:** they can't be closed.
- **No comments:** the row says "0 comments".
- **API answers:** they now carry `author` and no longer `authorId`.
- **Comment headers:** everyone now sees each comment's date and author. Before, members saw them only on their own comments, so closing would have hidden them from everyone.

**Checks**
- **Tests:** all 110 pass, as do the type check and lint.
- **Breaking the code on purpose:** I broke 24 things one at a time, and a test failed for each.
- **Browser tests:** all 5 pass, including a new one for publishing and closing. They needed a temporary config, since the repo's Playwright wants a browser build that isn't installed and its config has no `baseURL`.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean.

**Problems I found but didn't fix (they were there before)**
The mocked API has three permission gaps. If the real backend is modelled on it, they're worth fixing:
- An admin can delete another team's comments.
- Any signed-in user can read any discussion's comments if they know its id.
- A new comment can claim another person as its author.

The work log is in `/work/handoff/worklog.md`. I wrote its entries near the end rather than as things happened. I also briefly put throwaway scripts in `/tmp`, outside the project directory, and removed them.
