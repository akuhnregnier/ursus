# 2 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15244 chars</summary>

````
On branch main
nothing to commit, working tree clean
ffff0f3 Add team activity, muting discussions and relative times
7522429 Add closed discussions, comment counts, Former member and publish confirmation
4b10245 Add discussion drafts and ask before discarding typed text
e471245 Initial commit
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but no
... [12744 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cd apps/react-vite; cat package.json; git ls-files . | grep -v '^public' 
````
<details><summary>result, 27472 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACT [feature]: Activity
    ACT-API [behavior]: The mocked API records and serves the activity
    ACT-UI [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    DOM-ACT [domain]: Activity entry
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and protects discussions
    CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
    POL-CLOSED [policy]: A closed discussion does not change
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COUNT [behavior]: The list shows the number of comments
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
    API-DRAFT [api_contract]: Draft fields, publish endpoint and refusals
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API saves, publishes and hides drafts
    DRAFT-UI [behavior]: Save as draft, see Draft in the list, publish from the page
    POL-DRAFT-PRIVATE [policy]: Only its author may learn that a draft exists
  FORMS [feature]: Forms keep what was typed
    FORMS-GUARD [behavior]: A drawer form is not closed over unsent changes without asking
    POL-DISCARD [policy]: Closing a changed form asks first
  MUTE [feature]: Muting discussions
    API-MUTE [api_contract]: Mute and unmute endpoints
    MUTE-API [behavior]: The mocked API keeps each person's m
... [24972 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ursus context API-ACT DOM-ACT ACT-API ACT-UI CLOSE-API CLOSE-UI API-CLOSE DISC-COUNT API-DRAFT DOM-DRAFT DRAFT-API DRAFT-UI MUTE-API FORMS-GUARD
````
<details><summary>result, 21455 chars</summary>

````
# API-ACT [api_contract]: GET /activity

GET {API_URL}/activity?page=1 answers 200 with { data: { id, type, actorName, discussionId, discussionTitle, createdAt }[], meta: { page, total, totalPages } } for the caller, as in DOM-ACT, 20 per page. actorName is first and last name joined by a space, 'Former member' for someone not in the team; nothing else about the actor is in the answer. page is a positive integer, anything else means 1; a page past the end has empty data and the true totals. 401 when not signed in.

Rules: the shared ones
In: ACT
Depends on: DOM-ACT

# DOM-ACT [domain]: Activity entry

An entry says who did what in which discussion and when. Types: discussion_created (creating a published discussion, or publishing a draft), discussion_edited (title or body changed), comment_added, comment_deleted (by whoever deleted it), discussion_closed, discussion_reopened, discussion_pinned, discussion_unpinned. A person sees the entries of the discussions of their team that they can see and have not muted (POL-MUTE-QUIET), their own actions included, newest first; entries of the same instant, the later one first. An entry shows the discussion's current title and the actor's current name (POL-FORMER-MEMBER). The entries of a deleted discussion are gone. Decided for the owner: pinning and unpinning are things done to a discussion and are listed too.

Rules: the shared ones
In: ACT

# ACT-API [behavior]: The mocked API records and serves the activity

The mocked API records an entry for every action of DOM-ACT, keeps it with the stored data, removes the entries of a deleted discussion, and answers GET /activity.

Rules: the shared ones
In: ACT
Implements: API-ACT
Depends on: DOM-ACT

# ACT-UI [behavior]: The Activity page

The navigation has 'Activity' for everyone, leading to /app/activity. It lists the entries newest first, each reading like 'Ann Lee commented on Summer party' with the title linking to the discussion, and the time. The verbs are: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned. Pages of 20 are in the address as ?page=; a page past the end goes to the last one. Without entries it says 'No activity yet'. It is loaded anew every time it is opened, so that it shows what others did meanwhile.

Rules: the shared ones
In: ACT
Depends on: ACT-API

# CLOSE-API [behavior]: The mocked API closes, reopens and protects discussions

When a client calls the close endpoints, or tries to change a closed discussion
... [18955 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,discussions}.ts testing/mocks/{db,utils,activity,closed-discussion,discussion-visibility,people,mutes}.ts testing/mocks/handlers/index.ts testing/mocks/handlers/users.ts types/api.ts
````
<details><summary>result, 2216 chars</summary>

````
<persisted-output>
Output too large (31.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/0276e7dd-c6a8-4a55-b9da-47ca10003a08/tool-results/bnj7ywk0r.txt

Preview (first 2KB):
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { recordActivity } from '../activity';
import { closedRefusal } from '../closed-discussion';
import { db, persistDb } from '../db';
import { findVisibleDiscussion } from '../discussion-visibility';
import { hideFormerAuthor, presentAuthor } from '../people';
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

      // the team that the authors are, or are no longer, members of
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
          author: presentAuthor(authorId, teamId),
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/* features/discussions/components/discussions-list.tsx features/discussions/components/discussion-view.tsx features/discussions/api/{close-discussion,get-discussion,get-discussions}.ts features/activity/*/*
````
<details><summary>result, 24488 chars</summary>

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
    // the lists show the number of comments, and a refusal may mean that the
    // discussion was closed meanwhile. The key is the one of the discussions
    // feature, which this one may not import.
    // not returned: the form or dialog must not stay open until this has loaded
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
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
      onSuccess?.(...
... [21988 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/{activity,users,root}.tsx app/routes/app/discussions/discussion.tsx config/paths.ts components/layouts/dashboard-layout.tsx lib/{authorization,auth,react-query,api-client}.ts* components/ui/form/{form-drawer,form,unsaved-changes,leave-guard}.ts* components/ui/table/table.tsx; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts
````
<details><summary>result, 2220 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/0276e7dd-c6a8-4a55-b9da-47ca10003a08/tool-results/bpnadaew6.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/0276e7dd-c6a8-4a55-b9da-47ca10003a08/tool-results/bnj7ywk0r.txt"
}
````
<details><summary>result, 37183 chars</summary>

````
1	import { HttpResponse, http } from 'msw';
2	
3	import { env } from '@/config/env';
4	
5	import { recordActivity } from '../activity';
6	import { closedRefusal } from '../closed-discussion';
7	import { db, persistDb } from '../db';
8	import { findVisibleDiscussion } from '../discussion-visibility';
9	import { hideFormerAuthor, presentAuthor } from '../people';
10	import { networkDelay, requireAuth } from '../utils';
11	
12	type CreateCommentBody = {
13	  body: string;
14	  discussionId: string;
15	};
16	
17	export const commentsHandlers = [
18	  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
19	    await networkDelay();
20	
21	    try {
22	      const { user, error } = requireAuth(cookies);
23	      if (error) {
24	        return HttpResponse.json({ message: error }, { status: 401 });
25	      }
26	      const url = new URL(request.url);
27	      const discussionId = url.searchParams.get('discussionId') || '';
28	      const page = Number(url.searchParams.get('page') || 1);
29	
30	      const total = db.comment.count({
31	        where: {
32	          discussionId: {
33	            equals: discussionId,
34	          },
35	        },
36	      });
37	
38	      const totalPages = Math.ceil(total / 10);
39	
40	      // the team that the authors are, or are no longer, members of
41	      const teamId =
42	        db.discussion.findFirst({ where: { id: { equals: discussionId } } })
43	          ?.teamId ?? user!.teamId;
44	
45	      const comments = db.comment
46	        .findMany({
47	          where: {
48	            discussionId: {
49	              equals: discussionId,
50	            },
51	          },
52	          take: 10,
53	          skip: 10 * (page - 1),
54	        })
55	        .map(({ authorId, ...comment }) => ({
56	          ...comment,
57	          author: presentAuthor(authorId, teamId),
58	        }));
59	      return HttpResponse.json({
60	        data: comments,
61	        meta: {
62	          page,
63	          total,
64	          totalPages,
65	        },
66	      });
67	    } catch (error: any) {
68	      return HttpResponse.json(
69	        { message: error?.message || 'Server Error' },
70	        { status: 500 },
71	      );
72	    }
73	  }),
74	
75	  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
76	    await networkDelay();
77	
78	    try {
79	      const { user, error } = requireAuth(cookies);
80	      if (error) {
81	        return HttpResponse.json({ message: error }, { status: 401 });

... [34683 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/0276e7dd-c6a8-4a55-b9da-47ca10003a08/tool-results/bpnadaew6.txt",
 "allow_large": true
}
````
<details><summary>result, 49590 chars</summary>

````
1	import { QueryClient, useQueryClient } from '@tanstack/react-query';
2	import { useMemo } from 'react';
3	import { createBrowserRouter } from 'react-router';
4	import { RouterProvider } from 'react-router/dom';
5	
6	import { paths } from '@/config/paths';
7	import { ProtectedRoute } from '@/lib/auth';
8	
9	import {
10	  default as AppRoot,
11	  ErrorBoundary as AppRootErrorBoundary,
12	} from './routes/app/root';
13	
14	const convert = (queryClient: QueryClient) => (m: any) => {
15	  const { clientLoader, clientAction, default: Component, ...rest } = m;
16	  return {
17	    ...rest,
18	    loader: clientLoader?.(queryClient),
19	    action: clientAction?.(queryClient),
20	    Component,
21	  };
22	};
23	
24	export const createAppRouter = (queryClient: QueryClient) =>
25	  createBrowserRouter([
26	    {
27	      path: paths.home.path,
28	      lazy: () => import('./routes/landing').then(convert(queryClient)),
29	    },
30	    {
31	      path: paths.auth.register.path,
32	      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
33	    },
34	    {
35	      path: paths.auth.login.path,
36	      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
37	    },
38	    {
39	      path: paths.app.root.path,
40	      element: (
41	        <ProtectedRoute>
42	          <AppRoot />
43	        </ProtectedRoute>
44	      ),
45	      ErrorBoundary: AppRootErrorBoundary,
46	      children: [
47	        {
48	          path: paths.app.discussions.path,
49	          lazy: () =>
50	            import('./routes/app/discussions/discussions').then(
51	              convert(queryClient),
52	            ),
53	        },
54	        {
55	          path: paths.app.discussion.path,
56	          lazy: () =>
57	            import('./routes/app/discussions/discussion').then(
58	              convert(queryClient),
59	            ),
60	        },
61	        {
62	          path: paths.app.activity.path,
63	          lazy: () =>
64	            import('./routes/app/activity').then(convert(queryClient)),
65	        },
66	        {
67	          path: paths.app.users.path,
68	          lazy: () => import('./routes/app/users').then(convert(queryClient)),
69	        },
70	        {
71	          path: paths.app.profile.path,
72	          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
73	        },
74	        {
75	          path: paths.app.dashboard.path,
76	          lazy: () =>
77	            import('./routes/app/dashboard').then(conve
... [47090 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/mute.test.ts; sed -n 1,120p app/routes/app/discussions/__tests__/discussions-mute.test.tsx; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx testing/mocks/handlers/activity.ts features/users/api/delete-user.ts; ursus show ACT-API --checks; ursus show POL-CONFIRM --checks; cat /opt/ursus/docs/minimalism.md | head -60
````
<details><summary>result, 19216 chars</summary>

````
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import { createUser, loginAsUser } from '@/testing/test-utils';

beforeEach(() => {
  db.discussion.deleteMany({ where: {} });
  db.activity.deleteMany({ where: {} });
  db.mute.deleteMany({ where: {} });
});

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    credentials: 'include',
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const titles = async () => {
  const { data, meta } = (await call('GET', '/activity')).body;
  expect(meta.total).toBe(data.length);
  return data.map((entry: any) => entry.discussionTitle);
};

const mutedInList = async () =>
  Object.fromEntries(
    (await call('GET', '/discussions')).body.data.map((d: any) => [
      d.title,
      d.muted,
    ]),
  );

const setup = async () => {
  const admin = await createUser();
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  await loginAsUser(admin);
  const create = async (title: string) =>
    (await call('POST', '/discussions', { title, body: 'b' })).body.id;
  return {
    admin,
    member,
    id: await create('Loud'),
    other: await create('Other'),
  };
};

test('a muted discussion leaves only the own activity', async () => {
  const { admin, member, id } = await setup();
  await loginAsUser(member);
  expect((await call('PUT', `/discussions/${id}/mute`)).body.muted).toBe(true);
  expect((await call('PUT', `/discussions/${id}/mute`)).status).toBe(200);
  expect(db.mute.count()).toBe(1);

  expect(await titles()).toEqual(['Other']);
  expect(await mutedInList()).toEqual({ Loud: true, Other: false });
  expect((await call('GET', `/discussions/${id}`)).body.data.muted).toBe(true);

  await loginAsUser(admin);
  expect(await titles()).toEqual(['Other', 'Loud']);
  expect(await mutedInList()).toEqual({ Loud: false, Other: false });

  await loginAsUser(member);
  const unmuted = await call('DELETE', `/discussions/${id}/mute`);
  expect(unmuted.body.muted).toBe(false);
  expect((await call('DELETE', `/discussions/${id}/mute`)).status).toBe(200);
  expect(await titles()).toEqual(['Other', 'Loud']);
});

test('every answer with a discussion carries muted', async () => {
  const { id }
... [16716 more characters]
````
</details>

Writing the two features into the spec graph first, including the places where they collide with existing rules (activity completeness, closed discussions, muting, asking first).


**10. Bash** 
````
cd /work/bulletproof-react; set -e
T=apps/react-vite
H="cd $T && yarn vitest run src/testing/mocks/handlers/__tests__"
U="cd $T && yarn vitest run src/app/routes/app"
ursus new feature ANSWER --parent APP --title "Answers" --text "Many discussions are questions: the comment that answers one is marked and read first."
ursus new feature REPORT --parent APP --title "Reports" --text "A person tells the admins, in confidence, about a comment that somebody else wrote."

ursus new domain DOM-ANSWER --parent ANSWER --title "The answer of a discussion" \
 --text "A discussion has at most one answer, one of its comments. The person who started the discussion and the admins of its team, nobody else, can mark a comment as the answer and unmark it; marking another one replaces it. A discussion is answered while it has an answer: deleting that comment leaves it unanswered." \
 --verification "$H/answers.test.ts" --assert "one answer at most, another one replaces it" --assert "only the starter (also when not an admin) and admins of the team" --assert "deleting the answer leaves the discussion unanswered"

ursus new api_contract API-ANSWER --parent ANSWER --title "Answer endpoints and fields" --link depends_on:DOM-ANSWER \
 --text "PUT {API_URL}/comments/:commentId/answer marks the comment and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment. Marking the answer and unmarking a comment that is not the answer change nothing. Refusals leave the data unchanged: 401 when not signed in; 404 'Comment not found' when there is no such comment in a discussion the caller can see; 403 for anybody but the starter of the discussion and admins; 409 'Discussion is closed' when it is closed. Every comment in every answer carries isAnswer: boolean, every discussion answered: boolean; no other request can set them. GET /comments lists the answer first, before it cuts into pages, then the others in their usual order." \
 --verification "$H/answers.test.ts" --assert "401, 404, 403, 409 and no change" --assert "isAnswer in comments, answered in every discussion answer" --assert "creating a comment cannot set isAnswer" --assert "the answer is first, also when it is beyond the first page" --assert "repeating changes nothing"

ursus new behavior ANSWER-API --parent ANSWER --title "The mocked API marks and unmarks answers" --link implements:API-ANSWER --link implements:DOM-ANSWER \
 --text "The mocked API keeps the mark with the stored comments and answers as API-ANSWER says." \
 --verification "$H/answers.test.ts" --assert "API-ANSWER as listed there"

ursus new behavior ANSWER-UI --parent ANSWER --title "Mark as answer at the comment; the list says Answered" --link depends_on:ANSWER-API \
 --text "For the starter of a discussion and for admins every comment has the button 'Mark as answer', the marked one 'Unmark answer' instead; others have neither, and nobody has them while the discussion is closed. The answer is the first comment on the page an
... [6894 more characters]
````
<details><summary>result, 2382 chars</summary>

````
created nodes/features/ANSWER.json
created nodes/features/REPORT.json
created nodes/domains/DOM-ANSWER.json
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/policies/POL-REPORT-PRIVATE.json
created nodes/domains/DOM-REPORT.json
created nodes/api_contracts/API-REPORT.json
created nodes/behaviors/REPORT-API.json
created nodes/behaviors/REPORT-UI.json
edited
edited
edited
edited
edited
edited
edited
# ACT-API [behavior]: The mocked API records and serves the activity

The mocked API records an entry for every action of DOM-ACT, keeps it with the stored data, removes the entries of a deleted discussion, and answers GET /activity.
--- checks:
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts src/testing/mocks/handlers/__tests__/answers.test.ts
  - newest first, 20 per page, with true totals
  - only the caller's team; no draft of anybody adds to data or totals
  - current title, and Former member without anything else about the person
  - deleting a discussion removes its entries and leaves the others
  - 401 when not signed in
  - marking and unmarking an answer add one entry each, refused and repeated requests none
--- links out:
depends_on	DOM-ACT	Activity entry
implements	API-ACT	GET /activity
--- linked from:
contains	ACT	Activity
depends_on	ACT-UI	The Activity page
Changed: POL-CLOSED, POL-CONFIRM, POL-ACT-COMPLETE, ACT-UI, POL-MUTE-QUIET, DOM-ACT, ANSWER, REPORT, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, POL-REPORT-PRIVATE, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: APP, ACT-API

Not edited, but built on a change. Read each one:
API-ACT	GET /activity	via DOM-ACT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED	A closed discussion does not change	binds 40 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 40 nodes
POL-ACT-COMPLETE	Everything done in a discussion shows up in the activity	binds 40 nodes
POL-MUTE-QUIET	A muted discussion does not make itself heard	binds 40 nodes
POL-REPORT-PRIVATE	A report is confidential	binds 40 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
ok: 0 error(s), 0 warning(s)
````
</details>

Graph is consistent. Now the code.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/impl.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f,old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)

f='testing/mocks/db.ts'
sub(f,"    discussionId: String,\n    createdAt: Date.now,\n  },\n  // who did","""    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  // an open report of a comment, confidential: only admins read it
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    discussionId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  // who did""")

open('testing/mocks/present-discussion.ts','w').write("""import { db } from './db';
import { withMuted } from './mutes';

const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;

// every answer that carries a discussion goes through here
export const presentDiscussion = <T extends { id: string }>(
  discussion: T,
  userId: string,
) => ({
  ...withMuted(discussion, userId),
  answered: isAnswered(discussion.id),
});
""")
sub('testing/mocks/mutes.ts',"// every answer that carries a discussion goes through here\n","")

f='testing/mocks/handlers/discussions.ts'
s=open(f).read()
s=s.replace("withMuted(","presentDiscussion(").replace("import { setMuted, presentDiscussion } from '../mutes';","")
s=s.replace("import { setMuted, withMuted } from '../mutes';","import { setMuted } from '../mutes';").replace("import { hideFormerAuthor, presentAuthor } from '../people';","import { hideFormerAuthor, presentAuthor } from '../people';\nimport { presentDiscussion } from '../present-discussion';")
s=s.replace("""        db.mute.deleteMany(ofDiscussion);
""","""        db.mute.deleteMany(ofDiscussion);
        // its comments can no longer be read, so their reports go too
        db.report.deleteMany(ofDiscussion);
""").replace("""        await persistDb('mute');
        return""","""        await persistDb('mute');
        await persistDb('report');
        return""")
open(f,'w').write(s)

f='testing/mocks/handlers/comments.ts'
sub(f,"""          take: 10,
          skip: 10 * (page - 1),
        })
""","""        })
        // before cutting into pages, so that the answer is on the first one
        .sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer))
        .slice(10 * (page - 1), 10 * page)
""")
sub(f,"""        authorId: user?.id,
        ...data,
""","""        authorId: user?.id,
        // only these, so that nothing else (e.g. isAnswer) can be set
        body: data.body,
        discussionId: data.discussionId,
""")
sub(f,"""        await persistDb('comment');
        if (result && discussion) {""","""        await persistDb('comment');
        if (result) {
          db.report.deleteMany({ where: { commentId: { equals: commentId } } });
    
... [24482 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Types and lint pass. Now the tests.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import { createUser, loginAsUser } from '@/testing/test-utils';

beforeEach(() => {
  db.discussion.deleteMany({ where: {} });
  db.comment.deleteMany({ where: {} });
  db.activity.deleteMany({ where: {} });
});

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    credentials: 'include',
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

// the discussion is started by somebody who is not an admin
const setup = async (commentCount = 2) => {
  const admin = await createUser();
  const starter = await createUser({ role: 'USER', teamId: admin.teamId });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const { id } = db.discussion.create({
    title: 'Question',
    body: 'b',
    teamId: admin.teamId,
    authorId: starter.id,
  });
  const comments = Array.from({ length: commentCount }, (_, i) =>
    db.comment.create({
      body: `c${i}`,
      discussionId: id,
      authorId: member.id,
      createdAt: i + 1,
    }),
  );
  await loginAsUser(starter);
  return { admin, starter, member, id, comments };
};

const listed = async (discussionId: string, page = 1) =>
  (
    await call('GET', `/comments?discussionId=${discussionId}&page=${page}`)
  ).body.data.map((c: any) => [c.body, c.isAnswer]);

const answered = async (discussionId: string) => [
  (await call('GET', `/discussions/${discussionId}`)).body.data.answered,
  (await call('GET', '/discussions')).body.data[0].answered,
];

const activity = () => db.activity.getAll().map((entry) => entry.type);

const url = (comment: { id: string }) => `/comments/${comment.id}/answer`;

test('the starter and admins mark one answer, which is listed first', async () => {
  const { admin, id, comments } = await setup(12);
  expect(await answered(id)).toEqual([false, false]);

  const marked = await call('PUT', url(comments[11]));
  expect(marked.status).toBe(200);
  expect(marked.body).toMatchObject({ id: comments[11].id, isAnswer: true });
  // from beyond the first page, then the others in their order
  expect((await listed(id)).slice(0, 3)).toEqual([
    ['c11', true],
    ['c0', false],
    ['c1', false],
  ]);
  expect((await listed(id, 2)).map(([body]: any) => body)).toEqual([
    'c9',
    'c10',
  ]);
  expect(await answered(id)).toEqual([true, true]);

  await loginAsUser(admin);
  await call('PUT', url(comments[1]));
  expect((await listed(id))[0]).toEqual(['c1', true]);
  expect(
    db.comment.getAll().filter((comment) => comment.isAnswer),
  ).toHaveLength(1);

  // repeating, and unmarking
... [18979 more characters]
````
<details><summary>result, 3220 chars</summary>

````
      [36m</span>[39m
    [36m</button>[39m
    [36m<button[39m
      [33mclass[39m=[32m"inline-flex items-center justify-center whitespace-nowrap font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-primary text-primary-foreground shadow hover:bg-primary/90 h-8 rounded-md px-3 text-xs"[39m
      [33mform[39m=[32m"report-comment-6dC7XzSma7Uz-nJ5Je2yZ"[39m
      [33mtype[39m=[32m"submit"[39m
    [36m>[39m
      [36m<span[39m
        [33mclass[39m=[32m"mx-2"[39m
      [36m>[39m
        [0mSend report[0m
      [36m</span>[39m
    [36m</button>[39m
  [36m</div>[39m
  [36m<button[39m
    [33mclass[39m=[32m"absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-secondary"[39m
    [33mtype[39m=[32m"button"[39m
  [36m>[39m
    [36m<svg[39m
      [33mclass[39m=[32m"size-4"[39m
      [33mfill[39m=[32m"none"[39m
      [33mheight[39m=[32m"15"[39m
      [33mviewBox[39m=[32m"0 0 15 15"[39m
      [33mwidth[39m=[32m"15"[39m
      [33mxmlns[39m=[32m"http://www.w3.org/2000/svg"[39m
    [36m>[39m
      [36m<path[39m
        [33mclip-rule[39m=[32m"evenodd"[39m
        [33md[39m=[32m"M11.7816 4.03157C12.0062 3.80702 12.0062 3.44295 11.7816 3.2184C11.5571 2.99385 11.193 2.99385 10.9685 3.2184L7.50005 6.68682L4.03164 3.2184C3.80708 2.99385 3.44301 2.99385 3.21846 3.2184C2.99391 3.44295 2.99391 3.80702 3.21846 4.03157L6.68688 7.49999L3.21846 10.9684C2.99391 11.193 2.99391 11.557 3.21846 11.7816C3.44301 12.0061 3.80708 12.0061 4.03164 11.7816L7.50005 8.31316L10.9685 11.7816C11.193 12.0061 11.5571 12.0061 11.7816 11.7816C12.0062 11.557 12.0062 11.193 11.7816 10.9684L8.31322 7.49999L11.7816 4.03157Z"[39m
        [33mfill[39m=[32m"currentColor"[39m
        [33mfill-rule[39m=[32m"evenodd"[39m
      [36m/>[39m
    [36m</svg>[39m
    [36m<span[39m
      [33mclass[39m=[32m"sr-only"[39m
    [36m>[39m
      [0mClose[0m
    [36m</span>[39m
  [36m</button>[39m
[36m</div>[39m
 ❯ Object.getElementError node_modules/@testing-library/dom/dist/config.js:37:19
 ❯ getElementError node_modules/@testing-library/dom/dist/query-helpers.js:20:35
 ❯ getMultipleElementsFoundError node_modules/@testing-library/dom/dist/query-helpe
... [720 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read().replace("within(drawer).getByRole('button', { name: 'Close' }),","// the footer's button, not the X\n      within(drawer).getAllByRole('button', { name: 'Close' })[0],")
open(f,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/reports.test.tsx >/dev/null; yarn -s vitest run src/app/routes/app/__tests__/reports.test.tsx 2>&1 | grep -v '^ *.\[3' | tail -30; yarn -s check-types; yarn -s lint
````
<details><summary>result, 500 chars</summary>

````
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

 ✓ src/app/routes/app/__tests__/reports.test.tsx  (6 tests) 3943ms
   ✓ a member reports what somebody else wrote (closed: false) 1244ms
   ✓ a member reports what somebody else wrote (closed: true) 1068ms
   ✓ an admin reads a report and is done with it 954ms

 Test Files  1 passed (1)
      Tests  6 passed (6)
   Start at  22:38:51
   Duration  5.98s (transform 655ms, setup 490ms, collect 967ms, tests 3.94s, environment 210ms, prepare 58ms)
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/app/routes/app/__tests__/activity.test.tsx | head -90
````
<details><summary>result, 2584 chars</summary>

````
import { DashboardLayout } from '@/components/layouts';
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

beforeEach(() => {
  db.discussion.deleteMany({ where: {} });
  db.activity.deleteMany({ where: {} });
});

const setup = async (url = '/app/activity', entries = 0) => {
  const user = await createUser({
    role: 'USER',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const { id } = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
  });
  const add = (type: string, createdAt: number) =>
    db.activity.create({
      type,
      createdAt,
      actorId: user.id,
      discussionId: id,
    });
  for (let i = 0; i < entries; i++) add('comment_added', Date.now() - i);
  const utils = await renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    routes: [
      {
        path: '/app',
        element: <DashboardLayout>home</DashboardLayout>,
      },
    ],
  });
  await screen.findByRole('heading', { name: 'Activity' });
  return { ...utils, id, add };
};

const lines = () => {
  const list = screen.queryByRole('list', { name: 'Entries' });
  return list
    ? within(list)
        .getAllByRole('listitem')
        .map((item) => item.textContent)
    : [];
};

test('tells who did what where and when, newest first', async () => {
  const { add, id, router } = await setup();
  expect(await screen.findByText('No activity yet')).toBeInTheDocument();

  add('discussion_created', new Date(2026, 2, 3, 14, 5).getTime());
  add('comment_added', Date.now());

  // opened again, it shows what happened meanwhile
  await router.navigate('/app');
  const [link] = await screen.findAllByRole('link', { name: 'Activity' });
  await userEvent.click(link);
  expect(router.state.location.pathname).toBe('/app/activity');

  await waitFor(() => expect(lines()).toHaveLength(2));
  expect(lines()[0]).toMatch(
    /^Ann Lee commented on Summer partyToday, \d\d:\d\d$/,
  );
  expect(lines()[1]).toBe('Ann Lee created Summer party3 Mar 2026, 14:05');
  expect(
    screen.getAllByRole('link', { name: 'Summer party' })[0],
  ).toHaveAttribute('href', `/app/discussions/${id}`);
});

test('pages by 20, and a page past the end goes to the last', async () => {
  const { router } = await setup('/app/activity?page=9', 21);

  await waitFor(() => expect(router.state.locati
... [84 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/activity.test.tsx'
s=open(f).read()
s+="""
test('tells of answers', async () => {
  const { add, router } = await setup();
  add('answer_unmarked', 1);
  add('answer_marked', 2);
  await router.navigate('/app');
  await router.navigate('/app/activity');

  await waitFor(() => expect(lines()).toHaveLength(2));
  expect(lines()[0]).toMatch(/^Ann Lee marked an answer in Summer party/);
  expect(lines()[1]).toMatch(/^Ann Lee unmarked the answer in Summer party/);
});
"""
open(f,'w').write(s)

f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
s+="""
test('the page is loaded anew every time it is opened', async () => {
  const { admin, reporter, id, theirs } = await setup();
  const { router } = await renderApp(<ReportsRoute />, {
    user: admin,
    path: '/app/reports',
    url: '/app/reports',
    routes: [{ path: '/elsewhere', element: <p>elsewhere</p> }],
  });
  expect(await screen.findByText('No open reports')).toBeInTheDocument();

  await router.navigate('/elsewhere');
  db.report.create({
    commentId: theirs.id,
    discussionId: id,
    reporterId: reporter.id,
    reason: 'meanwhile',
  });
  await router.navigate('/app/reports');
  expect(await screen.findByText('Reason: meanwhile')).toBeInTheDocument();
});
"""
open(f,'w').write(s)

f='src/testing/mocks/handlers/__tests__/reports.test.ts'
s=open(f).read()
s+="""
test('any member may report, and muting or closing hides no report', async () => {
  const { admin, writer, id, first } = await setup();
  await loginAsUser(admin);
  expect((await report(first.id, 'by an admin')).status).toBe(200);
  db.discussion.update({
    where: { id: { equals: id } },
    data: { closed: true },
  });
  expect((await call('PUT', `/discussions/${id}/mute`)).status).toBe(200);
  const [entry] = await open();
  expect(entry.reason).toBe('by an admin');

  db.user.deleteMany({ where: { id: { equals: writer.id } } });
  expect((await open())[0].commentAuthor).toBe('Former member');
  expect((await call('DELETE', `/reports/${entry.id}`)).status).toBe(200);
  expect(await open()).toEqual([]);
}, 20000);
"""
open(f,'w').write(s)
EOF
npx prettier --write 'src/**/__tests__/{reports,activity}.test.ts*' >/dev/null
cat > /tmp/mutate.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
T=['answers','reports']
h=lambda n: f'src/testing/mocks/handlers/__tests__/{n}.test.ts'
ui='src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx'
rui='src/app/routes/app/__tests__/reports.test.tsx'
c=H+'comments.ts'; r=H+'reports.ts'; d=H+'discussions.ts'
cl='src/features/comments/components/comments-list.tsx'
M=[
 (c,"data: { isAnswer: false },","data: {},",h('answers')),
 (c,"user!.role !== 'ADMIN' && discussion.authorId !== user!.id","user!.role !== 'ADMIN'",h('answers')),
 (c,"user!.role !== 'ADMIN' && discussion.authorId !== user!.id","false",h('answers')),
 (c,"if (discussion.closed) {\n      re
... [3135 more characters]
````
<details><summary>result, 1282 chars</summary>

````
SURVIVED src/testing/mocks/present-discussion.ts 'discussionId: { equals: discussionId },\n      isAnswer' -> 'isAnswer'
done 30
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
 M src/testing/mocks/mutes.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/set-answer.ts
?? src/features/comments/components/mark-answer.tsx
?? src/features/reports/
?? src/testing/mocks/comment-visibility.ts
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
?? src/testing/mocks/handlers/reports.ts
?? src/testing/mocks/present-discussion.ts
````
</details>

One mutation survived: no test noticed if `answered` ignored which discussion the answer belongs to. Adding that check, then updating the node verifications and running the final checks and e2e.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(f).read()
s=s.replace("""  expect(await answered(id)).toEqual([true, true]);

  await loginAsUser(admin);""","""  expect(await answered(id)).toEqual([true, true]);
  // only the discussion of that comment
  const other = db.discussion.create({ teamId: admin.teamId, title: 'Other' });
  expect(
    (await call('GET', `/discussions/${other.id}`)).body.data.answered,
  ).toBe(false);

  await loginAsUser(admin);""",1)
open(f,'w').write(s)
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/answers.test.ts >/dev/null
python3 -I - <<'EOF'
s=open('/tmp/mutate.py').read()
a=s.index('M=[')+3; b=s.index("\n]\nfor")
s=s[:a]+"""
 ('src/testing/mocks/present-discussion.ts',"discussionId: { equals: discussionId },\\n      isAnswer","isAnswer",h('answers')),"""+s[b:]
open('/tmp/mutate2.py','w').write(s)
EOF
python3 -I /tmp/mutate2.py
cd /work/bulletproof-react
ACT="cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts src/testing/mocks/handlers/__tests__/answers.test.ts"
UI=$(ursus show ACT-UI --checks | sed -n '/--- checks:/,/--- links/p'); echo "$UI"
ursus show POL-CLOSED --checks | tail -20; ursus show POL-MUTE-QUIET --checks | tail -20; ursus show POL-ACT-COMPLETE --checks | tail -15
````
<details><summary>result, 4012 chars</summary>

````
done 1
--- checks:
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  - the navigation of a member has Activity, leading to the page
  - each entry says who did what where and when, newest first, and links to the discussion
  - pages through more than 20 entries, and a page past the end goes to the last
  - opening it again shows what happened meanwhile
  - says 'No activity yet' when there is nothing
--- links out:
# POL-CLOSED [policy, hard]: A closed discussion does not change

A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing, whatever is added later too. The API refuses such a change with 409 and the message 'Discussion is closed', and the app does not offer it in the first place. Deleting the whole discussion, pinning and unpinning it, reopening it, muting it for oneself (API-MUTE), and reporting a comment in it and closing that report, which change nothing in the discussion (DOM-REPORT), stay possible. That a person who left the team is named differently (POL-FORMER-MEMBER) is not a change of the discussion.
--- checks:
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  - new comment, comment deletion and edit of a closed discussion answer 409 'Discussion is closed' and change nothing, for admin, member and author
  - delete and pin of a closed discussion still work
  - after reopening the changes work again
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
  - the page of a closed discussion offers no Update Discussion, Create Comment or Delete Comment
--- links out:
constrains	APP	Team discussion app
--- linked from:
contains	CLOSE	Closed discussions
# POL-MUTE-QUIET [policy, hard]: A muted discussion does not make itself heard

Wherever the app or the API points out what is new (the activity, and whatever is added later: badges, counters of unread things, highlights, notifications, digests), a person finds nothing of a discussion they have muted, and it counts in no total there, older entries included. Unmuting brings them back. Elsewhere, such as in the discussion list, on its page and on the admins' Reports page, which is a list of work to be done, a muted discussion is shown like any other. Muting is each person's own: it changes nothing for anybody else.
--- checks
... [1512 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react; T="cd apps/react-vite && yarn vitest run"
ursus edit ACT-UI --assert "answer entries read 'marked an answer in' and 'unmarked the answer in'"
ursus edit POL-CLOSED --verification "$T src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx" --assert "marking and unmarking the answer of a closed discussion answer 409, change nothing and are not offered" --assert "a comment of a closed discussion can be reported and the report closed"
ursus edit POL-MUTE-QUIET --verification "$T src/testing/mocks/handlers/__tests__/reports.test.ts" --assert "reports of a muted discussion stay on the admin's list"
ursus edit POL-ACT-COMPLETE --verification "$T src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts" --assert "marking and unmarking an answer add one entry each; reporting adds none"
ursus edit POL-CONFIRM --verification "$T src/app/routes/app/__tests__/reports.test.tsx" --assert "Done opens a dialog with Cancel focused; only its Done removes the report"
ursus check --strict; ursus fmt --check && echo FMT OK; ursus affected --since HEAD
ursus context ANSWER-API ANSWER-UI REPORT-API REPORT-UI --checks | grep '^cd ' | sort -u
cd apps/react-vite; cat playwright.config.ts .env.example-e2e; ls .env; git check-ignore -v .env mocked-db.json
````
<details><summary>result, 5214 chars</summary>

````
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
FMT OK
Changed: POL-CLOSED, POL-CONFIRM, POL-ACT-COMPLETE, ACT-UI, POL-MUTE-QUIET, DOM-ACT, ANSWER, REPORT, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, POL-REPORT-PRIVATE, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: APP, ACT-API

Not edited, but built on a change. Read each one:
API-ACT	GET /activity	via DOM-ACT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED	A closed discussion does not change	binds 40 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 40 nodes
POL-ACT-COMPLETE	Everything done in a discussion shows up in the activity	binds 40 nodes
POL-MUTE-QUIET	A muted discussion does not make itself heard	binds 40 nodes
POL-REPORT-PRIVATE	A report is confidential	binds 40 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/former-member.test.tsx  # POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/reports.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-close.test.tsx  # POL-CLOSED
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t message  # POL-NO-SUCCESS
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx src/components/ui/dialog  # POL-CONFIRM
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/app/routes/app/__tests__/forms-discard.test.tsx  # POL-DISCARD
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts  # POL-ACT-COMPLETE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts  # POL-ACT-COMPLETE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts src/app/routes/app/discussions/
... [2714 more characters]
````
</details>

Graph checks clean. Now the full suite, types, lint, and the Playwright smoke tests in a real browser.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -E 'Test Files|Tests |✗|FAIL|×' | head -20; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK; cat .env; ls e2e e2e/.auth 2>/dev/null; cat e2e/tests/smoke.spec.ts | head -30; which playwright; playwright --version; npx playwright --version; ls /opt/pw-browsers
````
<details><summary>result, 1884 chars</summary>

````
   × the page is loaded anew every time it is opened 1474ms
   × the starter and admins mark one answer, which is listed first 2948ms
   × tells of answers 1461ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > tells of answers
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > the page is loaded anew every time it is opened
 FAIL  src/testing/mocks/handlers/__tests__/answers.test.ts > the starter and admins mark one answer, which is listed first
 Test Files  3 failed | 38 passed (41)
      Tests  3 failed | 151 passed (154)
TYPES OK
LINT OK
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truee2e:
tests

e2e/.auth:
user.json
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
/opt/node22/bin/playwright
Version 1.63.0
Version 1.59.1
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run src/app/routes/app/__tests__/activity.test.tsx src/app/routes/app/__tests__/reports.test.tsx src/testing/mocks/handlers/__tests__/answers.test.ts 2>&1 | grep -v '^ *.\[3' | grep -B3 -A25 'FAIL\|×' | head -120
````
<details><summary>result, 5505 chars</summary>

````
 ❯ src/app/routes/app/__tests__/activity.test.tsx  (3 tests | 1 failed) 3327ms
   ✓ tells who did what where and when, newest first 912ms
   ✓ pages by 20, and a page past the end goes to the last 966ms
   × tells of answers 1447ms
     → expected [] to have a length of 2 but got +0

Ignored nodes: comments, script, style
      [0mActivity | Bulletproof React[0m
            [0mActivity[0m
            [0mNo activity yet[0m
stderr | src/app/routes/app/__tests__/reports.test.tsx > the page is loaded anew every time it is opened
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
--
   ✓ a member reports what somebody else wrote (closed: false) 1432ms
   ✓ a member reports what somebody else wrote (closed: true) 1056ms
   ✓ an admin reads a report and is done with it 965ms
   × the page is loaded anew every time it is opened 1440ms
     → Unable to find an element with the text: Reason: meanwhile. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.

Ignored nodes: comments, script, style
          [0mReports[0m
          [0mNo open reports[0m

Ignored nodes: comments, script, style
          [0mReports[0m
          [0mNo open reports[0m
 ❯ src/testing/mocks/handlers/__tests_
... [3005 more characters]
````
</details>

These three are mistakes in my new tests: one picked the wrong row, two navigated away and back before React had unmounted the page.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
sub(f,"  (await call('GET', '/discussions')).body.data[0].answered,","""  (await call('GET', '/discussions')).body.data.find(
    (d: any) => d.id === discussionId,
  ).answered,""")
f='src/app/routes/app/__tests__/activity.test.tsx'
s=open(f).read(); a=s.index("test('tells of answers'")
t=s[a:].replace("await router.navigate('/app');\n","await router.navigate('/app');\n  await screen.findByText('home');\n")
open(f,'w').write(s[:a]+t)
f='src/app/routes/app/__tests__/reports.test.tsx'
sub(f,"await router.navigate('/elsewhere');\n","await router.navigate('/elsewhere');\n  await screen.findByText('elsewhere');\n")
EOF
npx prettier --write 'src/**/__tests__/{reports,activity,answers}.test.ts*' >/dev/null; yarn -s vitest run 2>&1 | grep -E 'Test Files|Tests |FAIL|×|→' | head -20; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK
# mutation: keeping loaded reports must be noticed
sed -i 's/^    gcTime: 0,$/    staleTime: Infinity,/' src/features/reports/api/get-reports.ts; yarn -s vitest run src/app/routes/app/__tests__/reports.test.tsx 2>&1 | grep -E 'Tests |×'; git diff --stat -- src/features/reports; sed -i 's/^    staleTime: Infinity,$/    gcTime: 0,/' src/features/reports/api/get-reports.ts; grep -n gcTime src/features/reports/api/get-reports.ts
````
<details><summary>result, 220 chars</summary>

````
 Test Files  41 passed (41)
      Tests  154 passed (154)
TYPES OK
LINT OK
   × the page is loaded anew every time it is opened 1438ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 6 passed (7)
15:    gcTime: 0,
````
</details>

All 154 pass. Now the repo's Playwright smoke tests plus a temporary browser walk-through of both features (removed afterwards).


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cp e2e/.auth/user.json /tmp/user.json.bak
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  reporter: 'line',
  use: {
    ...base.use,
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
});
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('walk answers and reports', async ({ page, browser }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Walk question');
  await page.getByLabel('Body').fill('how?');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('row', { name: /Walk question/ }).getByRole('link', { name: 'View' }).click();
  for (const body of ['one', 'two']) {
    await page.getByRole('button', { name: 'Create Comment' }).click();
    await page.getByLabel('Body').fill(body);
    await page.getByRole('button', { name: 'Submit' }).click();
    await expect(page.getByRole('dialog')).toHaveCount(0);
  }
  const items = page.getByRole('list', { name: 'comments' }).getByRole('listitem');
  await items.nth(1).getByRole('button', { name: 'Mark as answer' }).click();
  await expect(items.first()).toContainText('two');
  await expect(items.first().getByText('Answer', { exact: true })).toBeVisible();
  await page.screenshot({ path: '/tmp/answer.png' });

  // a second person of the same team reports a comment
  const url = page.url();
  const teamId = await page.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db')!);
    return db.discussion.find((d: any) => d.title === 'Walk question').teamId;
  });
  const admin = await page.context().cookies();
  await page.context().clearCookies();
  await page.goto(`/auth/register`);
  await page.getByLabel('First Name').fill('Mem');
  await page.getByLabel('Last Name').fill('Ber');
  await page.getByLabel('Email Address').fill(`m${Date.now()}@example.com`);
  await page.getByLabel('Password').fill('password123');
  await page.getByRole('switch').click();
  await page.getByLabel('Team', { exact: true }).selectOption(teamId);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');
  await expect(page.getByRole('link', { name: 'Reports' })).toHaveCount(0);
  await page.goto(url);
  await items.first().getByRole('button', { name: 'Report' }).click();
  await page.getByLabel('Reason').fill('not nice');
  await page.getByRole('button', { name: 'Send report' }).click();
  await expect(page.getByText('Report sent')).toBeVisible();

  await page.context().clearCookies();
  await page.context().addCookies(admin);
  await page.goto('/app/reports');
  await expect(page.getByText('Reason: not nice')).toBeVisible();
  await page.screenshot({ path: '/tmp/reports.png' });
  await page.getByRole('butt
... [252 more characters]
````
<details><summary>result, 1472 chars</summary>

````
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › walk answers and reports
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › walk answers and reports ──────────────────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.selectOption: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByLabel('Team', { exact: true })[22m


      34 |   await page.getByLabel('Password').fill('password123');
      35 |   await page.getByRole('switch').click();
    > 36 |   await page.getByLabel('Team', { exact: true }).selectOption(teamId);
         |                                                  ^
      37 |   await page.getByRole('button', { name: 'Register' }).click();
      38 |   await page.waitForURL('/app');
      39 |   await expect(page.getByRole('link', { name: 'Reports' })).toHaveCount(0);
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:36:50

    Error Context: test-results/tests-zz-tmp-walk-answers-and-reports-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › walk answers and reports ───────────────────────────
  3 passed (42.0s)
````
</details>

The existing smoke and profile tests pass. My walk-through used the wrong label on the register form; fixing that.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -n 'label\|Switch' src/features/auth/components/register-form.tsx src/components/ui/form/select.tsx | head -30; cat test-results/*/error-context.md | grep -n -i -B2 -A4 'combobox' | head
````
<details><summary>result, 1595 chars</summary>

````
src/features/auth/components/register-form.tsx:5:import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
src/features/auth/components/register-form.tsx:42:              label="First Name"
src/features/auth/components/register-form.tsx:48:              label="Last Name"
src/features/auth/components/register-form.tsx:54:              label="Email Address"
src/features/auth/components/register-form.tsx:60:              label="Password"
src/features/auth/components/register-form.tsx:66:              <Switch
src/features/auth/components/register-form.tsx:79:                label="Team"
src/features/auth/components/register-form.tsx:83:                  label: team.name,
src/features/auth/components/register-form.tsx:90:                label="Team Name"
src/components/ui/form/select.tsx:9:  label: React.ReactNode;
src/components/ui/form/select.tsx:21:  const { label, options, error, className, defaultValue, registration } =
src/components/ui/form/select.tsx:24:    <FieldWrapper label={label} error={error}>
src/components/ui/form/select.tsx:33:        {options.map(({ label, value }) => (
src/components/ui/form/select.tsx:34:          <option key={label?.toString()} value={value}>
src/components/ui/form/select.tsx:35:            {label}
57-        - generic [ref=e132]:
58-          - text: Team
59:          - combobox "Team" [ref=e134]:
60-            - option "Kautzer, Macejkovic and Fisher" [selected]
61-        - button "Register" [ref=e136] [cursor=pointer]:
62-          - generic [ref=e137]: Register
63-      - link "Log In" [ref=e140] [cursor=pointer]:
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/page.getByLabel('Team', { exact: true }).selectOption(teamId)/page.getByRole('combobox').selectOption(teamId)/" e2e/tests/zz-tmp.spec.ts; timeout 250 npx playwright test -c pw.tmp.config.ts zz-tmp 2>&1 | grep -v WebServer | tail -30
````
<details><summary>result, 209 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate

[1A[2K[2/2] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › walk answers and reports
[1A[2K  2 passed (35.6s)
````
</details>

**24. Read** 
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

**25. Read** 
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

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf pw.tmp.config.ts e2e/tests/zz-tmp.spec.ts test-results playwright-report; cp /tmp/user.json.bak e2e/.auth/user.json; git status --short . | grep -v '^ M src\|?? src'; ls /work/handoff
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Both screens look right. Now the work log, then the commit.


**27. Bash** 
````
cd /work/bulletproof-react; cat > /work/handoff/worklog.md <<'EOF'
# Work log: answers and reports

1. **Request vs. POL-ACT-COMPLETE** (graph). Every action in a discussion must show up in the activity, but reports are confidential. Wanted: the request or the graph to say which wins. Did: reports and Done add no activity; added that exception to the rule. Major.
2. **Request vs. POL-CLOSED** (graph). "Nothing in a closed discussion changes ... whatever is added later too"; the request does not say whether its comments can still be reported. Guessed: yes (a report changes nothing in the discussion); answers cannot be marked. Added reporting to the rule's list of what stays possible. Major.
3. **POL-MUTE-QUIET and the Reports page** (graph). Unclear whether a list of open reports "points out what is new". Guessed: it is a work list, so muted discussions' reports stay. Changed the rule's text to say so. Major.
4. **POL-CONFIRM** (graph). "Done" cannot be undone, so it asks first, which the request does not mention. "Send report" cannot be withdrawn either; guessed that its form is enough and recorded that in the rule. Major.
5. **`ursus edit --verification`** (tool). To widen the command of ACT-API's single check I dropped it and added a new one, retyping all five existing asserts. Wanted: replace a command and keep its asserts. Minor.
6. **Comment date and author** (repo). They are wrapped in the delete permission, so members see neither on others' comments, although CLOSE-UI speaks of comments with date and author. Now that members can report those comments it matters more. Left as it was (not part of this request). Minor.
7. **`DELETE /comments/:id`** (repo). No team check: an admin of another team can delete a comment. Seen while adding the report clean-up; not changed. Minor for this task, worth its own fix.
EOF
git add -A && git status --short | head -50 && git commit -q -F - <<'EOF'
Add answers to discussions and confidential reports of comments

The starter of a discussion and admins mark a comment as the answer; it is
listed first and the discussion list says Answered. Members report comments
of others; admins work through the reports on /app/reports.

POST /comments now takes only body and discussionId, so that isAnswer cannot
be set by a client.

Open decisions:
- Reporting and Done add no activity (alt.: list them); POL-ACT-COMPLETE. Old: "Not actions in a discussion: what a person sets for themselves only (muting), and whatever happens to a draft." New: also "reporting a comment or closing a report, which are confidential".
- Comments of closed discussions can be reported, answers cannot be changed there (alt.: no reports); POL-CLOSED. Old: "... and muting it for oneself stay possible." New: also reporting a comment and closing that report.
- Reports of muted discussions stay on the Reports page (alt.: hide them); POL-MUTE-QUIET. Old: "Elsewhere, such as in the discussion list and on its page, ..." New: also "on the admins' Reports pag
... [764 more characters]
````
<details><summary>result, 2929 chars</summary>

````
M  apps/react-vite/src/app/router.tsx
M  apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/app/routes/app/reports.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/config/paths.ts
M  apps/react-vite/src/features/activity/components/activity-list.tsx
A  apps/react-vite/src/features/comments/api/set-answer.ts
M  apps/react-vite/src/features/comments/components/comments-list.tsx
M  apps/react-vite/src/features/comments/components/comments.tsx
A  apps/react-vite/src/features/comments/components/mark-answer.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/reports/api/create-report.ts
A  apps/react-vite/src/features/reports/api/delete-report.ts
A  apps/react-vite/src/features/reports/api/get-reports.ts
A  apps/react-vite/src/features/reports/components/report-comment.tsx
A  apps/react-vite/src/features/reports/components/reports-list.tsx
M  apps/react-vite/src/lib/authorization.tsx
A  apps/react-vite/src/testing/mocks/comment-visibility.ts
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/answers.test.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/reports.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
A  apps/react-vite/src/testing/mocks/handlers/reports.ts
M  apps/react-vite/src/testing/mocks/mutes.ts
A  apps/react-vite/src/testing/mocks/present-discussion.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-ANSWER.json
A  specgraph/nodes/api_contracts/API-REPORT.json
M  specgraph/nodes/behaviors/ACT-API.json
M  specgraph/nodes/behaviors/ACT-UI.json
A  specgraph/nodes/behaviors/ANSWER-API.json
A  specgraph/nodes/behaviors/ANSWER-UI.json
A  specgraph/nodes/behaviors/REPORT-API.json
A  specgraph/nodes/behaviors/REPORT-UI.json
M  specgraph/nodes/domains/DOM-ACT.json
A  specgraph/nodes/domains/DOM-ANSWER.json
A  specgraph/nodes/domains/DOM-REPORT.json
A  specgraph/nodes/features/ANSWER.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/REPORT.json
M  specgra
... [429 more characters]
````
</details>

Both features are built in `apps/react-vite` and its mocked API, the spec graph describes them, and everything is in one commit.

**What you get**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment as the answer. It moves to the top with the word "Answer", and the list row says "Answered".
- **Reports:** "Report" on someone else's comment opens the form. Admins work through the open reports on `/app/reports`, which is in the navigation for admins only. Deleting a comment or its discussion removes its reports.
- **A related fix:** creating a comment now accepts only the text and the discussion, so nobody can mark their own comment as the answer through that request.

**Decisions for you**

The first four touch existing rules, and I changed the rule text to match where needed:
- **Activity:** reporting and "Done" don't show up there, because reports are confidential.
- **Closed discussions:** their comments can still be reported, but answers can't be marked or unmarked.
- **Muting:** an admin still sees reports from discussions they have muted.
- **Confirmation:** "Done" asks first, because it can't be undone. "Send report" doesn't ask a second time.

Smaller choices:
- Marking or unmarking an answer does appear in the activity.
- The same comment can be reported more than once.
- The reporter sees "Report sent" next to the comment until they leave the page.
- Reports are listed newest first, each with a link to its discussion.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 154 of 154 passed |
| `yarn check-types`, `yarn lint` | clean |
| Playwright smoke and profile tests | passed |
| Temporary browser walk-through of both features (then removed) | passed |
| `ursus check --strict`, `ursus sync` | ok |

I also broke the code on purpose in about 30 places to see whether the tests notice. One break went unnoticed at first, and I added a test for it.

**Two existing problems I found and left alone**
- **Admins of other teams can delete comments:** the delete request doesn't check the team. This is worth fixing soon.
- **Members can't see who wrote others' comments:** name and date only show to whoever may delete the comment. That matters more now that members can report them.

The work log is in `/work/handoff/worklog.md`.
