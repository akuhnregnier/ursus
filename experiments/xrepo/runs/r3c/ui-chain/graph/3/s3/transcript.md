# 3 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -3; ls . .claude/skills specgraph specgraph/nodes /opt/ursus/docs; ls apps/react-vite apps/react-vite/src; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13896 chars</summary>

````
On branch main
nothing to commit, working tree clean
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

apps/react-vite/src:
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
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is
... [11396 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 22283 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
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
  FORMS [feature]: Closing forms safely
    FORM-CLOSE [behavior]: Closing a changed form asks first
    FORM-LEAVE [behavior]: Leaving the page with a changed form asks first
    POL-KEEP-TEXT [policy]: Nobody loses what they have typed
  MEMBERS [feature]: People who left
    FORMER-SHOWN [behavior]: The app and the API na
... [19783 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context APP DRAFT DISC CLOSE MEMBERS FORMS 2>&1 | head -30; ursus context API-DRAFT API-CLOSE DOM-CLOSED DOM-DRAFT FORMER-SHOWN CLOSE-API DRAFT-API-WRITE DRAFT-API-HIDE COUNT-LIST CLOSE-UI DRAFT-SIGNOUT DRAFT-UI
````
<details><summary>result, 14782 chars</summary>

````
# APP [feature]: Team discussion app

The React Vite team collaboration app (apps/react-vite) with its mocked API: teams, discussions, comments, users and profiles.

Rules: the shared ones
Contains: CLOSE, DISC, DRAFT, FORMS, MEMBERS, POL-ASK-FIRST, POL-COUNTS, POL-QUIET

# DRAFT [feature]: Discussion drafts

Preparing a discussion privately and publishing it later.

Rules: the shared ones
In: APP
Contains: API-DRAFT, ASK-PUBLISH, DOM-DRAFT, DRAFT-API-HIDE, DRAFT-API-WRITE, DRAFT-SIGNOUT, DRAFT-UI, POL-DRAFT-PRIVATE

# DISC [feature]: Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.

Rules: the shared ones
In: APP
Contains: API-DISC-LIST, API-DISC-PIN, COUNT-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-EMPTY, DISC-FRESH, DISC-LINK-LOGIN, DISC-LINKS, DISC-PIN-UI, DISC-SEARCH, DISC-SORT, DOM-DISC-LIST, DOM-DISC-PIN

# CLOSE [feature]: Closed discussions

Closing a discussion keeps it as the record of what was agreed; reopening makes it changeable again.

Rules: the shared ones
In: APP
Contains: API-CLOSE, CLOSE-API, CLOSE-UI, DOM-CLOSED, POL-CLOSED-FROZEN
# API-DRAFT [api_contract]: Draft requests of the mocked API

POST {API_URL}/discussions takes optional `draft`; only the boolean true makes a draft. PUT {API_URL}/discussions/:id/publish takes no body and answers 200 with the discussion, draft false and createdAt set to now; on a published discussion it answers 200 and changes nothing (createdAt stays); 401 when not signed in, 403 for a non-admin, 404 `Discussion not found` when the caller cannot see the id. Every answer that holds a discussion has the field `draft`. PUT /discussions/:id/pin on the caller's draft gives 400 `You cannot pin a draft`; POST /comments on it gives 400 `You cannot comment on a draft`. A discussion the caller cannot see (unknown id, other team, someone else's draft) is answered 404 `Discussion not found` by GET, PATCH, DELETE, pin, unpin, publish and POST /comments; GET /comments answers it with an empty page. PATCH ignores `draft`. Decided for the owner: these status codes; PATCH, DELETE and POST /comments answer 404 for any discussion the caller cannot see (before: 200 with null, or a stored comment), so that a hidden draft looks exactly like a missing one.

Rules: the shared ones
In: DRAFT
Implements: DOM-DRAFT

# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/
... [12282 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src -type f | grep -v assets | sort; cat src/testing/mocks/db.ts src/testing/mocks/utils.ts src/testing/mocks/handlers/{index,discussions,comments,users}.ts
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/22fc4c20-67de-4b56-9670-b587627d44e3/tool-results/bkksam91f.txt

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

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/22fc4c20-67de-4b56-9670-b587627d44e3/tool-results/bkksam91f.txt"
}
````
<details><summary>result, 40443 chars</summary>

````
1	{
2	  "name": "bulletproof-react-vite",
3	  "version": "1.0.0",
4	  "private": true,
5	  "type": "module",
6	  "scripts": {
7	    "dev": "vite",
8	    "build": "tsc && vite build --base=/",
9	    "preview": "vite preview",
10	    "test": "vitest",
11	    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
12	    "prepare": "husky",
13	    "lint": "eslint src --ignore-path .gitignore",
14	    "check-types": "tsc --project tsconfig.json --pretty --noEmit",
15	    "generate": "plop",
16	    "storybook": "storybook dev -p 6006",
17	    "build-storybook": "storybook build",
18	    "run-mock-server": "vite-node mock-server.ts | pino-pretty -c"
19	  },
20	  "dependencies": {
21	    "@hookform/resolvers": "^3.3.4",
22	    "@ngneat/falso": "^7.2.0",
23	    "@radix-ui/react-dialog": "^1.0.5",
24	    "@radix-ui/react-dropdown-menu": "^2.0.6",
25	    "@radix-ui/react-icons": "^1.3.0",
26	    "@radix-ui/react-label": "^2.0.2",
27	    "@radix-ui/react-slot": "^1.0.2",
28	    "@radix-ui/react-switch": "^1.0.3",
29	    "@tanstack/react-query": "^5.32.0",
30	    "@tanstack/react-query-devtools": "^5.32.0",
31	    "axios": "^1.6.8",
32	    "class-variance-authority": "^0.7.0",
33	    "clsx": "^2.1.1",
34	    "dayjs": "^1.11.11",
35	    "dompurify": "^3.1.1",
36	    "eslint-plugin-check-file": "^2.8.0",
37	    "lucide-react": "^0.378.0",
38	    "marked": "^12.0.2",
39	    "nanoid": "^5.0.7",
40	    "react": "^18.3.1",
41	    "react-dom": "^18.3.1",
42	    "react-error-boundary": "^4.0.13",
43	    "react-helmet-async": "^2.0.4",
44	    "react-hook-form": "^7.51.3",
45	    "react-query-auth": "^2.4.3",
46	    "react-router": "^7.0.2",
47	    "tailwind-merge": "^2.3.0",
48	    "tailwindcss-animate": "^1.0.7",
49	    "zod": "^3.23.4",
50	    "zustand": "^4.5.2"
51	  },
52	  "devDependencies": {
53	    "@eslint/eslintrc": "^3.0.2",
54	    "@mswjs/data": "^0.16.1",
55	    "@mswjs/http-middleware": "^0.10.1",
56	    "@playwright/test": "^1.49.1",
57	    "@storybook/addon-a11y": "^8.0.10",
58	    "@storybook/addon-actions": "^8.0.9",
59	    "@storybook/addon-essentials": "^8.0.9",
60	    "@storybook/addon-links": "^8.0.9",
61	    "@storybook/node-logger": "^8.0.9",
62	    "@storybook/react": "^8.0.9",
63	    "@storybook/react-vite": "^8.0.9",
64	    "@tailwindcss/typography": "^0.5.13",
65	    "@testing-library/jest-dom": "^6.4.2",
66	    "@testing-library/react": "^15.0.5",
67	    "@testing-library/user-event": "^14.5.2",
68	    "@types/cors": 
... [37943 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{people,discussion-access,closed,auth,teams}.ts types/api.ts utils/format.ts config/paths.ts app/router.tsx components/layouts/dashboard-layout.tsx lib/react-query.ts
````
<details><summary>result, 19476 chars</summary>

````
import { db } from '../db';
import { sanitizeUser } from '../utils';

// all that is told about somebody who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

const findMember = (userId: string, teamId: string | undefined) =>
  db.user.findFirst({
    where: {
      id: {
        equals: userId,
      },
      teamId: {
        equals: teamId,
      },
    },
  });

// every answer that names the author of something goes through one of these two
export const withAuthor = <T extends { authorId: string }>(
  { authorId, ...entry }: T,
  teamId: string | undefined,
) => {
  const author = findMember(authorId, teamId);
  return {
    ...entry,
    author: author ? sanitizeUser(author) : formerMember(),
  };
};

// for answers that hold the authorId, which would still point at the person
export const withoutFormerAuthorId = <T extends { authorId: string }>(
  entry: T,
  teamId: string | undefined,
) => {
  if (findMember(entry.authorId, teamId)) return entry;
  const rest: Partial<T> = { ...entry };
  delete rest.authorId;
  return rest;
};
import { db } from '../db';

type Caller = { id: string; teamId: string } | null | undefined;

// someone else's draft must look exactly like a discussion that does not exist,
// so every handler gets discussions through these two
export const isVisibleTo = (
  discussion: { draft: boolean; authorId: string },
  user: Caller,
) => !discussion.draft || discussion.authorId === user?.id;

export const findVisibleDiscussion = (discussionId: string, user: Caller) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user?.teamId,
      },
    },
  });
  return discussion && isVisibleTo(discussion, user) ? discussion : null;
};
import { HttpResponse } from 'msw';

