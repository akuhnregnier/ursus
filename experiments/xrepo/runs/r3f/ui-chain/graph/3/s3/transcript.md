# 3 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline | head -5; ls; ls .claude/skills specgraph; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; ls /work/handoff
````
<details><summary>result, 15900 chars</summary>

````
On branch main
nothing to commit, working tree clean
e175a6d Add closed discussions, comment counts, publish confirmation, Former member
16d1436 Add drafts, discard-changes question and no new success messages
b1d204c Initial commit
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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus sh
... [13400 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 12644 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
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
    DRAFT-HIDDEN [behavior]: Another user's draft is as if it did not exist
    DRAFT-SIGNOUT [behavior]: Signing out leaves no drafts behind in the browser
    DRAFT-UI-SAVE [behavior]: The create form saves a draft
    DRAFT-UI-VIEW [behavior]: A draft is marked and can be published from its page
    POL-DRAFT-PRIVATE [policy]: Only its author can learn that a draft exists
  FORMS [feature]: Forms and messages
    FORM-DISCARD [behavior]: Closing a changed form asks first
    POL-FORM-DISCARD [policy]: Nobody loses what they have typed by closing a form
    POL-NO-SUCCESS [policy]: No new success messages
  TEAM [feature]: People of the team
    MEMBER-FORMER [behavior]: Removed people are named Former member

... [10144 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context API-CLOSE CLOSE-API CLOSE-UI DOM-CLOSED API-DRAFT DRAFT-API DRAFT-HIDDEN MEMBER-FORMER --rule-titles
````
<details><summary>result, 8340 chars</summary>

````
# API-CLOSE [api_contract]: Close and reopen endpoints

PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; success is 200 with the updated discussion, persisted. 401 when not signed in, 403 for a non-admin, 404 `Discussion not found` when the caller cannot see it, 400 `You cannot close a draft` for PUT on a draft. Closing a closed discussion and reopening an open one succeed and change nothing. Every answer that holds a discussion has the field `closed`; stored discussions without it are open. Create and edit requests cannot set `closed`. On a closed discussion PATCH, POST /comments and DELETE /comments/:id of one of its comments answer 409 `Discussion is closed`; a caller who cannot see the discussion gets 404 for PATCH and POST as before. Decided for the owner: deleting a comment of a closed discussion is answered 409 to every signed-in caller.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSED

# CLOSE-API [behavior]: The API closes discussions and keeps them unchanged

When a client closes or reopens a discussion, or tries to change a closed one, the mocked API stores and answers as API-CLOSE says.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED
Depends on: DRAFT-API

# CLOSE-UI [behavior]: Admins close and reopen on the page; closed is marked and offers no changes

On the page of a published discussion an admin has the button `Close discussion`, or `Reopen discussion` when it is closed; either acts at once, without a message, and the page and the list follow. A closed discussion has the word `Closed` in its list row and on its page. Its page offers nobody `Update Discussion`, `Create Comment` or `Delete Comment`; the comments stay readable with the same names and dates as before. Deleting and pinning it in the list work as before. A draft has no close button. Decided for the owner: a form that was open while somebody else closed the discussion is refused by the API with its message and keeps its text.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED
Depends on: CLOSE-API

# DOM-CLOSED [domain]: Closed discussion

A discussion is open or closed (`closed: boolean`, open when created). Only an ADMIN of its team closes and reopens it. A draft cannot be closed (decided for the owner: a draft is not yet a record of anything agreed).

Rules: the shared ones
In: CLOSE

# API-DRAFT [api_contract]: Drafts in the discussions API

Every answer that holds a discussion has t
... [5840 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; git ls-files . | grep -v '__tests__\|components/ui/.*stories'; cat testing/mocks/db.ts testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts
````
<details><summary>result, 22598 chars</summary>

````
app/index.tsx
app/provider.tsx
app/router.tsx
app/routes/app/dashboard.tsx
app/routes/app/discussions/discussion.tsx
app/routes/app/discussions/discussions.tsx
app/routes/app/profile.tsx
app/routes/app/root.tsx
app/routes/app/users.tsx
app/routes/auth/login.tsx
app/routes/auth/register.tsx
app/routes/landing.tsx
app/routes/not-found.tsx
assets/logo.svg
components/errors/main.tsx
components/layouts/auth-layout.tsx
components/layouts/content-layout.tsx
components/layouts/dashboard-layout.tsx
components/layouts/index.ts
components/seo/head.tsx
components/seo/index.ts
components/ui/button/button.tsx
components/ui/button/index.ts
components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
components/ui/dialog/confirmation-dialog/index.ts
components/ui/dialog/dialog.tsx
components/ui/dialog/index.ts
components/ui/drawer/drawer.tsx
components/ui/drawer/index.ts
components/ui/dropdown/dropdown.tsx
components/ui/dropdown/index.ts
components/ui/form/dirty-forms.ts
components/ui/form/discard-changes-dialog.tsx
components/ui/form/error.tsx
components/ui/form/field-wrapper.tsx
components/ui/form/form-drawer.tsx
components/ui/form/form.tsx
components/ui/form/index.ts
components/ui/form/input.tsx
components/ui/form/label.tsx
components/ui/form/leave-guard.tsx
components/ui/form/select.tsx
components/ui/form/switch.tsx
components/ui/form/textarea.tsx
components/ui/link/index.ts
components/ui/link/link.tsx
components/ui/md-preview/index.ts
components/ui/md-preview/md-preview.tsx
components/ui/notifications/index.ts
components/ui/notifications/notification.tsx
components/ui/notifications/notifications-store.ts
components/ui/notifications/notifications.tsx
components/ui/spinner/index.ts
components/ui/spinner/spinner.tsx
components/ui/table/index.ts
components/ui/table/pagination.tsx
components/ui/table/table.tsx
config/env.ts
config/paths.ts
features/auth/components/login-form.tsx
features/auth/components/register-form.tsx
features/comments/api/create-comment.ts
features/comments/api/delete-comment.ts
features/comments/api/get-comments.ts
features/comments/components/comments-list.tsx
features/comments/components/comments.tsx
features/comments/components/create-comment.tsx
features/comments/components/delete-comment.tsx
features/discussions/api/close-discussion.ts
features/discussions/api/create-discussion.ts
features/discussions/api/delete-discussion.ts
features/discussions/api/get-discussion.ts
features/discussions/api/get-discussions.ts
features/discussions/api/pin-d
... [20098 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/utils.ts testing/mocks/handlers/users.ts testing/mocks/handlers/index.ts utils/format.ts; grep -rn "formatDate\|toLocale\|new Date\|dayjs\|Intl\." --include=*.ts* . | grep -v __tests__; cat app/router.tsx config/paths.ts
````
<details><summary>result, 12123 chars</summary>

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

// The one way to look a discussion up: another team's discussion and another
// user's draft are as if they did not exist.
export function findVisi
... [9623 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/discussion.tsx features/discussions/components/discussion-view.tsx features/discussions/api/close-discussion.ts features/discussions/api/delete-discussion.ts features/discussions/api/get-discussions.ts components/ui/table/pagination.tsx app/routes/app/users.tsx; sed -n '/const navigation/,/filter(Boolean)/p' components/layouts/dashboard-layout.tsx; head -30 components/layouts/dashboard-layout.tsx
````
<details><summary>result, 14808 chars</summary>

````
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
              fallback={
                <div>Failed to load comments. Try to refresh the page.</div>
              }
            >
              <Comments
                discussionId={discussionId}
                isClosed={discussion.closed}
              />
            </ErrorBoundary>
          </div>
        )}
      </ContentLayout>
    </>
  );
};

export default DiscussionRoute;
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate 
... [12308 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/test-utils.tsx src/testing/data-generators.ts; ls src/features/*/*/__tests__ src/app/routes/app/__tests__ src/app/routes/app/discussions/__tests__ src/testing/mocks/__tests__ 2>/dev/null; cat src/lib/react-query.ts; cat src/features/comments/api/create-comment.ts; cat src/types/api.ts; grep -n '"scripts"' -A20 package.json; ls e2e e2e/tests
````
<details><summary>result, 9277 chars</summary>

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
... [6777 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files | grep test | grep -v '^src/app/routes' ; ursus show DRAFT-API --checks; ursus show DRAFT-SIGNOUT; grep -n "queryClient\|clear\|removeQueries" src/lib/auth.tsx src/app/provider.tsx; grep -rln "formatDate\|AM\b\|PM\b\|20[0-9][0-9]" src --include=*.test.tsx; sed -n 1,60p src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx; cat vite.config.ts | sed -n '/test:/,$p'
````
<details><summary>result, 5102 chars</summary>

````
__mocks__/vitest-env.d.ts
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/components/seo/__tests__/head.test.tsx
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/form/__tests__/form-drawer.test.tsx
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/notifications/__tests__/notifications.test.ts
src/features/auth/components/__tests__/login-form.test.tsx
src/features/auth/components/__tests__/register-form.test.tsx
src/hooks/__tests__/use-disclosure.test.ts
src/lib/__tests__/authorization.test.tsx
src/lib/__tests__/logout.test.tsx
src/lib/__tests__/redirect-to.test.tsx
src/testing/data-generators.ts
src/testing/mocks/browser.ts
src/testing/mocks/db.ts
src/testing/mocks/handlers/__tests__/discussions-close.test.ts
src/testing/mocks/handlers/__tests__/discussions-list.test.ts
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
src/testing/mocks/handlers/__tests__/discussions-write.test.ts
src/testing/mocks/handlers/__tests__/drafts-api.ts
src/testing/mocks/handlers/__tests__/drafts-private.test.ts
src/testing/mocks/handlers/__tests__/drafts.test.ts
src/testing/mocks/handlers/__tests__/former-member.test.ts
src/testing/mocks/handlers/auth.ts
src/testing/mocks/handlers/comments.ts
src/testing/mocks/handlers/discussions.ts
src/testing/mocks/handlers/index.ts
src/testing/mocks/handlers/teams.ts
src/testing/mocks/handlers/users.ts
src/testing/mocks/index.ts
src/testing/mocks/server.ts
src/testing/mocks/utils.ts
src/testing/setup-tests.ts
src/testing/test-utils.tsx
src/utils/__tests__/format.test.ts
# DRAFT-API [behavior]: The API creates and publishes drafts

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/drafts.test.ts
  - draft field in the answers of create, get, list and edit
  - PATCH cannot set draft
  - publish sets createdAt to now, a second publish keeps it
  - 403 for a non-admin publishing
  - pin and comment on a draft give 400 and change nothing
# DRAFT-SIGNOUT [behavior]: Signing out leaves no drafts behind in the browser

When a user signs out, what the app has loaded for them is dropped, so that the next user of the same tab is shown none of it.
--- links out:
--- linked from:
contains	DRAFT	Drafts of discussions
src/lib/auth.tsx:83:  const queryClient = useQueryClient();
src/lib/auth.tsx:89:      queryClient.removeQue
... [2602 more characters]
````
</details>

I've read the graph and the mocked API. Next I'm writing the new behavior and rules (activity, muting, times) into the spec graph, then the code.


**9. Bash** 
````
cd /work/bulletproof-react
set -e
T=apps/react-vite
run() { echo "cd $T && yarn vitest run $*"; }
ursus new feature ACTIVITY --title "Activity" --parent APP --text "What happened in the team's discussions, on one page, and muting what somebody does not care for."
ursus new feature TIMES --title "Times" --parent APP --text "How the app shows points in time."

ursus new policy POL-ACTIVITY-COMPLETE --severity hard --title "Whatever anybody does in a discussion is in the activity" --link constrains:APP \
 --text "The activity is meant to spare people asking what is new, so it is complete: whatever anybody does in a published discussion, today or with anything added later, records one entry in the activity. A new way to change a discussion or what is in it comes with its entry type. Not an entry: a request that is refused or changes nothing, what concerns a draft (POL-DRAFT-PRIVATE), muting and unmuting (each person's own setting) and reading. Deleting a discussion records nothing and removes its entries. Nothing that happened before the activity existed needs an entry." \
 --verification "$(run src/testing/mocks/handlers/__tests__/activity.test.ts)" \
 --assert "each way of doing something in a discussion records one entry of its type" --assert "refused requests, requests that change nothing and drafts record none" --assert "deleting a discussion removes its entries only"

ursus new policy POL-MUTED-QUIET --severity hard --title "A muted discussion does not make itself heard" --link constrains:APP \
 --text "A discussion that a person has muted does not make itself heard to that person: it is left out of the activity and of everything else in which the app points out what is new, today or added later (feeds, badges, counts of new things, highlights, notifications of what others did). It stays in the discussion list and on its page like any other. Muting concerns only the person who did it." \
 --verification "$(run src/testing/mocks/handlers/__tests__/mute.test.ts)" \
 --assert "a muted discussion's entries, old and new, are not in that person's activity nor in its total" --assert "other people's activity is unchanged" --assert "the discussion stays in the list"

ursus new policy POL-TIMES --severity hard --title "All times read Today, Yesterday or a date" --link constrains:APP \
 --text "Every point in time that the app shows, today or added later, reads \`Today, 14:05\` when it is on the current calendar day, \`Yesterday, 14:05\` when on the one before, and otherwise \`3 Mar 2026, 14:05\` (day without leading zero, English month of three letters). 24-hour clock, the browser's time zone. A time in the future beyond today is given as a date. The API answers timestamps as before."

ursus new behavior TIMES-SHOWN --parent TIMES --title "Lists, pages and comments show times that way" --text "The discussion list, the page of a discussion, its comments, the user list and the activity show their times as POL-TIMES says, all through one shared formatter." 
... [4965 more characters]
````
<details><summary>result, 3607 chars</summary>

````
created nodes/features/ACTIVITY.json
created nodes/features/TIMES.json
created nodes/policies/POL-ACTIVITY-COMPLETE.json
created nodes/policies/POL-MUTED-QUIET.json
error: not a valid policy node:
  : "verification" is a required property
  a policy is made with --title --text --severity --verification
created nodes/behaviors/TIMES-SHOWN.json
error: not a valid domain node:
  : "verification" is a required property
  a domain is made with --title --text --verification
error: not a valid api_contract node:
  : "verification" is a required property
  a api_contract is made with --title --text --verification
created nodes/behaviors/ACTIVITY-API.json
note: ACTIVITY-API implements API-ACTIVITY: there is no node API-ACTIVITY yet. Create it, or `ursus unlink ACTIVITY-API implements API-ACTIVITY`; until then `ursus check` fails
created nodes/behaviors/ACTIVITY-PAGE.json
error: not a valid api_contract node:
  : "verification" is a required property
  a api_contract is made with --title --text --verification
created nodes/behaviors/MUTE-API.json
note: MUTE-API implements API-MUTE: there is no node API-MUTE yet. Create it, or `ursus unlink MUTE-API implements API-MUTE`; until then `ursus check` fails
created nodes/behaviors/MUTE-UI.json
edited
FAIL: 2 error(s), 0 warning(s)
ERROR [missing_target] ACTIVITY-API.links.implements -> API-ACTIVITY: no such node
ERROR [missing_target] MUTE-API.links.implements -> API-MUTE: no such node
# Nodes

POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes (constrains APP)
ACTIVITY [feature]: Activity (in APP)
TIMES [feature]: Times (in APP)
POL-ACTIVITY-COMPLETE [policy]: Whatever anybody does in a discussion is in the activity (constrains APP)
POL-MUTED-QUIET [policy]: A muted discussion does not make itself heard (constrains APP)
TIMES-SHOWN [behavior]: Lists, pages and comments show times that way (in TIMES)
ACTIVITY-API [behavior]: The API records and lists activity (in ACTIVITY, depends_on CLOSE-API, depends_on DRAFT-API)
ACTIVITY-PAGE [behavior]: Activity page (in ACTIVITY, depends_on ACTIVITY-API)
MUTE-API [behavior]: The API mutes per person (in ACTIVITY, depends_on ACTIVITY-API)
MUTE-UI [behavior]: Mute and Unmute on the page of a discussion (in ACTIVITY, depends_on MUTE-API)

# Rules that bind them (`ursus show ID` has the text)

- POL-DRAFT-PRIVATE [policy]: Only its author can learn that a draft exists (binds all of them)
- POL-FORM-DISCARD [policy]: Nobody loses what they have typed by closing a form (bin
... [1107 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react
set -e
T=apps/react-vite
run() { echo "cd $T && yarn vitest run $*"; }
A=src/testing/mocks/handlers/__tests__/activity.test.ts
M=src/testing/mocks/handlers/__tests__/mute.test.ts
ursus new policy POL-TIMES --severity hard --title "All times read Today, Yesterday or a date" --link constrains:APP \
 --text "Every point in time that the app shows, today or added later, reads \`Today, 14:05\` when it is on the current calendar day, \`Yesterday, 14:05\` when on the one before, and otherwise \`3 Mar 2026, 14:05\` (day without leading zero, English month of three letters). 24-hour clock, the browser's time zone. A time in the future beyond today is given as a date. The API answers timestamps as before." \
 --verification "$(run src/utils/__tests__/format.test.ts src/app/routes/app/__tests__/times.test.tsx)" --assert "the three forms" --assert "every view that shows a time uses them"
ursus new domain DOM-ACTIVITY --parent ACTIVITY --title "Activity entry" --text "An entry says who did what in which discussion and when. Types: \`discussion_created\` (a discussion is created as published, or a draft is published), \`discussion_edited\` (title or text of a published discussion changes), \`comment_added\`, \`comment_deleted\`, \`discussion_closed\`, \`discussion_reopened\`, \`discussion_pinned\`, \`discussion_unpinned\`. Decided for the owner: pinning and unpinning are things done to a discussion and have entries. An entry keeps who did it and names that person and the discussion as they are called when the entry is read." \
 --verification "$(run $A)" --assert "each type for its action" --assert "current title and name"
ursus new api_contract API-ACTIVITY --parent ACTIVITY --title "GET /activity" --link implements:DOM-ACTIVITY --text "GET {API_URL}/activity?page=1 answers 401 when not signed in, else 200 \`{ data, meta: { page, total, totalPages } }\`. \`data\` holds up to 20 entries \`{ id, type, actorName, discussionId, discussionTitle, createdAt }\` and no other field, newest first (of equal times the later recorded first), of the discussions of the caller's team that the caller may see and has not muted. \`actorName\` is first and last name, \`Former member\` for who is not in the team. Page is a positive integer, anything else means 1; a page past the end has no data and the true totals." \
 --verification "$(run $A)" --assert "fields, order, page size, meta and 401"
ursus new api_contract API-MUTE --parent ACTIVITY --title "Mute and unmute endpoints" --text "PUT {API_URL}/discussions/:discussionId/mute mutes a discussion for the caller and DELETE on the same URL unmutes it; no body; success is 200 with the discussion, persisted. Anybody signed in may, also on a closed discussion; 401 when not signed in, 404 \`Discussion not found\` when the caller cannot see it. Repeating either changes nothing and succeeds. Every answer that holds a discussion has the field \`muted\`, the caller's own." \
 --verification "$(run $M)" --asser
... [89 more characters]
````
<details><summary>result, 1105 chars</summary>

````
created nodes/policies/POL-TIMES.json
created nodes/domains/DOM-ACTIVITY.json
created nodes/api_contracts/API-ACTIVITY.json
created nodes/api_contracts/API-MUTE.json
ok: 0 error(s), 0 warning(s)
Changed: POL-CLOSED-FROZEN, ACTIVITY, TIMES, POL-ACTIVITY-COMPLETE, POL-MUTED-QUIET, TIMES-SHOWN, ACTIVITY-API, ACTIVITY-PAGE, MUTE-API, MUTE-UI, POL-TIMES, DOM-ACTIVITY, API-ACTIVITY, API-MUTE
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 37 nodes
POL-ACTIVITY-COMPLETE	Whatever anybody does in a discussion is in the activity	binds 37 nodes
POL-MUTED-QUIET	A muted discussion does not make itself heard	binds 37 nodes
POL-TIMES	All times read Today, Yesterday or a date	binds 37 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
````
</details>

Graph passes `check --strict`. Now the code: mock API first.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/edit.py <<'EOF'
import re,sys
def sub(f,a,b,count=1):
    s=open(f).read()
    assert s.count(a)>=1,(f,a)
    s=s.replace(a,b) if count==0 else s.replace(a,b,count)
    open(f,'w').write(s)
db='src/testing/mocks/db.ts'
sub(db,"""    createdAt: Date.now,
  },
};

export const db""","""    createdAt: Date.now,
  },
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    teamId: String,
    createdAt: Date.now,
  },
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};

export const db""")
u='src/testing/mocks/utils.ts'
sub(u,"import { db } from './db';","""import type { ActivityType } from '@/types/api';

import { db, persistDb } from './db';""")
open(u,'a').write("""
const mutesOf = (userId: string | undefined, discussionId: string) => ({
  where: {
    userId: { equals: userId },
    discussionId: { equals: discussionId },
  },
});

export const isMuted = (userId: string | undefined, discussionId: string) =>
  db.mute.count(mutesOf(userId, discussionId)) > 0;

export const setMuted = async (
  userId: string,
  discussionId: string,
  muted: boolean,
) => {
  if (muted === isMuted(userId, discussionId)) return;
  if (muted) {
    db.mute.create({ userId, discussionId });
  } else {
    db.mute.deleteMany(mutesOf(userId, discussionId));
  }
  await persistDb('mute');
};

// The one way to answer with a stored discussion: what the caller gets to see
export function discussionAnswer<
  T extends { id: string; authorId: string },
>(discussion: T, user: { id?: string; teamId?: string } | null | undefined) {
  return {
    ...hideFormerAuthor(discussion, user?.teamId),
    muted: isMuted(user?.id, discussion.id),
  };
}

// Whatever anybody does in a published discussion is recorded here
export const recordActivity = async (
  type: ActivityType,
  discussion: { id: string; teamId: string },
  user: { id?: string } | null | undefined,
) => {
  db.activity.create({
    type,
    actorId: user?.id,
    discussionId: discussion.id,
    teamId: discussion.teamId,
  });
  await persistDb('activity');
};

export const parsePage = (value: string | null) =>
  value && /^\\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
""")
h='src/testing/mocks/handlers/discussions.ts'
s=open(h).read()
s=re.sub(r"const parsePage = [^;]*;\n\n","",s)
s=s.replace("  hideFormerAuthor,\n","  discussionAnswer,\n  isMuted,\n  parsePage,\n  recordActivity,\n  setMuted,\n")
s=re.sub(r"hideFormerAuthor\((discussion|result!|result), (user\??\.teamId)\)",r"discussionAnswer(\1, user)",s)
s=s.replace("""          ...hideFormerAuthor(discussion, discussion.teamId),""","""          ...discussionAnswer(discussion, user),""")
s=s.replace("""          author: findPerson(authorId, discussion.teamId),
          commentCount""","""          author: findPerson(authorId, discussion.teamId),
          muted: isMuted(user?.id, discussion.id),
 
... [14084 more characters]
````
<details><summary>result, 255 chars</summary>

````
10:  'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50',
18:        outline:
````
</details>

Types check. Now the tests; first how the existing API tests call the mock.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/drafts-api.ts; head -30 testing/mocks/handlers/__tests__/drafts.test.ts; cat testing/setup-tests.ts; cat utils/__tests__/format.test.ts | head -10
````
<details><summary>result, 2597 chars</summary>

````
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createUser, loginAsUser } from '@/testing/test-utils';

export const send = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

export const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

export const signInAdmin = async (properties: object = {}) => {
  const user = await createUser({ role: 'ADMIN', ...properties });
  await loginAsUser(user);
  return user;
};
import { db } from '@/testing/mocks/db';
import { createDiscussion } from '@/testing/test-utils';

import { find, send, signInAdmin } from './drafts-api';

const createDraft = async () => {
  const user = await signInAdmin();
  const { body } = await send('POST', '/discussions', {
    title: 'Plan',
    body: 'Text',
    draft: true,
  });
  return { user, draft: body };
};

test('a draft is created, listed, read and edited with draft: true', async () => {
  const { draft } = await createDraft();
  expect(draft.draft).toBe(true);

  const list = await send('GET', '/discussions?q=plan');
  expect(list.body.meta.total).toBe(1);
  expect(list.body.data[0].draft).toBe(true);
  const one = await send('GET', `/discussions/${draft.id}`);
  expect(one.body.data.draft).toBe(true);

  const edited = await send('PATCH', `/discussions/${draft.id}`, {
    title: 'Edited',
    draft: false,
  });
  expect(edited.body).toMatchObject({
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
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [12, '12 comments'],
  [99, '99 comm
... [97 more characters]
````
</details>

**13. Bash** 
````
cat > testing/mocks/handlers/__tests__/activity.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import { createDiscussion, createUser, loginAsUser } from '@/testing/test-utils';

import { send, signInAdmin } from './drafts-api';

const activity = async (page: number | string = 1) =>
  (await send('GET', `/activity?page=${page}`)).body;

const types = async () =>
  (await activity()).data.map((entry: { type: string }) => entry.type);

const post = async (extra: object = {}) =>
  (
    await send('POST', '/discussions', {
      title: 'Summer party',
      body: 'Text',
      ...extra,
    })
  ).body;

const comment = async (discussionId: string) =>
  (await send('POST', '/comments', { discussionId, body: 'Yes' })).body;

test('everything done in a discussion records one entry of its type', async () => {
  await signInAdmin({ firstName: 'Ann', lastName: 'Lee' });

  const { id } = await post();
  expect(await types()).toEqual(['discussion_created']);

  const url = `/discussions/${id}`;
  let commentId = '';
  const steps: [string, () => Promise<unknown>][] = [
    ['discussion_edited', () => send('PATCH', url, { title: 'Winter party' })],
    ['discussion_edited', () => send('PATCH', url, { body: 'Other' })],
    ['comment_added', async () => (commentId = (await comment(id)).id)],
    ['comment_deleted', () => send('DELETE', `/comments/${commentId}`)],
    ['discussion_pinned', () => send('PUT', `${url}/pin`)],
    ['discussion_unpinned', () => send('DELETE', `${url}/pin`)],
    ['discussion_closed', () => send('PUT', `${url}/close`)],
    ['discussion_reopened', () => send('DELETE', `${url}/close`)],
  ];
  const expected = ['discussion_created'];
  for (const [type, step] of steps) {
    await step();
    expected.unshift(type);
    expect(await types()).toEqual(expected);
  }

  const [entry] = (await activity()).data;
  expect(entry).toEqual({
    id: expect.any(String),
    type: 'discussion_reopened',
    actorName: 'Ann Lee',
    discussionId: id,
    discussionTitle: 'Winter party',
    createdAt: expect.any(Number),
  });
});

test('refusals, requests without a change and drafts record nothing', async () => {
  const admin = await signInAdmin();
  const { id } = await post();
  const own = await comment(id);
  const url = `/discussions/${id}`;

  await send('PATCH', url, { title: 'Summer party' });
  await send('DELETE', `${url}/pin`);
  await send('DELETE', `${url}/close`);
  await send('PUT', `${url}/publish`);
  await send('PUT', `${url}/mute`);
  await send('DELETE', `${url}/mute`);
  await send('GET', url);

  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  await loginAsUser(member);
  await send('PATCH', url, { title: 'Mine' });
  await send('PUT', `${url}/close`);
  await send('PUT', `${url}/pin`);
  await send('DELETE', `/comments/${own.id}`);
  await loginAsUser(admin);

  expect(await types()).toEqual(['com
... [14454 more characters]
````
<details><summary>result, 1998 chars</summary>

````
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<p>[39m
          [0mNo activity yet[0m
        [36m</p>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m

Ignored nodes: comments, script, style
[36m<body>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
    [36m<div[39m
      [33mclass[39m=[32m"py-6"[39m
    [36m>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<h1[39m
          [33mclass[39m=[32m"text-2xl font-semibold text-gray-900"[39m
        [36m>[39m
          [0mActivity[0m
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<p>[39m
          [0mNo activity yet[0m
        [36m</p>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ items src/app/routes/app/__tests__/activity.test.tsx:43:18
     41| const items = async () =>
     42|   within(
     43|     await screen.findByRole('list', { name: 'activity' }, wait),
       |                  ^
     44|   ).getAllByRole('listitem');
     45| 
 ❯ src/app/routes/app/__tests__/activity.test.tsx:97:17

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 38 passed (39)
      Tests  1 failed | 168 passed (169)
   Start at  02:55:51
   Duration  58.68s (transform 1.33s, setup 13.82s, collect 14.76s, tests 126.48s, environment 10.27s, prepare 2.08s)
````
</details>

The one failure is in my test: it navigates to a route the test router doesn't have. Fixing that.


**14. Bash** 
````
python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/activity.test.tsx'
s=open(f).read()
s=s.replace("""const open = (user: object, url = '/app/activity') =>
  renderApp(<ActivityRoute />, { user, path: '/app/activity', url });""","""const open = (user: object, url = '/app/activity') =>
  renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    routes: [{ path: '/elsewhere', element: <p>Elsewhere</p> }],
  });""")
s=s.replace("""  await router.navigate('/');
""","""  await router.navigate('/elsewhere');
  await screen.findByText('Elsewhere');
""")
s=s.replace("  await userEvent.click(links[0]);\n","").replace("  userEvent,\n","")
open(f,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s vitest run 2>&1 | grep -E "✓ 0|×|Test Files|Tests |Error:|❯ src" | head -20; yarn -s check-types | tail; yarn -s lint | tail -20; git status --short
````
<details><summary>result, 1703 chars</summary>

````
 Test Files  39 passed (39)
      Tests  169 passed (169)
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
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
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-PAGE.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/behaviors/TIMES-SHOWN.json
?? ../../specgraph/nodes/domains/DOM-ACTIVITY.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/features/TIMES.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
?? ../../specgraph/nodes/policies/POL-MUTED-QUIET.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

All 169 tests, types and lint pass. Next: check what sign-out clears, since `muted` and the activity are per person.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 78,105p src/lib/auth.tsx; cat e2e/tests/smoke.spec.ts | head -30; cat playwright.config.ts; ls .env*; which playwright; ls node_modules/@playwright 2>/dev/null
````
<details><summary>result, 3520 chars</summary>

````
const auth = configureAuth({ ...authConfig, userKey });

export const { useUser, useLogin, useRegister, AuthLoader } = auth;

export const useLogout: typeof auth.useLogout = (options) => {
  const queryClient = useQueryClient();

  return auth.useLogout({
    ...options,
    onSuccess: (...args) => {
      // what was loaded for this user (their drafts) is not for the next one
      queryClient.removeQueries({
        predicate: ({ queryKey }) => queryKey[0] !== userKey[0],
      });
      options?.onSuccess?.(...args);
    },
  });
};

export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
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
  await page.getByRole('button', { name: 'Publish' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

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
  /* Reporter to use. See 
... [1020 more characters]
````
</details>

Sign-out drops every query except the user, so nothing carries over. Now the existing e2e suite in a real browser, since I changed the navigation and the discussion page.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 200 npx playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -v "src/\|specgraph"
````
<details><summary>result, 1129 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     npx playwright install                                 ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
````
</details>

The project's Playwright expects a different browser build, so I'll point it at the preinstalled Chromium with a temporary config that I delete afterwards.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
timeout 200 npx playwright test -c pw.tmp.config.ts --reporter=line 2>&1 | tail -30; rm -rf pw.tmp.config.ts test-results; git status --short --ignored . | grep -v node_modules | grep '!!'
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- e2e (minor): `npx playwright test` failed: the project's Playwright wants chromium_headless_shell-1217, which is not preinstalled. Wanted: the suite to run as is. Did: ran it with a temporary config setting `executablePath=/opt/pw-browsers/chromium`, then deleted the config.
- ursus new (minor): the skill's text says features and layers have no verification, but does not say that policy, domain and api_contract require one; five `new` calls failed, one batch half-applied. Wanted: that in the skill. Did: added verifications and reran.
- TablePagination (minor, existing): "Next" links to the last page, not the following one. The activity page reuses it like the other lists; not changed.
- Mock API (minor, existing): DELETE /comments/:id does not check the team, so an admin of another team can delete a comment (the activity then says "Former member"). Not changed.
EOF
````
<details><summary>result, 521 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (28.0s)
!! .env
!! e2e/.auth/
````
</details>

All 3 e2e tests pass. Now breaking each stated property on purpose to confirm a test notices.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf e2e/.auth; cat > /tmp/mut.py <<'EOF'
import subprocess
D='src/testing/mocks/'; H=D+'handlers/'
A=H+'__tests__/activity.test.ts'; M=H+'__tests__/mute.test.ts'
P='src/app/routes/app/__tests__/activity.test.tsx'; U='src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx'
F='src/utils/__tests__/format.test.ts'; T='src/app/routes/app/__tests__/times.test.tsx'
muts=[
 ('team filter',H+'activity.ts',"{ where: { teamId: { equals: user?.teamId } } }","{}",A),
 ('mute filter',H+'activity.ts',"&& !isMuted(user?.id, discussion.id)","",M),
 ('mute per user',D+'utils.ts',"    userId: { equals: userId },\n","",M),
 ('page size',H+'activity.ts',"PAGE_SIZE = 20","PAGE_SIZE = 19",A),
 ('tie order',H+'activity.ts',".reverse()","",A),
 ('sort',H+'activity.ts',"b.createdAt - a.createdAt","a.createdAt - b.createdAt",A),
 ('draft edit',H+'discussions.ts',"changed && !discussion.draft","changed",A),
 ('no-op edit',H+'discussions.ts',"changed && !discussion.draft","!discussion.draft",A),
 ('draft create',H+'discussions.ts',"if (!result.draft) {","{",A),
 ('delete entries',H+'discussions.ts',"db.activity.deleteMany(itsRecords);","",A),
 ('delete mutes',H+'discussions.ts',"db.mute.deleteMany(itsRecords);","",M),
 ('comment del refused',H+'comments.ts',"if (result && discussion)","if (discussion)",A),
 ('list muted',H+'discussions.ts',"muted: isMuted(user?.id, discussion.id),\n          commentCount","commentCount",M),
 ('nav','src/components/layouts/dashboard-layout.tsx',"name: 'Activity'","name: 'Feed'",P),
 ('address page','src/features/activity/components/activity-list.tsx',"useActivity({ page })","useActivity({ page: 1 })",P),
 ('fresh','src/features/activity/api/get-activity.ts',"gcTime: 0,","staleTime: 60000,",P),
 ('mute refresh','src/features/discussions/api/mute-discussion.ts',"onSuccess: () =>","onError: () =>",U),
 ('yesterday','src/utils/format.ts',"subtract(1, 'day')","subtract(24, 'hour').subtract(1,'hour')",F),
 ('24h','src/utils/format.ts',"'HH:mm'","'h:mm'",F),
 ('view date','src/features/discussions/components/discussion-view.tsx',"{formatDate(discussion.createdAt)}","{new Date(discussion.createdAt).toDateString()}",T),
]
for n,f,a,b,t in muts:
    s=open(f).read(); assert a in s,n
    open(f,'w').write(s.replace(a,b,1))
    try: r=subprocess.run(['yarn','-s','vitest','run',t],capture_output=True)
    finally: open(f,'w').write(s)
    print(n,'caught' if r.returncode else 'NOT CAUGHT',flush=True)
EOF
timeout 590 python3 -I /tmp/mut.py; git status --short . | head -30
````
<details><summary>result, 1201 chars</summary>

````
team filter NOT CAUGHT
mute filter caught
mute per user caught
page size caught
tie order caught
sort caught
draft edit caught
no-op edit caught
draft create caught
delete entries caught
delete mutes caught
comment del refused caught
list muted caught
nav caught
address page caught
fresh caught
mute refresh caught
yesterday caught
24h caught
view date caught
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/__tests__/format.test.ts
 M src/utils/format.ts
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/mute.test.ts
?? src/testing/mocks/handlers/activity.ts
````
</details>

The one mutation not caught (team filter) is redundant by design: the per-discussion visibility check also filters by team, so behavior doesn't change. Final checks and commit.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -E "Test Files|Tests " ; yarn -s check-types && echo types ok; yarn -s lint && echo lint ok; npx prettier --check "src/**/*.{ts,tsx}" | tail -2; cd ../..; ursus check --strict; ursus fmt --check && echo fmt ok
git add -A apps specgraph && git commit -q -F - <<'EOF'
Add Activity page, muting of discussions and relative times

- GET /activity and /app/activity: who did what in which discussion.
- PUT/DELETE /discussions/:id/mute, per person; `muted` in all answers.
- All shown times read Today/Yesterday, HH:mm, or D MMM YYYY, HH:mm.

Open decisions:
- Pin and unpin are recorded as discussion_pinned/discussion_unpinned; alternative: only the six listed types (DOM-ACTIVITY).
- Refused and no-change requests record nothing; alternative: every save counts (POL-ACTIVITY-COMPLETE).
- Drafts record nothing; publishing records discussion_created (POL-ACTIVITY-COMPLETE).
- Muting works on closed discussions. POL-CLOSED-FROZEN old: "...and reopening it." new: adds "Muting and unmuting it change nothing in it: they are each person's own setting."
- Entries show the current title and name (DOM-ACTIVITY).
- Yesterday means the previous calendar day, in the browser's time zone (POL-TIMES).
EOF
git status --short; ursus sync --code apps/react-vite/src; git log --oneline | head -1
````
<details><summary>result, 290 chars</summary>

````
 Test Files  39 passed (39)
      Tests  169 passed (169)
types ok
lint ok
Checking formatting...
All matched files use Prettier code style!
ok: 0 error(s), 0 warning(s)
fmt ok
ok: 0 of 1 change(s) break the spec/code rule
2f548cc Add Activity page, muting of discussions and relative times
````
</details>

Activity, muting and the new time format are built in `apps/react-vite` and its mocked API, described in the spec graph, and committed as one commit (`2f548cc`).

**What you get**
- **Activity page:** "Activity" is in the navigation for everyone, at `/app/activity`, newest first, 20 per page, backed by `GET /activity`.
- **Muting:** there is "Mute" / "Unmute" on each discussion's page, per person. A muted discussion drops out of your activity, including older entries, and stays in the discussion list. Nothing else in the app currently points out what is new, and a new graph rule covers anything added later.
- **Times:** they now read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`.

**Decided for you (please overrule if wrong)**
- **Pinning:** pin and unpin also appear in the activity, as two types beyond your six, because you asked for it to be complete.
- **No entry:** refused requests, saves that change nothing and anything done to a draft record nothing. Publishing a draft shows as "started".
- **Closed discussions:** they can still be muted. I added that exception to the "nothing in a closed discussion changes" rule.
- **Titles and names:** old entries show the current title and name, and "Former member" for people who were removed.
- **Yesterday:** it means the previous calendar day in the browser's time zone, not the last 24 hours. A page left open past midnight keeps saying "Today" until it redraws.

**Checks**
- **Tests:** all 169 unit and integration tests pass, and type check, lint and Prettier are clean.
- **End-to-end:** all 3 tests pass. I pointed them at the preinstalled Chromium with a temporary config, since the project's Playwright expects a different build.
- **Spec graph:** `ursus check --strict`, `fmt --check` and `sync` are clean.
- **Do the tests catch breakage:** I broke 20 things on purpose and tests caught 19. The other was a team filter that a second check already enforces, so behavior didn't change.

**Two existing problems I noticed and left alone**
- **Pagination:** "Next" jumps to the last page, not the following one. This affects the activity page too.
- **Comment deletion:** the mocked API lets an admin of another team delete a comment. That is worth fixing before a real backend copies it.

Both are in the work log, along with two tooling snags.
