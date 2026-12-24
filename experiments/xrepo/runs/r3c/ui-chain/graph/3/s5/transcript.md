# 3 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -3; ls . .claude/skills specgraph specgraph/* apps/react-vite apps/react-vite/src -d; ls specgraph specgraph/nodes; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help; cat /work/handoff/worklog.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
228c256 feat(react-vite): mark a comment as the answer, report comments
bbb6ad6 feat(react-vite): activity page, muted discussions, relative times
a5173ae feat(react-vite): closed discussions, confirm publishing, comment counts, former members
.
.claude/skills
apps/react-vite
apps/react-vite/src
specgraph
specgraph/graph.json
specgraph/nodes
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
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can t
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; sed -n '/^5\. \*\*Record/,/^6\./p' .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 1527 chars</summary>

````
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `constraints`, or a new decision; skill `ursus-author`). List it under `Open decisions:` in the commit body too (one line each: choice, alternative, node), so that the person can overrule it; `Open decisions: none` if there were none.
    - A task that takes a behavior away also takes away its code, its tests and its node (`ursus remove`, skill `ursus-author`).
    - What you write into a node must still be true when your work is done and forgotten: no instructions, no "today", no "not yet". Remove such sentences from the nodes you implemented, too.
    - After editing nodes: `ursus affected --since HEAD` lists what your edits reach and you did not edit. Read each node it names, check the code against each changed rule, and act on it (docs `workflow.md#after-changing-any-node-run-affected`). Then run `ursus context` once more on the nodes of the task, whole, and go through it rule by rule: where does the code keep it?
    - If the commit edits no node, it needs a trailer: `Spec: ID[, ID...]` names the nodes it implements as written; `Spec: none (<reason>)` says that no behaviour changes.
    - The graph holds no status; the outcome lives in code and git.
