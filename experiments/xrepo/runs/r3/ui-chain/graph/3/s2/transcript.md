# 3 / s2


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls . specgraph .claude/skills /opt/ursus/docs apps/react-vite apps/react-vite/src/{features/*/*,testing/mocks,testing/mocks/handlers,app/routes/app,app/routes/app/discussions} /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 13813 chars</summary>

````
17db282 feat(react-vite): discussion drafts and a guard against losing typed text
e048bf0 Initial commit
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

apps/react-vite:
README.md
__mocks__
dist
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

apps/react-vite/src/app/routes/app:
dashboard.tsx
discussions
profile.tsx
root.tsx
users.tsx

apps/react-vite/src/app/routes/app/discussions:
__tests__
discussion.tsx
discussions.tsx

apps/react-vite/src/features/auth/components:
__tests__
login-form.tsx
register-form.tsx

apps/react-vite/src/features/comments/api:
create-comment.ts
delete-comment.ts
get-comments.ts

apps/react-vite/src/features/comments/components:
comments-list.tsx
comments.tsx
create-comment.tsx
delete-comment.tsx

apps/react-vite/src/features/discussions/api:
create-discussion.ts
delete-discussion.ts
get-discussion.ts
get-discussions.ts
pin-discussion.ts
publish-discussion.ts
unpin-discussion.ts
update-discussion.ts

apps/react-vite/src/features/discussions/components:
create-discussion.tsx
delete-discussion.tsx
discussion-view.tsx
discussions-filters.tsx
discussions-list.tsx
pin-discussion.tsx
publish-discussion.tsx
update-discussion.tsx

apps/react-vite/src/features/discussions/hooks:
use-discussion-list-navigation.ts

apps/react-vite/src/features/discussions/utils:
list-params.ts

apps/react-vite/src/features/teams/api:
get-teams.ts

apps/react-vite/src/features/users/api:
delete-user.ts
get-users.ts
update-profile.ts

apps/react-vite/src/features/users/components:
delete-user.tsx
update-profile.tsx
users-list.tsx

apps/react-vite/src/testing/mocks:
__tests__
browser.ts
db.ts
handlers
index.ts
server.ts
utils.ts

apps/react-vite/src/testing/mocks/handlers:
__tests__
auth.ts
comments.ts
discussions.ts
index.ts
teams.ts
users.ts

specgraph:
graph.json
nodes
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow backg
... [11313 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json; cd specgraph/nodes; ls; 
````
<details><summary>result, 3411 chars</summary>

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
      "id": "DOM-DRAFT",
      "path": "nodes/domains/DOM-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id
... [911 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat package.json; find src e2e -name '*.ts*' | grep -v components/ui | xargs wc -l
````
<details><summary>result, 9047 chars</summary>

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
... [6547 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "== $f"; jq -c 'del(.metadata,.id,."$schema")' $f; done
````

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/handlers/{discussions,comments,users}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 1452 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/5d3fd161-3703-46cc-953c-ceffe95baaa5/tool-results/b9wz9r1or.txt

Preview (first 2KB):
== api_contracts/API-DISC-LIST.json
{"type":"api_contract","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions the caller may see, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `draft: boolean` (API-DRAFT) and `pinned: boolean` next to its other fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"],"links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== api_contracts/API-DISC-PIN.json
...
</persisted-output>
````
</details>
<details><summary>result, 22999 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
  findVisibleDiscussion,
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

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor = (authorId: string) => {
  const author = db.user.findFirst({
    where: {
      id: {
        equals: authorId,
      },
    },
  });
  return author ? sanitizeUser(author) : {};
};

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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);
  
... [20499 more characters]
````
</details>

**6. Bash** 
````
cat testing/mocks/handlers/{auth,teams}.ts app/routes/app/discussions/{discussion,discussions}.tsx features/comments/{api,components}/*.ts* lib/authorization.tsx utils/format.ts
````
<details><summary>result, 20502 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  authenticate,
  hash,
  requireAuth,
  AUTH_COOKIE,
  networkDelay,
} from '../utils';

type RegisterBody = {
  firstName: string;
  lastName: string;
  email: string;
  password: string;
  teamId?: string;
  teamName?: string;
};

type LoginBody = {
  email: string;
  password: string;
};

export const authHandlers = [
  http.post(`${env.API_URL}/auth/register`, async ({ request }) => {
    await networkDelay();
    try {
      const userObject = (await request.json()) as RegisterBody;

      const existingUser = db.user.findFirst({
        where: {
          email: {
            equals: userObject.email,
          },
        },
      });

      if (existingUser) {
        return HttpResponse.json(
          { message: 'The user already exists' },
          { status: 400 },
        );
      }

      let teamId;
      let role;

      if (!userObject.teamId) {
        const team = db.team.create({
          name: userObject.teamName ?? `${userObject.firstName} Team`,
        });
        await persistDb('team');
        teamId = team.id;
        role = 'ADMIN';
      } else {
        const existingTeam = db.team.findFirst({
          where: {
            id: {
              equals: userObject.teamId,
            },
          },
        });

        if (!existingTeam) {
          return HttpResponse.json(
            {
              message: 'The team you are trying to join does not exist!',
            },
            { status: 400 },
          );
        }
        teamId = userObject.teamId;
        role = 'USER';
      }

      db.user.create({
        ...userObject,
        role,
        password: hash(userObject.password),
        teamId,
      });

      await persistDb('user');

      const result = authenticate({
        email: userObject.email,
        password: userObject.password,
      });

      // todo: remove once tests in Github Actions are fixed
      Cookies.set(AUTH_COOKIE, result.jwt, { path: '/' });

      return HttpResponse.json(result, {
        headers: {
          // with a real API servier, the token cookie should also be Secure and HttpOnly
          'Set-Cookie': `${AUTH_COOKIE}=${result.jwt}; Path=/;`,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
 
... [18002 more characters]
````
</details>

**7. Bash** 
````
cat features/discussions/components/{discussion-view,discussions-list,publish-discussion,delete-discussion,update-discussion,pin-discussion,create-discussion}.tsx features/users/components/*.tsx features/users/api/delete-user.ts features/discussions/api/{publish-discussion,get-discussion,update-discussion}.ts; ls components/ui components/ui/*; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
````
<details><summary>result, 27979 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { PublishDiscussion } from '../components/publish-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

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
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          {discussion.draft && (
            <PublishDiscussion discussionId={discussionId} />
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
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatDate } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { DeleteDisc
... [25479 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/app/routes/app/discussions/__tests__/{discussions-page.tsx,discussion.test.tsx,discussions-pin.test.tsx} src/testing/{test-utils.tsx,data-generators.ts}; cat e2e/tests/smoke.spec.ts
````
<details><summary>result, 17185 chars</summary>

````
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute, { clientLoader } from '../discussions';

const PATH = '/app/discussions';

// titles are listed from the oldest to the newest
export const renderDiscussions = async ({
  titles,
  url = PATH,
  withLoader = false,
  routes = [],
}: {
  titles: string[];
  url?: string;
  withLoader?: boolean;
  routes?: object[];
}) => {
  const user = await createUser({ role: 'ADMIN' });
  for (const [index, title] of titles.entries()) {
    await createDiscussion({
      title,
      teamId: user.teamId,
      authorId: user.id,
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    });
  }

  const utils = await renderApp(<DiscussionsRoute />, {
    user,
    path: PATH,
    url,
    clientLoader: withLoader ? clientLoader : undefined,
    routes: [{ path: '/', element: <p>Home page</p> }, ...routes],
  });

  await screen.findByLabelText('Search discussions', {}, { timeout: 4000 });

  return utils;
};

export const numberedTitles = (prefix: string, count: number) =>
  Array.from(
    { length: count },
    (_, index) => `${prefix} ${String(index + 1).padStart(2, '0')}`,
  );

export const rowTitles = () => {
  const table = screen.queryByRole('table');
  if (!table) return [];
  return within(table)
    .getAllByRole('row')
    .slice(1)
    .map((row) => within(row).getAllByRole('cell')[0].textContent);
};

export const searchBox = () =>
  screen.getByLabelText<HTMLInputElement>('Search discussions');

export const sortSelect = () =>
  screen.getByRole<HTMLSelectElement>('combobox', { name: 'Sort by' });

// the query strings of all list requests from now on
export const recordListRequests = () => {
  const requests: URLSearchParams[] = [];
  server.events.on('request:start', ({ request }) => {
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname.endsWith('/discussions')) {
      requests.push(url.searchParams);
    }
  });
  return requests;
};
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  createDiscussion,
  createUser,
  within,
} from '@/testing/test-utils';

import { default as DiscussionRoute } from '../discussion';

const renderDiscussion = async () => {
  const fakeUser = await createUser();
  const fakeDiscussion = await createDiscussion({ teamId: fakeUser.teamId });

  const utils = await renderApp(<DiscussionRoute />,
... [14685 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "== $f"; jq -c 'del(.id,."$schema")' $f; done | head -c 14900
````
<details><summary>result, 14900 chars</summary>

````
== api_contracts/API-DISC-LIST.json
{"type":"api_contract","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions the caller may see, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `draft: boolean` (API-DRAFT) and `pinned: boolean` next to its other fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"],"links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== api_contracts/API-DISC-PIN.json
{"type":"api_contract","title":"Pin and unpin endpoints","statement":"PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team or is another author's draft; 400 `You cannot pin a draft` when the author pins a draft; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"],"links":{"constrains":["DISC-API-PIN","DISC-PIN-UI"],"implements":["DOM-DISC-PIN"]}}
== api_contracts/API-DRAFT.json
{"type":"api_contract","title":"Draft fields and publish endpoint","statement":
... [12400 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "== $f"; jq -c 'del(.id,."$schema")' $f; done | tail -c +14900
````
<details><summary>result, 15872 chars</summary>

````
the owner: the pause is 300 ms.","The term is trimmed for q; a whitespace-only box means no q.","Decided for the owner: a change of search replaces the history entry, so Back does not step through partial terms.","The box keeps focus and the typed text while results load (the list's loading spinner must not unmount it). The app's own address updates never overwrite what is being typed, including a trailing space. When the address changes otherwise (Back, a link, opening a shared link, the Discussions nav link) the box shows that q.","A pause still pending when the user leaves the page is dropped: it must not navigate back.","A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.","In the app the route clientLoader fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window: build each new address from the latest requested one, not only from the committed one."],"links":{"depends_on":["DISC-API-LIST"]}}
== behaviors/DISC-SORT.json
{"type":"behavior","title":"Sort select orders the list","expectation":"When the user picks an option in the `Sort by` select, the address gets that sort and page 1, and the list shows the API's order for it.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx","asserts":["from ?page=2&q=<term>: choose Oldest first and assert row order, the address has q and sort=oldest without page","choose Title A–Z","choose Newest first and assert sort is gone","assert label[for] points at the select and the label does not contain it"]}],"constraints":["A native <select> whose accessible name is exactly `Sort by`, with options in this order: `Newest first` (value newest, default), `Oldest first` (oldest), `Title A–Z` (title; the dash is U+2013 en dash). It shows the sort of the address.","Associate the label with `<label htmlFor>` beside the select; do not wrap the select in the label and do not use the form `Select` component in src/components/ui/form (it wraps, and needs react-hook-form). A wrapping label would include the option text `Title A–Z`, so the e2e getByLabel('Title') would match twice.","Changing sort keeps q; choosing `Newest first` removes `sort`."],"links":{"depends_on":["DISC-API-LIST"]}}
== behaviors/DRAFT-API.json
{"type":"behavior","title":"The mocked API keeps drafts private t
... [13372 more characters]
````
</details>

**11. Bash** 
````
cd /opt/ursus/docs; cat node-types.md edge-types.md workflow.md minimalism.md
````
<details><summary>result, 29129 chars</summary>

````
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (string) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `statement`, `cat
... [26629 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,discard-changes-guard,form}.tsx components/ui/table/{table,pagination}.tsx components/layouts/dashboard-layout.tsx features/users/components/update-profile.tsx | head -700; grep -rnE "firstName|lastName|total|\.length|role" --include=*.tsx app features components lib | grep -v __tests__ | grep -v stories
````
<details><summary>result, 21323 chars</summary>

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

import { DiscardChangesGuard } from './discard-changes-guard';
import { FormDirtyContext } from './form-dirty-context';

type FormDrawerProps = {
  isDone: boolean;
  // fields are locked meanwhile: what is typed now would not be sent
  isSending?: boolean;
  triggerButton: React.ReactElement;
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
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [isDirty, setIsDirty] = React.useState(false);
  const [isAsking, setIsAsking] = React.useState(false);

  const closeNow = React.useCallback(() => {
    setIsAsking(false);
    close();
  }, [close]);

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
          // Close button, X, Escape and click outside all end up here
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
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormDirtyContext.Provider value={setIsDirty}>
            <fieldset disabled={isSending}>{children}</fieldset>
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
        {isOpen && isDirty && (
          <DiscardChangesGuard
            isAsking={isAsking}
            onKeepEditing={() => setIsAsking(false)}
            onDiscard={closeNow}
          />
        )}
      </DrawerContent>
    </Drawer>
  );
};
import * as React from 'react';
import { useBlocker } from 'react-router';
... [18823 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/react-query.ts components/ui/button/button.tsx | head -90; grep -rnE "Submit|authorId\)|\.authorId|author:|name: /close|'Close'|Publish'|/publish/i" --include=*.test.ts* . | head -50; cat features/discussions/api/pin-discussion.ts
````
<details><summary>result, 6334 chars</summary>

````
import { UseMutationOptions, DefaultOptions } from '@tanstack/react-query';

export const queryConfig = {
  queries: {
    // throwOnError: true,
    refetchOnWindowFocus: false,
    retry: false,
    staleTime: 1000 * 60,
  },
} satisfies DefaultOptions;

export type ApiFnReturnType<FnType extends (...args: any) => Promise<any>> =
  Awaited<ReturnType<FnType>>;

export type QueryConfig<T extends (...args: any[]) => any> = Omit<
  ReturnType<T>,
  'queryKey' | 'queryFn'
>;

export type MutationConfig<
  MutationFnType extends (...args: any) => Promise<any>,
> = UseMutationOptions<
  ApiFnReturnType<MutationFnType>,
  Error,
  Parameters<MutationFnType>[0]
>;
import { Slot } from '@radix-ui/react-slot';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

import { Spinner } from '../spinner';

const buttonVariants = cva(
  'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        default:
          'bg-primary text-primary-foreground shadow hover:bg-primary/90',
        destructive:
          'bg-destructive text-destructive-foreground shadow-sm hover:bg-destructive/90',
        outline:
          'border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground',
        secondary:
          'bg-secondary text-secondary-foreground shadow-sm hover:bg-secondary/80',
        ghost: 'hover:bg-accent hover:text-accent-foreground',
        link: 'text-primary underline-offset-4 hover:underline',
      },
      size: {
        default: 'h-9 px-4 py-2',
        sm: 'h-8 rounded-md px-3 text-xs',
        lg: 'h-10 rounded-md px-8',
        icon: 'size-9',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

export type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean;
    isLoading?: boolean;
    icon?: React.ReactNode;
  };

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  (
    {
      className,
      variant,
      size,
      asChild = false,
      children,
      isLoading,
      icon,
      ...props
    },
    ref,
  ) => {
    const Comp = asChild ? Slot : 'button';
    return (
      <Comp
      
... [3834 more characters]
````
</details>

I've read the code and the spec graph, and I'm now writing the mocked API changes, followed by the UI, tests and graph.


**14. Bash** 
````
cat > /tmp/api.py <<'EOF'
import re
def sub(f, a, b, c=1):
    s=open(f).read()
    assert s.count(a)>=1, (f,a)
    s=s.replace(a,b) if c==0 else s.replace(a,b,c)
    open(f,'w').write(s)

sub('testing/mocks/db.ts',"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

u='testing/mocks/utils.ts'
open(u,'a').write('''
// how answers name the author of a discussion or comment: somebody who is not in
// the team (any more) is a former member, and nothing else is said about them
export function findAuthor(authorId: string, teamId: string | undefined) {
  const author = db.user.findFirst({
    where: {
      id: {
        equals: authorId,
      },
    },
  });
  return author && author.teamId === teamId
    ? sanitizeUser(author)
    : formerMember();
}

export const formerMember = () => ({
  firstName: 'Former',
  lastName: 'member',
});

// discussions and comments are sent with `author` only, never with `authorId`,
// which would still tell a former member apart
export function withAuthor<T extends { authorId: string }>(
  { authorId, ...record }: T,
  teamId: string | undefined,
) {
  return { ...record, author: findAuthor(authorId, teamId) };
}

export const DISCUSSION_CLOSED = 'Discussion is closed';
''')

d='testing/mocks/handlers/discussions.ts'
s=open(d).read()
a=s.index('const findAuthor'); b=s.index('const setPinned')
s=s[:a]+s[b:]
s=s.replace("""  sanitizeUser,
  networkDelay,
  findVisibleDiscussion,
""","""  networkDelay,
  findVisibleDiscussion,
  withAuthor,
  DISCUSSION_CLOSED,
""")
s=s.replace("return HttpResponse.json(discussion);","return HttpResponse.json(withAuthor(discussion, user.teamId));")
s=s.replace("""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    return HttpResponse.json(result);""","""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    return HttpResponse.json(withAuthor(result!, user.teamId));""")
# list
s=s.replace("""        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));""","""        .map((discussion) => ({
          ...withAuthor(discussion, user?.teamId),
          commentCount: db.comment.count({
            where: { discussionId: { equals: discussion.id } },
          }),
        }));""")
s=s.replace("""        const result = {
          ...discussion,
          author: findAuthor(discussion.authorId),
        };

        return HttpResponse.json({ data: result });""","""        return HttpResponse.json({
          data: withAuthor(discussion, user?.teamId),
        });""")
# create
s=s.replace("""      await persistDb('discussion');
      return HttpResponse.json(result);""","""      await persistDb('discussion');
      return HttpResponse.json(withAuthor(result, user?.teamId));""")
# patch
s=s.replace("""        requireAdmin(user);
        if (!findVisibleDiscussion(discussionId, user)) {
          return 
... [20255 more characters]
````
<details><summary>result, 7743 chars</summary>

````
9-
10:export const createDiscussionInputSchema = z.object({
11-  title: z.string().min(1, 'Required'),
12-  body: z.string().min(1, 'Required'),
13-});
14-
15:export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;
16-
17-export const createDiscussion = ({
18-  data,
19-}: {
20:  data: CreateDiscussionInput & { draft?: boolean };
21-}): Promise<Discussion> => {
22-  return api.post(`/discussions`, data);
23-};
[96msrc/features/discussions/api/get-discussions.ts[0m:[93m9[0m:[93m13[0m - [91merror[0m[90m TS2300: [0mDuplicate identifier 'ListedDiscussion'.

[7m9[0m export type ListedDiscussion = Discussion & { commentCount: number };
[7m [0m [91m            ~~~~~~~~~~~~~~~~[0m

[96msrc/features/discussions/api/get-discussions.ts[0m:[93m28[0m:[93m13[0m - [91merror[0m[90m TS2300: [0mDuplicate identifier 'ListedDiscussion'.

[7m28[0m export type ListedDiscussion = Discussion & { commentCount: number };
[7m  [0m [91m            ~~~~~~~~~~~~~~~~[0m

[96msrc/features/discussions/components/create-discussion.tsx[0m:[93m36[0m:[93m39[0m - [91merror[0m[90m TS2353: [0mObject literal may only specify known properties, and 'draft' does not exist in type '{ title: string; body: string; } | ((prevState: { title: string; body: string; } | undefined) => { title: string; body: string; } | undefined)'.

[7m36[0m             setToPublish({ ...values, draft: false });
[7m  [0m [91m                                      ~~~~~[0m

[96msrc/features/discussions/components/create-discussion.tsx[0m:[93m38[0m:[93m35[0m - [91merror[0m[90m TS2353: [0mObject literal may only specify known properties, and 'draft' does not exist in type '{ title: string; body: string; }'.

[7m38[0m             onCreate({ ...values, draft: true });
[7m  [0m [91m                                  ~~~~~[0m


Found 4 errors in 2 files.

Errors  Files
     2  src/features/discussions/api/get-discussions.ts[90m:9[0m
     2  src/features/discussions/components/create-discussion.tsx[90m:36[0m

/work/bulletproof-react/apps/react-vite/src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
  47:6  warning  React Hook React.useCallback has a missing dependency: 'disclosure'. Either include it or remove the dependency array  react-hooks/exhaustive-deps

/work/bulletproof-react/apps/react-vite/src/features/discussions/api/get-discussions.ts
   9:13  error  Multiple exports of name 'ListedDiscussion'  import/export
  28:
... [5243 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/fix.py <<'EOF'
g='src/features/discussions/api/get-discussions.ts'
s=open(g).read()
t="export type ListedDiscussion = Discussion & { commentCount: number };"
i=s.rindex(t); s=s[:i]+s[i+len(t):]
open(g,'w').write(s)
c='src/features/discussions/components/create-discussion.tsx'
s=open(c).read()
s=s.replace("""const CreateDiscussionForm""","""type NewDiscussion = CreateDiscussionInput & { draft: boolean };

const CreateDiscussionForm""")
s=s.replace("onCreate: (data: CreateDiscussionInput) => void;","onCreate: (data: NewDiscussion) => void;")
s=s.replace("React.useState<CreateDiscussionInput>()","React.useState<NewDiscussion>()")
open(c,'w').write(s)
d='src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx'
s=open(d).read()
s=s.replace("  const { open } = disclosure;","  const { open, close: closeOwn } = disclosure;").replace("    disclosure.close();","    closeOwn();").replace("[disclosure.close, onOpenChange]","[closeOwn, onOpenChange]")
open(d,'w').write(s)
EOF
python3 /tmp/fix.py; npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; yarn vitest run > /tmp/test.log 2>&1; grep -E "✗|×|FAIL|Test Files|Tests |Error:" /tmp/test.log | head -30; git status --short | wc -l; cat src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; cat src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 8674 chars</summary>

````
   × Submit publishes at once, with the message it had before 4683ms
   × Publish on the page of a draft publishes it and brings comments 1514ms
   × shows a created discussion in its place 1696ms
   × should create, render and delete discussions 2556ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit publishes at once, with the message it had before
TestingLibraryElementError: Unable to find role="row" and name `/Delicate/`
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Publish on the page of a draft publishes it and brings comments
TestingLibraryElementError: Unable to find role="button" and name "Create Comment"
 FAIL  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows a created discussion in its place
AssertionError: expected [] to deeply equal [ 'Apple', 'Banana', 'Cherry' ]
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
Error: expect(element).not.toBeInTheDocument()
 Test Files  3 failed | 24 passed (27)
      Tests  4 failed | 105 passed (109)
26
import { useQueryClient } from '@tanstack/react-query';
import Cookies from 'js-cookie';

import { AuthLayout } from '@/components/layouts/auth-layout';
import { useNotifications } from '@/components/ui/notifications';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import { default as DiscussionRoute } from '../discussion';
import { default as DiscussionsRoute } from '../discussions';

const notifications = () =>
  useNotifications.getState().notifications.map((n) => n.title);

beforeEach(() => {
  useNotifications.setState({ notifications: [] });
  db.discussion.deleteMany({ where: {} });
  Cookies.remove(AUTH_COOKIE);
});

const openCreateForm = async () => {
  const user = await createUser({ role: 'ADMIN' });
  await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
  });
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog', {
    name: 'Create Discussion',
  });
  await userEvent.type(within(drawer).getByLa
... [6174 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/t.py <<'EOF'
D='src/app/routes/app/discussions/__tests__/'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
d=D+'discussions-draft.test.tsx'
confirm="""
const confirmPublish = async () => {
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(question).getByRole('button', { name: 'Publish' }),
  );
};
"""
sub(d,"const openCreateForm",confirm.lstrip()+"\nconst openCreateForm")
sub(d,"""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  const row""","""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await confirmPublish();

  const row""")
sub(d,"test('Submit publishes at once,","test('Submit publishes after asking,")
sub(d,"""  await userEvent.click(publish);
""","""  await userEvent.click(publish);
  await confirmPublish();
""")
sub(d,"""test('a form sent without naming Submit""","""test('Submit asks first, and Cancel keeps the form and publishes nothing', async () => {
  const drawer = await openCreateForm();

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  expect(db.discussion.getAll()).toEqual([]);
  await userEvent.click(
    within(question).getByRole('button', { name: 'Cancel' }),
  );

  await waitFor(() => expect(question).not.toBeInTheDocument());
  expect(within(drawer).getByLabelText('Title')).toHaveValue('Delicate');
  await new Promise((resolve) => setTimeout(resolve, 500));
  expect(db.discussion.getAll()).toEqual([]);
});

test('Publish on the page of a draft asks first, and Cancel keeps it', async () => {
  const user = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    draft: true,
  });
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
  });

  await userEvent.click(
    await screen.findByRole('button', { name: 'Publish' }),
  );
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(question).getByRole('button', { name: 'Cancel' }),
  );

  await waitFor(() => expect(question).not.toBeInTheDocument());
  await new Promise((resolve) => setTimeout(resolve, 500));
  expect(db.discussion.getAll()).toMatchObject([{ draft: true }]);
});

test('a form sent without naming Submit""")
sub(D+'discussions-fresh.test.tsx',"""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
""","""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await userEvent.click(
    await screen.findByRole('button', { name: 'Publish' }),
  );
""")
m=D+'discussions.test.tsx'
sub(m,"""    await userEvent.click(submitButton);

""","""    await userEvent.
... [16126 more characters]
````
<details><summary>result, 653 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: bvpnl1h0k). Output is being written to: /tmp/claude-0/-work-bulletproof-react/5d3fd161-3703-46cc-953c-ceffe95baaa5/tasks/bvpnl1h0k.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

While the tests run, I'll write the graph nodes.


**17. Bash** 
````
cat > /tmp/g.py <<'EOF'
import json,glob,os
root='/work/bulletproof-react/specgraph/'
S="https://ursus.invalid/schemas/node.schema.json"
idx=json.load(open(root+'graph.json'))
dirs={'feature':'features','domain':'domains','api_contract':'api_contracts','behavior':'behaviors','policy':'policies'}
def path(i): return glob.glob(root+f'nodes/*/{i}.json')[0]
def load(i): return json.load(open(path(i)))
def save(n):
    json.dump(n,open(path(n['id']),'w'),indent=2,ensure_ascii=False)
def new(n):
    p=f"nodes/{dirs[n['type']]}/{n['id']}.json"
    json.dump({"$schema":S,**n},open(root+p,'w'),indent=2,ensure_ascii=False)
    idx['nodes'].append({"id":n['id'],"path":p,"expectedType":n['type']})
def V(f,*a):
    return {"command":"cd apps/react-vite && yarn vitest run "+f,"asserts":list(a)}
A='src/app/routes/app/discussions/__tests__/'
H='src/testing/mocks/handlers/__tests__/'
CL=H+'discussions-close.test.ts'; FO=H+'former-member.test.ts'

new({"id":"CLOSE","type":"feature","title":"Closed discussions","description":"Keeping a discussion of apps/react-vite as the record of what was agreed, including the mocked API.","links":{"contains":["DOM-CLOSED","API-CLOSE","CLOSE-API","CLOSE-UI"]}})
new({"id":"DOM-CLOSED","type":"domain","title":"Closed discussion","statement":"A discussion is open or closed (`closed: boolean`, false when created). Only an ADMIN of its team closes it or reopens it. A closed discussion is the record of what was agreed: as long as it is closed nothing in it changes, for nobody, admins included (no new comments, none deleted, no edit of title or body). Deleting the whole discussion, pinning and unpinning stay possible. A draft cannot be closed: it has no comments and nothing agreed yet (decided for the owner). Closing can be taken back by reopening.","verification":[V(CL,"every change to the content of a closed discussion is refused and changes nothing","delete, pin and unpin still work","a draft cannot be closed")],"links":{"constrains":["API-CLOSE","CLOSE-API","CLOSE-UI"]}})
new({"id":"API-CLOSE","type":"api_contract","title":"Close and reopen endpoints, and what a closed discussion refuses","statement":"PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; 200 with the discussion, persisted like other writes; closing a closed and reopening an open one change nothing. 401 signed out, 403 for a non-admin, 404 `Discussion not found` for an id the caller cannot see, 400 `You cannot close a draft`. Every Discussion in every answer has `closed`; POST and PATCH ignore it in the request. While closed, PATCH /discussions/:id, POST /comments and DELETE /comments/:id answer 409 `Discussion is closed` and change nothing; the older non-admin refusal of PATCH (500) comes first. DELETE /comments/:id answers 404 `Comment not found` for a comment that does not exist or whose discussion the caller cannot see.","verification":[V(CL,"the statuses and messages above","every answer has closed")],"links":{"impleme
... [8326 more characters]
````
<details><summary>result, 1918 chars</summary>

````
formatted nodes/features/DISC.json
formatted nodes/policies/POL-DISC-CODE.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/behaviors/DISC-PIN-UI.json
formatted nodes/behaviors/DRAFT-UI.json
formatted nodes/policies/POL-NOTIFY.json
formatted nodes/features/CLOSE.json
formatted nodes/domains/DOM-CLOSED.json
formatted nodes/api_contracts/API-CLOSE.json
formatted nodes/behaviors/CLOSE-API.json
formatted nodes/behaviors/CLOSE-UI.json
formatted nodes/policies/POL-CONFIRM.json
formatted nodes/policies/POL-COUNT.json
formatted nodes/behaviors/DISC-COUNT.json
formatted nodes/features/MEMBER.json
formatted nodes/domains/DOM-FORMER.json
formatted nodes/behaviors/FORMER-API.json
formatted nodes/behaviors/FORMER-UI.json
formatted graph.json
19 file(s) changed
ok: 0 error(s), 0 warning(s)
   × an admin closes and reopens a discussion 1539ms
   × a comment refused because of closing keeps the typed text 1660ms
   × the count in the list follows a new comment 2430ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > an admin closes and reopens a discussion
TestingLibraryElementError: Found multiple elements with the text: /by Joseph_Mayer/
 FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > a comment refused because of closing keeps the typed text
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > the count in the list follows a new comment
TestingLibraryElementError: Unable to find an element with the text: 2 comments. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 Test Files  1 failed | 30 passed (31)
      Tests  3 failed | 125 passed (128)

[exited with code 0]
````
</details>

**18. Bash** 
````
cd apps/react-vite; f=src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx'
s=open(f).read()
import re
a=s.index("  expect(screen.getByText(new RegExp(`by ${user.firstName}`)))"); b=s.index("\n",s.index("toBeVisible();",a))+1
s=s[:a]+"""  // the discussion and the comment still say who wrote them
  expect(screen.getAllByText(new RegExp(`by ${user.firstName}`))).toHaveLength(
    2,
  );
"""+s[b:]
s=s.replace("within(drawer).getByRole('button', { name: 'Close' })","within(drawer).getAllByRole('button', { name: 'Close' })[0]")
open(f,'w').write(s)
EOF
npx prettier --write $f >/dev/null; yarn vitest run $f > /tmp/test.log 2>&1; grep -E "×|✓|Tests |Error" /tmp/test.log; grep -n -A60 "FAIL.*count in the list" /tmp/test.log | grep -iE "comment|row|spinner|loading" | head -30
````
<details><summary>result, 2476 chars</summary>

````
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
   ✓ an admin closes and reopens a discussion 1929ms
   ✓ a member gets no way to close, reopen or comment when closed 699ms
   ✓ a draft cannot be closed 463ms
   ✓ a comment refused because of closing keeps the typed text 1469ms
   ✓ the list marks closed rows and counts comments, at most 99 528ms
   × the count in the list follows a new comment 2074ms
                        [0mError quos aperiam et dolor et sit occaecati. Qui minima officia pariatur dolorem sit. Et incidunt consequatur eaque unde sunt sit dolore. Et quia ut rerum. Fugit sunt architecto cupiditate voluptas.[0m
                        [0mError quos aperiam et dolor et sit occaecati. Qui minima officia pariatur dolorem sit. Et incidunt consequatur eaque unde sunt sit dolore. Et quia ut rerum. Fugit sunt architecto cupiditate voluptas.[0m
   ✓ a removed author is shown as Former member 677ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TestingLibraryElementError: Unable to find an element with the text: 2 comments. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
                        [0mError quos aperiam et dolor et sit occaecati. Qui minima officia pariatur dolorem sit. Et incidunt consequatur eaque unde sunt sit dolore. Et quia ut rerum. Fugit sunt architecto cupiditate voluptas.[0m
                        [0mError quos aperiam et dolor et sit occaecati. Qui minima officia pariatur dolorem sit. Et incidunt consequatur eaque unde sunt sit dolore. Et quia ut rerum. Fugit sunt architecto cupiditate voluptas.[0m
      Tests  1 failed | 6 passed (7)
901: FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > the count in the list follows a new comment
902-TestingLibraryElementError: Unable to find an element with the text: 2 comments. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
904-Ignored nodes: comments, script, style
920-            [33maria-label[39m=[32m"Comment Created"[39m
959-                  [0mComment Created[0m
````
</details>

**19. Bash** 
````
cd apps/react-vite; f=src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
sed -i "s/  await screen.findByText('Comment Created');/  await waitFor(() => expect(drawer).not.toBeInTheDocument());/" $f
(yarn -s check-types && yarn -s lint && yarn vitest run > /tmp/test.log 2>&1); echo $?; grep -E "×|FAIL|Test Files|Tests " /tmp/test.log | head
````
<details><summary>result, 125 chars</summary>

````
/bin/bash: line 3: cd: apps/react-vite: No such file or directory
0
 Test Files  31 passed (31)
      Tests  128 passed (128)
````
</details>

**20. Bash** 
````
cat playwright.config.ts mock-server.ts; cat e2e/tests/auth.setup.ts | head -20; ls -a . | grep -E "env|mocked"; git status --short
````
<details><summary>result, 5831 chars</summary>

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
import { createMiddleware } from '@mswjs/http-middleware';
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
app.use(logger());
app.use(createMiddleware(...handlers));

initializeDb().then(() => {
  console.log('Mock DB initialized');
  app.listen(env.APP_MOCK_API_PORT, () => {
    console.log(
      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
    );
  });
});
import { test as setup, expect } from '@playwright/test';
import { createUser } from '../../src/testing/data-generators';

const authFile = 'e2e/.auth/user.json';

setup('authenti
... [3331 more characters]
````
</details>

Unit and integration tests pass. Next is a real-browser run: the smoke test, plus a temporary spec for the dialog stacked over the drawer and the closed flow.


**21. Bash** 
````
ls mocked-db.json e2e/.auth 2>/dev/null
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';
test('tmp', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Tmp topic');
  await page.getByLabel('Body').fill('Body');
  await page.getByRole('button', { name: 'Submit' }).click();
  const q = page.getByRole('dialog', { name: 'Publish Discussion' });
  await q.getByRole('button', { name: 'Cancel' }).click();
  await expect(q).toBeHidden();
  await expect(page.getByLabel('Title')).toHaveValue('Tmp topic');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.keyboard.press('Escape');
  await expect(q).toBeHidden();
  await expect(page.getByLabel('Title')).toBeVisible();
  await page.getByRole('button', { name: 'Submit' }).click();
  await q.getByRole('button', { name: 'Publish' }).click();
  const row = page.getByRole('row', { name: /Tmp topic/ });
  await expect(row).toContainText('0 comments');
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeHidden();
  await page.screenshot({ path: '/tmp/closed.png' });
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(row).toContainText('Closed');
  await row.getByRole('button', { name: 'Delete Discussion' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Delete Discussion' }).click();
  await expect(row).toBeHidden();
});
EOF
(yarn run-mock-server > /tmp/mock.log 2>&1 &) ; sleep 6
timeout 300 npx playwright test -c pw.tmp.config.ts --workers=1 2>&1 | tail -30
````
<details><summary>result, 560 chars</summary>

````
Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:2:1 › tmp
[1A[2K  4 passed (45.2s)
````
</details>

All four e2e tests pass in Chromium. Now the checks the implement skill asks for: the new tests against the old source, then one mutation for each stated property.


**22. Bash** 
````
pkill -f mock-server; pkill -f "vite-node"; rm -rf pw.tmp.config.ts e2e/tests/zz-tmp.spec.ts mocked-db.json e2e/.auth test-results playwright-report
cat > /tmp/mut.py <<'EOF'
import subprocess
A='src/app/routes/app/discussions/__tests__/'
H='src/testing/mocks/handlers/__tests__/'
UI=A+'discussions-closed.test.tsx'; CL=H+'discussions-close.test.ts'; FO=H+'former-member.test.ts'
D='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'
m=[
('patch409',D,'if (discussion.closed) {','if (false) {',CL),
('post409',C,'if (discussion.closed) {\n        return','if (false) {\n        return',CL),
('closeAdmin',D,"const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return discussionNotFound();\n    }\n    // a draft","const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return HttpResponse.json({});\n    }\n    // a draft",CL),
('draftClose',D,'if (closed && discussion.draft) {','if (false) {',CL),
('cmtTeam',C,'comment && findVisibleDiscussion(comment.discussionId, user);',"comment && db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } });",CL),
('formerTeam','src/testing/mocks/utils.ts','author && author.teamId === teamId','author',FO),
('userDelete','src/testing/mocks/handlers/users.ts','result && formerMember()','result',FO),
('cap','src/utils/format.ts','count > 99','count > 100',UI),
('cap2','src/utils/format.ts','count > 99','count >= 99',UI),
('plural','src/utils/format.ts',"count === 1 ? '' : 's'","'s'",UI),
('listcount',D,"where: { discussionId: { equals: discussion.id } },","where: {},",UI),
('invalidate','src/features/comments/api/create-comment.ts',"      queryClient.invalidateQueries({ queryKey: ['discussions'] });\n      onSuccess","      onSuccess",UI),
('delcmtUI','src/features/comments/components/comments-list.tsx','{!isClosed && (','{(',UI),
('createUI','src/features/comments/components/comments.tsx','isOffered={!isClosed}','isOffered',UI),
('updateUI','src/features/discussions/components/update-discussion.tsx','isOffered={!discussion?.closed}','isOffered',UI),
('keepOpen','src/components/ui/form/form-drawer.tsx','!isOffered && !isOpen','!isOffered',UI),
('draftBtn','src/features/discussions/components/discussion-view.tsx','{!discussion.draft && (\n            <CloseDiscussion','{true && (\n            <CloseDiscussion',UI),
('admin','src/features/discussions/components/close-discussion.tsx','allowedRoles={[ROLES.ADMIN]}','allowedRoles={[ROLES.ADMIN, ROLES.USER]}',UI),
('remove','src/features/users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['comments'] });","",A+'former-member-fresh.test.tsx'),
('cancel','src/features/discussions/components/create-discussion.tsx',"if (!isOpen) setToPublish(undefined);","if (!isOpen && toPublish) { onCreate(toPublish); setToPublish(undefined); }",A+'discussions-draft.test.tsx'),
]
for n,f,a,b,t in m:
    s=open(f).read()
    if a not in s: print(n,'MISSING
... [714 more characters]
````
<details><summary>result, 423 chars</summary>

````
patch409 caught
post409 caught
closeAdmin caught
draftClose caught
cmtTeam caught
formerTeam caught
userDelete caught
cap caught
cap2 caught
plural caught
listcount caught
invalidate caught
delcmtUI caught
createUI caught
updateUI caught
keepOpen caught
draftBtn caught
admin caught
remove caught
cancel caught
⎯⎯⎯⎯⎯⎯ Failed Tests 20 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  7 failed | 11 passed (18)
      Tests  20 failed | 71 passed (91)
53
````
</details>

**23. Bash** 
````
f=src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
cat >> $f <<'EOF'

const closeElsewhere = (id: string) =>
  db.discussion.update({
    where: { id: { equals: id } },
    data: { closed: true },
  });

test('a refused deletion of a comment reloads the closed discussion', async () => {
  const { user, id } = await setUp();
  await renderPage(user, id);
  await screen.findByText('Yes');
  await userEvent.click(button('Delete Comment')!);
  const question = await screen.findByRole('dialog');
  closeElsewhere(id);

  await userEvent.click(
    within(question).getByRole('button', { name: 'Delete Comment' }),
  );

  await screen.findByText('Closed', {}, { timeout: 4000 });
  expect(button('Delete Comment')).not.toBeInTheDocument();
  expect(db.comment.count({ where: { discussionId: { equals: id } } })).toBe(1);
});

test('a refused edit reloads the closed discussion and keeps the text', async () => {
  const { user, id } = await setUp();
  await renderPage(user, id);
  await userEvent.click(button('Update Discussion')!);
  const drawer = await screen.findByRole('dialog', {
    name: 'Update Discussion',
  });
  await userEvent.type(within(drawer).getByLabelText('Title'), ' too');
  closeElsewhere(id);

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  await screen.findByText('Closed', {}, { timeout: 4000 });
  expect(within(drawer).getByLabelText('Title')).toHaveValue('Agreed too');
});

test('the count in the list follows a deleted comment', async () => {
  const { user, id } = await setUp();
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });
  await screen.findByText('1 comment');

  await router.navigate(`/app/discussions/${id}`);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Delete Comment' }),
  );
  await userEvent.click(
    within(await screen.findByRole('dialog')).getByRole('button', {
      name: 'Delete Comment',
    }),
  );
  await screen.findByText('Comment Deleted');
  await router.navigate('/app/discussions');

  expect(await screen.findByText('0 comments')).toBeInTheDocument();
});
EOF
npx prettier --write $f >/dev/null
python3 - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('m=[\n'); b=s.index('for n,f,a,b,t in m:')
s=s[:a]+'''E="    onError: () => {\\n      queryClient.invalidateQueries("
m=[
('delErr','src/features/comments/api/delete-comment.ts',E,"    onError: () => {\\n      void (",UI),
('updErr','src/features/discussions/api/update-discussion.ts',E,"    onError: () => {\\n      void (",UI),
('delCount','src/features/comments/api/delete-comment.ts',"      queryClient.invalidateQueries({ queryKey: ['discussions'] });\\n      onSuccess","      onSuccess",UI),
]
'''+s[b:]
open('/tmp/mut2.py','w').write(s)
EOF
python3 /tmp/mut2.py
(yarn -s check-types && yarn -s lint
... [204 more characters]
````
<details><summary>result, 5281 chars</summary>

````
delErr caught
updErr caught
delCount caught
0
 Test Files  31 passed (31)
      Tests  131 passed (131)
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, API-DISC-LIST, DISC-PIN-UI, DRAFT-UI, POL-NOTIFY, CLOSE, DOM-CLOSED, API-CLOSE, CLOSE-API, CLOSE-UI, POL-CONFIRM, POL-COUNT, DISC-COUNT, MEMBER, DOM-FORMER, FORMER-API, FORMER-UI
Changed only in what binds no other node: DISC

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for apps/react-vite	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
POL-NOTIFY	No new success notifications	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY
POL-CONFIRM	What cannot be taken back asks first	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY
POL-COUNT	How the app shows numbers of things	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY
DOM-FORMER	Former member	binds DISC-API-LIST
 M apps/react-vite/e2e/tests/smoke.spec.ts
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M apps/react-vite/src/app/routes/app/dis
... [2781 more characters]
````
</details>

**24. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Request: "everything that can't be taken back" names no list. Guessed: delete discussion/comment/user (asked already), Publish, and Submit in the create form (it publishes). Saving an edit does not count. Recorded in POL-CONFIRM.
- (minor) Graph: DRAFT-UI said Publish acts without confirmation; the request reverses that. Edited.
- (minor) Repository: DELETE /comments/:id had no team check, so another team's admin could delete from a closed discussion. Added the check.
- (minor) Repository: CommentsList wraps date and author in the delete permission, so a USER sees neither on other people's comments (also no "Former member" there). Left as it was.
- (minor) Repository: GET /comments is not limited to the caller's team, and POST /comments spreads the request body (a client can set authorId). Not part of the request; left.
- (minor) ursus: added the new nodes by writing their JSON and graph.json entries from a script rather than with `ursus new`; `ursus fmt` and `check --strict` pass on the result.
- (minor) Tooling: a combined test/lint run exceeded the 120 s default command timeout and went to the background; later runs used a longer timeout.
- (minor) e2e: the repository's Playwright config needed a temporary override to use the preinstalled Chromium (not committed).
EOF
git add -A apps specgraph && git commit -q -F - <<'EOF'
feat(react-vite): closed discussions, confirmations, comment counts, former members

- Admins close and reopen a discussion; while closed, the mocked API refuses
  new and deleted comments and edits with 409, and the app does not offer them.
- Publish and Submit (create form) ask before publishing.
- The list shows "Closed" and the number of comments (99+ above 99).
- People who left the team are answered and shown as "Former member".

Open decisions:
- Drafts cannot be closed (400); alternative: allow it (DOM-CLOSED).
- "Closed" also shows on the discussion page; alternative: list only (CLOSE-UI).
- A form open when somebody else closes the discussion stays with its text; alternative: remove it (CLOSE-UI).
- Submit in the create form asks too, button "Publish"; saving an edit does not ask; Discard keeps its own wording (POL-CONFIRM).
- Page numbers and the pin limit are not "numbers of things"; the API gives exact counts (POL-COUNT).
- Discussion and comment answers carry `author`, never `authorId`, writes included (FORMER-API).
- DELETE /users/:id answers only Former member (FORMER-API).
- DELETE /comments/:id is 404 for unknown or other-team comments (API-CLOSE).
EOF
ursus sync --code apps/react-vite/src apps/react-vite/e2e; ursus check --strict; git status --short; git log --oneline | head -1
````
<details><summary>result, 166 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
bec6980 feat(react-vite): closed discussions, confirmations, comment counts, former members
````
</details>

All four changes are built in `apps/react-vite`, mocked API included, and committed as one commit (`bec6980`) together with the graph.

**What you get**
- **Closing:** admins can close and reopen a discussion from its page, and closed ones show "Closed" in the list. While one is closed, the API refuses new comments, comment deletion and edits with 409 `Discussion is closed`, and the app doesn't offer them. Deleting and pinning still work.
- **Asking first:** publishing now asks, with "Publish" and "Cancel". This also applies to "Submit" in the create form, since that publishes too.
- **Comment counts:** each row shows "1 comment", "12 comments", "99+ comments".
- **People who left:** they appear as "Former member", and API answers say nothing else about them, not even their id.

**Decisions I made for you** (overrule any of them)
- Drafts can't be closed.
- "Closed" also appears on the discussion page, so the missing buttons make sense.
- If someone else closes a discussion while you're typing, your text stays in the open form, but it can't be submitted.
- Saving an edit doesn't ask for confirmation. The existing "Discard changes?" dialog keeps its "Keep editing" and "Discard" buttons.
- Page numbers and the pin limit don't count as "numbers of things". The API returns exact comment counts.
- API answers for discussions and comments now include `author` and no longer `authorId`.
- I also fixed a hole where an admin of another team could delete your team's comments, including from closed discussions.

**Checks**
- `vitest`: 131 of 131 passed.
- `check-types` and `lint`: clean.
- **End-to-end (Chromium):** the setup, profile and smoke tests passed, plus a temporary test of the new dialog and closing flow. I updated the smoke test for the extra "Publish" click. That run came before I added the last three tests, which changed no app code.
- **Tests catch breakage:** 20 tests failed against the old source, and all 23 deliberate breakages of the new code were caught.
- **Graph:** `ursus check --strict` and `ursus sync` are clean.

**Noticed but not changed**
- Regular users don't see the date or author on other people's comments, so they won't see "Former member" there either. This was already the case, and it's worth fixing.
- The comments API doesn't check which team you're in when reading.
- When posting a comment, the API lets a client set `authorId`, so someone could post under another person's name.

The work log is in `/work/handoff/worklog.md`.
