# 1 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . apps/react-vite specgraph .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 17895 chars</summary>

````
On branch main
nothing to commit, working tree clean
e489817 Add answers to discussions and confidential comment reports
ae6da85 Add the Activity page, muting of discussions, and relative times
82c8720 Add closed discussions, comment counts, publish confirmation, Former member
e2b9305 Add drafts, a discard-changes question on forms, and draft privacy
5eba2c2 Initial commit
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
test-results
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in t
... [15395 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; ls /opt/ursus/docs
````
<details><summary>result, 17115 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity
    ACTIVITY-API [behavior]: The mocked API records and lists activity
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    DOM-ACTIVITY [domain]: Activity entry
  ANSWER [feature]: Answers
    ANSWER-API [behavior]: The mocked API keeps the answer
    ANSWER-UI [behavior]: Mark, unmark and see the answer
    API-ANSWER [api_contract]: Answer endpoints, isAnswer and answered
    DOM-ANSWER [domain]: Answer
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and freezes
    CLOSE-UI [behavior]: Close, reopen and see Closed
    DOM-CLOSE [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: Each list row shows the number of comments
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
    API-DRAFT [api_contract]: Draft field and publish endpoint
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API saves and publishes drafts
    DRAFT-PRIVATE [behavior]: Other people's drafts are invisible
    DRAFT-UI [behavior]: Save as draft, see Draft, publish
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  FORM [feature]: Forms and messages
    FORM-DISCARD [behavior]: Closing a changed form asks first
    
... [14615 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context ACTIVITY-UI API-ANSWER CLOSE-UI MUTE-UI MEMBER-REMOVED FORM-DISCARD API-MUTE DOM-ANSWER --rule-titles; ursus show APP ACTIVITY MUTE; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 22874 chars</summary>

````
# ACTIVITY-UI [behavior]: The Activity page

Everybody has `Activity` in the navigation, leading to /app/activity. It lists their activity, newest first, 20 per page, the page in the address as `page` (none for page 1). Each entry is a sentence with the time: `<name> created | edited | commented on | deleted a comment on | closed | reopened | pinned | unpinned | marked an answer in | unmarked the answer in <title>`, such as `Ann Lee commented on Summer party`; `deleted a comment on` is for comment_deleted; the title is a link to the discussion. Opening the page shows what has happened by then, never a list loaded earlier. Without entries it says `No Activity Yet`. A page past the last one is replaced by the last one.

Rules: the shared ones, POL-DISC-CODE
In: ACTIVITY
Depends on: ACTIVITY-API

# API-ANSWER [api_contract]: Answer endpoints, isAnswer and answered

PUT {API_URL}/comments/:commentId/answer marks the comment as the answer and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment, persisted. Marking the answer again and unmarking a comment that is not the answer succeed and change nothing. Refusals leave the data unchanged and answer `{ message }`: 401 signed out; 404 `Comment not found` when the comment is missing or the caller cannot see its discussion (another team's, another person's draft); 403 for someone who neither started the discussion nor is an admin; 409 `Discussion is closed`. Every comment in every API answer carries `isAnswer` and every discussion `answered` (both false for stored data without them); no create or edit request can set them. GET /comments puts the answer first, before the comments are cut into pages; the others keep their order.

Rules: the shared ones, POL-DISC-CODE
In: ANSWER
Implements: DOM-ANSWER

# CLOSE-UI [behavior]: Close, reopen and see Closed

On the page of a published discussion admins have the button `Close discussion`, or `Reopen discussion` when it is closed; others have neither. A closed discussion shows `Closed` in its list row (a separate element of the title cell) and on its page. While it is closed the page offers no Update Discussion, no Create Comment and no Delete Comment; Delete Discussion and Pin stay. No success message for closing or reopening. When the API refuses a change because the discussion has meanwhile been closed, the page takes the offer away; a form that is open at that moment stays open with what was typed, without its Submit button.

Rules: t
... [20374 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v __mocks; cat package.json; cat src/testing/test-utils.tsx src/testing/mocks/handlers/index.ts src/testing/mocks/handlers/comments.ts src/testing/mocks/handlers/activity.ts
````
<details><summary>result, 25709 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/__tests__/discard-forms.test.tsx
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/__tests__/times.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/comment-report.test.tsx
src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
src/app/routes/app/discussions/__tests__/discussion-publish-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/former-member.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/reports.tsx
src/app/routes/app/root.tsx
src/app/routes/app/users.tsx
src/app/routes/auth/login.tsx
src/app/routes/auth/register.tsx
src/app/routes/landing.tsx
src/app/routes/not-found.tsx
src/assets/logo.svg
src/components/errors/main.tsx
src/components/layouts/__tests__/dashboard-layout.test.tsx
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
src/components/ui/
... [23209 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/utils.ts testing/mocks/db.ts app/routes/app/dashboard.tsx app/router.tsx features/comments/components/create-comment.tsx features/comments/api/create-comment.ts features/comments/api/delete-comment.ts
````
<details><summary>result, 16880 chars</summary>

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

export function requireAdmin(user: any) {
  if (user.role !== 'ADMIN') {
    throw Erro
... [14380 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,discard-guard,form}.tsx components/ui/form/form-dirty-context.ts utils/format.ts features/activity/api/get-activity.ts features/activity/components/activity-list.tsx app/routes/app/discussions/discussion.tsx lib/react-query.ts lib/api-client.ts
````
<details><summary>result, 19219 chars</summary>

````
import * as React from 'react';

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

import { DiscardGuard } from './discard-guard';
import { FormDirtyContext } from './form-dirty-context';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
  // false: the form is no longer offered. One that is open stays, with what was
  // typed, but cannot be opened again or sent with its button
  isAvailable?: boolean;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
  isAvailable = true,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();
  const [isDirty, setIsDirty] = React.useState(false);
  const [isAsking, setIsAsking] = React.useState(false);

  const closeNow = React.useCallback(() => {
    setIsAsking(false);
    close();
  }, [close]);

  // a form that was sent closes without asking
  React.useEffect(() => {
    if (isDone) {
      closeNow();
    }
  }, [isDone, closeNow]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          // every way of closing ends up here
          if (isDirty) {
            setIsAsking(true);
          } else {
            closeNow();
          }
        } else {
          open();
        }
      }}
    >
      {isAvailable && <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>}
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormDirtyContext.Provider value={setIsDirty}>
            <div>{children}</div>
          </FormDirtyContext.Provider>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {isAvailable && submitButton}
        </DrawerFooter>
        {isOpen && isDirty && (
          <DiscardGuard
            isClosing={isAsking}
            onKeepEditing={() => setIsAsking(false)}
            onDiscard={closeNow}
          />
        )}
      </DrawerContent>
    </Drawer>
  
... [16719 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/{delete,create,mute,publish,close}-discussion.ts features/users/api/{delete-user,update-profile}.ts features/discussions/api/get-discussion.ts lib/auth.tsx; cat app/__tests__/discard-forms.test.tsx | head -80; cat app/routes/app/__tests__/activity.test.tsx | head -60; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 17801 chars</summary>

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
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const createDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;

export const createDiscussion = ({
  data,
}: {
  data: CreateDiscussionInput & { draft?: boolean };
}): Promise<Discussion> => {
  return api.post(`/discussions`, data);
};

type UseCreateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof createDiscussion>;
};

export const useCreateDiscussion = ({
  mutationConfig,
}: UseCreateDiscussionOptions = {}) => {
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
    mutationFn: createDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const muteDiscussion = ({
  discussionId,
}: {
  d
... [15301 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/activity.test.ts | head -60; cat testing/setup-tests.ts testing/data-generators.ts components/ui/form/{textarea,field-wrapper,index}.ts* config/paths.ts | head -250; grep -n "Activity\b" -A8 types/api.ts; cat ../.eslintrc*  | grep -n -B3 -A20 "features/activity\|restricted-paths" | head -60
````
<details><summary>result, 8371 chars</summary>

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

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const activity = async (query = '') =>
  (await call('GET', `/activity${query}`)).body;

// type and discussion of each entry, newest first
const deeds = async () =>
  (await activity()).data.map(
    (entry: any) => `${entry.type} ${entry.discussionTitle}`,
  );

// the mock database is shared by the tests of a file
const recordedFor = (...discussionIds: string[]) =>
  db.activity
    .findMany({ where: { discussionId: { in: discussionIds } } })
    .map((entry) => entry.discussionId);

const setup = async () => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({
    role: 'USER',
    teamId: admin.teamId,
    firstName: 'Bo',
    lastName: 'Kim',
  });
  await loginAsUser(admin);
  return { admin, member };
};

const discussionOf = (
  admin: { id: string; teamId: string },
  title: string,
  properties: object = {},
) =>
  createDiscussion({
    title,
    body: 'Body',
    teamId: admin.teamId,
    authorId: admin.id,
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
import {
  randCompanyName,
  randUserName,
  randEmail,
  randParagraph,
  randUuid,
  randPassword,
  randCatchPhrase,
} from '@ngneat/falso';

const generateUser = () => ({
  id: randUuid() + Math.random(),
  firstName: randUserName({ withAccents:
... [5871 more characters]
````
</details>

Reading is done. I'm now writing the spec nodes for the new home page, then the code and tests.


**9. Bash** 
````
cd /work/bulletproof-react
set -e
ursus new feature HOME --parent APP --title "Home page" --text "The page behind Dashboard (/app) shows what is going on in the team, below its greeting."
ursus link POL-DISC-CODE constrains HOME
ursus new domain DOM-HOME --parent HOME --title "News and numbers of a team" --text "Both are those of the caller's team, seen by the caller.

News: the discussions in which somebody other than the caller has commented within the last seven days (7 times 24 hours up to now, the limit included), each with the latest such comment: who wrote it and when. Newest of these comments first, five discussions at most. The caller's own comments neither bring a discussion in, nor move it, nor take it out. Closed discussions can be news. Drafts and discussions the caller has muted are not; both are left out before the five are taken.

Numbers: discussions (published ones), open questions (published discussions without an answer, closed ones included), comments (all comments of the published discussions) and members (the people in the team, the caller included). Decided for the owner: no draft counts, not even the caller's own, so that everybody in the team reads the same numbers. Decided for the owner: muted discussions count, since a total is looked up and points out nothing new." \
  --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts" \
  --assert "seven days: a comment just inside is news, one just outside is not" \
  --assert "only others' comments; each discussion once, with the latest of them; newest first; five at most" \
  --assert "own and other people's drafts, muted discussions (before taking five) and other teams are not news" \
  --assert "drafts and other teams count in no number; muted and closed discussions count"
ursus new api_contract API-HOME --parent HOME --title "GET /home" --text "GET {API_URL}/home answers 200 with \`{ news, numbers }\`, as in DOM-HOME. \`news\` is a list of \`{ discussionId, title, lastCommentBy, lastCommentAt }\`: \`lastCommentBy\` is first and last name of the writer (\`Former member\`), \`lastCommentAt\` a number. \`numbers\` is \`{ discussions, openQuestions, comments, members }\`, all exact. 401 when not signed in." --link implements:DOM-HOME \
  --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts" \
  --assert "exactly these fields; names of writers, Former member for one who left; 401 signed out"
ursus new behavior HOME-API --parent HOME --title "The mocked API answers GET /home" --text "The mocked API answers as API-HOME says, from the data as it is at that moment." --link implements:API-HOME \
  --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts" --assert "the answer follows the stored data"
ursus new behavior HOME-UI --parent HOME --title "The home page shows news and numbers" --text "/app keeps its greeting and shows two section
... [2555 more characters]
````
<details><summary>result, 2506 chars</summary>

````
created nodes/features/HOME.json
linked
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
edited
# HOME-API [behavior]: The mocked API answers GET /home

The mocked API answers as API-HOME says, from the data as it is at that moment.

Rules: the shared ones
In: HOME
Implements: API-HOME, DOM-HOME

# HOME-UI [behavior]: The home page shows news and numbers

/app keeps its greeting and shows two sections. Under the heading `News`: the news of DOM-HOME, each with its title as a link to the discussion, who wrote last and when; `Nothing new` when there are none. Under the heading `Your team`: the four numbers as `12 discussions`, `3 open questions`, `48 comments` and `5 members`. Opening the page shows what holds then, never what was loaded earlier.

Rules: the shared ones
In: HOME
Depends on: HOME-API

# HOME-REPLY [behavior]: Reply to news on the home page

Each entry of News has a button `Reply` that opens a form in that entry, with the field `Your reply` and the buttons `Send` and `Cancel`. `Send` adds what was written as a comment to that discussion; then the form closes and the page shows the new numbers. An empty reply is not sent. `Cancel` and Escape close the form, asking first as POL-FORM-DISCARD says when something was written. Several forms can be open at once. An open form stays, with its text, when the news changes and its discussion is no longer among them. A closed discussion has no `Reply`. When a reply is refused because the discussion has meanwhile been closed, the form stays open with what was typed, without `Send`. Decided for the owner: sending raises no success message (POL-NO-SUCCESS-MSG): `Comment Created` belongs to the Create Comment form, and this form is new.

Rules: the shared ones
In: HOME
Depends on: HOME-UI

# Binding: contracts

## API-HOME [api_contract]: GET /home

GET {API_URL}/home answers 200 with `{ news, numbers }`, as in DOM-HOME. `news` is a list of `{ discussionId, title, lastCommentBy, lastCommentAt }`: `lastCommentBy` is first and last name of the writer (`Former member`), `lastCommentAt` a number. `numbers` is `{ discussions, openQuestions, comments, members }`, all exact. 401 when not signed in.

ok: 0 error(s), 0 warning(s)
Changed: FORM-DISCARD, HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is re
... [6 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  canSeeDiscussion,
  isAnswered,
  isMuted,
  networkDelay,
  presentAuthor,
  requireAuth,
} from '../utils';

const NEWS_PERIOD = 7 * 24 * 60 * 60 * 1000;
const NEWS_SIZE = 5;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // no draft counts, not even the caller's own: everybody reads the same
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter((discussion) => !discussion.draft)
          .filter((discussion) => canSeeDiscussion(user, discussion))
          .map((discussion) => [discussion.id, discussion]),
      );

      const comments = db.comment
        .getAll()
        .filter((comment) => discussions.has(comment.discussionId));

      const since = Date.now() - NEWS_PERIOD;
      const seen = new Set<string>();
      const news = comments
        .filter((comment) => comment.authorId !== user?.id)
        .filter((comment) => comment.createdAt >= since)
        .filter((comment) => !isMuted(user!.id!, comment.discussionId))
        .sort((a, b) => b.createdAt - a.createdAt)
        // the latest of each discussion
        .filter(({ discussionId }) => {
          if (seen.has(discussionId)) return false;
          seen.add(discussionId);
          return true;
        })
        .slice(0, NEWS_SIZE)
        .map(({ discussionId, authorId, createdAt }) => {
          const { title, teamId } = discussions.get(discussionId)!;
          const author = presentAuthor(authorId, teamId);
          return {
            discussionId,
            title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: createdAt,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.size,
          openQuestions: [...discussions.keys()].filter((id) => !isAnswered(id))
            .length,
          comments: comments.length,
          members: db.user.count({
            where: { teamId: { equals: user?.teamId } },
          }),
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
EOF
python3 - <<'EOF'
p='testing/mocks/handlers/index.ts'; s=open(p).read()
s=s.replace("import { discussionsHandlers } from './discussions';\n","import { discussionsHandlers } from './discussions';\nimport { homeHandlers } from './home';\n")
s=s.replace("  ...discussionsHandlers,\n","  ...discussionsHandlers,\n  
... [25963 more characters]
````
<details><summary>result, 10205 chars</summary>

````
stderr | src/app/routes/app/__tests__/home.test.tsx > opening the page again shows what holds then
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

stderr | src/app/routes/app/__tests__/home.test.tsx > opening the page again shows what holds then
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
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/nod
... [7705 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/home.test.tsx'; s=open(p).read()
s=s.replace("return within(link.closest('li')!);","return link.closest('li')!;")
names=r"(item|open|lunch|dinner|kept)"
s=re.sub(r"\b"+names+r"\.(getBy\w+|findBy\w+|queryBy\w+)\(",r"within(\1).\2(",s)
s=re.sub(r"\(await entry\(('[^']+')\)\)\.(\w+)\(",r"within(await entry(\1)).\2(",s)
s=re.sub(r"\(\s*await entry\(('[^']+')\)\s*\)\.(\w+)\(",r"within(await entry(\1)).\2(",s)
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/home.test.tsx >/dev/null; yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep -v "^ \|^$\|^stderr\|^Warning\|^When\|^act\|^/\*\|^});\|^This" | tail -30; yarn vitest run 2>&1 | grep -E "Test Files|Tests |✓ src.*home|✗|×|FAIL"
````
<details><summary>result, 2333 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/home.test.tsx
  119:1  error  Test has no assertions  vitest/expect-expect

✖ 1 problem (1 error, 0 warnings)

[96msrc/app/routes/app/__tests__/home.test.tsx[0m:[93m129[0m:[93m3[0m - [91merror[0m[90m TS2304: [0mCannot find name 'expectwithinwithin'.

[7m129[0m   expectwithinwithin(await entry('Meanwhile')).toBeTruthy();
[7m   [0m [91m  ~~~~~~~~~~~~~~~~~~[0m

[96msrc/app/routes/app/__tests__/home.test.tsx[0m:[93m219[0m:[93m5[0m - [91merror[0m[90m TS2304: [0mCannot find name 'withinwithin'.

[7m219[0m     withinwithin(await entry('Old')).getByLabelText(/Your reply/),
[7m   [0m [91m    ~~~~~~~~~~~~[0m

[96msrc/app/routes/app/__tests__/home.test.tsx[0m:[93m233[0m:[93m5[0m - [91merror[0m[90m TS2304: [0mCannot find name 'withinwithin'.

[7m233[0m     withinwithin(await entry('Closed one')).queryByRole('button', {
[7m   [0m [91m    ~~~~~~~~~~~~[0m


Found 3 errors in the same file, starting at: src/app/routes/app/__tests__/home.test.tsx[90m:129[0m

yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run
No `HydrateFallback` element provided to render during initial hydration
No `HydrateFallback` element provided to render during initial hydration
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
ReferenceError: expectwithinwithin is not defined
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯
ReferenceError: withinwithin is not defined
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯
ReferenceError: withinwithin is not defined
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
   × opening the page again shows what holds then 477ms
   × an open form stays when its discussion leaves the news 1225ms
   × a closed discussion has no Reply 651ms
 ✓ src/testing/mocks/handlers/__tests__/home.test.ts  (6 tests) 1268ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/home.test.tsx > opening the page again shows what holds then
 FAIL  src/app/routes/app/__tests__/home.test.tsx > an open form stays when its discussion leaves the news
 FAIL  src/app/routes/app/__tests__/home.test.tsx > a closed discussion has no Reply
 Test Files  1 failed | 47 passed (48)
      Tests  3 failed | 225 passed (228)
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
f=src/app/routes/app/__tests__/home.test.tsx
sed -i "s/expectwithinwithin(await entry('Meanwhile')).toBeTruthy()/expect(await entry('Meanwhile')).toBeInTheDocument()/; s/withinwithin(/within(/g" $f
npx prettier --write $f >/dev/null; yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep -E "Test Files|Tests |×|FAIL|Unhandled"
````
<details><summary>result, 57 chars</summary>

````
 Test Files  48 passed (48)
      Tests  228 passed (228)
````
</details>

Tests, lint and types pass. Next, the graph's method asks me to break each stated behaviour on purpose and confirm that a test notices.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/t/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news.tsx'
T='src/features/home/components/team-numbers.tsx'; I='src/components/ui/form/inline-form.tsx'
R='src/features/comments/components/reply-to-discussion.tsx'; D='src/app/routes/app/dashboard.tsx'
G='src/features/home/api/get-home.ts'
M=[
('7d',H,'7 * 24 *','8 * 24 *'),('6.99d',H,'7 * 24 *','6 * 24 *'),
('mine',H,'comment.authorId !== user?.id','true'),('dedupe',H,'if (seen.has(discussionId)) return false;',''),
('order',H,'b.createdAt - a.createdAt','a.createdAt - b.createdAt'),('five',H,'NEWS_SIZE = 5','NEWS_SIZE = 6'),
('draft',H,'.filter((discussion) => !discussion.draft)',''),('team',H,"where: { teamId: { equals: user?.teamId } } })\n          .filter((discussion) => !discussion.draft)\n          .filter((discussion) => canSeeDiscussion(user, discussion))","where: {} })\n          .filter((discussion) => !discussion.draft)"),
('muted',H,'!isMuted(user!.id!, comment.discussionId)','true'),('former',H,'presentAuthor(authorId, teamId)','presentAuthor(authorId, db.user.findFirst({where:{id:{equals:authorId}}})?.teamId) ?? {firstName:"x",lastName:"y"}'),
('open',H,'!isAnswered(id)','true'),('members',H,'where: { teamId: { equals: user?.teamId } },\n          }),','where: {},\n          }),'),
('401',H,'{ status: 401 }','{ status: 200 }'),
('nothing',N,'Nothing new','None'),('href',N,'getHref(entry.discussionId)','getHref("x")'),
('who',N,'{entry.lastCommentBy}, ',''),('keep',N,'...open.filter((entry) => !isListed(entry.discussionId)),',''),
('99',T,"formatCount(numbers.discussions, 'discussion')","`${numbers.discussions} discussions`"),
('gc',G,'gcTime: 0,','staleTime: 60000,'),
('dirtyCancel',I,'if (isDirty) {','if (false) {'),('alwaysAsk',I,'if (isDirty) {','if (true) {'),
('esc',I,"if (event.key === 'Escape') requestClose();",''),('guard',I,'dirty.length > 0 &&','asking &&'),
('dirtyIds',I,'return isDirty ? [...others, id] : others;','return isDirty ? [id] : [];'),
('done',I,'if (isDone) close.current();',''),('avail',I,'{isAvailable && submitButton}','{submitButton}'),
('closed',D,'!!discussion && !discussion.closed','!!discussion'),
('inval',D,'queryClient.invalidateQueries({\n          queryKey: getHomeQueryOptions().queryKey,\n        })','undefined'),
('toast',R,'mutationConfig: { onSuccess: onSent },',"mutationConfig: { onSuccess: () => { useNotifications.getState().addNotification({type:'success',title:'Comment Created'}); onSent(); } },"),
('empty',R,'schema={createCommentInputSchema}','schema={createCommentInputSchema.partial()}'),
('greet',D,'Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>','Welcome'),
]
for name,f,a,b in M:
    s=open(f).read()
    if a not in s: print(name,'PATTERN MISSING'); continue
    n=s.replace(a,b,1)
    if name=='toast': n="import { useNotifications } from '@/components/ui/notifications';\n"+n
    open(f,'w').write(n)
    try
... [253 more characters]
````
<details><summary>result, 1285 chars</summary>

````
7d caught
6.99d caught
mine caught
dedupe caught
order caught
five caught
draft caught
team caught
muted caught
former SURVIVED
open caught
members caught
401 caught
nothing caught
href caught
who caught
keep caught
99 caught
gc caught
dirtyCancel caught
alwaysAsk caught
esc caught
guard caught
dirtyIds caught
done caught
avail SURVIVED
closed caught
inval caught
toast caught
empty SURVIVED
greet caught
 M .eslintrc.cjs
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-to-discussion.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/app/routes/app/__tests__/home.test.tsx'; s=open(p).read()
i=s.index("test('refused because closed")
head,tail=s[:i],s[i:]
tail=tail.replace("name: 'Send' }),\n      ).not","name: /Send/ }),\n      ).not")
open(p,'w').write(head+tail)
p='src/testing/mocks/handlers/__tests__/home.test.ts'; s=open(p).read()
s=s.replace("db.user.delete({ where: { id: { equals: other.id } } });","// moved on to another team\n  db.user.update({\n    where: { id: { equals: other.id } },\n    data: { teamId: 'another-team' },\n  });")
open(p,'w').write(s)
s=open('/tmp/t/mut.py').read()
i=s.index('M=[');j=s.index('for name,f,a,b')
s=s[:i]+'''M=[
('former',H,'presentAuthor(authorId, teamId)','db.user.findFirst({ where: { id: { equals: authorId } } })!'),
('avail',I,'{isAvailable && submitButton}','{submitButton}'),
('empty',R,'schema={createCommentInputSchema}','schema={createCommentInputSchema.extend({ body: createCommentInputSchema.shape.discussionId.or(createCommentInputSchema.shape.body.removeDefault?.() ?? createCommentInputSchema.shape.body) }).partial().passthrough().transform((v) => v).innerType().extend({ body: createCommentInputSchema.shape.body.catch("") })}'),
]
'''+s[j:]
s=s.replace("('empty',R,","('empty','src/features/comments/api/create-comment.ts',\"body: z.string().min(1, 'Required'),\",\"body: z.string(),\"),\n#(")
s=s.replace("\n#('empty'","\n#") if False else s
import re
s=re.sub(r"\n#\(.*\n","\n",s)
open('/tmp/t/mut.py','w').write(s)
EOF
python3 /tmp/t/mut.py; yarn -s lint; yarn -s check-types; yarn vitest run 2>&1 | grep -E "Test Files|Tests |×|FAIL|Unhandled"; git diff --stat
````
<details><summary>result, 720 chars</summary>

````
former caught
avail caught
empty caught
 Test Files  48 passed (48)
      Tests  228 passed (228)
 apps/react-vite/.eslintrc.cjs                      |  5 ++
 apps/react-vite/src/app/routes/app/dashboard.tsx   | 63 ++++++++++++++++++++++
 apps/react-vite/src/components/ui/form/index.ts    |  1 +
 .../react-vite/src/testing/mocks/handlers/index.ts |  2 +
 apps/react-vite/src/types/api.ts                   | 17 ++++++
 specgraph/graph.json                               | 30 +++++++++++
 specgraph/nodes/behaviors/FORM-DISCARD.json        |  2 +-
 specgraph/nodes/features/APP.json                  |  3 +-
 specgraph/nodes/policies/POL-DISC-CODE.json        |  3 +-
 9 files changed, 123 insertions(+), 3 deletions(-)
````
</details>

Everything passes. Last, a check in the real app: the repository's e2e smoke test, then a look at the new page in a browser.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts e2e/tests/auth.setup.ts; ls -a . | grep -E "env|mocked"; cat .env.example 2>/dev/null
````
<details><summary>result, 3407 chars</summary>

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
... [907 more characters]
````
</details>

**16. Bash** 
````
rm -rf /tmp/t; cd /work/bulletproof-react/apps/react-vite; mkdir -p tmp-e2e
ls test-results e2e/.auth 2>/dev/null; git check-ignore -v test-results e2e/.auth playwright-report
cat > tmp-e2e/config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
import base from '../playwright.config';
export default defineConfig({
  ...base,
  testDir: '../e2e',
  reporter: 'line',
  workers: 1,
  outputDir: './out',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, storageState: p.name === 'chromium' ? 'e2e/.auth/user.json' : undefined, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })),
  webServer: { ...(base.webServer as any), cwd: '..', timeout: 60000 },
});
EOF
timeout 300 yarn -s playwright test -c tmp-e2e/config.ts smoke 2>&1 | tail -20
````
<details><summary>result, 617 chars</summary>

````
e2e/.auth:
user.json

test-results:
tests-auth.setup.ts-authenticate-setup
apps/react-vite/.gitignore:10:/test-results/	test-results
apps/react-vite/.gitignore:14:/e2e/.auth/	e2e/.auth

Running 2 tests using 1 worker

[1A[2K[1/2] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/2] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  2 passed (25.0s)
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > tmp-e2e/shot.mjs <<'EOF'
import { chromium } from '@playwright/test';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
const errors = [];
p.on('console', (m) => m.type() === 'error' && errors.push(m.text().slice(0, 200)));
const B = 'http://localhost:3000';
await p.goto(B + '/auth/register');
for (const [l, v] of [['First Name','Ann'],['Last Name','Lee'],['Email Address','ann@example.com'],['Password','secret123'],['Team Name','Team A']]) await p.getByLabel(l).fill(v);
await p.getByRole('button', { name: 'Register' }).click();
await p.waitForURL('**/app');
await p.getByText('Nothing new').waitFor();
await p.evaluate(() => {
  const db = JSON.parse(localStorage.getItem('msw-db'));
  const me = db.user[0];
  db.user.push({ ...me, id: 'bo', firstName: 'Bo', lastName: 'Kim', email: 'bo@example.com' });
  db.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', authorId: 'bo', teamId: me.teamId, createdAt: Date.now() }];
  db.comment = [{ id: 'c1', body: 'Who brings cake?', authorId: 'bo', discussionId: 'd1', createdAt: Date.now() - 3600e3 }];
  localStorage.setItem('msw-db', JSON.stringify(db));
});
await p.reload();
await p.getByRole('button', { name: 'Reply' }).click();
await p.getByLabel('Your reply').fill('I will');
await p.screenshot({ path: 'tmp-e2e/home.png' });
await p.getByRole('button', { name: 'Send' }).click();
await p.getByText('2 comments').waitFor();
console.log('sent; errors:', errors);
await b.close();
EOF
(yarn -s dev --port 3000 > tmp-e2e/dev.log 2>&1 & echo $! > tmp-e2e/pid); sleep 6; timeout 90 node tmp-e2e/shot.mjs; pkill -f "vite --port 3000"; true
````
<details><summary>result, 144 chars</summary>

````
sent; errors: [
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED',
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED'
]
````
</details>

**18. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-e2e/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react
rm -rf apps/react-vite/tmp-e2e
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph vs request, inline form** (minor). `FORM-DISCARD` said every closable form is built on the shared form drawer; the request wants a form that opens in place. Added a shared inline form (one discard guard for all open ones, since the router takes one blocker) and reworded that sentence.
- **Graph, success message** (minor, guessed). `POL-NO-SUCCESS-MSG` lists `Comment Created` as an existing message; unclear whether a new reply form posting a comment inherits it. Chose no message.
- **Request vs `POL-CLOSED-FROZEN`** (minor). A closed discussion must not offer Reply, but the requested `news` fields do not say whether it is closed. Kept the fields as asked; the page loads each listed discussion (up to five requests) to find out.
- **Lint** (minor). `testing-library/prefer-screen-queries` reports queries on a `within(...)` result kept in a variable as "destructuring from render". Rewrote the test to call `within(el)` inline.
- **Playwright** (minor). The repo config does not find the preinstalled Chromium; ran the smoke test with a temporary config setting `executablePath`, removed afterwards.
- **My slip** (minor). Put a throwaway mutation script in `/tmp/t`, outside the work directory; deleted it.
EOF
ursus check --strict; ursus fmt --check; ursus affected --since HEAD
git add -A; git status --short
git commit -q -F - <<'EOF'
Show news and team numbers on the home page

/app lists the discussions others commented in during the last seven days,
with a reply form in place, and counts the team's discussions, open
questions, comments and members. Adds GET /home to the mocked API and a
shared inline form that asks before discarding.

Open decisions:
- Drafts, the caller's own too, count in no number; alternative: count own drafts (DOM-HOME)
- Muted discussions count in the numbers but are not news; alternative: leave them out of both (DOM-HOME)
- News names the latest comment by somebody else, so replying leaves the entry; alternative: drop answered entries (DOM-HOME)
- Closed discussions are news, without Reply; alternative: leave them out (DOM-HOME, HOME-REPLY)
- GET /home has only the requested fields; the page loads each listed discussion to learn whether it is closed; alternative: a `closed` field (HOME-REPLY, API-HOME)
- A reply raises no success message; alternative: `Comment Created` (HOME-REPLY)
- Several reply forms can be open at once; Escape cancels like Cancel (HOME-REPLY)
- FORM-DISCARD: "Every closable form is built on the shared form drawer, which does this." is now "... on the shared form drawer or, when it opens inside a page, on the shared inline form; both do this."
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -1
````
<details><summary>result, 1416 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Changed: FORM-DISCARD, HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is reached.
M  apps/react-vite/.eslintrc.cjs
A  apps/react-vite/src/app/routes/app/__tests__/home.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
M  apps/react-vite/src/components/ui/form/index.ts
A  apps/react-vite/src/components/ui/form/inline-form.tsx
A  apps/react-vite/src/features/comments/components/reply-to-discussion.tsx
A  apps/react-vite/src/features/home/api/get-home.ts
A  apps/react-vite/src/features/home/components/news.tsx
A  apps/react-vite/src/features/home/components/team-numbers.tsx
A  apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
A  apps/react-vite/src/testing/mocks/handlers/home.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-HOME.json
M  specgraph/nodes/behaviors/FORM-DISCARD.json
A  specgraph/nodes/behaviors/HOME-API.json
A  specgraph/nodes/behaviors/HOME-REPLY.json
A  specgraph/nodes/behaviors/HOME-UI.json
A  specgraph/nodes/domains/DOM-HOME.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HOME.json
M  specgraph/nodes/policies/POL-DISC-CODE.json
ok: 0 of 1 change(s) break the spec/code rule
f4a86e1 Show news and team numbers on the home page
````
</details>

The home page at `/app` now shows **News** and **Your team** under the greeting, backed by a new `GET /home` in the mocked API. It's all in one commit (`f4a86e1`), with the code and spec graph updated together.

**What you get**
- **News:** up to five discussions that someone else commented in during the last seven days, each with a title link, who wrote last and when, or "Nothing new".
- **Reply:** opens a form in the entry with "Your reply", "Send" and "Cancel". It asks before discarding typed text, including when you leave the page.
- **Your team:** discussions, open questions, comments and members, shown as `99+` above 99 as the project's rules require.

**Decisions I made for you**
- Drafts aren't counted, not even your own, so everyone in the team sees the same numbers.
- Muted discussions are left out of News but still counted.
- After you reply, the entry stays in News, still naming the last other person who wrote.
- Closed discussions appear in News without a Reply button.
- `GET /home` returns only the fields you listed. To know whether a discussion is closed, the page loads each listed one, up to five extra requests. Adding a `closed` field would avoid that.
- Sending a reply shows no success message, because a project rule bans new ones. The form closes and the comment count goes up.
- Several reply forms can be open at once, and Escape works like Cancel.
- I reworded one older spec rule (`FORM-DISCARD`): forms that open inside a page may use a new shared inline form instead of the drawer.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 228 of 228 passed |
| `yarn check-types`, `yarn lint` | clean |
| End-to-end smoke test (Playwright) | passed, using a temporary config for the preinstalled Chromium |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |
| Deliberately breaking the new behaviour | every break was caught after I tightened the tests |

I also opened the page in a real browser and sent a reply. The only console errors were two resources that failed to load over the network.

The work log is at `/work/handoff/worklog.md`. It includes one slip of mine: I put a temporary test script in `/tmp`, outside the work directory, and deleted it afterwards.