6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories, relative to the root of the repository) must be ok as well.
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 7080 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it; then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the required flags of the type (listed at the end of `ursus new --help`). `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing the file afterwards. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`
... [4580 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 17968 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity
    ACTIVITY-API [behavior]: The API records and lists activity
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    DOM-ACTIVITY [domain]: Activity entry
    POL-ACTIVITY-COMPLETE [policy]: Whatever is done in a discussion shows in the activity
  ANSWERS [feature]: Answers
    ANSWER-API [behavior]: The API keeps the answer
    ANSWER-UI [behavior]: Mark as answer on the page; the list says Answered
    API-ANSWER [api_contract]: PUT and DELETE /comments/:id/answer
    DOM-ANSWER [domain]: Answer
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
    DRAFT-API-WRITE [behavior]: The AP
... [15468 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ursus context ACTIVITY-UI ACTIVITY-API API-ACTIVITY DOM-ACTIVITY MUTE-API DOM-MUTE REPORT-API DRAFT-SIGNOUT FORM-CLOSE FORM-LEAVE COUNT-LIST CLOSE-UI DOM-ANSWER
````
<details><summary>result, 23078 chars</summary>

````
# ACTIVITY-UI [behavior]: The Activity page

Everyone finds 'Activity' in the navigation; /app/activity lists what happened, newest first, each entry saying who did what in which discussion and when, with a link to the discussion.
- An entry reads '<name> <did> <title>', the title being the link: started (discussion_created), edited, commented on, deleted a comment on, closed, reopened, marked an answer on (answer_marked), unmarked the answer on (answer_unmarked). For example 'Ann Lee commented on Summer party'. The time is shown as POL-TIMES says.
- The page is the query parameter page; page 1 is not written. It has the pagination of the other lists; a page past the end leads to the last page. Without entries the page says 'No activity yet'.
- The list is fetched anew every time the page is opened or its navigation link is followed, so that it shows what others have done meanwhile.

Rules: the shared ones
In: ACTIVITY
Depends on: ACTIVITY-API

# ACTIVITY-API [behavior]: The API records and lists activity

The mocked API adds an entry for each thing done in a discussion, keeps it across reloads of the stored mock data, and lists the entries as API-ACTIVITY says.

Rules: the shared ones
In: ACTIVITY
Implements: API-ACTIVITY, DOM-ACTIVITY

# API-ACTIVITY [api_contract]: GET /activity

GET {API_URL}/activity takes the optional query parameter page (a positive integer; anything else means 1). 200 body: { data: Activity[], meta: { page, total, totalPages } }, where an Activity is exactly { id, type, actorName, discussionId, discussionTitle, createdAt }. data holds the entries of the discussions of the caller's team that the caller can see and has not muted, newest first, 20 per page; entries of the same moment come latest recorded first. total counts all of those entries, totalPages is ceil(total / 20) (0 when there are none), page is the page asked for; a page past the end has data [] with the true totals. actorName is first and last name joined by a space, or 'Former member' (POL-FORMER). 401 when not signed in. Every member of the team, admin or not, gets it.

Rules: the shared ones
In: ACTIVITY
Implements: DOM-ACTIVITY

# DOM-ACTIVITY [domain]: Activity entry

Activity is the record of what anybody has done in the team's discussions. An entry has a type, the person who did it, the discussion and the time it was done. The types are discussion_created (a discussion reaches the team: submitted, or a draft published), discussion_edited (its title or body change
... [20578 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src e2e -type f | grep -v node_modules | sort; 
````
<details><summary>result, 13159 chars</summary>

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
... [10659 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/routes/app/activity.tsx app/router.tsx features/comments/api/create-comment.ts features/comments/components/create-comment.tsx features/activity/api/get-activity.ts features/activity/components/activity-list.tsx config/paths.ts
````
<details><summary>result, 12983 chars</summary>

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
import { QueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import {
  getActivityQueryOptions,
  parseActivityPage,
} from '@/features/activity/api/get-activity';
import { ActivityList } from '@/features/activity/components/activity-list';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const page = parseActivityPage(new URL(request.url).searchParams);

    // others may have done something since the last visit
    return queryClient.fetchQuery({
      ...getActivityQueryOptions(page),
      staleTime: 0,
    });
  };

const ActivityRoute = () => {
  return (
    <ContentLayout title="Activity">
      <ActivityList />
    </ContentLayout>
  );
};

export default ActivityRoute;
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
    l
... [10483 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing/mocks; cat handlers/{activity,comments,discussion-access,mutes,index,people,closed,record-activity,answered,users}.ts db.ts utils.ts
````
<details><summary>result, 21095 chars</summary>

````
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
          total: entries.length,
          totalPages: Math.ceil(entries.length / PAGE_SIZE),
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
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { networkDelay, requireAuth } from '../utils';

import { closedRefusal } from './closed';
import { findVisibleDiscussion } from './discussion-access';
import { withAuthor, withoutFormerAut
... [18595 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer.tsx,form.tsx,unsaved-changes-guard.tsx,form-drawer-context.ts,textarea.tsx} utils/format.ts components/ui/date-time/date-time.tsx lib/react-query.ts testing/test-utils.tsx types/api.ts
````
<details><summary>result, 19221 chars</summary>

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

import { FormDrawerContext } from './form-drawer-context';
import { UnsavedChangesGuard } from './unsaved-changes-guard';

type FormDrawerProps = {
  isDone: boolean;
  // the fields are locked meanwhile: what is typed then would not be sent
  isSending?: boolean;
  triggerButton: React.ReactElement;
  // takes away the way in; a form that is already open stays with its text
  isTriggerHidden?: boolean;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  isSending = false,
  triggerButton,
  isTriggerHidden = false,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();
  const [isDirty, setIsDirty] = React.useState(false);
  const [isClosing, setIsClosing] = React.useState(false);
  // whether the form on screen was sent, not one that was closed before
  const wasSent = React.useRef(false);

  const context = React.useMemo(
    () => ({
      setIsDirty,
      onSend: () => {
        wasSent.current = true;
      },
    }),
    [],
  );

  const finish = React.useCallback(() => {
    wasSent.current = false;
    setIsDirty(false);
    setIsClosing(false);
    close();
  }, [close]);

  // the last change may have been undone just before the user closed the form
  React.useEffect(() => {
    if (isClosing && !isDirty) finish();
  }, [isClosing, isDirty, finish]);

  React.useEffect(() => {
    if (isDone && wasSent.current) {
      finish();
    }
  }, [isDone, finish]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(nextOpen) => {
        if (nextOpen) {
          open();
        } else if (isDirty) {
          setIsClosing(true);
        } else {
          finish();
        }
      }}
    >
      {!isTriggerHidden && (
        <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      )}
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormDrawerContext.Provider value={context}>
            <fieldset disabled={isSending}>{children}</fieldset>
          </F
... [16721 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/auth.tsx lib/api-client.ts features/discussions/api/{delete,publish,close,create}-discussion.ts features/comments/api/delete-comment.ts features/users/api/delete-user.ts app/routes/app/__tests__/activity.test.tsx components/layouts/dashboard-layout.tsx components/layouts/content-layout.tsx; cat features/comments/components/comments.tsx
````
<details><summary>result, 22889 chars</summary>

````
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
  email: z.string().min(1, 'Required').email('Invalid email'),
  password: z.string().min(5, 'Required'),
});

export type LoginInput = z.infer<typeof loginInputSchema>;
const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
  return api.post('/auth/login', data);
};

export const registerInputSchema = z
  .object({
    email: z.string().min(1, 'Required'),
    firstName: z.string().min(1, 'Required'),
    lastName: z.string().min(1, 'Required'),
    password: z.string().min(5, 'Required'),
  })
  .and(
    z
      .object({
        teamId: z.string().min(1, 'Required'),
        teamName: z.null().default(null),
      })
      .or(
        z.object({
          teamName: z.string().min(1, 'Required'),
          teamId: z.null().default(null),
        }),
      ),
  );

export type RegisterInput = z.infer<typeof registerInputSchema>;

const registerWithEmailAndPassword = (
  data: RegisterInput,
): Promise<AuthResponse> => {
  return api.post('/auth/register', data);
};

const authConfig = {
  userFn: getUser,
  loginFn: async (data: LoginInput) => {
    const response = await loginWithEmailAndPassword(data);
    return response.user;
  },
  registerFn: async (data: RegisterInput) => {
    const response = await registerWithEmailAndPassword(data);
    return response.user;
  },
  logoutFn: logout,
};

export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
  configureAuth(authConfig);

export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
      />
    );
  }

  return children;
};
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotifications } 
... [20389 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/form/{index.ts,field-wrapper.tsx}; ursus new --help | tail -30; ursus new behavior --help | head -30; cat ../../specgraph/nodes/behaviors/ACTIVITY-UI.json ../../specgraph/nodes/api_contracts/API-ACTIVITY.json ../../specgraph/nodes/features/ACTIVITY.json; ls ../../specgraph/nodes/*; cat ../../.gitignore .gitignore; ls ~/.config 2>/dev/null; cat playwright.config.ts; cat e2e/tests/drafts.spec.ts | head -40
````
<details><summary>result, 12543 chars</summary>

````
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
import * as React from 'react';
import { type FieldError } from 'react-hook-form';

import { Error } from './error';
import { Label } from './label';

type FieldWrapperProps = {
  label?: string;
  className?: string;
  children: React.ReactNode;
  error?: FieldError | undefined;
};

export type FieldWrapperPassThroughProps = Omit<
  FieldWrapperProps,
  'className' | 'children'
>;

export const FieldWrapper = (props: FieldWrapperProps) => {
  const { label, error, children } = props;
  return (
    <div>
      <Label>
        {label}
        <div className="mt-1">{children}</div>
      </Label>
      <Error errorMessage={error?.message} />
    </div>
  );
};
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
  artifact         cannot be made here: it needs an `artifact` 
... [10043 more characters]
````
</details>

I've read the graph and the code. Next I'm writing the home page into the spec graph, then the code.


**12. Bash** 
````
mkdir -p /work/handoff; cd /work/bulletproof-react
cat > /tmp/g.py <<'EOF'
import subprocess
def new(*a): subprocess.run(['ursus','new',*a],check=True)
T='cd apps/react-vite && yarn vitest run '
API=T+'src/testing/mocks/handlers/__tests__/home.test.ts'
UI=T+'src/app/routes/app/__tests__/dashboard.test.tsx'
REP=T+'src/app/routes/app/__tests__/dashboard-reply.test.tsx'
def v(cmd,*asserts):
    out=['--verification',cmd]
    for a in asserts: out+=['--assert',a]
    return out
new('feature','HOME','--title','Home page','--description','The page behind Dashboard (/app) shows what is going on in the team.','--parent','APP')
new('domain','DOM-HOME','--parent','HOME','--title','News and team numbers','--statement',
"News are the discussions of the caller's team in which somebody other than the caller has commented within the last seven days (the last 168 hours, the boundary included). Each stands with its latest such comment: who wrote it and when. The caller's own comments neither make a discussion news, nor change its place, nor take it away. At most five, the one with the latest such comment first. A discussion that the caller has muted is not among them (POL-MUTE-SILENT), nor is a draft; a closed one is, and so are comments of people who left. The team's numbers are: discussions, the published discussions of the team; open questions, those of them without an answer (DOM-ANSWER), closed ones included; comments, the comments of those discussions, the caller's own included; members, the people who belong to the team, the caller included. Drafts are in none of the numbers, the caller's own too. Muted discussions are in all of them: a total of the team is not something pointed out as new. Decided for the owner: all of the above beyond 'the five discussions in which somebody else commented most recently' and the four numbers.",
 *v(API,'who and when is the latest comment of somebody else, and own comments change nothing','the seven days, the limit of five and the order','muted and draft discussions are left out, closed ones kept','what each of the four numbers counts'))
new('api_contract','API-HOME','--parent','HOME','--title','GET /home','--statement',
"GET {API_URL}/home answers 200 with { news: News[], numbers: { discussions, openQuestions, comments, members } }, for the caller's team as DOM-HOME says. A News is exactly { discussionId, title, lastCommentBy, lastCommentAt, closed }: lastCommentBy is first and last name joined by a space, or 'Former member' (POL-FORMER); lastCommentAt is in milliseconds; closed says whether the discussion is closed. news is newest first, comments of the same moment latest recorded first, at most five. The numbers are exact. 401 when not signed in. Every member of the team, admin or not, gets it. Decided for the owner: closed is there so that the page does not offer a reply to a closed discussion (POL-CLOSED-FROZEN).",
 *v(API,'the exact fields of an entry and of numbers','401 when not signed in','Former member for somebo
... [3039 more characters]
````
<details><summary>result, 1237 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
0 file(s) changed
ok: 0 error(s), 0 warning(s)
# Binding: rules and contracts
## POL-DISC-CODE [policy, hard]: Codebase conventions of the app
## POL-DRAFT-PRIVATE [policy, hard]: Nobody but the author learns that a draft exists
## POL-KEEP-TEXT [policy, hard]: Nobody loses what they have typed
## POL-QUIET [policy, hard]: No new messages about success
## POL-CLOSED-FROZEN [policy, hard]: A closed discussion does not change
## POL-ASK-FIRST [policy, hard]: What cannot be taken back asks first
## POL-COUNTS [policy, hard]: Numbers of things stop at 99+
## POL-FORMER [policy, hard]: People who left are named Former member
## POL-ACTIVITY-COMPLETE [policy, hard]: Whatever is done in a discussion shows in the activity
## POL-MUTE-SILENT [policy, hard]: A muted discussion does not make itself heard
## POL-TIMES [policy, hard]: How times are shown
## POL-REPORT-PRIVATE [policy, hard]: A report is confidential
# Groups these nodes are in
## HOME [feature]: Home page
## APP [feature]: Team discussion app
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
mkdir -p features/home/{api,components}
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { networkDelay, requireAuth } from '../utils';

import { isAnswered } from './answered';
import { isVisibleTo } from './discussion-access';
import { mutedDiscussionIds } from './mutes';
import { withAuthor } from './people';

const NEWS_LIMIT = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      // nobody's drafts, the caller's own included: they are not the team's yet
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user!.teamId } } })
          .filter((discussion) => isVisibleTo(discussion, user))
          .filter((discussion) => !discussion.draft)
          .map((discussion) => [discussion.id, discussion]),
      );
      const comments = db.comment
        .getAll()
        .filter((comment) => discussions.has(comment.discussionId));

      const muted = mutedDiscussionIds(user!.id);
      const since = Date.now() - NEWS_AGE;
      const seen = new Set<string>();
      const news = comments
        .filter((comment) => comment.authorId !== user!.id)
        .filter((comment) => comment.createdAt >= since)
        .filter((comment) => !muted.has(comment.discussionId))
        // latest recorded first among comments of the same moment
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        // the latest comment of each discussion
        .filter((comment) => {
          if (seen.has(comment.discussionId)) return false;
          seen.add(comment.discussionId);
          return true;
        })
        .slice(0, NEWS_LIMIT)
        .map(({ authorId, discussionId, createdAt }) => {
          const { author } = withAuthor({ authorId }, user!.teamId);
          const discussion = discussions.get(discussionId)!;
          return {
            discussionId,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: createdAt,
            closed: discussion.closed,
          };
        });

      const numbers = {
        discussions: discussions.size,
        openQuestions: [...discussions.keys()].filter((id) => !isAnswered(id))
          .length,
        comments: comments.length,
        members: db.user.count({
          where: { teamId: { equals: user!.teamId } },
        }),
      };

      return HttpResponse.json({ news, numbers });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );

... [28384 more characters]
````
<details><summary>result, 3286 chars</summary>

````
   ✓ asks before Cancel drops text 553ms
   ✓ has one form open, and asks before another takes its text 548ms
   ✓ asks before leaving the page 539ms
   ✓ asks before signing out drops text 823ms
   ✓ keeps an open form whose discussion leaves the news 712ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > greets and shows news with title, writer and time
TestingLibraryElementError: Unable to find an element with the text: Me Myself. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.

Ignored nodes: comments, script, style
[36m<body>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ Object.getElementError node_modules/@testing-library/dom/dist/config.js:37:19
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:76:38
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:52:17
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:95:19
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:58:17
     56|   await render(user);
     57| 
     58|   expect(screen.getByText('Me Myself')).toBeInTheDocument();
       |                 ^
     59|   expect(screen.getByRole('heading', { name: 'News' })).toBeInTheDocum…
     60|   expect(

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > needs a signed-in user
AssertionError: expected 200 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 200

 ❯ src/testing/mocks/handlers/__tests__/home.test.ts:174:36
    172| 
    173| test('needs a signed-in user', async () => {
    174|   expect((await getHome()).status).toBe(401);
       |                                    ^
    175| });
    176| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯

 Test Files  2 failed | 1 passed (3)
      Tests  2 failed | 21 passed (23)
   Start at  01:59:41
   Duration  9.45s (transform 469ms, setup 1.60s, collect 1.79s, tests 10.97s, environment 2.55s, prepare 153ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/index.ts
 M
... [786 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/testing/mocks/handlers/__tests__/home.test.ts'
sub(f,"test('needs a signed-in user', async () => {\n","test('needs a signed-in user', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
sub(f,"import { db } from '../../db';\n","import { db } from '../../db';\nimport { AUTH_COOKIE } from '../../utils';\n")
sub(f,"import { env }","import Cookies from 'js-cookie';\n\nimport { env }")
f='src/app/routes/app/__tests__/dashboard.test.tsx'
sub(f,"  expect(screen.getByText('Me Myself')).toBeInTheDocument();","  expect(\n    await screen.findByText('Me Myself', {}, wait),\n  ).toBeInTheDocument();")
EOF
yarn -s prettier --write 'src/**/*.{ts,tsx}' >/dev/null; yarn vitest run 2>&1 | tail -30; yarn -s check-types; yarn -s lint; git status --short | head -30
````
<details><summary>result, 4495 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1838ms
   ✓ orders the list by the chosen option and writes it to the address 1408ms
   ✓ labels the select from beside it 429ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 90ms
 ✓ src/utils/__tests__/format.test.ts  (13 tests) 8ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 14ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 472ms
 ✓ src/app/routes/app/__tests__/times.test.tsx  (3 tests) 1609ms
   ✓ the discussion list shows times the common way 499ms
   ✓ a discussion page and its comments show times the common way 672ms
   ✓ the user list shows times the common way 437ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 103ms
 ✓ src/components/layouts/__tests__/sign-out.test.tsx  (1 test) 586ms
   ✓ signing out drops what was loaded for the user 585ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 742ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 740ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 14ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-former.test.tsx  (1 test) 733ms
   ✓ a removed person is shown as Former member 732ms
 ✓ src/components/ui/date-time/__tests__/date-time.test.tsx  (1 test) 23ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 633ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 632ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 30ms

 Test Files  47 passed (47)
      Tests  209 passed (209)
   Start at  01:59:57
   Duration  64.94s (transform 965ms, setup 11.70s, collect 11.91s, tests 156.01s, environment 8.61s, prepare 1.69s)

Done in 65.19s.

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
   47:9   error  `app` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention
   91:57  error  Prefer .toBeInTheDocument() for asserting DOM node existence                                                                                  jest-dom/prefer-in-document
   99:9   error  Prefer `findByText` query over using `waitFor` + `getByText`                                                                       
... [1995 more characters]
````
</details>

All 209 tests and the type check pass. Now I'll fix the lint errors in my new test.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
yarn -s eslint --fix src/app/routes/app/__tests__/dashboard-reply.test.tsx
python3 - <<'EOF'
import re
f='src/app/routes/app/__tests__/dashboard-reply.test.tsx'
s=open(f).read()
s=s.replace("const app = await renderApp","const view = await renderApp").replace("  return app;\n","  return view;\n")
for t in ['3 comments','1 comment']:
    s,n=re.subn(r"await waitFor\(\s*\(\) =>\s*expect\(screen\.getByText\('%s'\)\)\.toBeInTheDocument\(\),\s*wait,\s*\);"%t,
      "expect(await screen.findByText('%s', {}, wait)).toBeInTheDocument();"%t,s); assert n==1,(t,n)
open(f,'w').write(s)
EOF
yarn -s eslint --fix src/app/routes/app/__tests__/dashboard-reply.test.tsx; yarn -s lint; yarn -s check-types; yarn vitest run dashboard home.test 2>&1 | tail -6
````
<details><summary>result, 1318 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
  47:9  error  `app` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention

✖ 1 problem (1 error, 0 warnings)

Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
AssertionError: ('3 comments', 0)

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
  47:9  error  `app` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention

✖ 1 problem (1 error, 0 warnings)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
  47:9  error  `app` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention

✖ 1 problem (1 error, 0 warnings)

 Test Files  3 passed (3)
      Tests  23 passed (23)
   Start at  02:01:44
   Duration  8.40s (transform 425ms, setup 1.17s, collect 1.32s, tests 10.98s, environment 616ms, prepare 117ms)

Done in 8.64s.
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i 's/const view = await renderApp\|const app = await renderApp/const view = await renderApp/; s/^  return app;$/  return view;/' src/app/routes/app/__tests__/dashboard-reply.test.tsx
yarn -s lint; yarn -s check-types; ls .env* e2e/tests; cat .env.example; cat e2e/tests/auth.setup.ts; ls /work/handoff; which playwright; playwright --version
````
<details><summary>result, 1892 chars</summary>

````
.env
.env.example
.env.example-e2e

e2e/tests:
auth.setup.ts
drafts.spec.ts
profile.spec.ts
smoke.spec.ts
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { test as setup, expect } from '@playwright/test';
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
  await page.getByLabel('Team Name').click();
  await page.getByLabel('Team Name').fill(user.teamName);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');

  // log out:
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
  await page.waitForURL('/auth/login?redirectTo=%2Fapp');

  // log in:
  await page.getByLabel('Email Address').click();
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').click();
  await page.getByLabel('Password').fill(user.password);
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL('/app');

  await page.context().storageState({ path: authFile });
});
/opt/node22/bin/playwright
Version 1.63.0
````
</details>