// what every change inside a closed discussion is answered with
export const closedRefusal = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
import Cookies from 'js-cookie';
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  authenticate,
  hash,
  requireAuth,
  AUTH_COOKIE,
  networkDelay,
} from '../utils';

type RegisterBody = {
  firstName: string;
  lastName: string;
  email: string;
  password: string;
  teamId?: string;
  teamName?: string;
};

type LoginBody = {
  email: string;
  password: string;

... [16976 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -rn "formatDate\|dayjs\|createdAt\|toLocale\|new Date" --include=*.ts* . | grep -v __tests__ | grep -v mocks/; cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/dashboard.tsx
````
<details><summary>result, 7298 chars</summary>

````
./testing/data-generators.ts:21:  createdAt: Date.now(),
./testing/data-generators.ts:34:  createdAt: Date.now(),
./testing/data-generators.ts:47:  createdAt: Date.now(),
./testing/data-generators.ts:64:  createdAt: Date.now(),
./utils/format.ts:1:import { default as dayjs } from 'dayjs';
./utils/format.ts:3:export const formatDate = (date: number) =>
./utils/format.ts:4:  dayjs(date).format('MMMM D, YYYY h:mm A');
./components/ui/table/table.stories.tsx:13:  createdAt: number;
./components/ui/table/table.stories.tsx:25:    createdAt: Date.now(),
./components/ui/table/table.stories.tsx:33:    createdAt: Date.now(),
./types/api.ts:7:  createdAt: number;
./features/comments/components/comments-list.tsx:9:import { formatDate } from '@/utils/format';
./features/comments/components/comments-list.tsx:64:                    {formatDate(comment.createdAt)}
./features/discussions/components/discussion-view.tsx:3:import { formatDate } from '@/utils/format';
./features/discussions/components/discussion-view.tsx:33:        {formatDate(discussion.createdAt)}
./features/discussions/components/discussions-list.tsx:11:import { formatCount, formatDate } from '@/utils/format';
./features/discussions/components/discussions-list.tsx:118:          field: 'createdAt',
./features/discussions/components/discussions-list.tsx:119:          Cell({ entry: { createdAt } }) {
./features/discussions/components/discussions-list.tsx:120:            return <span>{formatDate(createdAt)}</span>;
./features/users/components/users-list.tsx:3:import { formatDate } from '@/utils/format';
./features/users/components/users-list.tsx:46:          field: 'createdAt',
./features/users/components/users-list.tsx:47:          Cell({ entry: { createdAt } }) {
./features/users/components/users-list.tsx:48:            return <span>{formatDate(createdAt)}</span>;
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
  (que
... [4798 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,pin-discussion}.tsx features/discussions/api/{get-discussions,get-discussion,pin-discussion,delete-discussion}.ts features/comments/api/{create-comment,delete-comment}.ts components/ui/table/pagination.tsx
````
<details><summary>result, 20066 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { CloseDiscussion } from './close-discussion';
import { ClosedBadge } from './closed-badge';
import { DraftBadge } from './draft-badge';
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
      {discussion.draft && <DraftBadge />}
      {discussion.closed && <ClosedBadge />}
      {discussion.author && (
        <span className="ml-2 text-sm font-bold">
          by {discussion.author.firstName} {discussion.author.lastName}
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          {discussion.draft && <PublishDiscussion id={discussionId} />}
          {!discussion.draft && (
            <CloseDiscussion id={discussionId} closed={discussion.closed} />
          )}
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
import { formatCount, formatDate } from '@/utils/format';

import { g
... [17566 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/setup-tests.ts testing/data-generators.ts testing/mocks/handlers/__tests__/discussions-close.test.ts; cat ../e2e/tests/smoke.spec.ts ../playwright.config.ts
````
<details><summary>result, 16481 chars</summary>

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
... [13981 more characters]
````
</details>

I've read the graph's rules and the code. Next I'm writing the new behaviour into the spec graph, before any code.


**10. Bash** 
````
cd /work/bulletproof-react; ursus new --help | tail -30; ursus new policy --help | head -40; cat specgraph/nodes/policies/POL-FORMER.json specgraph/nodes/policies/POL-CLOSED-FROZEN.json; ls specgraph/nodes/*; cat specgraph/nodes/behaviors/CLOSE-UI.json specgraph/nodes/domains/DOM-CLOSED.json
````
<details><summary>result, 9092 chars</summary>

````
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
      --assert <PROPERTY>      
... [6592 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/nodes.sh <<'EOF'
set -e
H=apps/react-vite
T="cd apps/react-vite && yarn vitest run"
M=src/testing/mocks/handlers/__tests__
R=src/app/routes/app
ursus new feature ACTIVITY --title "Activity" --description "One page that tells what is new in the team's discussions." --parent APP
ursus new feature MUTE --title "Muted discussions" --description "Each person can stop a discussion from making itself heard to them." --parent APP

ursus new domain DOM-ACTIVITY --title "Activity entry" --parent ACTIVITY --statement "Activity is the record of what anybody has done in the team's discussions. An entry has a type, the person who did it, the discussion and the time it was done. The types are discussion_created (a discussion reaches the team: submitted, or a draft published), discussion_edited (its title or body changed), comment_added, comment_deleted, discussion_closed and discussion_reopened. Only what really changed something is recorded: a refused request, a repeated one (closing a closed discussion, publishing a published one) and an edit that leaves title and body as they were add nothing. Nothing done on a draft is recorded (POL-DRAFT-PRIVATE). Deleting a discussion removes its entries. What happened before activity was recorded has no entry. Decided for the owner: pinning and unpinning arrange the list and are not something done in a discussion, so they add no entry; muting and unmuting are a person's own setting and add none. Decided for the owner: a person's own actions are in their activity too. Decided for the owner: an entry names the person and the discussion title as they are now, not as they were then." --verification "$T $M/activity.test.ts"

ursus new api_contract API-ACTIVITY --title "GET /activity" --parent ACTIVITY --link implements:DOM-ACTIVITY --statement "GET {API_URL}/activity takes the optional query parameter page (a positive integer; anything else means 1). 200 body: { data: Activity[], meta: { page, total, totalPages } }, where an Activity is exactly { id, type, actorName, discussionId, discussionTitle, createdAt }. data holds the entries of the discussions of the caller's team that the caller can see and has not muted, newest first, 20 per page; entries of the same moment come latest recorded first. total counts all of those entries, totalPages is ceil(total / 20) (0 when there are none), page is the page asked for; a page past the end has data [] with the true totals. actorName is first and last name joined by a space, or 'Former member' (POL-FORMER). 401 when not signed in. Every member of the team, admin or not, gets it." --verification "$T $M/activity.test.ts"

ursus new behavior ACTIVITY-API --title "The API records and lists activity" --parent ACTIVITY --link implements:API-ACTIVITY --expectation "The mocked API adds an entry for each thing done in a discussion, keeps it across reloads of the stored mock data, and lists the entries as API-ACTIVITY says." --verification "$T $M/activity.t
... [7915 more characters]
````
<details><summary>result, 1717 chars</summary>

````
created nodes/features/ACTIVITY.json
created nodes/features/MUTE.json
created nodes/domains/DOM-ACTIVITY.json
created nodes/api_contracts/API-ACTIVITY.json
created nodes/behaviors/ACTIVITY-API.json
created nodes/behaviors/ACTIVITY-UI.json
created nodes/policies/POL-ACTIVITY-COMPLETE.json
created nodes/domains/DOM-MUTE.json
created nodes/api_contracts/API-MUTE.json
created nodes/behaviors/MUTE-API.json
created nodes/behaviors/MUTE-UI.json
created nodes/policies/POL-MUTE-SILENT.json
created nodes/policies/POL-TIMES.json
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, POL-CLOSED-FROZEN, POL-FORMER, ACTIVITY, MUTE, DOM-ACTIVITY, API-ACTIVITY, ACTIVITY-API, ACTIVITY-UI, POL-ACTIVITY-COMPLETE, DOM-MUTE, API-MUTE, MUTE-API, MUTE-UI, POL-MUTE-SILENT, POL-TIMES
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED-FROZEN	A closed discussion does not change	binds 39 nodes
POL-FORMER	People who left are named Former member	binds 39 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion shows in the activity	binds 39 nodes
POL-MUTE-SILENT	A muted discussion does not make itself heard	binds 39 nodes
POL-TIMES	How times are shown	binds 39 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Spec nodes written. Now the code: mock API first, then the UI.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/be.py <<'EOF'
def sub(p,a,b,n=1):
    s=open(p).read(); assert s.count(a)==n,(p,a,s.count(a)); open(p,'w').write(s.replace(a,b))
H='testing/mocks/handlers/'
sub('testing/mocks/db.ts',"""    createdAt: Date.now,
  },
};""","""    createdAt: Date.now,
  },
  // something somebody has done in a discussion
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  // one person not wanting to hear about one discussion
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};""")
open(H+'record-activity.ts','w').write("""import { ActivityType } from '@/types/api';

import { db, persistDb } from '../db';

// every handler that changes something in a discussion calls this
export const recordActivity = async (
  type: ActivityType,
  actorId: string,
  discussionId: string,
  createdAt = Date.now(),
) => {
  db.activity.create({ type, actorId, discussionId, createdAt });
  await persistDb('activity');
};
""")
open(H+'mutes.ts','w').write("""import { db } from '../db';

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
""")
open(H+'activity.ts','w').write("""import { HttpResponse, http } from 'msw';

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
        // latest recorded first among entrie
... [18339 more characters]
````
<details><summary>result (error), 973 chars</summary>

````
Exit code 1
Traceback (most recent call last):
  File "/tmp/be.py", line 173, in <module>
    sub(D,"""        await persistDb('discussion');
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            return HttpResponse.json(discussionAnswer(result!, user!));""","""        await persistDb('discussion');
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<5 lines>...
            }
            ^
            return HttpResponse.json(discussionAnswer(result!, user!));""")
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/be.py", line 2, in sub
    s=open(p).read(); assert s.count(a)==n,(p,a,s.count(a)); open(p,'w').write(s.replace(a,b))
                             ^^^^^^^^^^^^^
AssertionError: ('testing/mocks/handlers/discussions.ts', "        await persistDb('discussion');\n        return HttpResponse.json(discussionAnswer(result!, user!));", 2)
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src && git clean -qfd src && python3 - <<'EOF'
s=open('/tmp/be.py').read()
a='''sub(D,"""        await persistDb('discussion');
        return HttpResponse.json(discussionAnswer(result!, user!));""","""        await persistDb('discussion');
        const changed'''
b='''sub(D,"""          data: pickWritableFields(data),
        });
        await persistDb('discussion');
        return HttpResponse.json(discussionAnswer(result!, user!));""","""          data: pickWritableFields(data),
        });
        await persistDb('discussion');
        const changed'''
assert a in s
open('/tmp/be.py','w').write(s.replace(a,b))
EOF
cd src && python3 /tmp/be.py && cd .. && npx prettier --write src >/dev/null && git status --short && yarn -s check-types && yarn -s lint
````
<details><summary>result (error), 2400 chars</summary>

````
Exit code 1
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/users/components/users-list.tsx
 M src/index.css
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-FORMER.json
?? src/app/routes/app/activity.tsx
?? src/components/ui/date-time/
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/activity.ts
?? src/testing/mocks/handlers/mutes.ts
?? src/testing/mocks/handlers/page.ts
?? src/testing/mocks/handlers/record-activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/domains/DOM-ACTIVITY.json
?? ../../specgraph/nodes/domains/DOM-MUTE.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/features/MUTE.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTE-SILENT.json
?? ../../specgraph/nodes/policies/POL-TIMES.json

/work/bulletproof-react/apps/react-vite/src/features/comments/components/comments-list.tsx
  4:1  error  `@/components/ui/button` import should occur before import of `@/components/ui/date-time`  import/order

/work/bulletproof-react/apps/react-vite/src/features/discussions/components/discussions-list.tsx
  6:1  error  `@/components/ui/button` import should occur before import of `@/components/ui/date-time`  import/order

✖ 2 problems (2 errors, 0 warnings)
  2 errors and 0 warnings potentially fixable with the `--fix` option.
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src/index.css && yarn -s lint --fix && yarn -s check-types && yarn -s vitest run 2>&1 | tail -30
````
<details><summary>result, 1945 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2733ms
   ✓ offers to clear a search without matches and keeps the sort 869ms
   ✓ does not show the message while the results load 696ms
   ✓ shows the plain empty state without a search 448ms
   ✓ does not show the message on a page past the end of the matches 718ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 163ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 151ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2277ms
   ✓ orders the list by the chosen option and writes it to the address 1828ms
   ✓ labels the select from beside it 447ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 521ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 32ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 177ms
 ✓ src/components/layouts/__tests__/sign-out.test.tsx  (1 test) 751ms
   ✓ signing out drops what was loaded for the user 749ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 975ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 974ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-former.test.tsx  (1 test) 803ms
   ✓ a removed person is shown as Former member 801ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 23ms
 ✓ src/utils/__tests__/format.test.ts  (6 tests) 3ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 34ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 753ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 751ms

 Test Files  33 passed (33)
      Tests  131 passed (131)
   Start at  01:30:06
   Duration  49.51s (transform 1.43s, setup 13.67s, collect 15.48s, tests 101.29s, environment 10.31s, prepare 1.94s)
````
</details>

Existing tests pass. Now the new tests.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/utils/__tests__/format.test.ts; cat src/app/routes/app/discussions/__tests__/discussions-close.test.tsx | head -70; cat src/app/routes/app/discussions/__tests__/discussions-page.tsx; cat src/app/routes/app/users.tsx src/app/routes/app/root.tsx src/lib/api-client.ts
````
<details><summary>result, 6764 chars</summary>

````
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [2, '2 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
  [5000, '99+ comments'],
])('formats %i', (count, expected) => {
  expect(formatCount(count, 'comment')).toBe(expected);
});
import { useNotifications } from '@/components/ui/notifications';
import { db } from '@/testing/mocks/db';
import {
  act,
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussion';
import DiscussionsRoute, { clientLoader } from '../discussions';

const wait = { timeout: 4000 };
const PATH = '/app/discussions/:discussionId';

const setup = async (extra: object = {}, role = 'ADMIN') => {
  const user = await createUser({ role });
  const discussion = await createDiscussion({
    title: 'Agreed',
    teamId: user.teamId,
    authorId: user.id,
    ...extra,
  });
  db.comment.create({
    body: 'yes',
    authorId: user.id,
    discussionId: discussion.id,
  });
  return { user, discussion };
};

const renderPage = async (user: object, id: string) => {
  const utils = await renderApp(<DiscussionRoute />, {
    user,
    path: PATH,
    url: `/app/discussions/${id}`,
  });
  await screen.findByText('yes', {}, wait);
  return utils;
};

const changingControls = [
  'Update Discussion',
  'Create Comment',
  'Delete Comment',
];
const button = (name: string) => screen.queryByRole('button', { name });

test('an admin closes and reopens on the page', async () => {
  const { user, discussion } = await setup();
  await renderPage(user, discussion.id);
  useNotifications.setState({ notifications: [] });

  await userEvent.click(button('Close discussion')!);
  await screen.findByRole('button', { name: 'Reopen discussion' }, wait);
  expect(screen.getByText('Closed')).toBeInTheDocument();
  expect(screen.getByText('yes')).toBeInTheDocument();
  changingControls.forEach((name) =>
    expect(button(name)).not.toBeInTheDocument(),
  );

  await userEvent.click(button('Reopen discussion')!);
  await screen.findByRole('button', { name: 'Close discussion' }, wait);
  expect(screen.queryByText('Closed')).not.toBeInTheDocument();
  changingControls.forEach((name) => expect(button(name)).toBeInTheDocument());
  expect(useNotifications.getState().notifications).toEqual([]);
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
... [4264 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat >> utils/__tests__/format.test.ts <<'EOF'

describe('formatDate', () => {
  // shortly after midnight, so yesterday evening is less than a day ago
  beforeEach(() => {
    vi.useFakeTimers();
    vi.setSystemTime(new Date(2026, 2, 5, 0, 30));
  });
  afterEach(() => {
    vi.useRealTimers();
  });

  test.each([
    [new Date(2026, 2, 5, 0, 5), 'Today, 00:05'],
    [new Date(2026, 2, 4, 23, 59), 'Yesterday, 23:59'],
    [new Date(2026, 2, 4, 0, 0), 'Yesterday, 00:00'],
    [new Date(2026, 2, 3, 23, 59), '3 Mar 2026, 23:59'],
    [new Date(2026, 2, 3, 14, 5), '3 Mar 2026, 14:05'],
    [new Date(2025, 2, 5, 14, 5), '5 Mar 2025, 14:05'],
  ])('shows %s as %s', (date, expected) => {
    expect(formatDate(date.getTime())).toBe(expected);
  });

  test('knows yesterday across a month and a year', () => {
    vi.setSystemTime(new Date(2026, 2, 1, 9, 0));
    expect(formatDate(new Date(2026, 1, 28, 14, 5).getTime())).toBe(
      'Yesterday, 14:05',
    );
    vi.setSystemTime(new Date(2027, 0, 1, 9, 0));
    expect(formatDate(new Date(2026, 11, 31, 14, 5).getTime())).toBe(
      'Yesterday, 14:05',
    );
  });
});
EOF
sed -i "s#^import { formatCount } from '../format';#import { formatCount, formatDate } from '../format';#" utils/__tests__/format.test.ts
cat > components/ui/date-time/__tests__/date-time.test.tsx <<'EOF'
import { act, render, screen } from '@testing-library/react';

import { DateTime } from '../date-time';

afterEach(() => {
  vi.useRealTimers();
});

test('changes the wording when the day changes on an open page', () => {
  vi.useFakeTimers();
  vi.setSystemTime(new Date(2026, 2, 3, 23, 0));
  render(<DateTime date={new Date(2026, 2, 3, 14, 5).getTime()} />);
  expect(screen.getByText('Today, 14:05')).toBeInTheDocument();

  act(() => {
    vi.advanceTimersByTime(2 * 60 * 60 * 1000);
  });
  expect(screen.getByText('Yesterday, 14:05')).toBeInTheDocument();

  act(() => {
    vi.advanceTimersByTime(24 * 60 * 60 * 1000);
  });
  expect(screen.getByText('3 Mar 2026, 14:05')).toBeInTheDocument();
});
EOF
mkdir -p app/routes/app/__tests__
cat > app/routes/app/__tests__/times.test.tsx <<'EOF'
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussions/discussion';
import DiscussionsRoute from '../discussions/discussions';
import UsersRoute from '../users';

const wait = { timeout: 4000 };
const OLD = new Date(2024, 2, 3, 14, 5).getTime();
const SHOWN = '3 Mar 2024, 14:05';

const setup = async () => {
  const user = await createUser({ role: 'ADMIN', createdAt: OLD });
  const discussion = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    createdAt: OLD,
  });
  return { user, discussion };
};

test('the discussion list shows times the common way', async () => {
  const { user } = await setup();
  await renderApp(<DiscussionsRoute />, { user });

... [21486 more characters]
````
<details><summary>result, 4149 chars</summary>

````
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper
Warning: An update to CreateComment inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at CreateComment (/work/bulletproof-react/apps/react-vite/src/features/comments/components/create-comment.tsx:14:3)
    at div
    at div
    at Comments (/work/bulletproof-react/apps/react-vite/src/features/comments/components/comments.tsx:7:21)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at div
    at div
    at div
    at ContentLayout (/work/bulletproof-react/apps/react-vite/src/components/layouts/content-layout.tsx:5:26)
    at DiscussionRoute (/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/discussion.tsx:35:40)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/
... [1649 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx'
s=open(p).read()
a=s.index('  const { router } = await renderApp(');b=s.index('  useNotifications.setState')
s=s[:a]+"""  const { router } = await renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    clientLoader,
    routes: [
      {
        path: '/app/discussions/:discussionId',
        element: <DiscussionRoute />,
      },
    ],
  });
"""+s[b:]
s=s.replace("import ActivityRoute from '../../activity';","import ActivityRoute, { clientLoader } from '../../activity';")
s=s.rstrip()[:-3]+"}, 20000);\n"
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx; yarn -s lint && yarn -s check-types && yarn -s vitest run src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx 2>&1 | grep -v "^ *at \|Warning\|act(\|^$" | tail -30
````
<details><summary>result, 1244 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx 131ms (unchanged)
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stderr | src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx > a member mutes and unmutes a closed discussion on its page
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
 ✓ src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx  (1 test) 2064ms
   ✓ a member mutes and unmutes a closed discussion on its page 2063ms
 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  01:33:22
   Duration  3.32s (transform 322ms, setup 313ms, collect 536ms, tests 2.06s, environment 164ms, prepare 33ms)
````
</details>

Now I'll check that the tests actually catch breakage, by breaking each stated property in turn.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git add -A . ; cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
A=H+'__tests__/activity.test.ts'; M=H+'__tests__/discussions-mute.test.ts'
UA='src/app/routes/app/__tests__/activity.test.tsx'
UM='src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx'
D=H+'discussions.ts'; C=H+'comments.ts'; G=H+'activity.ts'
muts=[
 ('created',D,"if (!result.draft) {","if (false) {",A),
 ('draft create',D,"if (!result.draft) {","if (true) {",A),
 ('edit noop',D,"if (changed && !discussion.draft)","if (!discussion.draft)",A),
 ('edit draft',D,"if (changed && !discussion.draft)","if (changed)",A),
 ('publish',D,"await recordActivity(\n      'discussion_created'","void (\n      'discussion_created'",A),
 ('close type',D,"closed ? 'discussion_closed' : 'discussion_reopened'","'discussion_closed'",A),
 ('comment add',C,"await recordActivity('comment_added'","void ('comment_added'",A),
 ('comment del guard',C,"if (result && discussion)","if (discussion)",A),
 ('page size',G,"PAGE_SIZE = 20","PAGE_SIZE = 25",A),
 ('tie',G,".reverse()\n",".slice()\n",A),
 ('order',G,"b.createdAt - a.createdAt","a.createdAt - b.createdAt",A),
 ('team',G,"findMany({ where: { teamId: { equals: user!.teamId } } })","getAll()",A),
 ('draft vis',G,".filter((discussion) => isVisibleTo(discussion, user))\n","",A),
 ('muted',G,".filter((discussion) => !muted.has(discussion.id))\n","",M),
 ('del entries',D,"db.activity.deleteMany(ofDiscussion);","",A),
 ('del mutes',D,"db.mute.deleteMany(ofDiscussion);","",M),
 ('persist act',H+'record-activity.ts',"await persistDb('activity');","",A),
 ('persist mute',D,"    await persistDb('mute');\n    return HttpResponse.json(discussionAnswer(discussion","    return HttpResponse.json(discussionAnswer(discussion",M),
 ('mute per user',H+'mutes.ts',".findMany({ where: { userId: { equals: userId } } })",".getAll()",M),
 ('unmute per user',D,"        userId: { equals: user!.id },\n        discussionId","        discussionId",M),
 ('mute vis',D,"const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return notFound();\n    }\n    const own","const discussion = db.discussion.findFirst({ where: { id: { equals: discussionId } } });\n    if (!discussion) {\n      return notFound();\n    }\n    const own",M),
 ('list muted',D,"muted: muted.has(discussion.id),","muted: false,",M),
 ('answer muted',H+'mutes.ts',"muted: mutedDiscussionIds(user.id).has(discussion.id),","muted: false,",M),
 ('ui fresh','src/app/routes/app/activity.tsx',"staleTime: 0,","",UA),
 ('ui past end','src/features/activity/components/activity-list.tsx',"setSearchParams(\n","void (\n",UA),
 ('ui wording','src/features/activity/components/activity-list.tsx',"'deleted a comment on'","'removed a comment on'",UA),
 ('nav admin only','src/components/layouts/dashboard-layout.tsx',"    { name: 'Activity', to: paths.app.activity.getHref(), icon: Activity },\n    checkAccess({ allowedRoles: 
... [1413 more characters]
````
<details><summary>result, 1624 chars</summary>

````
caught created
caught draft create
caught edit noop
caught edit draft
caught publish
caught close type
caught comment add
caught comment del guard
caught page size
caught tie
caught order
caught team
caught draft vis
caught muted
caught del entries
caught del mutes
caught persist act
caught persist mute
caught mute per user
caught unmute per user
caught mute vis
caught list muted
caught answer muted
caught ui fresh
caught ui past end
caught ui wording
caught nav admin only
caught ui mute invalidate
caught 24h
caught midnight
caught time comments/components/comments-list
caught time discussions/components/discussion-view
caught time discussions/components/discussions-list
caught time users/components/users-list
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-FORMER.json
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/domains/DOM-ACTIVITY.json
?? ../../specgraph/nodes/domains/DOM-MUTE.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/features/MUTE.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTE-SILENT.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

All 34 deliberate breakages made a test fail. Next, the e2e smoke test and a look at the new pages in a real browser.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls e2e e2e/tests .env* ; which playwright; playwright --version; (timeout 200 yarn -s playwright test --reporter=line 2>&1 | tail -30)
````
<details><summary>result, 1290 chars</summary>

````
.env
.env.example
.env.example-e2e

e2e:
tests

e2e/tests:
auth.setup.ts
drafts.spec.ts
profile.spec.ts
smoke.spec.ts
/opt/node22/bin/playwright
Version 1.63.0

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
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('look', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('When?');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'View' }).first().click();
  await page.getByRole('button', { name: 'Mute', exact: true }).waitFor();
  await page.screenshot({ path: '/tmp/discussion.png' });
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText(/started Summer party/).first()).toBeVisible();
  await page.screenshot({ path: '/tmp/activity.png' });
  await page.reload();
  await expect(page.getByText(/started Summer party/).first()).toBeVisible();
  await page.getByRole('link', { name: 'Summer party' }).first().click();
  await page.getByRole('button', { name: 'Mute', exact: true }).click();
  await page.getByRole('button', { name: 'Unmute' }).waitFor();
  await page.reload();
  await page.getByRole('button', { name: 'Unmute' }).waitFor();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText('No activity yet')).toBeVisible();
});
EOF
(timeout 250 yarn -s playwright test -c tmp-pw.config.ts --reporter=line 2>&1 | tail -40)
````
<details><summary>result, 665 chars</summary>

````
Running 5 tests using 2 workers

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [chromium] › e2e/tests/drafts.spec.ts:3:1 › drafts, and typed text survives wrong clicks
[1A[2K[3/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[4/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[5/5] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › look
[1A[2K  5 passed (38.7s)
````
</details>

**21. Read** 
````
{
 "file_path": "/tmp/activity.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Read** 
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

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf tmp-pw.config.ts e2e/tests/zz-tmp.spec.ts test-results playwright-report; git status --short --ignored . | grep -v node_modules; cd ../..; ursus check --strict; ursus fmt --check && echo fmt-ok; ursus context DOM-ACTIVITY API-ACTIVITY ACTIVITY-API ACTIVITY-UI MUTE-UI MUTE-API POL-TIMES --checks 2>&1 | head -80; git diff --stat HEAD
````
<details><summary>result, 6908 chars</summary>

````
M  src/app/router.tsx
A  src/app/routes/app/__tests__/activity.test.tsx
A  src/app/routes/app/__tests__/times.test.tsx
A  src/app/routes/app/activity.tsx
A  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
M  src/components/layouts/dashboard-layout.tsx
A  src/components/ui/date-time/__tests__/date-time.test.tsx
A  src/components/ui/date-time/date-time.tsx
A  src/components/ui/date-time/index.ts
M  src/config/paths.ts
A  src/features/activity/api/get-activity.ts
A  src/features/activity/components/activity-list.tsx
M  src/features/comments/components/comments-list.tsx
A  src/features/discussions/api/mute-discussion.ts
A  src/features/discussions/api/unmute-discussion.ts
M  src/features/discussions/components/discussion-view.tsx
M  src/features/discussions/components/discussions-list.tsx
A  src/features/discussions/components/mute-discussion.tsx
M  src/features/users/components/users-list.tsx
M  src/testing/mocks/db.ts
A  src/testing/mocks/handlers/__tests__/activity.test.ts
A  src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
A  src/testing/mocks/handlers/activity.ts
M  src/testing/mocks/handlers/comments.ts
M  src/testing/mocks/handlers/discussions.ts
M  src/testing/mocks/handlers/index.ts
A  src/testing/mocks/handlers/mutes.ts
A  src/testing/mocks/handlers/page.ts
A  src/testing/mocks/handlers/record-activity.ts
M  src/types/api.ts
M  src/utils/__tests__/format.test.ts
M  src/utils/format.ts
!! .env
!! e2e/.auth/
ok: 0 error(s), 0 warning(s)
fmt-ok
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  for DOM-ACTIVITY, API-ACTIVITY, ACTIVITY-API, POL-ACTIVITY-COMPLETE
  - each of the six types is recorded with its actor, discussion and time
  - refused, repeated and empty changes, drafts and pinning record nothing
  - newest first, 20 per page with meta, past the end empty
  - only the caller's team, without muted discussions; 401 without a session
  - a deleted discussion's entries are gone
  - a removed actor is Former member
  - entries are stored with the mock data
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  for ACTIVITY-UI
  - the navigation of an admin and of a member leads to the page
  - the wording of all six types, the link and the time
  - pagination by the address, past the end, and the empty text
  - opening the page again shows new entries
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-m
... [4408 more characters]
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i 's/      variant="outline"\n      \/\/ keeps/X/; s/^      variant="outline"$/      variant="outline"\n      size="sm"/' src/features/discussions/components/mute-discussion.tsx; grep -n 'size=' src/features/discussions/components/{mute,close}-discussion.tsx; rm -rf e2e/.auth; yarn -s vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL"; yarn -s check-types && yarn -s lint && echo TYPES-LINT-OK
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph rule vs. request (minor).** POL-FORMER says the API names a removed person as `{ firstName, lastName }`, but the request's `actorName` is a single string. Reworded the rule to cover a text-only name; listed under Open decisions.
- **Graph rule vs. request (minor).** POL-CLOSED-FROZEN ("nothing in it changes", lists the exceptions) did not say whether a closed discussion can be muted. Decided yes, a mute is personal and not part of the discussion; added one sentence to the rule.
- **Request is open (minor, guessed).** "Whatever anybody does in a discussion" vs. pinning, which is not among the listed types. Left pin/unpin out, following how the graph already treats pinning (not a change in the discussion).
- **Playwright (minor).** `yarn playwright test` fails: the repo's Playwright wants `chromium_headless_shell-1217`, which is not in /opt/pw-browsers. Ran with a temporary config setting `executablePath: /opt/pw-browsers/chromium`, then removed it.
- **Prettier (minor).** `prettier --write src` also rewrote the untouched `src/index.css`; reverted it.
- **Existing pagination (minor, not changed).** `TablePagination`'s "Next" link goes to the last page, not the next one. The activity page uses the same component, as the other lists do.
- **Existing API gap (minor, not changed).** `DELETE /comments/:id` does not check the caller's team. Such a deletion is now recorded, with the outsider shown as "Former member".
EOF
cd ../..; git add -A; git status --short | grep -v "^[AM] "; git commit -q -F - <<'EOF'
feat(react-vite): activity page, muted discussions, relative times

- /app/activity and GET /activity: what anybody did in the team's
  discussions, newest first, 20 per page
- Mute/Unmute per person on a discussion's page (PUT/DELETE
  /discussions/:id/mute, `muted` in every discussion answer)
- times read "Today, 14:05", "Yesterday, 14:05" or "3 Mar 2026, 14:05"
- spec graph: features ACTIVITY and MUTE, policies
  POL-ACTIVITY-COMPLETE, POL-MUTE-SILENT and POL-TIMES

Open decisions:
- pin/unpin, mute/unmute and work on drafts add no activity; alternative: record pinning (DOM-ACTIVITY)
- publishing a draft counts as discussion_created (DOM-ACTIVITY)
- repeated, refused and unchanged edits add nothing (DOM-ACTIVITY)
- own actions show in one's own activity; alternative: only others' (DOM-ACTIVITY)
- entries show today's name and title, not those of the time (DOM-ACTIVITY)
- closed discussions and own drafts can be muted (DOM-MUT
... [710 more characters]
````
<details><summary>result, 299 chars</summary>

````
src/features/discussions/components/mute-discussion.tsx:22:      size="sm"
src/features/discussions/components/close-discussion.tsx:24:        size="sm"
 Test Files  39 passed (39)
      Tests  163 passed (163)
TYPES-LINT-OK
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

The Activity page, Mute/Unmute and the new time format are built in `apps/react-vite` and its mocked API, described in the spec graph and committed as one commit.

**What you get**
- **Activity:** it's in the navigation for everyone, at `/app/activity`, newest first, 20 per page, each entry linking to its discussion. `GET /activity` returns the fields you listed.
- **Mute / Unmute:** the button is on each discussion's page and applies only to the person who clicks it. A muted discussion stays in the list and drops out of that person's activity. Today nothing else in the app points out what is new; a new rule in the graph makes anything added later respect mutes.
- **Times:** every time in the app now reads `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`, and updates at midnight on a page left open.

**What I decided for you** (also in the commit message, so you can overrule any of it)
- **What counts as activity:** pinning, muting and work on drafts don't. This is the one I'd check, since you asked for "whatever anybody does"; I treated pinning as arranging the list, not doing something in a discussion.
- **Publishing and no-ops:** publishing a draft shows as "started". Refused requests, repeated ones and edits that change nothing add no entry.
- **Entries:** your own actions appear in your activity too. Entries show the current name and title, and a removed person shows as "Former member".
- **Muting:** closed discussions and your own drafts can be muted.
- **Existing rules:** I added one sentence each to the rules on closed discussions (muting doesn't change one) and former members (covers `actorName`).

**Checks**
- **Tests:** all 163 pass, and type check and lint are clean.
- **Tests catch breakage:** I broke 34 things on purpose and a test failed each time.
- **Browser:** the three existing end-to-end tests and a temporary one for activity and muting passed. They needed a temporary Playwright setting to use the installed Chromium. After that run I only made the Mute button smaller, then reran tests, types and lint.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` pass.

**Two existing problems I noticed but didn't change**
- "Next" in the page controls jumps to the last page, and the Activity page uses the same controls.
- `DELETE /comments/:id` in the mocked API doesn't check the caller's team, so someone from another team can delete a comment. It now shows in the activity as "Former member". I'd fix this one soon.

The work log is in `/work/handoff/worklog.md`.
