# 1 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls; ls .claude/skills specgraph /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16205 chars</summary>

````
23061cf Close discussions, confirm publishing, count comments, name former members
4fd4c82 Add discussion drafts and ask before discarding typed text
f125420 Initial commit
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You 
... [13705 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 21949 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  CLOSE [feature]: Close and reopen discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-UI [behavior]: Close and reopen on the page, Closed in the list
    DOM-CLOSE [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-DRAFT [api_contract]: Draft and publish in the API
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COUNT [behavior]: Each row shows the number of comments
    DISC-DRAFT-UI [behavior]: Save as draft, see it marked, publish it
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-DRAFT [domain]: Draft discussion
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  POL-APP-CLOSED [policy]: A closed discussion does not change
  POL-APP-CONFIRM [policy]: What cannot be taken back asks first
  POL-APP-COUNTS [policy]: Numbers of things stop at 99+
  POL-APP-DISCARD [policy]: Nobody loses what they have typed
  POL-APP-FORMER [policy]: Who left the team is a Former member
  POL-APP-MESSAGES [policy]: No new messages for success
  POL-DISC-DRAFT-PRIVATE [policy]: A draft is known to its author only
  TEAM [feature]: People of the team
    TEAM-FORMER [behavior]: The app names removed people Former member

# Rules that bind them

## POL-APP-DISCARD [policy, hard]: Nobody loses what they have typed

From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog "Discard changes?" with the buttons "Discard" and "Keep editing". This goes 
... [19449 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-CLOSE API-CLOSE CLOSE-UI DISC-DRAFT-UI DISC-COUNT TEAM-FORMER API-DISC-DRAFT DOM-DISC-DRAFT; cd apps/react-vite; git ls-files src e2e | grep -v -E 'components/ui/.*stories' 
````
<details><summary>result, 19863 chars</summary>

````
# DOM-CLOSE [domain]: Closed discussion

A discussion is closed or open (`closed: boolean`, shared API field, false when created). Only an admin of its team closes or reopens it. A draft is never closed: it has no agreement to record, and closing it would block publishing. What closed means is POL-APP-CLOSED.

Rules: the shared ones
In: CLOSE
Depends on: DOM-DISC-DRAFT

# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the discussion. Every discussion in every answer has the field `closed`. Refusals answer `{ message }` and change nothing: 401 when not signed in, 403 for a non-admin, 404 `Discussion not found` for a discussion the caller may not see, 400 `You cannot close a draft` for the caller's own draft. Closing a closed and reopening an open discussion succeed and change nothing. A request that would change a closed discussion answers 409 `Discussion is closed`; deleting a comment of a closed discussion of another team answers 404.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSE

# CLOSE-UI [behavior]: Close and reopen on the page, Closed in the list

An admin closes a published discussion with the button `Close discussion` on its page and opens it again with `Reopen discussion`; in the list, a closed one has the word `Closed` in its row. Its page says `Closed` too. Page and list change without reloading.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSE

# DISC-DRAFT-UI [behavior]: Save as draft, see it marked, publish it

The Create Discussion form has a button `Save as draft` next to `Submit`. In the list, a draft has the word `Draft` in its row and no Pin button. On its page there is a button `Publish`, which asks first, and no comments; after publishing, the page and the list show a published discussion without reloading. A draft is edited and deleted as other discussions are.
Constraints:
- Pressing Enter in the form saves a draft: publishing cannot be undone, so it takes a click on Submit and Publish in the dialog that asks.

Rules: the shared ones
In: DISC
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT

# DISC-COUNT [behavior]: Each row shows the number of comments

Each row of the discussion list shows how many comments the discussion has, written as POL-APP-COUNTS says. After a comment is added or deleted the list shows the new number.

Rules: the shared ones
In: DISC
Implements: API-DI
... [17363 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts
````
<details><summary>result, 16290 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  discussionClosed,
  findAuthor,
  hideFormerAuthorId,
  canSeeDiscussion,
  findVisibleDiscussion,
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

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const setClosed = async (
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
      return notFound();
    }
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(hideFormerAuthorId(discussion, user.teamId));
    }
    const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { closed },
    });
    await persistDb('discussion');
    return HttpResponse.json(hideFormerAuthorId(result!, user.teamId));
  } catch (error: any) {
  
... [13790 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/users.ts testing/mocks/handlers/index.ts utils/format.ts types/api.ts; grep -rn "formatDate" --include=*.ts* . 
````
<details><summary>result, 8371 chars</summary>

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
... [5871 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx config/paths.ts app/router.tsx features/discussions/components/discussion-view.tsx features/discussions/api/pin-discussion.ts features/discussions/api/get-discussions.ts app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 17670 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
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
  const queryClient = useQueryClient();
  const logout = useLogout({
    onSuccess: () => {
      // nothing loaded for this account may be seen by the next one
      queryClient.removeQueries({
        predicate: ({ queryKey }) => queryKey[0] !== 'authenticated-user',
      });
      navigate(paths.auth.login.getHref(location.pathname));
   
... [15170 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/call.ts testing/test-utils.tsx components/ui/table/pagination.tsx lib/api-client.ts lib/auth.tsx testing/setup-tests.ts; cat app/routes/app/discussions/discussions.tsx features/comments/api/create-comment.ts
````
<details><summary>result, 15972 chars</summary>

````
import { env } from '@/config/env';

export const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};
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

  // the loader needs the query client of the app, so the router is created
... [13472 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/utils.ts app/routes/app/dashboard.tsx features/comments/components/comments.tsx features/discussions/components/discussions-list.tsx features/discussions/components/close-discussion.tsx features/discussions/api/get-discussion.ts features/discussions/api/delete-discussion.ts features/discussions/api/update-discussion.ts features/comments/api/delete-comment.ts; cat app/routes/app/discussions/__tests__/discussions-page.tsx; head -60 app/routes/app/discussions/__tests__/discussion-close.test.tsx; cat lib/react-query.ts
````
<details><summary>result, 21069 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, delay } from 'msw';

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

// a draft exists for its author only, to everybody else it is like an unknown id
export const canSeeDiscussion = (
  discussion: { draft: boolean; 
... [18569 more characters]
````
</details>

I've read the graph and the code. Next I'll write the spec nodes for activity, muting and times, then the code and tests.


**9. Bash** 
````
cd /work/bulletproof-react; set -e
ursus show POL-DISC-CODE | grep -iE 'constrains'
T=apps/react-vite
V="cd apps/react-vite && yarn vitest run"
H=src/testing/mocks/handlers/__tests__
R=src/app/routes/app
ursus new feature ACT --parent APP --title "Activity" --text "One page that says what happened in the team's discussions, so that nobody has to ask."
ursus new feature MUTE --parent APP --title "Mute discussions" --text "Each person silences the discussions they do not care for."
ursus new policy POL-APP-ACTIVITY --severity hard --title "Whatever is done in a discussion is in the activity" \
 --text "The activity spares people asking what is new, so it is complete: whatever anybody does in a discussion, now or with what is added later, leaves an entry that says what was done (DOM-ACT)." \
 --constraint "No entry: anything in a draft (POL-DISC-DRAFT-PRIVATE), muting and unmuting (a person's own setting, not something done in the discussion), deleting the whole discussion (its entries go), a request that is refused or changes nothing." \
 --verification "$V $H/activity.test.ts" --assert "every write leaves exactly one entry of its type, and drafts, mute, refusals and requests without a change leave none" --link constrains:APP
ursus new policy POL-APP-MUTED --severity hard --title "A muted discussion does not make itself heard" \
 --text "Wherever the app points out what is new, now or in what is added later, a person finds nothing of a discussion they muted. Everywhere else it is like any other, in the list too." \
 --verification "$V $H/mute.test.ts" --assert "a muted discussion is missing from the muting person's activity only, before paging, and stays in the list" --link constrains:APP
ursus new policy POL-APP-TIMES --severity hard --title "Times read Today, Yesterday or the date" \
 --text "Every time the app shows, now or later, reads Today, 14:05 or Yesterday, 14:05, and anything else as 3 Mar 2026, 14:05. Nobody has to work out dates." \
 --constraint "Days are calendar days of the reader's clock, 24-hour time. A page left open over midnight changes its words by itself. A time in the future beyond today reads as a date." \
 --verification "$V src/utils/__tests__/format.test.ts src/components/ui/date-time" --assert "Today, Yesterday and the date form, split at midnight" --assert "a shown time changes at midnight" --link constrains:APP
ursus new domain DOM-ACT --parent ACT --title "Activity entry" \
 --text "An entry says who did what in which discussion and when. Types: discussion_created (also publishing a draft, at that moment and by who publishes), discussion_edited (title or body changed), comment_added, comment_deleted (by who deletes it), discussion_closed, discussion_reopened, discussion_pinned and discussion_unpinned. It belongs to the discussion's team, names the person as they are named when it is read and the discussion by its title at that time, and is gone when the discussion is deleted. Nothing is made up for what happened befor
... [3279 more characters]
````
<details><summary>result, 3689 chars</summary>

````
constrains	CLOSE	Close and reopen discussions
constrains	DISC	Find and pin discussions
constrains	TEAM	People of the team
created nodes/features/ACT.json
created nodes/features/MUTE.json
created nodes/policies/POL-APP-ACTIVITY.json
created nodes/policies/POL-APP-MUTED.json
created nodes/policies/POL-APP-TIMES.json
created nodes/domains/DOM-ACT.json
created nodes/api_contracts/API-ACT.json
created nodes/behaviors/ACT-PAGE.json
created nodes/domains/DOM-MUTE.json
created nodes/api_contracts/API-MUTE.json
created nodes/behaviors/MUTE-UI.json
linked
linked
edited
ok: 0 error(s), 0 warning(s)
Changed: POL-APP-CLOSED, ACT, MUTE, POL-APP-ACTIVITY, POL-APP-MUTED, POL-APP-TIMES, DOM-ACT, API-ACT, ACT-PAGE, DOM-MUTE, API-MUTE, MUTE-UI
Changed, but not in what they say: POL-DISC-CODE, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-APP-CLOSED	A closed discussion does not change	binds 32 nodes
POL-APP-ACTIVITY	Whatever is done in a discussion is in the activity	binds 32 nodes
POL-APP-MUTED	A muted discussion does not make itself heard	binds 32 nodes
POL-APP-TIMES	Times read Today, Yesterday or the date	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

POL-APP-CLOSED [policy]: A closed discussion does not change (in APP, constrains APP)
ACT [feature]: Activity (in APP)
MUTE [feature]: Mute discussions (in APP)
POL-APP-ACTIVITY [policy]: Whatever is done in a discussion is in the activity (constrains APP)
POL-APP-MUTED [policy]: A muted discussion does not make itself heard (constrains APP)
POL-APP-TIMES [policy]: Times read Today, Yesterday or the date (constrains APP)
DOM-ACT [domain]: Activity entry (in ACT)
API-ACT [api_contract]: GET /activity (in ACT, implements DOM-ACT)
ACT-PAGE [behavior]: The Activity page (in ACT, implements API-ACT)
DOM-MUTE [domain]: Muted discussion (in MUTE)
API-MUTE [api_contract]: Mute and unmute endpoints (in MUTE, implements DOM-MUTE)
MUTE-UI [behavior]: Mute and Unmute on the discussion page (in MUTE, implements API-MUTE)

# Rules that bind them (`ursus show ID` has the text)

- POL-APP-DISCARD [policy]: Nobody loses what they have typed (binds all of them)
- POL-APP-MESSAGES [policy]: No new messages for success (binds all of them)
- POL
... [1189 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
mkdir -p features/activity/api features/activity/components components/ui/date-time/__tests__
python3 -I - <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    n = s.count(old)
    assert n >= 1 and (count == 0 or n == count), (f, old, n)
    open(f,'w').write(s.replace(old,new))

sub('testing/mocks/db.ts', """    createdAt: Date.now,
  },
};
""", """    createdAt: Date.now,
  },
  // who did what in a discussion; names and titles are looked up when read
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  // a discussion that one person has muted
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};
""")

sub('testing/mocks/utils.ts', "import { db } from './db';", "import { ActivityType } from '@/types/api';\n\nimport { db, persistDb } from './db';")
open('testing/mocks/utils.ts','a').write("""
export const isMuted = (discussionId: string, userId?: string) =>
  db.mute.count({
    where: {
      discussionId: { equals: discussionId },
      userId: { equals: userId },
    },
  }) > 0;

// a discussion as it is answered to this user
export const presentDiscussion = <
  T extends { id: string; authorId: string },
>(
  discussion: T,
  user: { id?: string; teamId?: string } | null,
) => ({
  ...hideFormerAuthorId(discussion, user?.teamId),
  muted: isMuted(discussion.id, user?.id),
});

// every handler that does something in a discussion records it here;
// a draft is its author's secret, so nothing done in one is recorded
export const recordActivity = async (
  type: ActivityType,
  discussion: { id: string; draft: boolean },
  actorId?: string,
) => {
  if (discussion.draft) return;
  db.activity.create({ type, actorId, discussionId: discussion.id });
  await persistDb('activity');
};
""")

f='testing/mocks/handlers/discussions.ts'
sub(f, "  hideFormerAuthorId,\n  canSeeDiscussion,", "  presentDiscussion,\n  recordActivity,\n  isMuted,\n  canSeeDiscussion,")
# answers
s=open(f).read()
s=re.sub(r"hideFormerAuthorId\((discussion|result!), user\??\.teamId\)", r"presentDiscussion(\1, user)", s)
open(f,'w').write(s)
sub(f, "...presentDiscussion(discussion, user),\n          author","...presentDiscussion(discussion, user),\n          author") 
# list
sub(f, """          ...discussion,
          author: findAuthor(authorId, user?.teamId),""", """          ...discussion,
          muted: isMuted(discussion.id, user?.id),
          author: findAuthor(authorId, user?.teamId),""")
# close / pin
sub(f, """    await persistDb('discussion');
    return HttpResponse.json(presentDiscussion(result!, user));
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

const setPinned""", """    await persistDb('discussion');
    await recordActivity(
      closed ? 'discussion_closed' : 'd
... [30979 more characters]
````
<details><summary>result, 324 chars</summary>

````
import { formatCount } from '../format';

test('counts are exact up to 99 and read 99+ above', () => {
  expect(
    [0, 1, 2, 99, 100, 1234].map((count) => formatCount(count, 'comment')),
  ).toEqual([
    '0 comments',
    '1 comment',
    '2 comments',
    '99 comments',
    '99+ comments',
    '99+ comments',
  ]);
});
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
f='src/utils/__tests__/format.test.ts'
s=open(f).read().replace("import { formatCount } from '../format';","import { formatCount, formatDate } from '../format';")
s+="""
test('times read Today, Yesterday or the date', () => {
  const now = new Date(2026, 2, 5, 0, 30).getTime();
  expect(
    [
      new Date(2026, 2, 5, 0, 0),
      new Date(2026, 2, 4, 23, 59),
      new Date(2026, 2, 4, 0, 0),
      new Date(2026, 2, 3, 23, 59),
      new Date(2026, 2, 6, 9, 0),
    ].map((time) => formatDate(time.getTime(), now)),
  ).toEqual([
    'Today, 00:00',
    'Yesterday, 23:59',
    'Yesterday, 00:00',
    '3 Mar 2026, 23:59',
    '6 Mar 2026, 09:00',
  ]);
});
"""
open(f,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; git status --short; yarn vitest run 2>&1 | tail -60; yarn check-types 2>&1 | tail -20; yarn lint 2>&1 | tail -30
````
<details><summary>result, 5208 chars</summary>

````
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
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/__tests__/format.test.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-APP-CLOSED.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
?? src/components/ui/date-time/
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACT.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACT-PAGE.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/domains/DOM-ACT.json
?? ../../specgraph/nodes/domains/DOM-MUTE.json
?? ../../specgraph/nodes/features/ACT.json
?? ../../specgraph/nodes/features/MUTE.json
?? ../../specgraph/nodes/policies/POL-APP-ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-APP-MUTED.json
?? ../../specgraph/nodes/policies/POL-APP-TIMES.json
        [33mclass[39m=[32m"py-6"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"mx-auto max-w-7xl px-4 sm:px-6 md:px-8"[39m
        [36m>[39m
          [36m<h1[39m
            [33mclass[39m=[32m"text-2xl font-semibold text-gray-900"[39m
          [36m>[39m
            [0mTopic[0m
          [36m</h1>[39m
        [36m</div>[39m
        [36m<div[39m
          [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
        [36m>[39m
          [36m<div>[39m
            [36m<span[39m
              [33mclass[39m=[32m"text-xs font-bold"[39m
            [36m>[39m
              [0mToday, 06:26[0m
            [36m</span>[39m
            [36m<span[39m
       
... [2708 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; npx eslint --fix src >/dev/null; yarn lint 2>&1 | tail -5; yarn vitest run 2>&1 | grep -E '✗|❯ src|FAIL|✓ 0|×|Error:|Tests ' | head -40
````
<details><summary>result, 1083 chars</summary>

````
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 15.27s.
 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts  (6 tests | 2 failed) 6638ms
   × deleting a discussion removes its entries only 427ms
   × signing in is required 203ms
 ❯ src/testing/mocks/handlers/__tests__/mute.test.ts  (5 tests | 1 failed) 7555ms
   × signing in is required 221ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > deleting a discussion removes its entries only
AssertionError: expected 10 to be 1 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:120:31
 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > signing in is required
AssertionError: expected 200 to be 401 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:150:51
 FAIL  src/testing/mocks/handlers/__tests__/mute.test.ts > signing in is required
AssertionError: expected 404 to be 401 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/mute.test.ts:101:61
      Tests  3 failed | 146 passed (149)
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
import re
a='src/testing/mocks/handlers/__tests__/activity.test.ts'
m='src/testing/mocks/handlers/__tests__/mute.test.ts'
for f in (a,m):
    s=open(f).read()
    s="import Cookies from 'js-cookie';\n\n"+s
    s=s.replace("import { createDiscussion,","import { AUTH_COOKIE } from '@/testing/mocks/utils';\nimport { createDiscussion,",1)
    s=s.replace("test('signing in is required', async () => {\n","test('signing in is required', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
    if f==a:
        s=s.replace("  expect(db.activity.count()).toBe(1);","""  const left = (discussionId: string) =>
    db.activity.count({ where: { discussionId: { equals: discussionId } } });
  expect([left(gone.id), left(kept.id)]).toEqual([0, 1]);""")
    open(f,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; npx eslint --fix src; yarn vitest run 2>&1 | grep -E '^ ❯ src|×| FAIL|Tests ' | head -30; yarn check-types 2>&1 | tail -5; yarn lint | tail -5
````
<details><summary>result, 1332 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts  (6 tests | 1 failed) 6479ms
   × signing in is required 7ms
 ❯ src/testing/mocks/handlers/__tests__/mute.test.ts  (5 tests | 1 failed) 7354ms
   × signing in is required 2ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-count.test.tsx  (2 tests | 1 failed) 3094ms
   × the number is current after adding and deleting a comment 2393ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > signing in is required
 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:154:18
 FAIL  src/testing/mocks/handlers/__tests__/mute.test.ts > signing in is required
 ❯ src/testing/mocks/handlers/__tests__/mute.test.ts:103:18
 FAIL  src/app/routes/app/discussions/__tests__/discussions-count.test.tsx > the number is current after adding and deleting a comment
 ❯ src/app/routes/app/discussions/__tests__/discussions-count.test.tsx:76:9
      Tests  3 failed | 146 passed (149)
Errors  Files
     1  src/testing/mocks/handlers/__tests__/activity.test.ts[90m:154[0m
     1  src/testing/mocks/handlers/__tests__/mute.test.ts[90m:103[0m
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 14.11s.
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn check-types 2>&1 | grep -B3 -A6 error | head -30; sed -n 140,165p src/testing/mocks/handlers/__tests__/activity.test.ts; cat src/app/routes/app/discussions/__tests__/discussions-count.test.tsx | sed -n 30,110p
````
<details><summary>result, 3492 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
[96msrc/testing/mocks/handlers/__tests__/activity.test.ts[0m:[93m154[0m:[93m18[0m - [91merror[0m[90m TS2304: [0mCannot find name 'AUTH_COOKIE'.

[7m154[0m   Cookies.remove(AUTH_COOKIE);
[7m   [0m [91m                 ~~~~~~~~~~~[0m

[96msrc/testing/mocks/handlers/__tests__/mute.test.ts[0m:[93m103[0m:[93m18[0m - [91merror[0m[90m TS2304: [0mCannot find name 'AUTH_COOKIE'.

[7m103[0m   Cookies.remove(AUTH_COOKIE);
[7m   [0m [91m                 ~~~~~~~~~~~[0m


Found 2 errors in 2 files.

Errors  Files
     1  src/testing/mocks/handlers/__tests__/activity.test.ts[90m:154[0m
     1  src/testing/mocks/handlers/__tests__/mute.test.ts[90m:103[0m
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
  expect(first.meta).toEqual({ page: 1, total: 25, totalPages: 2 });
  expect(first.data.map((entry: any) => entry.createdAt)).toEqual(
    Array.from({ length: 20 }, (_, index) => 25 - index),
  );
  expect(first.data[0].actorName).toBe('Former member');
  expect((await activity('?page=2')).data).toHaveLength(5);
  expect((await activity('?page=x')).meta.page).toBe(1);
  expect(await activity('?page=3')).toEqual({
    data: [],
    meta: { page: 3, total: 25, totalPages: 2 },
  });
});

test('signing in is required', async () => {
  Cookies.remove(AUTH_COOKIE);
  expect((await call('GET', '/activity')).status).toBe(401);
});
};

const row = (title: string) =>
  screen.getByText(title, { selector: 'td span' }).closest('tr')!;

test('each row shows its own number of comments', async () => {
  const { user } = await setup({ None: 0, One: 1, Many: 12, Full: 100 });
  await renderApp(<DiscussionsRoute />, { user });
  await screen.findByRole('table');

  for (const [title, text] of [
    ['None', '0 comments'],
    ['One', '1 comment'],
    ['Many', '12 comments'],
    ['Full', '99+ comments'],
  ]) {
    expect(within(row(title)).getByText(text)).toBeInTheDocument();
  }
});

test('the number is current after adding and deleting a comment', async () => {
  const { user, ids } = await setup({ Topic: 0 });
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    clientLoader,
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });
  const shows = (text: string) =>
    waitFor(() 
... [992 more characters]
````
</details>

Fixing a missing import in my new tests, then checking whether the comment-count test failure happens without my change too.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in activity mute; do sed -i "s#^import { db } from '@/testing/mocks/db';#import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';#" src/testing/mocks/handlers/__tests__/$f.test.ts; done
npx eslint --fix src/testing; yarn check-types | tail -3; yarn lint | tail -3
yarn vitest run activity mute discussions-count 2>&1 | grep -E '×|Tests |Unable|Error' | head
git stash -u -q && (yarn vitest run discussions-count 2>&1 | grep -E '×|Tests '; yarn vitest run discussions-count 2>&1 | grep -E '×|Tests '); git stash pop -q; git status --short | wc -l
````
<details><summary>result, 1523 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.12s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 14.70s.
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
      Tests  23 passed (23)
   × the number is current after adding and deleting a comment 2305ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 1 passed (2)
      Tests  2 passed (2)
40
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/app/routes/app/__tests__/times.test.tsx <<'EOF'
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

const createdAt = new Date(2026, 2, 3, 14, 5).getTime();

const setup = async () => {
  const user = await createUser({ role: 'ADMIN' });
  db.user.update({ where: { id: { equals: user.id } }, data: { createdAt } });
  const { id } = await createDiscussion({
    title: 'Old',
    teamId: user.teamId,
    authorId: user.id,
    createdAt,
  });
  db.comment.create({
    body: 'old comment',
    discussionId: id,
    authorId: user.id,
    createdAt,
  });
  return { user, id };
};

const shown = async (count: number) =>
  expect(
    await screen.findAllByText('3 Mar 2026, 14:05', {}, { timeout: 4000 }),
  ).toHaveLength(count);

test('the discussion list shows the time in this form', async () => {
  const { user } = await setup();
  await renderApp(<DiscussionsRoute />, { user });
  await shown(1);
});

test('the discussion page and its comments do', async () => {
  const { user, id } = await setup();
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
  });
  await screen.findByText('old comment', {}, { timeout: 4000 });
  await shown(2);
});

test('the list of users does', async () => {
  const { user } = await setup();
  await renderApp(<UsersRoute />, { user });
  await shown(1);
});
EOF
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/activity.test.ts'
s=open(f).read()
s+="""
test('names who deleted a comment, not who wrote it', async () => {
  const admin = await setup();
  const writer = await createUser({ teamId: admin.teamId });
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
  });
  const comment = db.comment.create({ discussionId: id, authorId: writer.id });
  await call('DELETE', `/comments/${comment.id}`);
  expect((await activity()).data[0]).toMatchObject({
    type: 'comment_deleted',
    actorName: 'Ann Lee',
  });
});
"""
open(f,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; npx eslint --fix src
ursus edit POL-APP-TIMES --replace "src/components/ui/date-time" "src/components/ui/date-time src/app/routes/app/__tests__/times.test.tsx" --assert "list, discussion page, comments and users show it"
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
M=[
('src/testing/mocks/utils.ts',"if (discussion.draft) return;","",'handlers/__tests__/activity'),
('src/testing/mocks/handlers/discussions.ts',"if (isChanged) {","if (true) {",'handlers/__tests__/activity'),
('src/testing/mocks/handlers/discussions.ts',"db.activity.deleteMany(ofDiscussion);","",'handlers/__tests__/activity'),
('src/testing/mocks/handl
... [2029 more characters]
````
<details><summary>result, 1080 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/times.test.tsx
  38:1  error  Test has no assertions  vitest/expect-expect
  44:1  error  Test has no assertions  vitest/expect-expect
  55:1  error  Test has no assertions  vitest/expect-expect

✖ 3 problems (3 errors, 0 warnings)

edited
caught utils.ts if (discussion.draft) return;
caught discussions.ts if (isChanged) {
caught discussions.ts db.activity.deleteMany(ofDiscussion);
caught discussions.ts recordActivity('discussion_created', result!, user
caught activity.ts .filter((discussion) => !isMuted(discussion.id, us
caught activity.ts where: { teamId: { equals: user?.teamId } }
caught activity.ts const PAGE_SIZE = 20
caught activity.ts b.createdAt - a.createdAt
caught utils.ts userId: { equals: userId },     },   }) > 0
caught discussions.ts const discussion = findVisibleDiscussion(discussio
caught format.ts 'D MMM YYYY, HH:mm'
caught date-time.tsx return () => clearTimeout
caught get-activity.ts staleTime: 0,     gcTime: 0,
caught comments-list.tsx <DateTime value={comment.createdAt} />
40
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
import re
f='src/app/routes/app/__tests__/times.test.tsx'
s=open(f).read()
s=re.sub(r"const shown = async \(count: number\) =>\n  expect\(\n(.*?)\n  \)\.toHaveLength\(count\);\n", "const shown = () =>\n  screen.findAllByText('3 Mar 2026, 14:05', {}, { timeout: 4000 });\n", s, flags=re.S)
s=re.sub(r"await shown\((\d)\);", r"expect(await shown()).toHaveLength(\1);", s)
open(f,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/times.test.tsx; yarn lint | tail -4; yarn check-types | tail -3; yarn vitest run 2>&1 | grep -E '×|Tests |Test Files' | head; cat playwright.config.ts; ls .env*; cat package.json | grep -A20 '"scripts"'
````
<details><summary>result, 2841 chars</summary>

````
src/app/routes/app/__tests__/times.test.tsx 175ms (unchanged)
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 15.64s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.88s.
   × the number is current after adding and deleting a comment 2419ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  1 failed | 37 passed (38)
      Tests  1 failed | 152 passed (153)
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
.env
.env.example
.env.example-e2e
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
    "build-storybook": "s
... [341 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .env; ls e2e e2e/.auth mocked-db.json 2>&1; 
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  webServer: { ...base.webServer, timeout: 60000 },
  projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })),
};
EOF
(yarn -s run-mock-server > /tmp/mock.log 2>&1 &) ; sleep 6; timeout 200 yarn -s playwright test -c pw.tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 675 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truels: cannot access 'mocked-db.json': No such file or directory
e2e:
tests

e2e/.auth:
user.json

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (29.7s)
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > e2e/tests/tmp-activity.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp activity', async ({ page }) => {
  await page.goto('http://localhost:3000/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('when?');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText(/created Summer party/)).toBeVisible();
  await page.screenshot({ path: '/tmp/activity.png' });
  await page.getByRole('link', { name: 'Summer party' }).click();
  await page.getByRole('button', { name: 'Mute' }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText('No activity yet')).toBeVisible();
});
EOF
timeout 200 yarn -s playwright test -c pw.tmp.config.ts tmp-activity 2>&1 | grep -vE 'Browserslist|update' | tail -30
````
<details><summary>result, 203 chars</summary>

````
Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate

[1A[2K[2/2] [chromium] › e2e/tests/tmp-activity.spec.ts:3:1 › tmp activity
[1A[2K  2 passed (23.1s)
````
</details>

**20. Read** 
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

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf pw.tmp.config.ts e2e/tests/tmp-activity.spec.ts playwright-report test-results; pkill -f mock-server; git status --short | grep -vE 'specgraph|src/'; cd ../..; ursus check --strict; ursus affected --since HEAD | head -30; ursus context --since HEAD --checks | head -60
````
<details><summary>result, 4072 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Changed: POL-APP-CLOSED, ACT, MUTE, POL-APP-ACTIVITY, POL-APP-MUTED, POL-APP-TIMES, DOM-ACT, API-ACT, ACT-PAGE, DOM-MUTE, API-MUTE, MUTE-UI
Changed, but not in what they say: POL-DISC-CODE, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-APP-CLOSED	A closed discussion does not change	binds 32 nodes
POL-APP-ACTIVITY	Whatever is done in a discussion is in the activity	binds 32 nodes
POL-APP-MUTED	A muted discussion does not make itself heard	binds 32 nodes
POL-APP-TIMES	Times read Today, Yesterday or the date	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts  # POL-APP-CLOSED
  - 409 Discussion is closed for editing, commenting and deleting a comment, for admin, member and comment author, data unchanged
  - delete, pin and unpin of a closed discussion work
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx  # POL-APP-CLOSED
  - a closed page offers no edit, comment or comment deletion
  - a stale page stops offering after a refusal and keeps the typed text
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts  # POL-APP-ACTIVITY, DOM-ACT
  - every write leaves exactly one entry of its type, and drafts, mute, refusals and requests without a change leave none
  - types, actor, current title, entries removed with the discussion
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts  # POL-APP-MUTED, DOM-MUTE, API-MUTE
  - a muted discussion is missing from the muting person's activity only, before paging, and stays in the list
  - per person, any role, closed too, unmute restores
  - muted in every answer, 401, 404 for other team and foreign draft, idempotent
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts src/components/ui/date-time src/app/routes/app/__tests__/times.test.tsx  # POL-APP-TIMES
  - Today, Yesterday and the date form, split at midnight
  - a shown time changes at midnight
  - list, discussion page, comments and users show it
cd apps/react-vite && yarn vitest run
... [1572 more characters]
````
</details>

Everything passes apart from a comment-count test that is flaky without my change too. Now writing the work log and committing.


**22. Bash** 
````
cd /work/bulletproof-react; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Flaky existing test (minor).** `discussions-count.test.tsx` "the number is current after adding and deleting a comment" fails in some runs. With all my changes stashed (`git stash -u`) it also failed in one of two runs. Wanted: a stable suite. Left as it is.
- **Test state leaks within a file (minor).** `setup-tests.ts` calls `resetDb`, which only clears localStorage: the in-memory mock db and the auth cookie survive from test to test in one file. My "signing in is required" tests got 200 and counts were off. I removed the cookie and counted only my own rows.
- **Request open: which actions count (minor, guessed).** "Whatever anybody does in a discussion" against a list of six types "so far": pinning and unpinning are neither. I added `discussion_pinned`/`discussion_unpinned`.
- **Graph rule against request (minor).** POL-APP-CLOSED says nothing in a closed discussion changes "for nobody". Muting a closed one is wanted; I named muting as a personal setting in the rule.
- **Existing problem noticed, not changed (minor).** `TablePagination`'s "Next" link goes to the last page, not the next one. The Activity page uses this component, so it has the same behaviour.
- **Existing problem noticed, not changed (major).** `DELETE /comments/:id` in the mock API does not check the team: an admin of another team can delete an open discussion's comment. The activity would then show it as done by "Former member".
EOF
git add -A; git commit -q -F - <<'EOF'
Add the activity page, muting and relative times

Activity (/app/activity, GET /activity) lists what is done in the team's
discussions. Each person can mute a discussion, which hides it from their
activity. All shown times read Today, Yesterday or the date.

Open decisions:
- Pinning and unpinning are recorded as discussion_pinned/_unpinned; alternative: only the six named types (DOM-ACT)
- Nothing done in a draft is recorded; publishing counts as discussion_created (DOM-ACT)
- Refused requests and requests that change nothing leave no entry; muting and unmuting leave none (POL-APP-ACTIVITY)
- Entries show the discussion's current title and the actor's current name (DOM-ACT)
- Unmuting brings back what happened while muted (DOM-MUTE)
- Closed discussions can be muted. POL-APP-CLOSED gained: "Muting is each person's own setting, not something in the discussion, and stays possible too." (old text ended at "and so is reopening it.")
- The list shows no mark for muted discussions (POL-APP-MUTED)
- 24-hour clock, the reader's calendar days, shown words change at midnight (POL-APP-TIMES)
- Empty text "No activity yet"; a page past the end shows the last page (ACT-PAGE)
EOF
git status --short | head; ursus sync --code apps/react-vite/src 2>&1 | tail -5; git log --oneline | head -1
````
<details><summary>result, 102 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
19f77a1 Add the activity page, muting and relative times
````
</details>

I built the Activity page, muting and the new time format in `apps/react-vite`, including the mocked API and the spec graph. It's all in one commit, `19f77a1`.

**What you get**
- **Activity** is in the navigation for everyone, at `/app/activity`, with 20 entries per page and a link to each discussion. `GET /activity` returns the fields you listed.
- **Mute / Unmute** is on each discussion's page and is personal. A muted discussion stays in the list but drops out of that person's activity. I added a rule so that anything added later that points out what's new also leaves it out.
- **Times** read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05` everywhere, and update at midnight on an open page.

**Decisions for you**
- **Pin and unpin** also appear in the activity (two extra types), because you asked for it to be complete. If you meant only your six types, it's a small removal.
- **Drafts** leave no entries, so they stay private. Publishing shows as `discussion_created`.
- **No entry** is made for muting, or for requests that are refused or change nothing.
- **Closed discussions** can still be muted. I added that exception to the "a closed discussion does not change" rule.
- **Unmuting** also brings back what happened while the discussion was muted.
- **Titles and names** in entries are the current ones, and someone who has left shows as "Former member".

The commit message lists a few smaller choices too.

**Checks**
- **Tests:** 152 of 153 pass. The failure is an existing comment-count test that is flaky: it also failed in one of two runs without my changes.
- **Type check and lint:** both pass.
- **End-to-end:** the existing Playwright tests passed (3 of 3). A temporary run in the real app, covering create, Activity and Mute, passed too.
- **Do the new tests catch breakage?** I broke the code on purpose in 14 places, and the tests caught every one.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean.

**Existing problems I noticed and didn't fix**
- **Comment deletion (worth fixing soon):** in the mock API, an admin from another team can delete comments in an open discussion. The activity would show it as done by "Former member".
- **Pagination:** "Next" jumps to the last page instead of the next one, on the Discussions list and now on Activity.

The work log is at `/work/handoff/worklog.md`.
