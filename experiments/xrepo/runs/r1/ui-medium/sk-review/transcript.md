# ui-medium / sk-review


**1. Bash** 
````
cat .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/nodes; git status --short; git log --oneline | head -5; mkdir -p /work/handoff
````
<details><summary>result, 2425 chars</summary>

````
---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; no bare grep, file-exists check or test filter that selects no test (list what it selects)), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), decisions with rationale, `ambiguous_propagation` resolved with `supersedes`.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation.
6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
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
5bb0b76 Spec: find and pin discussions
16dece4 Initial commit
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs && cat minimalism.md validation.md edge-types.md node-types.md
````
<details><summary>result, 23492 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check),
... [20992 more characters]
````
</details>

**3. Bash** 
````
ursus check --strict; echo "rc=$?"; ursus lint; echo "rc=$?"; ursus stats; git show --stat HEAD; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 28626 chars</summary>

````
ok: 0 error(s), 0 warning(s)
rc=0
0 finding(s)
components: 1 (largest 17 node(s))
rc=0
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
commit 5bb0b76ef7bb2afaf052fe539e5ca4fd1cc0297e
Author: Dev <dev@localhost>
Date:   Tue Dec 22 11:59:35 2026 +0000

    Spec: find and pin discussions
    
    Spec graph for search, sorting, shareable list state and pinning on the
    Discussions page of apps/react-vite. No code yet.
    
    Open decisions:
    - Spec only: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH,
      DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI,
      DISC-FRESH and the nodes constraining them are not yet satisfied; the
      tests named in their verification are still to be written.
    - Choices made for the product owner are marked "Decided for the owner"
      in the nodes, or stated in API-DISC-PIN and DEC-DISC-URL.

 specgraph/graph.json                             | 90 ++++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json | 26 +++++++
 specgraph/nodes/api_contracts/API-DISC-PIN.json  | 19 +++++
 specgraph/nodes/behaviors/DISC-API-LIST.json     | 14 ++++
 specgraph/nodes/behaviors/DISC-API-PIN.json      | 17 +++++
 specgraph/nodes/behaviors/DISC-API-WRITE.json    | 16 +++++
 specgraph/nodes/behaviors/DISC-EMPTY.json        | 18 +++++
 specgraph/nodes/behaviors/DISC-FRESH.json        | 18 +++++
 specgraph/nodes/behaviors/DISC-LINK-LOGIN.json   | 12 ++++
 specgraph/nodes/behaviors/DISC-LINKS.json        | 18 +++++
 specgraph/nodes/behaviors/DISC-PIN-UI.json       | 21 ++++++
 specgraph/nodes/behaviors/DISC-SEARCH.json       | 23 ++++++
 specgraph/nodes/behaviors/DISC-SORT.json         | 18 +++++
 specgraph/nodes/decisions/DEC-DISC-URL.json      | 24 +++++++
 specgraph/nodes/domains/DOM-DISC-LIST.json       | 21 ++++++
 specgraph/nodes/domains/DOM-DISC-PIN.json        | 18 +++++
 specgraph/nodes/features/DISC.json               | 26 +++++++
 specgraph/nodes/policies/POL-DISC-CODE.json      | 16 +++++
 18 files changed, 415 insertions(+)
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "DISC",
      "path": "nodes/features/DISC.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-D