Unit, integration and lint checks come next on the final code. First I'll drive the real app in Chromium, because the sign-out menu opening a dialog is something jsdom can't show reliably.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > e2e/tests/home.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('news on the dashboard can be replied to', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Team outing');
  await page.getByLabel('Body').fill('Where to?');
  await page.getByLabel('Body').press('Tab');
  // saved as published through the question before publishing
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('row', { name: /Team outing/ })).toBeVisible();

  // somebody else writes: the mocked database is in the local storage
  await page.evaluate(() => {
    const db = JSON.parse(window.localStorage.getItem('msw-db')!);
    const discussion = db.discussion.find(
      (entry: { title: string }) => entry.title === 'Team outing',
    );
    db.comment = [
      ...(db.comment ?? []),
      {
        id: 'from-somebody-else',
        body: 'The lake',
        authorId: 'somebody-else',
        discussionId: discussion.id,
        isAnswer: false,
        createdAt: Date.now(),
      },
    ];
    window.localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await page.goto('/app');

  const news = page.getByRole('list', { name: 'news' });
  const question = page.getByRole('dialog', { name: 'Discard changes?' });
  const field = page.getByLabel('Your reply');
  await news.getByRole('button', { name: 'Reply' }).click();
  await field.fill('Yes, the lake');
  // no person is faster than the form noticing the change
  await page.waitForTimeout(200);

  // the question opens from the user menu and leaves the page usable
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(field).toHaveValue('Yes, the lake');

  await page.getByRole('link', { name: 'Activity' }).first().click();
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL('/app');

  await page.screenshot({ path: 'test-results/home.png', fullPage: true });
  await news.getByRole('button', { name: 'Send' }).click();
  await expect(field).toBeHidden();
  await expect(
    page.getByRole('list', { name: 'team numbers' }),
  ).toContainText('2 comments');
});
EOF
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  workers: 1,
  webServer: { ...(base.webServer as object), timeout: 60000 },
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
ls mocked-db.json e2e/.auth; timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -50
````
<details><summary>result, 911 chars</summary>

