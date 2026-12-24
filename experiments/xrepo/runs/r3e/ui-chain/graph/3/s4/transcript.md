# 3 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -3; git status --short; ls . .claude/skills specgraph apps/react-vite apps/react-vite/src/{features,features/*,testing/mocks,testing/mocks/handlers,app,app/routes,app/routes/app,app/routes/app/*}; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs /work/handoff
````
<details><summary>result, 16757 chars</summary>

````
8bbc574 Add the team's activity page, muting of discussions and plain times
2d221de Close discussions, ask before publishing, count comments, name former members
7b0e6a6 Add draft discussions and ask before discarding form input
apps/react-vite/src/app/routes/app/activity.tsx
apps/react-vite/src/app/routes/app/dashboard.tsx
apps/react-vite/src/app/routes/app/profile.tsx
apps/react-vite/src/app/routes/app/root.tsx
apps/react-vite/src/app/routes/app/users.tsx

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

apps/react-vite/src/app:
index.tsx
provider.tsx
router.tsx
routes

apps/react-vite/src/app/routes:
app
auth
landing.tsx
not-found.tsx

apps/react-vite/src/app/routes/app:
__tests__
activity.tsx
dashboard.tsx
discussions
profile.tsx
root.tsx
users.tsx

apps/react-vite/src/app/routes/app/__tests__:
activity.test.tsx
times.test.tsx

apps/react-vite/src/app/routes/app/discussions:
__tests__
discussion.tsx
discussions.tsx

apps/react-vite/src/features:
activity
auth
comments
discussions
teams
users

apps/react-vite/src/features/activity:
api
components

apps/react-vite/src/features/auth:
components

apps/react-vite/src/features/comments:
api
components

apps/react-vite/src/features/discussions:
api
components
hooks
utils

apps/react-vite/src/features/teams:
api

apps/react-vite/src/features/users:
api
components

apps/react-vite/src/testing/mocks:
activity.ts
browser.ts
closed.ts
db.ts
handlers
index.ts
muted.ts
paging.ts
people.ts
server.ts
utils.ts
visibility.ts

apps/react-vite/src/testing/mocks/handlers:
__tests__
activity.ts
auth.ts
comments.ts
discussions.ts
index.ts
teams.ts
users.ts

