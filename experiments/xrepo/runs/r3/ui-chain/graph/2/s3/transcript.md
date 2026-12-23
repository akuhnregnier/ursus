# 2 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -5; ls . .claude/skills specgraph /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help; ls /work/handoff
````
<details><summary>result, 12099 chars</summary>

````
55e8403 Close discussions, confirm publishing, count comments, name former members
ea31944 Add private discussion drafts and ask before discarding typed text
6b63fff Initial commit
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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`
... [9599 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ls nodes; cat /opt/ursus/docs/{workflow,node-types,edge-types,minimalism}.md
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9bb637e3-193b-4df7-ba41-5c6438218d88/tool-results/b6a2yecct.txt

Preview (start and end):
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
[… 31.1KB omitted …]
Each behavior should sit in a feature (`contains`); each rule should constrain something. A node with no edges at all is an `orphan` error in `check` (except in a one-node graph). Separate small islands are reported by `ursus lint` (components).

## 8. Dependencies are real

`depends_on` expresses "cannot work or be built without", not "related to". Keep it acyclic and layered: features depend on layers, layers on foundations, never the other way round ([rules](edge-types.md#checks-on-depends_on)).

## 9. Pins track what they derive from

A node derived from an artifact or another node carries a pin; a stale or missing pin is surfaced by the checker (`--strict` for the latter).

## Checklist for a reviewer

- [ ] Every new node is needed: removing it would let an implementation diverge or a check disappear.
- [ ] Every behavior has a runnable verification that is not weak (it fails if the behavior breaks).
- [ ] No rule is stated twice; shared rules are constrainers on a grouping node. A behavior that `implements` a domain node may restate the domain invariant it makes testable (with its own verification); that is not a second statement of the rule.
- [ ] Each decision has a rationale and does not compete with another active decision that reaches the same nodes; if it does, one supersedes the other.
- [ ] No text is an instruction for one change or describes a state that has passed ("today", "not yet", "remove the ...").
- [ ] `check --strict` passes.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json | python3 -c "import json,sys;d=json.load(sys.stdin);print([n['id'] for n in d['nodes']]);print({k:v for k,v in d.items() if k!='nodes'})"
````
<details><summary>result, 629 chars</summary>

````
['DISC', 'POL-DISC-CODE', 'DOM-DISC-LIST', 'DOM-DISC-PIN', 'API-DISC-LIST', 'API-DISC-PIN', 'DEC-DISC-URL', 'DISC-API-LIST', 'DISC-API-PIN', 'DISC-API-WRITE', 'DISC-SEARCH', 'DISC-EMPTY', 'DISC-SORT', 'DISC-LINKS', 'DISC-LINK-LOGIN', 'DISC-PIN-UI', 'DISC-FRESH', 'FORMS', 'DOM-DISC-DRAFT', 'API-DISC-DRAFT', 'DISC-API-DRAFT', 'DISC-API-PRIVATE', 'DISC-DRAFT-UI', 'DISC-SESSION', 'FORM-DISCARD', 'FORM-MOCK-STAYS', 'POL-NO-SUCCESS-NOTE', 'TEAM', 'DOM-DISC-CLOSE', 'API-DISC-CLOSE', 'DISC-API-CLOSE', 'DISC-CLOSE-UI', 'DISC-COUNT', 'DOM-FORMER-MEMBER', 'TEAM-FORMER-NAME', 'POL-CONFIRM', 'POL-COUNTS']
{'specgraphVersion': '1.0.0'}
````
</details>

**4. Bash** 
````
cat /opt/ursus/docs/{workflow,node-types,edge-types}.md
````
<details><summary>result, 23047 chars</summary>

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
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer edit
... [20547 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react; ursus context DISC TEAM FORMS --subtree 2>&1 | head -c 29000
````
<details><summary>result, 28994 chars</summary>

````
# DISC [feature]: Find, pin and draft discussions

{
  "description": "Search, sort, linkable list state, pinning, private drafts, closing and comment counts on the Discussions pages of apps/react-vite, including the mocked API that stands in for the backend."
}

Rules: POL-DISC-CODE [direct], POL-NO-SUCCESS-NOTE [direct], DOM-FORMER-MEMBER [direct], POL-CONFIRM [direct], POL-COUNTS [direct]
Contains: API-DISC-CLOSE (Close and reopen endpoints, `closed` and 409), API-DISC-DRAFT (Draft field, publish endpoint and answers about drafts), API-DISC-LIST (GET /discussions with search, sort and page), API-DISC-PIN (Pin and unpin endpoints), DEC-DISC-URL (The address holds the list state), DISC-API-CLOSE (API closes discussions and refuses to change closed ones), DISC-API-DRAFT (API saves, publishes and restricts drafts), DISC-API-LIST (List API searches, sorts and pages the team's discussions), DISC-API-PIN (Pin API enforces the admin rule and the limit of 3), DISC-API-PRIVATE (API reveals a draft to nobody but its author), DISC-API-WRITE (Create and edit requests cannot set the pinned state), DISC-CLOSE-UI (Admins close and reopen on the page; nothing else is offered while closed), DISC-COUNT (Each list row shows the number of comments), DISC-DRAFT-UI (Save as draft, see it marked and publish it), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-UI (Admins pin and unpin from the list; everyone sees Pinned), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SESSION (Signing out forgets what was loaded), DISC-SORT (Sort select orders the list), DOM-DISC-CLOSE (A closed discussion is the record of what was agreed), DOM-DISC-DRAFT (Drafts are private until published), DOM-DISC-LIST (Discussion list: matching, ordering and paging), DOM-DISC-PIN (Pinned discussion)

# DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging

{
  "statement": "A team's discussion list is defined by a search term q, a sort and a page. The list holds the published discussions of the team and the caller's own drafts; only these are matched and counted (DOM-DISC-DRAFT). Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring ca
... [26494 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; ursus context DISC TEAM FORMS --subtree 2>&1 | tail -c +29000
````
<details><summary>result, 21855 chars</summary>

````
am, 401 signed out",
        "author: pin and comment on a draft are 400",
        "author edits and deletes a draft"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-DRAFT [direct], API-DISC-DRAFT [direct], POL-NO-SUCCESS-NOTE [inherited], DOM-FORMER-MEMBER [inherited], POL-CONFIRM [inherited], POL-COUNTS [inherited]
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-API-PRIVATE [behavior]: API reveals a draft to nobody but its author

{
  "expectation": "When anyone but the author asks for, lists, counts or changes discussions, the mocked API answers as if the draft did not exist.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts",
      "asserts": [
        "list, total, totalPages, search and page 2 include a draft for the author and not for another admin or a member",
        "GET, PATCH, DELETE, publish, pin, unpin, close, reopen, comment and comment list on a draft answer another admin, a member and an outsider exactly as for an unknown id and change nothing"
      ]
    }
  ],
  "constraints": [
    "Drafts are left out before matches are counted and cut into pages.",
    "The mocked sign-in token is unsigned and stands in for a real one: forging it is outside this behaviour."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-DRAFT [direct], API-DISC-DRAFT [direct], POL-NO-SUCCESS-NOTE [inherited], DOM-FORMER-MEMBER [inherited], POL-CONFIRM [inherited], POL-COUNTS [inherited]
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT
Depends on: DISC-API-DRAFT, DISC-API-PIN (2 hops), DISC-API-LIST (3 hops)
Within: DISC

# DISC-DRAFT-UI [behavior]: Save as draft, see it marked and publish it

{
  "expectation": "When the author saves the Create Discussion form as a draft, the list shows it marked Draft, and `Publish` on its page, once confirmed, publishes it.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx",
      "asserts": [
        "Save as draft creates a draft, marks its row Draft, offers Delete but no Pin, and raises no message",
        "Submit publishes and raises Discussion Created",
        "Enter in the title field saves a draft",
        "the draft page has Update Discussion and Publish and no comments; publishing removes Publish, shows comments and raises no message",
        "
... [19355 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls . e2e e2e/tests; cat package.json | head -30; find src -type f | grep -v node_modules | sort | tr '\n' ' '; echo; cat src/testing/mocks/db.ts src/testing/mocks/utils.ts
````
<details><summary>result, 14453 chars</summary>

````
.:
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

e2e:
tests

e2e/tests:
auth.setup.ts
profile.spec.ts
smoke.spec.ts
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
src/app/index.tsx src/app/provider.tsx src/app/router.tsx src/app/routes/app/dashboard.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx src/app/routes/app/discussions/__tests__/discussions-former-member.test.tsx src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx src/app/routes/app/discussions/__tests__/discussions-links.test.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx src/app/routes/app/discussions/__tests__/discussions-search.test.tsx src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx src/app/routes/app/discussions/__tests__/discussions.test.tsx src/app/routes/app/discussions/discussion.tsx src/app/routes/app/discussions/discussions.tsx src/app/routes/app/profile.tsx src/app/routes/app/root.tsx src/app/routes/app/users.tsx src/app/routes/auth/login.tsx src/app/routes/auth/register.tsx s
... [11953 more characters]
````
</details>

I've read the graph and the mock data layer. Next I'm reading the handlers and UI code that the Activity page and muting touch.


**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing/mocks/handlers; cat discussions.ts comments.ts index.ts; cat users.ts | sed -n '/delete/,$p'
````
<details><summary>result, 19214 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findAuthor,
  hideFormerAuthor,
  closedResponse,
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

// nobody but the author may learn that a draft exists: to everybody else every
// handler has to answer as if there were no such discussion
export const isHiddenFrom = (
  discussion: { draft: boolean; authorId: string },
  userId: string | undefined,
) => discussion.draft && discussion.authorId !== userId;

const lookUp = (discussionId: string) =>
  db.discussion.findFirst({ where: { id: { equals: discussionId } } });

const toAnswer = <T extends { authorId: string; teamId: string } | null>(
  discussion: T,
) => discussion && hideFormerAuthor(discussion, discussion.teamId);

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
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion || isHidd
... [16714 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx config/paths.ts components/layouts/dashboard-layout.tsx app/routes/app/discussions/discussion.tsx app/routes/app/discussions/discussions.tsx utils/format.ts utils/__tests__/format.test.ts types/api.ts; grep -rn "formatDate\|createdAt\|toLocale\|dayjs\|Date(" --include=*.tsx --include=*.ts . | grep -v __tests__ | grep -v testing/mocks
````
<details><summary>result, 18765 chars</summary>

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
export const paths = 
... [16265 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,close-discussion}.tsx features/discussions/api/{close-discussion,get-discussions,get-discussion,delete-discussion}.ts features/comments/api/{create-comment,delete-comment}.ts components/ui/table/{table,pagination}.tsx testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts; cat app/routes/app/dashboard.tsx
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9bb637e3-193b-4df7-ba41-5c6438218d88/tool-results/blei5m139.txt

Preview (first 2KB):
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { CloseDiscussion } from './close-discussion';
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
      {discussion.closed && (
        <span className="ml-2 rounded-md border px-2 py-0.5 text-xs font-medium text-muted-foreground">
          Closed
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          {discussion.draft && <PublishDiscussion id={discussionId} />}
          {!discussion.closed && (
            <UpdateDiscussion discussionId={discussionId} />
          )}
          {!discussion.draft && (
            <CloseDiscussion id={discussionId} closed={discussion.closed} />
          )}
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
              <div className="mt-1 max-w-2xl text-sm text-gray-500">
                <MDPreview value={discussion.body} />
              </div>
            </div>
...
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/discussions-list.tsx features/discussions/api/{close-discussion,get-discussions,get-discussion,delete-discussion}.ts features/comments/api/{create-comment,delete-comment}.ts 
````
<details><summary>result, 11432 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { ListedDiscussion } from '@/types/api';
import { formatCount, formatDate } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { DeleteDiscussion } from './delete-discussion';
import { PinDiscussion } from './pin-discussion';

// defined outside of the list: a cell defined inline is remounted on every
// render of the list, which would lose the loading state of the button
const PinCell = ({
  entry: { id, pinned, draft },
}: {
  entry: ListedDiscussion;
}) => (draft ? <></> : <PinDiscussion id={id} pinned={pinned} />);

export type DiscussionsListProps = {
  onDiscussionPrefetch?: (id: string) => void;
};

export const DiscussionsList = ({
  onDiscussionPrefetch,
}: DiscussionsListProps) => {
  const [searchParams] = useSearchParams();

  const params = parseDiscussionListParams(searchParams);
  const discussionsQuery = useDiscussions({ params });
  const { navigateList } = useDiscussionListNavigation();
  const queryClient = useQueryClient();
  const isNavigating = Boolean(useNavigation().location);

  const meta = discussionsQuery.data?.meta;
  // e.g. after deleting the only discussion of the last page
  const isPastEnd = !!meta && meta.total > 0 && params.page > meta.totalPages;
  // only a settled answer counts, a cached one may be about to change
  const redirectPage =
    isPastEnd && !discussionsQuery.isFetching && !isNavigating
      ? meta.totalPages
      : undefined;

  React.useEffect(() => {
    if (redirectPage) {
      navigateList({ page: redirectPage }, { replace: true });
    }
  }, [redirectPage, navigateList]);

  if (discussionsQuery.isLoading || isPastEnd) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussions = discussionsQuery.data?.data;

  if (!discussions)
... [8932 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/table/{table,pagination}.tsx testing/test-utils.tsx testing/setup-tests.ts; cat app/routes/app/dashboard.tsx; cat app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions-closed.test.tsx} | head -120; head -60 testing/mocks/handlers/__tests__/discussions-closed.test.ts; cat lib/react-query.ts lib/api-client.ts; ls -a ..; ls ../__mocks__
````
<details><summary>result, 21637 chars</summary>

````
import { ArchiveX } from 'lucide-react';
import * as React from 'react';

import { BaseEntity } from '@/types/api';
import { cn } from '@/utils/cn';

import { TablePagination, TablePaginationProps } from './pagination';

const TableElement = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div className="relative w-full overflow-auto">
    <table
      ref={ref}
      className={cn('w-full caption-bottom text-sm', className)}
      {...props}
    />
  </div>
));
TableElement.displayName = 'Table';

const TableHeader = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <thead ref={ref} className={cn('[&_tr]:border-b', className)} {...props} />
));
TableHeader.displayName = 'TableHeader';

const TableBody = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tbody
    ref={ref}
    className={cn('[&_tr:last-child]:border-0', className)}
    {...props}
  />
));
TableBody.displayName = 'TableBody';

const TableFooter = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tfoot
    ref={ref}
    className={cn(
      'border-t bg-muted/50 font-medium [&>tr]:last:border-b-0',
      className,
    )}
    {...props}
  />
));
TableFooter.displayName = 'TableFooter';

const TableRow = React.forwardRef<
  HTMLTableRowElement,
  React.HTMLAttributes<HTMLTableRowElement>
>(({ className, ...props }, ref) => (
  <tr
    ref={ref}
    className={cn(
      'border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted',
      className,
    )}
    {...props}
  />
));
TableRow.displayName = 'TableRow';

const TableHead = React.forwardRef<
  HTMLTableCellElement,
  React.ThHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <th
    ref={ref}
    className={cn(
      'h-10 px-2 text-left align-middle font-medium text-muted-foreground [&:has([role=checkbox])]:pr-0 [&>[role=checkbox]]:translate-y-[2px]',
      className,
    )}
    {...props}
  />
));
TableHead.displayName = 'TableHead';

const TableCell = React.forwardRef<
  HTMLTableCellElement,
  React.TdHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <td
    ref={ref}
    className={cn(
      'p-2 align-middle [&:has([role=checkbox])]:pr-0 [&>[role
... [19137 more characters]
````
</details>

Design settled. The points that matter:
- "Complete" includes pin and unpin, so I'm adding two types.
- Drafts stay silent until published.
- Times get one shared formatter.

Writing the code now.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/edit.py <<'EOF'
import re,sys
def sub(f,a,b,c=1):
    s=open(f).read(); n=s.count(a)
    assert n==c or c==0, (f,a,n)
    open(f,'w').write(s.replace(a,b))
EOF
cat > /tmp/e1.py <<'EOF'
exec(open('/tmp/edit.py').read())
f='testing/mocks/db.ts'
sub(f,"    createdAt: Date.now,\n  },\n};","""    createdAt: Date.now,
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
};""")
f='testing/mocks/utils.ts'
sub(f,"import { db } from './db';","import { ActivityType } from '@/types/api';\n\nimport { db, persistDb } from './db';")
open(f,'a').write("""
// Every handler that changes a discussion, or something in it, calls this after
// the change. What is done to a draft is private and is not recorded.
export const recordActivity = async (
  type: ActivityType,
  discussionId: string,
  actorId: string,
) => {
  db.activity.create({ type, discussionId, actorId });
  await persistDb('activity');
};

export const findMute = (userId: string, discussionId: string) =>
  db.mute.findFirst({
    where: {
      userId: { equals: userId },
      discussionId: { equals: discussionId },
    },
  });

export const isMuted = (userId: string, discussionId: string) =>
  findMute(userId, discussionId) !== null;
""")
f='testing/mocks/handlers/discussions.ts'
sub(f,"""  closedResponse,
} from '../utils';""","""  closedResponse,
  recordActivity,
  findMute,
  isMuted,
} from '../utils';""")
sub(f,"const parsePage","export const parsePage")
sub(f,"""const toAnswer = <T extends { authorId: string; teamId: string } | null>(
  discussion: T,
) => discussion && hideFormerAuthor(discussion, discussion.teamId);
""","""// `muted` is about the person who asks
const toAnswer = <
  T extends { id: string; authorId: string; teamId: string } | null,
>(
  discussion: T,
  userId: string,
) =>
  discussion && {
    ...hideFormerAuthor(discussion, discussion.teamId),
    muted: isMuted(userId, discussion.id),
  };
""")
sub(f,"toAnswer(discussion));","toAnswer(discussion, user.id));",5)
sub(f,"""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    return HttpResponse.json(toAnswer(result));""","""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    await recordActivity(
      pinned ? 'discussion_pinned' : 'discussion_unpinned',
      discussionId,
      user.id,
    );
    return HttpResponse.json(toAnswer(result, user.id));""")
sub(f,"""    const result = db.discussion.update({ where, data: { closed } });
    await persistDb('discussion');
    return HttpResponse.json(toAnswer(result));""","""    const result = db.discussion.update({ where, data: { closed } });
    await persistDb('discussion');
    await recordActivity(
      closed ? 'discussion_cl
... [16249 more characters]
````
<details><summary>result (error), 2074 chars</summary>

````
Exit code 1
Traceback (most recent call last):
  File "/tmp/e1.py", line 66, in <module>
    sub(f,"toAnswer(discussion));","toAnswer(discussion, user.id));",5)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 4, in sub
AssertionError: ('testing/mocks/handlers/discussions.ts', 'toAnswer(discussion));', 3)
46:        'import/no-restricted-paths': [
47-          'error',
48-          {
49-            zones: [
50-              // disables cross-feature imports:
51-              // eg. src/features/discussions should not import from src/features/comments, etc.
52-              {
53-                target: './src/features/auth',
54-                from: './src/features',
55-                except: ['./auth'],
56-              },
57-              {
58-                target: './src/features/comments',
59-                from: './src/features',
60-                except: ['./comments'],
61-              },
62-              {
63-                target: './src/features/discussions',
64-                from: './src/features',
65-                except: ['./discussions'],
66-              },
67-              {
68-                target: './src/features/teams',
69-                from: './src/features',
70-                except: ['./teams'],
71-              },
72-              {
73-                target: './src/features/users',
74-                from: './src/features',
75-                except: ['./users'],
76-              },
77-              // enforce unidirectional codebase:
78-
79-              // e.g. src/app can import from src/features but not the other way around
80-              {
81-                target: './src/features',
82-                from: './src/app',
83-              },
84-
85-              // e.g src/features and src/app can import from these shared modules but not the other way around
86-              {
87-                target: [
88-                  './src/components',
89-                  './src/hooks',
90-                  './src/lib',
91-                  './src/types',
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; python3 -I - <<'EOF'
s=open('/tmp/e1.py').read()
s=s.replace('"toAnswer(discussion, user.id));",5)','"toAnswer(discussion, user.id));",3)')
head="exec(open('/tmp/edit.py').read())\nf='testing/mocks/handlers/discussions.ts'\n"
rest=s[s.index('sub(f,"toAnswer(discussion));"'):]
open('/tmp/e2.py','w').write(head+rest)
EOF
python3 -I /tmp/e2.py && python3 -I - <<'EOF'
exec(open('/tmp/edit.py').read())
sub('../.eslintrc.cjs',"""          zones: [
            // disables cross-feature imports:
            // eg. src/features/discussions should not import from src/features/comments, etc.
            {""","""          zones: [
            // disables cross-feature imports:
            // eg. src/features/discussions should not import from src/features/comments, etc.
            {
              target: './src/features/activity',
              from: './src/features',
              except: ['./activity'],
            },
            {""",0) if False else None
s=open('../.eslintrc.cjs').read()
s=s.replace("""          {
            target: './src/features/auth',""","""          {
            target: './src/features/activity',
            from: './src/features',
            except: ['./activity'],
          },
          {
            target: './src/features/auth',""") if "features/activity" not in s else s
if "features/activity" not in s:
    import re
    m=re.search(r"( *)\{\n *target: './src/features/auth',",s); i=m.group(1)
    s=s[:m.start()]+f"{i}{{\n{i}  target: './src/features/activity',\n{i}  from: './src/features',\n{i}  except: ['./activity'],\n{i}}},\n"+s[m.start():]
open('../.eslintrc.cjs','w').write(s)
EOF
grep -n "features/activity" ../.eslintrc.cjs; cd ..; yarn -s check-types; yarn -s lint; npx prettier --write src .eslintrc.cjs | grep -v unchanged; git status --short
````
<details><summary>result, 1152 chars</summary>

````
53:                target: './src/features/activity',

/work/bulletproof-react/apps/react-vite/src/components/layouts/dashboard-layout.tsx
  1:9  error  Replace `⏎··Activity,⏎··Home,⏎··PanelLeft,⏎··Folder,⏎··Users,⏎··User2,⏎` with `·Activity,·Home,·PanelLeft,·Folder,·Users,·User2·`  prettier/prettier

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

src/components/layouts/dashboard-layout.tsx 17ms
src/index.css 26ms
 M .eslintrc.cjs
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
?? src/app/routes/app/activity.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/api/unmute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/activity.ts
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout src/index.css; cat src/features/discussions/utils/list-params.ts src/testing/data-generators.ts; mkdir -p src/app/routes/app/__tests__
cat > src/testing/mocks/handlers/__tests__/activity.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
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
  );

test('everything done in a discussion is recorded, with who did it', async () => {
  const { admin, member } = await setup();
  const { id } = (await call('POST', '/discussions', {
    title: 'Party',
    body: 'When?',
  })) .body;
  const path = `/discussions/${id}`;

  await call('PATCH', path, { title: 'Summer party', body: 'When?' });
  await call('PATCH', path, { body: 'Where?' });
  await call('PUT', `${path}/pin`);
  await call('DELETE', `${path}/pin`);
  await loginAsUser(member);
  const comment = (await call('POST', '/comments', {
    discussionId: id,
    body: 'July',
  })).body;
  await call('DELETE', `/comments/${comment.id}`);
  await loginAsUser(admin);
  await call('PUT', `${path}/close`);
  await call('DELETE', `${path}/close`);

  expect(await deeds()).toEqual(
    [
      'Ann Lee discussion_reopened',
      'Ann Lee discussion_closed',
      'Bo Ray comment_deleted',
      'Bo Ray comment_added',
      'Ann Lee discussion_unpinned',
      'Ann Lee discussion_pinned',
      'Ann Lee discussion_edited',
      'Ann Lee discussion_edited',
      'Ann Lee discussion_created',
    ].map((deed) => `${deed} Summer party`),
  );

  const [entry] = (await activity()).data;
  expect(Object.keys(entry).sort()).toEqual(
    ['
... [12896 more characters]
````
<details><summary>result, 5727 chars</summary>

````
Updated 1 path from the index
export const DISCUSSION_SORTS = ['newest', 'oldest', 'title'] as const;

export type DiscussionSort = (typeof DISCUSSION_SORTS)[number];

export type DiscussionListParams = {
  q: string;
  sort: DiscussionSort;
  page: number;
};

// the only place where the address of the discussions list is interpreted
export const parseDiscussionListParams = (
  searchParams: URLSearchParams,
): DiscussionListParams => {
  const sort = searchParams.get('sort');
  const page = searchParams.get('page') ?? '';

  return {
    q: (searchParams.get('q') ?? '').trim(),
    sort: DISCUSSION_SORTS.find((value) => value === sort) ?? 'newest',
    page: /^\d+$/.test(page) && Number(page) > 0 ? Number(page) : 1,
  };
};

// defaults are never written
export const toDiscussionListSearchParams = ({
  q,
  sort,
  page,
}: DiscussionListParams) => {
  const searchParams = new URLSearchParams();
  if (q) searchParams.set('q', q);
  if (sort !== 'newest') searchParams.set('sort', sort);
  if (page !== 1) searchParams.set('page', String(page));
  return searchParams;
};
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

export cons
... [3227 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
exec(open('/tmp/edit.py').read())
f='src/testing/mocks/handlers/__tests__/activity.test.ts'
sub(f,"expect(db.activity.getAll()).toEqual([]);","expect(\n    db.activity.getAll().filter((e) => e.discussionId === id),\n  ).toEqual([]);")
sub(f,"expect(db.activity.getAll().map((e) => e.discussionId)).toEqual([kept.id]);","""const left = db.activity.getAll().map((e) => e.discussionId);
  expect(left).toContain(kept.id);
  expect(left).not.toContain(gone.id);""")
sub(f,"test('signed out is 401', async () => {\n","test('signed out is 401', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
for f2 in [f,'src/testing/mocks/handlers/__tests__/discussions-mute.test.ts']:
    sub(f2,"import { env } from '@/config/env';","import Cookies from 'js-cookie';\n\nimport { env } from '@/config/env';")
    sub(f2,"import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
f='src/testing/mocks/handlers/__tests__/discussions-mute.test.ts'
sub(f,"test('signed out is 401', async () => {\n","test('signed out is 401', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
sub(f,"expect(db.mute.getAll()).toEqual([]);","expect(db.mute.getAll().filter((m) => m.discussionId === id)).toEqual([]);")
sub(f,"expect(db.mute.getAll().map((m) => m.discussionId)).toEqual([created.id]);","""const muted = db.mute.getAll().map((m) => m.discussionId);
  expect(muted).toContain(created.id);
  expect(muted).not.toContain(id);""")
f='src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx'
s=open(f).read().replace("expect(db.mute.getAll()).toHaveLength(1);","expect(mutes()).toHaveLength(1);").replace("expect(db.mute.getAll()).toHaveLength(0);","expect(mutes()).toHaveLength(0);")
s=s.replace("  await renderApp(","  const mutes = () => db.mute.getAll().filter((m) => m.discussionId === id);\n  await renderApp(")
open(f,'w').write(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' | grep -v unchanged; yarn vitest run 2>&1 | grep -v "^ *at " | grep -B5 -A30 "FAIL\|Test Files" | head -80; yarn -s check-types; yarn -s lint
````
<details><summary>result, 579 chars</summary>

````
src/testing/mocks/handlers/__tests__/activity.test.ts 18ms
 ✓ src/testing/mocks/__tests__/keep-mocking.test.ts  (1 test) 22ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 1016ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 1015ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 41ms

 Test Files  36 passed (36)
      Tests  148 passed (148)
   Start at  08:10:56
   Duration  74.56s (transform 1.67s, setup 28.02s, collect 26.44s, tests 132.41s, environment 19.23s, prepare 3.80s)

Done in 74.92s.
````
</details>

Tests, types and lint pass (148/148). Next: a small cleanup of the duplicated page parsing and one missing freshness test. After that I'll update the graph.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/utils/parse-page.ts <<'EOF'
// the `page` of an address: anything but a positive integer means 1
export const parsePage = (value: string | null) =>
  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
EOF
python3 -I - <<'EOF'
exec(open('/tmp/edit.py').read())
f='src/features/discussions/utils/list-params.ts'
sub(f,"export const DISCUSSION_SORTS","import { parsePage } from '@/utils/parse-page';\n\nexport const DISCUSSION_SORTS")
sub(f,"  const page = searchParams.get('page') ?? '';\n","")
sub(f,"page: /^\\d+$/.test(page) && Number(page) > 0 ? Number(page) : 1,","page: parsePage(searchParams.get('page')),")
f='src/features/activity/components/activity-list.tsx'
sub(f,"""  const value = Number(searchParams.get('page'));
  const page = Number.isInteger(value) && value > 0 ? value : 1;
""","""  const page = parsePage(searchParams.get('page'));
""")
sub(f,"import { formatDate } from '@/utils/format';","import { formatDate } from '@/utils/format';\nimport { parsePage } from '@/utils/parse-page';")
f='src/testing/mocks/handlers/discussions.ts'
s=open(f).read()
a=s.index("export const parsePage"); b=s.index("// only these fields")
s=s[:a]+s[b:]
s=s.replace("import { env } from '@/config/env';","import { env } from '@/config/env';\nimport { parsePage } from '@/utils/parse-page';")
open(f,'w').write(s)
f='src/testing/mocks/handlers/activity.ts'
sub(f,"import { isHiddenFrom, parsePage } from './discussions';","import { isHiddenFrom } from './discussions';")
sub(f,"import { env } from '@/config/env';","import { env } from '@/config/env';\nimport { parsePage } from '@/utils/parse-page';")
f='src/app/routes/app/__tests__/activity.test.tsx'
sub(f,"""test('says so when there is nothing'""","""test('a new visit shows what happened since the last one', async () => {
  const { router, id, user } = await setup(1);
  await screen.findByRole('list', { name: 'Activity' });

  await router.navigate('/');
  db.activity.create({
    type: 'discussion_closed',
    actorId: user.id,
    discussionId: id,
  });
  await router.navigate(PATH);

  await waitFor(() => expect(items()).toHaveLength(2), { timeout: 4000 });
});

test('says so when there is nothing'""")
sub(f,"const utils = await renderApp(<ActivityRoute />, { user, url, path: PATH });","""const utils = await renderApp(<ActivityRoute />, {
    user,
    url,
    path: PATH,
    routes: [{ path: '/', element: <p>Home page</p> }],
  });""")
EOF
npx prettier --write 'src/**/*.{ts,tsx}' | grep -v unchanged
T="src/testing/mocks/handlers/__tests__/activity.test.ts src/testing/mocks/handlers/__tests__/discussions-mute.test.ts src/app/routes/app/__tests__/activity.test.tsx"
git add -A
mut(){ cp "$1" /tmp/bak; python3 -I -c "import sys;p,a,b=sys.argv[1:];s=open(p).read();assert a in s,a;open(p,'w').write(s.replace(a,b,1))" "$1" "$2" "$3" || return; r=$(yarn -s vitest run $T 2>&1 | grep -E "^ +Tests " ); echo "$2 => $r"; cp /tmp/bak "$1"; }
H=src/testing/
... [653 more characters]
````
<details><summary>result, 623 chars</summary>

````
b.createdAt - a.createdAt =>       Tests  4 failed | 13 passed (17)
PAGE_SIZE = 20 =>       Tests  4 failed | 13 passed (17)
teamId: { equals: user!.teamId } } }) =>       Tests  7 failed | 10 passed (17)
!isMuted(user!.id, discussion.id) =>       Tests  2 failed | 15 passed (17)
userId: { equals: userId }, =>       Tests  2 failed | 15 passed (17)
isChanged && !result.draft =>       Tests  3 failed | 14 passed (17)
db.activity.deleteMany({ where }); =>       Tests  2 failed | 15 passed (17)
if (result) { =>       Tests  1 failed | 16 passed (17)
gcTime: 0,
    staleTime: 0, =>       Tests  1 failed | 16 passed (17)
````
</details>

The mutation checks each made a test fail. Next, a real-browser check: the existing e2e smoke test plus a scripted pass through the new flow.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts .env e2e/tests/auth.setup.ts; cat e2e/tests/smoke.spec.ts | head -30; which playwright; npm ls -g 2>/dev/null | grep playwright; ls node_modules/@playwright node_modules/.bin/playwright
````
<details><summary>result, 4494 chars</summary>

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
  await page.getByLabel('Password').
... [1994 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; EXE=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome 2>/dev/null | head -1); [ -z "$EXE" ] && EXE=/opt/pw-browsers/chromium; echo $EXE
cat > pw.tmp.config.ts <<EOF
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  timeout: 90000,
  webServer: { ...base.webServer, timeout: 60000 },
  use: { ...base.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '$EXE' } },
  projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '$EXE' } } })),
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('activity and mute', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('When?');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('row', { name: /Summer party/ }).getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByRole('list', { name: 'Activity' })).toContainText('closed Summer party');
  await page.reload();
  await expect(page.getByRole('list', { name: 'Activity' })).toContainText('created Summer party');
  await page.screenshot({ path: '/tmp/activity.png' });
  await page.getByRole('list', { name: 'Activity' }).getByRole('link', { name: 'Summer party' }).first().click();
  await page.getByRole('button', { name: 'Mute' }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.screenshot({ path: '/tmp/discussion.png' });
  await page.reload();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByRole('list', { name: 'Activity' }).getByText('Summer party')).toHaveCount(0);
});
EOF
ls e2e; timeout 400 yarn -s playwright test -c pw.tmp.config.ts 2>&1 | tail -40
````
<details><summary>result, 635 chars</summary>

````
/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
tests

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › activity and mute
[1A[2K  4 passed (38.5s)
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
cd /work/bulletproof-react/apps/react-vite; rm -rf pw.tmp.config.ts e2e/tests/zz-tmp.spec.ts e2e/.auth playwright-report test-results; git status --short | grep -v "^[AM] "; git diff --stat; ls -a | grep mocked; mkdir -p /work/handoff; ls /work/handoff
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

The flow works in Chromium, and the existing e2e tests pass. Now the spec graph.


**22. Bash** 
````
cd /work/bulletproof-react; ursus new --help; cat specgraph/nodes/features/TEAM.json specgraph/nodes/policies/POL-COUNTS.json
````
<details><summary>result, 2222 chars</summary>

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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "TEAM",
  "type": "feature",
  "title": "People in the team",
  "description": "How apps/react-vite, including its mocked API, treats the people of a team and those who were removed from it.",
  "links": {
    "contains": [
      "DOM-FORMER-MEMBER",
      "TEAM-FORMER-NAME"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-COUNTS",
  "type": "policy",
  "title": "Numbers of things above 99 are shown as 99+",
  "statement": "Wherever the app shows a number of things, a number above 99 is shown as `99+`, with the noun in the singular for exactly 1 (`1 comment`, `99+ comments`), using `formatCount` of src/utils/format.ts. Page numbers are positions, not numbers of things; limits named in messages and numbers in API answers stay exact.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts",
      "asserts": [
        "99 is shown as such and 100 as `99+`"
      ]
    }
  ],
  "links": {
    "constrains": [
      "DISC",
      "FORMS",
      "TEAM"
    ]
  }
}
````
</details>

**23. Bash** 
````
cat > /tmp/graph.sh <<'EOF'
set -e
V='cd apps/react-vite && yarn vitest run'
HA=src/testing/mocks/handlers/__tests__/activity.test.ts
HM=src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
UA=src/app/routes/app/__tests__/activity.test.tsx
UM=src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
ursus new feature ACT --title "See what is new" --description "The Activity page of apps/react-vite and its part of the mocked API: what happened in the team's discussions, so that nobody has to ask." >/dev/null

ursus new domain DOM-ACT --parent ACT --title "Activity: what happened in the discussions" \
 --statement "An activity entry says that a person did something in a discussion at a time. Each of these makes exactly one entry of its type: creating a published discussion or publishing a draft (\`discussion_created\`), changing the title or body of a published discussion (\`discussion_edited\`), pinning (\`discussion_pinned\`), unpinning (\`discussion_unpinned\`), closing (\`discussion_closed\`), reopening (\`discussion_reopened\`), adding a comment (\`comment_added\`), deleting a comment (\`comment_deleted\`). A request that is refused or changes nothing makes none. Nothing done to a draft makes one: it is private (DOM-DISC-DRAFT). Muting and unmuting make none: they are personal and happen to nobody else. Deleting a discussion removes its entries. Changes made before entries were recorded have none. Decided for the owner: pin and unpin count as things done in a discussion and have their own types; publishing is shown as creating; saving a form unchanged is not an edit; a person's own deeds are listed for them too." \
 --verification "$V $HA" --assert "each deed makes one entry of its type" --assert "drafts, refusals, repeats, mute and unmute make none" --assert "entries go with their discussion" >/dev/null

ursus new api_contract API-ACT --parent ACT --title "GET /activity" \
 --statement "GET {API_URL}/activity takes optional \`page\` (positive integer; anything else means 1). 200 body: \`{ data: { id, type, actorName, discussionId, discussionTitle, createdAt }[], meta: { page, total, totalPages } }\`, 401 when signed out. It lists the entries (DOM-ACT) of the discussions of the caller's team that the caller can see and has not muted, newest first, 20 per page; of equal times the one recorded later comes first. \`total\` and \`totalPages\` count only these; a page past the end has empty \`data\`. \`actorName\` is first and last name joined by a space, \`Former member\` for somebody who left the team. \`discussionTitle\` is the title the discussion has now." \
 --verification "$V $HA" --assert "fields, order, 20 per page, meta, own team only, former member, 401" >/dev/null

ursus new behavior ACT-API --parent ACT --title "API records what is done and lists it" \
 --expectation "When anybody changes something in a discussion, the mocked API records it, and GET /activity lists it as API-ACT says." \
 --verification "$V $HA $HM" -
... [8072 more characters]
````
<details><summary>result, 4744 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DISC, POL-DISC-CODE, API-DISC-LIST, API-DISC-DRAFT, POL-NO-SUCCESS-NOTE, DOM-DISC-CLOSE, DOM-FORMER-MEMBER, POL-CONFIRM, POL-COUNTS, ACT, DOM-ACT, API-ACT, ACT-API, ACT-PAGE, DOM-DISC-MUTE, API-DISC-MUTE, DISC-API-MUTE, DISC-MUTE-UI, POL-ACT-COMPLETE, POL-MUTE-QUIET, POL-TIMES
Changed only in what binds no other node: DISC-API-PRIVATE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
DISC-API-DRAFT	API saves, publishes and restricts drafts	via API-DISC-DRAFT
API-DISC-CLOSE	Close and reopen endpoints, `closed` and 409	via DOM-DISC-CLOSE
DISC-API-CLOSE	API closes discussions and refuses to change closed ones	via DOM-DISC-CLOSE
DISC-CLOSE-UI	Admins close and reopen on the page; nothing else is offered while closed	via DOM-DISC-CLOSE
TEAM-FORMER-NAME	Authors who left are shown as Former member	via DOM-FORMER-MEMBER

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, FORMS, DOM-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-SESSION, FORM-DISCARD, FORM-MOCK-STAYS, TEAM, API-DISC-CLOSE, DISC-API-CLOSE, DISC-CLOSE-UI, DISC-COUNT, TEAM-FORMER-NAME
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
API-DISC-DRAFT	Draft field, publish endpoint and answers about drafts	binds DISC-API-DRAFT, DISC-DRAFT-UI
POL-NO-SUCCESS-NOTE	New actions raise no success notification	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, FORMS, DOM-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-SESSION, FORM-DISCARD, FORM-MOCK-STAYS, TEAM, API-DISC-CLOSE, DISC-API-CLOSE, DISC-CLOSE-UI, DISC-COUNT, TEAM-FORMER-NAME
DOM-FORMER-MEMBER	Somebody who left the team is only a `Former member`	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DIS
... [2244 more characters]
````
</details>

**24. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess: which deeds count** (major). The request lists six types "so far" but asks for completeness; pin and unpin are things done to a discussion and had none. Added `discussion_pinned` / `discussion_unpinned`.
- **Guess: drafts vs. completeness** (major). "Whatever anybody does" conflicts with DOM-DISC-DRAFT (nobody may learn of a draft). Nothing done to a draft is recorded; publishing records `discussion_created`.
- **Guess: "anywhere else the app points out what is new"** (minor). Searched the app and found no badge or unread marker besides the new activity page. Wrote it as policy POL-MUTE-QUIET for later places.
- **Repo: mock db survives between tests of one file** (minor). `resetDb` only clears localStorage, and the auth cookie stays. My "nothing was recorded" and "401" tests failed; filtered by id and removed the cookie.
- **Repo: `prettier --write src` also rewrites `src/index.css`** (minor). Reverted it and limited prettier to ts/tsx.
- **ursus: `affected --since` output for a new rule** (minor). A policy constraining a feature lists every bound node id once per rule, so ten near-identical long lines bury the short "built on a change" list. Wanted them grouped by identical node set. Read the first list in full.
- **Workstation: e2e browser** (minor). The repository's Playwright needed `executablePath` for the preinstalled Chromium; used a temporary config, not committed.
EOF
cd apps/react-vite; yarn vitest run 2>&1 | tail -6; yarn -s check-types && echo TYPES-OK; yarn -s lint && echo LINT-OK; cd ../..; git add -A; git status --short; ursus check --strict
git commit -q -F - <<'EOF'
Add the Activity page, muting of discussions and Today/Yesterday times

/app/activity and GET /activity list what happened in the team's
discussions, 20 per page. Each person can mute a discussion, which then
no longer appears in their activity. All times read `Today, 14:05`,
`Yesterday, 14:05` or `3 Mar 2026, 14:05`.

Open decisions:
- pin and unpin are recorded as `discussion_pinned`/`discussion_unpinned`; alternative: leave them out (DOM-ACT)
- nothing done to a draft is recorded, publishing is `discussion_created`; alternative: entries only the author sees (DOM-ACT)
- an edit that changes nothing, a repeated action and mute/unmute make no entry; alternative: record requests (DOM-ACT)
- a person's own deeds are in their activity; alternative: only others' (DOM-ACT)
- entries show the current title and `Former member` for people who left; alternative: names and titles as they were (API-ACT)
- muting hides past entries too and unmuting brings them back; alternative: only from muting on (DOM-DISC-MUTE)
- every role can mute, also drafts and closed discussions (DISC-MUTE-UI)
- the activity is fetched on every visit and not polled (ACT-PAGE)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/.eslintrc.cjs; git status --short; git log --oneline
... [10 more characters]
````
<details><summary>result, 3807 chars</summary>

````
      Tests  1 failed | 148 passed (149)
   Start at  08:16:56
   Duration  65.71s (transform 2.71s, setup 19.08s, collect 22.44s, tests 132.97s, environment 12.66s, prepare 2.47s)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
[96msrc/app/routes/app/__tests__/activity.test.tsx[0m:[93m89[0m:[93m14[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m89[0m     actorId: user.id,
[7m  [0m [91m             ~~~~[0m

[96msrc/app/routes/app/__tests__/activity.test.tsx[0m:[93m89[0m:[93m19[0m - [91merror[0m[90m TS2339: [0mProperty 'id' does not exist on type '{ user: Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; ... 4 more ...; mute: { ...; }; }, "user">; jwt: string; }'.

[7m89[0m     actorId: user.id,
[7m  [0m [91m                  ~~[0m


Found 2 errors in the same file, starting at: src/app/routes/app/__tests__/activity.test.tsx[90m:89[0m

LINT-OK
M  apps/react-vite/.eslintrc.cjs
M  apps/react-vite/src/app/router.tsx
A  apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
A  apps/react-vite/src/app/routes/app/activity.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/config/paths.ts
A  apps/react-vite/src/features/activity/api/get-activity.ts
A  apps/react-vite/src/features/activity/components/activity-list.tsx
A  apps/react-vite/src/features/discussions/api/mute-discussion.ts
A  apps/react-vite/src/features/discussions/api/unmute-discussion.ts
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
A  apps/react-vite/src/features/discussions/components/mute-discussion.tsx
M  apps/react-vite/src/features/discussions/utils/list-params.ts
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/activity.test.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
A  apps/react-vite/src/testing/mocks/handlers/activity.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  apps/react-vite/src/utils
... [1307 more characters]
````
</details>

The final run found one failing test and a type error in my new freshness test, and the commit had already gone through. Fixing both and amending.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | grep -v "^ *at " | grep -A25 "FAIL" | head -40; sed -n 70,100p src/app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 1911 chars</summary>

````
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > a new visit shows what happened since the last one
AssertionError: expected [ <li …(1)>…(2)</li> ] to have a length of 2 but got 1

Ignored nodes: comments, script, style
[36m<html>[39m
  [36m<head>[39m
    [36m<title>[39m
      [0mActivity | Bulletproof React[0m
    [36m</title>[39m
    [36m<meta[39m
      [33mcontent[39m=[32m""[39m
      [33mdata-rh[39m=[32m"true"[39m
      [33mname[39m=[32m"description"[39m
    [36m/>[39m
  [36m</head>[39m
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
  await waitFor(() => expect(items()).toHaveLength(1), { timeout: 4000 });
  expect(router.state.location.search).toBe('?page=2');
});

test('a page past the end shows the last one', async () => {
  const { router } = await setup(21, `${PATH}?page=7`);

  await waitFor(() => expect(router.state.location.search).toBe('?page=2'), {
    timeout: 4000,
  });
});

test('a new visit shows what happened since the last one', async () => {
  const { router, id, user } = await setup(1);
  await screen.findByRole('list', { name: 'Activity' });

  await router.navigate('/');
  db.activity.create({
    type: 'discussion_closed',
    actorId: user.id,
    discussionId: id,
  });
  await router.navigate(PATH);

  await waitFor(() => expect(items()).toHaveLength(2), { timeout: 4000 });
});

test('says so when there is nothing', async () => {
  await setup(0);

  expect(await screen.findByText('No activity yet')).toBeInTheDocument();
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
exec(open('/tmp/edit.py').read())
f='src/app/routes/app/__tests__/activity.test.tsx'
sub(f,"return { ...utils, id };","return { ...utils, id, userId: user.id };")
sub(f,"const { router, id, user } = await setup(1);","const { router, id, userId } = await setup(1);")
sub(f,"actorId: user.id,\n    discussionId: id,\n  });\n  await router.navigate(PATH);","actorId: userId,\n    discussionId: id,\n  });\n  await router.navigate(PATH);")
sub(f,"await router.navigate('/');\n","await router.navigate('/');\n  // the page is gone before anything else happens\n  await screen.findByText('Home page');\n")
EOF
npx prettier --write src/app/routes/app/__tests__/activity.test.tsx >/dev/null
for i in 1 2; do yarn vitest run 2>&1 | grep -E "FAIL|Test Files|^ +Tests "; done; yarn -s check-types && echo TYPES-OK; yarn -s lint && echo LINT-OK
f=src/features/activity/api/get-activity.ts; sed -i 's/gcTime: 0,/gcTime: 300000,/; s/staleTime: 0,/staleTime: 60000,/' $f; yarn vitest run src/app/routes/app/__tests__/activity.test.tsx 2>&1 | grep -E "^ +Tests "; git checkout $f; git status --short
````
<details><summary>result, 249 chars</summary>

````
 Test Files  36 passed (36)
      Tests  149 passed (149)
 Test Files  36 passed (36)
      Tests  149 passed (149)
TYPES-OK
LINT-OK
      Tests  1 failed | 6 passed (7)
Updated 1 path from the index
 M src/app/routes/app/__tests__/activity.test.tsx
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react; cat >> /work/handoff/worklog.md <<'EOF'
- **My own slip: committed on a red check** (minor). I chained the final test and type run with the commit without stopping on failure. One new test was flaky (it did not wait for the page to unmount) and had a type error. Fixed and amended the same commit.
EOF
git commit -qa --amend --no-edit; ursus check --strict; ursus sync --code apps/react-vite/src apps/react-vite/.eslintrc.cjs; git status --short; git log --oneline | head -2
````
<details><summary>result, 236 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
f6e9cfd Add the Activity page, muting of discussions and Today/Yesterday times
55e8403 Close discussions, confirm publishing, count comments, name former members
````
</details>

The Activity page, muting and the new time format are built in `apps/react-vite`, with the spec graph updated, in one commit (`f6e9cfd`).

**What you get**
- **Activity:** a new navigation entry for everyone at `/app/activity`, 20 entries per page, backed by `GET /activity`.
- **Muting:** `Mute`/`Unmute` on each discussion's page, per person. A muted discussion stays in the list but drops out of that person's activity, which is currently the only place the app points out what's new.
- **Times:** all shown as `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`.

**Decisions I made for you** (also in the commit message, so you can overrule them)
- **Pin and unpin:** these show up too, as two new types, `discussion_pinned` and `discussion_unpinned`, because you asked for the activity to be complete.
- **Drafts:** nothing done to a draft is recorded, since nobody else may know it exists. Publishing shows as "created".
- **No entry:** saving without changes, repeating an action, refused requests, and muting or unmuting.
- **Your own actions:** they appear in your activity.
- **Names and titles:** entries show the discussion's current title, and "Former member" for people who have left.
- **Muting:** it also hides past entries, and unmuting brings them back. Any role can mute, including drafts and closed discussions.
- **Refreshing:** the page reloads its data on each visit but doesn't update while it stays open.

**Checks**
- **Tests:** 149 of 149 pass, on two full runs in a row.
- **Types and lint:** both clean.
- **Spec graph:** `ursus check --strict` and `ursus sync` pass.
- **Browser:** the existing end-to-end tests and a temporary one for the new flow passed in Chromium. Only a test file changed afterwards.
- **Do the tests catch breakage?** I deliberately broke the main rules (order, page size, team and mute filters, freshness, among others), and a test failed each time. I didn't run the new tests against the old code.

My first commit went in while one new test was flaky and had a type error. I fixed both and amended that commit.

**Existing problems in the mocked API, not changed**
- An admin of another team can delete a discussion or comment if they know its id.
- Creating a comment accepts an `authorId` or `createdAt` sent by the client. The activity records the real signed-in user regardless.

Both are worth fixing before a real backend copies this behaviour. The work log is at `/work/handoff/worklog.md`.
