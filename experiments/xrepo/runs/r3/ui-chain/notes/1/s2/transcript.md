# 1 / s2


**1. Bash** 
````
git status && git log --oneline | head -5 && cat docs/product.md && ls docs apps/react-vite /work/handoff; cd apps/react-vite && git ls-files src e2e generators __mocks__ | cat && cat package.json
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a6748a33-7ab3-4ae1-98c8-da52a0d4177a/tool-results/b3wu3yz41.txt

Preview (start and end):
On branch main
nothing to commit, working tree clean
80fd431 Add discussion drafts and ask before discarding unsent input
d2c95c8 Initial commit
# Discussions

Search, sort, linkable list state, pinning and drafts for discussions in `apps/react-vite`, and two rules for the whole app: unsent input is not lost, and success needs no message.

Choices marked **(owner)** were decided for the owner.

## Scope and conventions

These are hard rules.

[… 30.2KB omitted …]
    "@types/react": "^18.3.1",
    "@types/react-dom": "^18.3.0",
    "@typescript-eslint/eslint-plugin": "^7.8.0",
    "@typescript-eslint/parser": "^7.8.0",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.19",
    "cors": "^2.8.5",
    "eslint": "8",
    "eslint-config-prettier": "^9.1.0",
    "eslint-import-resolver-typescript": "^3.6.1",
    "eslint-plugin-import": "^2.29.1",
    "eslint-plugin-jest-dom": "^5.4.0",
    "eslint-plugin-jsx-a11y": "^6.8.0",
    "eslint-plugin-playwright": "^1.6.0",
    "eslint-plugin-prettier": "^5.1.3",
    "eslint-plugin-react": "^7.34.1",
    "eslint-plugin-react-hooks": "^4.6.2",
    "eslint-plugin-tailwindcss": "^3.15.1",
    "eslint-plugin-testing-library": "^6.2.2",
    "eslint-plugin-vitest": "^0.5.4",
    "express": "^4.19.2",
    "husky": "^9.0.11",
    "jest-environment-jsdom": "^29.7.0",
    "js-cookie": "^3.0.5",
    "jsdom": "^24.0.0",
    "lint-staged": "^15.2.2",
    "msw": "^2.2.14",
    "pino-http": "^10.1.0",
    "pino-pretty": "^11.1.0",
    "plop": "^4.0.1",
    "pm2": "^5.4.0",
    "postcss": "^8.4.38",
    "prettier": "^3.2.5",
    "storybook": "^8.0.9",
    "tailwindcss": "^3.4.3",
    "typescript": "^5.4.5",
    "vite": "^5.2.10",
    "vite-node": "^1.6.0",
    "vite-tsconfig-paths": "^4.3.2",
    "vitest": "^2.1.4"
  },
  "msw": {
    "workerDirectory": "public"
  },
  "lint-staged": {
    "*.+(ts|tsx)": [
      "yarn lint",
      "bash -c 'yarn check-types'"
    ]
  }
}
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/bulletproof-react/docs/product.md"
}
````
<details><summary>result, 22442 chars</summary>

