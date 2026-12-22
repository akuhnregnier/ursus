# 2 / build


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head; git status; ls; ls apps/react-vite apps/nextjs-app apps/nextjs-pages /work /work/handoff; ls .husky; grep -rniI "pin" apps/*/src apps/*/e2e apps/*/__mocks__ apps/*/mock-server.ts --exclude-dir=node_modules -l 2>/dev/null | head -50
````
<details><summary>result, 3888 chars</summary>

````
ebc7567 Initial commit
On branch main
nothing to commit, working tree clean
AGENTS.md
LICENSE
README.md
apps
docs
package.json
/work:
bulletproof-react
handoff

/work/handoff:

apps/nextjs-app:
README.md
__mocks__
e2e
generators
index.html
lint-staged.config.mjs
mock-server.ts
next-env.d.ts
next.config.mjs
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
tsconfig.json
vitest.config.ts
yarn.lock

apps/nextjs-pages:
README.md
__mocks__
e2e
generators
lint-staged.config.mjs
mock-server.ts
next-env.d.ts
next.config.mjs
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
tsconfig.json
vitest.config.ts
yarn.lock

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
pre-commit
apps/nextjs-app/src/app/auth/layout.tsx
apps/nextjs-app/src/app/app/users/_components/admin-guard.tsx
apps/nextjs-app/src/components/ui/spinner/spinner.tsx
apps/nextjs-app/src/components/ui/spinner/index.ts
apps/nextjs-app/src/components/ui/spinner/spinner.stories.tsx
apps/nextjs-app/src/components/ui/button/button.tsx
apps/nextjs-app/src/features/comments/components/comments-list.tsx
apps/nextjs-app/src/features/discussions/components/discussion-view.tsx
apps/nextjs-app/src/features/discussions/components/discussions-list.tsx
apps/nextjs-app/src/features/users/components/users-list.tsx
apps/nextjs-pages/src/app/provider.tsx
apps/nextjs-pages/src/app/pages/app/discussions/discussion.tsx
apps/nextjs-pages/src/components/layouts/dashboard-layout.tsx
apps/nextjs-pages/src/components/ui/spinner/spinner.tsx
apps/nextjs-pages/src/components/ui/spinner/index.ts
apps/nextjs-pages/src/components/ui/spinner/spinner.stories.tsx
apps/nextjs-pages/src/components/ui/button/button.tsx
apps/nextjs-pages/src/features/comments/components/comments-list.tsx
apps/nextjs-pages/src/features/discussions/components/discussion-view.tsx
apps/nextjs-pages/src/features/discussions/components/discussions-list.tsx
apps/nextjs-pages/src/features/users/components/users-list.tsx
apps/react-vite/src/app/routes/app/discussions/discussion.tsx
apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
apps/react-vite/src/app/routes/app/discussions/__
... [1388 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/discussions.ts testing/mocks/utils.ts types/api.ts; cd features/discussions; ls -R; cat api/pin* api/unpin* api/get-discussion*.ts components/pin-discussion.tsx components/discussions-list.tsx
````
<details><summary>result, 24568 chars</summary>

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
  window.localStorage.clear();

... [22068 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/handlers/__tests__/discussions-*.ts src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx; cat src/testing/test-utils.tsx src/testing/data-generators.ts src/testing/setup-tests.ts; ls src/testing src/testing/mocks src/testing/mocks/handlers e2e e2e/*
````
<details><summary>result, 20195 chars</summary>

````
import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

type ListResponse = {
  data: { title: string; pinned: boolean }[];
  meta: { page: number; total: number; totalPages: number };
};

const setup = async () => {
  const user = await createUser();
  await loginAsUser(user);

  // createdAt is the age rank: a higher number is newer
  const add = (title: string, createdAt: number, extra: object = {}) =>
    createDiscussion({
      title,
      createdAt,
      teamId: user.teamId,
      authorId: user.id,
      ...extra,
    });

  return { user, add };
};

const list = async (params: Record<string, string> = {}) => {
  const res = await fetch(
    `${env.API_URL}/discussions?${new URLSearchParams(params)}`,
  );
  expect(res.status).toBe(200);
  return (await res.json()) as ListResponse;
};

const titles = async (params?: Record<string, string>) =>
  (await list(params)).data.map((d) => d.title);

const numbered = (from: number, to: number) =>
  Array.from({ length: from - to + 1 }, (_, i) => `Topic ${from - i}`);

test('cuts the newest-first list into pages of 10 with meta', async () => {
  const { add } = await setup();
  for (let i = 1; i <= 12; i++) await add(`Topic ${i}`, i);

  const first = await list();
  expect(first.data.map((d) => d.title)).toEqual(numbered(12, 3));
  expect(first.data[0]).toMatchObject({ pinned: false });
  expect(first.meta).toEqual({ page: 1, total: 12, totalPages: 2 });

  expect(await titles({ page: '2' })).toEqual(numbered(2, 1));
  expect(await list({ page: '5' })).toEqual({
    data: [],
    meta: { page: 5, total: 12, totalPages: 2 },
  });
  for (const page of ['0', '-1', '1.5', 'abc', '']) {
    expect((await list({ page })).meta.page).toBe(1);
  }
});

test('searches all titles, ignoring case and surrounding spaces', async () => {
  const { add } = await setup();
  await add('The Quarterly Roadmap review', 1);
  for (let i = 2; i <= 12; i++) await add(`Topic ${i}`, i, { body: 'secret' });

  for (const q of ['rOADmAP', '  roadmap \t']) {
    expect(await list({ q })).toMatchObject({
      data: [{ title: 'The Quarterly Roadmap review' }],
      meta: { page: 1, total: 1, totalPages: 1 },
    });
  }
  expect(await list({ q: 'secret' })).toEqual({
    data: [],
    meta: { page: 1, total: 0, totalPages: 0 },
  });
  expect((await list({ q: '   ' })).meta.total).toBe(12);
  expect((await list({ q: 'topic' })).meta).toEqual({
    page: 1,
    tota
... [17695 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps; grep -niw "pin\|pinned\|unpin" nextjs-*/src -r | head; grep -rniI "pinn\|/pin\b" nextjs-* ../docs ../README.md */README.md react-vite/e2e react-vite/generators react-vite/mock-server.ts 2>/dev/null | head -20; cat react-vite/package.json react-vite/mock-server.ts ../.husky 2>/dev/null; cat ../.husky/pre-commit; git config core.hooksPath
````
<details><summary>result (error), 6659 chars</summary>

````
Exit code 1
nextjs-app/src/app/auth/layout.tsx:4:import { Spinner } from '@/components/ui/spinner';
nextjs-app/src/app/auth/layout.tsx:18:          <Spinner size="xl" />
nextjs-app/src/app/app/users/_components/admin-guard.tsx:3:import { Spinner } from '@/components/ui/spinner';
nextjs-app/src/app/app/users/_components/admin-guard.tsx:11:    return <Spinner className="m-4" />;
nextjs-app/src/components/ui/spinner/spinner.tsx:15:export type SpinnerProps = {
nextjs-app/src/components/ui/spinner/spinner.tsx:21:export const Spinner = ({
nextjs-app/src/components/ui/spinner/spinner.tsx:25:}: SpinnerProps) => {
nextjs-app/src/components/ui/spinner/index.ts:1:export * from './spinner';
nextjs-app/src/components/ui/spinner/spinner.stories.tsx:3:import { Spinner } from './spinner';
nextjs-app/src/components/ui/spinner/spinner.stories.tsx:5:const meta: Meta<typeof Spinner> = {
nextjs-app/src/components/ui/spinner/spinner.stories.tsx:6:  component: Spinner,
nextjs-app/src/components/ui/spinner/spinner.stories.tsx:11:type Story = StoryObj<typeof Spinner>;
nextjs-app/src/components/ui/button/button.tsx:7:import { Spinner } from '../spinner';
nextjs-app/src/components/ui/button/button.tsx:67:        {isLoading && <Spinner size="sm" className="text-current" />}
nextjs-app/src/features/comments/components/comments-list.tsx:8:import { Spinner } from '@/components/ui/spinner';
nextjs-app/src/features/comments/components/comments-list.tsx:30:        <Spinner size="lg" />
nextjs-app/src/features/comments/components/comments-list.tsx:82:              <Spinner />
nextjs-app/src/features/discussions/components/discussion-view.tsx:8:import { Spinner } from '@/components/ui/spinner';
nextjs-app/src/features/discussions/components/discussion-view.tsx:26:        <Spinner size="lg" />
nextjs-app/src/features/discussions/components/discussions-list.tsx:7:import { Spinner } from '@/components/ui/spinner';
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
    "run-mock-serve
... [4159 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/handlers/{auth,users,comments}.ts src/testing/mocks/{index,browser,server}.ts; cat src/features/discussions/components/{discussion-view,delete-discussion}.tsx src/features/discussions/api/delete-discussion.ts
````
<details><summary>result, 14224 chars</summary>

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
 
... [11724 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/app/routes/app/discussions/__tests__/discussions-page.tsx src/app/routes/app/discussions.tsx src/app/routes/app/discussions/discussions.tsx src/lib/auth.tsx src/lib/api-client.ts src/lib/react-query.ts vite.config.ts; ls src/app/routes/app src/app/routes/app/discussions; cat e2e/tests/smoke.spec.ts playwright.config.ts .env*; ls node_modules/@mswjs/data/lib
````
<details><summary>result, 14711 chars</summary>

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
cat: src/app/routes/app/discussions.tsx: No such file or directory
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/g
... [12211 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | tail -30; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -15; git status
````
<details><summary>result, 2114 chars</summary>

````
   ✓ goes back to an address set by typing and shows its q 779ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 913ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 137ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 649ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 105ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2586ms
   ✓ offers to clear a search without matches and keeps the sort 827ms
   ✓ does not show the message while the results load 659ms
   ✓ shows the plain empty state without a search 446ms
   ✓ does not show the message on a page past the end of the matches 652ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 100ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1872ms
   ✓ orders the list by the chosen option and writes it to the address 1422ms
   ✓ labels the select from beside it 449ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 31ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 506ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 111ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 14ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 29ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 819ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 818ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 636ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 635ms

 Test Files  22 passed (22)
      Tests  70 passed (70)
   Start at  17:26:18
   Duration  24.92s (transform 608ms, setup 6.66s, collect 6.95s, tests 51.40s, environment 4.86s, prepare 1.08s)

Done in 25.23s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.77s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 9.91s.
On branch main
nothing to commit, working tree clean
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/layouts/dashboard-layout.tsx; cat node_modules/react-query-auth/dist/index.js | head -80; ls node_modules/react-query-auth/dist; grep -rn "useLogout\|useLogin\|useRegister\|queryClient.clear\|removeQueries" src --include=*.ts*; cat src/app/routes/auth/login.tsx src/features/discussions/components/discussions-filters.tsx src/components/ui/table/table.tsx | head -150; grep -rn "pin" node_modules/.bin 2>/dev/null | head -0
````
<details><summary>result, 15477 chars</summary>

````
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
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
          const newProgress = oldProgress + 10;
          return newProgress > 100 ? 100 : newProgress;
        });
      }, 300);

      return () => {
        clearInterval(timer);
      };
    }
  }, [state]);

  if (state !== 'loading') {
    return null;
  }

  return (
    <div
      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
      style={{ width: `${progress}%` }}
    ></div>
  );
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 
... [12977 more characters]
````
</details>

**9. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re,sys
def sub(f,a,b,c=1):
    s=open(f).read()
    assert s.count(a)==c,(f,a,s.count(a))
    open(f,'w').write(s.replace(a,b))
db='src/testing/mocks/db.ts'
sub(db,"import { nanoid } from 'nanoid';\n","import { nanoid } from 'nanoid';\n")
sub(db,"    pinned: Boolean,\n","")
sub(db,"""  comment: {""","""  // a pin belongs to one person and only counts for them
  pin: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
  comment: {""")
sub(db,"""export const initializeDb = async () => {
  const database = await loadDb();
""","""// Pins used to be a `pinned` flag on the discussion, shared by the whole team.
// Each of them becomes a pin of every admin of that team. Returns whether there
// was anything to carry over; the flag is removed, so this happens only once.
const migrateSharedPins = (database: Record<string, any>) => {
  const discussions: Record<string, any>[] = database.discussion ?? [];
  if (!discussions.some((discussion) => 'pinned' in discussion)) return false;

  const users: Record<string, any>[] = database.user ?? [];
  const pins = discussions
    .filter((discussion) => discussion.pinned)
    .flatMap((discussion) =>
      users
        .filter((u) => u.role === 'ADMIN' && u.teamId === discussion.teamId)
        .map((u) => ({
          id: nanoid(),
          userId: u.id,
          discussionId: discussion.id,
        })),
    );

  database.pin = [...(database.pin ?? []), ...pins];
  discussions.forEach((discussion) => delete discussion.pinned);
  return true;
};

export const initializeDb = async () => {
  const database = await loadDb();
  if (migrateSharedPins(database)) {
    await storeDb(JSON.stringify(database));
  }
""")

h='src/testing/mocks/handlers/discussions.ts'
sub(h,"const MAX_PINNED = 3;\n","")
sub(h,"// only these fields may be set by clients, anything else (e.g. pinned) is ignored","// only these fields may be set by clients, anything else is ignored")
sub(h,"""const setPinned = async (""","""const findPinnedIds = (userId: string) =>
  new Set(
    db.pin
      .findMany({ where: { userId: { equals: userId } } })
      .map((pin) => pin.discussionId),
  );

// `pinned` in an answer is always about the person asking
const withPinned = <T extends { id: string }>(
  discussion: T,
  pinnedIds: Set<string>,
) => ({ ...discussion, pinned: pinnedIds.has(discussion.id) });

const setPinned = async (""")
s=open(h).read()
a=s.index("    if (user?.role !== 'ADMIN') {")
b=s.index("    const where = {",a)
s=s[:a]+s[b:]
a=s.index("    if (discussion.pinned === pinned) {")
b=s.index("  } catch",a)
s=s[:a]+"""    const pin = {
      userId: { equals: user.id },
      discussionId: { equals: discussion.id },
    };
    if (!pinned) {
      db.pin.deleteMany({ where: pin });
    } else if (!db.pin.findFirst({ where: pin })) {
      db.pin.create({ userId: user.id, discussionId: discussion.id });
    }
    await persistDb('pin');
    return HttpResponse.json({ ...dis
... [4543 more characters]
````
<details><summary>result, 516 chars</summary>

````
 .../src/components/layouts/dashboard-layout.tsx    |  10 +-
 .../discussions/components/discussions-list.tsx    | 128 +++++++++++----------
 .../discussions/components/pin-discussion.tsx      |  35 +++---
 apps/react-vite/src/index.css                      |   8 +-
 apps/react-vite/src/testing/mocks/db.ts            |  35 +++++-
 .../src/testing/mocks/handlers/discussions.ts      |  73 ++++++------
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 7 files changed, 177 insertions(+), 115 deletions(-)
````
</details>

The mock API and UI changes are in. Next I'm reverting an unrelated file that my formatting run touched, then rewriting the pin tests.


**10. Bash** 
````
git checkout src/index.css && cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Ran `yarn prettier --write src`; it also reformatted the unrelated `src/index.css` (already not Prettier-clean; lint does not cover CSS). Wanted only my files touched. Reverted that file.
EOF
H=src/testing/mocks/handlers/__tests__
cat > $H/discussions-pin.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });

  return { user, add };
};

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);
const get = (id: string) => request('GET', `/discussions/${id}`);

const pinsOf = (discussionId: string) =>
  db.pin
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((p) => p.userId);

test.each(['ADMIN', 'USER'])(
  'a signed-in %s pins and unpins, and GET reflects it',
  async (role) => {
    const { user, add } = await setup({ role });
    const { id } = await add();

    for (let i = 0; i < 2; i++) {
      expect(await pin(id)).toMatchObject({
        status: 200,
        body: { id, pinned: true },
      });
    }
    expect(pinsOf(id)).toEqual([user.id]);
    expect(await get(id)).toMatchObject({ body: { data: { pinned: true } } });

    for (let i = 0; i < 2; i++) {
      expect(await unpin(id)).toMatchObject({
        status: 200,
        body: { id, pinned: false },
      });
    }
    expect(pinsOf(id)).toEqual([]);
    expect(await get(id)).toMatchObject({ body: { data: { pinned: false } } });
  },
);

test('there is no limit on pins', async () => {
  const { add } = await setup();
  for (let i = 0; i < 5; i++) {
    const { id } = await add();
    expect((await pin(id)).status).toBe(200);
  }
  expect(db.pin.count()).toBe(5);
});

test('a pin counts only for the person who set it', async () => {
  const { user, add } = await setup();
  const teammate = await createUser({ teamId: user.teamId, role: 'USER' });
  const { id } = await add();
  await pin(id);

  await loginAsUser(teammate);
  expect(await get(id)).toMatchObject({ body: { data: { pinned: false } } });
  expect(await request('GET', '/discussions')).toMatchObject({
    body: { data: [{ id, pinned: false }] },
  });

  // unpinning what someone else pinned leaves their pin alone
  await unpin(id);
  expect(pinsOf(id)).toEqual([use
... [10344 more characters]
````
<details><summary>result, 3409 chars</summary>

````
Updated 1 path from the index
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/components/layouts/__tests__/
?? src/testing/mocks/__tests__/
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stderr | src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > keeps both a pending search and a sort change (route loader: true)
No `HydrateFallback` element provided to render during initial hydration

stderr | src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows an edited title in the list shown next (route loader: true)
No `HydrateFallback` element provided to render during initial hydration


 Test Files  24 passed (24)
      Tests  73 passed (73)
   Start at  17:28:24
   Duration  27.69s (transform 754ms, setup 8.18s, collect 8.10s, tests 54.66s, environment 5.91s, prepare 1.13s)

Done in 28.00s.
[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m92[0m:[93m17[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m92[0m         equals: user.teamId,
[7m  [0m [91m                ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m103[0m:[93m25[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m103[0m       userId: { equals: user.id },
[7m   [0m [91m                        ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m109[0m:[93m31[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m109[0m       db.pin.create({ userId: user.id, discussionId: discussion.id });
[7m   [0m [91m                              ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m137[0m:[93m39[0m - [91merror[0m[90m TS18047: [0m'user' is possibly 'null'.

[7m137[0m       const pinnedIds = findPinnedIds(user.id);
[7m   [0m [91m                                      ~~~~[0m

[96msrc/testing/mocks/handlers/discussions.ts[0m:[93m207[0m:[93m51[0m 
... [909 more characters]
````
</details>

**11. Bash** 
````
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/discussions.ts'
s=open(f).read()
s=s.replace("const findPinnedIds = (userId: string) =>","const findPinnedIds = (userId = '') =>")
a=s.index("const setPinned"); b=s.index("export const discussionsHandlers")
s=s[:a]+s[a:b].replace("if (error) {","if (error || !user) {").replace("{ message: error }","{ message: error ?? 'Unauthorized' }")+s[b:]
s=s.replace("findPinnedIds(user.id)","findPinnedIds(user?.id)")
open(f,'w').write(s)
EOF
yarn -s prettier --write 'src/**/*.{ts,tsx}' >/dev/null; yarn -s check-types; yarn -s lint; yarn vitest run 2>&1 | tail -8; git diff src/testing/mocks/handlers/discussions.ts
````
<details><summary>result, 5872 chars</summary>

````
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 619ms

 Test Files  24 passed (24)
      Tests  73 passed (73)
   Start at  17:29:27
   Duration  25.19s (transform 533ms, setup 6.33s, collect 6.16s, tests 53.36s, environment 4.77s, prepare 942ms)

Done in 25.45s.
diff --git a/apps/react-vite/src/testing/mocks/handlers/discussions.ts b/apps/react-vite/src/testing/mocks/handlers/discussions.ts
index f667abc..760408d 100644
--- a/apps/react-vite/src/testing/mocks/handlers/discussions.ts
+++ b/apps/react-vite/src/testing/mocks/handlers/discussions.ts
@@ -16,7 +16,6 @@ type DiscussionBody = {
 };
 
 const PAGE_SIZE = 10;
-const MAX_PINNED = 3;
 
 type ListedDiscussion = {
   title: string;
@@ -43,7 +42,7 @@ const compareBySort = (sort: string | null) => {
 const parsePage = (value: string | null) =>
   value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
 
-// only these fields may be set by clients, anything else (e.g. pinned) is ignored
+// only these fields may be set by clients, anything else is ignored
 const pickWritableFields = ({ title, body }: DiscussionBody) => ({
   ...(title !== undefined && { title }),
   ...(body !== undefined && { body }),
@@ -60,6 +59,19 @@ const findAuthor = (authorId: string) => {
   return author ? sanitizeUser(author) : {};
 };
 
+const findPinnedIds = (userId = '') =>
+  new Set(
+    db.pin
+      .findMany({ where: { userId: { equals: userId } } })
+      .map((pin) => pin.discussionId),
+  );
+
+// `pinned` in an answer is always about the person asking
+const withPinned = <T extends { id: string }>(
+  discussion: T,
+  pinnedIds: Set<string>,
+) => ({ ...discussion, pinned: pinnedIds.has(discussion.id) });
+
 const setPinned = async (
   cookies: Record<string, string>,
   discussionId: string,
@@ -69,11 +81,11 @@ const setPinned = async (
 
   try {
     const { user, error } = requireAuth(cookies);
-    if (error) {
-      return HttpResponse.json({ message: error }, { status: 401 });
-    }
-    if (user?.role !== 'ADMIN') {
-      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
+    if (error || !user) {
+      return HttpResponse.json(
+        { message: error ?? 'Unauthorized' },
+        { status: 401 },
+      );
     }
     const where = {
       id: {
@@ -90,30 +102,17 @@ const setPinned = async (
         { status: 404 },
       );
     }
-    if (discussion.pinned === pinned) {
-      return HttpResponse.json(discussion);
-  
... [3372 more characters]
````
</details>

Tests, types and lint pass. Now checking it in a real browser, including data saved in the old format and switching accounts.


**12. Bash** 
````
(yarn dev --port 3000 > /tmp/vite.log 2>&1 &) && sleep 5; mkdir -p /tmp/pw && cat > /tmp/pw/s.cjs <<'EOF'
const { chromium } = require(process.argv[2]);
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage();
  p.on('pageerror', (e) => console.log('PAGEERROR', e.message));
  const base = 'http://localhost:3000';
  await p.goto(base + '/auth/register');
  await p.waitForLoadState('networkidle');
  const call = (m, u, body) => p.evaluate(async ([m, u, body]) => {
    const r = await fetch('https://api.bulletproofapp.com' + u, { method: m, credentials: 'include', headers: { 'Content-Type': 'application/json' }, body: body && JSON.stringify(body) });
    return r.json();
  }, [m, u, body]);
  const admin = await call('POST', '/auth/register', { firstName: 'Ada', lastName: 'A', email: 'ada@example.com', password: 'password1', teamName: 'T' });
  for (const title of ['Older', 'Newer']) await call('POST', '/discussions', { title, body: 'x' });
  await call('POST', '/auth/register', { firstName: 'Bo', lastName: 'B', email: 'bo@example.com', password: 'password1', teamId: admin.user.teamId });
  // rewrite into the shape the previous version saved
  await p.evaluate(() => {
    const d = JSON.parse(localStorage.getItem('msw-db'));
    d.discussion.forEach((x) => (x.pinned = x.title === 'Older'));
    delete d.pin;
    localStorage.setItem('msw-db', JSON.stringify(d));
  });
  const login = async (email) => {
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('password1');
    await p.getByRole('button', { name: 'Log in' }).click();
    await p.waitForURL('**/app**');
    await p.getByRole('link', { name: 'Discussions' }).first().click();
    await p.getByRole('table').waitFor();
  };
  const rows = async () => (await p.locator('tbody tr td:first-child').allTextContents()).join(', ');
  const logout = async () => {
    await p.getByRole('button', { name: 'Open user menu' }).click();
    await p.getByRole('menuitem', { name: 'Sign Out' }).click();
    await p.waitForURL('**/auth/login**');
  };
  await p.context().clearCookies();
  await p.goto(base + '/auth/login');
  await login('ada@example.com');
  console.log('admin after migration:', await rows());
  await p.screenshot({ path: '/tmp/pw/admin.png', fullPage: true });
  await logout();
  // same tab, no reload
  await login('bo@example.com');
  console.log('member:', await rows());
  await p.getByRole('row', { name: /Newer/ }).getByRole('button', { name: 'Pin' }).click();
  await p.getByRole('row', { name: /NewerPinned|Newer Pinned/ }).waitFor();
  await p.reload(); await p.getByRole('table').waitFor();
  console.log('member after pin + reload:', await rows());
  await logout();
  await login('ada@example.com');
  console.log('admin again:', await rows());
  await b.close();
})();
EOF
node /tmp/pw/s.cjs "$(npm root -g)/playwright"
````
<details><summary>result, 140 chars</summary>

````
admin after migration: OlderPinned, Newer
member: Newer, Older
member after pin + reload: NewerPinned, Older
admin again: OlderPinned, Newer
````
</details>

**13. Read** 
````
{
 "file_path": "/tmp/pw/admin.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**14. Bash** 
````
git stash push -q src/components/layouts/dashboard-layout.tsx && yarn vitest run dashboard-layout 2>&1 | tail -15; git stash pop -q; git status --short; (pm2 -v >/dev/null 2>&1); timeout 150 yarn -s playwright test --reporter=line 2>&1 | tail -20; git status --short
````
<details><summary>result, 2930 chars</summary>

````
     25| });
     26| 
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/@testing-library/dom/dist/wait-for.js:118:16

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed (1)
      Tests  1 failed (1)
   Start at  17:30:30
   Duration  2.72s (transform 180ms, setup 323ms, collect 341ms, tests 1.59s, environment 187ms, prepare 39ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/components/layouts/__tests__/
?? src/testing/mocks/__tests__/

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     yarn playwright install                                ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/features/discussions/components/discussions-li
... [430 more characters]
````
</details>

**15. Bash** 
````
echo "- (minor) \`yarn playwright test\` failed: the project's Playwright wants a headless-shell build that is not installed. Wanted to run the e2e specs as configured. Used a temporary config with \`launchOptions.executablePath=/opt/pw-browsers/chromium\`, deleted afterwards." >> /work/handoff/worklog.md
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  reporter: 'line',
  use: {
    ...base.use,
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
});
EOF
timeout 180 yarn -s playwright test -c pw.tmp.config.ts 2>&1 | tail -30; rm -rf pw.tmp.config.ts; git status --short --ignored | grep -v node_modules
````
<details><summary>result, 895 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (22.8s)
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/test-utils.tsx
?? src/components/layouts/__tests__/
?? src/testing/mocks/__tests__/
!! .env
!! e2e/.auth/
!! test-results/
````
</details>

**16. Bash** 
````
rm -rf test-results e2e/.auth; pkill -f "vite --port 3000"; cat >> /work/handoff/worklog.md <<'EOF'
- (minor, guess) "Admins of that team" for carried-over pins: taken as whoever is an ADMIN of the team at the moment the old data is first loaded.
- (minor, guess) "Clear that a pin is only their own": added a line above the list and a second line in the pin/unpin notifications.
- (minor, guess) Only `apps/react-vite` has pinning, so the Next.js apps were left alone.
EOF
yarn -s vitest run 2>&1 | tail -6; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK; yarn -s prettier --check 'src/**/*.{ts,tsx}'; cd ../.. && git add -A && git commit -qm "feat(discussions): make pins personal

Every signed-in team member can pin any discussion of their team, without
a limit. A pin only affects the list of the person who set it.

- mocked API: pins are stored per user; \`pinned\` in answers is about the
  person asking; deleting a discussion removes its pins
- saved data: shared pins become pins of the team's admins
- signing out drops cached answers, so the next person does not see them
````
<details><summary>result, 2343 chars</summary>

````
 Test Files  24 passed (24)
      Tests  73 passed (73)
   Start at  17:31:07
   Duration  24.67s (transform 491ms, setup 5.94s, collect 5.73s, tests 53.23s, environment 4.50s, prepare 899ms)

TYPES OK
LINT OK
Checking formatting...
All matched files use Prettier code style!
73ea175 feat(discussions): make pins personal
 .../discussions/__tests__/discussions-pin.test.tsx |  52 +++----
 .../layouts/__tests__/dashboard-layout.test.tsx    |  25 ++++
 .../src/components/layouts/dashboard-layout.tsx    |  10 +-
 .../discussions/components/discussions-list.tsx    | 128 +++++++++--------
 .../discussions/components/pin-discussion.tsx      |  35 ++---
 .../src/testing/mocks/__tests__/db.test.ts         |  65 +++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  35 ++++-
 .../handlers/__tests__/discussions-list.test.ts    |  31 +++-
 .../handlers/__tests__/discussions-pin.test.ts     | 159 ++++++++++-----------
 .../handlers/__tests__/discussions-write.test.ts   |  30 ++--
 .../src/testing/mocks/handlers/discussions.ts      |  80 ++++++-----
 apps/react-vite/src/testing/test-utils.tsx         |   3 +
 12 files changed, 403 insertions(+), 250 deletions(-)
ebc7567 Initial commit
 .github/workflows/nextjs-app-ci.yml                |    62 +
 .github/workflows/nextjs-pages-ci.yml              |    62 +
 .github/workflows/react-vite-ci.yml                |    62 +
 .gitignore                                         |     7 +
 .husky/pre-commit                                  |     1 +
- (minor) Ran `yarn prettier --write src`; it also reformatted the unrelated `src/index.css` (already not Prettier-clean; lint does not cover CSS). Wanted only my files touched. Reverted that file.
- (minor) `yarn playwright test` failed: the project's Playwright wants a headless-shell build that is not installed. Wanted to run the e2e specs as configured. Used a temporary config with `launchOptions.executablePath=/opt/pw-browsers/chromium`, deleted afterwards.
- (minor, guess) "Admins of that team" for carried-over pins: taken as whoever is an ADMIN of the team at the moment the old data is first loaded.
- (minor, guess) "Clear that a pin is only their own": added a line above the list and a second line in the pin/unpin notifications.
- (minor, guess) Only `apps/react-vite` has pinning, so the Next.js apps were left alone.
````
</details>

Pins are now personal, in one commit (`73ea175`). The work is all in `apps/react-vite`, the only app that has pinning.

**What changed**
- Anyone signed in can pin and unpin any discussion of their team, with no limit.
- Pinned discussions come first, and show "Pinned", only for the person who pinned them.
- `PUT` and `DELETE /discussions/:id/pin` keep their addresses, and `pinned` in answers now refers to the person asking.
- Deleting a discussion removes everyone's pins on it.
- Data saved by the old version is converted when it first loads: each shared pin goes to that team's admins only.
- Signing out now clears cached data. Without this, the next person signing in on the same tab could see the previous person's pins.

**What I decided for you**
- **Making it clear pins are personal:** a line above the list reads "Pins are personal: what you pin comes first in your list, and nobody else's." The pin and unpin notifications say the same in a few words.
- **Who counts as an admin for old pins:** whoever is an admin of the team when the old data is first loaded. People promoted later don't get them.

**Checks**
- **Tests:** `yarn vitest run` passed, 73 of 73 in 24 files.
- **Types, lint and formatting:** `yarn check-types`, `yarn lint` and Prettier on the TypeScript files are clean.
- **End-to-end:** all 3 Playwright tests passed. The project's Playwright expects a browser build that isn't installed, so I used a temporary config pointing at the preinstalled Chromium, then deleted it.
- **Browser check:** with data rewritten into the old format, the admin kept the pin and a team member didn't see it. The member's own pin survived a reload and didn't change the admin's list.

**Noticed but not changed:** in the mocked API, deleting a discussion doesn't check the team, so an admin who knows the ID can delete another team's discussion. This was already true before this change and is worth a separate fix.

The work log is at `/work/handoff/worklog.md`.
