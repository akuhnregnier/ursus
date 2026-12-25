# 3 / s4


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . .claude/skills specgraph /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16291 chars</summary>

````
6bfdc02 feat(react-vite): activity page, muting, Today/Yesterday times
b033757 feat(react-vite): close discussions, confirm publishing, comment counts, former members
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown
... [13791 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/cli.md | head -150; cd apps/react-vite; ls -R src e2e | grep -v node_modules; cat package.json
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/579cc971-9d5b-4e7d-a935-ea1377c110cb/tool-results/buse5ixbx.txt

Preview (first 2KB):
# Nodes

APP [feature]: Team discussion app (apps/react-vite)
  ACT [feature]: Activity
    ACT-API [behavior]: The mocked API records and lists activity
    ACT-UI [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    DOM-ACT [domain]: Activity entry
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    CLOSE [feature]: Closed discussions
      API-DISC-CLOSE [api_contract]: Close and reopen endpoints
      CLOSE-API [behavior]: The mocked API closes and reopens, and protects closed discussions
      CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
      DOM-DISC-CLOSE [domain]: Closed discussion
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: The list shows the number of comments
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react && ursus context --outline > /tmp/outline.txt; head -c 15000 /tmp/outline.txt
````
<details><summary>result, 14574 chars</summary>

````
# Nodes

APP [feature]: Team discussion app (apps/react-vite)
  ACT [feature]: Activity
    ACT-API [behavior]: The mocked API records and lists activity
    ACT-UI [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    DOM-ACT [domain]: Activity entry
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    CLOSE [feature]: Closed discussions
      API-DISC-CLOSE [api_contract]: Close and reopen endpoints
      CLOSE-API [behavior]: The mocked API closes and reopens, and protects closed discussions
      CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
      DOM-DISC-CLOSE [domain]: Closed discussion
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: The list shows the number of comments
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
  MUTE [feature]: Muting
    API-MUTE [api_contract]: Mute and unmute endpoints
    MUTE-API [behavior]: The mocked API remembers who muted what
    MUTE-UI [behavior]: Mute and Unmute on the discussion page
  PEOPLE [feature]: People who left the team
    FORMER-MEMBER [behavior]: What a removed person wrote stays, named Former member

# Rules that bind them

## POL-DRAFT-PRIVATE [polic
... [12074 more characters]
````
</details>

**4. Bash** 
````
tail -c +15000 /tmp/outline.txt
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls -R src e2e; cat package.json
````
<details><summary>result, 9257 chars</summary>

````
e2e:
tests

e2e/tests:
activity.spec.ts
auth.setup.ts
close.spec.ts
drafts.spec.ts
profile.spec.ts
smoke.spec.ts

src:
app
assets
components
config
features
hooks
index.css
lib
main.tsx
testing
types
utils
vite-env.d.ts

src/app:
index.tsx
provider.tsx
router.tsx
routes

src/app/routes:
app
auth
landing.tsx
not-found.tsx

src/app/routes/app:
__tests__
activity.tsx
dashboard.tsx
discussions
profile.tsx
root.tsx
users.tsx

src/app/routes/app/__tests__:
activity.test.tsx
forms-discard.test.tsx
times.test.tsx

src/app/routes/app/discussions:
__tests__
discussion.tsx
discussions.tsx

src/app/routes/app/discussions/__tests__:
discussion-close.test.tsx
discussion-mute.test.tsx
discussion.test.tsx
discussions-comment-count.test.tsx
discussions-draft.test.tsx
discussions-empty.test.tsx
discussions-fresh.test.tsx
discussions-links.test.tsx
discussions-page.tsx
discussions-pin.test.tsx
discussions-search.test.tsx
discussions-sort.test.tsx
discussions.test.tsx
former-member.test.tsx

src/app/routes/auth:
login.tsx
register.tsx

src/assets:
logo.svg

src/components:
errors
layouts
seo
ui

src/components/errors:
main.tsx

src/components/layouts:
auth-layout.tsx
content-layout.tsx
dashboard-layout.tsx
index.ts

src/components/seo:
__tests__
head.tsx
index.ts

src/components/seo/__tests__:
head.test.tsx

src/components/ui:
button
date-time
dialog
drawer
dropdown
form
link
md-preview
notifications
spinner
table

src/components/ui/button:
button.stories.tsx
button.tsx
index.ts

src/components/ui/date-time:
__tests__
date-time.tsx
index.ts

src/components/ui/date-time/__tests__:
date-time.test.tsx

src/components/ui/dialog:
__tests__
confirmation-dialog
dialog.stories.tsx
dialog.tsx
index.ts

src/components/ui/dialog/__tests__:
dialog.test.tsx

src/components/ui/dialog/confirmation-dialog:
__tests__
confirmation-dialog.stories.tsx
confirmation-dialog.tsx
index.ts

src/components/ui/dialog/confirmation-dialog/__tests__:
confirmation-dialog.test.tsx

src/components/ui/drawer:
__tests__
drawer.stories.tsx
drawer.tsx
index.ts

src/components/ui/drawer/__tests__:
drawer.test.tsx

src/components/ui/dropdown:
dropdown.stories.tsx
dropdown.tsx
index.ts

src/components/ui/form:
__tests__
discard-dialog.tsx
error.tsx
field-wrapper.tsx
form-drawer.tsx
form-guard.ts
form.stories.tsx
form.tsx
index.ts
input.tsx
label.tsx
select.tsx
switch.tsx
textarea.tsx

src/components/ui/form/__tests__:
form.test.tsx

src/components/ui/link:
index.ts
link.stories.tsx
link.tsx

src/components/ui/md-pre
... [6757 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react && ursus context DOM-DISC-CLOSE CLOSE-API CLOSE-UI DOM-ACT API-ACT ACT-API ACT-UI FORMER-MEMBER DISC-COMMENT-COUNT DOM-DISC-DRAFT DRAFT-API --rule-titles
````
<details><summary>result, 10859 chars</summary>

````
# DOM-DISC-CLOSE [domain]: Closed discussion

A published discussion is open or closed (`closed: boolean`), open when created. Only an ADMIN of its team closes and reopens it; closing does not ask first, since it can be reopened. What a closed discussion allows is in POL-CLOSED. Decided for the owner: a draft cannot be closed, because it is not yet a record of anything, so there is never a closed draft to publish.

Rules: the shared ones
In: CLOSE
Depends on: DOM-DISC-DRAFT

# CLOSE-API [behavior]: The mocked API closes and reopens, and protects closed discussions

The mocked API closes and reopens discussions as the contract says and refuses every change to what a closed one holds.

Rules: the shared ones
In: CLOSE
Implements: API-DISC-CLOSE, DOM-DISC-CLOSE

# CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed

On a published discussion's page an admin has `Close discussion` while it is open and `Reopen discussion` while it is closed; others have neither. A closed discussion's list row has the word Closed. After closing or reopening, page and list are current. If the discussion turns out to have been closed meanwhile, the refusal is shown and the page stops offering changes; a form that is open then stays open with what was typed.
Constraints:
- Every comment shows its date and author to everyone who sees it, also where they cannot delete it.

Rules: the shared ones
In: CLOSE
Depends on: CLOSE-API

# DOM-ACT [domain]: Activity entry

An entry records that one person did one thing in one discussion at one time. Types: `discussion_created` (also publishing a draft, at the time of publishing), `discussion_edited` (title or text differ afterwards), `discussion_pinned`, `discussion_unpinned`, `discussion_closed`, `discussion_reopened`, `comment_added`, `comment_deleted` (by whoever deleted it). Actor and discussion title are named as they are when read, not as they were. A team reads the entries of its own discussions only. Decided for the owner: pinning and unpinning are entries too, though the request listed no type for them. Decided for the owner: one's own actions are in one's own activity.

Rules: the shared ones
In: ACT

# API-ACT [api_contract]: GET /activity

GET {API_URL}/activity?page=N answers 200 with `{ data: Activity[], meta: { page, total, totalPages } }` for the caller: the entries of DOM-ACT, newest first, 20 per page. Activity is `{ id, type, actorName, discussionId, discussionTitle, createdAt }`; actorName is firs
... [8359 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/utils.ts testing/mocks/handlers/{comments,index,activity,users}.ts types/api.ts
````
<details><summary>result, 19277 chars</summary>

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
  Object.entries(db
... [16777 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/*.ts* app/routes/app/discussions/discussion.tsx app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx
````
<details><summary>result, 23895 chars</summary>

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
      // the lists show how many comments there are
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    onError: (...args) => {
      // it may have been closed meanwhile: then nothing is offered any more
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
      // the lists show how many comments there are
      q
... [21395 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts features/discussions/components/{discussions-list,close-discussion}.tsx components/ui/form/form-drawer.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx lib/authorization.tsx
````
<details><summary>result, 27407 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  toDiscussionAnswer,
  discussionClosed,
  canSeeDiscussion,
  findVisibleDiscussion,
  recordActivity,
  parsePage,
  isMuted,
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
      return HttpResponse.json(toDiscussionAnswer(discussion, user.id));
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
        { message: `You can pin at most ${MAX_PINNED} discussi
... [24907 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts testing/mocks/handlers/__tests__/request.ts; cat app/routes/app/discussions/__tests__/discussion-close.test.tsx | head -120; cat testing/mocks/handlers/__tests__/discussions-close.test.ts | head -70
````
<details><summary>result, 10129 chars</summary>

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
... [7629 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/activity.tsx features/activity/components/activity-list.tsx features/activity/api/get-activity.ts app/routes/app/users.tsx lib/api-client.ts lib/react-query.ts components/ui/table/table.tsx features/discussions/api/close-discussion.ts app/routes/app/root.tsx components/ui/form/form.tsx components/ui/form/discard-dialog.tsx; cat ../../../specgraph/graph.json | head -60; ls ../../../specgraph/nodes | head; cat ../../../specgraph/nodes/CLOSE*UI*; cat ../mock-server.ts ../e2e/tests/close.spec.ts
````
<details><summary>result, 23318 chars</summary>

````
import { QueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getActivityQueryOptions } from '@/features/activity/api/get-activity';
import { ActivityList } from '@/features/activity/components/activity-list';
import { parseActivityPage } from '@/features/activity/utils/page-param';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const page = parseActivityPage(new URL(request.url).searchParams);
    return queryClient.fetchQuery(getActivityQueryOptions(page));
  };

const ActivityRoute = () => {
  return (
    <ContentLayout title="Activity">
      <ActivityList />
    </ContentLayout>
  );
};

export default ActivityRoute;
import { Navigate, useSearchParams } from 'react-router';

import { DateTime } from '@/components/ui/date-time';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/types/api';

import { useActivity } from '../api/get-activity';
import { parseActivityPage } from '../utils/page-param';

const DEEDS: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  discussion_pinned: 'pinned',
  discussion_unpinned: 'unpinned',
  discussion_closed: 'closed',
  discussion_reopened: 'reopened',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
};

export const ActivityList = () => {
  const [searchParams] = useSearchParams();
  const page = parseActivityPage(searchParams);
  const activityQuery = useActivity({ page });

  const entries = activityQuery.data?.data;
  const meta = activityQuery.data?.meta;
  // e.g. after muting, the address may point behind the last page
  const lastPage = Math.max(meta?.totalPages ?? 1, 1);
  const isPastEnd = !!meta && page > lastPage;

  if (activityQuery.isLoading || (isPastEnd && activityQuery.isFetching)) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  if (!entries || !meta) return null;

  if (isPastEnd) {
    return (
      <Navigate
        to={{ search: lastPage === 1 ? '' : `?page=${lastPage}` }}
        replace
      />
    );
  }

  if (!entries.length) {
    return (
      <div className="flex h-40 
... [20818 more characters]
````
</details>

I've read the existing rules and code. Next I'm writing the two features into the spec graph, including where they collide with existing rules (confirmation, closed discussions, muting, activity).


**12. Bash** 
````
cd /work/bulletproof-react && ursus show CLOSE-API --checks; ursus show CLOSE-UI --checks; ursus show POL-CONFIRM POL-CLOSED POL-MUTED POL-ACTIVITY POL-UNSAVED --checks | head -60
````
<details><summary>result, 3149 chars</summary>

````
# CLOSE-API [behavior]: The mocked API closes and reopens, and protects closed discussions

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  - answers as API-DISC-CLOSE says
  - open discussions can still be edited and commented, also after reopening
# CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
  - admins close and reopen, others are not offered it, a draft has no button
  - the list row says Closed only while closed
  - after a 409 the typed text is still there and the offers are gone
cd apps/react-vite && yarn playwright test close.spec.ts
  - in a browser: publishing asks first, and a closed discussion offers no changes and says Closed in the list
# POL-CONFIRM [policy]: What cannot be taken back asks first

cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  - Publish opens a dialog with Cancel and Publish; Cancel leaves the draft, only the dialog's Publish publishes

# POL-CLOSED [policy]: Nothing in a closed discussion changes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
  - edit, new comment and comment deletion of a closed discussion get 409 Discussion is closed, for admins and for the comment's author, and change nothing
  - deleting, pinning and unpinning a closed discussion still work
  - the page of a closed discussion offers no Update Discussion, Create Comment or Delete Comment
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts
  - a closed discussion can be muted and unmuted

# POL-MUTED [policy]: A muted discussion does not make itself heard

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts src/testing/mocks/handlers/__tests__/activity.test.ts
  - the muting person's activity and its totals leave the discussion out; other people's do not
  - unmuting brings the entries back
  - the discussion list is the same with and without the mute

# POL-ACTIVITY [policy]: Whatever anybody does in a discussion is in the activity

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  - every write on a discussion or what is in it leaves exactly one entry of its type
  - r
... [649 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/graph.sh <<'EOF'
set -e
cd /work/bulletproof-react
T="cd apps/react-vite && yarn vitest run"
AH=src/testing/mocks/handlers/__tests__/answers.test.ts
AU=src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
RH=src/testing/mocks/handlers/__tests__/reports.test.ts
RU=src/app/routes/app/__tests__/reports.test.tsx

ursus new feature ANSWER --parent APP --title "Answers" --text "Many discussions are questions: the comment that answers one can be marked and is read first."
ursus new domain DOM-ANSWER --parent ANSWER --title "Answer of a discussion" \
 --text "A discussion has at most one answer, one of its own comments; marking another one replaces it. The person who started the discussion and the admins of its team mark and unmark it; nobody else does. A discussion is answered while it has an answer: deleting the answer comment leaves it unanswered. Marking is undone by unmarking, so neither asks first." \
 --link depends_on:DOM-DISC-CLOSE \
 --verification "$T $AH" --assert "one answer at most, a second mark replaces the first" --assert "the author of the discussion and admins may, others may not" --assert "deleting the answer comment leaves the discussion unanswered"
ursus new api_contract API-ANSWER --parent ANSWER --title "Mark and unmark the answer" \
 --text 'PUT {API_URL}/comments/:commentId/answer marks and DELETE on the same URL unmarks; no body; 200 with the comment, persisted. Marking the answer and unmarking a comment that is not the answer succeed and change nothing. Refusals leave the data unchanged and answer `{ message }`, checked in this order: 401 when not signed in; 404 `Comment not found` when there is no such comment in a discussion the caller can see; 403 for somebody who is neither the author of the discussion nor an admin; 409 `Discussion is closed`. Every answer that carries a comment has `isAnswer: boolean`, every answer that carries a discussion has `answered: boolean`. GET {API_URL}/comments puts the answer first, ahead of the other comments in their usual order, before cutting into pages.' \
 --link implements:DOM-ANSWER \
 --verification "$T $AH" --assert "status codes, messages and their order" --assert "isAnswer and answered in every answer" --assert "the answer is first on page 1, also when it would be on a later page"
ursus new behavior ANSWER-API --parent ANSWER --title "The mocked API marks answers" \
 --text "The mocked API marks and unmarks answers as the contract says." --link implements:API-ANSWER --link implements:DOM-ANSWER \
 --verification "$T $AH" --assert "answers as API-ANSWER says"
ursus new behavior ANSWER-UI --parent ANSWER --title "Mark as answer on the page; the list says Answered" \
 --text 'On the discussion page the author of the discussion and admins have `Mark as answer` at each comment that is not the answer and `Unmark answer` at the one that is; others have neither, and nobody has them while the discussion is closed. The answer is the first comment and carries the word
... [6238 more characters]
````
<details><summary>result, 4399 chars</summary>

````
created nodes/features/ANSWER.json
created nodes/domains/DOM-ANSWER.json
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/features/REPORT.json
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
linked
linked
ok: 0 error(s), 0 warning(s)
Changed: POL-CLOSED, POL-CONFIRM, API-DISC-CLOSE, POL-ACTIVITY, POL-MUTED, DOM-ACT, ANSWER, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORT, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
CLOSE-API	The mocked API closes and reopens, and protects closed discussions	via API-DISC-CLOSE
ACT-API	The mocked API records and lists activity	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED	Nothing in a closed discussion changes	binds 36 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 36 nodes
POL-ACTIVITY	Whatever anybody does in a discussion is in the activity	binds 36 nodes
POL-MUTED	A muted discussion does not make itself heard	binds 36 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

POL-CLOSED [policy]: Nothing in a closed discussion changes (constrains APP, constrains CLOSE)
POL-CONFIRM [policy]: What cannot be taken back asks first (constrains APP, constrains DRAFT)
API-DISC-CLOSE [api_contract]: Close and reopen endpoints (in CLOSE, depends_on DOM-DISC-DRAFT, implements DOM-DISC-CLOSE)
POL-ACTIVITY [policy]: Whatever anybody does in a discussion is in the activity (constrains APP)
POL-MUTED [policy]: A muted discussion does not make itself heard (constrains APP)
DOM-ACT [domain]: Activity entry (in ACT, depends_on DOM-ANSWER, depends_on DOM-REPORT)
ANSWER [feature]: Answers (in APP)
DOM-ANSWER [domain]: Answer of a discussion (in ANSWER, depends_on DOM-DISC-CLOSE)
API-ANSWER [api_contract]: Mark and unmark the answer (in ANSWER, implements DOM-ANSWER)
ANSWER-API [behavior]: The mocked API marks answers (in ANSWER, implements API-ANSWER, implements D
... [1899 more characters]
````
</details>

**14. Bash** 
````
ursus link POL-DISC-CODE constrains ANSWER && ursus link POL-DISC-CODE constrains REPORT && cd apps/react-vite && python3 -I - <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f,old)
    s=s.replace(old,new,count)
    open(f,'w').write(s)
db='src/testing/mocks/db.ts'
sub(db,"""    closed: Boolean,
    createdAt""","""    closed: Boolean,
    // the comment marked as the answer, empty for none
    answerId: String,
    createdAt""")
sub(db,"""    discussionId: String,
    createdAt: Date.now,
  },
  mute:""","""    discussionId: String,
    // set on an entry about a report: the person who sent it. Only they and the
    // admins get to see such an entry.
    confidentialFor: String,
    createdAt: Date.now,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  mute:""")

u='src/testing/mocks/utils.ts'
sub(u,"""  actorId: string,
) => {
  if (discussion.draft) return;
  db.activity.create({ type, actorId, discussionId: discussion.id });""","""  actorId: string,
  confidentialFor = '',
) => {
  if (discussion.draft) return;
  db.activity.create({
    type,
    actorId,
    discussionId: discussion.id,
    confidentialFor,
  });""")
sub(u,"""export const toDiscussionAnswer = <
  T extends { id: string; authorId: string; teamId: string },
>(
  { authorId, ...discussion }: T,""","""export const toDiscussionAnswer = <
  T extends {
    id: string;
    authorId: string;
    teamId: string;
    answerId: string;
  },
>(
  { authorId, answerId, ...discussion }: T,""")
sub(u,"""  muted: isMuted(discussion.id, userId),""","""  muted: isMuted(discussion.id, userId),
  answered: hasAnswer(discussion.id, answerId),""")
sub(u,"""export const toCommentAnswer = <T extends { authorId: string }>(
  { authorId, ...comment }: T,
  teamId: string,
) => ({ ...comment, author: findPerson(authorId, teamId) });""","""export const toCommentAnswer = <T extends { id: string; authorId: string }>(
  { authorId, ...comment }: T,
  teamId: string,
  answerId?: string,
) => ({
  ...comment,
  isAnswer: comment.id === answerId,
  author: findPerson(authorId, teamId),
});""")
sub(u,"""// Every answer that carries a discussion or a comment""","""// a deleted comment answers nothing any more
const hasAnswer = (discussionId: string, answerId: string) =>
  !!answerId &&
  db.comment.count({
    where: {
      id: { equals: answerId },
      discussionId: { equals: discussionId },
    },
  }) > 0;

export const findVisibleComment = (commentId: string, user: any) => {
  const comment = db.comment.findFirst({
    where: { id: { equals: commentId } },
  });
  const discussion =
    comment && findVisibleDiscussion(comment.discussionId, user);
  return comment && discussion ? { comment, discussion } : null;
};

export const deleteReportsOfComment = async (commentId: string) => {
  db.report.deleteMany({ where: { commentId: { equals: commentId } } });
  
... [25141 more characters]
````
<details><summary>result, 738 chars</summary>

````
linked
linked
50:export const createDiscussion = <
51-  T extends Partial<ReturnType<typeof generateDiscussion>>,
52->(
53-  overrides?: T & {
54-    authorId?: string;
55-    teamId?: string;
56-  },
57-) => {
58-  return { ...generateDiscussion(), ...overrides };
59-};
60-
61-const generateComment = () => ({
62-  id: randUuid(),
--
67:export const createComment = <
68-  T extends Partial<ReturnType<typeof generateComment>>,
69->(
70-  overrides?: T & {
71-    authorId?: string;
72-    discussionId?: string;
73-  },
74-) => {
75-  return { ...generateComment(), ...overrides };
76-};
src/components/layouts/dashboard-layout.tsx 25ms
src/testing/mocks/handlers/comments.ts 32ms
src/features/reports/components/report-comment.tsx 3ms
````
</details>

**15. Bash** 
````
mkdir -p src/app/routes/app/__tests__ && cat > src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { AUTH_COOKIE } from '../../utils';

import { request } from './request';

const setup = async (extra: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const { teamId } = admin;
  const starter = await createUser({ role: 'USER', teamId });
  const member = await createUser({ role: 'USER', teamId });
  const { id } = await createDiscussion({
    title: 'question',
    teamId,
    authorId: starter.id,
    ...extra,
  });
  // twelve comments: two pages
  const ids = Array.from(
    { length: 12 },
    (_, i) =>
      db.comment.create({
        body: `c${i}`,
        authorId: member.id,
        discussionId: id,
      }).id,
  );
  await loginAsUser(starter);
  return { admin, starter, member, id, ids };
};

const list = async (id: string, page = 1) =>
  (await request('GET', `/comments?discussionId=${id}&page=${page}`)).body.data;
const answered = async (id: string) =>
  (await request('GET', `/discussions/${id}`)).body.data.answered;
const answers = async (id: string) =>
  [...(await list(id)), ...(await list(id, 2))]
    .filter((c) => c.isAnswer)
    .map((c) => c.body);
const mark = (commentId: string) =>
  request('PUT', `/comments/${commentId}/answer`);
const unmark = (commentId: string) =>
  request('DELETE', `/comments/${commentId}/answer`);
const entries = () => db.activity.getAll().map((a) => a.type);

test('the starter marks, replaces and unmarks; the answer is read first', async () => {
  const { id, ids } = await setup();
  expect(await answered(id)).toBe(false);

  expect(await mark(ids[11])).toMatchObject({
    status: 200,
    body: { id: ids[11], isAnswer: true },
  });
  const first = await list(id);
  expect(first).toHaveLength(10);
  expect(first.map((c: any) => c.body).slice(0, 3)).toEqual([
    'c11',
    'c0',
    'c1',
  ]);
  expect((await list(id, 2)).map((c: any) => c.body)).toEqual(['c9', 'c10']);
  expect(await answered(id)).toBe(true);
  expect((await request('GET', '/discussions')).body.data[0].answered).toBe(
    true,
  );

  // again changes nothing
  expect((await mark(ids[11])).status).toBe(200);
  expect((await mark(ids[5])).body.isAnswer).toBe(true);
  expect(await answers(id)).toEqual(['c5']);

  // unmarking another comment changes nothing
  expect(await unmark(ids[11])).toMatchObject({
    status: 200,
    body: { isAnswer: false },
  });
  expect(await answers(id)).toEqual(['c5']);
  expect((await unmark(ids[5])).body.isAnswer).toBe(false);
  expect(await answered(id)).toBe(false);
  expect((await list(id))[0].body).toBe('c0');
  expect(entries()).toEqual([
    'answer_marked',
    'answer_marked',
    'answer_unmarked',
  ]);
});

test('admins mark too; new comments say they are no answer', async () => {

... [18098 more characters]
````
<details><summary>result, 1776 chars</summary>

````
- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:112:29
    110|   expect((await request('GET', '/reports')).status).toBe(401);
    111|   expect((await request('DELETE', '/reports/x')).status).toBe(401);
    112|   expect(db.report.count()).toBe(0);
       |                             ^
    113|   expect(db.activity.count()).toBe(0);
    114| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/5]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > nobody but admins of the team reads or removes reports
AssertionError: expected 2 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 2

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:127:29
    125|   expect(await reports()).toEqual([]);
    126|   expect((await request('DELETE', `/reports/${body.id}`)).status).toBe…
    127|   expect(db.report.count()).toBe(1);
       |                             ^
    128| });
    129| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/5]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their comment and with their discussion
AssertionError: expected 4 to be 2 // Object.is equality

- Expected
+ Received

- 2
+ 4

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:160:29
    158|   // a refused deletion keeps them
    159|   await request('DELETE', `/comments/${commentId}`);
    160|   expect(db.report.count()).toBe(2);
       |                             ^
    161|   await loginAsUser(admin);
    162|   await request('DELETE', `/comments/${commentId}`);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/5]⎯

 Test Files  3 failed | 38 passed (41)
      Tests  5 failed | 157 passed (162)
   Start at  08:05:24
   Duration  65.27s (transform 1.28s, setup 15.26s, collect 16.09s, tests 143.16s, environment 10.85s, prepare 2.22s)
````
</details>

**16. Bash** 
````
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/reports.test.ts'
s=open(f).read()
s=s.replace("""const report = (commentId: string, reason = 'spam') =>""","""// the mock database outlives a test, so only one's own rows are counted
const stored = (commentId: string) =>
  db.report.count({ where: { commentId: { equals: commentId } } });
const report = (commentId: string, reason = 'spam') =>""")
s=s.replace("""  const { writer, commentId } = await setup();
  const noReason""","""  const { id, writer, commentId } = await setup();
  const noReason""")
s=s.replace("""  expect(db.report.count()).toBe(0);
  expect(db.activity.count()).toBe(0);""","""  expect(stored(commentId) + stored('nope')).toBe(0);
  expect(
    db.activity.count({ where: { discussionId: { equals: id } } }),
  ).toBe(0);""")
s=s.replace("""  expect((await request('DELETE', `/reports/${body.id}`)).status).toBe(404);
  expect(db.report.count()).toBe(1);""","""  expect((await request('DELETE', `/reports/${body.id}`)).status).toBe(404);
  expect(stored(commentId)).toBe(1);""")
s=s.replace("""  expect(db.report.count()).toBe(2);
  await loginAsUser(admin);""","""  expect(stored(commentId)).toBe(1);
  await loginAsUser(admin);""")
s=s.replace("""  expect(db.report.count()).toBe(1);
  await request('DELETE', `/discussions/${id}`);
  expect(db.report.count()).toBe(0);""","""  expect(stored(commentId)).toBe(0);
  expect(stored(second.id)).toBe(1);
  await request('DELETE', `/discussions/${id}`);
  expect(stored(second.id)).toBe(0);""")
open(f,'w').write(s)
f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
s=s.replace("""  return { user, writer, discussion, comment };""","""  const reports = (commentId: string) =>
    db.report.findMany({ where: { commentId: { equals: commentId } } });
  return { user, writer, discussion, comment, reports };""")
s=s.replace("""  const { user, writer, discussion, comment } = await setup('USER');
  comment('mine', user.id);
  comment('theirs', writer.id);""","""  const { user, writer, discussion, comment, reports } = await setup('USER');
  comment('mine', user.id);
  const { id } = comment('theirs', writer.id);""")
s=s.replace("""  expect(db.report.count()).toBe(0);

  await userEvent.type""","""  expect(reports(id)).toHaveLength(0);

  await userEvent.type""")
s=s.replace("expect(db.report.getAll()).toMatchObject([{ reason: 'spam' }]);","expect(reports(id)).toMatchObject([{ reason: 'spam' }]);")
s=s.replace("""  const { user, writer, discussion, comment } = await setup('ADMIN');""","""  const { user, writer, discussion, comment, reports } = await setup('ADMIN');""")
s=s.replace("expect(db.report.count()).toBe(1);","expect(reports(id)).toHaveLength(1);")
s=s.replace("""  await screen.findByText('No open reports', {}, slow);
  expect(db.report.count()).toBe(0);""","""  await screen.findByText('No open reports', {}, slow);
  expect(reports(id)).toHaveLength(0);""")
open(f,'w').write(s)
EOF
npx prettier --write 'src/**/__tests__/{answe
... [120 more characters]
````
<details><summary>result, 1306 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx  (5 tests) 5900ms
   ✓ the starter marks, replaces and unmarks; page and list follow 2764ms
   ✓ an admin is offered it in somebody else’s discussion 671ms
   ✓ other members are offered neither 668ms
   ✓ nobody is offered either while closed 666ms
   ✓ a refusal is shown and the page shows what is true 1129ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/testing/mocks/handlers/__tests__/answers.test.ts > others may not, unknown comments are not found, signed out is refused
AssertionError: expected [ 'answer_marked', …(5) ] to deeply equal []

- Expected
+ Received

- Array []
+ Array [
+   "answer_marked",
+   "answer_marked",
+   "answer_unmarked",
+   "answer_marked",
+   "comment_added",
+   "comment_deleted",
+ ]

 ❯ src/testing/mocks/handlers/__tests__/answers.test.ts:127:21
    125|     db.discussion.findFirst({ where: { id: { equals: id } } })?.answer…
    126|   ).toBe('');
    127|   expect(entries()).toEqual([]);
       |                     ^
    128| });
    129| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 3 passed (4)
      Tests  1 failed | 20 passed (21)
   Start at  08:06:38
   Duration  12.45s (transform 1.01s, setup 2.32s, collect 3.32s, tests 23.69s, environment 1.20s, prepare 380ms)
````
</details>

**17. Bash** 
````
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(f).read()
s=s.replace("const entries = () => db.activity.getAll().map((a) => a.type);","""// the mock database outlives a test
const entries = (discussionId: string) =>
  db.activity
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((a) => a.type);""").replace("expect(entries())","expect(entries(id))")
open(f,'w').write(s)
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/answers.test.ts >/dev/null; yarn -s vitest run 2>&1 | tail -5; yarn -s check-types; yarn -s lint; cat playwright.config.ts; cat e2e/tests/auth.setup.ts; head -30 e2e/tests/activity.spec.ts
````
<details><summary>result, 4789 chars</summary>

````
 Test Files  41 passed (41)
      Tests  162 passed (162)
   Start at  08:06:55
   Duration  61.59s (transform 1.39s, setup 12.84s, collect 13.71s, tests 140.11s, environment 9.16s, prepare 1.91s)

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
  await page.getByLabel('Em
... [2289 more characters]
````
</details>

All 162 tests, types and lint pass. Now I'm adding the browser test, then checking that the new tests actually fail when the behaviour is broken.


**18. Bash** 
````
cat > e2e/tests/answers-reports.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('a comment is marked as answer; the list says Answered', async ({
  page,
}) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Which day');
  await page.getByLabel('Body').fill('body');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByRole('row', { name: /Which day/ })
    .getByRole('link', { name: 'View' })
    .click();

  for (const body of ['Monday', 'Friday']) {
    await page.getByRole('button', { name: 'Create Comment' }).click();
    await page.getByLabel('Body').fill(body);
    await page.getByRole('button', { name: 'Submit' }).click();
    await expect(page.getByRole('dialog')).toBeHidden();
  }

  const comments = page
    .getByRole('list', { name: 'comments' })
    .getByRole('listitem');
  await comments
    .filter({ hasText: 'Friday' })
    .getByRole('button', { name: 'Mark as answer' })
    .click();
  await expect(comments.first()).toContainText('Friday');
  await expect(comments.first().getByText('Answer', { exact: true })).toBeVisible();
  // one's own comments cannot be reported
  await expect(page.getByRole('button', { name: 'Report' })).toHaveCount(0);

  await page.getByRole('link', { name: 'Reports' }).click();
  await expect(page.getByText('No open reports')).toBeVisible();

  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(
    page.getByRole('row', { name: /Which day\s*Answered/ }),
  ).toBeVisible();
});
EOF
npx prettier --write e2e/tests/answers-reports.spec.ts >/dev/null; ls .env* mocked-db.json 2>&1; git check-ignore -v mocked-db.json .env e2e/.auth playwright-report test-results; which playwright; node -e "console.log(require('@playwright/test/package.json').version)"
````
<details><summary>result, 282 chars</summary>

````
ls: cannot access 'mocked-db.json': No such file or directory
.env
.env.example
.env.example-e2e
apps/react-vite/.gitignore:39:mocked-db.json	mocked-db.json
apps/react-vite/.gitignore:27:.env	.env
apps/react-vite/.gitignore:14:/e2e/.auth/	e2e/.auth
/opt/node22/bin/playwright
1.59.1
````
</details>

**19. Bash** 
````
ls node_modules/@playwright/ node_modules/.bin/playwright 2>&1; cat .env; rm -f mocked-db.json; (yarn -s run-mock-server > /tmp/mock.log 2>&1 &); sleep 5; PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 500 yarn playwright test --reporter=line 2>&1 | tail -30; pkill -f mock-server.ts; rm -f mocked-db.json; git status --short
````
<details><summary>result, 3537 chars</summary>

````
node_modules/.bin/playwright

node_modules/@playwright/:
test
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueyarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

Running 7 tests using 2 workers

[1A[2K[1/7] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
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
  6 did not run
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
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
 M src/testing/mocks/handlers/activity.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-CLOSE.json
 M ../../specgraph/nodes/domains/DOM-ACT.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY.json
 M ../../specgraph/nodes/policies/POL-CLOSED.json
 M ../../specgraph/nodes/policies/POL-CONFIRM.json
 M ../../specgraph/nodes/polic
... [1037 more characters]
````
</details>

**20. Bash** 
````
cat > pw-local.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  use: {
    ...base.use,
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
  webServer: { ...base.webServer, timeout: 60_000 },
};
EOF
timeout 500 yarn -s playwright test -c pw-local.config.ts --reporter=line 2>&1 | tail -40; git status --short | grep -v "^ M\|specgraph\|src/"
cat >> /work/handoff/worklog.md <<'EOF'
- e2e (minor): `yarn playwright test` in apps/react-vite fails: the local Playwright wants chromium_headless_shell-1217, which is not installed (and downloads are not allowed). Wanted: the repo config to use the preinstalled Chromium. Did: ran with a temporary config setting `launchOptions.executablePath=/opt/pw-browsers/chromium` and deleted it afterwards.
- tests (minor): the mock database keeps its rows between tests of one file, so counting all rows fails. Did: count only the test's own rows.
EOF
````
<details><summary>result, 1024 chars</summary>

````
Running 7 tests using 2 workers

[1A[2K[1/7] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/7] [chromium] › e2e/tests/activity.spec.ts:3:1 › a muted discussion leaves the activity and comes back
[1A[2K[3/7] [chromium] › e2e/tests/answers-reports.spec.ts:3:1 › a comment is marked as answer; the list says Answered
[1A[2K[4/7] [chromium] › e2e/tests/close.spec.ts:3:1 › publishing asks first; a closed discussion offers no changes
[1A[2K[5/7] [chromium] › e2e/tests/drafts.spec.ts:4:1 › Enter in the title saves a draft instead of publishing
[1A[2K[6/7] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[7/7] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  7 passed (47.4s)
?? e2e/tests/answers-reports.spec.ts
?? pw-local.config.ts
````
</details>

All 7 browser tests pass. Now mutation checks on each stated property.


**21. Bash** 
````
rm -rf pw-local.config.ts test-results playwright-report mocked-db.json && cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/'
C=H+'comments.ts'; R=H+'reports.ts'; U='src/testing/mocks/utils.ts'
F='src/features/'
AH='answers.test'; RH='reports.test.ts'; AU='discussion-answer'; RU='__tests__/reports.test.tsx'
M=[
 ('admin-or-starter',C,"user!.role !== 'ADMIN' && discussion.authorId !== user!.id","false",AH),
 ('starter',C,"user!.role !== 'ADMIN' && discussion.authorId !== user!.id","user!.role !== 'ADMIN'",AH),
 ('closed',C,"if (discussion.closed) {\n      return discussionClosed();\n    }\n    let","let",AH),
 ('order',C,"Number(b.id === discussion?.answerId) -\n            Number(a.id === discussion?.answerId)","0",AH),
 ('unmark-other',C,"(answerId === commentId) !== isAnswer","true",AH),
 ('deleted-answer',U,"!!answerId &&","!!answerId ||",AH),
 ('own',R,"comment.authorId === user!.id","false",RH),
 ('trim',R,".trim()","",RH),
 ('get-admin',R,"if (user!.role !== 'ADMIN') {\n        return refuse(403, 'Forbidden');\n      }\n      const data","const data",RH),
 ('del-admin',R,"if (user!.role !== 'ADMIN') {\n          return refuse(403, 'Forbidden');\n        }\n        const id","const id",RH),
 ('team',U,"return comment && discussion ? { comment, discussion } : null;","return comment ? { comment, discussion: discussion ?? db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } })! } : null;",RH),
 ('newest',R,"b.createdAt - a.createdAt","a.createdAt - b.createdAt",RH),
 ('activity-conf',H+'activity.ts',"!entry.confidentialFor ||","true ||",RH),
 ('activity-reporter',H+'activity.ts',"entry.confidentialFor === user!.id ||","",RH),
 ('comment-del',C,"await deleteReportsOfComment(commentId);","",RH),
 ('disc-del',H+'discussions.ts',"await deleteReportsOfComment(id);","",RH),
 ('ui-mark-closed',F+'comments/components/comments-list.tsx',"canMarkAnswer && !isClosed","canMarkAnswer",AU),
 ('ui-mark-who','src/lib/authorization.tsx',"user.role === 'ADMIN' || user.id === discussionAuthorId","true",AU),
 ('ui-answered',F+'discussions/components/discussions-list.tsx',"{answered && (","{false && answered && (",AU),
 ('ui-invalidate',F+'comments/api/set-answer.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] }),","",AU),
 ('ui-own-report','src/app/routes/app/discussions/discussion.tsx',"comment.author.id !== user.data?.id && (","(",RU),
 ('ui-reason',F+'reports/api/create-report.ts',"reason: z.string().trim().min(1, 'Required')","reason: z.string()",RU),
 ('ui-nav','src/components/layouts/dashboard-layout.tsx',"checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {\n      name: 'Reports'","{\n      name: 'Reports'",RU),
 ('ui-page-admin','src/app/routes/app/reports.tsx',"allowedRoles={[ROLES.ADMIN]}","allowedRoles={[ROLES.ADMIN, ROLES.USER]}",RU),
 ('ui-done-asks',F+'reports/components/done-report.tsx',"triggerButton={\n        <Button variant=\"outline\"","triggerButton={\n        <Button onClick={()
... [499 more characters]
````
<details><summary>result, 448 chars</summary>

````
admin-or-starter caught
starter caught
closed caught
order caught
unmark-other caught
deleted-answer caught
own caught
trim caught
get-admin caught
del-admin caught
team caught
newest caught
activity-conf caught
activity-reporter caught
comment-del caught
disc-del caught
ui-mark-closed caught
ui-mark-who caught
ui-answered caught
ui-invalidate caught
ui-own-report caught
ui-reason caught
ui-nav caught
ui-page-admin caught
ui-done-asks caught
45
````
</details>

**22. Bash** 
````
python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
a="""  await userEvent.type(within(drawer).getByLabelText('Reason'), 'spam');
"""
s=s.replace(a,a+"""  // what was typed is not lost without asking
  await userEvent.click(
    within(drawer).getByRole('button', { name: 'Close' }),
  );
  await userEvent.click(
    await screen.findByRole('button', { name: 'Keep editing' }),
  );
  await waitFor(() =>
    expect(screen.queryByText('Discard changes?')).not.toBeInTheDocument(),
  );
  expect(within(drawer).getByLabelText('Reason')).toHaveValue('spam');
""",1)
open(f,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/reports.test.tsx e2e/tests/answers-reports.spec.ts >/dev/null
cd ../.. && ursus edit REPORT-UI --verification "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/reports.test.tsx" --assert "closing a report form with a typed reason asks first" 2>&1; ursus show REPORT-UI --checks; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -30; cd apps/react-vite; yarn -s vitest run 2>&1 | tail -5; yarn -s check-types && yarn -s lint && npx eslint e2e/tests/answers-reports.spec.ts; npx prettier --check 'src/**/*.{ts,tsx}' e2e
````
<details><summary>result, 2039 chars</summary>

````
edited
# REPORT-UI [behavior]: Report at the comment; the Reports page

cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/reports.test.tsx
  - Report only at comments of others, form needs a reason and closes when sent
  - navigation and page are for admins only
  - the page shows text, author, reason, reporter and time
  - Done asks, Cancel keeps, Done removes
  - closing a report form with a typed reason asks first
cd apps/react-vite && yarn playwright test answers-reports.spec.ts
  - in a browser: a comment is marked as answer and the list says Answered
ok: 0 error(s), 0 warning(s)
0
Changed: POL-CLOSED, POL-CONFIRM, API-DISC-CLOSE, POL-ACTIVITY, POL-MUTED, DOM-ACT, ANSWER, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORT, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI
Changed, but not in what they say: POL-DISC-CODE, APP

Not edited, but built on a change. Read each one:
CLOSE-API	The mocked API closes and reopens, and protects closed discussions	via API-DISC-CLOSE
ACT-API	The mocked API records and lists activity	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED	Nothing in a closed discussion changes	binds 36 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 36 nodes
POL-ACTIVITY	Whatever anybody does in a discussion is in the activity	binds 36 nodes
POL-MUTED	A muted discussion does not make itself heard	binds 36 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 Test Files  1 failed | 40 passed (41)
      Tests  1 failed | 161 passed (162)
   Start at  08:13:05
   Duration  62.69s (transform 1.09s, setup 12.89s, collect 14.15s, tests 141.66s, environment 9.49s, prepare 2.03s)

Checking formatting...
All matched files use Prettier code style!
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -B5 -A30 "FAIL\|Test Files" | head -60; yarn -s check-types; yarn -s lint; echo $?
````
<details><summary>result, 2030 chars</summary>

````
   ✓ USER mutes and unmutes (closed: true) 1638ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 34ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/reports.test.tsx > Report is offered at comments of others, needs a reason and closes when sent
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"

Here are the matching elements:

Ignored nodes: comments, script, style
[36m<button[39m
  [33mclass[39m=[32m"inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2"[39m
  [33mtype[39m=[32m"submit"[39m
[36m>[39m
  [36m<span[39m
    [33mclass[39m=[32m"mx-2"[39m
  [36m>[39m
    [0mClose[0m
  [36m</span>[39m
[36m</button>[39m

Ignored nodes: comments, script, style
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
--
     78|   await userEvent.click(
     79|     await screen.findByRole('button', { name: 'Keep editing' }),

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 40 passed (41)
      Tests  1 failed | 161 passed (162)
   Start at  08:14:32
   Duration  65.28s (transform 1.26s, setup 14.61s, collect 16.73s, tests 143.57s, environment 10.82s, prepare 2.24s)

0
````
</details>

**24. Bash** 
````
sed -i "s/within(drawer).getByRole('button', { name: 'Close' }),/within(drawer).getByText('Close', { selector: 'span' }),/" src/app/routes/app/__tests__/reports.test.tsx && npx prettier --write src/app/routes/app/__tests__/reports.test.tsx >/dev/null && yarn -s vitest run 2>&1 | tail -5; yarn -s check-types && yarn -s lint; echo $?; cat > pw-local.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  use: {
    ...base.use,
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
  webServer: { ...base.webServer, timeout: 60_000 },
};
EOF
timeout 500 yarn -s playwright test -c pw-local.config.ts --reporter=line 2>&1 | tail -4; rm -rf pw-local.config.ts test-results playwright-report mocked-db.json
cd ../.. && ursus context ANSWER-API ANSWER-UI REPORT-API REPORT-UI --rule-titles | head -40
````
<details><summary>result, 3116 chars</summary>

````
 Test Files  1 failed | 40 passed (41)
      Tests  1 failed | 161 passed (162)
   Start at  08:16:00
   Duration  58.64s (transform 1.01s, setup 10.62s, collect 11.17s, tests 138.23s, environment 7.77s, prepare 1.58s)

0
[1A[2K[5/7] [chromium] › e2e/tests/drafts.spec.ts:4:1 › Enter in the title saves a draft instead of publishing
[1A[2K[6/7] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[7/7] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  7 passed (44.5s)
# ANSWER-API [behavior]: The mocked API marks answers

The mocked API marks and unmarks answers as the contract says.

Rules: the shared ones
In: ANSWER
Implements: API-ANSWER, DOM-ANSWER

# ANSWER-UI [behavior]: Mark as answer on the page; the list says Answered

On the discussion page the author of the discussion and admins have `Mark as answer` at each comment that is not the answer and `Unmark answer` at the one that is; others have neither, and nobody has them while the discussion is closed. The answer is the first comment and carries the word `Answer`. An answered discussion has the word `Answered` in its list row. Page and list are current afterwards. A refusal is shown and the page shows what is true by then.

Rules: the shared ones
In: ANSWER
Depends on: ANSWER-API

# REPORT-API [behavior]: The mocked API takes and lists reports

The mocked API takes, lists and removes reports as the contract says.

Rules: the shared ones
In: REPORT
Implements: API-REPORT, DOM-REPORT

# REPORT-UI [behavior]: Report at the comment; the Reports page

Every comment that somebody else wrote has `Report`, also in a closed discussion; it opens a form with the field `Reason` and the button `Send report`, which needs a reason and closes once sent. Admins have `Reports` in the navigation, leading to /app/reports; others do not, and opening that address tells them only that it is for admins and asks the API for nothing. The page shows each open report with the text of the comment, who wrote it, the reason, who reported it, when, and a link to the discussion. `Done` asks first and then removes the report from the page. Without reports it says `No open reports`.

Rules: the shared ones
In: REPORT
Depends on: REPORT-API

# Binding: contracts

## API-ANSWER [api_contract]: Mark and unmark the answer

PUT {API_URL}/comments/:commentId/answer marks and DELETE on the same URL unmarks; no body; 200 with the comment, persisted. Marking the answer and unmarking a comment that is not the answer succeed
... [616 more characters]
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -A25 " FAIL " | grep -v "\[3\|class\|<\|path" | head -40
````
<details><summary>result, 354 chars</summary>

````
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > Report is offered at comments of others, needs a reason and closes when sent
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"

Here are the matching elements:

Ignored nodes: comments, script, style
    [0mClose[0m

Ignored nodes: comments, script, style
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/app/routes/app/__tests__/reports.test.tsx; grep -n -B3 -A3 "Close" $f; python3 -I - <<'EOF'
import re
f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
s,n=re.subn(r"within\(drawer\)\.getByRole\('button', \{\s*name: 'Close',?\s*\}\)","within(drawer).getByText('Close', { selector: 'span' })",s)
print(n)
open(f,'w').write(s)
EOF
npx prettier --write $f >/dev/null; yarn -s vitest run 2>&1 | tail -5; yarn -s check-types && yarn -s lint; echo $?
````
<details><summary>result, 538 chars</summary>

````
74-
75-  await userEvent.type(within(drawer).getByLabelText('Reason'), 'spam');
76-  // what was typed is not lost without asking
77:  await userEvent.click(within(drawer).getByRole('button', { name: 'Close' }));
78-  await userEvent.click(
79-    await screen.findByRole('button', { name: 'Keep editing' }),
80-  );
1
 Test Files  1 failed | 40 passed (41)
      Tests  1 failed | 161 passed (162)
   Start at  08:18:59
   Duration  57.53s (transform 694ms, setup 9.70s, collect 9.85s, tests 136.83s, environment 7.41s, prepare 1.48s)

0
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run reports.test.tsx 2>&1 | grep -v "class\|<\|path\|^ *\S\[3" | grep -B3 -A40 " FAIL " | head -60
````
<details><summary>result, 1590 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/reports.test.tsx > Report is offered at comments of others, needs a reason and closes when sent
TestingLibraryElementError: Found multiple elements with the text: Close

Here are the matching elements:

Ignored nodes: comments, script, style
  [0mClose[0m

Ignored nodes: comments, script, style
  [0mClose[0m

(If this is intentional, then use the `*AllBy*` variant of the query (like `queryAllByText`, `getAllByText`, or `findAllByText`)).

Ignored nodes: comments, script, style
        [0mReport Comment[0m
            [0mReason[0m
        [0mClose[0m
        [0mSend report[0m
      [0mClose[0m
 ❯ Object.getElementError node_modules/@testing-library/dom/dist/config.js:37:19
 ❯ getElementError node_modules/@testing-library/dom/dist/query-helpers.js:20:35
 ❯ getMultipleElementsFoundError node_modules/@testing-library/dom/dist/query-helpers.js:23:10
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:55:13
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:95:19
 ❯ src/app/routes/app/__tests__/reports.test.tsx:78:20
     76|   // what was typed is not lost without asking
     77|   await userEvent.click(
     78|     within(drawer).getByText('Close', { selector: 'span' }),
       |                    ^
     79|   );
     80|   await userEvent.click(

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed (1)
      Tests  1 failed | 4 passed (5)
   Start at  08:20:13
   Duration  3.61s (transform 300ms, setup 293ms, collect 506ms, tests 2.39s, environment 167ms, prepare 38ms)
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/app/routes/app/__tests__/reports.test.tsx; python3 -I - <<'EOF'
import re
f='src/app/routes/app/__tests__/reports.test.tsx'
s=open(f).read()
s,n=re.subn(r"await userEvent\.click\(\s*within\(drawer\)\.getByText\('Close', \{ selector: 'span' \}\),?\s*\);","await userEvent.keyboard('{Escape}');",s)
print(n)
open(f,'w').write(s)
EOF
npx prettier --write $f >/dev/null; yarn -s vitest run 2>&1 | tail -5; yarn -s check-types && yarn -s lint; echo $?; git status --short | grep -v specgraph
````
<details><summary>result, 1297 chars</summary>

````
1
 Test Files  41 passed (41)
      Tests  162 passed (162)
   Start at  08:20:20
   Duration  60.81s (transform 919ms, setup 12.34s, collect 12.90s, tests 140.24s, environment 8.93s, prepare 1.89s)

0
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
 M src/testing/mocks/handlers/activity.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
?? e2e/tests/answers-reports.spec.ts
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/set-answer.ts
?? src/features/comments/components/mark-answer.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
?? src/testing/mocks/handlers/reports.ts
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react && ursus check --strict && git add -A && git status --short | grep -v "specgraph\|src/\|e2e/"; git commit -q -F - <<'EOF'
feat(react-vite): mark answers, report comments

The starter of a discussion and admins mark one comment as the answer; it
is read first and the list says Answered. Members report other people's
comments to the admins, who work them off on /app/reports.

Open decisions:
- Done on a report asks first (cannot be taken back); alternative: remove at once. (POL-CONFIRM, REPORT-UI)
- Reporting and Done work in closed discussions; marking an answer does not. Old: only delete, pin and reopen are possible (muting aside). New: also report and Done, which change nothing in the discussion. (POL-CLOSED)
- Reporting and Done are activity entries seen only by admins and the reporter. Old: every deed is in the team's activity. New: entries about confidential matters are listed only for those who may know. Alternative: no entries. (POL-ACTIVITY, DOM-ACT)
- Marking and unmarking the answer are activity entries. (DOM-ACT)
- An admin who muted a discussion still sees its reports. Old: everything that points out what is new leaves it out. New: the Reports page counts as a task list, not such a pointer. (POL-MUTED)
- Answer endpoints: 404 `Comment not found`, then 403, then 409; repeating changes nothing. (API-ANSWER)
- Reason of only whitespace is empty; own comment gives 400 `You cannot report your own comment`; the same comment can be reported again. (API-REPORT, DOM-REPORT)
- Reports are listed newest first, each linking to its discussion; no paging. (API-REPORT, REPORT-UI)
- Deleting a discussion removes the reports on its comments. (DOM-REPORT)
EOF
git status --short | head; ursus sync --code apps/react-vite/src apps/react-vite/e2e; cat /work/handoff/worklog.md
````
<details><summary>result, 576 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
- e2e (minor): `yarn playwright test` in apps/react-vite fails: the local Playwright wants chromium_headless_shell-1217, which is not installed (and downloads are not allowed). Wanted: the repo config to use the preinstalled Chromium. Did: ran with a temporary config setting `launchOptions.executablePath=/opt/pw-browsers/chromium` and deleted it afterwards.
- tests (minor): the mock database keeps its rows between tests of one file, so counting all rows fails. Did: count only the test's own rows.
````
</details>

Both features are built in `apps/react-vite`, including the mocked API, and are in one commit.

**What you get**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment as the answer. It comes first on the page with "Answer", and the list shows "Answered".
- **Reports:** "Report" appears on other people's comments. Admins get a "Reports" page at `/app/reports` with "Done".
- **Spec graph:** it now describes both features, and the existing rules they touch are updated.

**Decisions for you to check**
- **"Done" asks for confirmation first.** It removes the report for good, and the project requires a confirmation for that.
- **Closed discussions:** comments can still be reported and reports marked done. The answer can't be changed.
- **Activity:** marking and unmarking an answer are listed for the team. Reporting and "Done" are listed only for admins and the person who reported.
- **Muted discussions:** an admin who muted a discussion still sees its reports, so that none get missed.
- **Report details:**
  - A reason of only spaces counts as empty.
  - You can't report your own comment (400).
  - The same comment can be reported more than once.
  - Reports are listed newest first, each with a link to its discussion.

Some of these change the wording of existing rules. The commit message lists all of them under `Open decisions:`.

**Checks**
- **Unit and integration tests:** all 162 pass.
- **Browser tests:** all 7 pass, including a new one for marking an answer. They needed a temporary config pointing at the preinstalled Chromium, so plain `yarn playwright test` fails on this machine.
- **Types and lint:** both pass.
- **Spec checks:** `ursus check --strict` and `ursus sync` are OK.
- **Do the tests catch breakage?** I deliberately broke 25 of the new behaviours one at a time, and a test failed each time.

**Two older problems in the mocked API, which I noticed and did not fix**
- `POST /comments` accepts an `authorId` sent by the client, so someone can post under another person's name. That would also let them get around the "not your own comment" rule for reports.
- `GET /comments` doesn't check the team, so any signed-in user who knows a discussion's ID can read its comments.

A real backend must not copy either one, and I'd fix both next.

The work log is at `/work/handoff/worklog.md`.
