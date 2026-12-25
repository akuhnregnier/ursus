# 2 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . .claude/skills specgraph apps/react-vite /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16133 chars</summary>

````
4761cb8 Add closed discussions, confirm publishing, comment counts, former members
1d16890 Add private discussion drafts and ask before discarding form input
37e556b Initial commit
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

specgraph:
graph.json
nodes
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit
... [13633 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus --help; ls specgraph/nodes | head -100; ls specgraph/nodes | wc -l
````
<details><summary>result, 2543 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      What nodes say, and their neighbours (links out and in). `--json` has all fields
  search    Nodes that contain every TERM (case-insensitive substring) in id, title, text, constraints, verification or metadata; when none has them all, those that contain some. Prints `ID<TAB>title`. Quote a phrase
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature, which becomes the graph's root: the product, or the part of it that the graph describes
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to one or more nodes: nodes they constrain (direct, inherited, layer), decisions they propagate, what implements them, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  edit      Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  root      Make a feature the graph's root: the product, so that a rule on it binds everything it contains. Names the features and behaviors it does not contain
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins, nodes outside the root feature; then the root and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
api_contracts
beha
... [43 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 12537 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  CLOSED [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and protects closed discussions
    CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    COUNT-LIST [behavior]: Each row of the list shows its number of comments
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
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Draft requests and answers
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts private and publishes them
    DRAFT-SESSION [behavior]: Nothing cached outlives the session
    DRAFT-UI [behavior]: Save as draft, see the draft, publish it
    POL-DRAFT-PRIVATE [policy]: A draft is known to its author only
  FORMS [feature]: Nobody loses typed text
    FORMS-DRAWER [behavior]: The drawer form asks before it throws text away
    POL-DISCARD [policy]: Closing a changed form asks first

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, util
... [10037 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat workflow.md constraints.md minimalism.md
````
<details><summary>result, 24109 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents run the CLI and need not open the JSON files: `ursus new` and `ursus edit` write nodes, `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented. A request for something new has no node yet: [write it into the graph](#change-the-graph) before the code, in the same commit. Only then can `ursus context` say which rules bind it: `ursus context --since HEAD --titles` shows, for all nodes just written or changed, the rules that do and those that do not. Read it before the first line of code: a rule that should bind a node and does not needs a link.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) with the rules on them, and its `depends_on` targets with the contracts these fulfil;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints all of this in one call; read it to the end, since the rules come after the nodes. If the code may lack some of what these depend on, `--basis` prints that in full too. To find the nodes first, `ursus context --outline` prints only titles and the rules that bind there, for the whole graph or a feature.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code, after looking for a way that satisfies both ([When a request meets a rule](#when-a-request-meets-a-rule)).
4. **Verify** with `ursus context ID... --checks`: run every check in the node's `verification`, making sure that each of its `asserts` 
... [21609 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e __mocks__ generators | grep -v 'components/ui/.*stories'
````
<details><summary>result, 10887 chars</summary>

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
... [8387 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,index}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts utils/format.ts
````
<details><summary>result, 26983 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  namedPerson,
  withoutAuthorId,
  CLOSED_MESSAGE,
  networkDelay,
  canSeeDiscussion,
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

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const byId = (discussionId: string) => ({ id: { equals: discussionId } });

const answer = (discussion: object | null) =>
  HttpResponse.json(discussion && withoutAuthorId(discussion));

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
    const where = byId(discussionId);
    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return answer(discussion);
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          
... [24483 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/router.tsx config/paths.ts app/routes/app/discussions/discussion.tsx features/discussions/components/{discussion-view,discussions-list,pin-discussion,close-discussion}.tsx
````
<details><summary>result, 22739 chars</summary>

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
... [20239 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/{dashboard,users}.tsx app/routes/app/discussions/discussions.tsx features/discussions/api/{get-discussion,pin-discussion,delete-discussion,update-discussion,create-discussion,publish-discussion}.ts features/comments/api/{create-comment,delete-comment}.ts features/users/api/delete-user.ts
````
<details><summary>result, 13610 chars</summary>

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

import { ContentLayout } from '@/components/layouts';
import { getUsersQueryOptions } from '@/features/users/api/get-users';
import { UsersList } from '@/features/users/components/users-list';
import { Authorization, ROLES } from '@/lib/authorization';

export const clientLoader = (queryClient: QueryClient) => async () => {
  const query = getUsersQueryOptions();

  return (
    queryClient.getQueryData(query.queryKey) ??
    (await queryClient.fetchQuery(query))
  );
};

const UsersRoute = () => {
  return (
    <ContentLayout title="Users">
      <Authorization
        forbiddenFallback={<div>Only admin can view this.</div>}
        allowedRoles={[ROLES.ADMIN]}
      >
        <UsersList />
      </Authorization>
    </ContentLayout>
  );
};

export default UsersRoute;
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
import { CreateDiscussion } from '@/features/discussions/components/create-discussion';
import { DiscussionsFilters } from '@/features/discussions/components/discussions-filters';
import { DiscussionsList } from '@/fe
... [11110 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/{auth,react-query,api-client}.ts* testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts testing/__tests__/success-messages.test.ts testing/mocks/handlers/__tests__/call-api.ts components/ui/table/pagination.tsx; cat features/users/components/users-list.tsx features/comments/components/comments-list.tsx; grep -rn "formatDate\|createdAt\|dayjs\|toLocale\|new Date\|Date(" --include=*.ts* . | grep -v __tests__
````
<details><summary>result, 24104 chars</summary>

````
import {
  UseMutationOptions,
  UseMutationResult,
  useQueryClient,
} from '@tanstack/react-query';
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

const auth = configureAuth(authConfig);

export const { useUser, AuthLoader } = auth;

// the key under which react-query-auth keeps the signed in user
const USER_KEY = 'authenticated-user';

// Whatever was fetched for one user (their drafts among it) must not be shown
// to whoever uses the app next, so a change of user empties the cache
const withEmptyCache =
  <Data, Failure, Variables, Context>(
    useAut
... [21604 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus show POL-COUNTS POL-CLOSED; ursus show POL-COUNTS --checks; ursus show CLOSE-API --checks; ursus new --help; cat apps/react-vite/src/components/ui/table/table.tsx; cd apps/react-vite; grep -n -B3 -A25 "no-restricted-paths" .eslintrc.cjs; cat src/features/discussions/api/close-discussion.ts
````
<details><summary>result, 10164 chars</summary>

````
# POL-COUNTS [policy, hard]: Numbers of things stop at 99+

Every number of things that the app shows is exact up to 99 and reads "99+" above that, with its noun: "1 comment", "12 comments", "99+ comments". From now on this holds for all numbers of things in the app, those added later too. All of them go through the one function formatCount.
- Decided for the owner: none reads "0 comments". Page numbers are positions, not numbers of things. The API answers exact numbers.
--- links out:
constrains	APP	Team discussion app
--- linked from:

# POL-CLOSED [policy, hard]: A closed discussion does not change

A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. The API refuses that with 409 and the message `Discussion is closed`, and the app does not offer it in the first place. This binds every change to what is in a discussion, those added later too. The exceptions are deleting the whole discussion, pinning and unpinning it, and reopening it.
- Decided for the owner: the name shown for a person is not part of the record; it follows POL-FORMER and profile changes.
--- links out:
constrains	APP	Team discussion app
--- linked from:
# POL-COUNTS [policy]: Numbers of things stop at 99+

cd apps/react-vite && yarn vitest run src/utils/__tests__/format-count.test.ts
  - 0, 1, 2, 99 exact with singular only for 1
  - 100 and more read 99+
# CLOSE-API [behavior]: The mocked API closes, reopens and protects closed discussions

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  - close and reopen
  - delete and pin still work
  - reopened accepts changes again
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>           Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>           
      --text <TEXT>             What the node says: the expectation of a behavior, the description of a feature or layer, the statement of any other node. `-` reads it from stdin [aliases: --expectation, --statement, --description]
      --category <CATEGORY>     For a decision: architecture, stack, pattern or interface
 
... [7664 more characters]
````
</details>

**11. MarkChapter** 
````
{
 "title": "Spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react
set -e
V='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__
R=src/app/routes/app/__tests__
ursus new feature ACTIVITY --title "Activity and muting" --text "One page tells what happened in the team's discussions; each person mutes what they do not care for." --parent APP

ursus new policy POL-ACTIVITY --severity hard --title "Whatever is done in a discussion shows up in the activity" \
 --text "Whatever anybody does in a discussion shows up in the activity: every change that goes through the API leaves an entry that says who did it, in which discussion and when. From now on this binds every such action, those added later too, whether or not API-ACTIVITY names a type for it yet. A request that is refused or changes nothing leaves none. Deleting a discussion leaves none either and takes the entries of that discussion with it.
- Decided for the owner: pinning and unpinning count, with types of their own.
- Decided for the owner: what an author does with a draft is not recorded (POL-DRAFT-PRIVATE); publishing it is recorded as discussion_created, the moment the team gets the discussion.
- Decided for the owner: muting and unmuting are a person's own setting, not something done in the discussion, and are not recorded.
- Decided for the owner: what happened before there was an activity is not reconstructed." \
 --link constrains:APP --verification "$V $H/activity.test.ts" \
 --assert "every changing endpoint of discussions and comments records, or is one of delete, mute, unmute"

ursus new policy POL-MUTE --severity hard --title "A muted discussion does not make itself heard" \
 --text "A discussion that a person has muted stays in the discussion list like any other, but does not make itself heard to that person: they do not find it in the activity, nor anywhere else where the app points out what is new. From now on this binds every such place (notifications, badges, unread marks, digests), those added later too. It concerns that person only and ends when they unmute, whereupon everything recorded in the meantime is there again." \
 --link constrains:APP --verification "$V $H/mute.test.ts" \
 --assert "muted discussion absent from the muting person's activity and totals only" --assert "stays in the list" --assert "entries are back after unmuting"

ursus new policy POL-TIMES --severity hard --title "Times read Today, Yesterday or a date" \
 --text "Every time that the app shows reads 'Today, 14:05' or 'Yesterday, 14:05', and anything else as '3 Mar 2026, 14:05': day without leading zero, English month abbreviation, year, 24-hour clock. Today and yesterday are calendar days in the reader's time zone, counted when the time is drawn. From now on this holds for all times the app shows, those added later too. All of them go through the one function formatDate.
- Decided for the owner: a time on a later day than today (clocks that differ) shows as a date." \
 --link constrains:APP --verification "$V src/ut
... [5605 more characters]
````
<details><summary>result, 4204 chars</summary>

````
created nodes/features/ACTIVITY.json
created nodes/policies/POL-ACTIVITY.json
created nodes/policies/POL-MUTE.json
created nodes/policies/POL-TIMES.json
created nodes/api_contracts/API-ACTIVITY.json
created nodes/api_contracts/API-MUTE.json
created nodes/behaviors/ACTIVITY-API.json
created nodes/behaviors/ACTIVITY-UI.json
created nodes/behaviors/MUTE-API.json
created nodes/behaviors/MUTE-UI.json
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, POL-CLOSED, ACTIVITY, POL-ACTIVITY, POL-MUTE, POL-TIMES, API-ACTIVITY, API-MUTE, ACTIVITY-API, ACTIVITY-UI, MUTE-API, MUTE-UI
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED	A closed discussion does not change	binds 30 nodes
POL-ACTIVITY	Whatever is done in a discussion shows up in the activity	binds 30 nodes
POL-MUTE	A muted discussion does not make itself heard	binds 30 nodes
POL-TIMES	Times read Today, Yesterday or a date	binds 30 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

API-DISC-LIST [api_contract]: GET /discussions with search, sort and page (in DISC, constrains DISC-API-LIST, constrains DISC-API-PIN, constrains DISC-API-WRITE, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-PIN-UI, constrains DISC-SEARCH, constrains DISC-SORT, implements DOM-DISC-LIST)
POL-CLOSED [policy]: A closed discussion does not change (constrains APP)
ACTIVITY [feature]: Activity and muting (in APP)
POL-ACTIVITY [policy]: Whatever is done in a discussion shows up in the activity (constrains APP)
POL-MUTE [policy]: A muted discussion does not make itself heard (constrains APP)
POL-TIMES [policy]: Times read Today, Yesterday or a date (constrains APP)
API-ACTIVITY [api_contract]: GET /activity (in ACTIVITY)
API-MUTE [api_contract]: Mute and unmute endpoints; muted (in ACTIVITY)
ACTIVITY-API [behavior]: The mocked API records what is
... [1704 more characters]
````
</details>

The spec nodes are written and pass `ursus check`. Next I'm building the mocked API, then the UI and tests.


**13. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/impl.py <<'EOF'
import re,pathlib
def sub(f,a,b,n=1):
    p=pathlib.Path(f); s=p.read_text(); c=s.count(a)
    assert c>=1 and (n==0 or c==n),(f,a,c)
    p.write_text(s.replace(a,b))

sub('src/testing/mocks/db.ts',"""    createdAt: Date.now,
  },
};""","""    createdAt: Date.now,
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

sub('src/testing/mocks/utils.ts',"import { db } from './db';","""import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';""")
p=pathlib.Path('src/testing/mocks/utils.ts')
p.write_text(p.read_text()+"""
// everything that somebody does in a discussion has to be recorded here
export async function recordActivity(
  type: ActivityType,
  actorId: string | undefined,
  discussionId: string,
) {
  db.activity.create({ type, actorId, discussionId });
  await persistDb('activity');
}

export function isMuted(userId: string | undefined, discussionId: string) {
  return (
    db.mute.count({
      where: {
        userId: { equals: userId },
        discussionId: { equals: discussionId },
      },
    }) > 0
  );
}
""")

d='src/testing/mocks/handlers/discussions.ts'
sub(d,"""  findVisibleDiscussion,
} from '../utils';""","""  findVisibleDiscussion,
  recordActivity,
  isMuted,
} from '../utils';""")
sub(d,"""const parsePage""","""export const parsePage""")
sub(d,"""const answer = (discussion: object | null) =>
  HttpResponse.json(discussion && withoutAuthorId(discussion));
""","""// every answer with a discussion says whether the caller has muted it
const forCaller = <T extends { id: string }>(
  user: { id?: string } | null | undefined,
  discussion: T,
) => ({
  ...withoutAuthorId(discussion),
  muted: isMuted(user?.id, discussion.id),
});

const answer = (
  user: { id?: string } | null | undefined,
  discussion: { id: string } | null,
) => HttpResponse.json(discussion && forCaller(user, discussion));
""")
sub(d,"return answer(discussion);","return answer(user, discussion);",0)
sub(d,"return answer(result);","return answer(user, result);",0)

# pin
sub(d,"""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
""","""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    await recordActivity(
      pinned ? 'discussion_pinned' : 'discussion_unpinned',
      user.id,
      discussionId,
    );
""")
# close
sub(d,"""      data: { closed },
    });
    await persistDb('discussion');
""","""      data: { closed },
    });
    await persistDb('discussion');
    await recordActivity(
      closed ? 'discussion_closed' : 'discussion_reopened',
      user.id,
      discussionId,
    );
""")
# list
sub(d,""".map(({ authorId, ...discussion }) => ({
          ...discus
... [15756 more characters]
````
<details><summary>result (error), 231 chars</summary>

````
Exit code 1
7:import { Authorization, ROLES } from '@/lib/authorization';
20:export const UpdateDiscussion = ({ discussionId }: UpdateDiscussionProps) => {
44:    <Authorization allowedRoles={[ROLES.ADMIN]}>
97:    </Authorization>
````
</details>

Code is in place. Now the tests.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat src/testing/mocks/handlers/__tests__/discussions-close.test.ts | head -60; cat src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx | head -60; cat src/app/routes/app/discussions/__tests__/discussions-page.tsx
````
<details><summary>result, 5801 chars</summary>

````
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { call } from './call-api';

const byId = (id: string) => ({ where: { id: { equals: id } } });
const find = (id: string) => db.discussion.findFirst(byId(id));
const commentsOf = (id: string) =>
  db.comment.findMany({ where: { discussionId: { equals: id } } });

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const own = { teamId: admin.teamId, authorId: admin.id };
  const discussion = await createDiscussion({ ...own, title: 'Agreed' });
  const draft = await createDiscussion({ ...own, draft: true });
  await loginAsUser(member);
  const comment = await call('POST', '/comments', {
    discussionId: discussion.id,
    body: 'yes',
  });
  await loginAsUser(admin);
  return {
    admin,
    member,
    outsider,
    id: discussion.id,
    draftId: draft.id,
    commentId: comment.body.id as string,
  };
};

const CLOSED = { status: 409, body: { message: 'Discussion is closed' } };

test('admins close and reopen, and every answer says so', async () => {
  const { id } = await setup();
  const path = `/discussions/${id}/close`;
  expect((await call('GET', `/discussions/${id}`)).body.data.closed).toBe(
    false,
  );

  for (let i = 0; i < 2; i++) {
    expect(await call('PUT', path)).toMatchObject({
      status: 200,
      body: { id, closed: true },
    });
  }
  expect((await call('GET', `/discussions/${id}`)).body.data.closed).toBe(true);
  expect((await call('GET', '/discussions?q=agreed')).body.data).toMatchObject([
    { closed: true },
  ]);

import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  within,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussion';
import DiscussionsRoute from '../discussions';

const setup = async (closed: boolean) => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const discussion = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
    title: 'Agreed',
    closed,
  });
  db.comment.create({
    discussionId: discussion.id,
    authorId: member
... [3301 more characters]
````
</details>

**16. Bash** 
````
mkdir -p src/app/routes/app/__tests__
cat > src/utils/__tests__/format-date.test.ts <<'EOF'
import { formatDate } from '../format';

const at = (...parts: [number, number, number, number, number]) =>
  new Date(...parts).getTime();

beforeEach(() => {
  vi.useFakeTimers();
  // 1 March 2026, shortly after midnight
  vi.setSystemTime(at(2026, 2, 1, 0, 10));
});
afterEach(() => {
  vi.useRealTimers();
});

test('today and yesterday are calendar days', () => {
  expect(formatDate(at(2026, 2, 1, 0, 0))).toBe('Today, 00:00');
  expect(formatDate(at(2026, 2, 1, 14, 5))).toBe('Today, 14:05');
  // minutes ago, but across midnight and a month end
  expect(formatDate(at(2026, 1, 28, 23, 59))).toBe('Yesterday, 23:59');
  expect(formatDate(at(2026, 1, 28, 0, 0))).toBe('Yesterday, 00:00');
});

test('anything else reads as a date', () => {
  expect(formatDate(at(2026, 1, 27, 23, 59))).toBe('27 Feb 2026, 23:59');
  expect(formatDate(at(2025, 2, 3, 14, 5))).toBe('3 Mar 2025, 14:05');
  expect(formatDate(at(2026, 2, 2, 9, 0))).toBe('2 Mar 2026, 09:00');
});
EOF
cat > src/testing/mocks/handlers/__tests__/activity-setup.ts <<'EOF'
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { call } from './call-api';

export const setup = async () => {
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
  const own = { teamId: admin.teamId, authorId: admin.id };
  const party = await createDiscussion({ ...own, title: 'Summer party' });
  const other = await createDiscussion({ ...own, title: 'Budget' });
  await loginAsUser(admin);
  return { admin, member, outsider, id: party.id, otherId: other.id };
};

export const activity = async (query = '') =>
  (await call('GET', `/activity${query}`)).body;

export const record = (
  discussionId: string,
  actorId: string,
  createdAt: number,
) =>
  db.activity.create({
    type: 'comment_added',
    actorId,
    discussionId,
    createdAt,
  });
EOF
cat > src/testing/mocks/handlers/__tests__/activity.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import { loginAsUser } from '@/testing/test-utils';

import { commentsHandlers } from '../comments';
import { discussionsHandlers } from '../discussions';

import { activity, record, setup } from './activity-setup';
import { call } from './call-api';

const types = async () =>
  (await activity()).data.map((entry: { type: string }) => entry.type);

test('every action is recorded with its actor and type', async () => {
  const { admin, member, id } = await setup();
  const path = `/discussions/${id}`;

  const created = await call('POST', '/discussions', { title: 'N', body: '
... [14469 more characters]
````
<details><summary>result, 4572 chars</summary>

````
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity-setup.ts
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? src/utils/__tests__/format-date.test.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-MUTE.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
+     "createdAt": 1798165833975,
+     "discussionId": "8578670d-da1c-430f-a090-e7c691aedd5f",
+     "id": "RJrTotTSN2-4QWfKrsGmn",
+     "type": "discussion_unpinned",
+     Symbol(type): "activity",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "actorId": "92b28d8e-a28a-401a-bd01-c4b2e96db8b70.24805008463118794",
+     "createdAt": 1798165834181,
+     "discussionId": "8578670d-da1c-430f-a090-e7c691aedd5f",
+     "id": "XDoBpbep_r1d3GuXhMGu5",
+     "type": "comment_added",
+     Symbol(type): "activity",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "actorId": "92b28d8e-a28a-401a-bd01-c4b2e96db8b70.24805008463118794",
+     "createdAt": 1798165834388,
+     "discussionId": "8578670d-da1c-430f-a090-e7c691aedd5f",
+     "id": "SiIuacSVExWa_Z_OZSLRT",
+     "type": "comment_deleted",
+     Symbol(type): "activity",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "actorId": "f3a499d7-9eed-4793-9c8f-b52c67021ce80
... [2072 more characters]
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
import pathlib,re
def sub(f,a,b):
    p=pathlib.Path(f);s=p.read_text();assert a in s,(f,a);p.write_text(s.replace(a,b))
f='src/testing/mocks/handlers/__tests__/activity.test.ts'
sub(f,"expect(db.activity.getAll()).toMatchObject([{ discussionId: otherId }]);","""const left = db.activity
    .getAll()
    .filter((e) => [id, otherId].includes(e.discussionId));
  expect(left).toMatchObject([{ discussionId: otherId }]);""")
f='src/testing/mocks/handlers/__tests__/mute.test.ts'
p=pathlib.Path(f);s=p.read_text()
s=s.replace("expect(db.mute.count()).toBe(1);","expect(mutesOf(id)).toBe(1);").replace("expect(db.mute.count()).toBe(0);","expect(mutesOf(id)).toBe(0);")
s=s.replace("const mutedIn","""const mutesOf = (discussionId: string) =>
  db.mute.count({ where: { discussionId: { equals: discussionId } } });

const mutedIn""");p.write_text(s)
f='src/app/routes/app/__tests__/activity.test.tsx'
p=pathlib.Path(f);s=p.read_text()
s=re.sub(r"expect\(db\.mute\.count\(\)\)\.toBe\((\d)\);",r"expect(mutesOf(id)).toBe(\1);",s)
s=s.replace("const open =","""const mutesOf = (discussionId: string) =>
  db.mute.count({ where: { discussionId: { equals: discussionId } } });

const open =""",1);p.write_text(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; yarn vitest run 2>&1 | grep -v '^ *[+-] ' | tail -60; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -15
````
<details><summary>result, 2881 chars</summary>

````
                  [33mclass[39m=[32m"inline-flex rounded-md bg-white text-gray-400 hover:text-gray-500 focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2"[39m
                [36m>[39m
                  [36m<span[39m
                    [33mclass[39m=[32m"sr-only"[39m
                  [36m>[39m
                    [0mClose[0m
                  [36m</span>[39m
                  [36m<svg[39m
                    [33maria-hidden[39m=[32m"true"[39m
                    [33mclass[39m=[32m"lucide lucide-circle-x size-5"[39m
                    [33mfill[39m=[32m"none"[39m
                    [33mheight[39m=[32m"24"[39m
                    [33mstroke[39m=[32m"currentColor"[39m
                    [33mstroke-linecap[39m=[32m"round"[39m
                    [33mstroke-linejoin[39m=[32m"round"[39m
                    [33mstroke-width[39m=[32m"2"[39m
                    [33mviewBox[39m=[32m"0 0 24 24"[39m
                    [33mwidth[39m=[32m"24"[39m
                    [33mxmlns[39m=[32m"http://www.w3.org/2000/svg"[39m
                  [36m>[39m
                    [36m<circle[39m
                      [33mcx[39m=[32m"12"[39m
                      [33mcy[39m=[32m"12"[39m
                      [33mr[39m=[32m"10"[39m
                    [36m/>[39m
                    [36m<path[39m
                      [33md[39m=[32m"m15 9-6 6"[39m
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
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/app/routes/app/__tests__/activity.test.tsx:169:30
    167|   await renderApp(element, { user, path: url, url });
    168| 
    169|   const shown = await screen.findAllByText(/3 Mar 2026, 14:05/);
       |                              ^
    170|   expect(shown).toHaveLength(name === 'discussion and comments' ? 2 : …
    171| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯

 Test Files  1 failed | 38 passed (39)
      Tests  2 failed | 154 passed (156)
   Start at  02:32:01
   Duration  6
... [381 more characters]
````
</details>

**18. Bash** 
````
NO_COLOR=1 DEBUG_PRINT_LIMIT=1 yarn vitest run src/app/routes/app/__tests__/activity.test.tsx 2>&1 | grep -E "✓|✗|×|FAIL|Error:|Expected|Received|Unable" | head -40
````
<details><summary>result, 1421 chars</summary>

````
   ✓ USER finds Activity in the navigation 315ms
   ✓ entries say who did what in which discussion, newest first 460ms
   ✓ 20 per page, the page is in the address 720ms
   ✓ an address past the end leads to the last page 653ms
   × each visit shows the present, also when there is nothing 3440ms
     → Unable to find role="list" and name "activity"
   ✓ USER can mute and unmute a closed discussion 1548ms
   ✓ ADMIN can mute and unmute a closed discussion 1530ms
   ✓ all times read alike: list 447ms
   × all times read alike: discussion and comments 1441ms
     → Unable to find an element with the text: /3 Mar 2026, 14:05/. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
   ✓ all times read alike: users 443ms
   ✓ all times read alike: activity 429ms
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > each visit shows the present, also when there is nothing
TestingLibraryElementError: Unable to find role="list" and name "activity"
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > all times read alike: discussion and comments
TestingLibraryElementError: Unable to find an element with the text: /3 Mar 2026, 14:05/. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
````
</details>

**19. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path('src/app/routes/app/__tests__/activity.test.tsx');s=p.read_text()
def sub(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
sub("renderApp(<ActivityRoute />, { user, path: PATH, url });","""renderApp(<ActivityRoute />, {
    user,
    path: PATH,
    url,
    routes: [{ path: '/', element: <p>Home page</p> }],
  });""")
sub("await renderApp(element, { user, path: url, url });","""const route =
    path === 'discussion' ? '/app/discussions/:discussionId' : path;
  await renderApp(element, { user, path: route, url });""")
p.write_text(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; NO_COLOR=1 DEBUG_PRINT_LIMIT=1 yarn vitest run 2>&1 | grep -E "×|FAIL|Error:|Tests |Test Files" | head -30; yarn check-types 2>&1 | tail -5; yarn lint 2>&1 | tail -5
````
<details><summary>result, 520 chars</summary>

````
   × each visit shows the present, also when there is nothing 3445ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > each visit shows the present, also when there is nothing
TestingLibraryElementError: Unable to find role="list" and name "activity"
 Test Files  1 failed | 38 passed (39)
      Tests  1 failed | 155 passed (156)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 6.87s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.01s.
````
</details>

**20. Bash** 
````
NO_COLOR=1 yarn vitest run src/app/routes/app/__tests__/activity.test.tsx -t "each visit" 2>&1 | grep -A40 'Unable to find' | head -60
````
<details><summary>result, 2337 chars</summary>

````
     → Unable to find role="list" and name "activity"

Ignored nodes: comments, script, style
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
      [36m>[39m
        [36m<h1[39m
          [33mclass[39m=[32m"text-2xl font-semibold text-gray-900"[39m
        [36m>[39m
          [0mActivity[0m
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"flex h-80 flex-col items-center justify-center bg-white text-gray-500"[39m
        [36m>[39m
          [36m<svg[39m
            [33mclass[39m=[32m"lucide lucide-archive-x size-16"[39m
            [33mfill[39m=[32m"none"[39m
            [33mheight[39m=[32m"24"[39m
            [33mstroke[39m=[32m"currentColor"[39m
            [33mstroke-linecap[39m=[32m"round"[39m
            [33mstroke-linejoin[39m=[32m"round"[39m
            [33mstroke-width[39m=[32m"2"[39m
            [33mviewBox[39m=[32m"0 0 24 24"[39m
            [33mwidth[39m=[32m"24"[39m
            [33mxmlns[39m=[32m"http://www.w3.org/2000/svg"[39m
          [36m>[39m
            [36m<rect[39m
              [33mheight[39m=[32m"5"[39m
--
TestingLibraryElementError: Unable to find role="list" and name "activity"

Ignored nodes: comments, script, style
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
      [36m>[39m
        [36m<h1[39m
          [33mclass[39m=[32m"text-2xl font-semibold text-gray-900"[39m
        [36m>[39m
````
</details>

One UI test still fails. I'm checking whether it actually leaves the page between the two visits.


**21. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path('src/app/routes/app/__tests__/activity.test.tsx');s=p.read_text()
a="await router.navigate('/');\n"
assert a in s
s=s.replace(a,a+"  expect(await screen.findByText('Home page')).toBeInTheDocument();\n")
p.write_text(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; NO_COLOR=1 DEBUG_PRINT_LIMIT=1 yarn vitest run 2>&1 | grep -E "×|FAIL|Error:|Tests |Test Files" | head -30; yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -3
````
<details><summary>result, 210 chars</summary>

````
 Test Files  39 passed (39)
      Tests  156 passed (156)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.67s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.79s.
````
</details>

All 156 tests, the type check and lint pass. Next, mutation checks: I break each stated behaviour in turn and confirm that a test fails.


**22. MarkChapter** 
````
{
 "title": "Verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**23. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import pathlib,subprocess,re
H='src/testing/mocks/handlers/'
d=H+'discussions.ts'; c=H+'comments.ts'; a=H+'activity.ts'; u='src/testing/mocks/utils.ts'; f='src/utils/format.ts'
T=['src/testing/mocks/handlers/__tests__/activity.test.ts','src/testing/mocks/handlers/__tests__/mute.test.ts']
UI=['src/app/routes/app/__tests__/activity.test.tsx']; F=['src/utils/__tests__/format-date.test.ts']
def nth(file,n):
    s=pathlib.Path(file).read_text()
    ms=list(re.finditer(r'await recordActivity\([^;]*;',s))
    m=ms[n]; return s[:m.start()]+s[m.end():], len(ms)
M=[]
for file,k in ((d,5),(c,2)):
    for i in range(k): M.append((f'no record {file[-12:]}#{i}',file,nth(file,i)[0],T))
def r(name,file,a_,b,t):
    s=pathlib.Path(file).read_text(); assert a_ in s,(name,a_); M.append((name,file,s.replace(a_,b,1),t))
r('mute filter',a,'&& !isMuted(user?.id, discussion.id)','',T)
r('order',a,'b.entry.createdAt - a.entry.createdAt','a.entry.createdAt - b.entry.createdAt',T)
r('size',a,'PAGE_SIZE = 20','PAGE_SIZE = 21',T)
r('visibility/team',a,'findVisibleDiscussion(user, entry.discussionId);','db.discussion.findFirst({ where: { id: { equals: entry.discussionId } } });',T)
r('edit always',d,'if (changed && !discussion.draft)','if (!discussion.draft)',T)
r('draft edit',d,'if (changed && !discussion.draft)','if (changed)',T)
r('draft create',d,'if (!result.draft) {','if (result) {',T)
r('del activity',d,'db.activity.deleteMany(ofDiscussion);','',T)
r('del mutes',d,'db.mute.deleteMany(ofDiscussion);','',T)
r('mute per person',u,'userId: { equals: userId },\n','',T)
r('unmute per person',d,'userId: { equals: user?.id },\n','',T)
r('today',f,"time.isSame(now, 'day')","now.diff(time, 'hour') < 24",F)
r('yesterday',f,"now.subtract(1, 'day')","now.subtract(2, 'day')",F)
r('format',f,"'D MMM YYYY, HH:mm'","'DD MMM YYYY, HH:mm'",F)
r('fresh','src/features/activity/api/get-activity.ts','gcTime: 0,','',UI)
l='src/features/activity/components/activity-list.tsx'
r('past end',l,'meta.total > 0 && page > meta.totalPages','false',UI)
r('page addr',l,"searchParams.get('page') ??","null ??",UI)
r('no refresh','src/features/discussions/api/mute-discussion.ts','await queryClient.invalidateQueries','void (async () => {}) ; 0 && queryClient.invalidateQueries',UI)
r('nav admin only','src/components/layouts/dashboard-layout.tsx',"{ name: 'Activity',","checkAccess({ allowedRoles: [ROLES.ADMIN] }) && { name: 'Activity',",UI)
for name,file,new,t in M:
    p=pathlib.Path(file); old=p.read_text(); p.write_text(new)
    try: res=subprocess.run(['yarn','vitest','run',*t],capture_output=True,text=True,timeout=200)
    finally: p.write_text(old)
    print(name,'caught' if res.returncode else 'SURVIVED',flush=True)
EOF
python3 /tmp/mut.py; git diff --stat
````
<details><summary>result, 1616 chars</summary>

````
no record scussions.ts#0 caught
no record scussions.ts#1 caught
no record scussions.ts#2 caught
no record scussions.ts#3 caught
no record scussions.ts#4 caught
no record /comments.ts#0 caught
no record /comments.ts#1 caught
mute filter caught
order caught
size caught
visibility/team caught
edit always caught
draft edit caught
draft create caught
del activity caught
del mutes caught
mute per person caught
unmute per person SURVIVED
today caught
yesterday caught
format caught
fresh caught
past end caught
page addr caught
no refresh caught
nav admin only caught
 apps/react-vite/.eslintrc.cjs                      |   5 +
 apps/react-vite/src/app/router.tsx                 |   5 +
 .../src/components/layouts/dashboard-layout.tsx    |   3 +-
 apps/react-vite/src/config/paths.ts                |   4 +
 .../discussions/components/discussion-view.tsx     |   2 +
 apps/react-vite/src/testing/mocks/db.ts            |  12 ++
 .../src/testing/mocks/handlers/comments.ts         |   5 +
 .../src/testing/mocks/handlers/discussions.ts      | 128 ++++++++++++++++++---
 .../react-vite/src/testing/mocks/handlers/index.ts |   2 +
 apps/react-vite/src/testing/mocks/utils.ts         |  25 +++-
 apps/react-vite/src/types/api.ts                   |  19 +++
 apps/react-vite/src/utils/format.ts                |  12 +-
 specgraph/graph.json                               |  50 ++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/features/APP.json                  |   3 +-
 specgraph/nodes/policies/POL-CLOSED.json           |   2 +-
 16 files changed, 255 insertions(+), 24 deletions(-)
````
</details>

One mutation survived: if unmuting removed everyone's mute, no test would notice. I'm adding that test, then running the browser e2e suite.


**24. Bash** 
````
cat >> src/testing/mocks/handlers/__tests__/mute.test.ts <<'EOF'

test('unmuting leaves the mute of others', async () => {
  const { member, id } = await setup();
  const path = `/discussions/${id}/mute`;
  await call('PUT', path);
  await loginAsUser(member);
  await call('PUT', path);
  await call('DELETE', path);

  expect(await mutedIn(id)).toBe(false);
  expect(mutesOf(id)).toBe(1);
});
EOF
python3 - <<'EOF'
s=open('/tmp/mut.py').read().replace("for name,file,new,t in M:","for name,file,new,t in [m for m in M if m[0]=='unmute per person']:")
open('/tmp/mut2.py','w').write(s)
EOF
python3 /tmp/mut2.py; cat playwright.config.ts e2e/tests/smoke.spec.ts; ls -a . ; cat .env* | head -20
````
<details><summary>result, 5618 chars</summary>

````
unmute per person caught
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
  await page.waitForURL('/app/discussions');

  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(discussion.title);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(discussion.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .g
... [3118 more characters]
````
</details>

**25. Bash** 
````
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: {
      ...p.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
});
EOF
cat > e2e/tests/tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('activity and mute in the browser', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('b');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText(/created Summer party/)).toBeVisible();
  await expect(page.getByText(/^Today, \d\d:\d\d$/)).toBeVisible();
  await page.screenshot({ path: '/tmp/activity.png' });
  await page.getByRole('link', { name: 'Summer party' }).click();
  await page.getByRole('button', { name: 'Mute' }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.getByRole('link', { name: 'Activity' }).click();
  await expect(page.getByText('No Entries Found')).toBeVisible();
});
EOF
timeout 300 npx playwright test -c pw.tmp.config.ts 2>&1 | tail -30; git status --short
````
<details><summary>result, 2173 chars</summary>

````
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/tmp.spec.ts:3:1 › activity and mute in the browser
[1A[2K  4 passed (26.3s)
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-CLOSED.json
?? e2e/tests/tmp.spec.ts
?? pw.tmp.config.ts
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity-setup.ts
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? src/utils/__tests__/format-date.test.ts
?? ../../specgraph/nodes/api_contracts/API-ACTIVITY.json
?? ../../specgraph/nodes/api_contracts/API-MUTE.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-API.json
?? ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
?? ../../specgraph/nodes/behaviors/MUTE-API.json
?? ../../specgraph/nodes/behaviors/MUTE-UI.json
?? ../../specgraph/nodes/features/ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-ACTIVITY.json
?? ../../specgraph/nodes/policies/POL-MUTE.json
?? ../../specgraph/nodes/policies/POL-TIMES.json
````
</details>

**26. Read** 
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

**27. Bash** 
````
cd /work/bulletproof-react && rm apps/react-vite/pw.tmp.config.ts apps/react-vite/e2e/tests/tmp.spec.ts && ursus check --strict && ursus fmt --check; ursus affected --since HEAD | head -12; ursus show DISC-API-LIST; ursus context ACTIVITY-API ACTIVITY-UI MUTE-API MUTE-UI --checks | grep -E "^cd " | sort | uniq -c
````
<details><summary>result, 3920 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, POL-CLOSED, ACTIVITY, POL-ACTIVITY, POL-MUTE, POL-TIMES, API-ACTIVITY, API-MUTE, ACTIVITY-API, ACTIVITY-UI, MUTE-API, MUTE-UI
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED	A closed discussion does not change	binds 30 nodes
POL-ACTIVITY	Whatever is done in a discussion shows up in the activity	binds 30 nodes
POL-MUTE	A muted discussion does not make itself heard	binds 30 nodes
POL-TIMES	Times read Today, Yesterday or a date	binds 30 nodes
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.
--- links out:
implements	API-DISC-LIST	GET /discussions with search, sort and page
implements	DOM-DISC-LIST	Discussion list: matching, ordering and paging
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	DOM-DISC-LIST	Discussion list: matching, ordering and paging
contains	DISC	Find and pin discussions
depends_on	COUNT-LIST	Each row of the list shows its number of comments
depends_on	DISC-API-PIN	Pin API enforces the admin rule and the limit of 3
depends_on	DISC-SEARCH	Search box filters the list after typing pauses
depends_on	DISC-SORT	Sort select orders the list
depends_on	DRAFT-API	The mocked API keeps drafts private and publishes them
      1 cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
      1 cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx  # ACTIVITY-UI
      1 cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx -t 'all times'  # POL-TIMES
      1 cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx -t 'mute'  # MUTE-UI
      1 cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/confirm-actio
... [1420 more characters]
````
</details>

**28. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major): which actions count.** The request lists six types "so far" and also says whatever anybody does must show up. Pinning and unpinning fit no listed type. Added `discussion_pinned` / `discussion_unpinned` (POL-ACTIVITY).
- **Guess (major): drafts.** "Whatever anybody does" meets POL-DRAFT-PRIVATE. Draft create/edit are not recorded, not even for the author; publishing records `discussion_created`.
- **Guess (minor): "anywhere else where the app points out what is new".** I found no such place besides the new page. Wrote it as a rule for later ones (POL-MUTE).
- **Repo (minor):** the @mswjs/data db keeps its rows between tests of one file (`resetDb` only clears localStorage). Expected a clean db; two new tests counted rows of other tests. Scoped the assertions by id.
- **Repo (minor):** e2e needs the preinstalled Chromium path. Used a temporary Playwright config, removed afterwards.
- **Repo (minor, not changed):** `DELETE /comments/:id` does not check the team, so an admin of another team who knows an id can delete a comment. Such a deletion now shows up as "Former member deleted a comment on …". Older than this change.
EOF
cd /work/bulletproof-react/apps/react-vite && NO_COLOR=1 DEBUG_PRINT_LIMIT=1 yarn vitest run 2>&1 | grep -E "×|Tests |Test Files"; yarn check-types | tail -2; yarn lint | tail -2; cd ../.. && git add -A && git status --short | wc -l && git commit -q -F - <<'EOF'
Add team activity page, muting and Today/Yesterday times

Activity at /app/activity and GET /activity list what happened in the
team's discussions. PUT/DELETE /discussions/:id/mute silence a discussion
per person. All times read "Today, 14:05", "Yesterday, 14:05" or
"3 Mar 2026, 14:05".

Open decisions:
- pin and unpin are recorded as discussion_pinned/_unpinned; alternative: only the six listed types (POL-ACTIVITY)
- draft actions are not recorded, publishing records discussion_created; alternative: entries visible to the author (POL-ACTIVITY)
- no-op and refused requests, including an unchanged edit, record nothing (POL-ACTIVITY, ACTIVITY-API)
- muting is not recorded as activity (POL-ACTIVITY)
- unmuting brings back the entries made meanwhile; alternative: they stay hidden (POL-MUTE)
- muting works on closed discussions and own drafts (POL-CLOSED, MUTE-API)
- entries show the discussion's current title and the person's current name (API-ACTIVITY)
- wording of entries, empty state, past-the-end page, no cached activity between visits (ACTIVITY-UI)
- future days read as a date; today/yesterday are computed when drawn, not refreshed at midnight (POL-TIMES)
EOF
git log --stat --oneline -1 | tail -3; git status --short; ursus sync --code apps/react-vite/src; ursus check --strict
````
<details><summary>result, 432 chars</summary>

````
 Test Files  39 passed (39)
      Tests  157 passed (157)
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.44s.
$ eslint src --ignore-path .gitignore
Done in 12.94s.
37
 specgraph/nodes/policies/POL-MUTE.json             |  23 +++
 specgraph/nodes/policies/POL-TIMES.json            |  28 ++++
 37 files changed, 1292 insertions(+), 24 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

There's now an Activity page at `/app/activity` (with `GET /activity`), Mute and Unmute on each discussion's page, and the new time format everywhere. The mocked API and spec graph are updated to match, all in one commit.

**Decisions I made for you** (please overrule any you disagree with):
- **Pinning and unpinning** show up in the activity as two extra types, `discussion_pinned` and `discussion_unpinned`. Your list didn't include them, but you asked for everything anybody does.
- **Drafts** leave no trace, not even for their author, so nobody learns a draft exists. Publishing one appears as `discussion_created`.
- **Nothing changed, nothing listed:** refused requests, repeat clicks and edits that change nothing aren't recorded. Muting itself isn't either.
- **Unmuting** brings back the entries made while the discussion was muted. Closed discussions can be muted too.
- **Names and titles** in entries are the current ones, and people who left show as "Former member".
- **"Anywhere else the app points out what is new":** I found no such place besides Activity, so I wrote it into the graph as a rule for future ones.
- **Times:** "Today" and "Yesterday" don't update by themselves if a page stays open past midnight. Future times show as a date.

**Checks:**

| Check | Result |
|---|---|
| Unit and integration tests (`vitest`) | 157 of 157 pass |
| Type check and lint | clean |
| Playwright in Chromium | smoke, profile, login setup and a temporary activity/mute test passed |
| `ursus check --strict` and `ursus sync` | ok |

I also broke the new behaviour on purpose, one piece at a time, to make sure a test fails each time. One gap turned up (unmuting could have removed other people's mutes unnoticed), and I added a test for it.

**One older problem I found and didn't fix:** `DELETE /comments/:id` doesn't check the team, so an admin from another team who knows a comment's ID can delete it. That deletion would now appear as "Former member deleted a comment on …". It's worth a separate fix.

The work log is in `/work/handoff/worklog.md`.
