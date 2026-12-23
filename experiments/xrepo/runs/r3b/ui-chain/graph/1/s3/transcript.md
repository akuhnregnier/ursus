# 1 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . .claude/skills specgraph /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 12374 chars</summary>

````
db89b59 feat(react-vite): closed discussions, publish confirmation, comment counts, former members
64a4885 feat(react-vite): discussion drafts, discard-changes dialog
99af1c6 Initial commit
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
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code 
... [9874 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/node-types.md; cat specgraph/graph.json | head -80; ls specgraph/nodes | tr '\n' ' '; ursus --help
````
<details><summary>result, 21468 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once. If the code may lack some of what these depend on, `--basis` prints that in full too.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code, after looking for a way that satisfies both ([When a request meets a rule](#when-a-request-meets-a-rule)).
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## 
... [18968 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e vite.config.ts package.json | grep -v '\.svg$' | xargs wc -l
````
<details><summary>result, 8326 chars</summary>

````
     5 e2e/.eslintrc.cjs
    42 e2e/tests/auth.setup.ts
    17 e2e/tests/profile.spec.ts
    96 e2e/tests/smoke.spec.ts
   123 package.json
    10 src/app/index.tsx
    52 src/app/provider.tsx
    88 src/app/router.tsx
    53 src/app/routes/app/__tests__/former-member.test.tsx
    35 src/app/routes/app/dashboard.tsx
   145 src/app/routes/app/discussions/__tests__/discussion.test.tsx
   187 src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
    90 src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
   155 src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
    55 src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
   122 src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
    91 src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
    90 src/app/routes/app/discussions/__tests__/discussions-page.tsx
   110 src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
   231 src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
    65 src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
    99 src/app/routes/app/discussions/__tests__/discussions.test.tsx
    80 src/app/routes/app/discussions/discussion.tsx
    56 src/app/routes/app/discussions/discussions.tsx
    51 src/app/routes/app/profile.tsx
    17 src/app/routes/app/root.tsx
    30 src/app/routes/app/users.tsx
    28 src/app/routes/auth/login.tsx
    40 src/app/routes/auth/register.tsx
    88 src/app/routes/landing.tsx
    16 src/app/routes/not-found.tsx
    18 src/components/errors/main.tsx
    58 src/components/layouts/auth-layout.tsx
    24 src/components/layouts/content-layout.tsx
   205 src/components/layouts/dashboard-layout.tsx
     2 src/components/layouts/index.ts
    16 src/components/seo/__tests__/head.test.tsx
    20 src/components/seo/head.tsx
     1 src/components/seo/index.ts
    17 src/components/ui/button/button.stories.tsx
    76 src/components/ui/button/button.tsx
     1 src/components/ui/button/index.ts
    68 src/components/ui/dialog/__tests__/dialog.test.tsx
    37 src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
    33 src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
   103 src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
     1 src/components/ui/dialog/confirmation-dialog/index.ts
    63 src/components/ui/dialog/dialog.stories.tsx
   120 src/components/ui/dialog/dialog.
... [5826 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; for f in specgraph/nodes/*/*.json; do jq -c '{id,type,title,d:.description,e:.expectation,s:.statement,c:.constraints,l:.links}|with_entries(select(.value!=null))' $f; done
````
<details><summary>result, 27922 chars</summary>

````
{"id":"API-DISC-CLOSE","type":"api_contract","title":"Close and reopen endpoints, closed field","s":"PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the discussion, persisted like the other writes. Refusals leave the data unchanged and answer `{ message }`: 401 signed out; 403 non-admin; 404 `Discussion not found` when the caller cannot see the discussion in their team; 400 `Drafts cannot be closed` for closing the own draft (reopening it changes nothing). Repeating either succeeds and changes nothing. Every discussion in every answer has `closed`; stored data without it loads as open; POST and PATCH cannot set it. While closed, PATCH /discussions/:id, POST /comments for it and DELETE /comments/:id of one of its comments answer 409 `Discussion is closed`.","l":{"implements":["DOM-DISC-CLOSE"]}}
{"id":"API-DISC-DRAFT","type":"api_contract","title":"Draft field, publish endpoint and draft refusals","s":"POST {API_URL}/discussions takes `draft`: `true` creates a draft, `false` or absent a published discussion, any other value is 400 and creates nothing. PUT {API_URL}/discussions/:id/publish takes no body and answers 200 with the discussion, now `draft: false` and with `createdAt` set to the time of the request; on a published discussion it succeeds and changes nothing. It answers 401 when signed out, 403 for a non-admin and 404 `Discussion not found` otherwise when the caller cannot see the discussion. Every discussion in every answer has `draft`. For anyone but the author a draft is answered exactly like a missing id on every discussion endpoint and on POST /comments: 404 `Discussion not found` wherever the caller may make the request at all. PATCH, DELETE and POST /comments answer 404 for any id that is not a discussion the caller can see in their team. Pinning the own draft is 400 `Drafts cannot be pinned`; commenting on it is 400 `Drafts cannot be commented on`.","l":{"implements":["DOM-DISC-DRAFT"]}}
{"id":"API-DISC-LIST","type":"api_contract","title":"GET /discussions with search, sort and page","s":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` 
... [25422 more characters]
````
</details>

**5. Bash** 
````
cd src; cat testing/mocks/db.ts testing/mocks/handlers/{index,comments}.ts testing/mocks/utils.ts types/api.ts utils/format.ts utils/__tests__/format.test.ts config/paths.ts
````
<details><summary>result (error), 507 chars</summary>

````
Exit code 1
/bin/bash: line 1: cd: src: No such file or directory
cat: testing/mocks/db.ts: No such file or directory
cat: testing/mocks/handlers/index.ts: No such file or directory
cat: testing/mocks/handlers/comments.ts: No such file or directory
cat: testing/mocks/utils.ts: No such file or directory
cat: types/api.ts: No such file or directory
cat: utils/format.ts: No such file or directory
cat: utils/__tests__/format.test.ts: No such file or directory
cat: config/paths.ts: No such file or directory
````
</details>

**6. Bash** 
````
cd src; cat testing/mocks/handlers/{discussions,users}.ts; sed -n 1,80p testing/mocks/handlers/auth.ts
````
<details><summary>result (error), 273 chars</summary>

````
Exit code 2
/bin/bash: line 1: cd: src: No such file or directory
cat: testing/mocks/handlers/discussions.ts: No such file or directory
cat: testing/mocks/handlers/users.ts: No such file or directory
sed: can't read testing/mocks/handlers/auth.ts: No such file or directory
````
</details>

**7. Bash** 
````
cd src; cat app/router.tsx components/layouts/dashboard-layout.tsx app/routes/app/discussions/{discussion,discussions}.tsx features/discussions/api/{get-discussions,pin-discussion,get-discussion,delete-discussion}.ts
````
<details><summary>result (error), 637 chars</summary>

````
Exit code 1
/bin/bash: line 1: cd: src: No such file or directory
cat: app/router.tsx: No such file or directory
cat: components/layouts/dashboard-layout.tsx: No such file or directory
cat: app/routes/app/discussions/discussion.tsx: No such file or directory
cat: app/routes/app/discussions/discussions.tsx: No such file or directory
cat: features/discussions/api/get-discussions.ts: No such file or directory
cat: features/discussions/api/pin-discussion.ts: No such file or directory
cat: features/discussions/api/get-discussion.ts: No such file or directory
cat: features/discussions/api/delete-discussion.ts: No such file or directory
````
</details>

**8. Bash** 
````
cd src; cat features/discussions/components/{discussions-list,discussion-view,pin-discussion}.tsx features/comments/components/comments-list.tsx features/users/components/users-list.tsx features/comments/api/{create,delete}-comment.ts; grep -rn "formatDate\|createdAt\|toLocale\|new Date\|dayjs\|date-fns" --include=*.ts* . ../e2e | grep -v "testing/mocks/handlers/__tests__"
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (938KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/27771db8-2c79-4dc1-b210-36f48d6242e2/tool-results/be9pgjh7d.txt

Preview (start and end):
/bin/bash: line 1: cd: src: No such file or directory
cat: features/discussions/components/discussions-list.tsx: No such file or directory
cat: features/discussions/components/discussion-view.tsx: No such file or directory
cat: features/discussions/components/pin-discussion.tsx: No such file or directory
cat: features/comments/components/comments-list.tsx: No such file or directory
cat: features/users/components/users-list.tsx: No such file or directory
[… 936.1KB omitted …]
./apps/react-vite/src/types/api.ts:7:  createdAt: number;
./apps/react-vite/src/features/comments/components/comments-list.tsx:9:import { formatDate } from '@/utils/format';
./apps/react-vite/src/features/comments/components/comments-list.tsx:64:                    {formatDate(comment.createdAt)}
./apps/react-vite/src/features/discussions/components/discussion-view.tsx:3:import { formatDate } from '@/utils/format';
./apps/react-vite/src/features/discussions/components/discussion-view.tsx:32:        {formatDate(discussion.createdAt)}
./apps/react-vite/src/features/discussions/components/discussions-list.tsx:11:import { formatCount, formatDate } from '@/utils/format';
./apps/react-vite/src/features/discussions/components/discussions-list.tsx:109:          field: 'createdAt',
./apps/react-vite/src/features/discussions/components/discussions-list.tsx:110:          Cell({ entry: { createdAt } }) {
./apps/react-vite/src/features/discussions/components/discussions-list.tsx:111:            return <span>{formatDate(createdAt)}</span>;
./apps/react-vite/src/features/users/components/users-list.tsx:3:import { formatDate } from '@/utils/format';
./apps/react-vite/src/features/users/components/users-list.tsx:46:          field: 'createdAt',
./apps/react-vite/src/features/users/components/users-list.tsx:47:          Cell({ entry: { createdAt } }) {
./apps/react-vite/src/features/users/components/users-list.tsx:48:            return <span>{formatDate(createdAt)}</span>;
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/db.ts testing/mocks/handlers/{index,comments}.ts testing/mocks/utils.ts types/api.ts utils/format.ts utils/__tests__/format.test.ts config/paths.ts
````
<details><summary>result, 14203 chars</summary>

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
... [11703 more characters]
````
</details>

**10. Bash** 
````
cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/users.ts; sed -n 1,80p testing/mocks/handlers/auth.ts
````
<details><summary>result, 16081 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findAuthor,
  toAnswer,
  discussionClosed,
  findVisibleDiscussion,
  isVisibleTo,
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
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'Drafts cannot be pinned' },
        { status: 400 },
      );
    }
    const where = {
      id: {
        equals: discussionId,
      },
    };
    if (discussion.pinned === pinned) {
      return HttpResponse.json(toAnswer(discussion, user.teamId));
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
        
... [13581 more characters]
````
</details>

**11. Bash** 
````
cat app/router.tsx components/layouts/dashboard-layout.tsx app/routes/app/discussions/{discussion,discussions}.tsx features/discussions/api/{get-discussions,pin-discussion,get-discussion,delete-discussion}.ts lib/auth.tsx
````
<details><summary>result, 21036 chars</summary>

````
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
            import('./routes/app/discussions/discussions').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.discussion.path,
          lazy: () =>
            import('./routes/app/discussions/discussion').then(
              convert(queryClient),
            ),
        },
        {
          path: paths.app.users.path,
          lazy: () => import('./routes/app/users').then(convert(queryClient)),
        },
        {
          path: paths.app.profile.path,
          lazy: () => import('./routes/app/profile').then(convert(queryClient)),
        },
        {
          path: paths.app.dashboard.path,
          lazy: () =>
            import('./routes/app/dashboard').then(convert(queryClient)),
        },
      ],
    },
    {
      path: '*',
      lazy: () => import('./routes/not-found').then(convert(queryClient)),
    },
  ]);

export const AppRouter = () => {
  const queryClient = useQueryClient();

  const router = useMemo(() => createAppRouter(queryClient), [queryClient]);

  return <RouterProvider router={router} />;
};
import { Home, PanelL
... [18536 more characters]
````
</details>

**12. Bash** 
````
cat features/discussions/components/{discussion-view,pin-discussion}.tsx features/discussions/api/update-discussion.ts features/comments/api/create-comment.ts features/users/api/delete-user.ts lib/react-query.ts components/ui/table/pagination.tsx app/routes/app/dashboard.tsx; sed -n 80,200p components/ui/table/table.tsx
````
<details><summary>result, 16702 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { CloseDiscussion } from './close-discussion';
import { DiscussionBadge } from './discussion-badge';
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
      {discussion.author && (
        <span className="ml-2 text-sm font-bold">
          by {discussion.author.firstName} {discussion.author.lastName}
        </span>
      )}
      {discussion.closed && <DiscussionBadge>Closed</DiscussionBadge>}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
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
import { Button } from '@/components/ui/button';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { usePinDiscussion } from '../api/pin-discussion';
import { useUnpinDiscussion } from '../api/unpin-discussion';

type PinDiscussionProps = {
  id: string;
  pinned: boolean;
};

export const PinDiscussion = ({ id, pinned }: PinDiscussionProps) => {
  const { addNotification } = useNotifications();
  const not
... [14202 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat testing 2>/dev/null; cat src/testing/{test-utils.tsx,setup-tests.ts} src/testing/mocks/handlers/__tests__/discussions-close.test.ts; cat vite.config.ts; cat package.json | head -30; ls . e2e/tests
````
<details><summary>result, 11809 chars</summary>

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
... [9309 more characters]
````
</details>

Now I'll write the code. I've read the graph and the sources.


**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re,sys
def sub(f,a,b,n=1):
    s=open(f).read()
    assert s.count(a)>=1,(f,a)
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
    open(f,'w').write(s)
def write(f,s):
    import os
    os.makedirs(os.path.dirname(f),exist_ok=True)
    open(f,'w').write(s)

f='src/testing/mocks/db.ts'
sub(f,"""    createdAt: Date.now,
  },
};
""","""    createdAt: Date.now,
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
""")

write('src/testing/mocks/activity.ts',"""import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

// whatever anybody does in a discussion goes through here
export const recordActivity = async (
  type: ActivityType,
  actorId: string | undefined,
  discussionId: string,
) => {
  db.activity.create({ type, actorId, discussionId });
  await persistDb('activity');
};

export const isMuted = (discussionId: string, userId: string | undefined) =>
  db.mute.count({
    where: {
      discussionId: { equals: discussionId },
      userId: { equals: userId },
    },
  }) > 0;

// what belongs to a deleted discussion goes with it
export const forgetDiscussion = async (discussionId: string) => {
  const where = { discussionId: { equals: discussionId } };
  db.activity.deleteMany({ where });
  db.mute.deleteMany({ where });
  await persistDb('activity');
  await persistDb('mute');
};
""")

f='src/testing/mocks/utils.ts'
sub(f,"import { db } from './db';","import { isMuted } from './activity';\nimport { db } from './db';")
sub(f,"export const discussionClosed","""// a discussion as answered to this user
export const toDiscussionAnswer = <
  T extends { id: string; authorId: string },
>(
  discussion: T | null,
  user: { id?: string; teamId?: string } | null | undefined,
) =>
  discussion && {
    ...toAnswer(discussion, user?.teamId),
    muted: isMuted(discussion.id, user?.id),
  };

export const parsePage = (value: string | null) =>
  value && /^\\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

export const discussionClosed""")

write('src/testing/mocks/handlers/activity.ts',"""import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';
import { ActivityType } from '@/types/api';

import { isMuted } from '../activity';
import { db } from '../db';
import { findAuthor, networkDelay, parsePage, requireAuth } from '../utils';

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

      const titles = new Map(
        db.discussion
          .find
... [34428 more characters]
````
<details><summary>result, 2582 chars</summary>

````
+   "bfdcccd5-4d57-4349-a5d9-3dc9884cc4be",
    "a14d220d-dd04-4d8d-a0ec-83ca6f15aba9",
  ]

 ❯ src/testing/mocks/handlers/__tests__/activity.test.ts:181:59
    179|   await request('DELETE', `/discussions/${id}`);
    180| 
    181|   expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([oth…
       |                                                           ^
    182|   expect(db.mute.getAll().map((m) => m.discussionId)).toEqual([other.i…
    183| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/4]⎯

 FAIL  src/testing/mocks/handlers/__tests__/discussions-mute.test.ts > only a discussion the caller can see can be muted
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/testing/mocks/handlers/__tests__/discussions-mute.test.ts:130:27
    128|     expect(await unmute(id)).toEqual(notFound);
    129|   }
    130|   expect(db.mute.count()).toBe(0);
       |                           ^
    131| 
    132|   document.cookie = 'bulletproof_react_app_token=; Max-Age=0; path=/';

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/4]⎯

 Test Files  3 failed | 34 passed (37)
      Tests  4 failed | 152 passed (156)
   Start at  14:58:24
   Duration  56.78s (transform 1.10s, setup 16.21s, collect 16.19s, tests 116.79s, environment 11.63s, prepare 2.31s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.48s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 12.44s.
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/index.css
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
?? src/app/routes/app/__tests__/activity.test.tsx
?? src/app/routes/app/__tests__/times.test.tsx
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/activity.ts
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
??
... [82 more characters]
````
</details>

`prettier` also reformatted `src/index.css`, so I'll restore it. The in-memory db also carries over between tests in a file, which affects how I count. Here are all the failures:


**15. Bash** 
````
git checkout -q src/index.css && yarn vitest run activity mute 2>&1 | grep -B3 -A30 "FAIL" | head -90
````
<details><summary>result, 2610 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/activity.test.tsx > says who did what where and when, with a link
TestingLibraryElementError: Found multiple elements with the role "listitem"

Here are the matching elements:

Ignored nodes: comments, script, style
[36m<li[39m
  [33mclass[39m=[32m"flex flex-wrap justify-between gap-2 px-4 py-3"[39m
[36m>[39m
  [36m<span>[39m
    [0mAnn Lee[0m
    [0m [0m
    [0mcommented on[0m
    [0m [0m
    [36m<a[39m
      [33mclass[39m=[32m"text-slate-600 hover:text-slate-900"[39m
      [33mdata-discover[39m=[32m"true"[39m
      [33mhref[39m=[32m"/app/discussions/88324f68-84f1-4d92-aefd-1b1c77ded986"[39m
    [36m>[39m
      [0mSummer party[0m
    [36m</a>[39m
  [36m</span>[39m
  [36m<span[39m
    [33mclass[39m=[32m"text-sm text-gray-500"[39m
  [36m>[39m
    [0m3 Mar 2025, 14:05[0m
  [36m</span>[39m
[36m</li>[39m

Ignored nodes: comments, script, style
[36m<li[39m
--

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/4]⎯

 FAIL  src/app/routes/app/__tests__/activity.test.tsx > everyone finds Activity in the navigation
TestingLibraryElementError: Unable to find an accessible element with the role "link" and name "Activity"

Here are the accessible roles:

  heading:

  Name "Activity":
  [36m<h1[39m
    [33mclass[39m=[32m"text-2xl font-semibold text-gray-900"[39m
  [36m/>[39m

  --------------------------------------------------
  paragraph:

  Name "":
  [36m<p[39m
    [33mclass[39m=[32m"text-gray-500"[39m
  [36m/>[39m

  --------------------------------------------------

Ignored nodes: comments, script, style
[36m<body>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
    [36m<div[39m
      [33mclass[39m=[32m"py-6"[39m
--

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/4]⎯

 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > the entries of a deleted discussion go with it
AssertionError: expected [ …(53) ] to deeply equal [ Array(1) ]

- Expected
+ Received

  Array [
+   "b14a6936-15b7-45eb-87fb-3ca38160e70e",
+   "b14a6936-15b7-45eb-87fb-3ca38160e70e",
+   "b14a6936-15b7-45eb-87fb-3ca38160e70e",
+   "b14a6936-15b7-45eb-87fb-3ca38160e70e",
+   "b14a6936-15b7-45eb-87fb-3ca38160e70e",
+   "b14a6936-15b7-45eb-87fb-3ca38160e70e",
+   "b14a6936-15b7-45eb-87fb-3ca381
... [110 more characters]
````
</details>

**16. Bash** 
````
cat src/testing/data-generators.ts; sed -n 1,40p src/app/routes/app/root.tsx
````
<details><summary>result, 1937 chars</summary>

````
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
  firstName: randUserName({ withAccents: false }),
  lastName: randUserName({ withAccents: false }),
  email: randEmail(),
  password: randPassword(),
  teamId: randUuid(),
  teamName: randCompanyName(),
  role: 'ADMIN',
  bio: randParagraph(),
  createdAt: Date.now(),
});

export const createUser = <T extends Partial<ReturnType<typeof generateUser>>>(
  overrides?: T,
) => {
  return { ...generateUser(), ...overrides };
};

const generateTeam = () => ({
  id: randUuid(),
  name: randCompanyName(),
  description: randParagraph(),
  createdAt: Date.now(),
});

export const createTeam = <T extends Partial<ReturnType<typeof generateTeam>>>(
  overrides?: T,
) => {
  return { ...generateTeam(), ...overrides };
};

const generateDiscussion = () => ({
  id: randUuid(),
  title: randCatchPhrase(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createDiscussion = <
  T extends Partial<ReturnType<typeof generateDiscussion>>,
>(
  overrides?: T & {
    authorId?: string;
    teamId?: string;
  },
) => {
  return { ...generateDiscussion(), ...overrides };
};

const generateComment = () => ({
  id: randUuid(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createComment = <
  T extends Partial<ReturnType<typeof generateComment>>,
>(
  overrides?: T & {
    authorId?: string;
    discussionId?: string;
  },
) => {
  return { ...generateComment(), ...overrides };
};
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
````
</details>

The extra list items come from the pagination, so I'll name the entry list. I'll also make the counts independent of leftover data, and render the navigation test inside the real layout.


**17. Bash** 
````
cat > /tmp/e2.py <<'EOF'
def sub(f,a,b,n=1):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b) if n==0 else s.replace(a,b,n))
f='src/features/activity/components/activity-list.tsx'
sub(f,'      <ul className="divide-y','      <ul\n        aria-label="Entries"\n        className="divide-y')
f='src/app/routes/app/__tests__/activity.test.tsx'
sub(f,"const open = (user: any, url = paths.app.activity.getHref()) =>\n  renderApp(<ActivityRoute />, {","""const open = (user: any, url = paths.app.activity.getHref()) =>
  renderApp(
    <DashboardLayout>
      <ActivityRoute />
    </DashboardLayout>,
    {""")
s=open(f).read()
a=s.index("      <ActivityRoute />\n    </DashboardLayout>,\n    {")
b=s.index("test('says who")
s=s[:a]+"""      <ActivityRoute />
    </DashboardLayout>,
    { user, path: paths.app.activity.getHref(), url },
  );

const entries = () =>
  within(screen.getByRole('list', { name: 'Entries' })).getAllByRole(
    'listitem',
  );

"""+s[b:]
s=s.replace("const entry = await screen.findByRole('listitem');","""await screen.findByRole('list', { name: 'Entries' });
  expect(entries()).toHaveLength(1);
  const [entry] = entries();""")
a=s.index("  expect(await screen.findAllByRole('listitem')).not")
b=s.index("  await userEvent.click(screen.getByLabelText('Go to next page'));")
s=s[:a]+"""  await screen.findByRole('list', { name: 'Entries' });
  expect(entries()).toHaveLength(20);

"""+s[b:]
s=s.replace("""  expect(screen.getByRole('link', { name: 'Activity' })).toHaveAttribute(
    'href',
    '/app/activity',
  );""","""  // the side bar; the drawer of small screens is closed
  expect(screen.getByRole('link', { name: 'Activity' })).toHaveAttribute(
    'href',
    '/app/activity',
  );""")
s=s.replace("import { paths } from '@/config/paths';","import { DashboardLayout } from '@/components/layouts';\nimport { paths } from '@/config/paths';")
open(f,'w').write(s)

f='src/testing/mocks/handlers/__tests__/activity.test.ts'
sub(f,"""  expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([other.id]);
  expect(db.mute.getAll().map((m) => m.discussionId)).toEqual([other.id]);""","""  const where = (discussionId: string) => ({
    where: { discussionId: { equals: discussionId } },
  });
  expect(db.activity.count(where(id))).toBe(0);
  expect(db.mute.count(where(id))).toBe(0);
  expect(db.activity.count(where(other.id))).toBe(1);
  expect(db.mute.count(where(other.id))).toBe(1);""")
f='src/testing/mocks/handlers/__tests__/discussions-mute.test.ts'
sub(f,"expect(db.mute.count()).toBe(1);","expect(mutes(id)).toBe(1);",0)
sub(f,"""  for (const id of [draft.id, foreign.id, 'missing']) {
    expect(await mute(id)).toEqual(notFound);
    expect(await unmute(id)).toEqual(notFound);
  }
  expect(db.mute.count()).toBe(0);""","""  for (const id of [draft.id, foreign.id, 'missing']) {
    expect(await mute(id)).toEqual(notFound);
    expect(await unmute(id)).toEqual(notFound);
    expect(mutes(id)).toBe(0);
  }""")
sub(f,"
... [395 more characters]
````
<details><summary>result, 367 chars</summary>

````
 Test Files  37 passed (37)
      Tests  156 passed (156)
   Start at  15:00:08
   Duration  56.76s (transform 1.41s, setup 16.18s, collect 16.79s, tests 116.82s, environment 10.97s, prepare 2.36s)

Done in 57.09s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 6.11s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 16.00s.
````
</details>

All 156 tests, the type check and lint pass. Now the spec graph.


**18. Bash** 
````
cd /work/bulletproof-react && ursus new --help; cat specgraph/nodes/policies/POL-CLOSED-FROZEN.json; cat apps/react-vite/playwright.config.ts
````
<details><summary>result, 4588 chars</summary>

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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-CLOSED-FROZEN",
  "type": "policy",
  "title": "Nothing in a closed discussion changes",
  "statement": "As long as a discussion is closed (DOM-DISC-CLOSE), nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds every way of changing a discussion or what belongs to it, those added later too. The API refuses with 409 and the message `Discussion is closed`, and the app does not offer the change in the first place. The exceptions are reopening it, deleting the whole discussion and pinning or unpinning it.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn
... [2088 more characters]
````
</details>

**19. Bash** 
````
cat > /tmp/graph.py <<'EOF'
import subprocess, json
def u(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: print(a[:3], r.stdout, r.stderr)
def new(ty,id,title,*extra,ver=None,parent='ACTIVITY',links=(),cons=()):
    a=['new',ty,id,'--title',title,*extra]
    if parent: a+=['--parent',parent]
    for l in links: a+=['--link',l]
    for c in cons: a+=['--constraint',c]
    if ver:
        a+=['--verification','cd apps/react-vite && yarn vitest run '+ver[0]]
        for x in ver[1]: a+=['--assert',x]
    u(*a)
H='src/testing/mocks/handlers/__tests__/'
R='src/app/routes/app/__tests__/'
A=H+'activity.test.ts'; M=H+'discussions-mute.test.ts'
AU=R+'activity.test.tsx'; MU='src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx'
TI='src/utils/__tests__/format-date.test.ts '+R+'times.test.tsx '+AU

new('feature','ACTIVITY','Activity and muting','--description','The Activity page, which shows what happened in the team\'s discussions, and muting a discussion, including the mocked API.',parent='APP')

new('domain','DOM-ACTIVITY','Activity entry','--statement',
 "The activity is the record of what was done in a team's discussions. An entry has a type, the person who did it, the discussion and the time. The types: `discussion_created` (created published, or a draft published), `discussion_edited` (title or body changed), `discussion_closed`, `discussion_reopened`, `discussion_pinned`, `discussion_unpinned`, `comment_added`, `comment_deleted`. A request that is refused or changes nothing makes no entry. Nothing done to a draft makes one: a draft is not yet the team's, and publishing is its creation. When a discussion is deleted its entries go too. Actions from before the activity existed have none. Decided for the owner: pinning and unpinning are entries, with types of their own.",
 ver=(A,['each action makes one entry of its type with its actor','refused requests and requests that change nothing make none','a draft makes none until published','deleting a discussion removes its entries and no others']))

new('policy','POL-ACTIVITY','Whatever anybody does in a discussion is in the activity','--severity','hard','--statement',
 "Whatever anybody does in a discussion shows up in the activity (DOM-ACTIVITY), with an entry that says who did what, and with a new type where none fits. This binds every way of changing a discussion or what belongs to it, those added later too. Deleting the discussion removes its entries instead. A person's own settings, such as muting, are not something done in a discussion.",
 ver=(A,['every writing endpoint of discussions and comments is accounted for, so that a new one fails until decided','each listed action appears']),parent=None,links=['constrains:APP'])

new('policy','POL-MUTED-SILENT','A muted discussion does not make itself heard','--severity','hard','--statement',
 "A discussion that a person muted no longer makes itself heard to that person: it is not in their activity, nor
... [5725 more characters]
````
<details><summary>result, 911 chars</summary>

````
formatted nodes/policies/POL-CLOSED-FROZEN.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 49 node(s))
Changed: POL-CLOSED-FROZEN, ACTIVITY, DOM-ACTIVITY, POL-ACTIVITY, POL-MUTED-SILENT, POL-TIMES, DOM-DISC-MUTE, API-DISC-MUTE, API-ACTIVITY, ACT-API, DISC-API-MUTE, ACT-UI, DISC-MUTE-UI
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-FROZEN	Nothing in a closed discussion changes	binds 28 nodes
POL-ACTIVITY	Whatever anybody does in a discussion is in the activity	binds 28 nodes
POL-MUTED-SILENT	A muted discussion does not make itself heard	binds 28 nodes
POL-TIMES	Times are given as Today, Yesterday or a date	binds 28 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

The graph checks clean. Next, as the implement skill asks, I'll break each stated property on purpose and confirm that a test notices.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git add -A . && cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
D=H+'discussions.ts'; C=H+'comments.ts'; AH=H+'activity.ts'
AT='activity.test.ts'; MT='discussions-mute.test.ts'; AU='__tests__/activity.test.tsx'
M=[
 (D,"if (!result.draft) {","if (true) {",AT),
 (D,"changed && !discussion.draft","!discussion.draft",AT),
 (D,"changed && !discussion.draft","changed",AT),
 (D,"await recordActivity('discussion_created', user.id, discussionId);","",AT),
 (D,"await forgetDiscussion(discussionId);","",AT),
 (D,"isMuted(discussionId, user?.id) !== muted","true",MT),
 (D,"            userId: { equals: user?.id },\n","",MT),
 (D,"muted: isMuted(discussion.id, user?.id),\n          commentsCount","commentsCount",MT),
 (C,"await recordActivity('comment_added', user?.id, discussion.id);","",AT),
 (C,"if (result) {","if (false) {",AT),
 (AH,".filter((discussion) => !isMuted(discussion.id, user?.id))","",MT),
 (AH,"where: { teamId: { equals: user?.teamId } }","",AT),
 (AH,"b.createdAt - a.createdAt","a.createdAt - b.createdAt",AT),
 (AH,"PAGE_SIZE = 20","PAGE_SIZE = 10",AT),
 ('src/testing/mocks/activity.ts',"      userId: { equals: userId },\n","",MT),
 ('src/utils/format.ts',"subtract(1, 'day')","subtract(2, 'day')",'format-date'),
 ('src/utils/format.ts',"'D MMM YYYY, HH:mm'","'MMM D, YYYY HH:mm'",'times.test'),
 ('src/components/layouts/dashboard-layout.tsx',"{ name: 'Activity', to: paths.app.activity.getHref(), icon: Activity },","",AU),
 ('src/features/activity/components/activity-list.tsx',"if (isPastEnd) {","if (false) {",AU),
 ('src/features/discussions/components/mute-discussion.tsx',"muted ? unmuteMutation : muteMutation","muteMutation",'discussions-mute.test.tsx'),
]
for f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('MISSING',f,a); continue
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','vitest','run',t],capture_output=True,text=True,timeout=200)
    open(f,'w').write(s)
    print('caught' if r.returncode else 'NOT CAUGHT',f.split('/')[-1],repr(a[:45]))
EOF
python3 -I /tmp/mut.py; git status --short | grep -v '^[AM] ' 
````
<details><summary>result, 1884 chars</summary>

````
caught discussions.ts 'if (!result.draft) {'
caught discussions.ts 'changed && !discussion.draft'
caught discussions.ts 'changed && !discussion.draft'
caught discussions.ts "await recordActivity('discussion_created', us"
caught discussions.ts 'await forgetDiscussion(discussionId);'
caught discussions.ts 'isMuted(discussionId, user?.id) !== muted'
NOT CAUGHT discussions.ts '            userId: { equals: user?.id },\n'
caught discussions.ts 'muted: isMuted(discussion.id, user?.id),\n    '
caught comments.ts "await recordActivity('comment_added', user?.i"
caught comments.ts 'if (result) {'
caught activity.ts '.filter((discussion) => !isMuted(discussion.i'
caught activity.ts 'where: { teamId: { equals: user?.teamId } }'
caught activity.ts 'b.createdAt - a.createdAt'
caught activity.ts 'PAGE_SIZE = 20'
caught activity.ts '      userId: { equals: userId },\n'
caught format.ts "subtract(1, 'day')"
caught format.ts "'D MMM YYYY, HH:mm'"
caught dashboard-layout.tsx "{ name: 'Activity', to: paths.app.activity.ge"
caught activity-list.tsx 'if (isPastEnd) {'
caught mute-discussion.tsx 'muted ? unmuteMutation : muteMutation'
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-DISC-MUTE.json
?? ../../specgraph/nodes/behaviors/ACT-API.json
?? ../../specgraph/nodes/behaviors/ACT-UI.json
?? ../../specgraph/nodes/behaviors/DISC-API-MUTE.json
?? ../../specgraph/nodes/behaviors/DISC-MUTE-UI.json
?? ../../specgraph/nodes/domains/DOM-ACTIVITY.json
?? ../../specgraph/nodes/domains/DOM-DISC-MUTE.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-MUTED-SILENT.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

One gap: no test noticed when unmuting drops everyone's mute. I'll add a test where two people have muted and one unmutes.


**21. Bash** 
````
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/discussions-mute.test.ts'
s=open(f).read()
s=s.replace("test('closed discussions can","""test('unmuting leaves the mutes of others', async () => {
  const { admin, member, add } = await setup();
  const { id } = await add();
  await mute(id);
  await loginAsUser(admin);
  await mute(id);
  await unmute(id);

  expect(db.mute.getAll().filter((m) => m.discussionId === id)).toMatchObject([
    { userId: member.id },
  ]);
});

test('closed discussions can""")
open(f,'w').write(s)
EOF
yarn prettier --write src/testing >/dev/null; yarn vitest run mute 2>&1 | grep -E "Tests "
F=src/testing/mocks/handlers/discussions.ts; cp $F /tmp/d.bak; python3 -I -c "
f='$F';s=open(f).read();open(f,'w').write(s.replace('            userId: { equals: user?.id },\n','',1))"; yarn vitest run discussions-mute.test.ts 2>&1 | grep -E "Tests "; cp /tmp/d.bak $F
git diff --stat src/testing/mocks/handlers/discussions.ts; yarn build 2>&1 | tail -4; ls ~/.cache/ms-playwright /opt/pw-browsers; which playwright; ls node_modules/@playwright/test/package.json && grep '"version"' node_modules/@playwright/test/package.json; playwright --version
````
<details><summary>result, 615 chars</summary>

````
      Tests  6 passed (6)
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 5 passed (6)
dist/assets/db-C14O8MG-.js                   466.05 kB │ gzip: 134.34 kB
dist/assets/index-DopRMkw0.js                496.75 kB │ gzip: 159.33 kB
✓ built in 6.89s
Done in 12.56s.
ls: cannot access '/root/.cache/ms-playwright': No such file or directory
/opt/pw-browsers:
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
/opt/node22/bin/playwright
node_modules/@playwright/test/package.json
  "version": "1.59.1",
Version 1.63.0
````
</details>

Unit and integration tests catch it now. Next I'll run the repo's e2e smoke test in a real browser, plus a temporary check of the Activity page and the Mute button.


**22. Bash** 
````
ls -a . | grep env; cat .env* | head; cat e2e/tests/auth.setup.ts; sed -n 1,96p e2e/tests/smoke.spec.ts
````
<details><summary>result, 5415 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { test as setup, expect } from '@playwright/test';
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
  await page.waitFor
... [2915 more characters]
````
</details>

**23. Bash** 
````
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'list',
  retries: 0,
  use: { ...base.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...base.webServer, timeout: 60000 },
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp activity and mute', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('When?');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByRole('list', { name: 'Entries' })).toContainText(/created Summer party.*Today, \d\d:\d\d/);
  await page.screenshot({ path: '/work/bulletproof-react/apps/react-vite/tmp-activity.png' });
  await page.getByRole('link', { name: 'Summer party' }).click();
  await page.getByRole('button', { name: 'Mute', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText('No activity yet')).toBeVisible();
});
EOF
timeout 250 playwright --version; timeout 300 yarn playwright test -c tmp-pw.config.ts 2>&1 | tail -30
````
<details><summary>result, 711 chars</summary>

````
Version 1.63.0
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c tmp-pw.config.ts

Running 4 tests using 2 workers

[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (6.6s)
  ✓  3 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (5.4s)
  ✓  4 [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp activity and mute (11.3s)
  ✓  2 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (17.2s)

  4 passed (26.4s)
Done in 27.16s.
````
</details>

**24. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-activity.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**25. Bash** 
````
rm -rf tmp-pw.config.ts e2e/tests/zz-tmp.spec.ts tmp-activity.png; git status --short --ignored . | grep -v node_modules
````
<details><summary>result, 1128 chars</summary>

````
M  src/app/router.tsx
A  src/app/routes/app/__tests__/activity.test.tsx
A  src/app/routes/app/__tests__/times.test.tsx
A  src/app/routes/app/activity.tsx
A  src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
M  src/components/layouts/dashboard-layout.tsx
M  src/config/paths.ts
A  src/features/activity/api/get-activity.ts
A  src/features/activity/components/activity-list.tsx
A  src/features/discussions/api/mute-discussion.ts
A  src/features/discussions/api/unmute-discussion.ts
M  src/features/discussions/components/discussion-view.tsx
A  src/features/discussions/components/mute-discussion.tsx
A  src/testing/mocks/activity.ts
M  src/testing/mocks/db.ts
A  src/testing/mocks/handlers/__tests__/activity.test.ts
AM src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
A  src/testing/mocks/handlers/activity.ts
M  src/testing/mocks/handlers/comments.ts
M  src/testing/mocks/handlers/discussions.ts
M  src/testing/mocks/handlers/index.ts
M  src/testing/mocks/utils.ts
M  src/types/api.ts
A  src/utils/__tests__/format-date.test.ts
M  src/utils/format.ts
!! .env
!! dist/
!! e2e/.auth/
!! test-results/
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react && rm -rf apps/react-vite/{dist,test-results,e2e/.auth} && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **In-memory mock DB is not reset between tests** (minor). `resetDb` only clears localStorage, so records leak between tests of one file. My first count assertions failed on other tests' data. Wanted: a fresh DB per test. Did: count by discussion id.
- **`prettier --write src` rewrites the untouched `src/index.css`** (minor). Restored it with git.
- **Table pagination renders list items even for one page** (minor). It broke `listitem` queries. Did: named the entry list and queried inside it.
- **Playwright** (minor). The browser is global and the repo pins another Playwright version. Ran e2e with a temporary config setting `executablePath`, then removed it.
- **Guess: publishing and pinning** (major). The request's list of types has no entry for pin/unpin but asks for completeness. Added `discussion_pinned` / `discussion_unpinned`; publishing is `discussion_created`.
- **Guess: drafts** (major). "Whatever anybody does" meets POL-DRAFT-PRIVATE. Nothing done to a draft is recorded, not even for its author.
- **Graph: POL-CLOSED-FROZEN vs muting** (minor). "Every way of changing a discussion or what belongs to it" could be read to forbid muting a closed one. Added a sentence saying muting is a person's own setting.
- **"Anywhere else where the app points out what is new"** (minor). Nothing else does so today; wrote it as a rule for later (POL-MUTED-SILENT).
- **Noticed, not changed** (minor for this task). `DELETE /comments/:id` has no team check (an admin can delete another team's comment) and `GET /comments` has no visibility check. `POST /comments` spreads the request body, so a client can set `authorId`.
EOF
cd apps/react-vite && yarn vitest run 2>&1 | grep -E "Test Files|Tests " ; yarn check-types | tail -1; yarn lint | tail -1; cd ../.. && git add -A && ursus check --strict && ursus fmt --check && git commit -q -F - <<'EOF'
feat(react-vite): activity page, muting discussions, relative times

- GET /activity and the Activity page: what was done in the team's
  discussions, newest first, 20 per page
- PUT/DELETE /discussions/:id/mute, `muted` on every discussion answer,
  Mute/Unmute on the discussion page
- times shown as Today/Yesterday/3 Mar 2026, 14:05

Open decisions:
- pin and unpin are activity entries with new types; alternative: leave them out (DOM-ACTIVITY)
- publishing a draft is its `discussion_created`; nothing done to a draft is recorded; alternative: show draft actions to the author (DOM-ACTIVITY)
- refused requests and requests that change nothing make no entry (DOM-ACTIVITY)
- entry titles show the discussion's current title (API-ACTIVITY)
- muting also hides earlier entries; unmuting brings them back (POL-MUTED-SILENT)
- closed and draft discussions can be muted (DOM-DISC-MUTE)
- POL-CLOSED-FROZEN: added "Muting and unmuting are no change of the discussion but a person's own setting, and stay
... [195 more characters]
````
<details><summary>result, 163 chars</summary>

````
 Test Files  37 passed (37)
      Tests  157 passed (157)
Done in 6.21s.
Done in 16.27s.
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

I added the Activity page, Mute and Unmute, and the new time format to `apps/react-vite` and its mocked API, with the spec graph updated to match. It's all in one commit.

**What you get**
- **Activity** is in the navigation for everyone, at `/app/activity`: 20 entries per page, newest first, each with a link to the discussion. `GET /activity` returns the fields you listed.
- **Mute / Unmute** is on each discussion's page, per person, and every discussion answer now has `muted`. A muted discussion stays in the list but drops out of that person's activity.
- **Times** now read `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05` everywhere the app shows one.

**Decisions I made for you (please check)**
- **Pinning:** to keep the activity complete, I added two types you didn't list, `discussion_pinned` and `discussion_unpinned`.
- **Drafts:** nothing done to a draft appears, not even to its author, so drafts stay private. Publishing shows up as `discussion_created`.
- **No-ops:** refused requests, and ones that change nothing (such as saving an unchanged edit), make no entry.
- **Muting:** it also hides that discussion's earlier entries, and unmuting brings them back.
- **Closed discussions:** they can still be muted. I added a sentence to the "nothing in a closed discussion changes" rule saying muting is a personal setting.
- **"Anywhere else the app points out what is new":** nothing besides the activity does that today, so I recorded it as a rule for future features.

**Checks**
- `yarn vitest run`: 157 of 157 tests pass.
- `yarn check-types` and `yarn lint`: clean.
- `ursus check --strict`, `fmt --check` and `sync`: all ok.
- I broke 20 key behaviors on purpose to see whether the tests notice. One didn't (unmuting removing everyone's mute), so I added a test that does.
- The end-to-end tests, plus a temporary one for Activity and Mute, passed in Chromium (4 of 4), and `yarn build` succeeded. These ran before I added that last test.

**Found but not changed:** these problems in the mocked API were there before, and you may want them fixed:
- An admin can delete another team's comment.
- Reading comments doesn't check whether you can see the discussion.
- A client can set a new comment's `authorId`.

The work log is in `/work/handoff/worklog.md`.
