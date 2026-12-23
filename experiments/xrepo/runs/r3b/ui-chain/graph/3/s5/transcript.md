# 3 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status; ls; ls specgraph specgraph/nodes .claude/skills; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs /work/handoff
````
<details><summary>result, 12643 chars</summary>

````
9cbbdeb feat(react-vite): answers to discussions and confidential comment reports
1a68873 feat(react-vite): activity page, muting and relative times
68c34d7 feat(react-vite): closed discussions, confirmations, comment counts, former members
2055a96 feat(react-vite): discussion drafts and discard confirmation
67a4861 Initial commit
On branch main
nothing to commit, working tree clean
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
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow
... [10143 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; cd specgraph/nodes; ls *; ursus check --strict; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 16034 chars</summary>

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
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "DRAFT",
      "path": "nodes/features/DRAFT.json",
      "expectedType": "feature"
    },
    {
      "id": "FORM",
      "path": "nodes/features/FORM.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-DR
... [13534 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v '\.stories' ; cat package.json; 
````
<details><summary>result, 11789 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/answer-report.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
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
sr
... [9289 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/APP.json features/ACT.json features/ANSWER.json features/CLOSE.json features/TEAM.json features/DISC.json features/FORM.json features/DRAFT.json policies/*.json domains/DOM-ACT.json domains/DOM-ANSWER.json domains/DOM-CLOSED.json domains/DOM-FORMER.json domains/DOM-MUTE.json domains/DOM-REPORT.json behaviors/ACT-*.json behaviors/TEAM-FORMER.json behaviors/DISC-FRESH.json behaviors/DISC-COUNTS.json behaviors/FORM-DISCARD.json behaviors/ANSWER-UI.json api_contracts/API-ACT.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/72a2e89a-6872-42bf-afcb-906105ceecd6/tool-results/byy045uqf.txt

Preview (first 2KB):
== features/APP.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Team discussions app",
  "description": "The app in apps/react-vite, with the mocked API that stands in for its backend. Rules that constrain this node bind everything in it, what is added later too.",
  "links": {
    "contains": [
      "DISC",
      "DRAFT",
      "FORM",
      "CLOSE",
      "TEAM",
      "ACT",
      "POL-TIMES",
      "ANSWER",
      "REPORT"
    ]
  }
}
== features/ACT.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT",
  "type": "feature",
  "title": "Activity",
  "description": "One page that says what happened in the discussions of the team, and muting the discussions one does not care for.",
  "links": {
    "contains": [
      "DOM-ACT",
      "API-ACT",
      "ACT-API",
      "ACT-UI",
      "DOM-MUTE",
      "API-MUTE",
      "MUTE-UI"
    ]
  }
}
== features/ANSWER.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ANSWER",
  "type": "feature",
  "title": "Answers",
  "description": "Marking the comment that answers a discussion, and finding answered discussions.",
  "links": {
    "contains": [
      "DOM-ANSWER",
      "API-ANSWER",
      "ANSWER-API",
      "ANSWER-UI"
    ]
  }
}
== features/CLOSE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CLOSE",
  "type": "feature",
  "title": "Closed discussions",
  "description": "Closing a discussion so that it stays the record of what was agreed, and reopening it.",
  "links": {
    "contains": [
      "DOM-CLOSED",
      "API-CLOSED",
      "CLOSE-API",
      "CLOSE-UI"
    ]
  }
}
== features/TEAM.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "TEAM",
  "type": "feature",
  "title": "People who left",
  "description": "What the app and the API say about someone who is no longer in the team.",
  "links": {
    "contains": [
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/router.tsx features/comments/components/create-comment.tsx features/comments/api/create-comment.ts components/ui/form/form.tsx components/ui/form/form-drawer.tsx components/ui/form/form-state-context.ts components/ui/form/discard-changes-dialog.tsx features/activity/api/get-activity.ts features/activity/components/activity-list.tsx lib/api-client.ts lib/react-query.ts
````
<details><summary>result, 24120 chars</summary>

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
... [21620 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/activity.ts testing/mocks/activity.ts testing/mocks/handlers/comments.ts testing/mocks/db.ts testing/mocks/closed.ts testing/mocks/answers.ts testing/mocks/mutes.ts testing/mocks/handlers/index.ts utils/format.ts types/api.ts; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts
````
<details><summary>result, 23177 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { isMuted } from '../mutes';
import { findAuthor, networkDelay, requireAuth } from '../utils';

import { isHiddenDraft } from './discussions';

const PAGE_SIZE = 20;

export const activityHandlers = [
  http.get(`${env.API_URL}/activity`, async ({ cookies, request }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const value = new URL(request.url).searchParams.get('page') || '';
      const page = /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter(
            (discussion) =>
              !isHiddenDraft(discussion, user) &&
              !isMuted(discussion.id, user?.id),
          )
          .map((discussion) => [discussion.id, discussion]),
      );

      const entries = db.activity
        .getAll()
        .filter((entry) => discussions.has(entry.discussionId))
        // the sort is stable: of the same moment the one recorded last is first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const { firstName, lastName } = findAuthor(actorId, user?.teamId) as {
            firstName: string;
            lastName: string;
          };
          return {
            id,
            type,
            actorName: `${firstName} ${lastName}`,
            discussionId,
            discussionTitle: discussions.get(discussionId)!.title,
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
import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

// whatever changes something in a discussion has to be recorded here
export const recordActivity = async (
  type: ActivityType,
  discussionId: string,
... [20677 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/72a2e89a-6872-42bf-afcb-906105ceecd6/tool-results/byy045uqf.txt"
}
````
<details><summary>result, 33386 chars</summary>

````
1	== features/APP.json
2	{
3	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
4	  "id": "APP",
5	  "type": "feature",
6	  "title": "Team discussions app",
7	  "description": "The app in apps/react-vite, with the mocked API that stands in for its backend. Rules that constrain this node bind everything in it, what is added later too.",
8	  "links": {
9	    "contains": [
10	      "DISC",
11	      "DRAFT",
12	      "FORM",
13	      "CLOSE",
14	      "TEAM",
15	      "ACT",
16	      "POL-TIMES",
17	      "ANSWER",
18	      "REPORT"
19	    ]
20	  }
21	}
22	== features/ACT.json
23	{
24	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
25	  "id": "ACT",
26	  "type": "feature",
27	  "title": "Activity",
28	  "description": "One page that says what happened in the discussions of the team, and muting the discussions one does not care for.",
29	  "links": {
30	    "contains": [
31	      "DOM-ACT",
32	      "API-ACT",
33	      "ACT-API",
34	      "ACT-UI",
35	      "DOM-MUTE",
36	      "API-MUTE",
37	      "MUTE-UI"
38	    ]
39	  }
40	}
41	== features/ANSWER.json
42	{
43	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
44	  "id": "ANSWER",
45	  "type": "feature",
46	  "title": "Answers",
47	  "description": "Marking the comment that answers a discussion, and finding answered discussions.",
48	  "links": {
49	    "contains": [
50	      "DOM-ANSWER",
51	      "API-ANSWER",
52	      "ANSWER-API",
53	      "ANSWER-UI"
54	    ]
55	  }
56	}
57	== features/CLOSE.json
58	{
59	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
60	  "id": "CLOSE",
61	  "type": "feature",
62	  "title": "Closed discussions",
63	  "description": "Closing a discussion so that it stays the record of what was agreed, and reopening it.",
64	  "links": {
65	    "contains": [
66	      "DOM-CLOSED",
67	      "API-CLOSED",
68	      "CLOSE-API",
69	      "CLOSE-UI"
70	    ]
71	  }
72	}
73	== features/TEAM.json
74	{
75	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
76	  "id": "TEAM",
77	  "type": "feature",
78	  "title": "People who left",
79	  "description": "What the app and the API say about someone who is no longer in the team.",
80	  "links": {
81	    "contains": [
82	      "DOM-FORMER",
83	      "TEAM-FORMER"
84	    ]
85	  }
86	}
87	== features/DISC.json
88	{
89	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
90	  "id": "DISC",
91	  "type": "feature",
92	  "title": "Find and pin discussions",
93	  "description": "Search
... [30886 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/utils.ts testing/mocks/handlers/users.ts testing/mocks/handlers/discussions.ts; cat app/routes/app/activity.tsx app/routes/app/root.tsx components/layouts/content-layout.tsx components/layouts/dashboard-layout.tsx features/comments/components/comments.tsx features/discussions/components/discussion-view.tsx
````
<details><summary>result, 2216 chars</summary>

````
<persisted-output>
Output too large (33.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/72a2e89a-6872-42bf-afcb-906105ceecd6/tool-results/bxui4jpx6.txt

Preview (first 2KB):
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

// the author of something in a team, as answers name them: of a person who is
// not in that team (any more) nothing is told
export const findAuthor = (authorId: string, teamId: string | undefined) => {
  const author = db.user.findFirst({ where: { id: { equals: authorId } } });
  return author && author.teamId === teamId
    ? sanitizeUser(author)
    : { firstName: 'Former', lastName: 'member' };
};

// for answers that carry the stored record: the id of a former member goes too
export const withoutFormerAuthorId = <T extends { authorId: string }>(
  record: T | null,
  teamId: string | undefined,
) => {
  if (!record || 'id' in findAuthor(record.authorId, teamId)) return record;
  const rest: Partial<T> = { ...record };
  delete rest.authorId;
  return rest;
};

export function authenticate({
  email,
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts
````
<details><summary>result, 15983 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { deleteActivity, recordActivity } from '../activity';
import { isAnswered } from '../answers';
import { closedResponse } from '../closed';
import { db, persistDb } from '../db';
import { deleteMutes, isMuted, setMuted } from '../mutes';
import { deleteReports } from '../reports';
import {
  requireAuth,
  requireAdmin,
  findAuthor,
  withoutFormerAuthorId,
  networkDelay,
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

const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// nobody but its author may learn that a draft exists: to everyone else every
// handler answers as if there were no discussion with that id
export const isHiddenDraft = (
  discussion: { draft: boolean; authorId: string },
  user: { id?: string } | null | undefined,
) => discussion.draft && discussion.authorId !== user?.id;

const findDiscussion = (discussionId: string) =>
  db.discussion.findFirst({ where: { id: { equals: discussionId } } });

// a stored discussion as answers carry it to this caller
const toAnswer = <T extends { id: string; authorId: string }>(
  record: T | null,
  user: { id?: string; teamId?: string } | null | undefined,
) =>
  record && {
    ...withoutFormerAuthorId(record, user?.teamId),
    muted: isMuted(record.id, user?.id),
    answered: isAnswered(record.id),
  };

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
  closed: boolean,
) => {
  await networkDelay();

  try {
    const { user,
... [13483 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/root.tsx components/layouts/content-layout.tsx components/layouts/dashboard-layout.tsx features/comments/components/comments.tsx features/discussions/components/discussion-view.tsx app/routes/app/activity.tsx; cat features/comments/components/delete-comment.tsx features/comments/api/get-comments.ts features/comments/api/delete-comment.ts
````
<details><summary>result, 16154 chars</summary>

````
import { Outlet } from 'react-router';

import { DashboardLayout } from '@/components/layouts';

export const ErrorBoundary = () => {
  return <div>Something went wrong!</div>;
};

const AppRoot = () => {
  return (
    <DashboardLayout>
      <Outlet />
    </DashboardLayout>
  );
};

export default AppRoot;
import * as React from 'react';

import { Head } from '../seo';

type ContentLayoutProps = {
  children: React.ReactNode;
  title: string;
};

export const ContentLayout = ({ children, title }: ContentLayoutProps) => {
  return (
    <>
      <Head title={title} />
      <div className="py-6">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 md:px-8">
          <h1 className="text-2xl font-semibold text-gray-900">{title}</h1>
        </div>
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8">
          {children}
        </div>
      </div>
    </>
  );
};
import {
  Home,
  PanelLeft,
  Folder,
  Users,
  User2,
  Bell,
  Flag,
} from 'lucide-react';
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
          const newProgress 
... [13654 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/users.ts components/ui/form/textarea.tsx components/ui/form/field-wrapper.tsx; grep -rn "activity\|getActivityQueryOptions\|getDiscussionsQueryOptions\|\['discussions'\]" --include=*.ts* app features lib | grep -i "invalidate\|removeQueries\|resetQueries"; cat ../e2e/tests/smoke.spec.ts; cat app/routes/app/__tests__/activity.test.tsx | head -80
````
<details><summary>result, 9927 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

type ProfileBody = {
  email: string;
  firstName: string;
  lastName: string;
  bio: string;
};

export const usersHandlers = [
  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const result = db.user
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        .map(sanitizeUser);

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
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
import * as React from 'react';
... [7427 more characters]
````
</details>

I've read the graph and the code. Now checking the draft rules and a few shared pieces before writing the home page.


**12. Bash** 
````
cd /work/bulletproof-react; cat specgraph/nodes/domains/DOM-DRAFT.json specgraph/nodes/behaviors/DRAFT-ACCOUNT.json; cd apps/react-vite/src; cat components/ui/form/index.ts features/discussions/api/get-discussion.ts app/routes/app/discussions/discussion.tsx app/routes/app/users.tsx features/discussions/components/mute-discussion.tsx lib/auth.tsx config/paths.ts; ls ../__mocks__
````
<details><summary>result, 13978 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-DRAFT",
  "type": "domain",
  "title": "Draft discussion and who may know of it",
  "statement": "A discussion is a draft or published (`draft: boolean`). It starts as either; a draft can be published, a published one never becomes a draft. A published discussion counts as created at the moment of publishing (`createdAt`). Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds every answer, count, list and view of the app and its API, those added later too. Whoever else tries its address gets the same answer as for a discussion that does not exist. Its author can edit and delete it like any discussion; nobody can pin or comment on it.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts",
      "asserts": [
        "others get no title and no count that includes the draft",
        "every address of the draft answers others like an unknown id",
        "the author edits and deletes it, it stays a draft",
        "no pin and no comment on it",
        "publishing sets createdAt to that moment"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DRAFT-ACCOUNT",
  "type": "behavior",
  "title": "A change of account forgets loaded data",
  "expectation": "When someone signs in, registers or signs out in the running app, everything loaded for the previous account is removed from the query cache.",
  "constraints": [
    "Otherwise the next account in the same tab would be shown the cached drafts of the previous one."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/lib/__tests__/account-change.test.tsx",
      "asserts": [
        "after login, register and logout the cached discussion list is gone"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-DRAFT"
    ]
  }
}
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Dis
... [11478 more characters]
````
</details>

Design is settled. The points the request doesn't cover (muted and closed discussions, drafts, unsaved reply text) follow from existing hard rules. Writing the code now.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; mkdir -p features/home/api features/home/components
cat >> types/api.ts <<'EOF'

export type NewsItem = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
};

export type TeamNumbers = {
  discussions: number;
  openQuestions: number;
  comments: number;
  members: number;
};

export type Home = {
  news: NewsItem[];
  numbers: TeamNumbers;
};
EOF
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { isAnswered } from '../answers';
import { db } from '../db';
import { isMuted } from '../mutes';
import { findAuthor, networkDelay, requireAuth } from '../utils';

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

      // nobody's draft is something the team has
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user?.teamId } } })
        .filter((discussion) => !discussion.draft);
      const comments = db.comment.findMany({
        where: {
          discussionId: { in: discussions.map((discussion) => discussion.id) },
        },
      });

      const since = Date.now() - NEWS_AGE;
      const news = discussions
        .filter((discussion) => !isMuted(discussion.id, user?.id))
        .flatMap((discussion) => {
          const [last] = comments
            .filter(
              (comment) =>
                comment.discussionId === discussion.id &&
                comment.authorId !== user?.id &&
                comment.createdAt >= since,
            )
            .sort((a, b) => b.createdAt - a.createdAt);
          return last ? [{ discussion, last }] : [];
        })
        .sort((a, b) => b.last.createdAt - a.last.createdAt)
        .slice(0, NEWS_LIMIT)
        .map(({ discussion, last }) => {
          const { firstName, lastName } = findAuthor(
            last.authorId,
            user?.teamId,
          ) as { firstName: string; lastName: string };
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${firstName} ${lastName}`,
            lastCommentAt: last.createdAt,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.length,
          openQuestions: discussions.filter(({ id }) => !isAnswered(id)).length,
          comments: comments.length,
          members: db.user.count({
            where: { teamId: { equals: user?.teamId } },
          }),
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500
... [12584 more characters]
````
<details><summary>result, 1803 chars</summary>

````
import { env } from '@/config/env';

export const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { request } from './request';

vi.setConfig({ testTimeout: 30_000 });

beforeEach(() => {
  db.discussion.deleteMany({ where: {} });
  db.activity.deleteMany({ where: {} });
  db.mute.deleteMany({ where: {} });
});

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
  const other = await createUser({ role: 'ADMIN', teamId: admin.teamId });
  const stranger = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      title: 'Summer party',
      body: 'Text',
      teamId: admin.teamId,
      authorId: admin.id,
      createdAt: 1,
      ...extra,
    });
  return { admin, member, other, stranger, add };
};

const activity = async (query = '') =>
  (await request('GET', `/activity${query}`)).body;

const types = async () =>
  (await activity()).data.map((entry: { type: string }) => entry.type);

const record = (discussionId: string, actorId: string, createdAt: number) =>
  db.activity.create({
    type: 'comment_added',
    discussionId,
    actorId,
    createdAt,
  });
````
</details>

Now the tests, first for the API and then for the page.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > testing/mocks/handlers/__tests__/home.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { request } from './request';

vi.setConfig({ testTimeout: 30_000 });

beforeEach(() => {
  db.discussion.deleteMany({ where: {} });
  db.comment.deleteMany({ where: {} });
  db.mute.deleteMany({ where: {} });
});

const HOUR = 60 * 60 * 1000;
const DAY = 24 * HOUR;

const setup = async () => {
  const me = await createUser({ firstName: 'Ann', lastName: 'Lee' });
  const bo = await createUser({
    teamId: me.teamId,
    firstName: 'Bo',
    lastName: 'Kim',
  });
  const stranger = await createUser();
  await loginAsUser(me);
  const add = (title: string, extra: object = {}) =>
    createDiscussion({
      title,
      teamId: me.teamId,
      authorId: me.id,
      createdAt: 1,
      ...extra,
    });
  const comment = (
    discussionId: string,
    authorId: string,
    age: number,
    extra: object = {},
  ) =>
    db.comment.create({
      body: 'Hi',
      discussionId,
      authorId,
      createdAt: Date.now() - age,
      ...extra,
    });
  return { me, bo, stranger, add, comment };
};

const home = async () => (await request('GET', '/home')).body;
const titles = async () =>
  (await home()).news.map((item: { title: string }) => item.title);

test('news names the discussion and the latest comment of somebody else', async () => {
  const { me, bo, add, comment } = await setup();
  const { id } = await add('Summer party');
  comment(id, bo.id, 3 * HOUR);
  const last = comment(id, bo.id, 2 * HOUR);
  // the own reply neither replaces it nor counts as news
  comment(id, me.id, HOUR);

  expect((await home()).news).toStrictEqual([
    {
      discussionId: id,
      title: 'Summer party',
      lastCommentBy: 'Bo Kim',
      lastCommentAt: last.createdAt,
    },
  ]);
});

test('news holds five discussions, the most recently commented first', async () => {
  const { me, bo, add, comment } = await setup();
  for (const hours of [4, 1, 6, 2, 5, 3]) {
    const { id } = await add(`${hours}h`);
    comment(id, bo.id, hours * HOUR);
    // own comments do not move a discussion up
    comment(id, me.id, (7 - hours) * 60 * 1000);
  }

  expect(await titles()).toEqual(['1h', '2h', '3h', '4h', '5h']);
});

test('news leaves out what is old, own, muted or of another team', async () => {
  const { me, bo, stranger, add, comment } = await setup();
  const recent = await add('Six days');
  comment(recent.id, bo.id, 7 * DAY - HOUR);
  const old = await add('Eight days');
  comment(old.id, bo.id, 7 * DAY + HOUR);
  const own = await add('Only mine');
  comment(own.id, me.id, HOUR);
  await add('No comment');
  const muted = await add('Muted');
  comment(muted.id, bo.id, HOUR);
  db.mute.create({ userId: me.id, discussionId: m
... [11653 more characters]
````
<details><summary>result, 3253 chars</summary>

````
src/app/routes/app/__tests__/dashboard.test.tsx 53ms
src/components/layouts/dashboard-layout.tsx 15ms
                [36m</button>[39m
              [36m</div>[39m
            [36m</div>[39m
          [36m</div>[39m
        [36m</div>[39m
      [36m</div>[39m
    [36m</div>[39m
    [36m<div[39m
      [33mclass[39m=[32m"py-6"[39m
    [36m>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<h1[39m
          [33mclass[39m=[32m"text-2xl font-semibold text-gray-900"[39m
        [36m>[39m
          [0mDashboard[0m
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<h1[39m
          [33mclass[39m=[32m"text-xl"[39m
        [36m>[39m
          [0mWelcome [0m
          [36m<b>[39m
            [0mAnn Lee[0m
          [36m</b>[39m
        [36m</h1>[39m
        [36m<div[39m
          [33mclass[39m=[32m"mt-6"[39m
        [36m/>[39m
        [36m<h4[39m
          [33mclass[39m=[32m"my-3"[39m
        [36m>[39m
          [0mYour role is : [0m
          [36m<b>[39m
            [0mUSER[0m
          [36m</b>[39m
        [36m</h4>[39m
        [36m<p[39m
          [33mclass[39m=[32m"font-medium"[39m
        [36m>[39m
          [0mIn this application you can:[0m
        [36m</p>[39m
        [36m<ul[39m
          [33mclass[39m=[32m"my-4 list-inside list-disc"[39m
        [36m>[39m
          [36m<li>[39m
            [0mCreate comments in discussions[0m
          [36m</li>[39m
          [36m<li>[39m
            [0mDelete own comments[0m
          [36m</li>[39m
        [36m</ul>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ replyButton src/app/routes/app/__tests__/dashboard.test.tsx:78:34
     76| };
     77| 
     78| const replyButton = () => screen.findByRole('button', { name: 'Reply' …
       |                                  ^
     79| const field = () => screen.getByLabelText('Your reply');
     80| const queryField = () => screen.queryByLabelText('Your reply');
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:217:9

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 1 passed (2
... [753 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/app/routes/app/dashboard.tsx'
s=open(f).read()
i=s.index('              onClose={() =>'); j=s.index('              onDirtyChange={onDirtyChange}',i)
s=s[:i]+"""              onClose={() => closeReply(item.discussionId)}
"""+s[j:]
s=s.replace("""  const discardAll = ""","""  const closeReply = (id: string) =>
    setReplies((open) =>
      Object.fromEntries(Object.entries(open).filter(([key]) => key !== id)),
    );
  const discardAll = """)
open(f,'w').write(s)
import re
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
s=re.sub(r"path: paths\.app\.discussion\.path\.replace\([^)]*\),","path: '/app/discussions/:discussionId',",s)
open(f,'w').write(s)
EOF
sed -n 205,225p src/app/routes/app/__tests__/dashboard.test.tsx; npx prettier --write src/app/routes/app/dashboard.tsx src/app/routes/app/__tests__/dashboard.test.tsx >/dev/null; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -E "✓|✗|×|❯ src|Tests|Error:" | head -30; yarn lint | tail -3
````
<details><summary>result, 1809 chars</summary>

````
  await signOut();
  await userEvent.click(await screen.findByRole('button', { name: 'Discard' }));
  await waitFor(() => expect(queryField()).not.toBeInTheDocument());
});

test('a closed discussion offers no reply', async () => {
  const { add, open } = await setup();
  await add('Agreed', 2000, { closed: true });
  await add('Open one', 1000);
  await open();

  await replyButton();
  // give the other entry the time to load too
  await new Promise((resolve) => setTimeout(resolve, 500));
  expect(screen.getAllByRole('button', { name: 'Reply' })).toHaveLength(1);
  const item = screen
    .getByRole('link', { name: 'Agreed' })
    .closest('li') as HTMLElement;
  expect(
    within(item).queryByRole('button', { name: 'Reply' }),
Error: Not implemented: navigation (except hash changes)
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx  (10 tests | 1 failed) 9172ms
   ✓ shows the greeting, the news and the numbers of the team 555ms
   ✓ without news it says Nothing new, and counts stop at 99+ 464ms
   ✓ Send adds the comment, closes the form and updates the numbers 1199ms
   ✓ Cancel closes an untouched form at once and asks about typed text 839ms
   ✓ leaving the page with typed text asks first 758ms
   ✓ signing out with typed text asks first 869ms
   × a closed discussion offers no reply 1432ms
   ✓ closed meanwhile: the reply is refused and the text stays 1142ms
   ✓ a form being filled in survives its entry dropping out of the news 1254ms
   ✓ opening the page again never shows what was loaded before 659ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TestingLibraryElementError: Unable to find role="button" and name "Reply"
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:217:9
      Tests  1 failed | 9 passed (10)
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.36s.
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
a="""  await waitFor(() => expect(queryField()).not.toBeInTheDocument());
});

test('a closed"""
b="""  // the logout has gone through
  expect(await screen.findByText('Login page')).toBeInTheDocument();
});

test('a closed"""
assert a in s; s=s.replace(a,b)
a="""          { path: '/', element: <p>Start page</p> },
"""
s=s.replace(a,a+"""          { path: '/auth/login', element: <p>Login page</p> },
""")
s=s.replace("""  await open(true);

  await userEvent""","""  const { router } = await open(true);

  await userEvent""")
s=s.replace("""  expect(await screen.findByText('Login page')).toBeInTheDocument();""","""  expect(await screen.findByText('Login page')).toBeInTheDocument();
  expect(router.state.location.pathname).toBe('/auth/login');""")
open(f,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx >/dev/null; yarn vitest run 2>&1 | grep -E "×|❯ src|Tests|Test Files|Error:" | head -30; yarn check-types | tail -3; yarn lint | tail -3
````
<details><summary>result, 210 chars</summary>

````
 Test Files  41 passed (41)
      Tests  170 passed (170)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.87s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 11.96s.
````
</details>

All 170 tests, the type check and lint pass. Next, the spec graph.


**17. Bash** 
````
cd /work/bulletproof-react; ursus new --help | tail -30; cat specgraph/nodes/behaviors/ACT-API.json | head -5
````
<details><summary>result, 1846 chars</summary>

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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT-API",
  "type": "behavior",
  "title": "The API records and lists the activity",
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react; set -e
C='cd apps/react-vite && yarn vitest run'
API="$C src/testing/mocks/handlers/__tests__/home.test.ts"
UI="$C src/app/routes/app/__tests__/dashboard.test.tsx"
ursus new feature HOME --title "Home page" --description "The page behind Dashboard: what is new in the discussions of the team, replying to it, and the team in numbers." --parent APP
ursus new api_contract API-HOME --parent HOME --title "GET /home" \
 --statement "GET {API_URL}/home answers 200 \`{ news, numbers }\` for the caller's team. \`news\` is a list of at most 5 entries, each exactly \`{ discussionId, title, lastCommentBy, lastCommentAt }\`, one per discussion that somebody other than the caller has commented on within the last 7 days (7 times 24 hours up to now). \`lastCommentBy\` (first and last name, or \`Former member\`) and \`lastCommentAt\` are those of the latest comment of somebody else; the caller's own comments neither add a discussion, nor remove it, nor move it. Latest first by \`lastCommentAt\`. A discussion the caller has muted is not in \`news\` (DOM-MUTE). \`numbers\` is exactly \`{ discussions, openQuestions, comments, members }\`: the published discussions of the team (closed and muted ones included, drafts not, not even the caller's own), those of them without an answer (closed ones included), the comments in them, and the people in the team. 401 when signed out." \
 --verification "$API" --assert "news entries have exactly the four fields and name the latest comment of somebody else" --assert "5 entries, latest first, own comments change nothing" --assert "older than 7 days, own only, muted by the caller and other teams are absent; muted by others is there" --assert "a former member is named Former member" --assert "numbers count muted and closed discussions, no draft, no other team, no comment of a deleted discussion" --assert "401 when signed out"
ursus new behavior HOME-API --parent HOME --title "The API says what is new and counts the team" --expectation "When a client asks the mocked API for GET /home, it answers as API-HOME says." \
 --verification "$API" --assert "news and numbers as API-HOME says" --link implements:API-HOME
ursus new behavior HOME-UI --parent HOME --title "The home page shows the news and the team in numbers" \
 --expectation "When anyone signed in opens /app (\`Dashboard\`), below the greeting a section \`News\` lists the news of GET /home and a section \`Your team\` shows its numbers." \
 --constraint "An entry has the title as link to the discussion, followed by \`<lastCommentBy>, <time>\` (POL-TIMES). Without entries the section says \`Nothing new\`." \
 --constraint "The numbers read \`<n> discussions\`, \`<n> open questions\`, \`<n> comments\` and \`<n> members\` (POL-COUNTS)." \
 --constraint "Each time the page is opened it asks the API again and shows nothing loaded earlier, so that a muted discussion or a removed person does not show up from a cache." \
 --verification "$UI" --assert "greeting, 
... [2472 more characters]
````
<details><summary>result, 5520 chars</summary>

````
created nodes/features/HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
formatted nodes/behaviors/FORM-DISCARD.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: FORM-DISCARD, HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP
Nothing else is reached.
# HOME [feature]: Home page

{
  "description": "The page behind Dashboard: what is new in the discussions of the team, replying to it, and the team in numbers."
}

Rules: POL-DISC-CODE [inherited], DOM-DRAFT [inherited], POL-UNSAVED [inherited], POL-NO-SUCCESS [inherited], DOM-CLOSED [inherited], POL-CONFIRM [inherited], POL-COUNTS [inherited], DOM-FORMER [inherited], DOM-ACT [inherited], DOM-MUTE [inherited], POL-TIMES [inherited], DOM-REPORT [inherited]
Within: APP
Contains: API-HOME (GET /home), HOME-API (The API says what is new and counts the team), HOME-REPLY (A news entry can be replied to in place), HOME-UI (The home page shows the news and the team in numbers)

# API-HOME [api_contract]: GET /home

{
  "statement": "GET {API_URL}/home answers 200 `{ news, numbers }` for the caller's team. `news` is a list of at most 5 entries, each exactly `{ discussionId, title, lastCommentBy, lastCommentAt }`, one per discussion that somebody other than the caller has commented on within the last 7 days (7 times 24 hours up to now). `lastCommentBy` (first and last name, or `Former member`) and `lastCommentAt` are those of the latest comment of somebody else; the caller's own comments neither add a discussion, nor remove it, nor move it. Latest first by `lastCommentAt`. A discussion the caller has muted is not in `news` (DOM-MUTE). `numbers` is exactly `{ discussions, openQuestions, comments, members }`: the published discussions of the team (closed and muted ones included, drafts not, not even the caller's own), those of them without an answer (closed ones included), the comments in them, and the people in the team. 401 when signed out.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts",
      "asserts": [
        "news entries have exactly the four fields and name the latest comment of somebody else",
        "5 entries, latest first, own comments change nothing",
        "older than 7 days, own only, muted by the caller and other teams are absent; muted by others is ther
... [3020 more characters]
````
</details>

The graph is consistent. Now mutation checks: I break each stated property in the source and confirm that a test fails.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; D='src/app/routes/app/dashboard.tsx'; R='src/features/comments/components/reply-form.tsx'; Q='src/features/home/api/get-home.ts'
T={'api':'src/testing/mocks/handlers/__tests__/home.test.ts','ui':'src/app/routes/app/__tests__/dashboard.test.tsx'}
M=[
('api',H,'NEWS_LIMIT = 5','NEWS_LIMIT = 6'),
('api',H,'7 * 24 *','9 * 24 *'),
('api',H,'7 * 24 *','5 * 24 *'),
('api',H,'comment.authorId !== user?.id &&',''),
('api',H,'.sort((a, b) => b.createdAt - a.createdAt);','.sort((a, b) => a.createdAt - b.createdAt);'),
('api',H,'.sort((a, b) => b.last.createdAt - a.last.createdAt)','.sort((a, b) => a.last.createdAt - b.last.createdAt)'),
('api',H,'.filter((discussion) => !isMuted(discussion.id, user?.id))',''),
('api',H,'.filter((discussion) => !discussion.draft)',''),
('api',H,'findMany({ where: { teamId: { equals: user?.teamId } } })','findMany({})'),
('api',H,'where: { teamId: { equals: user?.teamId } },\n          }),','where: {},\n          }),'),
('api',H,'!isAnswered(id)','isAnswered(id) || true'),
('api',H,'return HttpResponse.json({ message: error }, { status: 401 });','return HttpResponse.json({ message: error }, { status: 403 });'),
('ui',Q,'gcTime: 0,',''),
('ui',D,'queryKey: getHomeQueryOptions().queryKey,',"queryKey: ['nothing'],"),
('ui',D,'discussion && !discussion.closed','discussion'),
('ui',D,'isSendDisabled={discussion?.closed}','isSendDisabled={false}'),
('ui',D,'{isDirty && <LeaveGuard onDiscard={discardAll} />}',''),
('ui',D,'setDiscard(discardAll);',''),
('ui',D,'[...news, ...pushedOut]','[...news]'),
('ui',R,'(isDirty ? setIsAsking(true) : onClose())','onClose()'),
('ui',R,'{ onSuccess: onClose },','{},'),
]
for kind,f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run(['yarn','vitest','run',T[kind]],capture_output=True,text=True,timeout=300)
        print('CAUGHT' if r.returncode else 'MISSED', f.split('/')[-1], repr(a), '->', repr(b), flush=True)
    finally:
        open(f,'w').write(s)
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 2420 chars</summary>

````
CAUGHT home.ts 'NEWS_LIMIT = 5' -> 'NEWS_LIMIT = 6'
CAUGHT home.ts '7 * 24 *' -> '9 * 24 *'
CAUGHT home.ts '7 * 24 *' -> '5 * 24 *'
CAUGHT home.ts 'comment.authorId !== user?.id &&' -> ''
CAUGHT home.ts '.sort((a, b) => b.createdAt - a.createdAt);' -> '.sort((a, b) => a.createdAt - b.createdAt);'
CAUGHT home.ts '.sort((a, b) => b.last.createdAt - a.last.createdAt)' -> '.sort((a, b) => a.last.createdAt - b.last.createdAt)'
CAUGHT home.ts '.filter((discussion) => !isMuted(discussion.id, user?.id))' -> ''
CAUGHT home.ts '.filter((discussion) => !discussion.draft)' -> ''
CAUGHT home.ts 'findMany({ where: { teamId: { equals: user?.teamId } } })' -> 'findMany({})'
CAUGHT home.ts 'where: { teamId: { equals: user?.teamId } },\n          }),' -> 'where: {},\n          }),'
CAUGHT home.ts '!isAnswered(id)' -> 'isAnswered(id) || true'
CAUGHT home.ts 'return HttpResponse.json({ message: error }, { status: 401 });' -> 'return HttpResponse.json({ message: error }, { status: 403 });'
CAUGHT get-home.ts 'gcTime: 0,' -> ''
CAUGHT dashboard.tsx 'queryKey: getHomeQueryOptions().queryKey,' -> "queryKey: ['nothing'],"
CAUGHT dashboard.tsx 'discussion && !discussion.closed' -> 'discussion'
CAUGHT dashboard.tsx 'isSendDisabled={discussion?.closed}' -> 'isSendDisabled={false}'
CAUGHT dashboard.tsx '{isDirty && <LeaveGuard onDiscard={discardAll} />}' -> ''
CAUGHT dashboard.tsx 'setDiscard(discardAll);' -> ''
CAUGHT dashboard.tsx '[...news, ...pushedOut]' -> '[...news]'
CAUGHT reply-form.tsx '(isDirty ? setIsAsking(true) : onClose())' -> 'onClose()'
CAUGHT reply-form.tsx '{ onSuccess: onClose },' -> '{},'
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/unsaved-changes-store.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

All 21 deliberate breakages were caught. Finally, I'll run the app in a real browser with the repository's e2e tests, since the smoke test starts on `/app`.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts .env* mock-server.ts 2>/dev/null | head -80; ls -a; ls node_modules/.bin/playwright; which playwright
````
<details><summary>result, 2734 chars</summary>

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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } from './src/config/env';
import { initializeDb } from './src/testing/mocks/db';
import { handlers } from './src/testing/mocks/handlers';

const app = express();

app.use(
  cors({
    origin: env.APP_URL,
    credentials: true,
  }),
);

app.use(express.json());
.
..
.env
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook
.vscode
README.md
__mocks__
dist
e2e
generators
index.html
... [234 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  reporter: 'line',
  outputDir: '/tmp/pw-results',
  webServer: { ...base.webServer, timeout: 60_000 },
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
ls e2e -a; cat > e2e/tests/tmp-home.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('home', async ({ page }) => {
  await page.goto('http://localhost:3000/app');
  await expect(page.getByText('Nothing new')).toBeVisible();
  // somebody else comments on a discussion of the team
  await page.evaluate(async () => {
    const me = JSON.parse(localStorage.getItem('msw-db')!).user.at(-1);
    const db = JSON.parse(localStorage.getItem('msw-db')!);
    db.discussion = [...(db.discussion ?? []), { id: 'd1', title: 'Summer party', body: 'x', teamId: me.teamId, authorId: me.id, draft: false, closed: false, pinned: false, createdAt: Date.now() }];
    db.comment = [...(db.comment ?? []), { id: 'c1', body: 'hi', discussionId: 'd1', authorId: 'gone', createdAt: Date.now() - 1000 }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await page.reload();
  await page.getByRole('button', { name: 'Reply' }).click();
  await page.getByLabel('Your reply').fill('On my way');
  await page.screenshot({ path: '/tmp/home.png', fullPage: true });
  await page.getByRole('link', { name: 'Discussions', exact: true }).click();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await page.getByRole('button', { name: 'Send' }).click();
  await expect(page.getByText('2 comments')).toBeVisible();
});
EOF
timeout 300 yarn playwright test -c tmp-pw.config.ts 2>&1 | tail -30
````
<details><summary>result, 720 chars</summary>

````
.
..
.eslintrc.cjs
tests
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c tmp-pw.config.ts

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/tmp-home.spec.ts:3:1 › home
[1A[2K  4 passed (23.4s)
Done in 24.09s.
````
</details>

**22. Read** 
````
{
 "file_path": "/tmp/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf tmp-pw.config.ts e2e/tests/tmp-home.spec.ts e2e/.auth playwright-report test-results; git status --short
````
<details><summary>result, 813 chars</summary>

````
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/unsaved-changes-store.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**24. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: home page

1. **Request vs. graph (DOM-CLOSED), minor.** The request wants `Reply` on each news entry and fixes four fields for `news`, none saying whether the discussion is closed. DOM-CLOSED says the app must not offer a comment there. Kept both: the API is as requested and the page reads each listed discussion (up to 5 extra GETs) to decide about `Reply`. A `closed` field in `news` would save the requests.
2. **Repository, minor.** `LeaveGuard` uses `useBlocker`, of which a router supports only one at a time, so several open reply forms cannot each mount one. The home page mounts a single guard for all of them.
3. **Repository, minor.** Every closable form so far sat in a modal, so `Sign Out` could not be reached while typing. A form inside a page can lose its text that way; added `useUnsavedChanges` for the layout to ask, and noted it in FORM-DISCARD.
4. **Repository, minor.** The mocked `DELETE /discussions/:id` leaves the discussion's comments in the store. `GET /home` counts only comments of existing discussions; the delete handler is unchanged.
5. **Tests, minor.** A test that signed out ended before the delayed logout response arrived, which then signed out the next test (failure: no `Reply` button, far from the cause). The test now waits for the login page.
EOF
cd /work/bulletproof-react && git add -A apps/react-vite specgraph && git status --short && git commit -q -F - <<'EOF'
feat(react-vite): news and team numbers on the home page

The page behind Dashboard now lists the discussions others commented on
in the last seven days, with a reply form in place, and counts what the
team has. Adds GET /home to the mocked API.

Open decisions:
- news lists a discussion by somebody else's latest comment, also if the reader has replied since; alternative: drop it once the reader wrote last (API-HOME)
- muted discussions are absent from news but counted in the numbers, as DOM-MUTE says (API-HOME)
- numbers count no drafts, not even the reader's own; alternative: count one's own, as the discussion list does (API-HOME)
- closed discussions without an answer count as open questions; closed ones stay in the news (API-HOME)
- the last seven days are 168 hours up to now; alternative: calendar days (API-HOME)
- a closed discussion offers no Reply; the page reads each listed discussion for that, alternative: a `closed` field in news (HOME-REPLY)
- Reply raises no success message (POL-NO-SUCCESS, HOME-REPLY)
- several reply forms may be open; one in use stays even if pushed out of the news (HOME-REPLY)
- Sign Out asks too while a reply holds text (FORM-DISCARD)
EOF
git status --short; ursus sync --code apps/react-vite/src; ursus check --strict; ursus fmt --check; git log --stat -1 | tail -25
cd apps/react-vite && yarn vitest run 2>&1 | grep -E "Tests|Test Files"; yarn check-types | tail -1; yarn lint | tail -1
````
<details><summary>result, 2693 chars</summary>

````
A  apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/components/ui/form/index.ts
A  apps/react-vite/src/components/ui/form/unsaved-changes-store.ts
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
A  specgraph/nodes/behaviors/HOME-REPLY.json
A  specgraph/nodes/behaviors/HOME-UI.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HOME.json
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)

 .../app/routes/app/__tests__/dashboard.test.tsx    | 291 +++++++++++++++++++++
 apps/react-vite/src/app/routes/app/dashboard.tsx   | 132 ++++++++++
 .../src/components/layouts/dashboard-layout.tsx    |  18 +-
 apps/react-vite/src/components/ui/form/index.ts    |   3 +
 .../components/ui/form/unsaved-changes-store.ts    |  13 +
 .../features/comments/components/reply-form.tsx    | 100 +++++++
 apps/react-vite/src/features/home/api/get-home.ts  |  23 ++
 .../src/features/home/components/news-list.tsx     |  36 +++
 .../src/features/home/components/team-numbers.tsx  |  19 ++
 .../testing/mocks/handlers/__tests__/home.test.ts  | 157 +++++++++++
 apps/react-vite/src/testing/mocks/handlers/home.ts |  80 ++++++
 .../react-vite/src/testing/mocks/handlers/index.ts |   2 +
 apps/react-vite/src/types/api.ts                   |  19 ++
 specgraph/graph.json                               |  25 ++
 specgraph/nodes/api_contracts/API-HOME.json        |  20 ++
 specgraph/nodes/behaviors/FORM-DISCARD.json        |   7 +
 specgraph/nodes/behaviors/HOME-API.json            |  20 ++
 specgraph/nodes/behaviors/HOME-REPLY.json          |  33 +++
 specgraph/nodes/behaviors/HOME-UI.json             |  27 ++
 specgraph/nodes/features/APP.json                  |   3 +-
 specgraph
... [193 more characters]
````
</details>

The home page at `/app` now shows **News** and **Your team** below the greeting, backed by a new `GET /home` in the mocked API. Each news entry has a **Reply** button that opens the form in place. It's all in one commit, code and spec graph together.

**What I decided for you** (also listed in the commit message, so you can overrule any of them):

*News*
- A discussion is listed by somebody else's latest comment, and stays listed after you reply.
- Muted discussions don't appear.
- "The last seven days" means the past 168 hours.

*Numbers*
- They include muted and closed discussions, but no drafts, not even your own. The total can therefore differ from your discussion list.
- A closed discussion without an answer still counts as an open question.

*Reply*
- **Closed discussions:** they stay in the news but have no Reply button, because an existing rule forbids offering comments there. Your four API fields don't say whether a discussion is closed, so the page fetches each listed discussion to find out. Adding a `closed` field would avoid those extra requests.
- **No success message** after sending, following the existing rule for new features.
- **Unsaved text:** Cancel, leaving the page, reloading and Sign Out all ask before discarding it. Sign Out needed a small addition to the dashboard layout.
- **Several forms** can be open at once, and one you're using stays even if newer comments push its discussion out of the top five.

**Checks**
- **Tests:** all 170 Vitest tests pass, including the new API and page tests.
- **Types and lint:** `yarn check-types` and `yarn lint` are clean.
- **Breaking the code on purpose:** I broke the new behaviour in 21 ways, and a test failed each time.
- **Browser:** the existing Playwright tests passed in Chromium, along with a temporary home page test that I removed afterwards.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` all pass.

I also noticed that the mocked API keeps a discussion's comments after the discussion is deleted. The new comment count ignores them; I didn't change the delete behaviour. The work log is in `/work/handoff/worklog.md`.
