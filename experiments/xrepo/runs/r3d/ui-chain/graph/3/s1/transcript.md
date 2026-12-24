# 3 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 14806 chars</summary>

````
3c55fe5 Initial commit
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

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be mis
... [12306 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat apps/react-vite/package.json; cd apps/react-vite; git ls-files src e2e __mocks__ | head -200
````
<details><summary>result, 17406 chars</summary>

````
# Nodes

DISC [feature]: Find and pin discussions
  API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
  API-DISC-PIN [api_contract]: Pin and unpin endpoints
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
POL-DISC-CODE [policy]: Codebase conventions for the discussions work

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit crea
... [14906 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DISC POL-DISC-CODE DOM-DISC-LIST DOM-DISC-PIN API-DISC-LIST API-DISC-PIN DEC-DISC-URL DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-FRESH DISC-EMPTY DISC-PIN-UI DISC-LINK-LOGIN --checks | head -250; ursus new --help; cat specgraph/graph.json | head -60
````
<details><summary>result, 6744 chars</summary>

````
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts
  for DOM-DISC-LIST, API-DISC-LIST, DISC-API-LIST
  - call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1
  - a term like `.*` matches only literally
  - a term found only in a body does not match
  - surrounding spaces in q are ignored
  - newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders
  - a pinned discussion that is last in the sort comes first on page 1 and is absent when it does not match
  - total and totalPages count matches
  - another team's discussions never appear
  - equal titles are ordered newest first
  - two pinned discussions follow the chosen sort among themselves
  - a page past the end returns empty data with the true meta
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
  for DOM-DISC-PIN, API-DISC-PIN, DISC-API-PIN
  - admin pins and unpins and GET reflects it
  - fourth pin is 400 with `You can pin at most 3 discussions` and stays unpinned
  - re-pinning with 3 pinned succeeds
  - after unpinning or deleting one a new pin succeeds
  - another team's pins do not count
  - USER gets 403 for both methods
  - another team's discussion is 404
  - signed out is 401
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
  for DEC-DISC-URL
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts
  for DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
  for DISC-FRESH
  - with one shared queryClient / running app: load the list, edit a title via the update flow or useUpdateDiscussion, show the list again within 60 s and assert the new title
  - delete the only discussion on page 2 of a search and assert page 1 rows and no page parameter
  - create while sorted by title and assert it appears in place
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discu
... [4244 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,teams,users,auth}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 24511 chars</summary>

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
        },
      }) >= MAX_PINNED
    ) {

... [22011 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/{dialog.tsx,confirmation-dialog/confirmation-dialog.tsx} features/discussions/components/*.tsx features/discussions/api/{create,delete,get,update,pin}*.ts
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (39.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/7ac4ef88-5fd5-4a69-be36-c4c623c5c6f9/tool-results/b5e58k26w.txt

Preview (start and end):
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

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
[… 37.3KB omitted …]
  mutationConfig,
}: UseUpdateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (data, ...args) => {
      // every list, and with the same prefix the discussion itself
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(data, ...args);
    },
    ...restConfig,
    mutationFn: updateDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const pinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/pin`);
};

type UsePinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: pinDiscussion,
  });
};
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/*.tsx features/comments/api/create-comment.ts features/users/components/*.tsx features/auth/components/{login,register}-form.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/router.tsx; grep -rnE "<(Dialog|Drawer|FormDrawer|Form)\b" --include=*.tsx . | grep -v stories
````
<details><summary>result, 25823 chars</summary>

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
... [23323 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/{test-utils,data-generators}.ts* testing/setup-tests.ts app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions.test.tsx,discussion.test.tsx} testing/mocks/handlers/__tests__/discussions-pin.test.ts components/ui/form/__tests__/form.test.tsx components/ui/drawer/__tests__/drawer.test.tsx lib/api-client.ts components/layouts/dashboard-layout.tsx app/routes/app/{dashboard,profile,users,root}.tsx; cat ../vite.config.ts
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/7ac4ef88-5fd5-4a69-be36-c4c623c5c6f9/tool-results/bzlfoqomy.txt

Preview (start and end):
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
[… 31.3KB omitted …]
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
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/7ac4ef88-5fd5-4a69-be36-c4c623c5c6f9/tool-results/b5e58k26w.txt"
}
````
<details><summary>result, 46310 chars</summary>

````
1	import * as React from 'react';
2	
3	import { useDisclosure } from '@/hooks/use-disclosure';
4	
5	import { Button } from '../button';
6	import {
7	  Drawer,
8	  DrawerClose,
9	  DrawerContent,
10	  DrawerFooter,
11	  DrawerHeader,
12	  DrawerTrigger,
13	  DrawerTitle,
14	} from '../drawer';
15	
16	type FormDrawerProps = {
17	  isDone: boolean;
18	  triggerButton: React.ReactElement;
19	  submitButton: React.ReactElement;
20	  title: string;
21	  children: React.ReactNode;
22	};
23	
24	export const FormDrawer = ({
25	  title,
26	  children,
27	  isDone,
28	  triggerButton,
29	  submitButton,
30	}: FormDrawerProps) => {
31	  const { close, open, isOpen } = useDisclosure();
32	
33	  React.useEffect(() => {
34	    if (isDone) {
35	      close();
36	    }
37	  }, [isDone, close]);
38	
39	  return (
40	    <Drawer
41	      open={isOpen}
42	      onOpenChange={(isOpen) => {
43	        if (!isOpen) {
44	          close();
45	        } else {
46	          open();
47	        }
48	      }}
49	    >
50	      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
51	      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
52	        <div className="flex flex-col">
53	          <DrawerHeader>
54	            <DrawerTitle>{title}</DrawerTitle>
55	          </DrawerHeader>
56	          <div>{children}</div>
57	        </div>
58	        <DrawerFooter>
59	          <DrawerClose asChild>
60	            <Button variant="outline" type="submit">
61	              Close
62	            </Button>
63	          </DrawerClose>
64	          {submitButton}
65	        </DrawerFooter>
66	      </DrawerContent>
67	    </Drawer>
68	  );
69	};
70	import { zodResolver } from '@hookform/resolvers/zod';
71	import * as LabelPrimitive from '@radix-ui/react-label';
72	import { Slot } from '@radix-ui/react-slot';
73	import * as React from 'react';
74	import {
75	  Controller,
76	  ControllerProps,
77	  FieldPath,
78	  FieldValues,
79	  FormProvider,
80	  SubmitHandler,
81	  UseFormProps,
82	  UseFormReturn,
83	  useForm,
84	  useFormContext,
85	} from 'react-hook-form';
86	import { ZodType, z } from 'zod';
87	
88	import { cn } from '@/utils/cn';
89	
90	import { Label } from './label';
91	
92	type FormFieldContextValue<
93	  TFieldValues extends FieldValues = FieldValues,
94	  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
95	> = {
96	  name: TName;
97	};
98	
99	const FormFieldContext = React.createContext<FormFieldContextValue>(
100	  {} as F
... [43810 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/7ac4ef88-5fd5-4a69-be36-c4c623c5c6f9/tool-results/bzlfoqomy.txt"
}
````
<details><summary>result, 39157 chars</summary>

````
1	import { useQueryClient } from '@tanstack/react-query';
2	import {
3	  render as rtlRender,
4	  screen,
5	  waitForElementToBeRemoved,
6	} from '@testing-library/react';
7	import userEvent from '@testing-library/user-event';
8	import Cookies from 'js-cookie';
9	import { useState } from 'react';
10	import { RouterProvider, createMemoryRouter } from 'react-router';
11	
12	import { AppProvider } from '@/app/provider';
13	
14	import {
15	  createDiscussion as generateDiscussion,
16	  createUser as generateUser,
17	} from './data-generators';
18	import { db } from './mocks/db';
19	import { AUTH_COOKIE, authenticate, hash } from './mocks/utils';
20	
21	export const createUser = async (userProperties?: any) => {
22	  const user = generateUser(userProperties) as any;
23	  await db.user.create({ ...user, password: hash(user.password) });
24	  return user;
25	};
26	
27	export const createDiscussion = async (discussionProperties?: any) => {
28	  const discussion = generateDiscussion(discussionProperties);
29	  const res = await db.discussion.create(discussion);
30	  return res;
31	};
32	
33	export const loginAsUser = async (user: any) => {
34	  const authUser = await authenticate(user);
35	  Cookies.set(AUTH_COOKIE, authUser.jwt);
36	  return authUser;
37	};
38	
39	export const waitForLoadingToFinish = () =>
40	  waitForElementToBeRemoved(
41	    () => [
42	      ...screen.queryAllByTestId(/loading/i),
43	      ...screen.queryAllByText(/loading/i),
44	    ],
45	    { timeout: 4000 },
46	  );
47	
48	const initializeUser = async (user: any) => {
49	  if (typeof user === 'undefined') {
50	    const newUser = await createUser();
51	    return loginAsUser(newUser);
52	  } else if (user) {
53	    return loginAsUser(user);
54	  } else {
55	    return null;
56	  }
57	};
58	
59	export const renderApp = async (
60	  ui: any,
61	  {
62	    user,
63	    url = '/',
64	    path = '/',
65	    // a route loader factory, such as the `clientLoader` of a route module
66	    clientLoader,
67	    routes = [],
68	    ...renderOptions
69	  }: Record<string, any> = {},
70	) => {
71	  // if you want to render the app unauthenticated then pass "null" as the user
72	  const initializedUser = await initializeUser(user);
73	
74	  let router!: ReturnType<typeof createMemoryRouter>;
75	
76	  // the loader needs the query client of the app, so the router is created inside
77	  const Router = () => {
78	    const queryClient = useQueryClient();
79	    const [memoryRouter] = useState(() =>
80	     
... [36657 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus context DISC-SEARCH DISC-SORT DISC-LINKS DISC-PIN-UI DISC-FRESH DISC-EMPTY --rule-titles; cat /opt/ursus/docs/constraints.md | head -60; cat apps/react-vite/e2e/tests/*.ts; ls apps/react-vite/.husky .husky; cat apps/react-vite/.eslintrc*
````
<details><summary>result, 21784 chars</summary>

````
# DISC-SEARCH [behavior]: Search box filters the list after typing pauses

When the user types in the search box above the list and pauses for 300 ms, the address gets q and page 1, and the list shows the discussions the API returns for it.
- A text or search input with a visible label exactly `Search discussions`.
- No request is made per keystroke: typing a word without pausing produces one list request, for the whole word. Decided for the owner: the pause is 300 ms.
- The term is trimmed for q; a whitespace-only box means no q.
- Decided for the owner: a change of search replaces the history entry, so Back does not step through partial terms.
- The box keeps focus and the typed text while results load (the list's loading spinner must not unmount it). The app's own address updates never overwrite what is being typed, including a trailing space. When the address changes otherwise (Back, a link, opening a shared link, the Discussions nav link) the box shows that q.
- A pause still pending when the user leaves the page is dropped: it must not navigate back.
- A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.
- In the app the route clientLoader fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window: build each new address from the latest requested one, not only from the committed one.

Rules: the shared ones, DOM-DISC-LIST
In: DISC
Depends on: DISC-API-LIST

# DISC-SORT [behavior]: Sort select orders the list

When the user picks an option in the `Sort by` select, the address gets that sort and page 1, and the list shows the API's order for it.
- A native <select> whose accessible name is exactly `Sort by`, with options in this order: `Newest first` (value newest, default), `Oldest first` (oldest), `Title A–Z` (title; the dash is U+2013 en dash). It shows the sort of the address.
- Associate the label with `<label htmlFor>` beside the select; do not wrap the select in the label and do not use the form `Select` component in src/components/ui/form (it wraps, and needs react-hook-form). A wrapping label would include the option text `Title A–Z`, so the e2e getByLabel('Title') would match twice.
- Changing sort keeps q; choosing `Newest first` removes `sort`.

Rules: the shared ones, DOM-DISC-LIST
In: DISC
Depends on: DISC-API-LIST

# DISC-LINKS [behavior]: A shared address opens the s
... [19284 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/{auth,react-query,authorization}.tsx src/lib/react-query.ts 2>/dev/null; cat src/app/provider.tsx src/components/ui/form/{form.stories,index}.ts* ; cat .storybook/preview.* ; grep -rn "type: 'success'" src --include=*.tsx | grep -v stories; grep -n root ../../specgraph/graph.json; ursus show POL-DISC-CODE | tail -8; ursus show DISC DISC-API-WRITE; node -e 'console.log(require("@playwright/test/package.json").version)'
````
<details><summary>result, 12866 chars</summary>

````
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

export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
  configureAuth(authConfig);

export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
      />
    );
  }

  return children;
};
import * as React from 'react';

import { Comment, User } from '@/types/api';

import { 
... [10366 more characters]
````
</details>

I've read the code and the graph. Next I'm writing the new behaviour into the spec graph, then I'll implement it.


**12. Bash** 
````
cd /work/bulletproof-react
cat > /work/handoff/worklog.md <<'EOF'
# Work log
- (minor) Graph has no root node and only one feature (DISC), but the request has product-wide rules ("every form", "whatever we add"). Wanted a place to bind them. Added feature APP, made it root, moved POL-DISC-CODE to it.
EOF
set -e
A=apps/react-vite
T="cd $A && yarn vitest run"
ursus new feature APP --title "Team discussion app" --description "The product in apps/react-vite: teams, discussions, comments, users and profiles, with the mocked API that stands in for the backend." --link contains:DISC --link contains:DRAFT --link contains:FORMS
ursus new feature DRAFT --parent APP --title "Discussion drafts" --description "Preparing a discussion privately and publishing it later." 2>/dev/null || ursus new feature DRAFT --title "Discussion drafts" --description "Preparing a discussion privately and publishing it later."
ursus new feature FORMS --title "Forms" --description "How forms that can be closed treat what has been typed."
ursus root APP
ursus unlink POL-DISC-CODE constrains DISC
ursus link POL-DISC-CODE constrains APP

ursus new policy POL-DRAFT-PRIVATE --severity hard --title "An unpublished draft is known to its author alone" \
 --statement "Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds every answer, page, list, count and message, those added later too, and also what a browser still holds after the author signs out. Whoever tries the address of another person's draft, by any method, gets the same answer as for a discussion that does not exist." \
 --rationale "People write drafts about delicate matters." --link constrains:APP \
 --verification "$T src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts src/lib/__tests__/sign-out.test.tsx" \
 --assert "another admin and a member see no other person's draft in list, search or any sort, and total and totalPages do not count it" \
 --assert "GET, PATCH, DELETE, publish, pin, unpin and commenting on another's draft answer exactly as for an unknown id and change nothing" \
 --assert "after signing out, the next user on the same page does not see the previous user's cached drafts"

ursus new policy POL-NO-SUCCESS-MSG --severity hard --title "No new success messages" \
 --statement "Whatever is added raises no message that something has worked: people can see it. Messages about errors are fine. The only success messages are those of these actions, where they already are: Submit in Create Discussion (Discussion Created), Update Discussion (also when it edits a draft), Delete Discussion, Pin, Unpin, Create Comment, Delete Comment, Delete User, Update Profile. An exception covers that one action only, not another one that does something similar." \
 --rationale "The messages annoy people, because they can see the result anyway." --link constrains:APP \
 --verification "$T src/
... [7503 more characters]
````
<details><summary>result, 2416 chars</summary>

````
created nodes/features/APP.json
note: APP contains DRAFT: there is no node DRAFT yet. Create it, or `ursus unlink APP contains DRAFT`; until then `ursus check` fails
note: APP contains FORMS: there is no node FORMS yet. Create it, or `ursus unlink APP contains FORMS`; until then `ursus check` fails
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
APP is now the root
unlinked
linked
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-NO-SUCCESS-MSG.json
created nodes/policies/POL-FORM-DISCARD.json
created nodes/behaviors/FORM-DISCARD.json
note: FORM-DISCARD depends_on DRAFT-UI: there is no node DRAFT-UI yet. Create it, or `ursus unlink FORM-DISCARD depends_on DRAFT-UI`; until then `ursus check` fails
created nodes/domains/DOM-DRAFT.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.
--- links out:
implements	API-DISC-LIST	GET /discussions with search, sort and page
# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.
--- links out:
depends_on	DISC-API-LIST	List API searches, sorts and pages the team's discussions
# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited or deleted, the list next shown (any search, sort or page) reflects it.
- `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed or outdated link.
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/e.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)>=1, (p,old)
    s=s.replace(old,new,count)
    open(p,'w').write(s)
h='src/testing/mocks/handlers/discussions.ts'
sub(h,"""type DiscussionBody = {
  title: string;
  body: string;
};""","""type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
};""")
sub(h,"""const setPinned""","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const setPinned""")
sub(h,"""    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
""","""    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
    const where = { id: { equals: discussionId } };
""")
# list
sub(h,"""        .filter((discussion) => discussion.title""","""        // before anything is counted
        .filter((discussion) => isVisibleTo(user, discussion))
        .filter((discussion) => discussion.title""")
# get
s=open(h).read()
a=s.index("        const discussion = db.discussion.findFirst({\n          where: {")
b=s.index("        const result = {\n          ...discussion,")
s=s[:a]+"""        const discussion = findVisibleDiscussion(user, discussionId);

        if (!discussion) {
          return notFound();
        }

"""+s[b:]
open(h,'w').write(s)
# post
sub(h,"""        ...pickWritableFields(data),
      });""","""        ...pickWritableFields(data),
        draft: data.draft === true,
      });""")
# patch
sub(h,"""        requireAdmin(user);
        const result = db.discussion.update({
          where: {
            teamId: {
              equals: user?.teamId,
            },
            id: {
              equals: discussionId,
            },
          },""","""        requireAdmin(user);
        if (!findVisibleDiscussion(user, discussionId)) {
          return notFound();
        }
        const result = db.discussion.update({
          where: {
            id: {
              equals: discussionId,
            },
          },""")
sub(h,"""        requireAdmin(user);
        const result = db.discussion.delete({""","""        requireAdmin(user);
        if (!findVisibleDiscussion(user, discussionId)) {
          return notFound();
        }
        const result = db.discussion.delete({""")
sub(h,"""  http.put(
    `${env.API_URL}/discussions/:discussionId/pin`,""","""  http.put(
    `${env.API_URL}/discussions/:discussionId/publish`,
    async ({ cookies, params }) => {
      awai
... [15918 more characters]
````
<details><summary>result, 19 chars</summary>

````
main.ts
preview.tsx
````
</details>

**14. Bash** 
````
python3 -I - <<'EOF'
p='.storybook/preview.tsx'
s=open(p).read()
s=s.replace("import { BrowserRouter as Router } from 'react-router';","import { createMemoryRouter } from 'react-router';\nimport { RouterProvider } from 'react-router/dom';")
s=s.replace("""  (Story) => (
    <Router>
      <Story />
    </Router>
  ),""","""  // a data router: closable forms block navigation while they have changes
  (Story) => (
    <RouterProvider
      router={createMemoryRouter([{ path: '*', element: <Story /> }])}
    />
  ),""")
open(p,'w').write(s)
EOF
echo "- (minor) Storybook's preview wraps stories in BrowserRouter; useBlocker (needed to ask on Back) requires a data router, so the FormDrawer story would have thrown. Changed the decorator to createMemoryRouter." >> /work/handoff/worklog.md
mkdir -p src/app/routes/app/__tests__
cat > src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const commentCount = () => db.comment.count();

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  await loginAsUser(author);
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  return { author, add };
};

const notFound = { status: 404, body: { message: 'Discussion not found' } };

test('POST creates a draft only for draft: true, and every answer says so', async () => {
  await setup();
  const post = (extra: object) =>
    request('POST', '/discussions', { title: 't', body: 'b', ...extra });

  const draft = await post({ draft: true });
  expect(draft.body.draft).toBe(true);
  expect((await post({})).body.draft).toBe(false);
  expect((await post({ draft: 'true' })).body.draft).toBe(false);

  const { id } = draft.body;
  expect((await request('GET', `/discussions/${id}`)).body.data.draft).toBe(
    true,
  );
  const list = await request('GET', '/discussions');
  expect(list.body.data.map((d: any) => typeof d.draft)).toEqual([
    'boolean',
    'boolean',
    'boolean',
  ]);
});

test('PATCH edits a draft but cannot change whether it is one', async () => {
  const { add } = await setup();
  const draft = await add({ draft: true });
  const published = await add();

  const edited = await request('PATCH', `/discussions/${draft.id}`, {
    title: 'new',
    draft: false,
  });
  expect(edited.body).toMatchObject({ title: 'new', draft
... [16392 more characters]
````
<details><summary>result (error), 5796 chars</summary>

````
Exit code 1
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx 30ms
src/components/ui/form/__tests__/form-drawer.test.tsx 15ms
src/components/ui/form/discard-guard.tsx 4ms
src/lib/__tests__/sign-out.test.tsx 3ms
      type="button"
    >
      <span
        class="mx-2"
      >
        Keep editing
      </span>
    </button>
    <button
      class="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-destructive text-destructive-foreground shadow-sm hover:bg-destructive/90 h-9 px-4 py-2"
      type="button"
    >
      <span
        class="mx-2"
      >
        Discard
      </span>
    </button>
  </div>
  <button
    class="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-accent data-[state=open]:text-muted-foreground"
    type="button"
  >
    <svg
      class="size-4"
      fill="none"
      height="15"
      viewBox="0 0 15 15"
      width="15"
      xmlns="http://www.w3.org/2000/svg"
    >
      <path
        clip-rule="evenodd"
        d="M11.7816 4.03157C12.0062 3.80702 12.0062 3.44295 11.7816 3.2184C11.5571 2.99385 11.193 2.99385 10.9685 3.2184L7.50005 6.68682L4.03164 3.2184C3.80708 2.99385 3.44301 2.99385 3.21846 3.2184C2.99391 3.44295 2.99391 3.80702 3.21846 4.03157L6.68688 7.49999L3.21846 10.9684C2.99391 11.193 2.99391 11.557 3.21846 11.7816C3.44301 12.0061 3.80708 12.0061 4.03164 11.7816L7.50005 8.31316L10.9685 11.7816C11.193 12.0061 11.5571 12.0061 11.7816 11.7816C12.0062 11.557 12.0062 11.193 11.7816 10.9684L8.31322 7.49999L11.7816 4.03157Z"
        fill="currentColor"
        fill-rule="evenodd"
      />
    </svg>
    <span
      class="sr-only"
    >
      Close
    </span>
  </button>
</div>

 ❯ src/components/ui/form/__tests__/form-drawer.test.tsx:124:22
    122|   await userEvent.keyboard('{Escape}');
    123| 
    124|   expect(question()).toBeNull();
       |                      ^
    125|   await waitFor(() => expect(form()).toBeNull());
    126| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx > Submit publishes at once
AssertionError: expected true to be false // Object.is equality

- Expected
+ Receiv
... [3296 more characters]
````
</details>

**15. Bash** 
````
cat > src/components/ui/form/__tests__/tmp.test.tsx <<'EOF'
import { useForm } from 'react-hook-form';

import { rtlRender, screen, userEvent } from '@/testing/test-utils';

test('dbg', async () => {
  let f: any;
  const C = () => {
    f = useForm();
    const d = f.formState.isDirty;
    return <input aria-label="t" {...f.register('title')} data-d={String(d)} />;
  };
  rtlRender(<C />);
  console.log(JSON.stringify(f.control._defaultValues));
  await userEvent.type(screen.getByLabelText('t'), 'a{Backspace}');
  console.log(
    JSON.stringify(f.control._defaultValues),
    JSON.stringify(f.getValues()),
    f.formState.isDirty,
    screen.getByLabelText('t').getAttribute('data-d'),
  );
});
EOF
yarn -s vitest run tmp.test 2>&1 | grep -v '^$' | head -20; grep '"version"' node_modules/react-hook-form/package.json ../../node_modules/react-hook-form/package.json 2>/dev/null
````
<details><summary>result (error), 575 chars</summary>

````
Exit code 2
WebSocket server error: Port is already in use
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stdout | src/components/ui/form/__tests__/tmp.test.tsx > dbg
{}
stdout | src/components/ui/form/__tests__/tmp.test.tsx > dbg
{} {"title":""} true true
 ✓ src/components/ui/form/__tests__/tmp.test.tsx  (1 test) 57ms
 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  17:33:53
   Duration  1.63s (transform 279ms, setup 483ms, collect 422ms, tests 57ms, environment 274ms, prepare 54ms)
node_modules/react-hook-form/package.json:  "version": "7.51.3",
````
</details>

**16. Bash** 
````
rm src/components/ui/form/__tests__/tmp.test.tsx && cat >> /work/handoff/worklog.md <<'EOF'
- (minor) react-hook-form 7.51 keeps formState.isDirty true after typed text is removed again in forms without defaultValues (Create Discussion). Confirmed with a throwaway test; Form compares the values with the opening ones itself.
EOF
python3 -I - <<'EOF'
def sub(p,o,n):
    s=open(p).read(); assert o in s,(p,o); open(p,'w').write(s.replace(o,n,1))
f='src/components/ui/form/form.tsx'
s=open(f).read()
a=s.index("  const { isDirty } = form.formState;"); b=s.index("  return (\n    <FormProvider")
s=s[:a]+"""
  React.useEffect(() => {
    if (!drawer) return;
    // not formState.isDirty: without defaultValues it stays true after the
    // typed text has been removed again
    const subscription = form.watch(() => {
      const values: Record<string, unknown> = form.getValues();
      const initial: Record<string, unknown> =
        form.formState.defaultValues ?? {};
      drawer.setDirty(
        Object.keys(values).some(
          (key) => (values[key] || '') !== (initial[key] || ''),
        ),
      );
    });
    return () => {
      subscription.unsubscribe();
      drawer.setDirty(false);
    };
  }, [drawer, form]);
"""+s[b:]
open(f,'w').write(s)
sub('src/features/discussions/components/discussions-list.tsx',"""  draft ? null : <PinDiscussion""","""  draft ? <></> : <PinDiscussion""")
sub('src/lib/__tests__/sign-out.test.tsx',"client.setQueryData(key, { title: 'secret draft' }));","client.setQueryData<object>(key, { title: 'secret draft' }));")
p='src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx'
s=open(p).read()
s=s.replace("db.discussion.getAll()[0].draft","db.discussion.getAll().at(-1)?.draft")
import re
s=s.replace("expect(within(row).queryByRole('button', { name: 'Pin' })).toBeNull();","expect(\n      within(row).queryByRole('button', { name: 'Pin' }),\n    ).not.toBeInTheDocument();")
s=s.replace("expect(within(row).queryByText('Draft')).toBeNull();","expect(within(row).queryByText('Draft')).not.toBeInTheDocument();")
s=s.replace("expect(screen.queryByText('Comments:')).toBeNull();","expect(screen.queryByText('Comments:')).not.toBeInTheDocument();")
s=s.replace("expect(screen.queryByRole('button', { name: 'Publish' })).toBeNull();","expect(\n      screen.queryByRole('button', { name: 'Publish' }),\n    ).not.toBeInTheDocument();")
open(p,'w').write(s)
p='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(p).read()
s=s.replace("""  rtlRender(<RouterProvider router={router} />);
  await userEvent.click(screen.getByRole('button', { name: 'Open' }));
  return router;""","""  const view = rtlRender(<RouterProvider router={router} />);
  await userEvent.click(screen.getByRole('button', { name: 'Open' }));
  return { ...view, router };""")
s=s.replace("const router = await renderDrawer();","const { router } = await renderDrawer();")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged;
... [144 more characters]
````
<details><summary>result, 3856 chars</summary>

````
src/lib/__tests__/sign-out.test.tsx 4ms
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to FocusScope inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
Warning: An update to FocusScope inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to FocusScope inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
Warning: An update to FocusScope inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to Presence inside a test was not wrapped in act(...).
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
 Test Files  27 passed (27)
      Tests  103 passed (103)
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.stories.tsx
 M src/components/ui/form/form.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/components/update-profile.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-D
... [1356 more characters]
````
</details>

Tests, types and lint pass. Next I'm checking in a real browser, since jsdom can't vouch for Enter-key submission or stacked dialogs.


**17. Bash** 
````
cat playwright.config.ts; ls .env*; cat .env .env.example 2>/dev/null; git check-ignore -v .env mocked-db.json; ls mocked-db.json; npm ls -g --depth=0 2>/dev/null | grep -i playwright
````
<details><summary>result, 2037 chars</summary>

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
.env
.env.example
.env.example-e2e
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueapps/react-vite/.gitignore:27:.env	.env
apps/react-vite/.gitignore:39:mocked-db.json	mocked-db.json
ls: cannot access 'mocked-db.json': No such file or directory
├── playwright@1.63.0 -> ./../../node-tools/node_modules/playwright
````
</details>

**18. Bash** 
````
(yarn dev --port 3000 > /tmp/dev.log 2>&1 &) && sleep 4 && cat > /tmp/b.cjs <<'EOF'
const { chromium } = require('/work/bulletproof-react/apps/react-vite/node_modules/@playwright/test');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }).catch(()=>chromium.launch());
  const p = await b.newPage(); const errs=[];
  p.on('pageerror', e=>errs.push(e.message));
  p.on('console', m=>{ if(m.type()==='error'||m.type()==='warning') errs.push(m.text().slice(0,160)) });
  await p.goto('http://localhost:3000/auth/register');
  for (const [l,v] of [['First Name','A'],['Last Name','B'],['Email Address','a@b.co'],['Password','secret1'],['Team Name','T']]) await p.getByLabel(l).fill(v);
  await p.getByRole('button',{name:'Register'}).click(); await p.waitForURL('**/app');
  await p.getByRole('link',{name:'Discussions'}).click(); await p.waitForURL('**/discussions');
  const q = p.getByRole('dialog',{name:'Discard changes?'});
  const open = async()=>{await p.getByRole('button',{name:'Create Discussion'}).click(); await p.getByLabel('Title').fill('Delicate');};
  const d = p.getByRole('dialog',{name:'Create Discussion'});
  await open();
  for (const [n,f] of [['escape',()=>p.keyboard.press('Escape')],['overlay',()=>p.mouse.click(50,300)],['x',()=>d.locator('button:has(svg):has-text("Close")').last().click()],['close',()=>d.getByRole('button',{name:'Close'}).first().click()],['back',()=>p.goBack()]]) {
    await f(); await q.waitFor({timeout:3000});
    if(n==='overlay') await p.mouse.click(50,100); else if(n==='escape') await p.keyboard.press('Escape'); else await q.getByRole('button',{name:'Keep editing'}).click();
    await q.waitFor({state:'detached'}); console.log(n,'kept', await p.getByLabel('Title').inputValue(), p.url().split('3000')[1]);
  }
  await p.getByLabel('Body').fill('secret body'); await p.getByLabel('Title').press('Enter');
  await d.waitFor({state:'detached'});
  await p.getByRole('row',{name:/Delicate Draft/}).waitFor(); console.log('enter saved draft');
  await p.getByRole('link',{name:'View'}).click();
  await p.getByRole('button',{name:'Publish'}).click(); await p.getByText('Comments:').waitFor(); console.log('published');
  await p.getByRole('button',{name:'Create Comment'}).click(); await p.getByLabel('Body').fill('zz');
  await p.goBack(); await q.waitFor(); await q.getByRole('button',{name:'Discard'}).click();
  await p.waitForURL('**/app/discussions'); console.log('back+discard left page');
  await open(); await p.keyboard.press('Escape'); await q.getByRole('button',{name:'Discard'}).click(); await d.waitFor({state:'detached'});
  await p.getByRole('button',{name:'Create Discussion'}).click(); console.log('reopened empty', JSON.stringify(await p.getByLabel('Title').inputValue()));
  await p.getByLabel('Title').click(); await p.keyboard.press('Escape'); await d.waitFor({state:'detached'}); console.log('pointer-events', await p.evaluate(()=>getComputedStyle(document.body).pointerEvents));

... [151 more characters]
````
<details><summary>result (error), 331 chars</summary>

````
Exit code 1
escape kept Delicate /app/discussions
overlay kept Delicate /app/discussions
x kept Delicate /app/discussions
close kept Delicate /app/discussions
back kept Delicate /app/discussions
locator.waitFor: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('row', { name: /Delicate Draft/ }) to be visible[22m
````
</details>

**19. Bash** 
````
sed -i 's#/Delicate Draft/#/Delicate\\s*Draft/#' /tmp/b.cjs && timeout 100 node /tmp/b.cjs
````
<details><summary>result, 12156 chars</summary>

````
escape kept Delicate /app/discussions
overlay kept Delicate /app/discussions
x kept Delicate /app/discussions
close kept Delicate /app/discussions
back kept Delicate /app/discussions
enter saved draft
published
back+discard left page
reopened empty ""
pointer-events auto
Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /node_modules/.vite/deps/WIIHGP5G-3FLUPEKX.js?v=6fa71320

If you still wish to
No `HydrateFallback` element provided to render during initial hydration
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/app/routes/auth/register.tsx

If you still wish to intercept this unhandl
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/layouts/auth-layout.tsx

If you still wish to intercept this u
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/features/auth/components/register-form.tsx

If you still wish to intercep
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/features/teams/api/get-teams.ts

If you still wish to intercept this unha
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/index.ts

If you still wish to intercept this unhandle
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/form.tsx

If you still wish to intercept this unhandle
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/input.tsx

If you still wish to intercept this unhandl
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/select.tsx

If you still wish to intercept this unhand
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/textarea.tsx

If you still wish to intercept this unha
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/form-drawer.tsx

If you still wish to intercept this u
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/label.tsx

If you still wish to intercept this unhandl
[MSW] Warning: intercepted a request without a matching request handler:

  • GET /src/components/ui/form/switch.tsx

If you still wish to intercept this unhand
[MS
... [9656 more characters]
````
</details>

The browser run behaved as intended. Now the repository's e2e tests, using the preinstalled Chromium through a temporary config.


**20. Bash** 
````
printf "import base from './playwright.config';\nexport default { ...base, reporter: 'line', projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })) };\n" > tmp-pw.config.ts && timeout 150 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | grep -v MSW | tail -30; git status --short | grep -v -E "src/|specgraph|storybook"
````
<details><summary>result, 276 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (25.1s)
?? tmp-pw.config.ts
````
</details>

**21. Bash** 
````
rm tmp-pw.config.ts && pkill -f "vite --port 3000"; cat > /tmp/m.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts';C='src/testing/mocks/handlers/comments.ts';V='src/testing/mocks/discussion-visibility.ts'
T1='discussions-drafts.test';FD='form-drawer.test'
fd='src/components/ui/form/form-drawer.tsx';g='src/components/ui/form/discard-guard.tsx'
M=[(H,".filter((discussion) => isVisibleTo(user, discussion))","",T1),
(V,"discussion && isVisibleTo(user, discussion)","discussion",T1),
(H,"data.draft === true","!!data.draft",T1),
(H,"  ...(body !== undefined && { body }),","  ...(body !== undefined && { body }),\n  ...arguments[0],",T1),
(H,"data: { draft: false, createdAt: Date.now() }","data: { draft: false }",T1),
(H,"if (!discussion.draft) {","if (false) {",T1),
(H,"""        if (user?.role !== 'ADMIN') {
          return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
        }
        const discussionId""","""        const discussionId""",T1),
(H,"if (pinned && discussion.draft)","if (false)",T1),
(C,"if (discussion.draft)","if (false)",T1),
(C,"if (!discussion) {","if (false) {",T1),
('src/lib/auth.tsx',"queryClient.removeQueries(","void (",'sign-out'),
('src/features/discussions/components/discussions-list.tsx',"draft ? <></> :","",T1),
('src/features/discussions/components/discussions-list.tsx',"{draft && (","{false && (",T1),
('src/features/discussions/components/create-discussion.tsx',"if (data.draft) return;","",T1),
('src/app/routes/app/discussions/discussion.tsx',"{!discussion.draft && (","{true && (",T1),
('src/features/discussions/api/publish-discussion.ts',"queryClient.invalidateQueries(","void (",T1),
(fd,"} else if (isDirty.current) {","} else if (false) {",'discard'),
(fd,"if (isDone && isSent.current)","if (isDone)",FD),
(fd,"disabled={isPending}","",FD),
(g,"window.addEventListener('beforeunload', warn);","",FD),
(g,"!!isDirty.current &&","false &&",FD),
('src/components/ui/form/form.tsx',"(values[key] || '') !== (initial[key] || '')","values[key] !== initial[key]",FD),
]
for p,o,n,t in M:
    s=open(p).read(); assert o in s,(p,o)
    open(p,'w').write(s.replace(o,n,1))
    r=subprocess.run(['yarn','-s','vitest','run',t],capture_output=True,text=True,timeout=120)
    open(p,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',p.split('/')[-1],o[:50].strip(),flush=True)
EOF
timeout 560 python3 -I /tmp/m.py; git status --short | wc -l
````
<details><summary>result, 1180 chars</summary>

````
caught discussions.ts .filter((discussion) => isVisibleTo(user, discussi
caught discussion-visibility.ts discussion && isVisibleTo(user, discussion)
caught discussions.ts data.draft === true
caught discussions.ts ...(body !== undefined && { body }),
caught discussions.ts data: { draft: false, createdAt: Date.now() }
caught discussions.ts if (!discussion.draft) {
caught discussions.ts if (user?.role !== 'ADMIN') {
          re
caught discussions.ts if (pinned && discussion.draft)
caught comments.ts if (discussion.draft)
caught comments.ts if (!discussion) {
caught auth.tsx queryClient.removeQueries(
caught discussions-list.tsx draft ? <></> :
caught discussions-list.tsx {draft && (
caught create-discussion.tsx if (data.draft) return;
caught discussion.tsx {!discussion.draft && (
caught publish-discussion.ts queryClient.invalidateQueries(
caught form-drawer.tsx } else if (isDirty.current) {
caught form-drawer.tsx if (isDone && isSent.current)
caught form-drawer.tsx disabled={isPending}
caught discard-guard.tsx window.addEventListener('beforeunload', warn);
caught discard-guard.tsx !!isDirty.current &&
caught form.tsx (values[key] || '') !== (initial[key] || '')
46
````
</details>

**22. Bash** 
````
H=src/testing/mocks/handlers/discussions.ts; cp $H /tmp/h.bak; sed -i 's/data: pickWritableFields(data),/data,/' $H; yarn -s vitest run discussions-drafts.test.ts 2>&1 | grep -E "✓|×|Tests " | tail -4; cp /tmp/h.bak $H; cd ../..; ursus affected --since HEAD; ursus context DOM-DRAFT API-DRAFT DRAFT-API DRAFT-UI FORM-DISCARD --checks
````
<details><summary>result, 3874 chars</summary>

````
   ✓ another ADMIN gets the answers of an unknown id for a draft's address 433ms
   ✓ another USER gets the answers of an unknown id for a draft's address 435ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 12 passed (13)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD, FORM-DISCARD, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	An unpublished draft is known to its author alone	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH
POL-NO-SUCCESS-MSG	No new success messages	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH
POL-FORM-DISCARD	Nobody loses what they have typed without being asked	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
  for DOM-DRAFT, API-DRAFT, DRAFT-API
  - drafts cannot be pinned or commented on; publishing sets createdAt
  - statuses, messages and the draft field as stated
  - POST with draft true creates a draft, without it or with another value a published one
  - PATCH cannot set or clear draft
  - publish sets draft false and createdAt to now; publishing again changes nothing; 401, 403, 404
  - pin and comment on an own draft are 400 with the stated messages; comment on an unknown id is 404
  - every discussi
... [1374 more characters]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react
ursus unlink FORM-DISCARD depends_on DRAFT-UI
ursus edit FORM-DISCARD --constraint "While a submission is on its way the fields cannot be edited, so that nothing is typed that would be neither sent nor asked about."
ursus edit DRAFT-UI --drop-assert "Save as draft creates a draft marked Draft without Pin, Enter does the same, Submit publishes" --drop-assert "Publish on the page publishes, removes the button and shows comments; the list is current"
ursus edit DRAFT-UI --verification "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx" --assert "Save as draft creates a draft marked Draft without Pin and is the first submit button (the one Enter uses); Submit publishes" --assert "Publish on the page publishes, removes the button and shows comments" 2>&1
echo "- (minor) e2e: the repo's @playwright/test (1.59) does not use the preinstalled browser by itself. Ran the specs with a temporary config setting executablePath to /opt/pw-browsers/chromium, removed afterwards." >> /work/handoff/worklog.md
ursus context DRAFT-UI FORM-DISCARD --checks; ursus check --strict; ursus fmt --check; echo $?; cd apps/react-vite; yarn -s vitest run 2>&1 | grep -E "Test Files|Tests "; yarn -s check-types && yarn -s lint && echo CLEAN; git status --short --ignored | grep -v node_modules | grep '!!'
````
<details><summary>result, 1542 chars</summary>

````
unlinked
edited
edited
edited
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for DRAFT-UI, POL-NO-SUCCESS-MSG
  - no success notification for Save as draft or Publish
  - Save as draft creates a draft marked Draft without Pin and is the first submit button (the one Enter uses); Submit publishes
  - Publish on the page publishes, removes the button and shows comments
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/app/routes/app/__tests__/forms-discard.test.tsx
  for FORM-DISCARD
  - Close, X, Escape, outside click and Back each ask; Keep editing keeps the text, Discard drops it
  - an unchanged or reverted form closes at once
  - a successfully sent form closes without asking, a refused or pending one asks
  - closing the tab is warned about only while there are changes
  - a late success does not close a newly opened form
  - Create Discussion, Update Discussion, Create Comment and Update Profile ask
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts src/lib/__tests__/sign-out.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/forms-discard.test.tsx
  for POL-FORM-DISCARD
ok: 0 error(s), 0 warning(s)
0
 Test Files  27 passed (27)
      Tests  103 passed (103)
CLEAN
!! ../../.claude/
!! .env
!! e2e/.auth/
!! test-results/
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react && git add -A && git status --short | grep -E "mocked-db|test-results|\.env" ; cat > /tmp/msg <<'EOF'
Add discussion drafts and ask before discarding form input

Drafts: "Save as draft", a Draft mark in the list, Publish on the page,
`draft` in the API and PUT /discussions/:id/publish. A draft is visible to
its author alone. Closable forms ask "Discard changes?" before losing input.
The graph gets a product root (APP) so that product-wide rules bind it.

Open decisions:
- Enter in the create form saves a draft ("Save as draft" is first); alternative: Enter publishes as before (DRAFT-UI)
- Publishing a published discussion changes nothing (200); alternative: 400 (API-DRAFT)
- PATCH/DELETE of an id the caller cannot see is 404; before: 200 null, and DELETE also reached other teams (API-DRAFT)
- POST /comments on an unknown or invisible discussion is 404; before: the comment was stored (API-DRAFT)
- Signing out drops all cached data (POL-DRAFT-PRIVATE)
- Back inside the app asks too; closing the tab shows the browser's warning (FORM-DISCARD)
- Fields are locked while a submission is under way (FORM-DISCARD)
- Sign-in and registration are pages, not closable forms (FORM-DISCARD)
- A draft page has no comments section (DRAFT-UI)
- Saving a draft and publishing raise no success message; editing or deleting a draft keeps the existing ones (POL-NO-SUCCESS-MSG)
EOF
sed -i 's/(API-DRAFT)$/(API-DRAFT)/' /tmp/msg
ursus show API-DRAFT | grep -ci "patch and delete"
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react && ursus edit API-DRAFT --replace "Every discussion in every answer has draft." "Every discussion in every answer has draft. PATCH and DELETE on an id the caller cannot see answer 404 'Discussion not found' and change nothing; DELETE reaches only the caller's team." && ursus affected --since HEAD | head -5; ursus check --strict && git add -A && git commit -qF /tmp/msg && ursus sync --code apps/react-vite/src apps/react-vite/.storybook; git status --short; git log --oneline | head -2
````
<details><summary>result, 604 chars</summary>

````
edited
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD, FORM-DISCARD, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
5d4608a Add discussion drafts and ask before discarding form input
3c55fe5 Initial commit
````
</details>

I've built all four parts of the request in `apps/react-vite` and committed them as one commit (`5d4608a`), with the spec graph updated to match.

**What you get**
- **Drafts:** "Save as draft" in the create form, "Draft" in the list row, and "Publish" on the draft's page. The mocked API handles `draft: true` and the publish endpoint, refuses pinning or commenting on a draft with 400, and dates a discussion from when it's published.
- **Privacy:** only the author sees a draft, and it isn't counted in anyone else's totals. Others get the same answer as for a discussion that doesn't exist. Signing out also clears cached data, so the next person on that browser can't see it.
- **Lost text:** all four closable forms (create and edit discussion, create comment, edit profile) now ask "Discard changes?".
- **Messages:** saving a draft and publishing show no success message. Editing or deleting a draft still shows the existing ones.

**Decisions I made that you might want to change**
- **Enter key:** in the create form, Enter now saves a draft instead of publishing, so nothing delicate goes public by accident.
- **Back and closing the tab:** Back inside the app asks too. Closing or reloading the tab can only show the browser's own warning.
- **While sending:** form fields are locked until the server answers.
- **Sign-in and registration:** I treated these as pages, not closable forms, so they don't ask.
- **Draft pages:** they have no comments section.
- **Publishing twice:** it changes nothing and isn't an error.

**API changes to existing behaviour**
- Editing or deleting an unknown or hidden discussion now returns 404.
- Commenting on an unknown discussion now returns 404; before, the comment was stored.
- An admin could delete another team's discussion; that no longer works.

**Checks**
| Check | Result |
|---|---|
| `yarn vitest run` | 103 of 103 passed |
| `yarn check-types`, `yarn lint` | clean |
| Playwright end-to-end tests | 3 of 3 passed, using the preinstalled Chromium through a temporary config |
| `ursus check --strict`, `ursus sync` | ok |

I also checked in a real browser that Enter saves a draft and that each way of closing a form asks. I broke the key rules in the code on purpose, one at a time, and a test failed each time.

The work log is in `/work/handoff/worklog.md`.
