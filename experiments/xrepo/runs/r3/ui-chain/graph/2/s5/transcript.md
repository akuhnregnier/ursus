# 2 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline | head -5; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs; ls /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 10382 chars</summary>

````
On branch main
nothing to commit, working tree clean
a46ab15 Add answers to discussions and reports of comments
f6e9cfd Add the Activity page, muting of discussions and Today/Yesterday times
55e8403 Close discussions, confirm publishing, count comments, name former members
ea31944 Add private discussion drafts and ask before discarding typed text
6b63fff Initial commit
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
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the n
... [7882 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ls nodes/*; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 18215 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "DISC",
      "path": "nodes/features/DISC.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DISC-CODE",
      "path": "nodes/policies/POL-DISC-CODE.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-DISC-LIST",
      "path": "nodes/domains/DOM-DISC-LIST.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-DISC-PIN",
      "path": "nodes/domains/DOM-DISC-PIN.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-LIST",
      "path": "nodes/api_contracts/API-DISC-LIST.json",
      "expectedType": "api_contract"
    },
    {
      "id": "API-DISC-PIN",
      "path": "nodes/api_contracts/API-DISC-PIN.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DEC-DISC-URL",
      "path": "nodes/decisions/DEC-DISC-URL.json",
      "expectedType": "decision"
    },
    {
      "id": "DISC-API-LIST",
      "path": "nodes/behaviors/DISC-API-LIST.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-PIN",
      "path": "nodes/behaviors/DISC-API-PIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-WRITE",
      "path": "nodes/behaviors/DISC-API-WRITE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SEARCH",
      "path": "nodes/behaviors/DISC-SEARCH.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-EMPTY",
      "path": "nodes/behaviors/DISC-EMPTY.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SORT",
      "path": "nodes/behaviors/DISC-SORT.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINKS",
      "path": "nodes/behaviors/DISC-LINKS.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINK-LOGIN",
      "path": "nodes/behaviors/DISC-LINK-LOGIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-UI",
      "path": "nodes/behaviors/DISC-PIN-UI.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-FRESH",
      "path": "nodes/behaviors/DISC-FRESH.json",
      "expectedType": "behavior"
    },
    {
      "id": "FORMS",
      "path": "nodes/features/FORMS.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-DISC-DRAFT",
      "path": "nodes/domains/DOM-DISC-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-DRAFT",
      "path": "nodes/api_contracts/API-DISC-DRAFT.json",
      "expectedType
... [15715 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src index.html package.json vite.config.ts | grep -v stories; ls e2e e2e/*
````
<details><summary>result, 7915 chars</summary>

````
index.html
package.json
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion-comment-actions.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-answered.test.tsx
src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-former-member.test.tsx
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
src/app/routes/app/reports.tsx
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
src/com
... [5415 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/* policies/* ; do echo "== $f"; cat $f; done; for f in domains/DOM-ACT.json api_contracts/API-ACT.json behaviors/ACT-API.json behaviors/ACT-PAGE.json behaviors/DISC-FRESH.json behaviors/DISC-COUNT.json behaviors/TEAM-FORMER-NAME.json domains/DOM-FORMER-MEMBER.json domains/DOM-DISC-ANSWER.json domains/DOM-DISC-DRAFT.json behaviors/DISC-API-PRIVATE.json behaviors/FORM-DISCARD.json behaviors/FORM-MOCK-STAYS.json behaviors/DISC-SESSION.json domains/DOM-DISC-CLOSE.json domains/DOM-DISC-MUTE.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 1970 chars</summary>

````
<persisted-output>
Output too large (31.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/1ca72f0c-85f5-4d69-850a-1cb561666fc4/tool-results/bqlt5qrnp.txt

Preview (start and end):
== features/ACT.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT",
  "type": "feature",
  "title": "See what is new",
  "description": "The Activity page of apps/react-vite and its part of the mocked API: what happened in the team's discussions, so that nobody has to ask.",
  "links": {
    "contains": [
      "DOM-ACT",
      "API-ACT",
      "ACT-API",
      "ACT-PAGE"
    ]
  }
}
== features/DISC.json
{
[… 30KB omitted …]
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-closed.test.ts",
      "asserts": [
        "nothing in a closed discussion changes, for admins and members",
        "a closed discussion can be pinned and deleted, and can be changed again once reopened"
      ]
    }
  ]
}
== domains/DOM-DISC-MUTE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-DISC-MUTE",
  "type": "domain",
  "title": "A muted discussion makes no noise for one person",
  "statement": "Each person mutes or unmutes a discussion for themselves, whatever their role, also a closed one. Muting changes nothing for anybody else and nothing in the discussion. A muted discussion is in the discussion list like any other (same place, same columns); what it no longer does is make itself heard (POL-MUTE-QUIET). Unmuting brings everything back, including what happened while it was muted. Muting can be undone, so it asks nothing (POL-CONFIRM).",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-mute.test.ts",
      "asserts": [
        "per person; list unchanged; unmuting restores the entries"
      ]
    }
  ]
}
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/router.tsx features/activity/api/get-activity.ts features/activity/components/activity-list.tsx features/comments/api/create-comment.ts features/comments/components/create-comment.tsx testing/mocks/handlers/activity.ts testing/mocks/handlers/comments.ts testing/mocks/handlers/index.ts types/api.ts utils/format.ts config/paths.ts lib/react-query.ts
````
<details><summary>result, 25260 chars</summary>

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
            import('
... [22760 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/1ca72f0c-85f5-4d69-850a-1cb561666fc4/tool-results/bqlt5qrnp.txt"
}
````
<details><summary>result, 35239 chars</summary>

````
1	== features/ACT.json
2	{
3	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
4	  "id": "ACT",
5	  "type": "feature",
6	  "title": "See what is new",
7	  "description": "The Activity page of apps/react-vite and its part of the mocked API: what happened in the team's discussions, so that nobody has to ask.",
8	  "links": {
9	    "contains": [
10	      "DOM-ACT",
11	      "API-ACT",
12	      "ACT-API",
13	      "ACT-PAGE"
14	    ]
15	  }
16	}
17	== features/DISC.json
18	{
19	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
20	  "id": "DISC",
21	  "type": "feature",
22	  "title": "Find, pin and draft discussions",
23	  "description": "Search, sort, linkable list state, pinning, private drafts, closing, muting, answers and comment counts on the Discussions pages of apps/react-vite, including the mocked API that stands in for the backend.",
24	  "links": {
25	    "contains": [
26	      "DISC-API-LIST",
27	      "DISC-API-PIN",
28	      "DISC-API-WRITE",
29	      "DISC-SEARCH",
30	      "DISC-EMPTY",
31	      "DISC-SORT",
32	      "DISC-LINKS",
33	      "DISC-LINK-LOGIN",
34	      "DISC-PIN-UI",
35	      "DISC-FRESH",
36	      "DOM-DISC-LIST",
37	      "DOM-DISC-PIN",
38	      "API-DISC-LIST",
39	      "API-DISC-PIN",
40	      "DEC-DISC-URL",
41	      "DOM-DISC-DRAFT",
42	      "API-DISC-DRAFT",
43	      "DISC-API-DRAFT",
44	      "DISC-API-PRIVATE",
45	      "DISC-DRAFT-UI",
46	      "DISC-SESSION",
47	      "DOM-DISC-CLOSE",
48	      "API-DISC-CLOSE",
49	      "DISC-API-CLOSE",
50	      "DISC-CLOSE-UI",
51	      "DISC-COUNT",
52	      "DOM-DISC-MUTE",
53	      "API-DISC-MUTE",
54	      "DISC-API-MUTE",
55	      "DISC-MUTE-UI",
56	      "DOM-DISC-ANSWER",
57	      "API-DISC-ANSWER",
58	      "DISC-API-ANSWER",
59	      "DISC-ANSWER-UI"
60	    ]
61	  }
62	}
63	== features/FORMS.json
64	{
65	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
66	  "id": "FORMS",
67	  "type": "feature",
68	  "title": "Typed text is not lost",
69	  "description": "Every form of apps/react-vite that can be closed (the form drawers) asks before it throws away what was typed.",
70	  "links": {
71	    "contains": [
72	      "FORM-DISCARD",
73	      "FORM-MOCK-STAYS"
74	    ]
75	  }
76	}
77	== features/REPORT.json
78	{
79	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
80	  "id": "REPORT",
81	  "type": "feature",
82	  "title": "Report a comment",
83	  "description": "Reporting comments in apps/react-vite and its mocked API: a confide
... [32739 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/utils.ts testing/mocks/handlers/discussions.ts testing/mocks/handlers/users.ts
````
<details><summary>result, 26484 chars</summary>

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
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    discussionId: String,
    reporterId: String,
    reason: String,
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
  const data = await
... [23984 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts app/routes/app/__tests__/activity.test.tsx features/discussions/api/delete-discussion.ts features/discussions/api/publish-discussion.ts features/comments/api/delete-comment.ts features/comments/api/mark-answer.ts features/users/api/delete-user.ts features/discussions/api/create-discussion.ts; cat components/ui/form/form.tsx components/ui/form/textarea.tsx components/ui/form/discard-guard.tsx components/layouts/content-layout.tsx; cat lib/api-client.ts; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 29288 chars</summary>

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
... [26788 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/form-drawer.tsx components/ui/form/form-dirty-context.ts components/ui/form/index.ts components/ui/form/field-wrapper.tsx app/routes/app/discussions/discussion.tsx components/ui/link/link.tsx; cat ../playwright.config.ts ../.env* ../mock-server.ts; ursus new --help | head -50; cd /work/bulletproof-react; ursus context FORM-DISCARD | head -80
````
<details><summary>result, 16782 chars</summary>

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
  onClose?: () => void;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
  onClose,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();
  const [isDirty, setIsDirty] = React.useState(false);
  const [isAsking, setIsAsking] = React.useState(false);

  const closeNow = React.useCallback(() => {
    setIsAsking(false);
    setIsDirty(false);
    close();
  }, [close]);

  // whether the form as it is open now has been sent
  const isSent = React.useRef(false);

  // What was sent is not lost, so there is nothing to ask. The answer to an
  // earlier, discarded opening must not close the form that is being filled in.
  React.useEffect(() => {
    if (isDone && isSent.current) {
      closeNow();
    }
  }, [isDone, closeNow]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          // the Close button, the cross, Escape and a click outside
          if (isDirty) {
            setIsAsking(true);
          } else {
            closeNow();
            onClose?.();
          }
        } else {
          isSent.current = false;
          open();
        }
      }}
    >
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormDirtyContext.Provider value={setIsDirty}>
            <div onSubmit={() => (isSent.current = true)}>{children}</div>
          </FormDirtyContext.Provider>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {submitButton}
        </DrawerFooter>
        {isDirty && (
          <DiscardGuard
            is
... [14282 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
mkdir -p src/features/home/api src/features/home/components
cat > src/testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findAuthor,
  isAnswered,
  isMuted,
  networkDelay,
  requireAuth,
} from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // published ones only: a draft is private, and the same numbers hold
      // for everybody in the team
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user!.teamId } } })
          .filter((discussion) => !discussion.draft)
          .map((discussion) => [discussion.id, discussion]),
      );
      const comments = db.comment
        .getAll()
        .filter((comment) => discussions.has(comment.discussionId));

      const since = Date.now() - NEWS_AGE;
      // the latest comment of somebody else in each discussion
      const latest = new Map<string, (typeof comments)[number]>();
      comments
        .filter((comment) => comment.authorId !== user!.id)
        .filter((comment) => comment.createdAt >= since)
        // of two of the same millisecond the later one wins and comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        .forEach((comment) => {
          if (!latest.has(comment.discussionId)) {
            latest.set(comment.discussionId, comment);
          }
        });

      const news = [...latest.values()]
        // before the list is cut
        .filter((comment) => !isMuted(user!.id, comment.discussionId))
        .slice(0, NEWS_SIZE)
        .map((comment) => {
          const discussion = discussions.get(comment.discussionId)!;
          const author = findAuthor(comment.authorId, user!.teamId) as {
            firstName: string;
            lastName: string;
          };
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: comment.createdAt,
            closed: discussion.closed,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.size,
          openQuestions: [...discussions.keys()].filter(
            (id) => !isAnswered(id),
          ).length,
          comments: comments.length,
          members: db.user.count({
            where: { teamId: { equals: user!.teamId } },
          }),
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        
... [11515 more characters]
````
<details><summary>result, 1565 chars</summary>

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

const call = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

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
    lastName: 'Ray',
  });
  const outsider = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: admin.teamId,
      authorId: admin.id,
      title: 'Plan',
      body: 'Text',
      createdAt: 1000,
      ...extra,
    });
  const record = (discussionId: string, createdAt: number) =>
    db.activity.create({
      type: 'comment_added',
      actorId: admin.id,
      discussionId,
      createdAt,
    });
  await loginAsUser(admin);
  return { admin, member, outsider, add, record };
};

const activity = async (page = 1) =>
  (await call('GET', `/activity?page=${page}`)).body;

// newest first
const deeds = async () =>
  (await activity()).data.map(
    (e: any) => `${e.actorName} ${e.type} ${e.discussionTitle}`,
````
</details>

Now the tests.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > src/testing/mocks/handlers/__tests__/home.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const DAY = 24 * 60 * 60 * 1000;
const NOW = Date.now();

const home = async () => {
  const res = await fetch(`${env.API_URL}/home`);
  return { status: res.status, body: await res.json() };
};

const setup = async () => {
  const me = await createUser({ firstName: 'Ann', lastName: 'Lee' });
  const bo = await createUser({
    role: 'USER',
    teamId: me.teamId,
    firstName: 'Bo',
    lastName: 'Ray',
  });
  const outsider = await createUser();
  const add = async (title: string, extra: object = {}) =>
    (
      await createDiscussion({
        teamId: me.teamId,
        authorId: me.id,
        title,
        createdAt: 1000,
        ...extra,
      })
    ).id;
  const comment = (
    discussionId: string,
    author: { id: string },
    ago: number,
    extra: object = {},
  ) =>
    db.comment.create({
      discussionId,
      authorId: author.id,
      body: 'Text',
      createdAt: NOW - ago,
      ...extra,
    });
  await loginAsUser(me);
  return { me, bo, outsider, add, comment };
};

const titles = async () =>
  (await home()).body.news.map((item: { title: string }) => item.title);

test('news names the latest comment of somebody else', async () => {
  const { me, bo, add, comment } = await setup();
  const id = await add('Plan');
  comment(id, bo, 3000);
  comment(id, bo, 2000);
  comment(id, me, 1000);

  expect((await home()).body.news).toEqual([
    {
      discussionId: id,
      title: 'Plan',
      lastCommentBy: 'Bo Ray',
      lastCommentAt: NOW - 2000,
      closed: false,
    },
  ]);
});

test('five discussions, the latest comment of somebody else first', async () => {
  const { me, bo, add, comment } = await setup();
  for (let i = 1; i <= 6; i++) {
    comment(await add(`D${i}`), bo, i * 1000);
  }
  // an own comment does not move a discussion up
  const d6 = db.discussion.findFirst({ where: { title: { equals: 'D6' } } })!;
  comment(d6.id, me, 0);

  expect(await titles()).toEqual(['D1', 'D2', 'D3', 'D4', 'D5']);
});

test('only comments of the last seven days by somebody else', async () => {
  const { me, bo, add, comment } = await setup();
  comment(await add('Recent'), bo, 7 * DAY - 60_000);
  comment(await add('Old'), bo, 7 * DAY + 60_000);
  comment(await add('Mine'), me, 1000);
  await add('Silent');

  expect(await titles()).toEqual(['Recent']);
});

test('muted discussions are left out before five are taken', async () => {
  const { me, bo, add, comment } = await setup();
  for (let i = 1; i <= 6; i++) {
    const id = await add(`D${i}`);
    comment(id, bo, i * 1000);
    if (i === 1) db.mute.create({ userId: me.id, discussionId: id });
    // mutin
... [10671 more characters]
````
<details><summary>result, 2320 chars</summary>

````
                [36m</div>[39m
              [36m</li>[39m
            [36m</ul>[39m
          [36m</section>[39m
          [36m<section>[39m
            [36m<h2[39m
              [33mclass[39m=[32m"mb-3 text-lg font-semibold"[39m
            [36m>[39m
              [0mYour team[0m
            [36m</h2>[39m
            [36m<ul[39m
              [33maria-label[39m=[32m"Your team"[39m
              [33mclass[39m=[32m"flex flex-wrap gap-3"[39m
            [36m>[39m
              [36m<li[39m
                [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
              [36m>[39m
                [0m1 discussion[0m
              [36m</li>[39m
              [36m<li[39m
                [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
              [36m>[39m
                [0m1 open question[0m
              [36m</li>[39m
              [36m<li[39m
                [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
              [36m>[39m
                [0m1 comment[0m
              [36m</li>[39m
              [36m<li[39m
                [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
              [36m>[39m
                [0m2 members[0m
              [36m</li>[39m
            [36m</ul>[39m
          [36m</section>[39m
        [36m</div>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:216:18
    214|   await userEvent.click(screen.getByRole('button', { name: 'Send' }));
    215|   expect(
    216|     await screen.findByText('Discussion is closed', {}, SLOW),
       |                  ^
    217|   ).toBeInTheDocument();
    218|   expect(field()).toHaveValue('I do');

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/4]⎯

 Test Files  1 failed | 1 passed (2)
      Tests  4 failed | 13 passed (17)
   Start at  08:43:04
   Duration  12.88s (transform 946ms, setup 1.51s, collect 2.16s, tests 11.51s, environment 731ms, prepare 182ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -E "✓|✗|×|FAIL|Error:|❯ src" | head -30; grep -n Notifications src/app/provider.tsx
````
<details><summary>result, 1747 chars</summary>

````
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx  (10 tests | 4 failed) 10025ms
   ✓ shows the news with link, writer and time, and the numbers 587ms
   ✓ says so when nothing is new, and caps the numbers 482ms
   × a reply is added to the discussion and the page follows 1125ms
   × nothing is sent empty 526ms
   ✓ Cancel closes an empty form at once 501ms
   × Cancel asks before typed text is thrown away 647ms
   ✓ leaving the page with typed text asks 569ms
   ✓ one form at a time, which typed text holds in place 550ms
   ✓ a closed discussion offers no reply 457ms
   × a refused reply keeps the text; closing then loads anew 4578ms
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > a reply is added to the discussion and the page follows
TestingLibraryElementError: Found multiple elements with the text: Comment Created
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:116:17
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > nothing is sent empty
AssertionError: expected [ 'Who comes?', 'x', 'x', 'x', …(100) ] to deeply equal [ 'Who comes?' ]
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:136:22
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > Cancel asks before typed text is thrown away
AssertionError: expected [ 'Who comes?', 'x', 'x', 'x', …(102) ] to deeply equal [ 'Who comes?' ]
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:166:22
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > a refused reply keeps the text; closing then loads anew
TestingLibraryElementError: Found multiple elements with the text: Discussion is closed
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:216:18
8:import { Notifications } from '@/components/ui/notifications';
37:            <Notifications />
````
</details>

The test setup had two mistakes: a second `<Notifications />`, and assertions that assumed the mocked database is emptied between tests (it isn't). Fixing both.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(p).read()
s=s.replace("import { Notifications } from '@/components/ui/notifications';\n","")
s=re.sub(r"await renderApp\(\n    <>\n      <Notifications />\n      <DashboardRoute />\n    </>,\n","await renderApp(\n    <DashboardRoute />,\n",s)
s=s.replace("const comments = () => db.comment.getAll().map((comment) => comment.body);","""// the mocked db outlives a test, so only one discussion is looked at
const comments = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((comment) => comment.body);""")
s=re.sub(r"expect\(\s*db\.comment\s*\.findMany\(\{ where: \{ discussionId: \{ equals: ids\[0\] \} \} \}\)\s*\.map\(\(comment\) => comment\.body\),\s*\)\.toEqual","expect(comments(ids[0])).toEqual",s)
for name in ["nothing is sent empty","Cancel asks before typed text is thrown away"]:
    a=s.index("test('%s'"%name); b=s.index("\n});",a)
    body=s[a:b].replace("await setup();","const { ids } = await setup();").replace("expect(comments()).toEqual","expect(comments(ids[0])).toEqual")
    s=s[:a]+body+s[b:]
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx >/dev/null; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -E "✓|×|Tests|Error:|❯ src" | head -30; yarn vitest run 2>&1 | tail -8; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -15
````
<details><summary>result, 1642 chars</summary>

````
 ✓ src/app/routes/app/__tests__/dashboard.test.tsx  (10 tests) 6698ms
   ✓ shows the news with link, writer and time, and the numbers 619ms
   ✓ says so when nothing is new, and caps the numbers 457ms
   ✓ a reply is added to the discussion and the page follows 1184ms
   ✓ nothing is sent empty 511ms
   ✓ Cancel closes an empty form at once 508ms
   ✓ Cancel asks before typed text is thrown away 681ms
   ✓ leaving the page with typed text asks 604ms
   ✓ one form at a time, which typed text holds in place 578ms
   ✓ a closed discussion offers no reply 458ms
   ✓ a refused reply keeps the text; closing then loads anew 1096ms
      Tests  10 passed (10)
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 38ms

 Test Files  43 passed (43)
      Tests  189 passed (189)
   Start at  08:43:49
   Duration  94.83s (transform 2.59s, setup 34.84s, collect 35.12s, tests 170.02s, environment 23.48s, prepare 4.85s)

Done in 95.23s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 7.07s.
Command did not complete within its 120s timeout and was moved to the background (ID: bd9wxpemq). Output is being written to: /tmp/claude-0/-work-bulletproof-react/1ca72f0c-85f5-4d69-850a-1cb561666fc4/tasks/bd9wxpemq.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/bulletproof-react/apps/react-vite; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

While lint runs, I'll write the graph changes.


**14. Bash** 
````
cd /work/bulletproof-react; set -e
T='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__/home.test.ts
P=src/app/routes/app/__tests__/dashboard.test.tsx
ursus new feature HOME --title "See what is going on" --description "The Dashboard page (/app) of apps/react-vite and its part of the mocked API: news from the team's discussions, replying from there, and the team in numbers."
ursus new domain DOM-HOME --parent HOME --title "News and numbers of a team" --statement "News for a person are the discussions of their team in which somebody else commented within the last seven days (7 x 24 hours back from now): the five with the latest such comment, latest first. Who wrote last and when are those of that latest comment by somebody else; the person's own comments neither bring a discussion into the news nor move or remove it. A muted discussion is not news (POL-MUTE-QUIET). The numbers of a team count its published discussions, those of them without an answer (open questions, closed ones included), the comments in them and the people in the team. Decided for the owner: drafts are counted for nobody, also not for their author, so that everybody sees the same numbers; muted discussions are counted, since a number points nothing out." \
  --verification "$T $H" --assert "who is somebody else, seven days, five, order" --assert "muted discussions are no news and are counted" --assert "drafts and other teams are not counted; open questions include closed ones"
ursus new api_contract API-HOME --parent HOME --title "GET /home" --statement "GET {API_URL}/home answers 200 with \`{ news: { discussionId, title, lastCommentBy, lastCommentAt, closed }[], numbers: { discussions, openQuestions, comments, members } }\`, 401 when signed out. \`news\` and \`numbers\` are as DOM-HOME says, for the caller and their team. \`lastCommentBy\` is first and last name joined by a space, \`Former member\` for somebody who left the team; \`lastCommentAt\` is a timestamp; \`title\` is the title the discussion has now. \`closed\` says that nothing can be added to the discussion (DOM-DISC-CLOSE). The numbers are exact, not capped. Of two comments of the same millisecond the one recorded later counts as later." \
  --verification "$T $H" --assert "fields, former member, exact numbers above 99, 401"
ursus new behavior HOME-API --parent HOME --title "API tells the news and numbers" --expectation "When a signed-in person asks GET /home, the mocked API answers with the news and the numbers as API-HOME says." \
  --verification "$T $H" --assert "news: latest comment by somebody else, within seven days, five, latest first, muted left out before cutting" --assert "numbers: own team, no drafts, members" --assert "401 signed out"
ursus new behavior HOME-PAGE --parent HOME --title "Dashboard shows news and numbers" --expectation "When a signed-in person opens the Dashboard (/app), it shows under the greeting what is new in the discussions and the team in numbers." \
  --v
... [5217 more characters]
````
<details><summary>result, 6276 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-PAGE.json
created nodes/behaviors/HOME-REPLY.json
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, FORMS, DOM-DISC-DRAFT, FORM-DISCARD, POL-NO-SUCCESS-NOTE, DOM-FORMER-MEMBER, POL-CONFIRM, POL-COUNTS, POL-MUTE-QUIET, POL-TIMES, HOME, DOM-HOME, API-HOME, HOME-API, HOME-PAGE, HOME-REPLY

Not edited, but built on a change. Read each one:
API-DISC-DRAFT	Draft field, publish endpoint and answers about drafts	via DOM-DISC-DRAFT
DISC-API-DRAFT	API saves, publishes and restricts drafts	via DOM-DISC-DRAFT
DISC-API-PRIVATE	API reveals a draft to nobody but its author	via DOM-DISC-DRAFT
DISC-SESSION	Signing out forgets what was loaded	via DOM-DISC-DRAFT
FORM-MOCK-STAYS	The mocked API survives a cancelled reload	via FORM-DISCARD
TEAM-FORMER-NAME	Authors who left are shown as Former member	via DOM-FORMER-MEMBER

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for apps/react-vite	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, API-DISC-DRAFT, DISC-API-DRAFT, DISC-API-PRIVATE, DISC-DRAFT-UI, DISC-SESSION, FORM-MOCK-STAYS, TEAM, DOM-DISC-CLOSE, API-DISC-CLOSE, DISC-API-CLOSE, DISC-CLOSE-UI, DISC-COUNT, TEAM-FORMER-NAME, ACT, DOM-ACT, API-ACT, ACT-API, ACT-PAGE, DOM-DISC-MUTE, API-DISC-MUTE, DISC-API-MUTE, DISC-MUTE-UI, REPORT, DOM-DISC-ANSWER, API-DISC-ANSWER, DISC-API-ANSWER, DISC-ANSWER-UI, DOM-REPORT, API-REPORT, REPORT-API, REPORT-FORM, REPORT-PAGE
DOM-DISC-DRAFT	Drafts are private until published	binds API-DISC-LIST, API-DISC-PIN, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, API-DISC-DRAFT, DISC-API-DRAFT, DISC-API-PRIVATE, DISC-DRAFT-UI, DISC-SESSION
POL-NO-SUCCESS-NOTE	New actions raise no success notification	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, API-DISC-DRAFT, DISC-API-DRAFT, DISC-API-P
... [3776 more characters]
````
</details>

**15. Bash** 
````
sleep 30; cat /tmp/claude-0/-work-bulletproof-react/1ca72f0c-85f5-4d69-850a-1cb561666fc4/tasks/bd9wxpemq.output
````
<details><summary>result, 1634 chars</summary>

````
 ✓ src/app/routes/app/__tests__/dashboard.test.tsx  (10 tests) 6698ms
   ✓ shows the news with link, writer and time, and the numbers 619ms
   ✓ says so when nothing is new, and caps the numbers 457ms
   ✓ a reply is added to the discussion and the page follows 1184ms
   ✓ nothing is sent empty 511ms
   ✓ Cancel closes an empty form at once 508ms
   ✓ Cancel asks before typed text is thrown away 681ms
   ✓ leaving the page with typed text asks 604ms
   ✓ one form at a time, which typed text holds in place 578ms
   ✓ a closed discussion offers no reply 458ms
   ✓ a refused reply keeps the text; closing then loads anew 1096ms
      Tests  10 passed (10)
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 38ms

 Test Files  43 passed (43)
      Tests  189 passed (189)
   Start at  08:43:49
   Duration  94.83s (transform 2.59s, setup 34.84s, collect 35.12s, tests 170.02s, environment 23.48s, prepare 4.85s)

Done in 95.23s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 7.07s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/home.ts
  77:57  error  Replace `⏎············(id)·=>·!isAnswered(id),` with `(id)·=>·!isAnswered(id))`  prettier/prettier
  79:11  error  Replace `)` with `··`                                                            prettier/prettier

✖ 2 problems (2 errors, 0 warnings)
  2 errors and 0 warnings potentially fixable with the `--fix` option.

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.

[exited with code 0]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; npx eslint --fix src/testing/mocks/handlers/home.ts
cat >> src/testing/mocks/handlers/__tests__/home.test.ts <<'EOF'

test('of two comments of the same millisecond the later one counts', async () => {
  const { me, bo, add, comment } = await setup();
  const first = await add('First');
  const second = await add('Second');
  const cleo = await createUser({
    teamId: me.teamId,
    firstName: 'Cleo',
    lastName: 'Fox',
  });
  comment(first, bo, 1000);
  comment(second, bo, 1000);
  comment(second, cleo, 1000);

  expect((await home()).body.news).toMatchObject([
    { title: 'Second', lastCommentBy: 'Cleo Fox' },
    { title: 'First', lastCommentBy: 'Bo Ray' },
  ]);
});
EOF
python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(p).read()
s=s.replace("import { QueryClient }","import { QueryClient, onlineManager }")
s=s.replace("import { getDiscussionsQueryOptions }","import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';\nimport { getDiscussionsQueryOptions }")
s=s.replace("""  // lists of discussions loaded before count the comments
""","""  // the entry stays, and what was loaded before is out of date
  expect(screen.getByRole('link', { name: 'Summer party' })).toBeVisible();
  expect(invalidate).toHaveBeenCalledWith({
    queryKey: getInfiniteCommentsQueryOptions(ids[0]).queryKey,
  });
""")
s+="""
test('every visit asks again, an open page does not', async () => {
  const { router, ids } = await setup();
  const another = () =>
    db.comment.create({
      discussionId: ids[0],
      authorId: 'somebody',
      body: 'Me too',
    });

  another();
  onlineManager.setOnline(false);
  onlineManager.setOnline(true);
  // longer than the mocked API takes to answer
  await new Promise((resolve) => setTimeout(resolve, 600));
  expect(numbers()).toContain('1 comment');

  await router.navigate('/');
  await screen.findByText('Home page');
  await router.navigate(PATH);
  await waitFor(() => expect(numbers()).toContain('2 comments'), SLOW);
});
"""
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx src/testing/mocks/handlers/__tests__/home.test.ts >/dev/null
cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'
D='src/app/routes/app/dashboard.tsx'; I='src/components/ui/form/inline-form.tsx'
R='src/features/comments/components/reply-form.tsx'; G='src/features/home/api/get-home.ts'
T='src/features/home/components/team-numbers.tsx'; C='src/features/comments/api/create-comment.ts'
api='src/testing/mocks/handlers/__tests__/home.test.ts'; ui='src/app/routes/app/__tests__/dashboard.test.tsx'
M=[
('else',H,"comment.authorId !== user!.id","true",api),
('7days',H,".filter((comment) => comment.createdAt >= since)","",api),
('8days',H,"NEWS_AGE = 7 *","NEWS_AGE = 8 *",api),
('five',H,"NEWS_SIZE = 5","NEWS_SIZE = 6",api),
('order',H,"b.
... [2431 more characters]
````
<details><summary>result, 1676 chars</summary>

````
      Tests  19 passed (19)
else caught
7days caught
8days caught
five caught
order caught
tie caught
mute caught
mutecut caught
draft caught
team caught
members caught
open-closed caught
closedflag caught
401 caught
nothing caught
time caught
link caught
closedreply caught
disabled caught
cap caught
cancelask caught
guard caught
note caught
focus caught
lists caught
comments caught
refresh caught
refused caught
reconnect caught
gc caught
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/domains/DOM-DISC-DRAFT.json
 M ../../specgraph/nodes/domains/DOM-FORMER-MEMBER.json
 M ../../specgraph/nodes/features/FORMS.json
 M ../../specgraph/nodes/policies/POL-CONFIRM.json
 M ../../specgraph/nodes/policies/POL-COUNTS.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-MUTE-QUIET.json
 M ../../specgraph/nodes/policies/POL-NO-SUCCESS-NOTE.json
 M ../../specgraph/nodes/policies/POL-TIMES.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-PAGE.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

All 30 deliberate breakages made a test fail. Next I'll record the added checks in the nodes, then run the existing e2e smoke test and try the new page in a real browser.


**17. Bash** 
````
cd /work/bulletproof-react; python3 - <<'EOF'
import json
def add(n,*a):
    p='specgraph/nodes/'+n+'.json'; d=json.load(open(p)); d['verification'][0]['asserts']+=a
    json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
add('behaviors/HOME-PAGE','every visit asks again; reconnecting an open page does not')
add('api_contracts/API-HOME','of two comments of the same millisecond the later one counts')
add('behaviors/HOME-REPLY','the field has the focus when the form opens')
EOF
ursus fmt; ursus fmt --check; ursus check --strict; grep -o "Submit[^\"]*report\." specgraph/nodes/policies/POL-CONFIRM.json; cd apps/react-vite; ls .env e2e/.auth 2>&1; ls node_modules/.bin/playwright; which playwright; playwright --version; cat e2e/tests/auth.setup.ts; cat .gitignore
````
<details><summary>result, 2538 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Submit` of a new discussion or comment and `Send` of a reply ask nothing, because the result can be deleted, and neither does `Send report`: its form is the deliberate act and an admin removes the report.
ls: cannot access 'e2e/.auth': No such file or directory
.env
node_modules/.bin/playwright
/opt/node22/bin/playwright
Version 1.63.0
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
# See https://help.github.com/articles/ignoring-files/ for more about ignoring files.

# dependencies
/node_modules
/.pnp
.pnp.js

# testing
/coverage
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
/e2e/.auth/

# storybook
migration-storybook.log
storybook.log
storybook-static


# production
/dist

# misc
.DS_Store
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

npm-debug.log*
yarn-debug.log*
ya
... [38 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  outputDir: 'test-results',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
  webServer: { ...(base.webServer as object), timeout: 60_000 },
};
EOF
cat > e2e/tests/tmp-home.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('dashboard by hand', async ({ page }) => {
  await page.goto('/app');
  await expect(page.getByText('Nothing new')).toBeVisible();
  // a comment of somebody else, put into the mocked db of the browser
  await page.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db') || '{}');
    const me = db.user[db.user.length - 1];
    db.discussion = [{ id: 'd1', title: 'Summer party', body: 'x', authorId: me.id, teamId: me.teamId, pinned: false, draft: false, closed: false, createdAt: Date.now() }];
    db.comment = [{ id: 'c1', body: 'Who comes?', authorId: 'gone', discussionId: 'd1', isAnswer: false, createdAt: Date.now() }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await page.reload();
  await page.getByRole('button', { name: 'Reply' }).click();
  await page.getByLabel('Your reply').fill('I do');
  await page.screenshot({ path: 'test-results/home.png', fullPage: true });
  await page.getByRole('link', { name: 'Summer party' }).click();
  await expect(page.getByRole('dialog', { name: 'Discard changes?' })).toBeVisible();
  await page.getByRole('dialog').getByRole('button', { name: 'Cancel' }).click();
  await page.getByRole('button', { name: 'Send' }).click();
  await expect(page.getByText('2 comments')).toBeVisible();
  await expect(page.getByLabel('Your reply')).toBeHidden();
});
EOF
timeout 300 yarn playwright test -c tmp-pw.config.ts 2>&1 | tail -30; ls test-results
````
<details><summary>result, 717 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c tmp-pw.config.ts

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/tmp-home.spec.ts:3:1 › dashboard by hand
[1A[2K  4 passed (30.7s)
Done in 31.73s.
home.png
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

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf tmp-pw.config.ts e2e/tests/tmp-home.spec.ts test-results e2e/.auth playwright-report /tmp/mutate.py
cd /work/bulletproof-react; ursus context HOME --subtree | head -150
````
<details><summary>result, 10045 chars</summary>

````
# HOME [feature]: See what is going on

{
  "description": "The Dashboard page (/app) of apps/react-vite and its part of the mocked API: news from the team's discussions, replying from there, and the team in numbers."
}

Rules: POL-DISC-CODE [direct], POL-NO-SUCCESS-NOTE [direct], DOM-FORMER-MEMBER [direct], POL-CONFIRM [direct], POL-COUNTS [direct], POL-MUTE-QUIET [direct], POL-TIMES [direct]
Contains: API-HOME (GET /home), DOM-HOME (News and numbers of a team), HOME-API (API tells the news and numbers), HOME-PAGE (Dashboard shows news and numbers), HOME-REPLY (Reply to news in place)

# DOM-HOME [domain]: News and numbers of a team

{
  "statement": "News for a person are the discussions of their team in which somebody else commented within the last seven days (7 x 24 hours back from now): the five with the latest such comment, latest first. Who wrote last and when are those of that latest comment by somebody else; the person's own comments neither bring a discussion into the news nor move or remove it. A muted discussion is not news (POL-MUTE-QUIET). The numbers of a team count its published discussions, those of them without an answer (open questions, closed ones included), the comments in them and the people in the team. Decided for the owner: drafts are counted for nobody, also not for their author, so that everybody sees the same numbers; muted discussions are counted, since a number points nothing out.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts",
      "asserts": [
        "who is somebody else, seven days, five, order",
        "muted discussions are no news and are counted",
        "drafts and other teams are not counted; open questions include closed ones"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], POL-NO-SUCCESS-NOTE [inherited], DOM-FORMER-MEMBER [inherited], POL-CONFIRM [inherited], POL-COUNTS [inherited], POL-MUTE-QUIET [inherited], POL-TIMES [inherited]
Within: HOME

# API-HOME [api_contract]: GET /home

{
  "statement": "GET {API_URL}/home answers 200 with `{ news: { discussionId, title, lastCommentBy, lastCommentAt, closed }[], numbers: { discussions, openQuestions, comments, members } }`, 401 when signed out. `news` and `numbers` are as DOM-HOME says, for the caller and their team. `lastCommentBy` is first and last name joined by a space, `Former member` for somebody who left the team; `lastCommentAt` is a timestamp; `title` is the tit
... [7545 more characters]
````
</details>

**21. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs graph: closed discussions** (major). The request fixes the fields of `news` and asks for `Reply` on each entry; DOM-DISC-CLOSE says the app does not offer what the API refuses. Wanted: the request to say what happens for closed ones. Did: added `closed` to each entry, no `Reply` there.
- **Request vs graph: inline form** (major). FORM-DISCARD only knew form drawers; a form with `Cancel` in the page would have lost typed text. Did: added `InlineForm` and widened FORM-DISCARD and the FORMS feature.
- **Request silent** (minor). "Who wrote last" could mean anybody (also the reader) or the last other person; drafts in the numbers were open too. Guessed: the last other person; drafts counted for nobody.
- **POL-MUTE-QUIET wording** (minor). It said "today that is the activity", a sentence that goes stale. It does cover news, which the request does not mention. Reworded.
- **`ursus affected`** (minor). Adding one feature under seven rules listed almost every node in the graph as "bound by a changed rule", although no other binding changed (six rules only gained a link to HOME). Wanted: only what the new link reaches. Did: read the "built on a change" list and the two rule texts I edited.
- **Test database** (minor). `resetDb` in the test setup clears localStorage only, so rows of the in-memory db survive between tests of a file; my first assertions assumed an empty db. Did: asserted per discussion.
- **`yarn lint`** (minor). Run after the test suite it passed the 120 s tool limit and went to the background.
EOF
cd /work/bulletproof-react/apps/react-vite && yarn vitest run 2>&1 | tail -6; yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -5
````
<details><summary>result, 367 chars</summary>

````
 Test Files  43 passed (43)
      Tests  191 passed (191)
   Start at  08:51:54
   Duration  79.84s (transform 1.90s, setup 25.35s, collect 24.07s, tests 158.92s, environment 17.85s, prepare 3.57s)

Done in 80.33s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.41s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.64s.
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react; git add -A && git status --short && git commit -q -F - <<'EOF'
Show news and team numbers on the Dashboard, with replies in place

GET /home answers with the news (the five discussions somebody else
commented in most recently, within seven days) and the team's numbers.
The Dashboard shows both and lets the reader reply from a news entry.
Muted discussions are no news, and typed replies are not thrown away
without asking (new InlineForm).

Open decisions:
- "who wrote last": the last comment by somebody else; alternative: the last comment of anybody (DOM-HOME)
- muted discussions are left out of the news but counted; alternative: show them / leave them out of the numbers (DOM-HOME, POL-MUTE-QUIET)
- drafts are counted for nobody; alternative: count the author's own (DOM-HOME)
- closed discussions without an answer count as open questions; alternative: leave them out (DOM-HOME)
- news entries carry `closed` and offer no Reply; alternative: leave closed discussions out of the news (API-HOME, HOME-REPLY)
- one reply form at a time; alternative: several, with one shared discard question (HOME-REPLY)
- a sent reply raises `Comment Created`; alternative: no notification (HOME-REPLY)
EOF
git status --short; git log --stat --oneline -1 | tail -3; ursus sync --code apps/react-vite/src; ursus check --strict
````
<details><summary>result, 1685 chars</summary>

````
A  apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
M  apps/react-vite/src/components/ui/form/index.ts
A  apps/react-vite/src/components/ui/form/inline-form.tsx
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
M  specgraph/nodes/behaviors/FORM-DISCARD.json
A  specgraph/nodes/behaviors/HOME-API.json
A  specgraph/nodes/behaviors/HOME-PAGE.json
A  specgraph/nodes/behaviors/HOME-REPLY.json
M  specgraph/nodes/domains/DOM-DISC-DRAFT.json
M  specgraph/nodes/domains/DOM-FORMER-MEMBER.json
A  specgraph/nodes/domains/DOM-HOME.json
M  specgraph/nodes/features/FORMS.json
A  specgraph/nodes/features/HOME.json
M  specgraph/nodes/policies/POL-CONFIRM.json
M  specgraph/nodes/policies/POL-COUNTS.json
M  specgraph/nodes/policies/POL-DISC-CODE.json
M  specgraph/nodes/policies/POL-MUTE-QUIET.json
M  specgraph/nodes/policies/POL-NO-SUCCESS-NOTE.json
M  specgraph/nodes/policies/POL-TIMES.json
 specgraph/nodes/policies/POL-NO-SUCCESS-NOTE.json  |   3 +-
 specgraph/nodes/policies/POL-TIMES.json            |   3 +-
 29 files changed, 1064 insertions(+), 16 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

The Dashboard (`/app`) now shows **News** and **Your team** under the greeting, backed by `GET /home` in the mocked API. It's committed as one commit with the spec graph updated to match.

**What you get**
- **News:** up to five discussions where someone else commented in the last seven days, each with a title link, who wrote and when. It says "Nothing new" when there are none.
- **Reply:** opens in the entry with "Your reply", "Send" and "Cancel", and adds a comment.
- **Your team:** discussions, open questions, comments and members. Numbers above 99 show as "99+", as elsewhere in the app.

**Rules already in the project that shaped it**
- Muted discussions don't appear in the news.
- Typed text isn't thrown away: "Cancel" or leaving the page asks "Discard changes?" once something is typed.

**What I decided for you** (all easy to change)
- **Closed discussions:** they can appear in the news but have no "Reply", because nothing can be added to them. This needed an extra `closed` field in `news`, beyond the four you listed.
- **"Who wrote last":** the last person other than you. Your own replies don't remove or reorder an entry.
- **Drafts:** not counted for anyone, so the whole team sees the same numbers.
- **Muted discussions:** hidden from the news but still counted in the numbers.
- **Open questions:** closed discussions without an answer count too.
- **Replying:** one form is open at a time, and the other "Reply" buttons are disabled while you have typed text. A sent reply shows "Comment Created".

**Checks**
- **Tests:** all 191 pass, including the new API and page tests.
- **Test strength:** I broke 30 rules in the code one at a time, and a test failed each time.
- **Types and lint:** `yarn check-types` and `yarn lint` are clean.
- **Browser:** the existing end-to-end tests passed in Chromium, as did a temporary one for reading news and replying, which I removed afterwards.
- **Spec graph:** `ursus check --strict` and `ursus sync` report no problems.

The work log is at `/work/handoff/worklog.md`.