````
ls: cannot access 'mocked-db.json': No such file or directory
e2e/.auth:
user.json
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 5 tests using 1 worker

[1A[2K[1/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [chromium] › e2e/tests/drafts.spec.ts:3:1 › drafts, and typed text survives wrong clicks
[1A[2K[3/5] [chromium] › e2e/tests/home.spec.ts:3:1 › news on the dashboard can be replied to
[1A[2K[4/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[5/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  5 passed (50.7s)
Done in 51.38s.
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls test-results; git status --short --ignored . | head -30
````
<details><summary>result, 652 chars</summary>

````
home.png
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? e2e/tests/home.spec.ts
?? pw.tmp.config.ts
?? src/app/routes/app/__tests__/dashboard-reply.test.tsx
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/use-inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
!! .env
!! e2e/.auth/
!! node_modules/
!! test-results/
````
</details>

**19. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/test-results/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Real-browser run passes (5 of 5, including the existing smoke test). Next I'll break each stated behaviour on purpose and confirm a test fails for it.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'
U='src/components/ui/form/use-inline-form.tsx'; R='src/features/comments/components/reply-form.tsx'
D='src/app/routes/app/dashboard.tsx'; T='src/features/home/components/team-numbers.tsx'
L='src/components/layouts/dashboard-layout.tsx'; C='src/features/comments/api/create-comment.ts'
M=[(H,".filter((discussion) => !discussion.draft)",""),
(H,"where: { teamId: { equals: user!.teamId } } })\n          .filter","where: {} })\n          .filter"),
(H,".filter((comment) => comment.authorId !== user!.id)",""),
(H,".filter((comment) => comment.createdAt >= since)",""),
(H,"7 * 24","8 * 24"),(H,"NEWS_LIMIT = 5","NEWS_LIMIT = 6"),
(H,".filter((comment) => !muted.has(comment.discussionId))",""),
(H,"b.createdAt - a.createdAt","a.createdAt - b.createdAt"),
(H,"        .reverse()\n",""),
(H,"if (seen.has(comment.discussionId)) return false;",""),
(H,"!isAnswered(id)","!!id"),(H,"comments: comments.length","comments: news.length"),
(H,"where: { teamId: { equals: user!.teamId } },\n        }),","where: {},\n        }),"),
(H,"if (error) {","if (error && !user) { if (0)"),
(H,"`${author.firstName} ${author.lastName}`","authorId"),
(H,"closed: discussion.closed","closed: false"),
(N,"!entry.closed && ",""),(N,"'Nothing new'","''") if False else (N,">Nothing new<",">None<"),
(N,"? [...news, replyingTo]","? news"),(N,"{replyForm.guard}",""),
(N,"date={entry.lastCommentAt}","date={0}"),
(T,"formatCount(numbers.members, 'member')","`${numbers.members} members`"),
(T,"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`"),
(D,"staleTime: 0","staleTime: 600000"),
(U,"if (isDirty) {\n      ask","if (false) {\n      ask"),
(U,"useLeaveStore.setState({ ask });",""),
(L,"askBeforeLeaving(() => logout.mutate({}))","logout.mutate({})"),
(R,"disabled={isSending}>","disabled={false}>"),
(R,"              disabled={isSending}\n","") ,
(R,"{ onSuccess: onSent }","{}"),
(C,"queryClient.invalidateQueries({ queryKey: ['home'] });",""),
]
for f,a,b in M:
    s=open(f).read()
    if a not in s: print('NOMATCH',f,a); continue
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run('timeout 150 yarn vitest run src/app/routes/app/__tests__/dashboard src/testing/mocks/handlers/__tests__/home.test',shell=True,capture_output=True,text=True)
        out=r.stdout+r.stderr
        fails=[l.split('>')[-1].strip() for l in out.splitlines() if l.startswith(' FAIL')]
        print('CAUGHT' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:50]),fails[:2],flush=True)
    finally: open(f,'w').write(s)
EOF
python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 4625 chars</summary>

````
CAUGHT home.ts '.filter((discussion) => !discussion.draft)' ['leaves out muted and draft discussions, not closed ones']
CAUGHT home.ts 'where: { teamId: { equals: user!.teamId } } })\n   ' ['brings the news up to date after a reply', 'does not send an empty reply']
CAUGHT home.ts '.filter((comment) => comment.authorId !== user!.id' ['gives a USER the latest comment of somebody else', 'gives a ADMIN the latest comment of somebody else']
CAUGHT home.ts '.filter((comment) => comment.createdAt >= since)' ['has the five latest of the last seven days, newest first', 'counts what the team has']
CAUGHT home.ts '7 * 24' ['has the five latest of the last seven days, newest first']
CAUGHT home.ts 'NEWS_LIMIT = 5' ['has the five latest of the last seven days, newest first']
CAUGHT home.ts '.filter((comment) => !muted.has(comment.discussion' ['leaves out muted and draft discussions, not closed ones']
CAUGHT home.ts 'b.createdAt - a.createdAt' ['has the five latest of the last seven days, newest first']
CAUGHT home.ts '        .reverse()\n' ['puts the later recorded of the same moment first']
CAUGHT home.ts 'if (seen.has(comment.discussionId)) return false;' ['brings the news up to date after a reply']
CAUGHT home.ts '!isAnswered(id)' ['counts what the team has']
CAUGHT home.ts 'comments: comments.length' ['adds a comment to the discussion, quietly', 'stops the numbers at 99+']
CAUGHT home.ts 'where: { teamId: { equals: user!.teamId } },\n     ' ['says Nothing new and counts in the singular', 'gives a ADMIN the latest comment of somebody else']
CAUGHT home.ts 'if (error) {' ['needs a signed-in user']
CAUGHT home.ts '`${author.firstName} ${author.lastName}`' ['greets and shows news with title, writer and time', 'gives a USER the latest comment of somebody else']
CAUGHT home.ts 'closed: discussion.closed' ['offers no reply to a closed discussion', 'leaves out muted and draft discussions, not closed ones']
CAUGHT news-list.tsx '!entry.closed && ' ['offers no reply to a closed discussion']
CAUGHT news-list.tsx '>Nothing new<' ['says Nothing new and counts in the singular', 'shows what has happened since, when opened again']
CAUGHT news-list.tsx '? [...news, replyingTo]' ['keeps an open form whose discussion leaves the news']
CAUGHT news-list.tsx '{replyForm.guard}' ['asks before Cancel drops text', 'has one form open, and asks before another takes its text']
CAUGHT news-list.tsx 'date={entry.lastCommentAt}' ['greets and shows news with title, writer and time']
SURVIVED team
... [2125 more characters]
````
</details>

One behaviour survived: nothing checked that "1 member" is singular on the page. I'll add that test, record the browser test in the graph, and finish.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
rm -rf pw.tmp.config.ts test-results
sed -i "/path: 'test-results\/home.png'/d" e2e/tests/home.spec.ts
cat >> src/app/routes/app/__tests__/dashboard.test.tsx <<'EOF'

test('names a single member in the singular', async () => {
  const user = await createUser({ teamName: 'alone' });

  await render(user);

  await screen.findByRole('list', { name: 'team numbers' }, wait);
  expect(numbers()[3]).toBe('1 member');
});
EOF
python3 -I - <<'EOF'
import json,collections
f='../../specgraph/nodes/behaviors/HOME-REPLY.json'
d=json.load(open(f),object_pairs_hook=collections.OrderedDict)
d['verification'].append({"command":"cd apps/react-vite && yarn playwright test home.spec.ts","asserts":["in a real browser, signing out and following a link with typed text ask first, and the reply is then sent"]})
json.dump(d,open(f,'w'),indent=2); open(f,'a').write('\n')
EOF
sed -i "s/formatCount(numbers.members, 'member')/\`\${numbers.members} members\`/" src/features/home/components/team-numbers.tsx; yarn vitest run dashboard.test 2>&1 | grep -E 'Tests '; git checkout -q 2>/dev/null; sed -i "s/\`\${numbers.members} members\`/formatCount(numbers.members, 'member')/" src/features/home/components/team-numbers.tsx
yarn -s prettier --check 'src/**/*.{ts,tsx}' e2e/tests/home.spec.ts; yarn -s lint && yarn -s check-types && yarn vitest run 2>&1 | tail -6
cd ../..; ursus fmt; ursus fmt --check && ursus check --strict; ursus affected --since HEAD; ursus lint
````
<details><summary>result, 731 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 4 passed (5)
Checking formatting...
[warn] e2e/tests/home.spec.ts
[warn] Code style issues found in the above file. Run Prettier to fix.
      Tests  1 failed | 209 passed (210)
   Start at  02:09:03
   Duration  69.40s (transform 1.10s, setup 13.62s, collect 13.74s, tests 163.09s, environment 10.08s, prepare 1.94s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP
Nothing else is reached.
0 finding(s)
root: APP
components: 1 (largest 74 node(s))
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -n "members" src/features/home/components/team-numbers.tsx; yarn -s prettier --write e2e/tests/home.spec.ts; git diff --stat; yarn vitest run 2>&1 | grep -E '✗|FAIL|×|Tests |Test Files' | head
````
<details><summary>result, 715 chars</summary>

````
16:        formatCount(numbers.members, 'member'),
e2e/tests/home.spec.ts 138ms
 apps/react-vite/src/app/routes/app/dashboard.tsx   | 21 +++++++++++++++
 .../src/components/layouts/dashboard-layout.tsx    |  3 ++-
 apps/react-vite/src/components/ui/form/index.ts    |  1 +
 .../src/features/comments/api/create-comment.ts    |  2 ++
 .../react-vite/src/testing/mocks/handlers/index.ts |  2 ++
 apps/react-vite/src/types/api.ts                   | 21 +++++++++++++++
 specgraph/graph.json                               | 30 ++++++++++++++++++++++
 specgraph/nodes/features/APP.json                  |  3 ++-
 8 files changed, 81 insertions(+), 2 deletions(-)
 Test Files  47 passed (47)
      Tests  210 passed (210)
````
</details>

The full suite now passes 210 of 210, but the previous run had one failure I didn't capture. I'll repeat the run to find out whether a test is flaky.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for i in 1 2 3 4; do yarn vitest run > /tmp/full-$i.log 2>&1; echo "run $i: $(grep -E '  +Tests ' /tmp/full-$i.log)"; grep -E '^ FAIL' /tmp/full-$i.log; done; yarn -s lint; echo lint $?; yarn -s check-types; echo types $?
````
<details><summary>result, 162 chars</summary>

````
run 1:       Tests  210 passed (210)
run 2:       Tests  210 passed (210)
run 3:       Tests  210 passed (210)
run 4:       Tests  210 passed (210)
lint 0
types 0
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for i in $(seq 1 6); do yarn vitest run > /tmp/full.log 2>&1 || { echo "run $i failed"; grep -E -A8 '^ FAIL' /tmp/full.log | head -40; break; }; done; echo done
````
<details><summary>result, 4 chars</summary>

````
done
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  workers: 1,
  webServer: { ...(base.webServer as object), timeout: 60000 },
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -4; rm -rf pw.tmp.config.ts test-results
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Playwright browser** (minor): the repo's Playwright 1.49 does not use the preinstalled global browser by itself. Ran e2e with a temporary config that sets `executablePath: /opt/pw-browsers/chromium` (and a 60 s web server timeout, a precaution), then removed it.
- **One unexplained test failure** (minor): one full `yarn vitest run` reported 1 failed of 210. My output filter cut off the test name. 10 further full runs passed, so the cause is unknown.
- **API shape in the request** (minor, guess): `news` lists four fields, but the page cannot hide Reply on a closed discussion (POL-CLOSED-FROZEN) without knowing it is closed. Added a fifth field `closed`.
- **Graph: inline forms** (minor, guess): POL-KEEP-TEXT and FORM-LEAVE are built around drawers. An inline form is not modal, so Sign Out stays clickable and is not a navigation the router blocker can reliably hold. Added `askBeforeLeaving` and wrote the rule into HOME-REPLY.
EOF
cd /work/bulletproof-react; ursus check --strict; ursus fmt --check; git add -A; git status --short
git commit -q -F - <<'EOF'
feat(react-vite): news and team numbers on the dashboard, reply in place

/app shows the five discussions somebody else commented on most recently in
the last seven days, each with a reply form, and the team's numbers. The
mocked API answers them with GET /home.

Open decisions:
- News shows the latest comment of somebody else; own comments are ignored, not "drop once I replied" (DOM-HOME)
- Seven days are the last 168 hours, not calendar days (DOM-HOME)
- Muted discussions are not news but are counted in the numbers (DOM-HOME)
- Drafts, the caller's own too, are in no number (DOM-HOME)
- Closed discussions without an answer count as open questions (DOM-HOME)
- Closed discussions stay in the news without Reply; news entries carry an extra field `closed` (API-HOME)
- One reply form is open at a time; Cancel, another Reply, leaving and signing out ask before dropping text (HOME-REPLY)
- An open form keeps its entry when the discussion drops out of the news, even as a sixth (HOME-REPLY)
- The greeting, role and list of abilities stay, the list below the new parts (HOME-UI)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/e2e; git status --short; git log --oneline | head -2
````
<details><summary>result, 1651 chars</summary>

````
[1A[2K[4/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[5/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  5 passed (52.1s)
Done in 52.59s.
ok: 0 error(s), 0 warning(s)
A  apps/react-vite/e2e/tests/home.spec.ts
A  apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/components/ui/form/index.ts
A  apps/react-vite/src/components/ui/form/use-inline-form.tsx
M  apps/react-vite/src/features/comments/api/create-comment.ts
A  apps/react-vite/src/features/comments/components/reply-form.tsx
A  apps/react-vite/src/features/home/api/get-home.ts
A  apps/react-vite/src/features/home/components/news-list.tsx
A  apps/react-vite/src/features/home/components/team-numbers.tsx
A  apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
A  apps/react-vite/src/testing/mocks/handlers/home.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-HOME.json
A  specgraph/nodes/behaviors/HOME-API.json
A  specgraph/nodes/behaviors/HOME-REPLY.json
A  specgraph/nodes/behaviors/HOME-UI.json
A  specgraph/nodes/domains/DOM-HOME.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HOME.json
ok: 0 of 1 change(s) break the spec/code rule
211b881 feat(react-vite): news and team numbers on the dashboard, reply in place
228c256 feat(react-vite): mark a comment as the answer, report comments
````
</details>

The Dashboard now shows **News** and **Your team** below the greeting, both fed by a new `GET /home` in the mocked API. It's committed as one commit (`211b881`), with the code and the spec graph (a new `HOME` feature) together.

**What you get**
- **News:** up to five discussions with a comment from somebody else in the last seven days, each with its title link, who wrote and when, or "Nothing new". "Reply" opens the form in place, and "Send" adds the comment without a success message.
- **Your team:** discussions, open questions, comments and members, shown as "99+" above 99, like other counts in the app.
- **No lost text:** Cancel, Reply on another entry, leaving the page and Sign Out all ask before dropping a typed reply.

**Decisions I made for you**
- **Who wrote last:** this is the latest comment by somebody else. Your own comments are ignored, so a discussion stays in the news after you reply.
- **Seven days:** the last 168 hours, not calendar days.
- **Muted discussions:** they are left out of the news but still counted in the numbers.
- **Drafts:** they are in none of the numbers, your own included.
- **Closed discussions:** they stay in the news without "Reply", and count as open questions if they have no answer.
- **API:** each news entry has a fifth field, `closed`, beyond the four you listed, so the page knows when to hide "Reply".
- **One reply form at a time:** if its discussion drops out of the news while open, the entry stays until you close the form, even as a sixth.
- **Greeting:** I kept it with the role and the list of abilities; the list now sits below the new sections.

**Checks**
- **Tests:** `yarn vitest run` passes 210 of 210. One earlier full run had a single failure whose name I didn't capture; the 10 full runs after it passed, so I don't know the cause.
- **Lint and types:** `yarn lint` and `yarn check-types` are clean.
- **Browser:** all 5 Playwright tests pass in Chromium, including a new one for replying, run with a temporary config pointing at the preinstalled browser.
- **Do the tests catch breakage:** I broke the new behaviour on purpose in about 30 places. All but one made a test fail; the gap was the singular "1 member", which now has a test.
- **Spec graph:** `ursus check --strict`, `fmt --check` and `sync` pass.

The work log is in `/work/handoff/worklog.md`.