... [26126 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; ls app/routes/app/discussions app/routes/app/discussions/__tests__ features/discussions/* testing testing/mocks testing/mocks/handlers lib components/ui/table; cat app/routes/app/discussions/discussions.tsx features/discussions/components/discussions-list.tsx features/discussions/api/*.ts components/ui/table/pagination.tsx components/ui/table/table.tsx
````
<details><summary>result, 18936 chars</summary>

````
app/routes/app/discussions:
__tests__
discussion.tsx
discussions.tsx

app/routes/app/discussions/__tests__:
discussion.test.tsx
discussions.test.tsx

components/ui/table:
index.ts
pagination.tsx
table.stories.tsx
table.tsx

features/discussions/api:
create-discussion.ts
delete-discussion.ts
get-discussion.ts
get-discussions.ts
update-discussion.ts

features/discussions/components:
create-discussion.tsx
delete-discussion.tsx
discussion-view.tsx
discussions-list.tsx
update-discussion.tsx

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

testing/mocks:
browser.ts
db.ts
handlers
index.ts
server.ts
utils.ts

testing/mocks/handlers:
auth.ts
comments.ts
discussions.ts
index.ts
teams.ts
users.ts
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
import { CreateDiscussion } from '@/features/discussions/components/create-discussion';
import { DiscussionsList } from '@/features/discussions/components/discussions-list';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const url = new URL(request.url);

    const page = Number(url.searchParams.get('page') || 1);

    const query = getDiscussionsQueryOptions({ page });

    return (
      queryClient.getQueryData(query.queryKey) ??
      (await queryClient.fetchQuery(query))
    );
  };

const DiscussionsRoute = () => {
  const queryClient = useQueryClient();
  return (
    <ContentLayout title="Discussions">
      <div className="flex justify-end">
        <CreateDiscussion />
      </div>
      <div className="mt-4">
        <DiscussionsList
          onDiscussionPrefetch={(id) => {
            // Prefetch the comments data when the user hovers over the link in the list
            queryClient.prefetchInfiniteQuery(
              getInfiniteCommentsQueryOptions(id),
            );
          }}
        />
      </div>
    </ContentLayout>
  );
};

export default DiscussionsRoute;
import { useQueryClient } from '@tanstack/react-query';
import { useSearchParams } from 'react-router';

import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner'
... [16436 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts testing/mocks/utils.ts testing/mocks/db.ts testing/test-utils.tsx lib/api-client.ts lib/auth.tsx lib/authorization.tsx lib/react-query.ts app/router.tsx
````
<details><summary>result, 21065 chars</summary>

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

export const discussionsHandlers = [
  http.get(`${env.API_URL}/discussions`, async ({ cookies, request }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      const url = new URL(request.url);

      const page = Number(url.searchParams.get('page') || 1);

      const total = db.discussion.count({
        where: {
          teamId: {
            equals: user?.teamId,
          },
        },
      });

      const totalPages = Math.ceil(total / 10);

      const result = db.discussion
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map(({ authorId, ...discussion }) => {
          const author = db.user.findFirst({
            where: {
              id: {
                equals: authorId,
              },
            },
          });
          return {
            ...discussion,
            author: author ? sanitizeUser(author) : {},
          };
        });
      return HttpResponse.json({
        data: result,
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

  http.get(
    `${env.API_URL}/discussions/:discussionId`,
    async ({ params, cookies }) => {
      await networkDelay();

      try {
        const { user, error } = requireAuth(cookies);
        if (error) {
          return HttpResponse.json({ message: error }, { status: 401 });
        }
        const discussionId = params.discussionId as string;
        const discussion = db.discussion.findFirst({
          where: {
            id: {
              equals: discussionId,
            },
            teamId: {
              equals: user?.teamId,
            },
          },
        });

        if (!discussion) {
          return HttpResponse.json(
            { message: 'Discussion not found' },
            { status: 404 },
          );
    
... [18565 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat vite.config.ts testing 2>/dev/null; cat src/testing/setup-tests.ts app 2>/dev/null; cat src/app/routes/auth/login.tsx src/app/routes/auth/register.tsx src/features/auth/components/login-form.tsx e2e/tests/smoke.spec.ts src/app/routes/app/discussions/__tests__/*.tsx src/components/layouts/dashboard-layout.tsx src/config/paths.ts src/components/errors/main.tsx src/app/provider.tsx
````
<details><summary>result, 24262 chars</summary>

````
/// <reference types="vitest" />
/// <reference types="vite/client" />

import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';
import viteTsconfigPaths from 'vite-tsconfig-paths';

export default defineConfig({
  base: './',
  plugins: [react(), viteTsconfigPaths()],
  server: {
    port: 3000,
  },
  preview: {
    port: 3000,
  },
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
      output: {
        experimentalMinChunkSize: 3500,
      },
    },
  },
});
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
import { useNavigate, useSearchParams } from 'react-router';

import { AuthLayout } from '@/components/layouts/auth-layout';
import { paths } from '@/config/paths';
import { LoginForm } from '@/features/auth/components/login-form';

const LoginRoute = () => {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const redirectTo = searchParams.get('redirectTo');

  return (
    <AuthLayout title="Log in to your account">
      <LoginForm
        onSuccess={() => {
          navigate(
            `${redirectTo ? `${redirectTo}` : paths.app.dashboard.getHref()}`,
            {
              replace: true,
            },
          );
        }}
      />
    </AuthLayout>
  );
};

export default LoginRoute;
import { useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router';

import { AuthLayout } from '@/components/layouts/auth-layout';
import { paths } from '@/config/paths';
import { RegisterForm } from '@/features/auth/components/register-form';
import { useTeams }
... [21762 more characters]
````
</details>

**7. Bash** 
````
cat testing/data-generators.ts features/discussions/components/delete-discussion.tsx; cat testing/mocks/handlers/auth.ts | sed -n '/auth\/me/,+15p;/auth\/login/,+20p'; grep -rn "TablePagination\|<Table\b\|pagination=" --include=*.tsx . | grep -v "ui/table/"; grep -n "no-restricted-paths\|check-file\|__tests__\|boundaries" ../.eslintrc.cjs | head -20; grep -n '"test\|passWithNoTests\|"lint\|check-types' ../package.json ../vite.config.ts; cat ../playwright.config.ts
````
<details><summary>result (error), 640 chars</summary>

````
Exit code 1
cat: testing/data-generators.ts: No such file or directory
cat: features/discussions/components/delete-discussion.tsx: No such file or directory
cat: testing/mocks/handlers/auth.ts: No such file or directory
./src/features/discussions/components/discussions-list.tsx:43:    <Table
./src/features/discussions/components/discussions-list.tsx:83:      pagination={
./src/features/users/components/users-list.tsx:25:    <Table
grep: ../.eslintrc.cjs: No such file or directory
grep: ../package.json: No such file or directory
grep: ../vite.config.ts: No such file or directory
cat: ../playwright.config.ts: No such file or directory
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (yarn vitest run 2>&1 | tail -15); (yarn check-types 2>&1|tail -5); (yarn lint 2>&1|tail -8); (yarn vitest run src/lib/__tests__/redirect-to.test.tsx 2>&1|tail -5; echo); git -C .. status --short; git status --short
````
<details><summary>result, 1221 chars</summary>

````
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 87ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 651ms
   ✓ should handle confirmation flow 650ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1942ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1941ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 82ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 1108ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 1107ms

 Test Files  12 passed (12)
      Tests  21 passed (21)
   Start at  12:52:28
   Duration  28.37s (transform 1.71s, setup 20.19s, collect 18.93s, tests 18.06s, environment 13.96s, prepare 2.56s)

Done in 29.20s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 11.39s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 31.46s.
exclude:  **/node_modules/**, **/e2e/**

No test files found, exiting with code 1
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/data-generators.ts src/features/discussions/components/delete-discussion.tsx; grep -n -A14 "auth/me'\|auth/me\`\|auth/login" src/testing/mocks/handlers/auth.ts; ls .eslintrc* playwright.config.ts; grep -n "passWithNoTests\|\"test\|\"lint\|check-types" package.json; grep -n "check-file\|no-restricted-paths\|__tests__" .eslintrc.cjs | head; grep -rn "Boolean" node_modules/@mswjs/data/lib/model/parseModelDefinition.js node_modules/@mswjs/data/lib/model/createModel.js; cat src/features/users/components/users-list.tsx | sed -n 20,70p; git -C /work/bulletproof-react status --short --ignored | head
````
<details><summary>result, 5661 chars</summary>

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
import { Trash } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { useDeleteDiscussion } from '../api/delete-discussion';

type DeleteDiscussionProps = {
  id: string;
};

export const DeleteDiscussion = ({ id }: DeleteDiscussionProps) => {
  const { addNotification } = useNotifications();
  const deleteDiscussionMutation = useDeleteDiscussion({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Discussion Deleted',
        });
      },
    },
  });

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <ConfirmationDialog
        icon="danger"
        title="Delete Dis
... [3161 more characters]
````
</details>

I've read the graph and the relevant app code, and the baseline tests, types and lint pass. Now I'm checking a few suspected verification gaps with temporary probes, which I'll remove afterwards.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir -p src/zz_probe/__tests__; cat > src/zz_probe/__tests__/probe.test.tsx <<'EOF'
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import * as React from 'react';

for (const ms of [20, 300]) {
  test(`requests with ${ms} ms debounce`, async () => {
    const send = vi.fn();
    const Box = () => {
      const [v, set] = React.useState('');
      React.useEffect(() => {
        if (!v) return;
        const t = setTimeout(() => send(v), ms);
        return () => clearTimeout(t);
      }, [v]);
      return <input aria-label="s" value={v} onChange={(e) => set(e.target.value)} />;
    };
    const { unmount } = render(<Box />);
    await userEvent.type(screen.getByLabelText('s'), 'architecture');
    await new Promise((r) => setTimeout(r, 600));
    console.log(ms, JSON.stringify(send.mock.calls));
    expect(send).toHaveBeenCalledTimes(1);
    unmount();
  });
}
EOF
yarn vitest run src/zz_probe 2>&1 | tail -20; rm -rf src/zz_probe; echo ---; yarn vitest list --filesOnly 2>&1 | grep -c e2e; ls e2e/tests; sed -n 40,75p .eslintrc.cjs; cd ../..; git status --short
````
<details><summary>result, 1951 chars</summary>

````
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz_probe

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stdout | src/zz_probe/__tests__/probe.test.tsx > requests with 20 ms debounce
20 [["architecture"]]

 ✓ src/zz_probe/__tests__/probe.test.tsx  (2 tests) 1425ms
   ✓ requests with 20 ms debounce 765ms
   ✓ requests with 300 ms debounce 658ms
stdout | src/zz_probe/__tests__/probe.test.tsx > requests with 300 ms debounce
300 [["architecture"]]


 Test Files  1 passed (1)
      Tests  2 passed (2)
   Start at  12:53:53
   Duration  3.73s (transform 282ms, setup 726ms, collect 219ms, tests 1.42s, environment 423ms, prepare 145ms)

Done in 4.44s.
---
0
auth.setup.ts
profile.spec.ts
smoke.spec.ts
        'plugin:testing-library/react',
        'plugin:jest-dom/recommended',
        'plugin:tailwindcss/recommended',
        'plugin:vitest/legacy-recommended',
      ],
      rules: {
        'import/no-restricted-paths': [
          'error',
          {
            zones: [
              // disables cross-feature imports:
              // eg. src/features/discussions should not import from src/features/comments, etc.
              {
                target: './src/features/auth',
                from: './src/features',
                except: ['./auth'],
              },
              {
                target: './src/features/comments',
                from: './src/features',
                except: ['./comments'],
              },
              {
                target: './src/features/discussions',
                from: './src/features',
                except: ['./discussions'],
              },
              {
                target: './src/features/teams',
                from: './src/features',
                except: ['./teams'],
              },
              {
                target: './src/features/users',
                from: './src/features',
                except: ['./users'],
````
</details>

**11. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-review of specgraph/

- **Spec-only graph vs. weak-verification checks** (major). Tried to apply minimalism.md #2 (list selected tests, before/after run, mutation check). The named tests and code do not exist yet, and neither the skill nor the doc says how to judge verification then. Wanted a "spec only" variant of the checklist. Judged the verification prose against each stated property instead; one mutation (debounce length) I imitated with a temporary probe component, since removed.
- **Test-gap rules pull apart** (minor). SKILL.md step 5: a gap counts only if the node's `verification` claims to cover it. minimalism.md #2: weak if it does not pin a property the node states. For a stated property the verification never mentions, these disagree on whether it is a finding, and step 6 ("unsure = nit") does not settle it. Took expectation/statement-level properties as claimed and marked them blocking; lesser constraint details as nits.
- **Status note in minimalism.md** (minor). Its warning says the lint heuristics (redundant edges, near-duplicates, stale pins, components) are planned and unspecified, while the skill tells me to run `ursus lint`, which works. Ran it anyway.
- **Behavior `verification` is one string** (minor). The graph puts a command and then prose assertions in parentheses in it, which a shell cannot run as written. Wanted separate command and assertion fields. Read it as command plus description.
EOF
git -C /work/bulletproof-react status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**Verdict: `findings`** (6 blocking)

`ursus check --strict` reports 0 errors and 0 warnings. `ursus lint` reports 0 findings and one connected component. The app's current tests (21), type check and lint pass. This is spec only, so none of the named new tests exist and I couldn't run any mutation or before/after checks on them.

## Blocking

| Node | Problem and evidence | Proposed fix |
|---|---|---|
| `DISC-FRESH` / `DISC-LINKS` | `DISC-FRESH` hides a second behavior in its constraints: a page past the end redirects to the last page, including for hand-typed links. That contradicts `DISC-LINKS` ("opened with q, sort and page… shows exactly that view"). `DISC-FRESH` only tests the after-delete case. | Make the redirect its own behavior, with a hand-typed-link test. Add the exception to the `DISC-LINKS` expectation. |
| `POL-DISC-CODE` | It says `e2e/tests/smoke.spec.ts` keeps working, but its verification is vitest, type check and lint. `vite.config.ts` excludes `**/e2e/**`, so a broken smoke test still passes. | Add a command that runs the smoke e2e test, including how to start the app it needs. |
| `DISC-SEARCH` | Nothing pins the 300 ms pause. "Typing a whole word yields one request" also passes with a much shorter pause: in a temporary probe, 20 ms and 300 ms each sent exactly one call. | With controlled timers, assert no request just before 300 ms and one request after. |
| `DISC-API-LIST` | `DOM-DISC-LIST` says any page that isn't a positive integer means 1. The listed assertions never send an invalid page. | Assert that `page=0`, `-1`, `abc` and `1.5` return page 1. |
| `DISC-PIN-UI` | The `Discussion Pinned` / `Discussion Unpinned` notifications are required but not asserted, so leaving them out passes. | Assert both notifications. |
| `DISC-API-PIN` | `API-DISC-PIN` requires saving with `persistDb`, but `persistDb` does nothing under test (`src/testing/mocks/db.ts`). A pin lost on reload would pass. Unpinning an unpinned discussion is also required but not asserted. | Spy on `persistDb` for both PUT and DELETE, and add the unpin-when-unpinned case. |

## Nits

- **`DISC-SEARCH`:** its test changes the sort, which needs the select from `DISC-SORT`, but it doesn't depend on that node. Move the combined typing-and-sorting assertions to `DISC-LINKS`.
- **`DISC-API-WRITE`:** it needs the `pinned` field that the list work adds to the mock model, but has no `depends_on: DISC-API-LIST`.
- **All behaviors:** the `verification` strings put prose in parentheses after the command, so they can't be pasted into a shell as written.
- **`DISC-PIN-UI`:** the button's loading state is not asserted.
- **`DISC-EMPTY`:** "not shown while loading" and showing the trimmed term are not asserted.
- **`DEC-DISC-URL`:**
  - It names only create and delete as refreshing the lists; edit and pin also must.
  - The rejected option belongs in `metadata.rejected_alternatives`.
- **`DOM-DISC-LIST`:** "title ascending, ignoring case" doesn't say whether to compare by locale or by character code, which matters for accented titles.
- **`DISC-LINKS`, `DISC-SORT`:** they repeat the rule from `DEC-DISC-URL` about leaving defaults out of the address.

I changed nothing in the repository; the temporary probe is removed and `git status` is clean. The work log is in `/work/handoff/worklog.md`.