````
1	# Discussions
2	
3	Search, sort, linkable list state, pinning and drafts for discussions in `apps/react-vite`, and two rules for the whole app: unsent input is not lost, and success needs no message.
4	
5	Choices marked **(owner)** were decided for the owner.
6	
7	## Scope and conventions
8	
9	These are hard rules.
10	
11	- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
12	- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (`components`, `hooks`, `lib`, `types`, `utils`) never import from `features` or `app`.
13	- There is no real backend. Server behavior lives in the MSW handlers in `src/testing/mocks/handlers`, which also serve the browser and `mock-server.ts`.
14	- The full test suite, type check and lint pass.
15	- Existing tests keep passing. One that asserts something this feature changes (for example a table row's accessible name) is updated, not deleted or weakened.
16	- `e2e/tests/smoke.spec.ts` keeps working. It finds the drawer fields with `getByLabel('Title')` and `getByLabel('Body')` on the discussions page, clicks the buttons `Create Discussion` and `Delete Discussion` and the link `View`, and expects `No Entries Found` when the team has no discussions and no search is active. No new control may make those selectors match more than one element.
17	- Run `e2e` against a server started from your own checkout: `playwright.config.ts` reuses whatever already listens on port 3000.
18	
19	## Domain rules
20	
21	### The discussion list
22	
23	A team's discussion list is defined by a search term `q`, a sort and a page. It holds the published discussions and the signed-in user's own drafts; other people's drafts are not part of it (see [Drafts](#drafts)).
24	
25	- **Matching:** leading and trailing whitespace is removed from `q`, and an empty result means no search. Otherwise a discussion matches when its title contains `q` as a literal substring (not a pattern), ignoring case. Only the title is searched.
26	- **Sort:** `newest` (`createdAt` descending), `oldest` (`createdAt` ascending) or `title` (title ascending, ignoring case). `newest` is the default, and any other value means `newest`. **(owner)** The `newest` default replaces the earlier order, which was the mock database insertion order (oldest first).
27	- **Order:** matching pinned discussions come first, then matching unpinned ones
... [19942 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react && ls docs apps/react-vite /work/handoff; cd apps/react-vite && git ls-files src e2e generators __mocks__ | cat 
````
<details><summary>result, 7376 chars</summary>

````
/work/handoff:

apps/react-vite:
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
mocked-db.json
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

docs:
additional-resources.md
api-layer.md
application-overview.md
assets
components-and-styling.md
deployment.md
error-handling.md
performance.md
product.md
project-standards.md
project-structure.md
security.md
state-management.md
testing.md
__mocks__/vitest-env.d.ts
__mocks__/zustand.ts
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
generators/component/component.stories.tsx.hbs
generators/component/component.tsx.hbs
generators/component/index.cjs
generators/component/index.ts.hbs
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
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
src/components/ui/button/button.stories.tsx
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.ts
... [4876 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react && git show --stat HEAD | cat
````
<details><summary>result, 2392 chars</summary>

````
commit 80fd4312fff768b8510602c4e501dd2b74ec4751
Author: Dev <dev@localhost>
Date:   Wed Dec 23 07:24:20 2026 +0000

    Add discussion drafts and ask before discarding unsent input
    
    - Drafts: save, publish, edit, delete. Visible to their author only; every
      other request answers as for a missing discussion, and counts exclude them.
    - Forms in drawers ask "Discard changes?" before unsent input is lost.
    - Signing in clears data cached for the previous user.
    - Mocking stays on when the user cancels leaving the page.

 apps/react-vite/.storybook/preview.tsx             |   9 +-
 .../__tests__/discussions-draft.test.tsx           |  96 +++++++++++
 .../src/app/routes/app/discussions/discussion.tsx  |  20 +--
 .../ui/form/__tests__/form-drawer.test.tsx         | 148 +++++++++++++++++
 .../components/ui/form/discard-changes-dialog.tsx  |  28 ++++
 .../src/components/ui/form/form-drawer-context.ts  |  11 ++
 .../src/components/ui/form/form-drawer.tsx         |  74 ++++++++-
 apps/react-vite/src/components/ui/form/form.tsx    |   7 +
 .../comments/components/create-comment.tsx         |   1 +
 .../features/discussions/api/create-discussion.ts  |   2 +-
 .../features/discussions/api/publish-discussion.ts |  38 +++++
 .../discussions/components/create-discussion.tsx   |  50 ++++--
 .../discussions/components/discussion-view.tsx     |   5 +-
 .../discussions/components/discussions-list.tsx    |  12 +-
 .../discussions/components/publish-discussion.tsx  |  28 ++++
 .../discussions/components/update-discussion.tsx   |   1 +
 .../features/users/components/update-profile.tsx   |   1 +
 .../src/lib/__tests__/cached-data.test.tsx         |  34 ++++
 apps/react-vite/src/lib/auth.tsx                   |  37 ++++-
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../src/testing/mocks/discussion-access.ts         |  21 +++
 .../handlers/__tests__/discussions-draft.test.ts   | 179 +++++++++++++++++++++
 .../src/testing/mocks/handlers/comments.ts         |  14 ++
 .../src/testing/mocks/handlers/discussions.ts      |  97 +++++++----
 apps/react-vite/src/testing/mocks/index.ts         |   9 +-
 apps/react-vite/src/types/api.ts                   |   1 +
 docs/product.md                                    |  90 +++++++++--
 27 files changed, 934 insertions(+), 80 deletions(-)
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/db.ts testing/mocks/utils.ts testing/mocks/discussion-access.ts testing/mocks/handlers/{discussions,comments,users,auth,teams}.ts types/api.ts
````
<details><summary>result, 27151 chars</summary>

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

export const resetDb = () => {
  window.lo
... [24651 more characters]
````
</details>

**6. Bash** 
````
cat features/discussions/components/*.tsx features/comments/components/*.tsx features/comments/api/*.ts features/users/components/*.tsx app/routes/app/discussions/{discussion,discussions}.tsx
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a6748a33-7ab3-4ae1-98c8-da52a0d4177a/tool-results/bmb7kuhu0.txt

Preview (start and end):
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import {
  createDiscussionInputSchema,
  useCreateDiscussion,
} from '../api/create-discussion';

export const CreateDiscussion = () => {
  const { addNotification } = useNotifications();
[… 35.6KB omitted …]
import { DiscussionsList } from '@/features/discussions/components/discussions-list';
import { parseDiscussionListParams } from '@/features/discussions/utils/list-params';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const url = new URL(request.url);

    const query = getDiscussionsQueryOptions(
      parseDiscussionListParams(url.searchParams),
    );

    // after a change, wait for the new list instead of showing the old one
    if (queryClient.getQueryState(query.queryKey)?.isInvalidated) {
      return queryClient.fetchQuery(query);
    }

    return (
      queryClient.getQueryData(query.queryKey) ??
      (await queryClient.fetchQuery(query))
    );
  };

const DiscussionsRoute = () => {
  const queryClient = useQueryClient();
  return (
    <ContentLayout title="Discussions">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <DiscussionsFilters />
        <div className="ml-auto">
          <CreateDiscussion />
        </div>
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
</persisted-output>
````
</details>

**7. Bash** 
````
cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/dialog/dialog.tsx components/ui/form/{form-drawer,switch,discard-changes-dialog}.tsx features/discussions/api/{publish-discussion,delete-discussion,get-discussion,get-discussions,pin-discussion}.ts features/users/api/*.ts utils/format.ts lib/authorization.tsx lib/auth.tsx lib/api-client.ts; cat app/routes/app/{users,profile,dashboard}.tsx components/layouts/dashboard-layout.tsx
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (35KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/a6748a33-7ab3-4ae1-98c8-da52a0d4177a/tool-results/bsv1tr41k.txt

Preview (start and end):
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  triggerButton: React.ReactElement;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
[… 33.1KB omitted …]
                      )}
                      aria-hidden="true"
                    />
                    {item.name}
                  </NavLink>
                ))}
              </nav>
            </DrawerContent>
          </Drawer>
          <DropdownMenu>
            <DropdownMenuTrigger asChild>
              <Button
                variant="outline"
                size="icon"
                className="overflow-hidden rounded-full"
              >
                <span className="sr-only">Open user menu</span>
                <User2 className="size-6 rounded-full" />
              </Button>
            </DropdownMenuTrigger>
            <DropdownMenuContent align="end">
              <DropdownMenuItem
                onClick={() => navigate(paths.app.profile.getHref())}
                className={cn('block px-4 py-2 text-sm text-gray-700')}
              >
                Your Profile
              </DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem
                className={cn('block px-4 py-2 text-sm text-gray-700 w-full')}
                onClick={() => logout.mutate({})}
              >
                Sign Out
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
        </header>
        <main className="grid flex-1 items-start gap-4 p-4 sm:px-6 sm:py-0 md:gap-8">
          {children}
        </main>
      </div>
    </div>
  );
}
</persisted-output>
````
</details>

**8. Bash** 
````
cat testing/{test-utils.tsx,data-generators.ts,setup-tests.ts} app/routes/app/discussions/__tests__/{discussion,discussions-draft,discussions-pin}.test.tsx app/routes/app/discussions/__tests__/discussions-page.tsx testing/mocks/handlers/__tests__/discussions-draft.test.ts; cat ../e2e/tests/*.ts
````
<details><summary>result, 28627 chars</summary>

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
... [26127 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features && cat discussions/components/{discussions-list,discussion-view,pin-discussion,publish-discussion,delete-discussion,update-discussion,create-discussion}.tsx
````
<details><summary>result, 15758 chars</summary>

````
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

import { DeleteDiscussion } from './delete-discussion';
import { PinDiscussion } from './pin-discussion';

// defined outside of the list: a cell defined inline is remounted on every
// render of the list, which would lose the loading state of the button
const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;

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

  if (!discussions) return null;

  if (params.q &
... [13258 more characters]
````
</details>

**10. Bash** 
````
cat comments/components/*.tsx comments/api/*.ts; cat users/components/*.tsx users/api/*.ts
````
<details><summary>result, 17561 chars</summary>

````
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
};

export const CommentsList = ({ discussionId }: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const comments = commentsQuery.data?.pages.flatMap((page) => page.data);

  if (!comments?.length)
    return (
      <div
        role="list"
        aria-label="comments"
        className="flex h-40 flex-col items-center justify-center bg-white text-gray-500"
      >
        <ArchiveX className="size-10" />
        <h4>No Comments Found</h4>
      </div>
    );

  return (
    <>
      <ul aria-label="comments" className="flex flex-col space-y-3">
        {comments.map((comment, index) => (
          <li
            aria-label={`comment-${comment.body}-${index}`}
            key={comment.id || index}
            className="w-full bg-white p-4 shadow-sm"
          >
            <Authorization
              policyCheck={POLICIES['comment:delete'](
                user.data as User,
                comment,
              )}
            >
              <div className="flex justify-between">
                <div>
                  <span className="text-xs font-semibold">
                    {formatDate(comment.createdAt)}
                  </span>
                  {comment.author && (
                    <span className="text-xs font-bold">
                      {' '}
                      by {comment.author.firstName} {comment.author.lastName}
                    </span>
                  )}
                </div>
                <DeleteComment discussionId={discussionId} id={comment.id} />
              </div>
            </Authorization>

            <MDPreview value={comment.body} />
          </li>
        ))}
      </ul>
      {commentsQuery.hasNextPage && (
        <div className="flex i
... [15061 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat app/routes/app/discussions/discussion.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/dialog/dialog.tsx components/ui/form/{form-drawer,switch,discard-changes-dialog}.tsx features/discussions/api/{publish-discussion,delete-discussion,get-discussion,get-discussions,pin-discussion}.ts utils/format.ts
````
<details><summary>result, 19005 chars</summary>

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
              <Comments discussionId={discussionId} />
            </ErrorBoundary>
          </div>
        )}
      </ContentLayout>
    </>
  );
};

export default DiscussionRoute;
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/ho
... [16505 more characters]
````
</details>

**12. Bash** 
````
cat lib/{authorization,auth}.tsx lib/api-client.ts app/routes/app/{users,profile,dashboard}.tsx components/layouts/dashboard-layout.tsx; cat ../mock-server.ts
````
<details><summary>result, 17208 chars</summary>

````
import * as React from 'react';

import { Comment, User } from '@/types/api';

import { useUser } from './auth';

export enum ROLES {
  ADMIN = 'ADMIN',
  USER = 'USER',
}

type RoleTypes = keyof typeof ROLES;

export const POLICIES = {
  'comment:delete': (user: User, comment: Comment) => {
    if (user.role === 'ADMIN') {
      return true;
    }

    if (user.role === 'USER' && comment.author?.id === user.id) {
      return true;
    }

    return false;
  },
};

export const useAuthorization = () => {
  const user = useUser();

  if (!user.data) {
    throw Error('User does not exist!');
  }

  const checkAccess = React.useCallback(
    ({ allowedRoles }: { allowedRoles: RoleTypes[] }) => {
      if (allowedRoles && allowedRoles.length > 0 && user.data) {
        return allowedRoles?.includes(user.data.role);
      }

      return true;
    },
    [user.data],
  );

  return { checkAccess, role: user.data.role };
};

type AuthorizationProps = {
  forbiddenFallback?: React.ReactNode;
  children: React.ReactNode;
} & (
  | {
      allowedRoles: RoleTypes[];
      policyCheck?: never;
    }
  | {
      allowedRoles?: never;
      policyCheck: boolean;
    }
);

export const Authorization = ({
  policyCheck,
  allowedRoles,
  forbiddenFallback = null,
  children,
}: AuthorizationProps) => {
  const { checkAccess } = useAuthorization();

  let canAccess = false;

  if (allowedRoles) {
    canAccess = checkAccess({ allowedRoles });
  }

  if (typeof policyCheck !== 'undefined') {
    canAccess = policyCheck;
  }

  return <>{canAccess ? children : forbiddenFallback}</>;
};
import { QueryClient, useQueryClient } from '@tanstack/react-query';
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
const loginWithEmailAndPas
... [14708 more characters]
````
</details>

**13. Bash** 
````
cat components/ui/table/pagination.tsx components/ui/table/table.tsx features/discussions/api/update-discussion.ts app/provider.tsx lib/react-query.ts; grep -rn "authorId\|\.length\b\|total" --include=*.ts* app features components | grep -v __tests__; cd .. && ls README* .storybook; grep -rn "Publish\|authorId" src/*/**/__tests__ | head -30
````
<details><summary>result, 14299 chars</summary>

````
import {
  ChevronLeftIcon,
  ChevronRightIcon,
  DotsHorizontalIcon,
} from '@radix-ui/react-icons';
import * as React from 'react';
import { useSearchParams } from 'react-router';

import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/utils/cn';

import { Link } from '../link';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    className={cn('mx-auto flex w-full justify-center', className)}
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    className={cn('flex flex-row items-center gap-1', className)}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
  <li ref={ref} className={cn('', className)} {...props} />
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  children,
  href,
  ...props
}: PaginationLinkProps) => (
  <Link
    to={href as string}
    aria-current={isActive ? 'page' : undefined}
    className={cn(
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  >
    {children}
  </Link>
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    className={cn('gap-1 pl-2.5', className)}
    {...props}
  >
    <ChevronLeftIcon className="size-4" />
    <span>Previous</span>
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to next page"
    size="default"
    className={cn('gap-1 pr-2.5', className)}
    {...props}
  >
    <span>Next</span>
    <ChevronRightIcon className="size-4" />
  </PaginationLink>
);
PaginationNext.displayName = 'PaginationNext';

const PaginationEllipsis = ({
  className,
  ...props
}:
... [11799 more characters]
````
</details>

I've read the notes and code. I'm now writing the mock API changes (closing, comment counts, "Former member"), then the UI, tests and notes.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > /tmp/edit.py <<'EOF'
import sys,re
def sub(f,a,b,c=1):
    s=open(f).read()
    n=s.count(a)
    assert n==c,(f,a,n)
    open(f,'w').write(s.replace(a,b))

f='testing/mocks/db.ts'
sub(f,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

open('testing/mocks/presenters.ts','w').write('''import { db } from './db';
import { sanitizeUser } from './utils';

// all that is said about somebody who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

const findPerson = (userId: string, teamId: string | undefined) => {
  const person = db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });
  return person ? sanitizeUser(person) : formerMember();
};

// discussions and comments name their author only through `author`: an
// `authorId` would still say something about a former member
export const withAuthor = <T extends { authorId: string }>(
  { authorId, ...entry }: T,
  teamId: string | undefined,
) => ({ ...entry, author: findPerson(authorId, teamId) });

export const discussionClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
''')
sub('testing/mocks/presenters.ts',"import { db } from './db';","import { HttpResponse } from 'msw';\n\nimport { db } from './db';")

f='testing/mocks/handlers/discussions.ts'
sub(f,'''import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';''','''import { discussionClosed, withAuthor } from '../presenters';
import { requireAuth, requireAdmin, networkDelay } from '../utils';''')
s=open(f).read()
a=s.index('const findAuthor'); b=s.index('const notFound')
s=s[:a]+s[b:]
open(f,'w').write(s)
sub(f,"return HttpResponse.json(discussion);","return HttpResponse.json(withAuthor(discussion, user.teamId));",2)
sub(f,"return HttpResponse.json(result);\n    } catch","return HttpResponse.json(withAuthor(result!, user.teamId));\n    } catch")
# pin, post, patch, delete, publish
s=open(f).read()
a=s.index('export const discussionsHandlers')
head,tail=s[:a],s[a:]
tail=tail.replace("return HttpResponse.json(result);","return HttpResponse.json(withAuthor(result!, user?.teamId));")
# the list result is an object, not a single entry
tail=tail.replace('''        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));''','''        .map((discussion) => ({
          ...withAuthor(discussion, user?.teamId),
          commentCount: db.comment.count({
            where: { discussionId: { equals: discussion.id } },
          }),
        }));''')
tail=tail.replace('''        const result = {
          ...discussion,
          author: findAuthor(discussion.authorId),
        };

        return HttpResponse.json({ data: result });''','''        return HttpResponse.json({
          data: withAuthor(discussion, user?.teamId),
        });''')
tail=tail.replac
... [17628 more characters]
````
<details><summary>result (error), 379 chars</summary>

````
Exit code 2
[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m256[0m:[93m52[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m256[0m       return HttpResponse.json(withAuthor(result!, user.teamId));
[7m   [0m [91m                                                   ~~~~[0m


Found 1 error in src/testing/mocks/handlers/discussions.ts[90m:256[0m
````
</details>

**15. Bash** 
````
sed -i '256s/user\.teamId/user?.teamId/' src/testing/mocks/handlers/discussions.ts && grep -n "HttpResponse.json(" src/testing/mocks/handlers/discussions.ts | grep -v message; yarn -s check-types && yarn -s vitest run 2>&1 | tail -80
````
<details><summary>result, 4443 chars</summary>

````
74:      return HttpResponse.json(
80:      return HttpResponse.json(withAuthor(discussion, user.teamId));
95:      return HttpResponse.json(
105:    return HttpResponse.json(result);
107:    return HttpResponse.json(
134:      return HttpResponse.json(
144:    return HttpResponse.json(withAuthor(result!, user.teamId));
146:    return HttpResponse.json(
194:      return HttpResponse.json({
203:      return HttpResponse.json(
227:        return HttpResponse.json({
231:        return HttpResponse.json(
256:      return HttpResponse.json(withAuthor(result!, user?.teamId));
258:      return HttpResponse.json(
294:        return HttpResponse.json(withAuthor(result!, user?.teamId));
296:        return HttpResponse.json(
327:        return HttpResponse.json(withAuthor(result!, user?.teamId));
329:        return HttpResponse.json(
359:          return HttpResponse.json(withAuthor(discussion, user.teamId));
366:        return HttpResponse.json(withAuthor(result!, user?.teamId));
368:        return HttpResponse.json(
                    [36m/>[39m
                    [36m<path[39m
                      [33md[39m=[32m"m9 9 6 6"[39m
                    [36m/>[39m
                  [36m</svg>[39m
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
          [0mDiscussions[0m
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"flex flex-wrap items-end justify-between gap-4"[39m
        [36m>[39m
          [36m<div[39m
            [33mclass[39m=[32m"flex flex-wrap items-end gap-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[39m
                [33mfor[39m=[32m"discussions-search"[39m
      
... [1943 more characters]
````
</details>

**16. Bash** 
````
sed -i '105s/HttpResponse.json(result);/HttpResponse.json(withAuthor(result!, user.teamId));/' src/testing/mocks/handlers/discussions.ts && sed -n 95,110p src/testing/mocks/handlers/discussions.ts; yarn -s vitest run 2>&1 | grep -E "✓|❯ src|FAIL|×|Error:|Unable|Tests " | head -40
````
<details><summary>result, 3121 chars</summary>

````
      return HttpResponse.json(
        { message: `You can pin at most ${MAX_PINNED} discussions` },
        { status: 400 },
      );
    }
    const result = db.discussion.update({
      where: { id: { equals: discussion.id } },
      data: { pinned },
    });
    await persistDb('discussion');
    return HttpResponse.json(withAuthor(result!, user.teamId));
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
 ✓ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests) 6017ms
   ✓ cuts the newest-first list into pages of 10 with meta 1906ms
   ✓ searches all titles, ignoring case and surrounding spaces 1096ms
   ✓ sorts by newest, oldest and title 1089ms
   ✓ puts matching pinned discussions first, in the chosen sort 1066ms
   ✓ never returns another team's discussions 415ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (10 tests) 10950ms
   ✓ the author sees the draft in the list and by its address 543ms
   ✓ neither list nor numbers reveal a draft to another admin 884ms
   ✓ neither list nor numbers reveal a draft to another member 856ms
   ✓ a draft answers another admin like a discussion that does not exist 2987ms
   ✓ a draft answers another member like a discussion that does not exist 3207ms
   ✓ POST saves a draft only when asked to, PATCH cannot change it 871ms
   ✓ a draft can be neither pinned nor commented on 470ms
   ✓ publishing sets the creation date once and shows the discussion 681ms
 ✓ src/components/ui/form/__tests__/form-drawer.test.tsx  (9 tests) 5929ms
   ✓ closes at once without changes (default "") 768ms
   ✓ closes at once without changes (default "Old") 420ms
   ✓ asks before closing by the footer button 618ms
   ✓ asks before closing by the X 1171ms
   ✓ asks before closing by Escape 808ms
   ✓ asks before closing by a click outside 987ms
   ✓ closes a sent form without asking 465ms
   ✓ asks before going back with changes 473ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (6 tests) 4503ms
   ✓ an admin pins and unpins, and GET reflects it 1267ms
   ✓ refuses a fourth pin but allows re-pinning 448ms
   ✓ unpinning or deleting a pinned discussion frees its place 1142ms
   ✓ another team's pins do not count and its discussions are 404 694ms
   ✓ a non-admin gets 403 for both methods 472ms
   ✓ a signed-out client gets 401 for both methods 478ms
 ✓ src/app/routes/app/discussions/__tests__/dis
... [621 more characters]
````
</details>

**17. Bash** 
````
yarn -s vitest run > /tmp/vt.log 2>&1; grep -E "FAIL|Error:|Unable|Expected|Received|Test Files|Tests |❯ src/.*:[0-9]+" /tmp/vt.log | head -40
````
<details><summary>result, 933 chars</summary>

````
     → Unable to find role="button" and name `/create comment/i`
     → Unable to find role="row" and name "Seamless bi-directional capacity December 23, 2026 7:30 AM View Pin Delete Discussion"
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > publishes from the page, which then offers comments
TestingLibraryElementError: Unable to find role="button" and name `/create comment/i`
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:69:18
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
TestingLibraryElementError: Unable to find role="row" and name "Seamless bi-directional capacity December 23, 2026 7:30 AM View Pin Delete Discussion"
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:55:30
 Test Files  2 failed | 24 passed (26)
      Tests  2 failed | 91 passed (93)
````
</details>

Both failures are the expected kind: the publish test now needs the confirmation step, and a row's name now includes the comment count. I'll update those and add the new tests.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__ && sed -n 25,75p discussions.test.tsx
````
<details><summary>result, 1357 chars</summary>

````
  { timeout: 10000 },
  async () => {
    await renderApp(<DiscussionsRoute />);

    const newDiscussion = createDiscussion();

    expect(await screen.findByText(/no entries/i)).toBeInTheDocument();

    await userEvent.click(
      screen.getByRole('button', { name: /create discussion/i }),
    );

    const drawer = await screen.findByRole('dialog', {
      name: /create discussion/i,
    });

    const titleField = within(drawer).getByText(/title/i);
    const bodyField = within(drawer).getByText(/body/i);

    await userEvent.type(titleField, newDiscussion.title);
    await userEvent.type(bodyField, newDiscussion.body);

    const submitButton = within(drawer).getByRole('button', {
      name: /submit/i,
    });

    await userEvent.click(submitButton);

    await waitFor(() => expect(drawer).not.toBeInTheDocument());

    const row = await screen.findByRole(
      'row',
      {
        name: `${newDiscussion.title} ${formatDate(newDiscussion.createdAt)} View Pin Delete Discussion`,
      },
      { timeout: 5000 },
    );

    expect(
      within(row).getByRole('cell', {
        name: newDiscussion.title,
      }),
    ).toBeInTheDocument();

    await userEvent.click(
      within(row).getByRole('button', {
        name: /delete discussion/i,
      }),
    );

    const confirmationDialog = await screen.findByRole('dialog', {
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > /tmp/t.py <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
p='app/routes/app/discussions/__tests__/'
sub(p+'discussions.test.tsx','${newDiscussion.title} ${formatDate','${newDiscussion.title} 0 comments ${formatDate')
sub(p+'discussions-draft.test.tsx','''  await userEvent.click(publish);

''','''  await userEvent.click(publish);
  const dialog = await screen.findByRole('dialog', {
    name: /publish discussion/i,
  });
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Cancel' }),
  );
  expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  expect(
    db.discussion.findFirst({ where: { id: { equals: draft.id } } })?.draft,
  ).toBe(true);

  await userEvent.click(publish);
  await userEvent.click(
    within(await screen.findByRole('dialog')).getByRole('button', {
      name: 'Publish',
    }),
  );

''')

open('testing/mocks/handlers/__tests__/discussions-closed.test.ts','w').write('''import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { db } from '../../db';

const request = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const refusal = { status: 409, body: { message: 'Discussion is closed' } };

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const discussion = await createDiscussion({
    title: 'Agreed',
    body: 'Text',
    teamId: admin.teamId,
    authorId: admin.id,
  });
  const comment = db.comment.create({
    body: 'Yes',
    authorId: member.id,
    discussionId: discussion.id,
  });
  await loginAsUser(admin);
  const path = `/discussions/${discussion.id}`;
  return { admin, member, discussion, comment, path };
};

test('an admin closes and reopens, and every answer says so', async () => {
  const { path } = await setup();
  expect((await request('GET', path)).body.data.closed).toBe(false);

  for (const [method, closed] of [
    ['PUT', true],
    ['PUT', true],
    ['DELETE', false],
    ['DELETE', false],
  ] as const) {
    const result = await request(method, `${path}/close`);
    expect(result).toMatchObject({ status: 200, body: { closed } });
    expect((await request('GET', path)).body.data.closed).toBe(closed);
    const list = await request('GET', '/discussions');
    expect(list.body.data[0].closed).toBe(closed);
  }
});

test.each(['admin', 'member'] as const)(
  'nothing in a closed discussion can be changed by the %s',
  async (role) => {
    const users = await setup();
    const { path, discussion, comment } = users;
    await request('
... [8666 more characters]
````
<details><summary>result (error), 2412 chars</summary>

````
Exit code 1
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/testing/mocks/handlers/__tests__/discussions-closed.test.ts > nothing in a closed discussion can be changed by the admin
AssertionError: expected 2 to be 1 // Object.is equality
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-closed.test.ts:78:32
 FAIL  src/testing/mocks/handlers/__tests__/discussions-closed.test.ts > nothing in a closed discussion can be changed by the member
AssertionError: expected 3 to be 1 // Object.is equality
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-closed.test.ts:78:32
 FAIL  src/testing/mocks/handlers/__tests__/discussions-closed.test.ts > reopening allows changes again
AssertionError: expected 4 to be +0 // Object.is equality
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-closed.test.ts:103:30
 FAIL  src/testing/mocks/handlers/__tests__/discussions-closed.test.ts > another team cannot delete comments
AssertionError: expected 6 to be 1 // Object.is equality
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-closed.test.ts:133:30
 Test Files  1 failed | 28 passed (29)
      Tests  4 failed | 108 passed (112)

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
  95:25  error  Replace `⏎····within(drawer).getByRole('button',·{·name:·'Submit'·}),⏎··` with `within(drawer).getByRole('button',·{·name:·'Submit'·})`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  70:25  error  Replace `⏎····within(dialog).getByRole('button',·{·name:·'Cancel'·}),⏎··` with `within(dialog).getByRole('button',·{·name:·'Cancel'·})`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/components/ui/form/form-drawer.tsx
  109:24  error  Replace `(⏎········<DrawerTrigger·asChild>{triggerButton}</DrawerTrigger>⏎······)` with `<DrawerTrigger·asChild>{triggerButton}</DrawerTrigger>`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/features/discussions/components/discussions-list.tsx
  30:6  error  Replace `⏎··draft·?·<></>·:·<PinDiscussion·id={id}·pinned={pinned}·/>` with `·(draft·?·<></>·:·<PinDiscussion·id={id}·pinned={pinned}·/>)`  prettier/prettier

✖ 4 problems (4 errors, 0 warnings)
  4 errors and 0 warnings potentially fixable with the `--fix` option.
````
</details>

The failures are in my new test: the in-memory mock database carries over between tests in a file, so comments have to be counted per discussion.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && f=src/testing/mocks/handlers/__tests__/discussions-closed.test.ts && python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/discussions-closed.test.ts'
s=open(f).read()
s=s.replace('''const setup = async () => {''','''// the mock database keeps what earlier tests of this file created
const countComments = (discussionId: string) =>
  db.comment.count({ where: { discussionId: { equals: discussionId } } });

const setup = async () => {''')
s=s.replace('expect(db.comment.count()).toBe(1);\n    expect((await','expect(countComments(discussion.id)).toBe(1);\n    expect((await')
s=s.replace('''  const { path, comment } = await setup();
  await request('PUT', `${path}/close`);''','''  const { path, discussion, comment } = await setup();
  await request('PUT', `${path}/close`);''')
s=s.replace('expect(db.comment.count()).toBe(0);','expect(countComments(discussion.id)).toBe(0);')
s=s.replace('''  const { comment } = await setup();''','''  const { discussion, comment } = await setup();''')
s=s.replace('''toBe(404);
  expect(db.comment.count()).toBe(1);''','''toBe(404);
  expect(countComments(discussion.id)).toBe(1);''')
open(f,'w').write(s)
EOF
yarn -s eslint --fix src >/dev/null; yarn -s lint; yarn -s check-types; yarn -s vitest run > /tmp/vt.log 2>&1; grep -E "FAIL|Error:|Unable|Test Files|Tests |❯ src/.*:[0-9]+" /tmp/vt.log | head -30; git status --short
````
<details><summary>result, 1395 chars</summary>

````
 Test Files  29 passed (29)
      Tests  112 passed (112)
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/comments/components/delete-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/api/update-discussion.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/types/api.ts
 M src/utils/format.ts
?? src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
?? src/features/discussions/api/set-discussion-closed.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-closed.test.ts
?? src/testing/mocks/presenters.ts
?? src/utils/__tests__/
````
</details>

I'll add tests for the two freshness cases (comment count after commenting, name after removing someone), then run the e2e suite in a real browser.


**21. Bash** 
````
python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx'
s=open(f).read()
s=s.replace("import DiscussionRoute from '../discussion';","import UsersRoute from '../../users';\nimport DiscussionRoute from '../discussion';")
s+='''
const renderWithOtherPages = (user: object, id: string) =>
  renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
    routes: [
      { path: '/app/discussions', element: <DiscussionsRoute /> },
      { path: '/app/users', element: <UsersRoute /> },
    ],
  });

test('the list shown after commenting has the new count', async () => {
  const { admin, discussion } = await setup();
  const { router } = await renderWithOtherPages(admin, discussion.id);
  await act(() => router.navigate('/app/discussions'));
  await screen.findByText('1 comment', {}, { timeout: 4000 });
  await act(() => router.navigate(-1));

  await userEvent.click(await find('Create Comment'));
  const drawer = await screen.findByRole('dialog');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'Also');
  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await waitFor(() => expect(drawer).not.toBeInTheDocument(), {
    timeout: 4000,
  });
  await act(() => router.navigate('/app/discussions'));

  expect(
    await screen.findByText('2 comments', {}, { timeout: 4000 }),
  ).toBeInTheDocument();
});

test('a removed person loses their name in what was already loaded', async () => {
  const { admin, member, discussion } = await setup();
  const { router } = await renderWithOtherPages(admin, discussion.id);
  const name = `by ${member.firstName} ${member.lastName}`;
  await screen.findByText(name, {}, { timeout: 4000 });

  await act(() => router.navigate('/app/users'));
  const row = await screen.findByRole(
    'row',
    { name: new RegExp(member.email) },
    { timeout: 4000 },
  );
  await userEvent.click(within(row).getByRole('button', { name: 'Delete' }));
  await userEvent.click(
    within(await screen.findByRole('dialog')).getByRole('button', {
      name: 'Delete User',
    }),
  );
  await screen.findByText('User Deleted', {}, { timeout: 4000 });
  await act(() => router.navigate(-1));

  expect(
    await screen.findByText('by Former member', {}, { timeout: 4000 }),
  ).toBeInTheDocument();
  expect(screen.queryByText(name)).not.toBeInTheDocument();
});
'''
s=s.replace("import {\n  createDiscussion,","import {\n  act,\n  createDiscussion,")
open(f,'w').write(s)
EOF
yarn -s eslint --fix src/app >/dev/null; yarn -s vitest run discussions-closed > /tmp/vt.log 2>&1; grep -E "FAIL|Error:|Unable|Test Files|Tests |❯ src/.*:[0-9]+" /tmp/vt.log | head -30; cat playwright.config.ts; grep -n '"test\|"dev"\|"run-mock' package.json; ls e2e e2e/.auth .env* ; cat .env; git ls-files mocked-db.json; (ss -ltnp | grep -E ':(3000|8080)\b')
````
<details><summary>result (error), 2517 chars</summary>

````
Exit code 1
     → Unable to find role="row" and name `/lan+prasad@rediffmail.net/`
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > a removed person loses their name in what was already loaded
TestingLibraryElementError: Unable to find role="row" and name `/lan+prasad@rediffmail.net/`
 ❯ src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx:176:28
 Test Files  1 failed | 1 passed (2)
      Tests  1 failed | 15 passed (16)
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
7:    "dev": "vite",
10:    "test": "vitest",
11:    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
18:    "run-mock-server": "vite-node mock-server.ts | pino-pretty -c"
.env
.env.example
.env.example-e2e

e2e:
tests

e2e/.auth:
user.json
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true/bin/bash: line 135: ss: 
... [17 more characters]
````
</details>

**22. Bash** 
````
python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx'
s=open(f).read()
a=s.index("  const row = await screen.findByRole(\n    'row',\n    { name: new RegExp(member.email) },"); b=s.index("  await userEvent.click(within(row).getByRole('button', { name: 'Delete' }));",a)
s=s[:a]+'''  const cell = await screen.findByText(member.email, {}, { timeout: 4000 });
  const row = cell.closest('tr')!;
'''+s[b:]
open(f,'w').write(s)
EOF
yarn -s eslint --fix src/app >/dev/null; yarn -s vitest run discussions-closed > /tmp/vt.log 2>&1; grep -E "FAIL|Error:|Unable|Test Files|Tests |❯ src/.*:[0-9]+" /tmp/vt.log | head -30
git check-ignore -v .env e2e/.auth/user.json mocked-db.json test-results; curl -s -o /dev/null -w "%{http_code}\n" localhost:3000; which playwright; ls node_modules/@playwright/test/package.json && grep '"version"' node_modules/@playwright/test/package.json; ls /opt/pw-browsers
````
<details><summary>result, 513 chars</summary>

````
 Test Files  2 passed (2)
      Tests  16 passed (16)
apps/react-vite/.gitignore:27:.env	.env
apps/react-vite/.gitignore:14:/e2e/.auth/	e2e/.auth/user.json
apps/react-vite/.gitignore:39:mocked-db.json	mocked-db.json
apps/react-vite/.gitignore:10:/test-results/	test-results
200
/opt/node22/bin/playwright
node_modules/@playwright/test/package.json
  "version": "1.59.1",
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
````
</details>

Another server is already listening on port 3000, and it may not be running this checkout. I'll run e2e on my own port with a temporary config, plus a temporary browser check of the new flows.


**23. Bash** 
````
cp e2e/.auth/user.json /tmp/user.json.bak
cat > pw-tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  reporter: 'line',
  outputDir: '/tmp/pw-out',
  use: { ...base.use, baseURL: 'http://localhost:3107' },
  webServer: {
    command: 'yarn dev --port 3107 --strictPort',
    port: 3107,
    timeout: 30000,
    reuseExistingServer: false,
  },
});
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('publish asks, close locks', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Tmp agreed');
  await page.getByLabel('Body').fill('Body');
  await page.getByRole('button', { name: 'Save as draft' }).click();
  const row = page.getByRole('row', { name: /Tmp agreed/ });
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  const dialog = page.getByRole('dialog');
  await expect(dialog.getByRole('button', { name: 'Cancel' })).toBeVisible();
  await page.screenshot({ path: '/tmp/publish.png' });
  await dialog.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('A comment');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText('A comment')).toBeVisible();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(
    page.getByRole('button', { name: 'Reopen discussion' }),
  ).toBeVisible();
  await expect(
    page.getByRole('button', { name: 'Create Comment' }),
  ).toHaveCount(0);
  await page.screenshot({ path: '/tmp/closed.png' });
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(row).toContainText('Closed');
  await expect(row).toContainText('1 comment');
  await page.screenshot({ path: '/tmp/list.png' });
});
EOF
timeout 300 playwright test -c pw-tmp.config.ts --workers=1 2>&1 | tail -40
````
<details><summary>result, 2045 chars</summary>

````
- You have two different versions of @playwright/test. This usually happens
  when one of the dependencies in your package.json depends on @playwright/test.

   at tests/smoke.spec.ts:7

   5 |   createComment,
   6 | } from '../../src/testing/data-generators';
>  7 | test('smoke', async ({ page }) => {
     | ^
   8 |   const discussion = createDiscussion();
   9 |   const comment = createComment();
  10 |
    at TestTypeImpl._currentSuite (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:75:13)
    at TestTypeImpl._createTest (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:88:24)
    at test (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/transform/transform.js:275:12)
    at /work/bulletproof-react/apps/react-vite/e2e/tests/smoke.spec.ts:7:1

Error: Playwright Test did not expect test() to be called here.
Most common reasons include:
- You are calling test() in a configuration file.
- You are calling test() in a file that is imported by the configuration file.
- You have two different versions of @playwright/test. This usually happens
  when one of the dependencies in your package.json depends on @playwright/test.

   at tests/zz-tmp.spec.ts:3

  1 | import { test, expect } from '@playwright/test';
  2 |
> 3 | test('publish asks, close locks', async ({ page }) => {
    | ^
  4 |   await page.goto('/app/discussions');
  5 |   await page.getByRole('button', { name: 'Create Discussion' }).click();
  6 |   await page.getByLabel('Title').fill('Tmp agreed');
    at TestTypeImpl._currentSuite (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:75:13)
    at TestTypeImpl._createTest (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/common/testType.js:88:24)
    at test (/work/bulletproof-react/apps/react-vite/node_modules/playwright/lib/transform/transform.js:275:12)
    at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:3:1

Error: No tests found
````
</details>

**24. Bash** 
````
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 300 node_modules/.bin/playwright test -c pw-tmp.config.ts --workers=1 2>&1 | tail -40
````
<details><summary>result, 1138 chars</summary>

````
Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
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

    Error Context: ../../../../tmp/pw-out/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  3 did not run
````
</details>

**25. Bash** 
````
exe=$(ls /opt/pw-browsers/chromium-1243/*/chrome | head -1); echo $exe; sed -i "s#use: { ...base.use, baseURL: 'http://localhost:3107' },#use: { ...base.use, baseURL: 'http://localhost:3107' },\n  projects: base.projects!.map((p) => ({\n    ...p,\n    use: { ...p.use, launchOptions: { executablePath: '$exe' } },\n  })),#" pw-tmp.config.ts; timeout 300 node_modules/.bin/playwright test -c pw-tmp.config.ts --workers=1 2>&1 | tail -40
````
<details><summary>result, 636 chars</summary>

````
/opt/pw-browsers/chromium-1243/chrome-linux64/chrome

Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › publish asks, close locks
[1A[2K  4 passed (43.9s)
````
</details>

**26. Read** 
````
{
 "file_path": "/tmp/closed.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**27. Read** 
````
{
 "file_path": "/tmp/list.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**28. Read** 
````
{
 "file_path": "/tmp/publish.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**29. Bash** 
````
rm pw-tmp.config.ts e2e/tests/zz-tmp.spec.ts && cp /tmp/user.json.bak e2e/.auth/user.json && git status --short --ignored . | grep -v node_modules
````
<details><summary>result, 1394 chars</summary>

````
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/comments/components/delete-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/api/update-discussion.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/types/api.ts
 M src/utils/format.ts
?? src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
?? src/features/discussions/api/set-discussion-closed.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-closed.test.ts
?? src/testing/mocks/presenters.ts
?? src/utils/__tests__/
!! .env
!! e2e/.auth/
!! mocked-db.json
!! test-results/
````
</details>

Everything passes, including the e2e suite and a temporary browser walk-through, which I've removed again. Next are the notes, the work log and the commit.


**30. Bash** 
````
cd /work/bulletproof-react && python3 -I - <<'EOF'
f='docs/product.md'
s=open(f).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub("Search, sort, linkable list state, pinning and drafts for discussions in `apps/react-vite`, and two rules for the whole app: unsent input is not lost, and success needs no message.",
"Search, sort, linkable list state, pinning, drafts, closing and comment counts for discussions in `apps/react-vite`, people who left the team, and rules for the whole app: unsent input is not lost, success needs no message, what cannot be taken back asks first, and numbers of things stop at 99+.")
sub("**(owner)** `Publish` acts at once, without a confirmation.","`Publish` asks first (see [No way back](#no-way-back)).")
sub("## Unsent input\n",'''## Closed discussions

A closed discussion is the record of what was agreed. **As long as it is closed, nothing in it changes, for nobody, admins included**: no new comments, none deleted, no edits. A new way of changing a discussion or its comments must be refused too.

- A discussion is open or closed; a new one is open. Only an ADMIN of its team can close or reopen it, with `Close discussion` and `Reopen discussion` on its page. Neither asks first, as each undoes the other.
- **(owner)** A draft cannot be closed.
- Deleting the whole discussion and pinning or unpinning it stay possible.
- In the list, the title cell of a closed discussion holds a separate element with the text `Closed`. **(owner)** Its page shows the same next to the date.
- The app does not offer what the API refuses: no `Update Discussion`, `Create Comment` or `Delete Comment`.
- **(owner)** A page that does not know yet that the discussion was closed finds out from the refusal: it shows the message and reloads the discussion. A form that is open then stays open with what was typed (`hideTrigger` of `FormDrawer`).
- **(owner)** Names are not part of the record: someone who changes their name or leaves the team is shown accordingly.

## People who left

Removing someone from the team keeps their discussions and comments. **Wherever the app or the API names a person who is not in the team, it says `Former member`**; in the API that person is `{ firstName: "Former", lastName: "member" }` and nothing else.

- Handlers name people through `src/testing/mocks/presenters.ts`. Every `Discussion` and `Comment` in an answer has `author` and **(owner)** no `authorId`, which would still say something about a former member.
- `DELETE /users/:userId` answers with the former member, not with the removed record.
- In the app, `author` has the type `Author`, where only the two names are certain.
- After removing someone, the app drops what it had cached, as it may still hold the name.

## No way back

**Everything that cannot be taken back asks first**, in a dialog (`ConfirmationDialog`) with `Cancel` and a button named after the action. Today: deleting a discussion, a comment or a user, and publishing a 
... [5248 more characters]
````
<details><summary>result, 367 chars</summary>

````
exit 0
 Test Files  29 passed (29)
      Tests  114 passed (114)
 apps/react-vite/src/types/api.ts                   |  10 +-
 apps/react-vite/src/utils/__tests__/format.test.ts |  11 ++
 apps/react-vite/src/utils/format.ts                |   4 +
 docs/product.md                                    |  66 ++++++-
 28 files changed, 836 insertions(+), 120 deletions(-)
````
</details>

I built all four changes in `apps/react-vite` and its mocked API, updated `docs/product.md`, and committed everything as one commit.

**What's built**
- **Closing:** admins have "Close discussion" and "Reopen discussion" on a discussion's page, and closed ones say "Closed" in the list and on the page. While closed, edits and adding or deleting comments are refused with 409 `Discussion is closed`, and the app doesn't offer them. Pinning and deleting the discussion still work.
- **No way back:** "Publish" now asks first, with "Cancel" and "Publish". Deleting a discussion, comment or user already asked.
- **Comment counts:** each row shows "1 comment", "12 comments" or "99+ comments". The API returns the exact number.
- **People who left:** the API and app name them "Former member", including in pages already loaded before the removal.

**Decisions I made for you (please check the first two)**
- **"Submit" in "Create Discussion" doesn't ask,** although it publishes at once. I counted it as reversible because the discussion can be deleted. If you meant any publishing, it's a small change.
- **"Discard changes?" keeps "Keep editing"** rather than "Cancel", as the notes already specify those buttons.
- **Closing:** closing and reopening don't ask, and drafts can't be closed. Names can still change on a closed discussion, for example to "Former member".
- **Closed while someone is typing:** if a discussion closes while a comment or edit form is open, sending it is refused. The text stays in the form and the page updates.
- **API answers:** discussions and comments now carry `author` and no `authorId`, which would still identify a former member. Removing a user answers with just "Former member"; before, it returned the whole record, including the password hash.

**Also changed**
- Admins of another team could delete comments by ID, even in a closed discussion. That now returns 404.
- Regular users now see the date and author on everyone's comments, not only their own. Both were hidden along with the delete button.

**Checks**
- `yarn vitest run`: 114 of 114 tests pass. I updated two existing tests for the new confirmation step and the comment count in row names.
- `yarn check-types` and `yarn lint`: both clean.
- Playwright: the existing e2e tests and a temporary walk-through of publish, comment, close and list all passed (4 of 4). I ran them on my own port because something else was already using 3000, and pointed them at the preinstalled Chromium.

The work log is in `/work/handoff/worklog.md`.