specgraph:
graph.json
nodes
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus searc
... [14257 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 14831 chars</summary>

````
# Nodes

APP [feature]: Team collaboration app
  ACT [feature]: Activity
    ACT-API-LIST [behavior]: The API serves the team's activity
    ACT-API-MUTE [behavior]: The API keeps who muted what
    ACT-MUTE-UI [behavior]: Mute and Unmute on the discussion's page
    ACT-PAGE [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    API-DISC-MUTE [api_contract]: Mute and unmute endpoints
    DOM-ACT [domain]: Activity entry
    DOM-DISC-MUTE [domain]: Muted discussion
  CLOSE [feature]: Closed discussions
    API-DISC-CLOSE [api_contract]: Close and reopen endpoints
    DISC-CLOSE-API [behavior]: The API closes, reopens and keeps closed discussions as they are
    DISC-CLOSE-UI [behavior]: Close and reopen on the page, Closed in the list
    DOM-DISC-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: Each row shows the number of comments
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit, delete and publish
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
    DRAFT [feature]: Draft discussions
      API-DISC-DRAFT [api_contract]: Draft and publish endpoints
      DISC-DRAFT-API [behavior]: The API saves and publishes drafts and refuses pin and comment on them
      DISC-DRAFT-PRIVATE [behavior]: Other people cannot see or touch a draft through the API
      DISC-DRAFT-SESSION [behavior]: Signing out forgets what was loaded
      DISC-DRAFT-UI [behavior]: Save as draft, see it marked, publish it
      DOM-DISC-DRAFT [domain]: 
... [12331 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context API-ACT DOM-ACT ACT-API-LIST ACT-PAGE PEOPLE-REMOVED DISC-CLOSE-API DISC-CLOSE-UI DOM-DISC-CLOSED DISC-COMMENT-COUNT DISC-DRAFT-API DISC-DRAFT-PRIVATE FORM-DISCARD DISC-DRAFT-SESSION --rule-titles; cat /opt/ursus/docs/minimalism.md | sed -n 1,60p
````
<details><summary>result, 20271 chars</summary>

````
# API-ACT [api_contract]: GET /activity

GET {API_URL}/activity?page=N answers 200 with { data: [{ id, type, actorName, discussionId, discussionTitle, createdAt }], meta: { page, total, totalPages } }: the entries (DOM-ACT) of the discussions of the caller's team, without those the caller muted, newest first (of equal times the later recorded first), 20 per page. actorName is first and last name. total counts all entries the caller gets, totalPages is ceil(total / 20), page is the page asked for, anything but a positive integer means 1. A page past the end has data []. 401 when not signed in.

Rules: the shared ones
In: ACT
Implements: DOM-ACT

# DOM-ACT [domain]: Activity entry

An entry says that a person did something in a discussion at a moment. Its type is one of discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned and discussion_unpinned. The person is who did it (for a deleted comment who deleted it, not who wrote it). A discussion enters the activity as discussion_created when the team learns of it: when it is created published, or when its draft is published. Deleting a discussion removes its entries. The actor's name and the discussion's title are the current ones. Nothing that happened before activity was recorded has an entry.
- Decided for the owner: pinning and unpinning are things done in a discussion and have entries, with two types beyond the owner's first list.
- Decided for the owner: publishing a draft is discussion_created; nothing done to a draft is ever recorded, not even for its author.
- Decided for the owner: an edit that leaves title and body as they were records nothing.

Rules: the shared ones
In: ACT

# ACT-API-LIST [behavior]: The API serves the team's activity

The mocked API records entries as DOM-ACT says and answers GET /activity as API-ACT says.

Rules: the shared ones
In: ACT
Implements: API-ACT, DOM-ACT

# ACT-PAGE [behavior]: The Activity page

'Activity' is in the navigation for everyone and leads to /app/activity, which lists the entries of API-ACT, 20 per page, the page in the address as ?page=N. Each entry reads '<actor> <did what> <title>' with the time, the title linking to the discussion: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned. Opening the page always loads it anew. Previous and Next go one page back and on.
- Decided for the owner: with no entries the page says 'No activity yet'; an addr
... [17771 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing/mocks; cat db.ts utils.ts visibility.ts closed.ts people.ts activity.ts handlers/comments.ts handlers/discussions.ts handlers/index.ts; cat handlers/activity.ts; sed -n 1,80p handlers/users.ts; ls handlers/__tests__ ../../features/*/*/ ../../app/routes/app/discussions/__tests__ ../../lib ../../components/ui
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/496ce6d9-623e-4ef1-ad1c-61ff9828aad7/tool-results/bmawgoack.txt

Preview (first 2KB):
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
  // that a user muted a discussion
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat utils.ts visibility.ts closed.ts people.ts activity.ts 
````
<details><summary>result, 4979 chars</summary>

````
import Cookies from 'js-cookie';
import { delay } from 'msw';

import { db } from './db';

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

export function requireAdmin(user: any) {
  if (user.role !== 'ADMIN') {
    throw Error('Unauthorized');
  }
}
import { db } from './db';

// a draft exists only
... [2479 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/comments.ts handlers/discussions.ts
````
<details><summary>result, 19707 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { recordActivity } from '../activity';
import { closedRefusal } from '../closed';
import { db, persistDb } from '../db';
import { presentAuthor, presentRecord } from '../people';
import { networkDelay, requireAuth } from '../utils';
import { isVisibleTo } from '../visibility';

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

      const teamId =
        db.discussion.findFirst({
          where: {
            id: {
              equals: discussionId,
            },
          },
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
      const discussion = db.discussion.findFirst({
        where: {
          id: {
            equals: data.discussionId ?? '',
          },
          teamId: {
            equals: user?.teamId,
          },
... [17207 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; cat testing/mocks/handlers/index.ts; sed -n 40,120p testing/mocks/handlers/users.ts; cat features/comments/*/*; cat app/router.tsx app/routes/app/root.tsx app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 18280 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { networkDelay } from '../utils';

import { activityHandlers } from './activity';
import { authHandlers } from './auth';
import { commentsHandlers } from './comments';
import { discussionsHandlers } from './discussions';
import { teamsHandlers } from './teams';
import { usersHandlers } from './users';

export const handlers = [
  ...activityHandlers,
  ...authHandlers,
  ...commentsHandlers,
  ...discussionsHandlers,
  ...teamsHandlers,
  ...usersHandlers,
  http.get(`${env.API_URL}/healthcheck`, async () => {
    await networkDelay();
    return HttpResponse.json({ ok: true });
  }),
];
      return HttpResponse.json({ data: result });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as ProfileBody;
      const result = db.user.update({
        where: {
          id: {
            equals: user?.id,
          },
        },
        data,
      });
      await persistDb('user');
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const userId = params.userId as string;
      requireAdmin(user);
      const result = db.user.delete({
        where: {
          id: {
            equals: userId,
          },
          teamId: {
            equals: user?.teamId,
          },
        },
      });
      await persistDb('user');
      // they are not in the team any more: nothing else about them is said
      return HttpResponse.json(result && formerMember());
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
import { useMutation, useQueryClient
... [15780 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; ls lib components/* testing app/routes/app/discussions/__tests__ testing/mocks/handlers/__tests__; cat config/paths.ts types/api.ts testing/test-utils.tsx app/routes/app/users.tsx lib/authorization.tsx lib/api-client.ts
````
<details><summary>result, 11125 chars</summary>

````
app/routes/app/discussions/__tests__:
discussion.test.tsx
discussions-close.test.tsx
discussions-comment-count.test.tsx
discussions-draft.test.tsx
discussions-empty.test.tsx
discussions-fresh.test.tsx
discussions-links.test.tsx
discussions-mute.test.tsx
discussions-page.tsx
discussions-pin.test.tsx
discussions-search.test.tsx
discussions-sort.test.tsx
discussions.test.tsx
former-member.test.tsx

components/errors:
main.tsx

components/layouts:
auth-layout.tsx
content-layout.tsx
dashboard-layout.tsx
index.ts

components/seo:
__tests__
head.tsx
index.ts

components/ui:
button
dialog
drawer
dropdown
form
link
md-preview
notifications
spinner
table

lib:
__tests__
api-client.ts
auth.tsx
authorization.tsx
react-query.ts

testing:
data-generators.ts
mocks
setup-tests.ts
test-utils.tsx

testing/mocks/handlers/__tests__:
activity.test.ts
discussions-close.test.ts
discussions-draft.test.ts
discussions-list.test.ts
discussions-mute.test.ts
discussions-pin.test.ts
discussions-write.test.ts
former-member.test.ts
export const paths = {
  home: {
    path: '/',
    getHref: () => '/',
  },

  auth: {
    register: {
      path: '/auth/register',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/register${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
    login: {
      path: '/auth/login',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/login${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
  },

  app: {
    root: {
      path: '/app',
      getHref: () => '/app',
    },
    dashboard: {
      path: '',
      getHref: () => '/app',
    },
    activity: {
      path: 'activity',
      getHref: () => '/app/activity',
    },
    discussions: {
      path: 'discussions',
      getHref: () => '/app/discussions',
    },
    discussion: {
      path: 'discussions/:discussionId',
      getHref: (id: string) => `/app/discussions/${id}`,
    },
    users: {
      path: 'users',
      getHref: () => '/app/users',
    },
    profile: {
      path: 'profile',
      getHref: () => '/app/profile',
    },
  },
} as const;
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
  total: number
... [8625 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; cat features/discussions/components/{discussion-view,discussions-list}.tsx features/discussions/api/get-discussion*.ts features/users/api/delete-user.ts app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 13985 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { CloseDiscussion } from '../components/close-discussion';
import { DiscussionMark } from '../components/discussion-mark';
import { MuteDiscussion } from '../components/mute-discussion';
import { PublishDiscussion } from '../components/publish-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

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
      {discussion.closed && <DiscussionMark>Closed</DiscussionMark>}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          <MuteDiscussion
            discussionId={discussionId}
            muted={discussion.muted}
          />
          {discussion.draft ? (
            <PublishDiscussion discussionId={discussionId} />
          ) : (
            <CloseDiscussion
              discussionId={discussionId}
              closed={discussion.closed}
            />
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
import { Spinner } from '@/components
... [11485 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/routes/app/activity.tsx features/activity/*/*; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/form-drawer.tsx components/ui/form/form.tsx utils/format.ts; cat features/discussions/components/{close-discussion,discussion-mark}.tsx features/discussions/api/close-discussion.ts testing/mocks/paging.ts testing/mocks/muted.ts; sed -n 40,200p testing/mocks/db.ts; cat testing/data-generators.ts; cat testing/mocks/handlers/activity.ts; cat testing/mocks/handlers/auth.ts testing/mocks/handlers/teams.ts | head -50
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (31KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/496ce6d9-623e-4ef1-ad1c-61ff9828aad7/tool-results/b7jok14y5.txt

Preview (first 2KB):
import { Activity, Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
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

...
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; ursus context DISC-PIN-UI DISC-FRESH POL-CLOSED-FROZEN --rule-titles | head -5; ursus context PEOPLE ACT --outline | head -20; cat specgraph/graph.json | head -80; ls specgraph/nodes; grep -n '"test\|"lint\|check-types\|generate' apps/react-vite/package.json
````
<details><summary>result, 4975 chars</summary>

````
# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.
- Columns: Title, Created At, Comments, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.
- The button's text and accessible name are exactly `Pin` or `Unpin`. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as DeleteDiscussion does). It shows a loading state while its request runs.
# Nodes

PEOPLE [feature]: People who left the team
  PEOPLE-REMOVED [behavior]: Removing a person leaves their writing under Former member
ACT [feature]: Activity
  ACT-API-LIST [behavior]: The API serves the team's activity
  ACT-API-MUTE [behavior]: The API keeps who muted what
  ACT-MUTE-UI [behavior]: Mute and Unmute on the discussion's page
  ACT-PAGE [behavior]: The Activity page
  API-ACT [api_contract]: GET /activity
  API-DISC-MUTE [api_contract]: Mute and unmute endpoints
  DOM-ACT [domain]: Activity entry
  DOM-DISC-MUTE [domain]: Muted discussion

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion', 'Submit' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to asser
... [2475 more characters]
````
</details>

I've read the graph's rules and the comment code. Next I'm checking the UI building blocks, then writing the spec nodes before the code.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; sed -n 75,260p components/layouts/dashboard-layout.tsx
````
<details><summary>result, 4968 chars</summary>

````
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
    { name: 'Activity', to: paths.app.activity.getHref(), icon: Activity },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 'Users',
      to: paths.app.users.getHref(),
      icon: Users,
    },
  ].filter(Boolean) as SideNavigationItem[];

  return (
    <div className="flex min-h-screen w-full flex-col bg-muted/40">
      <aside className="fixed inset-y-0 left-0 z-10 hidden w-60 flex-col border-r bg-black sm:flex">
        <nav className="flex flex-col items-center gap-4 px-2 py-4">
          <div className="flex h-16 shrink-0 items-center px-4">
            <Logo />
          </div>
          {navigation.map((item) => (
            <NavLink
              key={item.name}
              to={item.to}
              end={item.name !== 'Discussions'}
              className={({ isActive }) =>
                cn(
                  'text-gray-300 hover:bg-gray-700 hover:text-white',
                  'group flex flex-1 w-full items-center rounded-md p-2 text-base font-medium',
                  isActive && 'bg-gray-900 text-white',
                )
              }
            >
              <item.icon
                className={cn(
                  'text-gray-400 group-hover:text-gray-300',
                  'mr-4 size-6 shrink-0',
                )}
                aria-hidden="true"
              />
              {item.name}
            </NavLink>
          ))}
        </nav>
      </aside>
      <div className="flex flex-col sm:gap-4 sm:py-4 sm:pl-60">
        <header className="sticky top-0 z-30 flex h-14 items-center justify-between gap-4 border-b bg-background px-4 sm:static sm:h-auto sm:justify-end sm:border-0 sm:bg-transparent sm:px-6">
          <Progress />
          <Drawer>
            <DrawerTrigger asChild>
              <Button size="icon" variant="outline" className="sm:hidden">
                <PanelLeft className="size-5" />
                <span className="sr-only">Toggle Menu</span>
              </Button>
            </DrawerTrigger>
            <DrawerContent

... [2468 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/activity.tsx features/activity/*/*; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/form-drawer.tsx components/ui/form/form.tsx utils/format.ts
````
<details><summary>result, 14730 chars</summary>

````
import { QueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs, redirect, useSearchParams } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { paths } from '@/config/paths';
import { getActivityQueryOptions } from '@/features/activity/api/get-activity';
import { ActivityList } from '@/features/activity/components/activity-list';

const parsePage = (searchParams: URLSearchParams) => {
  const page = Number(searchParams.get('page'));
  return Number.isInteger(page) && page > 0 ? page : 1;
};

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const page = parsePage(new URL(request.url).searchParams);

    // others act at any time: what was loaded before is never good enough
    const activity = await queryClient.fetchQuery({
      ...getActivityQueryOptions(page),
      staleTime: 0,
    });

    const { totalPages } = activity.meta;
    if (totalPages > 0 && page > totalPages) {
      return redirect(`${paths.app.activity.getHref()}?page=${totalPages}`);
    }
    return activity;
  };

const ActivityRoute = () => {
  const [searchParams] = useSearchParams();
  return (
    <ContentLayout title="Activity">
      <ActivityList page={parsePage(searchParams)} />
    </ContentLayout>
  );
};

export default ActivityRoute;
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({
  page,
}: {
  page: number;
}): Promise<{ data: Activity[]; meta: Meta }> => {
  return api.get('/activity', { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useActivity } from '../api/get-activity';

const deeds: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
  discussion_clo
... [12230 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{close-discussion,discussion-mark}.tsx features/discussions/api/close-discussion.ts testing/mocks/{paging,muted}.ts; sed -n 80,200p testing/mocks/db.ts; cat testing/data-generators.ts testing/mocks/handlers/activity.ts; grep -rn "teamId" testing/mocks/handlers/auth.ts; sed -n 1,40p testing/mocks/handlers/users.ts
````
<details><summary>result, 9108 chars</summary>

````
import { Lock, LockOpen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Authorization, ROLES } from '@/lib/authorization';

import { useCloseDiscussion } from '../api/close-discussion';
import { useReopenDiscussion } from '../api/reopen-discussion';

type CloseDiscussionProps = {
  discussionId: string;
  closed: boolean;
};

export const CloseDiscussion = ({
  discussionId,
  closed,
}: CloseDiscussionProps) => {
  // no success message; refusals are reported by the api client
  const closeMutation = useCloseDiscussion();
  const reopenMutation = useReopenDiscussion();

  const mutation = closed ? reopenMutation : closeMutation;
  const label = closed ? 'Reopen discussion' : 'Close discussion';
  const Icon = closed ? LockOpen : Lock;

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <Button
        type="button"
        size="sm"
        variant="outline"
        // keeps the name while the spinner adds its own text
        aria-label={label}
        icon={<Icon className="size-4" />}
        isLoading={mutation.isPending}
        disabled={mutation.isPending}
        onClick={() => mutation.mutate({ discussionId })}
      >
        {label}
      </Button>
    </Authorization>
  );
};
// a word next to a discussion that says what state it is in
export const DiscussionMark = ({ children }: { children: string }) => (
  <span className="ml-2 rounded-md bg-secondary px-2 py-0.5 text-xs font-medium text-secondary-foreground">
    {children}
  </span>
);
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const closeDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/close`);
};

export const useCloseDiscussion = () => {
  const queryClient = useQueryClient();

  return useMutation({
    // pending until the discussion is loaded again, so the button stays busy
    onSuccess: () =>
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      }),
    mutationFn: closeDiscussion,
  });
};
// the `page` query parameter: a positive integer, anything else means 1
export const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(val
... [6608 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components/ui; cat form/unsaved-changes.ts* form/discard-dialog.tsx form/leave-guard.tsx; cat drawer/drawer.tsx | sed -n 30,90p; cat notifications/notifications-store.ts; cat ../../features/discussions/components/publish-discussion.tsx
````
<details><summary>result, 7518 chars</summary>

````
import * as React from 'react';
import { FieldValues, UseFormReturn } from 'react-hook-form';

export type TrackedForm = {
  // the values differ from those the form opened with
  isDirty: boolean;
  // ... and also from those that were sent last
  hasUnsentInput: () => boolean;
};

// provided by whatever can close a form, so that it can ask before doing so
export const TrackFormContext = React.createContext<
  ((form: TrackedForm | null) => void) | null
>(null);

// reports the form to its container; returns what to call when it is sent
export const useTrackForm = <TFormValues extends FieldValues>(
  form: UseFormReturn<TFormValues>,
) => {
  const track = React.useContext(TrackFormContext);
  const sent = React.useRef<string>();
  // reading it here subscribes the component to changes of it
  const { isDirty } = form.formState;
  const { getValues } = form;

  React.useEffect(() => {
    if (!track) return;
    track({
      isDirty,
      hasUnsentInput: () =>
        isDirty && JSON.stringify(getValues()) !== sent.current,
    });
    return () => track(null);
  }, [track, isDirty, getValues]);

  return () => {
    sent.current = JSON.stringify(getValues());
  };
};
import { Button } from '../button';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '../dialog';

type DiscardDialogProps = {
  open: boolean;
  onDiscard: () => void;
  onKeepEditing: () => void;
};

export const DiscardDialog = ({
  open,
  onDiscard,
  onKeepEditing,
}: DiscardDialogProps) => (
  <Dialog open={open} onOpenChange={(isOpen) => !isOpen && onKeepEditing()}>
    <DialogContent className="sm:max-w-[425px]">
      <DialogHeader>
        <DialogTitle>Discard changes?</DialogTitle>
        <DialogDescription>
          What you have entered will be lost.
        </DialogDescription>
      </DialogHeader>
      <DialogFooter>
        {/* first, so that it has the focus when the dialog opens */}
        <Button type="button" variant="outline" onClick={onKeepEditing}>
          Keep editing
        </Button>
        <Button type="button" variant="destructive" onClick={onDiscard}>
          Discard
        </Button>
      </DialogFooter>
    </DialogContent>
  </Dialog>
);
import * as React from 'react';
import { useBlocker } from 'react-router';

import { DiscardDialog } from './discard-dialog';

// Mounted while a form holds changes: asks before another page replaces it
// (e.g. the browser's Back), and has the browse
... [5018 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react; ursus show DISC-CLOSE-API --checks; ursus show POL-ASK-IRREVERSIBLE --checks; ursus show APP; ursus show DOM-ACT --checks; ursus show ACT-PAGE --checks; ursus show API-DISC-LIST --checks; cat apps/react-vite/src/lib/react-query.ts; grep -n "clear\|removeQueries" -r apps/react-vite/src/app/provider.tsx apps/react-vite/src/lib
````
<details><summary>result, 8263 chars</summary>

````
# DISC-CLOSE-API [behavior]: The API closes, reopens and keeps closed discussions as they are

The mocked API closes and reopens as API-DISC-CLOSE says and refuses changes to a closed discussion; after reopening they work again.
--- checks:
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  - close and reopen persist; after reopening, comment and edit work again
--- links out:
implements	API-DISC-CLOSE	Close and reopen endpoints
implements	DOM-DISC-CLOSED	Closed discussion
--- linked from:
contains	CLOSE	Closed discussions
depends_on	DISC-CLOSE-UI	Close and reopen on the page, Closed in the list
# POL-ASK-IRREVERSIBLE [policy, hard]: What cannot be taken back asks first

Everything in the app that cannot be taken back, whatever is added later too, asks before it happens, as deleting a discussion does: in a dialog with a 'Cancel' button and one that has the name of the action, such as 'Publish'. The dialog opens with the focus on Cancel, so that pressing Enter twice does nothing irreversible. That covers publishing a draft and deleting a discussion, a comment or a user. Decided for the owner: sending a form that creates something its author can delete again (Submit in Create Discussion and Create Comment) or edits it does not ask; filling in and sending the form is the deliberate step. Closing a changed form keeps its own dialog (POL-FORM-DISCARD).
--- checks:
cd apps/react-vite && yarn vitest run src/components/ui/dialog/confirmation-dialog src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  - Publish opens a dialog with Cancel and Publish; Cancel publishes nothing, Publish publishes
  - a confirmation dialog opens with the focus on Cancel
--- links out:
constrains	APP	Team collaboration app
--- linked from:
# APP [feature]: Team collaboration app

The app of apps/react-vite, where teams hold discussions, comment on them, see what happened in them, close them and manage their members, including the mocked API that stands in for the backend.
--- links out:
contains	ACT	Activity
contains	CLOSE	Closed discussions
contains	DISC	Find and pin discussions
contains	FORMS	Forms keep what was typed
contains	PEOPLE	People who left the team
--- linked from:
constrains	POL-ACTIVITY-COMPLETE	Whatever anybody does in a discussion is in the activity
constrains	POL-ASK-IRREVERSIBLE	What cannot be taken back asks first
constrains	POL-CLOSED-FROZEN	Nothing in a closed discussion changes
constrains	POL-COUN
... [5763 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -rn "409" --include=*.tsx --include=*.ts . | grep -v __tests__ | grep -v handlers; cat app/provider.tsx | sed -n 20,80p; sed -n 80,110p lib/auth.tsx
````
<details><summary>result, 2479 chars</summary>

````
./app/provider.tsx:27:        // 409: what was loaded is outdated, e.g. a discussion has been closed
./app/provider.tsx:29:          if (isAxiosError(error) && error.response?.status === 409) {
./testing/mocks/closed.ts:5:  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
};

export const AppProvider = ({ children }: AppProviderProps) => {
  const [queryClient] = React.useState(() => {
    const client: QueryClient = new QueryClient({
      defaultOptions: queryConfig,
      mutationCache: new MutationCache({
        // 409: what was loaded is outdated, e.g. a discussion has been closed
        onError: (error) => {
          if (isAxiosError(error) && error.response?.status === 409) {
            client.invalidateQueries();
          }
        },
      }),
    });
    return client;
  });

  return (
    <React.Suspense
      fallback={
        <div className="flex h-screen w-screen items-center justify-center">
          <Spinner size="xl" />
        </div>
      }
    >
      <ErrorBoundary FallbackComponent={MainErrorFallback}>
        <HelmetProvider>
          <QueryClientProvider client={queryClient}>
            {import.meta.env.DEV && <ReactQueryDevtools />}
            <Notifications />
            <AuthLoader
              renderLoading={() => (
                <div className="flex h-screen w-screen items-center justify-center">
                  <Spinner size="xl" />
                </div>
              )}
            >
              {children}
            </AuthLoader>
          </QueryClientProvider>
        </HelmetProvider>
      </ErrorBoundary>
    </React.Suspense>
  );
};
const auth = configureAuth(authConfig);

export const { useUser, AuthLoader } = auth;

// What was loaded for one user (their drafts, for one) must never be shown to
// the next one, so a change of user drops everything but the user itself.
const useForgetLoadedData = () => {
  const queryClient = useQueryClient();
  return React.useCallback(
    () =>
      queryClient.removeQueries({
        predicate: (query) => query.queryKey[0] !== userKey[0],
      }),
    [queryClient],
  );
};

export const useLogin = (options?: Parameters<typeof auth.useLogin>[0]) => {
  const forget = useForgetLoadedData();
  return auth.useLogin({
    ...options,
    onSuccess: (...args) => {
      forget();
      options?.onSuccess?.(...args);
    },
  });
};

export const useRegister = (
  options?: Parameters<typeof auth.useRegister>[0],
) => {
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/g.sh <<'EOF'
set -e
V='cd apps/react-vite && yarn vitest run'
ursus new feature ANSWER --parent APP --title "Answered questions" --text "The comment that answers a discussion is marked, so that readers find it first."
ursus new domain DOM-ANSWER --parent ANSWER --title "Answer" --text "A comment is the answer of its discussion or not (isAnswer: boolean, false when created; no create request sets it). A discussion has at most one answer: marking another comment replaces it. A discussion is answered (answered: boolean) while it has one; deleting the answer leaves it unanswered. The person who started the discussion, while in the team, and the ADMINs of its team mark and unmark; nobody else does." \
  --verification "$V src/testing/mocks/handlers/__tests__/answers.test.ts" --assert "one answer at most" --assert "deleting the answer makes the discussion unanswered" --assert "a create request cannot set isAnswer"
ursus new api_contract API-ANSWER --parent ANSWER --title "PUT and DELETE /comments/:id/answer" --text "PUT {API_URL}/comments/:commentId/answer marks the comment as the answer and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment as GET /comments shows it, persisted. Refusals change nothing and answer { message }: 401 when not signed in; 404 'Comment not found' when the id is not a comment of a discussion of the caller's team that the caller can see; 403 for anybody who is neither an ADMIN nor the discussion's author; 409 'Discussion is closed'. Marking the answer and unmarking a comment that is not the answer succeed and change nothing. Every comment in every answer has the boolean isAnswer, every discussion the boolean answered. GET /comments lists the answer first, before the pages are cut, and the others in their order." \
  --link implements:DOM-ANSWER \
  --verification "$V src/testing/mocks/handlers/__tests__/answers.test.ts" --assert "401, 404, 403 and 409 change nothing" --assert "answer first across pages" --assert "isAnswer and answered in the responses"
ursus new behavior ANSWER-API --parent ANSWER --title "The API keeps which comment answers a discussion" --text "The mocked API marks and unmarks as API-ANSWER says, keeps the answer as DOM-ANSWER says and records each change in the activity." \
  --link implements:API-ANSWER --link implements:DOM-ANSWER \
  --verification "$V src/testing/mocks/handlers/__tests__/answers.test.ts" --assert "mark, replace and unmark persist; author and admin may" --assert "a change records answer_marked or answer_unmarked; a request that changes nothing records nothing"
ursus new behavior ANSWER-UI --parent ANSWER --title "Mark and unmark the answer, Answered in the list" --text "The discussion's author and admins get 'Mark as answer' at each comment that is not the answer and 'Unmark answer' at the one that is; neither asks, since each can be undone. The answer is the first comment on the page and carries the word 'Answ
... [7537 more characters]
````
<details><summary>result, 1070 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Changed: APP, POL-ASK-IRREVERSIBLE, POL-CLOSED-FROZEN, PEOPLE-REMOVED, POL-ACTIVITY-COMPLETE, DOM-ACT, ACT-PAGE, ANSWER, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORT, POL-REPORT-CONFIDENTIAL, DOM-REPORT, API-REPORT, REPORT-API, REPORT-SEND-UI, REPORT-PAGE

Not edited, but built on a change. Read each one:
ACT-API-LIST	The API serves the team's activity	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT
ACT-MUTE-UI	Mute and Unmute on the discussion's page	via ACT-PAGE

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-ASK-IRREVERSIBLE	What cannot be taken back asks first	binds 39 nodes
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 39 nodes
POL-ACTIVITY-COMPLETE	Whatever anybody does in a discussion is in the activity	binds 39 nodes
POL-REPORT-CONFIDENTIAL	A report is between the reporter and the admins	binds 39 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Spec written and passing `check --strict`. Now the mocked API.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > /tmp/e.py <<'EOF'
import re
def sub(f, a, b, n=1):
    s = open(f).read()
    assert s.count(a) >= 1, (f, a)
    s = s.replace(a, b, n)
    open(f, 'w').write(s)

f='testing/mocks/db.ts'
sub(f,"""    discussionId: String,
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

f='testing/mocks/activity.ts'
sub(f,"import { db, persistDb } from './db';","import { db, persistDb } from './db';\nimport { forgetReports } from './reports';")
sub(f,"""  db.mute.deleteMany({ where });
  await""","""  db.mute.deleteMany({ where });
  await forgetReports(
    db.comment.findMany({ where }).map((comment) => comment.id),
  );
  await""")

open('testing/mocks/reports.ts','w').write("""import { db, persistDb } from './db';

// reports go with what they are about
export const forgetReports = async (commentIds: string[]) => {
  db.report.deleteMany({ where: { commentId: { in: commentIds } } });
  await persistDb('report');
};
""")

open('testing/mocks/answers.ts','w').write("""import { db } from './db';

export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;
""")

f='testing/mocks/handlers/discussions.ts'
sub(f,"import { forgetDiscussion, recordActivity } from '../activity';","import { forgetDiscussion, recordActivity } from '../activity';\nimport { isAnswered } from '../answers';")
sub(f,"""          muted: isMuted(userId, discussion.id),
        }
      : null,""","""          muted: isMuted(userId, discussion.id),
          answered: isAnswered(discussion.id),
        }
      : null,""")
sub(f,"""          muted: isMuted(user?.id, discussion.id),
          commentCount""","""          muted: isMuted(user?.id, discussion.id),
          answered: isAnswered(discussion.id),
          commentCount""")
sub(f,"""          muted: isMuted(user?.id, discussion.id),
        };""","""          muted: isMuted(user?.id, discussion.id),
          answered: isAnswered(discussion.id),
        };""")
# the answer of a deleted discussion is taken before its data goes
f='testing/mocks/handlers/comments.ts'
sub(f,"import { presentAuthor, presentRecord } from '../people';","import { presentAuthor, presentRecord } from '../people';\nimport { forgetReports } from '../reports';")
sub(f,"""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map(""","""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },

... [12840 more characters]
````
<details><summary>result, 927 chars</summary>

````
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
  mutationConfig,
}: UseDeleteDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteDiscussion,
  });
};
````
</details>

**20. Bash** 
````
cat > /tmp/f.py <<'EOF'
import os
def sub(f, a, b, n=1):
    s = open(f).read()
    assert a in s, (f, a)
    open(f, 'w').write(s.replace(a, b, n))
def w(f, s):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f,'w').write(s)

sub('features/discussions/api/delete-discussion.ts',"""        queryKey: getDiscussionsQueryOptions().queryKey,
      });
""","""        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      // its comments' reports are gone with it
      queryClient.removeQueries({ queryKey: ['reports'] });
""")

f='components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx'
sub(f,"""  triggerButton: React.ReactElement;
  confirmButton""","""  // without one, `open` and `onOpenChange` say when the dialog is shown
  triggerButton?: React.ReactElement;
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
  confirmButton""")
sub(f,"""  isDone = false,
}: ConfirmationDialogProps) => {
  const { close, open, isOpen } = useDisclosure();""","""  isDone = false,
  open: openProp,
  onOpenChange,
}: ConfirmationDialogProps) => {
  const disclosure = useDisclosure();
  const isOpen = openProp ?? disclosure.isOpen;
  const { open } = disclosure;
  const close = React.useCallback(() => {
    disclosure.close();
    onOpenChange?.(false);
  }, [disclosure.close, onOpenChange]); // eslint-disable-line react-hooks/exhaustive-deps""")
sub(f,"""      <DialogTrigger asChild>{triggerButton}</DialogTrigger>""","""      {triggerButton && (
        <DialogTrigger asChild>{triggerButton}</DialogTrigger>
      )}""")

w('features/comments/api/set-answer.ts',"""import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Comment } from '@/types/api';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const setAnswer = ({
  commentId,
  isAnswer,
}: {
  commentId: string;
  isAnswer: boolean;
}): Promise<Comment> => {
  const url = `/comments/${commentId}/answer`;
  return isAnswer ? api.put(url) : api.delete(url);
};

export const useSetAnswer = ({ discussionId }: { discussionId: string }) => {
  const queryClient = useQueryClient();

  return useMutation({
    // pending until the comments are loaded again, so the button stays busy
    onSuccess: () =>
      Promise.all([
        queryClient.invalidateQueries({
          queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
        }),
        // the discussion and the lists say whether it is answered
        queryClient.invalidateQueries({ queryKey: ['discussions'] }),
      ]),
    mutationFn: setAnswer,
  });
};
""")

w('features/comments/components/mark-answer.tsx',"""import { Check, X } from 'lucide-react';

import { Button } from '@/components/ui/button';

import { useSetAnswer } from '../api/set-answer';

type MarkAnswerProps = {
  id: string;
  discussionId: string;
  isAnswer: boolean;
};

export const MarkAnswer = ({ id, discussionId, isAnswer }: MarkAnswerProps) => {
  // no
... [35850 more characters]
````
<details><summary>result, 5328 chars</summary>

````
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 54ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 620ms
   ✓ the protected route keeps the query in redirectTo 379ms
 ✓ src/utils/__tests__/format-date.test.ts  (8 tests) 41ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 30ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1219ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1217ms
 ✓ src/utils/__tests__/format.test.ts  (6 tests) 4ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 753ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 751ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 38ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/testing/mocks/handlers/__tests__/answers.test.ts > refusals change nothing
AssertionError: expected [ 'answer_marked', …(2) ] to deeply equal []

- Expected
+ Received

- Array []
+ Array [
+   "answer_marked",
+   "answer_marked",
+   "answer_unmarked",
+ ]

 ❯ src/testing/mocks/handlers/__tests__/answers.test.ts:106:19
    104|   }
    105|   expect(answers()).toEqual(['answer']);
    106|   expect(types()).toEqual([]);
       |                   ^
    107| });
    108| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > a report is refused
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:99:29
     97|     body: { message: 'You cannot report your own comment' },
     98|   });
     99|   expect(db.report.count()).toBe(0);
       |                             ^
    100| });
    101| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their comment or discussion, and no others do
AssertionError: expected 5 to be 3 // Object.is equality

- Expected
+ Received

- 3
+ 5

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:141:31
    139|     // a refused deletion keeps the report
    140|     await callApi(reporter, 'DELETE', `/comments/${deleted.id}`);
    141|     expect(db.report.count()).toBe(3);
       |                               ^
    142| 
    143|     await callApi(writer, 'DELETE', `/comments/${deleted.id}`);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  2 failed | 41 passed (43)
      Tests  3 failed | 184 passed (187)

... [2828 more characters]
````
</details>

The database persists between tests in a file, so my absolute counts were wrong. I'll scope them to each test's own data, and undo Prettier's unrelated change to `index.css`.


**21. Bash** 
````
git checkout -q src/index.css && cat > /tmp/t.py <<'EOF'
def sub(f, a, b, n=-1):
    s = open(f).read()
    assert a in s, (f, a)
    open(f, 'w').write(s.replace(a, b, n))
d='src/testing/mocks/handlers/__tests__/'
a=d+'answers.test.ts'
sub(a,"""const answers = () =>
  db.comment
    .getAll()
    .filter((comment) => comment.isAnswer)""","""// the database keeps what earlier tests made: only the latest discussion counts
const latest = () => db.discussion.getAll().at(-1)!.id;

const answers = () =>
  db.comment
    .getAll()
    .filter((c) => c.discussionId === latest() && c.isAnswer)""")
sub(a,"const types = () => db.activity.getAll().map((entry) => entry.type);","""const types = () =>
  db.activity
    .getAll()
    .filter((entry) => entry.discussionId === latest())
    .map((entry) => entry.type);""")
r=d+'reports.test.ts'
s=open(r).read()
s=s.replace("""const list = async""","""// the database keeps what earlier tests made: count only this test's reports
const reportsOf = (...comments: { id: string }[]) =>
  db.report
    .getAll()
    .filter((r) => comments.some(({ id }) => id === r.commentId))
    .map((r) => r.commentId);

const list = async""")
s=s.replace("""    expect(db.comment.count()).toBe(2);
    expect(db.activity.count()).toBe(0);""","""    // neither the comment nor the activity is touched
    expect(db.comment.findFirst({ where: { id: { equals: one.id } } })).not.toBe(
      null,
    );
    expect(activityOf(discussion.id)).toEqual([]);""")
s=s.replace("""  const { id } = comment('one');

  for""","""  const one = comment('one');
  const { id } = one;

  for""")
s=s.replace("""  expect(db.report.count()).toBe(0);
});""","""  expect(reportsOf(one)).toEqual([]);
});""")
s=s.replace("""  const { admin, writer, reporter, stranger, comment } = await setup();
  const { id } = (await report(reporter, comment('one').id)).body;""","""  const { admin, writer, reporter, stranger, discussion, comment } =
    await setup();
  const { id } = (await report(reporter, comment('one').id)).body;""")
s=s.replace("""  expect(await list(admin)).toHaveLength(1);
  expect(db.activity.count()).toBe(0);""","""  expect(await list(admin)).toHaveLength(1);
  expect(activityOf(discussion.id)).toEqual([]);""")
s=s.replace("""    expect(db.report.count()).toBe(3);""","""    expect(reportsOf(deleted, kept, other)).toHaveLength(3);""")
s=s.replace("""    expect(db.report.getAll().map((r) => r.commentId)).toEqual([
      kept.id,
      other.id,
    ]);""","""    expect(reportsOf(deleted, kept, other)).toEqual([kept.id, other.id]);""")
s=s.replace("""    expect(db.report.getAll().map((r) => r.commentId)).toEqual([other.id]);""","""    expect(reportsOf(deleted, kept, other)).toEqual([other.id]);""")
s=s.replace("""const report = (user""","""const activityOf = (discussionId: string) =>
  db.activity.getAll().filter((e) => e.discussionId === discussionId);

const report = (user""")
open(r,'w').write(s)
# UI tests: same
u='src/app/routes/app/discussions/__tests__
... [1230 more characters]
````
<details><summary>result, 2188 chars</summary>

````
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-report.test.tsx
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:87:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:25:24)
    at wrapper

 ✓ src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx  (7 tests) 5670ms
   ✓ marking moves the comment first with the word Answer; unmarking takes it away 1765ms
   ✓ buttons for the author 728ms
   ✓ buttons for an admin 678ms
   ✓ buttons for another member 667ms
   ✓ buttons for the author of a closed one 683ms
   ✓ buttons for an admin on a closed one 675ms
   ✓ the list says Answered in the row of answered ones only 470ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-report.test.tsx  (5 tests) 4290ms
   ✓ Report is at others' comments only (closed: false) 826ms
   ✓ Report is at others' comments only (closed: true) 675ms
   ✓ sending asks first: Cancel sends nothing, confirming sends and closes 1189ms
   ✓ an empty reason is refused in the form 787ms
   ✓ closing a changed form asks 811ms

 Test Files  5 passed (5)
      Tests  26 passed (26)
   Start at  22:47:11
   Duration  14.60s (transform 1.47s, setup 3.93s, collect 4.70s, tests 25.61s, environment 2.14s, prepare 416ms)
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run discussion-answer discussion-report src/app/routes/app/__tests__/reports 2>&1 | grep -E "Warning|Error:" | sort | uniq -c | head
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
M=[
('src/testing/mocks/handlers/comments.ts',"user?.role !== 'ADMIN' && discussion.authorId","false && discussion.authorId",'answers'),
('src/testing/mocks/handlers/comments.ts',"    if (discussion.closed) {\n      return closedRefusal();\n    }\n    if (comment.isAnswer","    if (comment.isAnswer",'answers'),
('src/testing/mocks/handlers/comments.ts',"discussionId: { equals: discussion.id },\n            isAnswer","discussionId: { equals: 'x' },\n            isAnswer",'answers'),
('src/testing/mocks/handlers/comments.ts',"Number(b.isAnswer) - Number(a.isAnswer)","0",'answers'),
('src/testing/mocks/handlers/comments.ts',"if (comment.isAnswer !== isAnswer)","if (true)",'answers'),
('src/testing/mocks/handlers/comments.ts',"if (result) await forgetReports([result.id]);","await forgetReports([commentId]);",'reports'),
('src/testing/mocks/handlers/comments.ts',"if (result) await forgetReports([result.id]);","",'reports'),
('src/testing/mocks/activity.ts',"  await forgetReports(\n    db.comment.findMany({ where }).map((comment) => comment.id),\n  );","",'reports'),
('src/testing/mocks/comments.ts',"      teamId: { equals: user?.teamId },\n","",'reports answers'),
('src/testing/mocks/handlers/reports.ts',"if (user?.role !== 'ADMIN')","if (false)",'reports'),
('src/testing/mocks/handlers/reports.ts',"typeof data.reason === 'string' ? data.reason.trim()","typeof data.reason === 'string' ? data.reason",'reports'),
('src/testing/mocks/handlers/reports.ts',"found.comment.authorId === user?.id","false",'reports'),
('src/testing/mocks/handlers/reports.ts',"b.report.createdAt - a.report.createdAt","a.report.createdAt - b.report.createdAt",'reports.test.ts'),
('src/features/comments/components/comments-list.tsx',"comment.author?.id !== user.data?.id &&","true &&",'discussion-report'),
('src/features/comments/components/comments-list.tsx',"canMarkAnswer && !isClosed","canMarkAnswer",'discussion-answer'),
('src/lib/authorization.tsx',"|| discussion.author?.id === user.id","",'discussion-answer'),
('src/features/comments/components/report-comment.tsx',"onSubmit={(values) => setUnconfirmed(values as ReportCommentInput)}","onSubmit={(values) => reportMutation.mutate({ data: values as ReportCommentInput })}",'discussion-report'),
('src/features/discussions/components/discussions-list.tsx',"{answered && <Mark>Answered</Mark>}","<Mark>Answered</Mark>",'discussion-answer'),
('src/app/routes/app/reports.tsx',"allowedRoles={[ROLES.ADMIN]}","allowedRoles={[ROLES.ADMIN, ROLES.USER]}",'__tests__/reports.test.tsx'),
('src/features/reports/api/get-reports.ts',"staleTime: 0,","",'__tests__/reports.test.tsx'),
]
for f,a,b,t in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.r
... [251 more characters]
````
<details><summary>result, 2308 chars</summary>

````
      1 Warning: An update to CreateComment inside a test was not wrapped in act(...).
      1 Warning: An update to DeleteComment inside a test was not wrapped in act(...).
      1 Warning: An update to Notifications inside a test was not wrapped in act(...).
      2 Warning: An update to RouterProvider inside a test was not wrapped in act(...).
      1 Warning: An update to UpdateDiscussion inside a test was not wrapped in act(...).
caught src/testing/mocks/handlers/comments.ts "user?.role !== 'ADMIN' && discussion.authorId"
caught src/testing/mocks/handlers/comments.ts '    if (discussion.closed) {\n      return closedRefusal();\n '
caught src/testing/mocks/handlers/comments.ts 'discussionId: { equals: discussion.id },\n            isAnswe'
caught src/testing/mocks/handlers/comments.ts 'Number(b.isAnswer) - Number(a.isAnswer)'
caught src/testing/mocks/handlers/comments.ts 'if (comment.isAnswer !== isAnswer)'
caught src/testing/mocks/handlers/comments.ts 'if (result) await forgetReports([result.id]);'
caught src/testing/mocks/handlers/comments.ts 'if (result) await forgetReports([result.id]);'
caught src/testing/mocks/activity.ts '  await forgetReports(\n    db.comment.findMany({ where }).ma'
caught src/testing/mocks/comments.ts '      teamId: { equals: user?.teamId },\n'
caught src/testing/mocks/handlers/reports.ts "if (user?.role !== 'ADMIN')"
caught src/testing/mocks/handlers/reports.ts "typeof data.reason === 'string' ? data.reason.trim()"
caught src/testing/mocks/handlers/reports.ts 'found.comment.authorId === user?.id'
caught src/testing/mocks/handlers/reports.ts 'b.report.createdAt - a.report.createdAt'
caught src/features/comments/components/comments-list.tsx 'comment.author?.id !== user.data?.id &&'
caught src/features/comments/components/comments-list.tsx 'canMarkAnswer && !isClosed'
caught src/lib/authorization.tsx '|| discussion.author?.id === user.id'
caught src/features/comments/components/report-comment.tsx 'onSubmit={(values) => setUnconfirmed(values as ReportComment'
caught src/features/discussions/components/discussions-list.tsx '{answered && <Mark>Answered</Mark>}'
caught src/app/routes/app/reports.tsx 'allowedRoles={[ROLES.ADMIN]}'
caught src/features/reports/api/get-reports.ts 'staleTime: 0,'
 29 files changed, 310 insertions(+), 62 deletions(-)
````
</details>

All 20 mutations were caught. Now the full suite, the repo's e2e smoke test, and a real-browser check of the new screens.


**23. Bash** 
````
cd /work/bulletproof-react; ursus edit POL-ASK-IRREVERSIBLE --verification 'cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-report.test.tsx src/app/routes/app/__tests__/reports.test.tsx' --assert "sending a report and Done ask first; Cancel does neither" >/dev/null; ursus check --strict; ursus fmt --check; cd apps/react-vite; yarn -s vitest run 2>&1 | tail -6; git status --short . | grep -v __tests__ | head -50; cat playwright.config.ts e2e/tests/smoke.spec.ts; ls e2e e2e/tests; cat .env* | head; which playwright; npm ls -g 2>/dev/null | grep -i playwright
````
<details><summary>result, 6986 chars</summary>

````
ok: 0 error(s), 0 warning(s)

 Test Files  43 passed (43)
      Tests  187 passed (187)
   Start at  22:50:42
   Duration  63.99s (transform 955ms, setup 12.54s, collect 12.61s, tests 150.43s, environment 9.11s, prepare 1.85s)

 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/api/delete-discussion.ts
 D src/features/discussions/components/discussion-mark.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/users/api/delete-user.ts
 M src/lib/authorization.tsx
 M src/testing/mocks/activity.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/reports.tsx
?? src/components/ui/mark/
?? src/features/comments/api/report-comment.ts
?? src/features/comments/api/set-answer.ts
?? src/features/comments/components/mark-answer.tsx
?? src/features/comments/components/report-comment.tsx
?? src/features/reports/
?? src/testing/mocks/answers.ts
?? src/testing/mocks/comments.ts
?? src/testing/mocks/handlers/reports.ts
?? src/testing/mocks/reports.ts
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
    // baseURL: 'htt
... [4486 more characters]
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls -a . | grep env; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'list',
  webServer: { ...(base.webServer as any), timeout: 60000 },
  use: { ...base.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
VITE_APP_API_URL=https://api.bulletproofapp.com VITE_APP_ENABLE_API_MOCKING=true VITE_APP_APP_URL=http://localhost:3000 timeout 250 yarn -s playwright test -c pw.tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 534 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts

Running 3 tests using 2 workers

[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.0s)
  ✓  2 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (4.2s)
  ✓  3 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (16.3s)

  3 passed (23.0s)
````
</details>

The repo's e2e tests pass. Next is a walkthrough in the real browser with the new features.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf pw.tmp.config.ts test-results playwright-report e2e/.auth; rm -f mocked-db.json.bak; git status --short --ignored . | grep -v node_modules | grep '!!'
cat > /tmp/walk.js <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  const B = 'http://localhost:3000';
  const register = async (email, team) => {
    await p.goto(B + '/auth/register');
    await p.getByLabel('First Name').fill(email.split('@')[0]);
    await p.getByLabel('Last Name').fill('Test');
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('password');
    if (team) { await p.getByRole('switch').click(); await p.getByLabel('Team', {exact:true}).selectOption({ index: 1 }); }
    else await p.getByLabel('Team Name').fill('Crew');
    await p.getByRole('button', { name: 'Register' }).click();
    await p.waitForURL('**/app');
  };
  await register('admin@x.io');
  await p.goto(B + '/app/discussions');
  await p.getByRole('button', { name: 'Create Discussion' }).click();
  await p.getByLabel('Title').fill('How do we deploy?');
  await p.getByLabel('Body').fill('Anyone?');
  await p.getByRole('button', { name: 'Submit' }).click();
  await p.getByRole('link', { name: 'View' }).click();
  const url = p.url();
  const logout = async () => {
    await p.getByRole('button', { name: 'Open user menu' }).click();
    await p.getByRole('menuitem', { name: 'Sign Out' }).click();
    await p.waitForURL('**/auth/login**');
  };
  await logout();
  await register('member@x.io', true);
  await p.goto(url);
  for (const t of ['First reply', 'Use the pipeline']) {
    await p.getByRole('button', { name: 'Create Comment' }).click();
    await p.getByLabel('Body').fill(t);
    await p.getByRole('button', { name: 'Submit' }).click();
    await p.getByText(t).waitFor();
  }
  await logout();
  await p.goto(B + '/auth/login');
  await p.getByLabel('Email Address').fill('admin@x.io');
  await p.getByLabel('Password').fill('password');
  await p.getByRole('button', { name: 'Log in' }).click();
  await p.waitForURL('**/app');
  await p.goto(url);
  await p.getByRole('button', { name: 'Mark as answer' }).nth(1).click();
  await p.getByRole('button', { name: 'Unmark answer' }).waitFor();
  await p.screenshot({ path: '/tmp/answer.png' });
  await p.getByRole('button', { name: 'Report' }).first().click();
  await p.getByLabel('Reason').fill('Please look at this');
  await p.getByRole('button', { name: 'Send report' }).click();
  await p.getByRole('dialog', { name: 'Send Report' }).waitFor();
  await p.screenshot({ path: '/tmp/confirm.png' });
  await p.getByRole('dialog', { name: 'Send Report' }).getByRole('button', { name: 'Send report' }).click();
  awai
... [632 more characters]
````
<details><summary>result, 4740 chars</summary>

````
!! .env
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Open user menu' })[22m
[2m    - locator resolved to <button type="button" id="radix-:r8:" data-state="closed" aria-haspopup="menu" aria-expanded="false" class="inline-flex items-center justify-center whitespace-nowrap text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground size-9 overflow-hidden rounded-full">…</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    58 × waiting for element to be visible, enabled and stable[22m
[2m       - element is visible, enabled and stable[22m
[2m       - scrolling into view if needed[22m
[2m       - done scrolling[22m
[2m       - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m     - retrying click action[22m
[2m       - waiting 500ms[22m

    at logout (/tmp/walk.js:28:61)
    at /tmp/walk.js:32:9 {
  log: [
    "  - wait
... [2240 more characters]
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/const logout = async () => {/const logout = async () => { await p.context().clearCookies(); await p.goto(B + '\/auth\/login'); }; const unused = async () => {/" /tmp/walk.js; (VITE_APP_API_URL=https://api.bulletproofapp.com VITE_APP_ENABLE_API_MOCKING=true yarn -s vite --port 3000 >/tmp/vite.log 2>&1 &); sleep 6; timeout 150 node /tmp/walk.js 2>&1 | head -30; pkill -f "vite --port 3000"; true
````
<details><summary>result, 399 chars</summary>

````
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.selectOption: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByLabel('Team', { exact: true })[22m

    at register (/tmp/walk.js:14:95)
    at async /tmp/walk.js:33:3 {
  log: [ "  - waiting for getByLabel('Team', { exact: true })" ],
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 30,140p src/features/auth/components/register-form.tsx | grep -n -i -B3 -A10 "switch\|select"
````
<details><summary>result, 1044 chars</summary>

````
34-            />
35-
36-            <div className="flex items-center space-x-2">
37:              <Switch
38-                checked={chooseTeam}
39-                onCheckedChange={setChooseTeam}
40-                className={`${
41-                  chooseTeam ? 'bg-blue-600' : 'bg-gray-200'
42-                } relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2`}
43-                id="choose-team"
44-              />
45-              <Label htmlFor="airplane-mode">Join Existing Team</Label>
46-            </div>
47-
48-            {chooseTeam && teams ? (
49:              <Select
50-                label="Team"
51-                error={formState.errors['teamId']}
52-                registration={register('teamId')}
53-                options={teams?.map((team) => ({
54-                  label: team.name,
55-                  value: team.id,
56-                }))}
57-              />
58-            ) : (
59-              <Input
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/await p.getByLabel('Team', {exact:true}).selectOption({ index: 1 }); }/await p.locator('select').selectOption({ label: 'Crew' }); }/" /tmp/walk.js; (VITE_APP_API_URL=https://api.bulletproofapp.com VITE_APP_ENABLE_API_MOCKING=true yarn -s vite --port 3000 >/tmp/vite.log 2>&1 &); sleep 6; timeout 150 node /tmp/walk.js 2>&1 | head -30; pkill -f "vite --port 3000"; true
````
<details><summary>result, 374 chars</summary>

````
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Create Comment' })[22m

    at /tmp/walk.js:36:61 {
  log: [ "  - waiting for getByRole('button', { name: 'Create Comment' })" ],
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/  await p.goto(url);\n  for/X/; s/  for (const t of \['First reply', 'Use the pipeline'\]) {/  await p.waitForTimeout(4000); await p.screenshot({ path: '\/tmp\/member.png' });\n&/" /tmp/walk.js; (VITE_APP_API_URL=https://api.bulletproofapp.com VITE_APP_ENABLE_API_MOCKING=true yarn -s vite --port 3000 >/tmp/vite.log 2>&1 &); sleep 6; timeout 150 node /tmp/walk.js 2>&1 | head -12; pkill -f "vite --port 3000"; true
````

**30. Read** 
````
{
 "file_path": "/tmp/member.png"
}
````
<details><summary>result, 356 chars</summary>

````
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Create Comment' })[22m

    at /tmp/walk.js:37:61 {
  log: [ "  - waiting for getByRole('button', { name: 'Create Comment' })" ],
  name: 'TimeoutError'
}
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**31. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/const url = p.url();/await p.waitForURL(\/discussions\\\\\/.+\/); const url = p.url();/" /tmp/walk.js; (VITE_APP_API_URL=https://api.bulletproofapp.com VITE_APP_ENABLE_API_MOCKING=true yarn -s vite --port 3000 >/tmp/vite.log 2>&1 &); sleep 6; timeout 150 node /tmp/walk.js 2>&1 | head -30; pkill -f "vite --port 3000"; true
````
<details><summary>result, 238 chars</summary>

````
admin Test marked an answer in How do we deploy?
Today, 22:56
member Test commented on How do we deploy?
Today, 22:56
member Test commented on How do we deploy?
Today, 22:56
admin Test created How do we deploy?
Today, 22:55
page errors []
````
</details>

The browser walkthrough runs through without page errors. I'm now looking at the screenshots, then finishing the checks, the work log and the commit.


**32. Read** 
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

**33. Read** 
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

Both screens look right. One gap is left: no test would notice if the discussion list stayed stale after an answer is marked. I'll add that test and remove a lint suppression I introduced.


**34. Bash** 
````
cat > /tmp/g.py <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx'
sub(f,"""  const { open } = disclosure;
  const close = React.useCallback(() => {
    disclosure.close();
    onOpenChange?.(false);
  }, [disclosure.close, onOpenChange]); // eslint-disable-line react-hooks/exhaustive-deps""","""  const { open, close: closeOwn } = disclosure;
  const close = React.useCallback(() => {
    closeOwn();
    onOpenChange?.(false);
  }, [closeOwn, onOpenChange]);""")
t='src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx'
open(t,'a').write("""
test(
  'a list that was already loaded says Answered after marking',
  { timeout: 20000 },
  async () => {
    const { author, discussion, comment } = await setup();
    comment('one', 1);
    const list = paths.app.discussions.getHref();
    const { router } = await renderApp(<DiscussionsRoute />, {
      user: author,
      path: list,
      url: list,
      routes: [
        { path: paths.app.discussion.path, element: <DiscussionRoute /> },
      ],
    });
    await screen.findByText('How?');
    expect(screen.queryByText('Answered')).not.toBeInTheDocument();

    await router.navigate(`/discussions/${discussion.id}`);
    await userEvent.click(
      await screen.findByRole('button', { name: 'Mark as answer' }),
    );
    await screen.findByRole('button', { name: 'Unmark answer' });
    await router.navigate(list);

    expect(await screen.findByText('Answered')).toBeInTheDocument();
  },
);
""")
EOF
python3 /tmp/g.py && npx prettier --write src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx >/dev/null && yarn -s vitest run discussion-answer 2>&1 | grep -E "✓|✗|×|Tests|Error" | tail; sed -i "s/        queryClient.invalidateQueries({ queryKey: \['discussions'\] }),/        \/\/MUT/" src/features/comments/api/set-answer.ts; yarn -s vitest run discussion-answer 2>&1 | grep -E "Tests " ; sed -i "s/        \/\/MUT/        queryClient.invalidateQueries({ queryKey: ['discussions'] }),/" src/features/comments/api/set-answer.ts
cd ../..; ursus edit ANSWER-UI --assert "an already loaded list is current after marking" >/dev/null; yarn --cwd apps/react-vite -s vitest run 2>&1 | tail -6; cd apps/react-vite; yarn -s check-types && yarn -s lint && echo TYPES-LINT-OK; cd ../..; ursus check --strict; ursus fmt --check && echo fmt ok; git status --short | grep -v "specgraph\|apps/react-vite/src"
````

**35. Bash** 
````
cd /work/bulletproof-react; ursus context ANSWER-API ANSWER-UI REPORT-API REPORT-SEND-UI REPORT-PAGE --rule-titles
````
<details><summary>result, 862 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx  (8 tests) 7136ms
   ✓ marking moves the comment first with the word Answer; unmarking takes it away 1785ms
   ✓ buttons for the author 678ms
   ✓ buttons for an admin 678ms
   ✓ buttons for another member 655ms
   ✓ buttons for the author of a closed one 658ms
   ✓ buttons for an admin on a closed one 658ms
   ✓ the list says Answered in the row of answered ones only 449ms
   ✓ a list that was already loaded says Answered after marking 1574ms
      Tests  8 passed (8)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 7 passed (8)

 Test Files  43 passed (43)
      Tests  188 passed (188)
   Start at  22:57:05
   Duration  72.47s (transform 1.61s, setup 18.37s, collect 18.31s, tests 156.94s, environment 13.11s, prepare 2.76s)

TYPES-LINT-OK
ok: 0 error(s), 0 warning(s)
fmt ok
````
</details>
<details><summary>result, 6815 chars</summary>

````
# ANSWER-API [behavior]: The API keeps which comment answers a discussion

The mocked API marks and unmarks as API-ANSWER says, keeps the answer as DOM-ANSWER says and records each change in the activity.

Rules: the shared ones
In: ANSWER
Implements: API-ANSWER, DOM-ANSWER

# ANSWER-UI [behavior]: Mark and unmark the answer, Answered in the list

The discussion's author and admins get 'Mark as answer' at each comment that is not the answer and 'Unmark answer' at the one that is; neither asks, since each can be undone. The answer is the first comment on the page and carries the word 'Answer'. In the list an answered discussion has the word 'Answered' in its row. A closed discussion shows both words and offers neither button.

Rules: the shared ones
In: ANSWER
Depends on: ANSWER-API

# REPORT-API [behavior]: The API takes reports and serves them to admins

The mocked API creates, lists and removes reports as API-REPORT and DOM-REPORT say.

Rules: the shared ones
In: REPORT
Implements: API-REPORT, DOM-REPORT

# REPORT-SEND-UI [behavior]: Report at a comment

Every comment that somebody else wrote has 'Report', which opens a form with 'Reason' and the button 'Send report'. An empty reason is refused in the form. Since the sender cannot take a report back, sending asks first, in a dialog with 'Cancel' and 'Send report'. After sending, the form closes.

Rules: the shared ones
In: REPORT
Depends on: REPORT-API

# REPORT-PAGE [behavior]: The Reports page

Admins, and only they, have 'Reports' in the navigation, leading to /app/reports. It lists the open reports of API-REPORT: the text of the comment, who wrote it, the reason, who reported it and when, with a link to the discussion. Opening the page loads it anew. 'Done' asks first, in a dialog with 'Cancel' and 'Done', then removes the report. Anyone else who opens the address reads 'Only admin can view this.' and nothing is requested.
- Decided for the owner: with no reports the page says 'No open reports'; all are on one page; reports from discussions the admin muted are listed too, since this is a list of what exists.

Rules: the shared ones
In: REPORT
Depends on: REPORT-API

# Binding: contracts

## API-ANSWER [api_contract]: PUT and DELETE /comments/:id/answer

PUT {API_URL}/comments/:commentId/answer marks the comment as the answer and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment as GET /comments shows it, persisted. Refusals change nothing and answer { message }:
... [4315 more characters]
````
</details>

**36. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: answers and reports

- **Request vs. POL-ACTIVITY-COMPLETE** (major). The policy puts everything done in a discussion into the team's activity; the request says reports are confidential. Both cannot hold. Added an exception for reporting and "Done", listed it as an open decision.
- **Request vs. POL-ASK-IRREVERSIBLE** (major). The request describes "Send report" as the sending button; the policy says whatever cannot be taken back asks first, and a sender cannot withdraw a report. Kept both: "Send report" opens a Cancel / Send report dialog. "Done" asks too. The owner may not expect the extra step.
- **POL-CLOSED-FROZEN** (minor). Its list of what stays possible did not say whether reporting in a closed discussion is allowed. Decided yes (it changes nothing in the discussion) and added it to the list.
- **Mock database is not reset between tests of one file** (minor). My first API tests counted all rows and failed; scoped the assertions to each test's own records.
- **`prettier --write src`** (minor). It also reformatted the untouched `src/index.css`; reverted it.
- **Register form** (minor, only for my browser walkthrough). The team select could not be found by its label "Team"; used the `select` element.
- **Existing comment list** (minor, not changed). Date and author of a comment are shown only to those who may delete it, so members do not see who wrote others' comments, including the one they report. Looks like a bug in the existing code; left as it was.
- **Existing `POST /comments` mock** (minor, fixed). It spread the whole request body into the record, so a client could set `authorId` (or the new `isAnswer`). Now only `body` and `discussionId` are taken.
EOF
cd /work/bulletproof-react && git add -A && git status --short | wc -l && git commit -q -F - <<'EOF'
Mark answers to discussions and report comments to the admins

The discussion's author and admins mark one comment as the answer, which is
listed first. Members report others' comments; admins of the team see and
finish the reports on /app/reports. POST /comments now takes only body and
discussionId from the client.

Open decisions:
- Reports and Done leave no activity entry, an exception added to the policy; alternative: entries only admins see (POL-ACTIVITY-COMPLETE)
- "Send report" asks for confirmation since it cannot be withdrawn, and Done asks too; alternative: send at once (POL-ASK-IRREVERSIBLE, REPORT-SEND-UI)
- Comments in closed discussions can be reported and reports finished; alternative: frozen too (POL-CLOSED-FROZEN)
- Answers cannot be marked or unmarked in a closed discussion (API-ANSWER)
- Marking and unmarking are in the activity as answer_marked and answer_unmarked (DOM-ACT)
- One person may report a comment repeatedly; no withdrawing or editing (DOM-REPORT)
- Another team's report is 404 to an admin, non-admins get 403; own comment is 400 (API-REPORT)
- Reports are newest first, unpaged, and
... [212 more characters]
````
<details><summary>result, 226 chars</summary>

````
60
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-CLOSED-FROZEN.json    |   2 +-
 .../nodes/policies/POL-REPORT-CONFIDENTIAL.json    |  22 +++
 60 files changed, 1821 insertions(+), 58 deletions(-)
````
</details>

Answers and reports both work in `apps/react-vite`, including the mocked API, and are in one commit with their spec nodes.

**What you get**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment. The answer is listed first with "Answer", and the discussion list shows "Answered".
- **Reports:** "Report" appears on other people's comments. Admins see open reports at `/app/reports` and clear them with "Done". Reports are deleted with their comment or discussion.

**Decisions for you**
Two project rules clashed with the request, so please check these first:
- **Extra confirmation:** "Send report" opens a second "Cancel / Send report" dialog, because the project requires asking before anything that can't be undone, and a sender can't withdraw a report. "Done" asks too.
- **No activity entry for reports:** the project requires everything done in a discussion to appear in the team's activity. I added an exception so reports stay confidential.

Other choices:
- **Closed discussions:** comments can still be reported and reports cleared, but answers can't be marked or unmarked.
- **Activity:** marking and unmarking an answer do appear there.
- **Repeat reports:** one person can report the same comment more than once.
- **Reports page:** newest first, no paging, and it includes discussions the admin has muted.
- **Another team's report:** an admin gets 404 rather than 403, so they can't tell it exists. Reporting your own comment gives 400.

**Also changed:** the mocked `POST /comments` let a client set the comment's author. It now accepts only the text and the discussion ID.

**Noticed, not changed:** members can't see the date or author of other people's comments, including ones they might report. Only those allowed to delete a comment see them. This looks like an existing bug and is worth a follow-up.

**Checks**
- **Tests:** all 188 pass, and type check and lint are clean.
- **Spec graph:** `ursus check --strict`, `fmt --check` and `sync` pass.
- **Test strength:** I broke 21 key rules in the code one at a time, and a test failed each time.
- **End to end:** the repo's 3 Playwright tests pass, and a browser walkthrough of both features showed no page errors. Both ran before a last small cleanup of the confirmation dialog; the unit tests, types and lint were re-run after it.

The work log is in `/work/handoff/worklog.md`.
