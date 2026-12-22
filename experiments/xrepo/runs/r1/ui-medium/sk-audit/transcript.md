# ui-medium / sk-audit


**1. Bash** 
````
cat .claude/skills/ursus-audit/SKILL.md; ls /opt/ursus/docs specgraph specgraph/nodes; git status --short; ls /work/handoff
````
<details><summary>result, 1424 chars</summary>

````
---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints).
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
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
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat workflow.md cli.md concepts.md validation.md constraints.md
````
<details><summary>result, 2244 chars</summary>

````
<persisted-output>
Output too large (30.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/0a735ab1-9537-4e7b-880c-f03826097d4a/tool-results/bq03soek4.txt

Preview (first 2KB):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
...
</persisted-output>
Shell cwd was reset to /work/bulletproof-react
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus stats; ursus check --strict; echo rc=$?; find specgraph -type f | xargs wc -c; git log --oneline | head; ls apps/react-vite apps/react-vite/src -R | head -150
````
<details><summary>result, 3297 chars</summary>

````
nodes 17  edges 59  dangling 0
node types:
  api_contract	2
  behavior	10
  decision	1
  domain	2
  feature	1
  policy	1
edge types:
  constrains	29
  contains	15
  depends_on	8
  implements	7
ok: 0 error(s), 0 warning(s)
rc=0
 2159 specgraph/graph.json
  771 specgraph/nodes/domains/DOM-DISC-PIN.json
 1542 specgraph/nodes/domains/DOM-DISC-LIST.json
 1675 specgraph/nodes/policies/POL-DISC-CODE.json
 1608 specgraph/nodes/decisions/DEC-DISC-URL.json
 1235 specgraph/nodes/api_contracts/API-DISC-PIN.json
 1315 specgraph/nodes/api_contracts/API-DISC-LIST.json
 1095 specgraph/nodes/behaviors/DISC-LINK-LOGIN.json
 1544 specgraph/nodes/behaviors/DISC-FRESH.json
  937 specgraph/nodes/behaviors/DISC-API-WRITE.json
 1441 specgraph/nodes/behaviors/DISC-LINKS.json
  928 specgraph/nodes/behaviors/DISC-API-PIN.json
 1356 specgraph/nodes/behaviors/DISC-API-LIST.json
 2019 specgraph/nodes/behaviors/DISC-PIN-UI.json
 2501 specgraph/nodes/behaviors/DISC-SEARCH.json
 1280 specgraph/nodes/behaviors/DISC-EMPTY.json
 1419 specgraph/nodes/behaviors/DISC-SORT.json
  677 specgraph/nodes/features/DISC.json
25502 total
94c5c82 Add spec graph
c7d89be feat(react-vite): pin discussions from the list and keep it up to date
081bd11 feat(react-vite): search, sort and shareable links on the discussions page
7a3ebdb feat(react-vite): search, sort, page and pin discussions in the mock API
b0b474e Initial commit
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

apps/react-vite/__mocks__:
vitest-env.d.ts
zustand.ts

apps/react-vite/e2e:
tests

apps/react-vite/e2e/tests:
auth.setup.ts
profile.spec.ts
smoke.spec.ts

apps/react-vite/generators:
component

apps/react-vite/generators/component:
component.stories.tsx.hbs
component.tsx.hbs
index.cjs
index.ts.hbs

apps/react-vite/node_modules:
@adobe
@alloc
@ampproject
@aw-web-design
@babel
@base2
@bundled-es-modules
@colors
@discoveryjs
@emotion
@esbuild
@eslint
@eslint-community
@fal-works
@floating-ui
@hookform
@humanwhocodes
@inquirer
@isaacs
@jest
@joshwooding
@jridgewell
@ljharb
@mdx-js
@mswjs
@ndelangen
@ngneat
@nodelib
@open-draft
@pkgjs
@pkgr
@playwright
@pm2
@radix-ui
@rollup
@sinclair
@sinonjs
@storybook
@tailwindcss
@tanstack
@testing-library
@tootallnate
@types
@typescript-eslint
@ungap
@vitejs
@vitest
@yarnpkg
abab
abort-controller
accepts
acorn
acorn
... [797 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; sed -n 30,400p workflow.md
````
<details><summary>result, 4448 chars</summary>

````
## Keep spec and code in one commit

A change to behaviour lands as one commit that edits the code and the graph nodes it affects. Spec first, code first or both together is the author's choice; the commit is what must carry both, so history never holds code the graph does not describe (or the reverse).

- `ursus sync --code PATH...` enforces the mechanical half: every commit that touches a `--code` path must also touch the graph directory, or carry a trailer. See the [CLI reference](cli.md#sync).
- A change that alters no behaviour (refactor, CI, dependency bump, test mechanics) says so with the trailer `Spec: none (<reason>)`. When existing nodes already cover the change unedited, `Spec: ID[, ID...]` names them; every id must exist.
- `sync` only sees that the graph was touched, not that it was touched coherently. Whether the code does what the nodes say, and whether a behaviour change lacks a node, is judged by a reviewer: the `ursus-coherence` skill gives an agent the diff and `ursus context` for the touched nodes.
- A node the code does not satisfy yet (a new behavior, a decision not yet carried out) belongs in the commit that implements it. If a person asks for the spec first, the author says so, writes the `verification` as the exact test the implementer must add, and lists it under `Open decisions:` in the commit body.
- Choices the graph does not settle (an edge case, a dependency versus own code, an error behaviour) are listed under `Open decisions:` in the commit body, so the reviewer and the person see them.
- Run `sync` in CI over the pushed range and, optionally, as a `commit-msg` hook with `--staged`. Which paths count as code is the project's choice, so each project passes its own `--code` list.

### Review gate

Run the `ursus-coherence` skill as three independent reviewers on a small, fast model and take the majority verdict; merge their confirmed findings. Three small-model reviews cost less than one large-model review and disagree less often: a single review can flip its verdict on a borderline change when run again.

## After changing any node: run `affected`

Any node can reach others: a constraint or decision reaches what it constrains, a dependency reaches its dependents, a layer reaches everything below it. The graph records no per-node "checked against version N", so nothing marks the reached nodes stale; do it every time, before committing:

1. `ursus affected ID` for each node you changed (edited, added with links, superseded). 
... [1948 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 26133 chars</summary>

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
    }
  ]
}
=== nodes/api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC
... [23633 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; for i in $(ls specgraph/nodes/behaviors | sed 's/.json//'); do echo "== $i"; ursus context $i | grep -vE '^\s*$' | cut -c1-110 ; done 2>&1 | head -150; ursus context DISC-LINK-LOGIN | cut -c1-200
````
<details><summary>result, 11679 chars</summary>

````
== DISC-API-LIST
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds th
  "verification": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list
}
## Effective constraints (3)
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (p
- DOM-DISC-LIST (Discussion list: matching, ordering and paging) [direct]: A team's discussion list is defined
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes option
## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]
## Depends on, transitive (0)
== DISC-API-PIN
# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
{
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned st
  "verification": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.
}
## Effective constraints (4)
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (p
- DOM-DISC-PIN (Pinned discussion) [direct]: A discussion is pinned or not (`pinned: boolean`, false when crea
- API-DISC-LIST (GET /discussions with search, sort and page) [direct]: GET {API_URL}/discussions takes option
- API-DISC-PIN (Pin and unpin endpoints) [direct]: PUT {API_URL}/discussions/:discussionId/pin pins and DELETE
## Contained in (1)
- DISC (Find and pin discussions) [1 hop(s)]
## Depends on, transitive (1)
- DISC-API-LIST (List API searches, sorts and pages the team's discussions) [1 hop(s)]: When a signed-in user 
== DISC-API-WRITE
# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
{
  "expectation": "When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: 
  "verification": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-writ
  "constraints": [
    "Both handlers today spread the whole request body into the database; take only `title` and `body` from it
  ]
}
## Effective constraints (4)
- own: Both handlers today spread the whole request body into the database; take only `title` and `body` from 
- POL-DISC-CODE (Codebase conventions for the discussions work) [inherited]: All work is in apps/react-vite (p
- DO
... [9179 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git diff --stat b0b474e HEAD -- . ; find src -path '*__tests__*' -type f; time yarn vitest run 2>&1 | tail -40; yarn -s check-types; echo tc=$?; yarn -s lint 2>&1 | tail; echo lint done
````
<details><summary>result, 5689 chars</summary>

````
 .../__tests__/discussions-empty.test.tsx           |  43 +++++
 .../__tests__/discussions-fresh.test.tsx           | 159 +++++++++++++++++
 .../__tests__/discussions-links.test.tsx           |  79 +++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 111 ++++++++++++
 .../__tests__/discussions-search.test.tsx          | 190 +++++++++++++++++++++
 .../__tests__/discussions-sort.test.tsx            |  58 +++++++
 .../app/discussions/__tests__/discussions.test.tsx |   2 +-
 .../src/app/routes/app/discussions/discussions.tsx |   7 +-
 .../src/components/ui/table/pagination.tsx         |  17 +-
 .../features/discussions/api/get-discussions.ts    |  32 ++--
 .../src/features/discussions/api/pin-discussion.ts |  42 +++++
 .../features/discussions/api/update-discussion.ts  |  11 +-
 .../discussions/components/discussions-list.tsx    | 125 +++++++++++++-
 .../discussions/components/discussions-toolbar.tsx |  65 +++++++
 .../discussions/components/pin-discussion.tsx      |  45 +++++
 .../hooks/use-discussions-list-controls.ts         | 190 +++++++++++++++++++++
 .../src/features/discussions/utils/list-params.ts  |  51 ++++++
 .../src/lib/__tests__/redirect-to.test.tsx         |  55 ++++++
 apps/react-vite/src/lib/api-client.ts              |   3 +-
 apps/react-vite/src/lib/auth.tsx                   |   5 +-
 apps/react-vite/src/testing/discussions-page.ts    |  38 +++++
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../handlers/__tests__/discussions-list.test.ts    | 134 +++++++++++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 116 +++++++++++++
 .../handlers/__tests__/discussions-write.test.ts   |  62 +++++++
 .../src/testing/mocks/handlers/discussions.ts      | 154 +++++++++++++++--
 apps/react-vite/src/testing/test-utils.tsx         |  77 +++++++--
 apps/react-vite/src/types/api.ts                   |   1 +
 28 files changed, 1812 insertions(+), 61 deletions(-)
src/hooks/__tests__/use-disclosure.test.ts
src/lib/__tests__/redirect-to.test.tsx
src/lib/__tests__/authorization.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussio
... [3189 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/hooks/*.ts features/discussions/utils/list-params.ts features/discussions/components/{discussions-list,discussions-toolbar,pin-discussion}.tsx
````
<details><summary>result, 15598 chars</summary>

````
import { nanoid } from 'nanoid';
import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
} from 'react';
import {
  Location,
  useLocation,
  useNavigate,
  useNavigation,
} from 'react-router';

import {
  DiscussionSort,
  DiscussionsListParams,
  parseDiscussionsListParams,
  toDiscussionsSearchParams,
} from '../utils/list-params';

export const SEARCH_DEBOUNCE_MS = 300;

type ListNavigationState = {
  requestId?: string;
  replace?: boolean;
} | null;

const parseLocation = (location: Location) =>
  parseDiscussionsListParams(new URLSearchParams(location.search));

export const useDiscussionsListControls = () => {
  const location = useLocation();
  const navigation = useNavigation();
  const navigate = useNavigate();

  const pending = navigation.location;
  const isLeaving = !!pending && pending.pathname !== location.pathname;

  const params = parseLocation(location);
  // While a route loader runs, the address still holds the old values.
  const requestedParams = parseLocation(
    pending && !isLeaving ? pending : location,
  );

  const [searchText, setSearchText] = useState(params.q);

  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  // Navigations after which the search box keeps its text.
  const ownRequests = useRef(new Set<string>());
  // Read by the debounce timer, which outlives the render that started it.
  const router = useRef({ location, pending });

  useLayoutEffect(() => {
    router.current = { location, pending };
  });

  const cancelPendingSearch = useCallback(() => {
    if (timer.current !== null) clearTimeout(timer.current);
    timer.current = null;
  }, []);

  const isOwn = useCallback(
    ({ state }: Location) =>
      ownRequests.current.has((state as ListNavigationState)?.requestId ?? ''),
    [],
  );

  // Leaving the page, or a navigation made elsewhere, drops a pending search.
  useLayoutEffect(() => {
    if (pending && (isLeaving || !isOwn(pending))) cancelPendingSearch();
  }, [pending, isLeaving, isOwn, cancelPendingSearch]);

  // An address changed elsewhere (Back, a link) is shown in the search box.
  const shownKey = useRef(location.key);
  useLayoutEffect(() => {
    if (shownKey.current === location.key) return;
    shownKey.current = location.key;

    const requestId = (location.state as ListNavigationState)?.requestId;
    if (ownRequests.current.delete(requestId ?? '')) return;

    cancelPendingSearch();
    setSearchText(params.q);
  }, [location, params
... [13098 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts features/discussions/api/*.ts app/routes/app/discussions/discussions.tsx components/ui/table/pagination.tsx; git diff b0b474e HEAD -- lib types testing/mocks/db.ts
````
<details><summary>result, 25991 chars</summary>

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

type DiscussionBody = {
  title: string;
  body: string;
};

const PAGE_SIZE = 10;
const MAX_PINNED = 3;

// Clients may only write these fields; anything else in the request is ignored.
const pickDiscussionInput = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

type ListedDiscussion = {
  title: string;
  createdAt: number;
  pinned: boolean;
};

type Compare = (a: ListedDiscussion, b: ListedDiscussion) => number;

const newestFirst: Compare = (a, b) => b.createdAt - a.createdAt;

const sortComparators: Record<string, Compare> = {
  newest: newestFirst,
  oldest: (a, b) => a.createdAt - b.createdAt,
  title: (a, b) =>
    a.title.localeCompare(b.title, undefined, { sensitivity: 'accent' }) ||
    newestFirst(a, b),
};

const parseSort = (sort: string | null) =>
  sort && Object.hasOwn(sortComparators, sort)
    ? sortComparators[sort]
    : newestFirst;

const parsePage = (value: string | null) => {
  const page = Number(value);
  return /^\d+$/.test(value ?? '') && Number.isSafeInteger(page) && page > 0
    ? page
    : 1;
};

const setPinned = async ({
  cookies,
  discussionId,
  pinned,
}: {
  cookies: Record<string, string>;
  discussionId: string;
  pinned: boolean;
}) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Unauthorized' }, { status: 403 });
    }

    const where = {
      id: { equals: discussionId },
      teamId: { equals: user.teamId },
    };
    const discussion = db.discussion.findFirst({ where });

    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }

    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);
    }

    if (pinned) {
      const pinnedCount = db.discussion.count({
        where: {
          teamId: { equals: user.teamId },
          pinned: { equals: true },
        },
      });

      if (pinnedCount >= MAX_PINNED) {
        return HttpResponse.json(
          { message: `You can pin at most ${MAX_PINNED} discussions
... [23491 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/__tests__/redirect-to.test.tsx testing/mocks/handlers/__tests__/*.ts app/routes/app/discussions/__tests__/discussions-{empty,links,sort,pin}.test.tsx
````
<details><summary>result, 19618 chars</summary>

````
import { HttpResponse, http } from 'msw';
import { useLocation } from 'react-router';

import { env } from '@/config/env';
import { server } from '@/testing/mocks/server';
import { renderApp, screen } from '@/testing/test-utils';

import { api } from '../api-client';
import { ProtectedRoute } from '../auth';

const target = '/app/discussions?q=a&page=2';

const redirectToOf = (href: string) =>
  new URL(href, 'http://app').searchParams.get('redirectTo');

afterEach(() => {
  vi.unstubAllGlobals();
});

test('ProtectedRoute keeps path and query in redirectTo', async () => {
  const Login = () => <div>login {useLocation().search}</div>;

  const { router } = await renderApp(
    <ProtectedRoute>
      <div>secret</div>
    </ProtectedRoute>,
    {
      user: null,
      path: '/app/discussions',
      url: target,
      routes: [{ path: '/auth/login', element: <Login /> }],
    },
  );

  await screen.findByText(/^login/);
  expect(redirectToOf(router.state.location.search)).toBe(target);
});

test('a 401 keeps path and query in redirectTo', async () => {
  server.use(
    http.get(`${env.API_URL}/discussions`, () =>
      HttpResponse.json({ message: 'Unauthorized' }, { status: 401 }),
    ),
  );
  const location = {
    pathname: '/app/discussions',
    search: '?q=a&page=2',
    href: `http://localhost:3000${target}`,
  };
  vi.stubGlobal('location', location);

  await expect(api.get('/discussions')).rejects.toThrow();

  expect(redirectToOf(location.href)).toBe(target);
});
import {
  callApi,
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setupTeam = async () => {
  const user = await createUser({ teamId: crypto.randomUUID() });
  await loginAsUser(user);

  // the higher `createdAt`, the newer
  const add = (title: string, createdAt: number, overrides = {}) =>
    createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...overrides,
    });

  return { user, add };
};

const list = async (params: Record<string, string> = {}) => {
  const { status, body } = await callApi(
    'GET',
    `/discussions?${new URLSearchParams(params)}`,
  );
  expect(status).toBe(200);
  return {
    titles: body.data.map((d: { title: string }) => d.title) as string[],
    meta: body.meta,
    data: body.data,
  };
};

const range = (length: number) => Array.from({ length }, (_, i) => i + 1);

test('searches titles of all pages, literally and ignoring case', async () => {
  const {
... [17118 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-{search,fresh}.test.tsx testing/discussions-page.ts testing/test-utils.tsx
````
<details><summary>result, 15009 chars</summary>

````
import {
  createTeamUser,
  recordListRequests,
  rowTitles,
  seedDiscussions,
} from '@/testing/discussions-page';
import {
  act,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import { clientLoader, default as DiscussionsRoute } from '../discussions';

const path = '/app/discussions';

// 'Zebra alpha' is the oldest of twelve, so it is on page 2 of the default list
const titles = [
  'Zebra alpha',
  ...Array.from({ length: 10 }, (_, i) => `Filler ${i}`),
  'Zebra omega',
];

const sleep = (ms: number) =>
  act(() => new Promise<void>((resolve) => setTimeout(resolve, ms)));

const setup = async ({ url = path, ...options }: Record<string, any> = {}) => {
  const user = await createTeamUser();
  await seedDiscussions(user, titles);
  const utils = await renderApp(<DiscussionsRoute />, {
    user,
    path,
    url,
    ...options,
  });
  await screen.findByRole('table', {}, { timeout: 4000 });
  return utils;
};

const searchBox = () => screen.getByLabelText('Search discussions');

const expectRows = (expected: string[]) =>
  waitFor(
    () => expect(rowTitles(screen.getByRole('table'))).toEqual(expected),
    { timeout: 4000 },
  );

const loaderOptions = {
  clientLoader,
  routes: [
    {
      path: '/elsewhere',
      loader: () => new Promise((resolve) => setTimeout(resolve, 600, null)),
      element: <div>Elsewhere page</div>,
    },
  ],
};

test('typing a word makes one request and shows the matches', async () => {
  const { router } = await setup({ url: `${path}?page=2` });
  const requests = recordListRequests();

  await userEvent.type(searchBox(), 'zebra');

  await expectRows(['Zebra omega', 'Zebra alpha']);
  await sleep(400);
  expect(requests.map((r) => r.get('q'))).toEqual(['zebra']);
  expect(router.state.location.search).toBe('?q=zebra');
  expect(router.state.historyAction).toBe('REPLACE');
  expect(searchBox()).toHaveFocus();
  expect(searchBox()).toHaveValue('zebra');
});

test('a whitespace-only term writes no q and keeps the page', async () => {
  const { router } = await setup({ url: `${path}?page=2` });

  await userEvent.type(searchBox(), '   ');
  await sleep(500);

  expect(router.state.location.search).toBe('?page=2');
  expect(searchBox()).toHaveValue('   ');
});

test.each([
  ['without', {}],
  ['with', loaderOptions],
])(
  'a sort change before the pause ends keeps both (%s loader)',
  async (_, options) => {
    const { router } = await setup(options);

    await userEvent.type(sear
... [12509 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/api-client.ts src/lib/auth.tsx src/testing/mocks/utils.ts src/testing/mocks/db.ts src/app/router.tsx src/app/routes/app/discussions/discussion.tsx; cat e2e/tests/smoke.spec.ts playwright.config.ts mock-server.ts; cat package.json | head -30
````
<details><summary>result, 19939 chars</summary>

````
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotifications } from '@/components/ui/notifications';
import { env } from '@/config/env';
import { paths } from '@/config/paths';

function authRequestInterceptor(config: InternalAxiosRequestConfig) {
  if (config.headers) {
    config.headers.Accept = 'application/json';
  }

  config.withCredentials = true;
  return config;
}

export const api = Axios.create({
  baseURL: env.API_URL,
});

api.interceptors.request.use(authRequestInterceptor);
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    const message = error.response?.data?.message || error.message;
    useNotifications.getState().addNotification({
      type: 'error',
      title: 'Error',
      message,
    });

    if (error.response?.status === 401) {
      const searchParams = new URLSearchParams();
      const redirectTo =
        searchParams.get('redirectTo') ||
        window.location.pathname + window.location.search;
      window.location.href = paths.auth.login.getHref(redirectTo);
    }

    return Promise.reject(error);
  },
);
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
          teamName: z.string().min(1, 'Requi
... [17439 more characters]
````
</details>

I'm reading the code and tests against each node now; all 57 tests, type check and lint pass. Next I'm probing the gaps with temporary mutations.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/table/table.tsx src/lib/react-query.ts; cat src/features/discussions/components/{delete,create,update}-discussion.tsx; grep -rn "TablePagination\|pagination=" src --include=*.tsx | grep -v __tests__
````
<details><summary>result, 11603 chars</summary>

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
... [9103 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
T=src/app/routes/app/discussions/__tests__; A=src/features/discussions/api; H=src/features/discussions/hooks/use-discussions-list-controls.ts
m(){ name="$1"; file="$2"; expr="$3"; shift 3; sed -i "$expr" "$file"; if git diff --quiet -- "$file"; then echo "$name: NOT APPLIED"; return; fi; out=$(timeout 200 yarn -s vitest run "$@" 2>&1); rc=$?; git checkout -q -- "$file"; echo "== $name rc=$rc"; echo "$out" | grep -E "Tests  |✗|×|FAIL" | head -6; }
m debounce20 $H 's/SEARCH_DEBOUNCE_MS = 300/SEARCH_DEBOUNCE_MS = 20/' $T/discussions-search.test.tsx
m debounce900 $H 's/SEARCH_DEBOUNCE_MS = 300/SEARCH_DEBOUNCE_MS = 900/' $T/discussions-search.test.tsx
for f in create delete pin update; do m "$f-refetch-active-only" $A/$f-discussion.ts "s/queryClient.invalidateQueries({/queryClient.refetchQueries({ type: 'active',/" $T; done
m no-persist-pin src/testing/mocks/handlers/discussions.ts "/db.discussion.update({ where, data: { pinned } });/{n;d}" src/testing/mocks/handlers
m login-drops-query src/app/routes/auth/login.tsx 's/navigate(/navigate(redirectTo ? redirectTo.split("?")[0] : /' src/lib/__tests__
git status --short; grep -n "redirectTo" -B2 -A8 src/app/routes/auth/login.tsx; grep -n "login" -A6 src/config/paths.ts; cat .env* | grep -v '^#'; ls -a; git check-ignore -v mocked-db.json e2e/.auth test-results playwright-report
````
<details><summary>result, 2942 chars</summary>

````
== debounce20 rc=1
   × a sort change before the pause ends keeps both (with loader) 1413ms
   × a search while a sort is loading keeps the sort 4844ms
 FAIL  src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > a sort change before the pause ends keeps both (with loader)
 FAIL  src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > a search while a sort is loading keeps the sort
      Tests  2 failed | 8 passed (10)
== debounce900 rc=0
      Tests  10 passed (10)
== create-refetch-active-only rc=0
      Tests  27 passed (27)
== delete-refetch-active-only rc=0
      Tests  27 passed (27)
== pin-refetch-active-only rc=1
   × should create, render and delete discussions 6993ms
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
      Tests  1 failed | 26 passed (27)
== update-refetch-active-only rc=1
   × an edited title is in the list shown next, with its new matches and order 5516ms
   × a search while a sort is loading keeps the sort 5056ms
 FAIL  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > an edited title is in the list shown next, with its new matches and order
 FAIL  src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > a search while a sort is loading keeps the sort
      Tests  2 failed | 25 passed (27)
== no-persist-pin rc=0
      Tests  11 passed (11)
== login-drops-query rc=0
      Tests  6 passed (6)
8-  const navigate = useNavigate();
9-  const [searchParams] = useSearchParams();
10:  const redirectTo = searchParams.get('redirectTo');
11-
12-  return (
13-    <AuthLayout title="Log in to your account">
14-      <LoginForm
15-        onSuccess={() => {
16-          navigate(
17:            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
18-            {
19-              replace: true,
20-            },
21-          );
22-        }}
23-      />
24-    </AuthLayout>
25-  );
13:    login: {
14:      path: '/auth/login',
15-      getHref: (redirectTo?: string | null | undefined) =>
16:        `/auth/login${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
17-    },
18-  },
19-
20-  app: {
21-    root: {
22-      path: '/app',
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_AP
... [442 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for i in 1 2 3 4; do echo "run $i"; timeout 200 yarn -s vitest run 2>&1 | grep -E "Tests  |Test Files|^ FAIL|Error: Test timed" | head -8; done; nproc; git status --short
````
<details><summary>result, 249 chars</summary>

````
run 1
 Test Files  22 passed (22)
      Tests  57 passed (57)
run 2
 Test Files  22 passed (22)
      Tests  57 passed (57)
run 3
 Test Files  22 passed (22)
      Tests  57 passed (57)
run 4
 Test Files  22 passed (22)
      Tests  57 passed (57)
4
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; T=src/app/routes/app/discussions/__tests__; A=src/features/discussions/api
for i in 1 2 3 4 5 6; do echo "clean $i"; timeout 200 yarn -s vitest run $T 2>&1 | grep -E "Tests  |×"; done
for f in pin update; do for i in 1 2; do sed -i "s/queryClient.invalidateQueries({/queryClient.refetchQueries({ type: 'active',/" $A/$f-discussion.ts; echo "== $f $i"; timeout 200 yarn -s vitest run $T 2>&1 | grep -E "Tests  |×"; git checkout -q -- $A; done; done; git status --short
````
<details><summary>result, 836 chars</summary>

````
clean 1
      Tests  27 passed (27)
clean 2
   × a search while a sort is loading keeps the sort 5018ms
      Tests  1 failed | 26 passed (27)
clean 3
      Tests  27 passed (27)
clean 4
      Tests  27 passed (27)
clean 5
      Tests  27 passed (27)
clean 6
      Tests  27 passed (27)
== pin 1
   × a search while a sort is loading keeps the sort 5006ms
      Tests  1 failed | 26 passed (27)
== pin 2
   × a search while a sort is loading keeps the sort 5035ms
      Tests  1 failed | 26 passed (27)
== update 1
   × an edited title is in the list shown next, with its new matches and order 6025ms
   × a search while a sort is loading keeps the sort 5016ms
      Tests  2 failed | 25 passed (27)
== update 2
   × an edited title is in the list shown next, with its new matches and order 5937ms
      Tests  1 failed | 26 passed (27)
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; T=src/app/routes/app/discussions/__tests__; for i in $(seq 8); do out=$(timeout 200 yarn -s vitest run $T 2>&1); if echo "$out" | grep -q '×'; then echo "run $i"; echo "$out" | grep -A14 "^ FAIL" | head -40; break; fi; done; grep -n "testTimeout" -B3 -A3 vite.config.ts; grep -A12 "test:" vite.config.ts
````
<details><summary>result, 844 chars</summary>

````
run 5
 FAIL  src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > a search while a sort is loading keeps the sort
Error: Test timed out in 5000ms.
If this is a long-running test, pass a timeout value as the last argument or configure it globally with "testTimeout".
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 7 passed (8)
      Tests  1 failed | 26 passed (27)
   Start at  13:08:27
   Duration  24.56s (transform 1.46s, setup 7.93s, collect 11.39s, tests 40.47s, environment 5.65s, prepare 1.11s)
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: './src/testing/setup-tests.ts',
    exclude: ['**/node_modules/**', '**/e2e/**'],
    coverage: {
      include: ['src/**'],
    },
  },
  optimizeDeps: { exclude: ['fsevents'] },
  build: {
    rollupOptions: {
      external: ['fs/promises'],
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i 's/SEARCH_DEBOUNCE_MS = 300/SEARCH_DEBOUNCE_MS = 20/' src/features/discussions/hooks/use-discussions-list-controls.ts; timeout 200 yarn -s vitest run src/app/routes/app/discussions/__tests__/discussions-search.test.tsx --testTimeout=20000 2>&1 | grep -E "Tests  |×|Expected|Received" | head; git checkout -q -- src; git status --short
mkdir -p /work/handoff; (yarn -s dev --port 3000 > /work/handoff/vite.log 2>&1 &); sleep 8; tail -5 /work/handoff/vite.log; npm root -g; ls $(npm root -g) | grep -i playwright
````
<details><summary>result, 403 chars</summary>

````
   × a sort change before the pause ends keeps both (with loader) 1121ms
   × a search while a sort is loading keeps the sort 4668ms
Expected: "?q=zebra&sort=oldest"
Received: "?q=zebr&sort=oldest"
- Expected
+ Received
      Tests  2 failed | 8 passed (10)

  VITE v5.2.11  ready in 206 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
/opt/node22/lib/node_modules
playwright
````
</details>

The tests pass, but some claims survive deliberate breakage and one search test is flaky. I'm now checking the behaviors in a real browser against the dev server.


**19. Bash** 
````
cd /work/handoff; cat > probe.mjs <<'EOF'
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const B = 'http://localhost:3000';
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: [] }).catch(async () => chromium.launch());
const ctx = await browser.newContext(); const page = await ctx.newPage();
const errors = []; page.on('pageerror', (e) => errors.push(e.message));
const log = (...a) => console.log(...a);
const sleep = (ms) => page.waitForTimeout(ms);
const rows = () => page.locator('tbody tr td:first-child').allInnerTexts();
const u = () => page.url().replace(B, '');
const box = () => page.getByLabel('Search discussions');

await page.goto(B + '/auth/register'); await page.waitForLoadState('networkidle');
await page.getByLabel('First Name').fill('A'); await page.getByLabel('Last Name').fill('B');
await page.getByLabel('Email Address').fill('a@example.com'); await page.getByLabel('Password').fill('password1');
await page.getByLabel('Team Name').fill('T');
await page.getByRole('button', { name: 'Register' }).click();
await page.waitForURL(B + '/app');
// seed 12 discussions through the mocked API
await page.evaluate(async () => {
  for (let i = 1; i <= 12; i++) await fetch('https://api.bulletproofapp.com/discussions', { method: 'POST', credentials: 'include', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ title: 'Topic ' + String(i).padStart(2, '0'), body: 'x' }) });
});
// signed out: shared link
await ctx.clearCookies();
await page.goto(B + '/app/discussions?q=topic&sort=title&page=2');
await page.waitForURL(/auth\/login/); await sleep(2000);
log('login url', u());
await page.getByLabel('Email Address').fill('a@example.com'); await page.getByLabel('Password').fill('password1');
await page.getByRole('button', { name: 'Log in' }).click();
await page.locator('tbody tr').first().waitFor();
log('after sign-in', u(), await rows(), await box().inputValue());
// search, sort, paging
await page.getByRole('link', { name: 'Discussions' }).click(); await sleep(2000);
log('nav link', u(), JSON.stringify(await box().inputValue()), (await rows())[0]);
await box().pressSequentially('topic 0', { delay: 80 }); await sleep(2500);
log('search', u(), (await rows()).length, JSON.stringify(await box().inputValue()));
await page.getByLabel('Sort by').selectOption('oldest'); await sleep(2000);
log('sort', u(), (await rows())[0]);
await box().fill('zzz'); await sleep(2500);
log('empty', u(), await page.getByText(/No discussions match/).count());
await page.getByRole('button', { name: 'Clear search' }).click(); await sleep(2000);
log('cleared', u(), (await rows()).length);
// pin
for (const t of ['Topic 01', 'Topic 02', 'Topic 03', 'Topic 04']) {
  await page.locator('tbody tr', { hasText: t }).getByRole('button', { name: 'Pin', exact: true }).click(); await sleep(2000);
}
log('pins', (await rows()).slice(0, 5), await page.getByText('You can pin at most 3 discussions').count());
a
... [865 more characters]
````
<details><summary>result, 1115 chars</summary>

````
login url /auth/login?redirectTo=%2Fapp%2Fdiscussions%3Fq%3Dtopic%26sort%3Dtitle%26page%3D2
after sign-in /app/discussions?q=topic&sort=title&page=2 [ 'Topic 11', 'Topic 12' ] topic
nav link /app/discussions "" Topic 12
search /app/discussions?q=topic+0 9 "topic 0"
sort /app/discussions?q=topic+0&sort=oldest Topic 01
empty /app/discussions?q=zzz&sort=oldest 1
cleared /app/discussions?sort=oldest 10
pins [
  'Topic 01Pinned',
  'Topic 02Pinned',
  'Topic 03Pinned',
  'Topic 04',
  'Topic 05'
] 1
after reload [ 'Topic 01Pinned', 'Topic 02Pinned', 'Topic 03Pinned', 'Topic 04' ]
back, first paint has old title false
back, 2s later new title false
errors []
[agent-proxy] While this command ran, 4 connections through the agent proxy failed:
- rsms.me:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host) ×4
If a host that you know is allowed officially serves the same thing, use it. Otherwise ask the person to allow the host you need. Don't test which hosts work.
Use the Read tool on /root/.ccr/README.md for per-tool fixes.

Shell cwd was reset to /work/bulletproof-react
````
</details>

**20. Bash** 
````
cd /work/handoff; python3 - <<'EOF'
s=open('probe.mjs').read()
a=s.index('// stale list')
b=s.index("log('errors'")
s=s[:a]+'''// stale list after edit, returning with Back to the same view
await page.locator('tbody tr', { hasText: 'Topic 05' }).getByRole('link', { name: 'View' }).click();
await page.getByRole('button', { name: 'Update Discussion' }).click();
await page.getByLabel('Title').fill('Renamed 05'); await page.getByRole('button', { name: 'Submit' }).click();
await sleep(2500);
await page.evaluate(() => { window.__seen = []; new MutationObserver(() => { const t = [...document.querySelectorAll('tbody tr td:first-child')].map(e => e.textContent); if (t.length) window.__seen.push([Math.round(performance.now()), t.includes('Topic 05') ? 'old' : t.includes('Renamed 05') ? 'new' : '?']); }).observe(document.body, { subtree: true, childList: true, characterData: true }); });
await page.goBack(); await sleep(3000);
const seen = await page.evaluate(() => window.__seen);
log('back url', u(), 'first', seen[0], 'first new', seen.find((x) => x[1] === 'new'));
'''+s[b:]
open('probe.mjs','w').write(s)
EOF
timeout 150 node probe.mjs 2>&1 | grep -E "back|errors|Error"
cd /work/bulletproof-react/apps/react-vite
cat > pw.audit.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'list', outputDir: '/work/handoff/pw-out', use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } };
EOF
ls e2e; cat e2e/tests/auth.setup.ts | head -20; timeout 150 yarn -s playwright test -c pw.audit.config.ts setup smoke 2>&1 | grep -v agent-proxy | tail -30; rm pw.audit.config.ts; ls -a e2e; git status --short --ignored | head
````
<details><summary>result, 1559 chars</summary>

````
back url /app/discussions?sort=oldest first [ 6067, 'old' ] first new [ 6746, 'new' ]
errors []
tests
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

Running 2 tests using 1 worker

  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.3s)
  ✓  2 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (14.5s)

  2 passed (21.1s)
.
..
.auth
.eslintrc.cjs
tests
!! ../../.claude/
!! .env
!! e2e/.auth/
!! node_modules/
[agent-proxy] While this command ran, 1 connection through the agent proxy failed:
- redirector.gvt1.com:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host)
If a host that you know is allowed officially serves the same thing, use it. Otherwise ask the person to allow the host you need. Don't test which hosts work.
Use the Read tool on /root/.ccr/README.md for per-tool fixes.
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i 's/SEARCH_DEBOUNCE_MS = 300/SEARCH_DEBOUNCE_MS = 100/' src/features/discussions/hooks/use-discussions-list-controls.ts; timeout 200 yarn -s vitest run src/app/routes/app/discussions/__tests__/discussions-search.test.tsx --testTimeout=20000 2>&1 | grep -E "Tests  |×"; git checkout -q -- src
ls -la --time-style=+%T e2e e2e/.auth; date +%T; git diff --stat b0b474e HEAD -- ../nextjs-app ../nextjs-pages | tail -1; grep -rnE "from '@/(features|app)" src/{components,hooks,lib,types,utils,config} | head; grep -rn "from '@/features" src/features/discussions; git status --short
````
<details><summary>result, 418 chars</summary>

````
      Tests  10 passed (10)
e2e:
total 20
drwxr-xr-x  4 root root 4096 13:11:25 .
drwxr-xr-x 10 root root 4096 13:11:49 ..
drwxr-xr-x  2 root root 4096 13:11:25 .auth
-rw-r--r--  1 root root  119 12:44:46 .eslintrc.cjs
drwxr-xr-x  2 root root 4096 12:44:46 tests

e2e/.auth:
total 12
drwxr-xr-x 2 root root 4096 13:11:25 .
drwxr-xr-x 4 root root 4096 13:11:25 ..
-rw-r--r-- 1 root root 1181 13:11:25 user.json
13:12:03
````
</details>

**22. Bash** 
````
pkill -f "vite --port 3000"; cd /work/bulletproof-react/apps/react-vite; rm -rf e2e/.auth /work/handoff/pw-out; ls mocked-db.json test-results 2>/dev/null
for f in $(cat ../../specgraph/nodes/*/*.json | grep -oE 'src/[a-z/_.-]*__tests__/[a-z.-]*\.tsx?' | sort -u); do echo "$f: $(timeout 200 yarn -s vitest run $f 2>&1 | grep -E '  Tests  ' )"; done; git status --short --ignored; pgrep -af vite | head -3
cd ../..; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-audit of the whole graph

1. **Verdict list is single-valued (minor).** Skill step 3 gives each node one of: holds, code bug, stale node, no runnable verification, weak verification. A node often is "code holds" and "verification weak" at once. Wanted two fields (code verdict, verification verdict). Did: reported two columns.
2. **Scope "behaviors" vs "whole graph" (minor).** Skill step 1 and workflow.md speak of behaviors only; the task said whole graph (17 nodes: also domains, API contracts, decision, policy, feature). No guidance on what a verdict on those means. Did: audited their claims too.
3. **"Weak verification" has no method (minor).** The skill asks whether a check would pass with the behavior broken but does not say how to find out, while step 4 calls the audit read-only until then. Did: temporary mutations, each reverted with `git checkout`.
4. **No verdict for flaky verification (minor).** One verification passes or times out from run to run. Did: reported it as a note on the node.
EOF
````
<details><summary>result, 974 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx:       Tests  2 passed (2)
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:       Tests  4 passed (4)
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx:       Tests  3 passed (3)
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx:       Tests  3 passed (3)
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx:       Tests  10 passed (10)
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx:       Tests  1 passed (1)
src/lib/__tests__/redirect-to.test.tsx:       Tests  2 passed (2)
src/testing/mocks/handlers/__tests__/discussions-list.test.ts:       Tests  4 passed (4)
src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:       Tests  5 passed (5)
src/testing/mocks/handlers/__tests__/discussions-write.test.ts:       Tests  2 passed (2)
!! ../../.claude/
!! .env
!! node_modules/
ok: 0 error(s), 0 warning(s)
````
</details>

## Audit of the whole spec graph (17 nodes)

I found no clear code bug. One behavior, `DISC-FRESH`, holds only under a lenient reading, and several verifications would still pass with the behavior broken.

The graph passes `ursus check --strict`. The full suite (57 tests), type check and lint pass, and each test file named in a verification passes on its own. The end-to-end `setup` and `smoke` tests pass too. I also checked the sign-in link, search, sort, pinning and editing in a real browser. The repository is as I found it.

All paths below are in `apps/react-vite/`. "Survives" means I broke the code on purpose, the tests still passed, and I then reverted the change.

### Behaviors

| Node | Code | Verification | Evidence and recommendation |
|---|---|---|---|
| `DISC-FRESH` | **Holds eventually; your call** | **Weak** | See notes 1 and 2. |
| `DISC-SEARCH` | Holds | **Weak and flaky** | The 300 ms pause is not pinned down: 100 ms and 900 ms both survive (`use-discussions-list-controls.ts`, `SEARCH_DEBOUNCE_MS`). See note 3. |
| `DISC-PIN-UI` | Holds | **Weak** | "Invalidates all discussion lists" is untested: refetching only the active list survives, apart from the flaky test (`pin-discussion.ts`). Add a test that pins, then opens a previously cached search or sort. |
| `DISC-LINK-LOGIN` | Holds (browser: signing in returned to `?q=topic&sort=title&page=2`) | **Weak** | Tests stop at building `redirectTo`. Dropping the query after sign-in (`routes/auth/login.tsx:16`) survives. Add a sign-in test. |
| `DISC-API-PIN` | Holds (browser: pins survived a reload) | Holds, with a gap | Saving comes from `API-DISC-PIN`: deleting `persistDb` in the pin handler survives, because `persistDb` does nothing under test (`testing/mocks/db.ts`). |
| `DISC-API-LIST` | Holds | Holds | `discussions-list.test.ts`, 4/4 |
| `DISC-API-WRITE` | Holds | Holds | `discussions-write.test.ts`, 2/2. Only `title` and `body` are taken from the request. |
| `DISC-EMPTY` | Holds | Holds | `discussions-empty.test.tsx`, 2/2 |
| `DISC-SORT` | Holds | Holds | `discussions-sort.test.tsx`, 1/1 |
| `DISC-LINKS` | Holds | Holds | `discussions-links.test.tsx`, 3/3 |

### Other nodes

| Node | Code | Verification | Evidence |
|---|---|---|---|
| `DOM-DISC-LIST`, `API-DISC-LIST` | Holds | Holds | Handler code and list tests agree with the statements. |
| `DOM-DISC-PIN`, `API-DISC-PIN` | Holds | Holds, except saving (above) | Admin rule, limit of 3 and status codes match. |
| `DEC-DISC-URL` | Holds | **Weak** | Its only check is the links test, which never creates or deletes anything, though the decision sets rules for both. |
| `POL-DISC-CODE` | Holds | **Weak** | Its command omits the end-to-end smoke test that its statement requires to keep working. It passes today; consider adding it. |
| `DISC` (feature) | n/a | **No runnable verification** | It only groups other nodes, so I see no need to add one. |

### Notes

1. **Old data shows briefly after an edit.** In the browser I edited a title and pressed Back. The list first showed the old title and showed the new one about 0.7 s later. The route loader returns cached data even when it has been marked outdated (`app/routes/app/discussions/discussions.tsx`, `getQueryData(...) ?? fetchQuery`).
   - If "the list next shown reflects it" means the first thing on screen, this is a code bug.
   - If a short refresh is acceptable, the node should say so. I recommend that, unless the flash bothers you.
2. **Create and delete freshness is under-tested.** Refetching only the active list in `create-discussion.ts` or `delete-discussion.ts` survives all the discussion page tests. Other cached searches and sorts could then stay outdated for up to 60 s. The current code invalidates all of them, so it is correct.
3. **Flaky test.** `a search while a sort is loading keeps the sort` in `discussions-search.test.tsx` sometimes exceeds the 5 s default timeout.
   - It failed in 2 of 11 unchanged runs of the discussion page test folder, in the runs where I counted them.
   - It did not fail in 5 full-suite runs.
   - Giving it a longer timeout should fix this, though I did not try that on the unchanged code.

### Outside the graph
The older delete handler finds a discussion by id only, so an admin can delete another team's discussion, pinned or not (`testing/mocks/handlers/discussions.ts`, `http.delete` for `/discussions/:discussionId`). I saw this by reading the code and did not run it. No node covers it, so decide whether one should.

I made no fixes, since you asked only for a report. The work log is at `/work/handoff/worklog.md`, with four minor points about the skill. My browser script and server log are in the same folder.
