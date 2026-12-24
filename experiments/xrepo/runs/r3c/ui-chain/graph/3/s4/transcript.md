# 3 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13545 chars</summary>

````
On branch main
nothing to commit, working tree clean
bbb6ad6 feat(react-vite): activity page, muted discussions, relative times
a5173ae feat(react-vite): closed discussions, confirm publishing, comment counts, former members
fa485d2 feat(react-vite): discussion drafts and protection of typed text
e4ae258 Initial commit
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
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in
... [11045 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat specgraph/graph.json | head -50; ls specgraph/nodes; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 28728 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity
    ACTIVITY-API [behavior]: The API records and lists activity
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    DOM-ACTIVITY [domain]: Activity entry
    POL-ACTIVITY-COMPLETE [policy]: Whatever is done in a discussion shows in the activity
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The API closes, reopens and keeps closed discussions unchanged
    CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
    DOM-CLOSED [domain]: Closed discussion
    POL-CLOSED-FROZEN [policy]: A closed discussion does not change
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    COUNT-LIST [behavior]: The list shows the number of comments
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
  DRAFT [feature]: Discussion drafts
    API-DRAFT [api_contract]: Draft requests of the mocked API
    ASK-PUBLISH [behavior]: Publishing asks first
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API-HIDE [behavior]: The API hides drafts from everyone but the author
    DRAFT-API-WRITE [behavior]: The API saves, publishes and restricts drafts
    DRAFT-SIGNOUT [behavior]: Signing out forgets what was loaded
    DRAFT-UI [behavior]: Save a draft, see it marked, publish it
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  FOR
... [26228 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context COUNT-LIST CLOSE-API CLOSE-UI DOM-CLOSED ACTIVITY-API ACTIVITY-UI DOM-ACTIVITY API-ACTIVITY DRAFT-API-HIDE FORMER-SHOWN FORM-CLOSE 
````
<details><summary>result, 18336 chars</summary>

````
# COUNT-LIST [behavior]: The list shows the number of comments

Each row of the discussion list shows how many comments the discussion has, such as '1 comment' or '99+ comments'.
- The list API gives the exact number as commentCount (number) on each entry, counting that discussion's comments only; a draft has 0.
- After a comment is created or deleted the list next shown has the new number.

Rules: the shared ones
In: DISC

# CLOSE-API [behavior]: The API closes, reopens and keeps closed discussions unchanged

The API closes and reopens discussions and refuses changes to closed ones as API-CLOSE says.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED

# CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed

An admin closes a discussion on its page with 'Close discussion' and opens it again with 'Reopen discussion'; in the list a closed one has the word 'Closed' in its row, and its page offers nothing that would change it.
- Only admins see the two buttons; a draft page has neither. Neither raises a message about success.
- The page of a closed discussion shows the mark Closed and has no Update Discussion, Create Comment or Delete Comment; comments are still read. Deleting and pinning stay in the list.
- A form that is already open when the page learns that the discussion was closed stays open with its text (POL-KEEP-TEXT); only the button that opens it goes.

Rules: the shared ones
In: CLOSE
Depends on: CLOSE-API

# DOM-CLOSED [domain]: Closed discussion

A discussion is open or closed (closed: boolean, false when created, so stored data loads as open). Only an ADMIN of the team closes and reopens it. A closed discussion does not change (POL-CLOSED-FROZEN). Decided for the owner: a draft cannot be closed, since nothing has been agreed in it yet; so a closed discussion is never a draft. Decided for the owner: closing and reopening ask no confirmation, each undoes the other. A pinned discussion can be closed.

Rules: the shared ones
In: CLOSE

# ACTIVITY-API [behavior]: The API records and lists activity

The mocked API adds an entry for each thing done in a discussion, keeps it across reloads of the stored mock data, and lists the entries as API-ACTIVITY says.

Rules: the shared ones
In: ACTIVITY
Implements: API-ACTIVITY, DOM-ACTIVITY

# ACTIVITY-UI [behavior]: The Activity page

Everyone finds 'Activity' in the navigation; /app/activity lists what happened, newest first, each entry saying who did what in which dis
... [15836 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v __snapshots; cat src/testing/mocks/db.ts src/testing/mocks/handlers/comments.ts src/testing/mocks/handlers/index.ts
````
<details><summary>result, 16498 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/drafts.spec.ts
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
src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-former.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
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
src/components/layouts/__tests__/sign-out.test.tsx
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
src/components/ui/date-time/__tests__/date-time.test.tsx
src/components/ui/date-time/date-time.tsx
src/components/ui/date-time/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
src/components/ui/dialog/confirmation-di
... [13998 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing; cat mocks/handlers/{discussions,discussion-access,people,closed,record-activity,users}.ts mocks/utils.ts test-utils.tsx data-generators.ts
````
<details><summary>result, 26182 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { requireAuth, requireAdmin, networkDelay } from '../utils';

import { closedRefusal } from './closed';
import { findVisibleDiscussion, isVisibleTo } from './discussion-access';
import { discussionAnswer, mutedDiscussionIds } from './mutes';
import { parsePage } from './page';
import { withAuthor } from './people';
import { recordActivity } from './record-activity';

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

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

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
    };
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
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
            equa
... [23682 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/*.ts* app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/{discussions/discussion,discussions/discussions,users}.tsx lib/authorization.tsx types/api.ts
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/af1264b8-8814-4fda-8c99-0e69cf683cd1/tool-results/b1knokuhg.txt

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
    // the lists show the number of comments. Also after a refusal: the
    // discussion, under the same prefix, may have been closed meanwhile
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view,closed-badge,delete-discussion}.tsx features/discussions/api/{get-discussions,get-discussion,close-discussion}.ts features/users/components/delete-user.tsx components/ui/form/form-drawer.tsx components/ui/form/form.tsx components/ui/table/table.tsx; cat lib/api-client.ts app/routes/app/discussions/__tests__/discussions-close.test.tsx | head -250
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (32.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/af1264b8-8814-4fda-8c99-0e69cf683cd1/tool-results/bsfygedji.txt

Preview (first 2KB):
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { DateTime } from '@/components/ui/date-time';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatCount } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { ClosedBadge } from './closed-badge';
import { DeleteDiscussion } from './delete-discussion';
import { DraftBadge } from './draft-badge';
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
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/af1264b8-8814-4fda-8c99-0e69cf683cd1/tool-results/b1knokuhg.txt"
}
````
<details><summary>result, 34422 chars</summary>

````
1	import { useMutation, useQueryClient } from '@tanstack/react-query';
2	import { z } from 'zod';
3	
4	import { api } from '@/lib/api-client';
5	import { MutationConfig } from '@/lib/react-query';
6	import { Comment } from '@/types/api';
7	
8	import { getInfiniteCommentsQueryOptions } from './get-comments';
9	
10	export const createCommentInputSchema = z.object({
11	  discussionId: z.string().min(1, 'Required'),
12	  body: z.string().min(1, 'Required'),
13	});
14	
15	export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;
16	
17	export const createComment = ({
18	  data,
19	}: {
20	  data: CreateCommentInput;
21	}): Promise<Comment> => {
22	  return api.post('/comments', data);
23	};
24	
25	type UseCreateCommentOptions = {
26	  discussionId: string;
27	  mutationConfig?: MutationConfig<typeof createComment>;
28	};
29	
30	export const useCreateComment = ({
31	  mutationConfig,
32	  discussionId,
33	}: UseCreateCommentOptions) => {
34	  const queryClient = useQueryClient();
35	
36	  const { onSuccess, ...restConfig } = mutationConfig || {};
37	
38	  return useMutation({
39	    onSuccess: (...args) => {
40	      queryClient.invalidateQueries({
41	        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
42	      });
43	      onSuccess?.(...args);
44	    },
45	    // the lists show the number of comments. Also after a refusal: the
46	    // discussion, under the same prefix, may have been closed meanwhile
47	    onSettled: () => {
48	      queryClient.invalidateQueries({ queryKey: ['discussions'] });
49	    },
50	    ...restConfig,
51	    mutationFn: createComment,
52	  });
53	};
54	import { useMutation, useQueryClient } from '@tanstack/react-query';
55	
56	import { api } from '@/lib/api-client';
57	import { MutationConfig } from '@/lib/react-query';
58	
59	import { getInfiniteCommentsQueryOptions } from './get-comments';
60	
61	export const deleteComment = ({ commentId }: { commentId: string }) => {
62	  return api.delete(`/comments/${commentId}`);
63	};
64	
65	type UseDeleteCommentOptions = {
66	  discussionId: string;
67	  mutationConfig?: MutationConfig<typeof deleteComment>;
68	};
69	
70	export const useDeleteComment = ({
71	  mutationConfig,
72	  discussionId,
73	}: UseDeleteCommentOptions) => {
74	  const queryClient = useQueryClient();
75	
76	  const { onSuccess, ...restConfig } = mutationConfig || {};
77	
78	  return useMutation({
79	    onSuccess: (...args) => {
80	      queryClient.invalidateQueries({
81	        qu
... [31922 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/af1264b8-8814-4fda-8c99-0e69cf683cd1/tool-results/bsfygedji.txt"
}
````
<details><summary>result, 38458 chars</summary>

````
1	import { useQueryClient } from '@tanstack/react-query';
2	import * as React from 'react';
3	import { useNavigation, useSearchParams } from 'react-router';
4	
5	import { Button } from '@/components/ui/button';
6	import { DateTime } from '@/components/ui/date-time';
7	import { Link } from '@/components/ui/link';
8	import { Spinner } from '@/components/ui/spinner';
9	import { Table } from '@/components/ui/table';
10	import { paths } from '@/config/paths';
11	import { Discussion } from '@/types/api';
12	import { formatCount } from '@/utils/format';
13	
14	import { getDiscussionQueryOptions } from '../api/get-discussion';
15	import { useDiscussions } from '../api/get-discussions';
16	import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
17	import {
18	  parseDiscussionListParams,
19	  toDiscussionListSearchParams,
20	} from '../utils/list-params';
21	
22	import { ClosedBadge } from './closed-badge';
23	import { DeleteDiscussion } from './delete-discussion';
24	import { DraftBadge } from './draft-badge';
25	import { PinDiscussion } from './pin-discussion';
26	
27	// defined outside of the list: a cell defined inline is remounted on every
28	// render of the list, which would lose the loading state of the button
29	const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
30	  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;
31	
32	export type DiscussionsListProps = {
33	  onDiscussionPrefetch?: (id: string) => void;
34	};
35	
36	export const DiscussionsList = ({
37	  onDiscussionPrefetch,
38	}: DiscussionsListProps) => {
39	  const [searchParams] = useSearchParams();
40	
41	  const params = parseDiscussionListParams(searchParams);
42	  const discussionsQuery = useDiscussions({ params });
43	  const { navigateList } = useDiscussionListNavigation();
44	  const queryClient = useQueryClient();
45	  const isNavigating = Boolean(useNavigation().location);
46	
47	  const meta = discussionsQuery.data?.meta;
48	  // e.g. after deleting the only discussion of the last page
49	  const isPastEnd = !!meta && meta.total > 0 && params.page > meta.totalPages;
50	  // only a settled answer counts, a cached one may be about to change
51	  const redirectPage =
52	    isPastEnd && !discussionsQuery.isFetching && !isNavigating
53	      ? meta.totalPages
54	      : undefined;
55	
56	  React.useEffect(() => {
57	    if (redirectPage) {
58	      navigateList({ page: redirectPage }, { replace: true });
59	    }
60	  }, [red
... [35958 more characters]
````
</details>

I've read the graph rules and the code. Now I'm checking a few remaining files, then I'll write the spec nodes and the code.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{mutes,activity}.ts features/activity/components/activity-list.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx lib/react-query.ts; cat ../package.json | grep -A20 '"scripts"'; cd ../../..; cd specgraph/nodes; cat features/CLOSE.json behaviors/CLOSE-UI.json domains/DOM-ACTIVITY.json features/APP.json 2>/dev/null
````
<details><summary>result, 13219 chars</summary>

````
import { db } from '../db';

import { withoutFormerAuthorId } from './people';

export const mutedDiscussionIds = (userId: string) =>
  new Set(
    db.mute
      .findMany({ where: { userId: { equals: userId } } })
      .map((mute) => mute.discussionId),
  );

// an answer that holds a discussion, as this caller gets it
export const discussionAnswer = <T extends { id: string; authorId: string }>(
  discussion: T,
  user: { id: string; teamId: string },
) => ({
  ...withoutFormerAuthorId(discussion, user.teamId),
  muted: mutedDiscussionIds(user.id).has(discussion.id),
});
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { networkDelay, requireAuth } from '../utils';

import { isVisibleTo } from './discussion-access';
import { mutedDiscussionIds } from './mutes';
import { parsePage } from './page';
import { withAuthor } from './people';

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
      const titles = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user!.teamId } } })
          .filter((discussion) => isVisibleTo(discussion, user))
          .filter((discussion) => !muted.has(discussion.id))
          .map((discussion) => [discussion.id, discussion.title]),
      );

      const entries = db.activity
        .getAll()
        .filter((entry) => titles.has(entry.discussionId))
        // latest recorded first among entries of the same moment
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const { author } = withAuthor({ authorId: actorId }, user!.teamId);
          return {
            id,
            type,
            actorName: `${author.firstName} ${author.lastName}`,
            discussionId,
            discussionTitle: titles.get(discussionId),
            createdAt,
          };
        });

      return HttpResponse.json({
        data,
        meta: {
          page,
          t
... [10719 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; ursus new --help; grep -rn 'edited\|comment_deleted' apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx | head; ursus context MUTE-UI DRAFT-UI --checks | head -30
````
<details><summary>result, 3654 chars</summary>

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
48:    'discussion_edited',
50:    'comment_deleted',
64:      'edited',
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
  for MUTE-UI
  - Mute and Unmute for a member and on a closed discussion, with no message
  - the activity page opened next leaves the muted discussion out, and has it again after Unmute
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  for DRAFT-UI, POL-QUIET
  - Save as draft stores a draft, closes the form and lists it with Draft and without Pin
  - Enter in Title saves a draft
  - Submit, once confirmed, still publishes
  - Publish publishes, after which comments are offered
  - a draft page 
... [1154 more characters]
````
</details>

**12. Bash** 
````
cat > /tmp/g.sh <<'EOF'
set -e
T='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__
R=src/app/routes/app
ursus new feature ANSWERS --title "Answers" --description "Marking the comment that answers a discussion." --parent APP
ursus new domain DOM-ANSWER --parent ANSWERS --title "Answer" --statement "A comment is the answer of its discussion or not (isAnswer: boolean, false when written, so stored data loads without answers). A discussion has at most one answer: marking another comment takes the mark from the former one. A discussion is answered while one of its comments is the answer; deleting that comment leaves it unanswered. Only the person who started the discussion and the admins of its team mark and unmark. Comments of people who left can be marked. On a closed discussion the mark stays and cannot be set, moved or removed (POL-CLOSED-FROZEN). Decided for the owner: marking, replacing and unmarking ask no confirmation, since each can be undone by doing the opposite. Decided for the owner: the person who started the discussion may mark their own comment." --verification "$T $H/answers.test.ts" --assert "one answer at most, only the author of the discussion and admins change it, and deleting it leaves the discussion unanswered"
ursus new api_contract API-ANSWER --parent ANSWERS --link implements:DOM-ANSWER --title "PUT and DELETE /comments/:id/answer" --statement "PUT {API_URL}/comments/:commentId/answer marks the comment as the answer and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment as GET /comments gives it, persisted. Marking the answer and unmarking a comment that is not the answer succeed and change nothing. Refusals change nothing and answer { message }, in this order: 401 when not signed in; 404 'Comment not found' when the comment is unknown or belongs to a discussion the caller cannot see (other team, someone else's draft); 403 for a caller who neither started the discussion nor is an admin; 409 'Discussion is closed'. Every comment in an answer of the API has isAnswer (boolean). GET /comments gives the answer as the first entry of page 1, before the order of the others is applied, which stays as it was. Every answer that holds a discussion has answered (boolean), list entries included. No request sets isAnswer or answered otherwise: POST /comments takes only body and discussionId from the request, and POST and PATCH /discussions ignore answered. Decided for the owner: these status codes and messages." --verification "$T $H/answers.test.ts" --assert "status codes and refusals in order, data unchanged" --assert "isAnswer and answered in every answer; the answer first across pages" --assert "POST /comments cannot set isAnswer"
ursus new behavior ANSWER-API --parent ANSWERS --link implements:API-ANSWER --title "The API keeps the answer" --expectation "The mocked API marks and unmarks answers as API-ANSWER says." --verification "$T $H/answers.test.ts" --assert "marking
... [8208 more characters]
````
<details><summary>result, 868 chars</summary>

````
created nodes/features/ANSWERS.json
created nodes/domains/DOM-ANSWER.json
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/features/REPORTS.json
created nodes/policies/POL-REPORT-PRIVATE.json
created nodes/domains/DOM-REPORT.json
created nodes/api_contracts/API-REPORT.json
created nodes/behaviors/REPORT-API.json
created nodes/behaviors/REPORT-UI.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/policies/POL-CLOSED-FROZEN.json
formatted nodes/policies/POL-ASK-FIRST.json
formatted nodes/domains/DOM-ACTIVITY.json
formatted nodes/behaviors/ACTIVITY-UI.json
formatted nodes/policies/POL-ACTIVITY-COMPLETE.json
formatted nodes/policies/POL-MUTE-SILENT.json
7 file(s) changed
ok: 0 error(s), 0 warning(s)
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
````
</details>

Spec nodes are in and `ursus check` passes. Now the code.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && python3 - <<'PY'
def sub(f,a,b,c=1):
    s=open(f).read(); assert s.count(a)>=1,(f,a); s=s.replace(a,b,c); open(f,'w').write(s)
db='testing/mocks/db.ts'
sub(db,"""    discussionId: String,
    createdAt: Date.now,
  },
  // something""","""    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  // told to the admins about a comment, in confidence
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  // something""")
open('testing/mocks/handlers/answered.ts','w').write("""import { db } from '../db';

export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;
""")
m='testing/mocks/handlers/mutes.ts'
sub(m,"import { db } from '../db';\n\n","import { db } from '../db';\n\nimport { isAnswered } from './answered';\n")
sub(m,"  muted: mutedDiscussionIds(user.id).has(discussion.id),","  muted: mutedDiscussionIds(user.id).has(discussion.id),\n  answered: isAnswered(discussion.id),")
d='testing/mocks/handlers/discussions.ts'
sub(d,"import { closedRefusal }","import { isAnswered } from './answered';\nimport { closedRefusal }")
sub(d,"          muted: muted.has(discussion.id),","          muted: muted.has(discussion.id),\n          answered: isAnswered(discussion.id),")
sub(d,"import { parsePage } from './page';\nimport { withAuthor } from './people';\nimport { recordActivity } from './record-activity';","import { parsePage } from './page';\nimport { withAuthor } from './people';\nimport { recordActivity } from './record-activity';\nimport { removeReportsOn } from './report-cleanup';")
sub(d,"        db.mute.deleteMany(ofDiscussion);\n","        db.mute.deleteMany(ofDiscussion);\n        await removeReportsOn(\n          db.comment.findMany(ofDiscussion).map((comment) => comment.id),\n        );\n")
open('testing/mocks/handlers/report-cleanup.ts','w').write("""import { db, persistDb } from '../db';

// a report goes with its comment
export const removeReportsOn = async (commentIds: string[]) => {
  db.report.deleteMany({ where: { commentId: { in: commentIds } } });
  await persistDb('report');
};
""")
c='testing/mocks/handlers/comments.ts'
sub(c,"import { recordActivity } from './record-activity';","import { recordActivity } from './record-activity';\nimport { removeReportsOn } from './report-cleanup';")
start=open(c).read()
a=start.index("      const total = db.comment.count(")
b=start.index("      return HttpResponse.json({\n        data: comments,")
start=start[:a]+"""      const all = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        })
        // the answer comes first, the others stay in their order
        .sort((a, b) => Number(b.isAnswer) - Number(a.isAnswer));

      cons
... [22939 more characters]
````
<details><summary>result, 2165 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.90s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.88s.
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
 M src/testing/mocks/handlers/mutes.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
 M ../../specgraph/nodes/domains/DOM-ACTIVITY.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
 M ../../specgraph/nodes/policies/POL-ASK-FIRST.json
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-MUTE-SILENT.json
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/api/unmark-answer.ts
?? src/features/comments/components/answer-button.tsx
?? src/features/discussions/components/answered-badge.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/answered.ts
?? src/testing/mocks/handlers/report-cleanup.ts
?? src/testing/mocks/handlers/reports.ts
?? ../../specgraph/nodes/api_contracts/API-ANSWER.json
?? ../../specgraph/nodes/api_contracts/API-REPORT.json
?? ../../specgraph/nodes/behaviors/ANSWER-API.json
?? ../../specgraph/nodes/behaviors/ANSWER-UI.json
?? ../../specgraph/nodes/behaviors/REPORT-API.json
?? ../../specgraph/nodes/behaviors/REPORT-UI.json
?? ../../specgraph/nodes/domains/DOM-ANSWER.json
?? ../../specgraph/nodes/domains/DOM-REPORT.json
?? ../../specgraph/nodes/features/ANSWERS.json
?? ../../specgraph/nodes/features/REPORTS.json
?? ../../specgraph/nodes/policies/POL-REPORT-PRIVATE.json
````
</details>

Types and lint pass. Now the tests: two for the API and three for the pages.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/__tests__/activity.test.ts | head -60; cat testing/setup-tests.ts
````
<details><summary>result, 2408 chars</summary>

````
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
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

const activity = async (query = '') =>
  (await request('GET', `/activity${query}`)).body;
const types = async () =>
  (await activity()).data.map((entry: { type: string }) => entry.type);

const team = async () => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({
    role: 'USER',
    teamId: admin.teamId,
    firstName: 'Bo',
    lastName: 'Ray',
  });
  await loginAsUser(admin);
  return { admin, member };
};

const record = (discussionId: string, actorId: string, createdAt: number) =>
  db.activity.create({
    type: 'comment_added',
    actorId,
    discussionId,
    createdAt,
  });

test('everything done in a discussion is recorded', async () => {
  const { admin, member } = await team();
  const before = Date.now();

  const { body: discussion } = await request('POST', '/discussions', {
    title: 'Summer party',
    body: 'When?',
  });
  const url = `/discussions/${discussion.id}`;
  await request('PATCH', url, { title: 'Summer party', body: 'Where?' });
  await request('PATCH', url, { title: 'Summer fest', body: 'Where?' });
import '@testing-library/jest-dom/vitest';

import { initializeDb, resetDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';

vi.mock('zustand');

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());
beforeEach(() => {
  const ResizeObserverMock = vi.fn(() => ({
    observe: vi.fn(),
    unobserve: vi.fn(),
    disconnect: vi.fn(),
  }));

  vi.stubGlobal('ResizeObserver', ResizeObserverMock);

  window.btoa = (str: string) => Buffer.from(str, 'binary').toString('base64');
  window.atob = (str: string) => Buffer.from(str, 'base64').toString('binary');

  initializeDb();
});
afterEach(() => {
  server.resetHandlers();
  resetDb();
});
````
</details>

**15. Bash** 
````
cat > testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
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

const comment = (discussionId: string, authorId: string, body: string) =>
  db.comment.create({ discussionId, authorId, body });

const setup = async (extra: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const teamId = admin.teamId;
  const starter = await createUser({ role: 'USER', teamId });
  const other = await createUser({ role: 'USER', teamId });
  const discussion = await createDiscussion({
    teamId,
    authorId: starter.id,
    ...extra,
  });
  const first = comment(discussion.id, other.id, 'first');
  const second = comment(discussion.id, other.id, 'second');
  return { admin, starter, other, discussion, first, second };
};

const marked = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .filter((c) => c.isAnswer)
    .map((c) => c.body);

const list = async (id: string) =>
  (await request('GET', `/comments?discussionId=${id}`)).body.data;

// `answered` as the single discussion and the list give it
const answered = async (id: string) => {
  const one = (await request('GET', `/discussions/${id}`)).body.data;
  const all = (await request('GET', '/discussions')).body.data;
  expect(all.find((d: { id: string }) => d.id === id).answered).toBe(
    one.answered,
  );
  return one.answered;
};

const types = async () =>
  (await request('GET', '/activity')).body.data.map(
    (entry: { type: string }) => entry.type,
  );

test('there is one answer at most, and it comes first', async () => {
  const { starter, discussion, first, second } = await setup();
  const elsewhere = await setup();
  db.comment.update({
    where: { id: { equals: elsewhere.first.id } },
    data: { isAnswer: true },
  });
  await loginAsUser(starter);
  expect(await answered(discussion.id)).toBe(false);

  const put = await request('PUT', `/comments/${second.id}/answer`);
  expect(put.status).toBe(200);
  expect(put.body).toMatchObject({ id: second.id, isAnswer: true });
  expect(put.body.authorId).toBeUndefined();
  expect(await answered(discussion.id)).toBe(true);
  expect((await list(discussion.id)).map((c: any) => c.body)).toEqual([
    'second',
    'first',
  ]);

  await request('PUT', `/comments/${second.id}/answer`);
  await request('DELETE', `/comments/${first.id}/answer`);
  expect(await types()).toEqual(['answer_marked']);

  await request('PUT', `/comments/${first.id}/answer`);
  expect(marked(discussion.id)).toEqual(['first']);
  expect(marked(el
... [20401 more characters]
````
<details><summary>result, 3759 chars</summary>

````
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper
Warning: An update to DeleteComment inside a test was not wrapped in act(...).
When testing, code that causes React state updates should be wrapped into act(...):
act(() => {
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at DeleteComment (/work/bulletproof-react/apps/react-vite/src/features/comments/components/delete-comment.tsx:13:26)
    at div
    at Authorization (/work/bulletproof-react/apps/react-vite/src/lib/authorization.tsx:46:3)
    at li
    at ul
    at CommentsList (/work/bulletproof-react/apps/react-vite/src/features/comments/components/comments-list.tsx:24:3)
    at div
    at Comments (/work/bulletproof-react/apps/react-vite/src/features/comments/components/comments.tsx:7:21)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at div
    at div
    at div
    at ContentLayout (/work/bulletproof-react/apps/react-vite/src/components/layouts/content-layout.tsx:5:26)
    at DiscussionRoute (/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/discussion.tsx:39:40)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/
... [1259 more characters]
````
</details>

**16. Bash** 
````
f=src/testing/mocks/handlers/__tests__/answers.test.ts && sed -i "1s/^/import Cookies from 'js-cookie';\n\n/; s/^import { db } from '@\/testing\/mocks\/db';/&\nimport { AUTH_COOKIE } from '@\/testing\/mocks\/utils';/; s/^  expect((await attempt(first.id))\[0\]).toBe(401);/  Cookies.remove(AUTH_COOKIE);\n&/" $f && npx prettier --write $f >/dev/null && yarn vitest run 2>&1 | grep -E '✓|✗|×|FAIL|Test Files|Tests  |Assertion|Error:' | grep -v '✓' | head -30; yarn check-types | tail -3; yarn lint | tail -10
````
<details><summary>result, 1121 chars</summary>

````
   × refusals change nothing 2844ms
 FAIL  src/testing/mocks/handlers/__tests__/answers.test.ts > refusals change nothing
AssertionError: expected [ { …(6), …(2) }, { …(6), …(2) } ] to deeply equal []
 Test Files  1 failed | 43 passed (44)
      Tests  1 failed | 179 passed (180)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.07s.
error Command failed with exit code 1.

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
  54:5  error  Avoid using multiple assertions within `waitFor` callback  testing-library/no-wait-for-multiple-assertions
  55:5  error  Avoid using multiple assertions within `waitFor` callback  testing-library/no-wait-for-multiple-assertions
  58:5  error  Avoid using multiple assertions within `waitFor` callback  testing-library/no-wait-for-multiple-assertions
  59:5  error  Avoid using multiple assertions within `waitFor` callback  testing-library/no-wait-for-multiple-assertions

✖ 4 problems (4 errors, 0 warnings)

info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**17. Bash** 
````
python3 - <<'PY'
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(f).read()
a=s.index("  expect(db.comment.getAll().filter((c) => c.isAnswer)).toEqual([]);")
b=s.index("  await loginAsUser(admin);",a)
s=s[:a]+"""  [first, closed.first, hidden.first].forEach(({ id }) =>
    expect(
      db.comment.findFirst({ where: { id: { equals: id } } })!.isAnswer,
    ).toBe(false),
  );
"""+s[b:]
open(f,'w').write(s)
f='src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx'
s=open(f).read()
a=s.index("const expectAnswer"); b=s.index("test('the one who")
s=s[:a]+"""const expectAnswer = async (body: string) => {
  // the badge comes before the text of the comment
  await waitFor(
    () =>
      expect(items()[0]).toHaveTextContent(new RegExp(`Answer.*${body}`)),
    wait,
  );
  const [first, second] = items();
  expect(
    within(first).getByRole('button', { name: 'Unmark answer' }),
  ).toBeInTheDocument();
  expect(within(second).queryByText('Answer')).not.toBeInTheDocument();
  expect(buttons('Mark as answer')).toHaveLength(1);
};

"""+s[b:]
open(f,'w').write(s)
PY
npx prettier --write "src/**/__tests__/*.{ts,tsx}" >/dev/null; yarn vitest run 2>&1 | grep -E '×|FAIL|Test Files|Tests  |Assertion|Error:' | head -30; yarn check-types | tail -3; yarn lint | tail -10; ls e2e/tests playwright.config.ts; cat playwright.config.ts e2e/tests/smoke.spec.ts
````
<details><summary>result, 5318 chars</summary>

````
 Test Files  44 passed (44)
      Tests  180 passed (180)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.89s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.88s.
playwright.config.ts

e2e/tests:
auth.setup.ts
drafts.spec.ts
profile.spec.ts
smoke.spec.ts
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

  await page.getByRole('button', { name: 'Create Discussion' }).click()
... [2818 more characters]
````
</details>

**18. Bash** 
````
grep -n -B3 -A30 'NODE_ENV\|initializeDb\|stored' src/testing/mocks/handlers/__tests__/activity.test.ts | head -50; tail -40 src/app/routes/app/__tests__/activity.test.tsx; (timeout 200 yarn playwright test smoke drafts profile --reporter=line 2>&1 | tail -30)
````
<details><summary>result, 3202 chars</summary>

````
251-  expect(JSON.stringify(data)).not.toContain(member.id);
252-});
253-
254:test('entries are stored with the mock data', async () => {
255-  const { admin } = await team();
256-  // persisting is switched off under test
257:  vi.stubEnv('NODE_ENV', 'development');
258-  const { body } = await request('POST', '/discussions', {
259-    title: 'Stored',
260-    body: 'b',
261-  });
262-  vi.unstubAllEnvs();
263-
264:  const stored = JSON.parse(window.localStorage.getItem('msw-db')!);
265:  expect(stored.activity).toContainEqual(
266-    expect.objectContaining({ discussionId: body.id, actorId: admin.id }),
267-  );
268-});
  const { user, record } = await setup();
  record('comment_added');

  const { router } = await render(user, `${PATH}?page=7`);

  await screen.findByRole('list', { name: 'activity' }, wait);
  expect(router.state.location.search).toBe('');
});

test('says when there is nothing', async () => {
  const { user } = await setup();
  await render(user);

  expect(
    await screen.findByText('No activity yet', {}, wait),
  ).toBeInTheDocument();
});

test('shows what has happened since, when opened again', async () => {
  const { user, record } = await setup();
  record('discussion_created');
  const { router } = await render(user);
  await screen.findByRole('list', { name: 'activity' }, wait);

  record('comment_added', OLD + 60_000);
  await router.navigate(PATH);

  await waitFor(() => expect(items()).toHaveLength(2), wait);
});

test.each(['ADMIN', 'USER'])(
  'the navigation leads a %s to the page',
  async (role) => {
    const { user } = await setup(role);
    await renderApp(<DashboardLayout>content</DashboardLayout>, { user });

    const links = await screen.findAllByRole('link', { name: 'Activity' });
    expect(links[0]).toHaveAttribute('href', PATH);
  },
);
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test smoke drafts profile --reporter=line

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download
... [702 more characters]
````
</details>

**19. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor, repo/workstation:** `yarn playwright test` fails: the repo's Playwright wants chromium_headless_shell-1217, which is not installed. Wanted the preinstalled Chromium to be picked up. Used a temporary config with `launchOptions.executablePath=/opt/pw-browsers/chromium` (not committed).
EOF
cd /work/bulletproof-react/apps/react-vite
cat > pw-tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: {
      ...p.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
});
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('answer and reports in a browser', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Tmp question');
  await page.getByLabel('Body').fill('b');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'View' }).first().click();
  for (const body of ['one', 'two']) {
    await page.getByRole('button', { name: 'Create Comment' }).click();
    await page.getByLabel('Body').fill(body);
    await page.getByRole('button', { name: 'Submit' }).click();
    await expect(page.getByRole('listitem').getByText(body)).toBeVisible();
  }
  await page.getByRole('button', { name: 'Mark as answer' }).nth(1).click();
  await expect(page.getByRole('list', { name: 'comments' }).getByRole('listitem').first()).toContainText(/Answer.*two/);
  await page.reload();
  await expect(page.getByRole('button', { name: 'Unmark answer' })).toBeVisible();
  await page.screenshot({ path: '/tmp/discussion.png', fullPage: true });
  await page.getByRole('link', { name: 'Reports' }).click();
  await expect(page.getByText('No Entries Found')).toBeVisible();
});
EOF
timeout 250 npx playwright test -c pw-tmp.config.ts --reporter=line 2>&1 | tail -30; git status --short | grep -v 'src/\|specgraph'
````
<details><summary>result, 740 chars</summary>

````
Running 5 tests using 2 workers

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [chromium] › e2e/tests/drafts.spec.ts:3:1 › drafts, and typed text survives wrong clicks
[1A[2K[3/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[4/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[5/5] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › answer and reports in a browser
[1A[2K  5 passed (37.1s)
?? e2e/tests/zz-tmp.spec.ts
?? pw-tmp.config.ts
````
</details>

**20. Read** 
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

**21. Bash** 
````
rm -rf pw-tmp.config.ts e2e/tests/zz-tmp.spec.ts test-results playwright-report && python3 - <<'PY'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/app/routes/app/__tests__/activity.test.tsx'
open(f,'a').write("""
test('marking and unmarking an answer are worded', async () => {
  const { user, record } = await setup();
  record('answer_marked');
  record('answer_unmarked', OLD + 60_000);
  await render(user);

  await screen.findByRole('list', { name: 'activity' }, wait);
  expect(items()[0]).toHaveTextContent(' unmarked the answer on ');
  expect(items()[1]).toHaveTextContent(' marked an answer on ');
});
""")
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
open(f,'a').write("""
test('reports of a muted discussion are listed too', async () => {
  const { admin, reporter, discussion, comment } = await setup();
  await loginAsUser(reporter);
  await report(comment.id);
  await loginAsUser(admin);
  await request('PUT', `/discussions/${discussion.id}/mute`);
  expect(await reports()).toHaveLength(1);
});

test('reports and their removal are stored with the mock data', async () => {
  const { admin, reporter, comment } = await setup();
  await loginAsUser(reporter);
  const stored = () =>
    JSON.parse(window.localStorage.getItem('msw-db')!).report.map(
      (r: { id: string }) => r.id,
    );
  // persisting is switched off under test
  vi.stubEnv('NODE_ENV', 'development');
  const { body } = await report(comment.id);
  expect(stored()).toContain(body.id);
  await loginAsUser(admin);
  await request('DELETE', `/reports/${body.id}`);
  expect(stored()).not.toContain(body.id);
  vi.unstubAllEnvs();
});
""")
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
open(f,'a').write("""
test('the mark is stored with the mock data', async () => {
  const { admin, first } = await setup();
  await loginAsUser(admin);
  // persisting is switched off under test
  vi.stubEnv('NODE_ENV', 'development');
  await request('PUT', `/comments/${first.id}/answer`);
  vi.unstubAllEnvs();
  const stored = JSON.parse(window.localStorage.getItem('msw-db')!);
  expect(stored.comment).toContainEqual(
    expect.objectContaining({ id: first.id, isAnswer: true }),
  );
});
""")
f='src/app/routes/app/__tests__/reports.test.tsx'
open(f,'a').write("""
test('the list is fetched anew each time the page is opened', async () => {
  const { user } = await setup('ADMIN');
  const { router } = await renderApp(<ReportsRoute />, {
    user,
    path: '/app/reports',
    url: '/app/reports',
  });
  await screen.findByText('spam', {}, wait);

  await act(() => router.navigate('/'));
  await waitFor(() =>
    expect(screen.queryByText('spam')).not.toBeInTheDocument(),
  );
  // somebody else is done with it
  db.report.deleteMany({ where: { reason: { equals: 'spam' } } });
  await act(() => router.navigate('/app/reports'));
  // not even for a moment from what was loaded before
  expect(screen.queryByText('spam')).not.toBe
... [4624 more characters]
````
<details><summary>result, 410 chars</summary>

````
 Test Files  7 passed (7)
      Tests  37 passed (37)
SURVIVED src/testing/mocks/handlers/reports.ts '.sort((a, b) => b.createdAt - a.createdAt)' -> ''
NOMATCH src/features/comments/components/comments-list.tsx     !isClosed &&

done 36
 specgraph/nodes/policies/POL-CLOSED-FROZEN.json    |  2 +-
 specgraph/nodes/policies/POL-MUTE-SILENT.json      |  2 +-
 25 files changed, 274 insertions(+), 38 deletions(-)
````
</details>

**22. Bash** 
````
grep -n -A3 'canMarkAnswer =' src/features/comments/components/comments-list.tsx; cat >> src/testing/mocks/handlers/__tests__/reports.test.ts <<'EOF'

test('reports are ordered by their time, not by when they were stored', async () => {
  const { admin, reporter, comment } = await setup();
  [2000, 3000, 1000].forEach((createdAt) =>
    db.report.create({
      commentId: comment.id,
      reporterId: reporter.id,
      reason: String(createdAt),
      createdAt,
    }),
  );
  await loginAsUser(admin);
  expect((await reports()).map((r: any) => r.reason)).toEqual([
    '3000',
    '2000',
    '1000',
  ]);
});
EOF
npx prettier --write "src/**/__tests__/*.{ts,tsx}" >/dev/null
````
<details><summary>result, 137 chars</summary>

````
39:  const canMarkAnswer =
40-    !isClosed && POLICIES['comment:answer'](user.data as User, discussion);
41-
42-  if (!comments?.length)
````
</details>

**23. Bash** 
````
python3 - <<'PY'
s=open('/tmp/mut.py').read()
a=s.index("M=["); b=s.index("]\nfor f,a,b,t")
s=s[:a]+"""M=[
 (r,".sort((a, b) => b.createdAt - a.createdAt)","",R),
 (CT,"!isClosed && ","",UA),
"""+s[b:]
open('/tmp/mut2.py','w').write(s)
PY
python3 /tmp/mut2.py; git status --short | grep -c .
python3 - <<'PY'
import json,glob,os
os.chdir('../..')
T='cd apps/react-vite && yarn vitest run '
H='src/testing/mocks/handlers/__tests__/'
R='src/app/routes/app/'
def add(i,files,asserts):
    p=glob.glob(f'specgraph/nodes/*/{i}.json')[0]
    n=json.load(open(p))
    v=n['verification']
    v=[{'command':x,'asserts':[]} if isinstance(x,str) else x for x in v]
    e={'command':T+files,'asserts':asserts}
    n['verification']=v+[e]
    for x in n['verification']:
        if not x['asserts']: del x['asserts']
    json.dump(n,open(p,'w'),indent=2)
add('POL-CLOSED-FROZEN',H+'answers.test.ts',['the answer of a closed discussion cannot be set or removed (409)'])
add('POL-DRAFT-PRIVATE',H+'answers.test.ts '+H+'reports.test.ts',["marking and reporting a comment of someone else's draft are answered like a missing comment"])
add('POL-ACTIVITY-COMPLETE',H+'answers.test.ts',['marking and unmarking an answer record an entry, repeating them none'])
add('DOM-ACTIVITY',H+'answers.test.ts',['answer_marked and answer_unmarked, one entry when an answer replaces another'])
add('ACTIVITY-UI',R+'__tests__/activity.test.tsx',['the wording for marking and unmarking an answer'])
add('POL-FORMER',H+'reports.test.ts',['reportedBy and commentAuthor of people who left are Former member'])
add('POL-MUTE-SILENT',H+'reports.test.ts',['the reports of a muted discussion are still listed'])
add('POL-ASK-FIRST',R+'__tests__/reports.test.tsx',['Done asks first; Cancel keeps the report'])
add('API-DISC-LIST',H+'answers.test.ts',['list entries have answered as the single discussion has it'])
def set_(i,files,extra):
    p=glob.glob(f'specgraph/nodes/*/{i}.json')[0]
    n=json.load(open(p)); n['verification'][0]['asserts']+=extra; json.dump(n,open(p,'w'),indent=2)
set_('REPORT-API','',['the report and its removal are stored with the mock data'])
set_('ANSWER-API','',['the mark is stored with the mock data'])
set_('API-REPORT','',['ordered by the time of reporting'])
set_('REPORT-UI','',['the list is fetched anew when the page is opened again; reporting is offered on a closed discussion'])
PY
cd ../..; ursus fmt >/dev/null; ursus check --strict; ursus affected --since HEAD; ursus context ANSWER-UI ANSWER-API REPORT-UI REPORT-API --checks
````
<details><summary>result, 4435 chars</summary>

````
done 2
50
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, POL-CLOSED-FROZEN, POL-ASK-FIRST, DOM-ACTIVITY, ACTIVITY-UI, POL-ACTIVITY-COMPLETE, POL-MUTE-SILENT, ANSWERS, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORTS, POL-REPORT-PRIVATE, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: APP, POL-DRAFT-PRIVATE, POL-FORMER

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
API-ACTIVITY	GET /activity	via DOM-ACTIVITY
ACTIVITY-API	The API records and lists activity	via DOM-ACTIVITY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED-FROZEN	A closed discussion does not change	binds 46 nodes
POL-ASK-FIRST	What cannot be taken back asks first	binds 46 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion shows in the activity	binds 46 nodes
POL-MUTE-SILENT	A muted discussion does not make itself heard	binds 46 nodes
POL-REPORT-PRIVATE	A report is confidential	binds 46 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
  for ANSWER-UI
  - buttons for the author of the discussion and admins only, none when closed
  - the answer moves first and carries Answer; marking another replaces it; Unmark removes it; no success message
  - Answered in the row, current after marking
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts
  for ANSWER-API, POL-CLOSED-FROZEN, POL-ACTIVITY-COMPLETE, API-ANSWER, DOM-ANSWER
  - marking replaces the former answer of this discussion only
  - the mark is stored with the mock data
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-report.test.tsx src/app/routes/app/__tests__/reports.test.tsx
  for REPORT-UI
  - Report on others' comments only; the form asks for a reason, keeps typed text, sends without a success message
  - admin sees all five facts, Done asks first and removes; non-admins have no navigation item and no list
  - the list is fetched anew when the page is opened again; reportin
... [1935 more characters]
````
</details>

**24. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- **minor, graph vs. request:** POL-ACTIVITY-COMPLETE says everything done in a discussion is recorded; the request says nobody but the admins learns of a report. Narrowed the rule for reports (listed under Open decisions in the commit).
- **minor, graph ambiguity:** POL-ASK-FIRST vs. the requested flows: unclear whether "Done" and "Send report" must ask first. Guessed: "Done" asks (a removed report cannot be restored), "Send report" does not.
- **minor, graph ambiguity:** unclear whether the Reports page counts as "pointing out what is new" (POL-MUTE-SILENT). Guessed no: it lists muted discussions' reports too, and the rule now says so.
- **minor, repo (pre-existing, not changed):** the mocked `GET /comments` and `DELETE /comments/:id` do not check the caller's team; a comment's date and author are shown only to those who may delete it.
EOF
(cd apps/react-vite && yarn vitest run 2>&1 | grep -E '×|Test Files|Tests  '; yarn check-types | tail -2; yarn lint | tail -5; npx prettier --check src | tail -3)
ursus fmt --check; ursus check --strict; rm -f /tmp/mut*.py /tmp/g.sh
git add -A; git status --short | grep -v ' src\|apps/react-vite/src\|specgraph'
git commit -q -F - <<'EOF'
feat(react-vite): mark a comment as the answer, report comments

The person who started a discussion, and admins, can mark one comment as
its answer; the list says Answered. Everyone can report somebody else's
comment; admins see and remove the open reports on the page Reports.

Open decisions:
- Reports are not recorded in the activity: POL-ACTIVITY-COMPLETE and DOM-ACTIVITY now except them (old: only drafts, pins, own muting, deleting a discussion) (POL-ACTIVITY-COMPLETE)
- Reports of muted discussions are listed; POL-MUTE-SILENT now says the Reports page is not news (POL-MUTE-SILENT)
- Marking and unmarking are activity entries (answer_marked, answer_unmarked); alternative: none (DOM-ACTIVITY)
- A closed discussion's answer cannot be changed; its comments can still be reported and reports removed (DOM-ANSWER, POL-CLOSED-FROZEN)
- "Done" asks first; "Send report", marking and unmarking do not (POL-ASK-FIRST, DOM-REPORT, DOM-ANSWER)
- The starter of a discussion may mark their own comment (DOM-ANSWER)
- The same person may report a comment again; alternative: one open report each (DOM-REPORT)
- Admins also see reports on their own comments and their own reports (DOM-REPORT)
- Status codes, messages, refusal order; reports newest first, not paged (API-ANSWER, API-REPORT)
- Each report links to its discussion with "View" (REPORT-UI)
EOF
git log --oneline | head -1; ursus sync --code apps/react-vite/src --code apps/react-vite/e2e; git status --short
````
<details><summary>result, 453 chars</summary>

````
 Test Files  44 passed (44)
      Tests  186 passed (186)
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.64s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 9.67s.
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
Checking formatting...
ok: 0 error(s), 0 warning(s)
228c256 feat(react-vite): mark a comment as the answer, report comments
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Both features are built in `apps/react-vite`, including the mocked API, and committed as one commit (`228c256`) with the matching spec graph changes.

**What you get**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment as the answer. The answer is shown first with "Answer", and the list shows "Answered".
- **Reports:** anyone can report someone else's comment with a reason. Admins see open reports at `/app/reports`, with a "View" link to the discussion, and can clear them with "Done". Reports disappear when their comment or discussion is deleted.
- **A fix on the way:** `POST /comments` used to accept any field the client sent, which would have let anyone set `isAnswer`. It now takes only the text and the discussion.

**Decisions for you to check**
- **Activity:** reporting and clearing a report are not recorded, because the activity page would reveal the report. This adds an exception to the "everything done in a discussion is recorded" rule. Marking and unmarking an answer are recorded.
- **Muted discussions:** their reports still appear on the Reports page, so admins don't miss them. I added that to the muting rule.
- **Confirmation:** "Done" asks first, since a removed report can't be restored. "Send report" and marking don't.
- **Closed discussions:** the answer can't be changed, but comments can still be reported.
- **Repeat reports:** the same person can report a comment more than once, and each report is listed.
- **Own content:** you can mark your own comment as the answer, and admins see reports about their own comments.

The commit message lists these and the remaining choices, such as status codes and report ordering.

**Checks**
- **Tests, types and lint:** all 186 tests pass, and `yarn check-types` and `yarn lint` are clean.
- **Formatting:** Prettier flags only `src/index.css`, which I didn't change.
- **Tests catch breakage:** I broke the key rules in the code on purpose, and each break made a test fail once I'd closed two gaps.
- **Browser:** the three existing Playwright tests and a temporary one for the new flows passed. They needed a temporary config pointing at the preinstalled Chromium.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean.

**Existing problems I noticed and left alone**
- The mocked API doesn't check the team when listing or deleting comments, so an admin of another team could delete one, and its reports with it. I'd fix this next.
- A comment's author and date are shown only to people who may delete it. Members therefore can't see who wrote the comment they are reporting.

The work log is in `/work/handoff/worklog.md`.
