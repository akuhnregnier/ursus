# 1 / s1


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git log --oneline|head -5; git status --short; ursus --help
````
<details><summary>result, 17058 chars</summary>

````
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
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [14558 more characters]
````
</details>

**2. MarkChapter** 
````
{
 "title": "Exploration"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cd apps/react-vite; git ls-files src e2e | grep -v __stories; cat package.json | head -40; ls
````
<details><summary>result, 15015 chars</summary>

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
... [12515 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; ursus context $(ursus context --outline | grep -oE '^ +[A-Z]+(-[A-Z]+)+' | tr -d ' '); cat features/discussions/api/*.ts features/discussions/components/*.tsx app/routes/app/discussions/discussion*.tsx
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (42.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/558efbf8-3ce7-46eb-b6d8-f67c025c0127/tool-results/bh5qdg9ow.txt

Preview (start and end):
# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page

GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Disc
[… 40.2KB omitted …]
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

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing; cat mocks/handlers/{discussions,comments,users,teams,auth}.ts mocks/db.ts mocks/utils.ts test-utils.tsx data-generators.ts; cd ..; cat types/api.ts
````
<details><summary>result, 29198 chars</summary>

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

... [26698 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/drawer/drawer.tsx components/ui/form/{form,form-drawer,switch}.tsx features/comments/components/*.tsx features/users/components/*.tsx features/auth/components/*.tsx hooks/use-disclosure.ts
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/558efbf8-3ce7-46eb-b6d8-f67c025c0127/tool-results/bon0tr4ng.txt

Preview (start and end):
import * as DialogPrimitive from '@radix-ui/react-dialog';
import { Cross2Icon } from '@radix-ui/react-icons';
import * as React from 'react';

import { cn } from '@/utils/cn';

const Dialog = DialogPrimitive.Root;

const DialogTrigger = DialogPrimitive.Trigger;

const DialogPortal = DialogPrimitive.Portal;

const DialogClose = DialogPrimitive.Close;

const DialogOverlay = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Overlay>,
[… 32.4KB omitted …]
                error={formState.errors['teamId']}
                registration={register('teamId')}
                options={teams?.map((team) => ({
                  label: team.name,
                  value: team.id,
                }))}
              />
            ) : (
              <Input
                type="text"
                label="Team Name"
                error={formState.errors['teamName']}
                registration={register('teamName')}
              />
            )}
            <div>
              <Button
                isLoading={registering.isPending}
                type="submit"
                className="w-full"
              >
                Register
              </Button>
            </div>
          </>
        )}
      </Form>
      <div className="mt-2 flex items-center justify-end">
        <div className="text-sm">
          <Link
            to={paths.auth.login.getHref(redirectTo)}
            className="font-medium text-blue-600 hover:text-blue-500"
          >
            Log In
          </Link>
        </div>
      </div>
    </div>
  );
};
import * as React from 'react';

export const useDisclosure = (initial = false) => {
  const [isOpen, setIsOpen] = React.useState(initial);

  const open = React.useCallback(() => setIsOpen(true), []);
  const close = React.useCallback(() => setIsOpen(false), []);
  const toggle = React.useCallback(() => setIsOpen((state) => !state), []);

  return { isOpen, open, close, toggle };
};
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/{root,dashboard,profile,users}.tsx app/routes/auth/*.tsx components/layouts/{dashboard,auth,content}-layout.tsx lib/{auth,authorization,api-client,react-query}.tsx lib/*.ts app/provider.tsx; cat components/ui/link/link.tsx
````
<details><summary>result, 25234 chars</summary>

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
import { Outlet } fro
... [22734 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/558efbf8-3ce7-46eb-b6d8-f67c025c0127/tool-results/bon0tr4ng.txt"
}
````
<details><summary>result, 40475 chars</summary>

````
1	import * as DialogPrimitive from '@radix-ui/react-dialog';
2	import { Cross2Icon } from '@radix-ui/react-icons';
3	import * as React from 'react';
4	
5	import { cn } from '@/utils/cn';
6	
7	const Dialog = DialogPrimitive.Root;
8	
9	const DialogTrigger = DialogPrimitive.Trigger;
10	
11	const DialogPortal = DialogPrimitive.Portal;
12	
13	const DialogClose = DialogPrimitive.Close;
14	
15	const DialogOverlay = React.forwardRef<
16	  React.ElementRef<typeof DialogPrimitive.Overlay>,
17	  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Overlay>
18	>(({ className, ...props }, ref) => (
19	  <DialogPrimitive.Overlay
20	    ref={ref}
21	    className={cn(
22	      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
23	      className,
24	    )}
25	    {...props}
26	  />
27	));
28	DialogOverlay.displayName = DialogPrimitive.Overlay.displayName;
29	
30	const DialogContent = React.forwardRef<
31	  React.ElementRef<typeof DialogPrimitive.Content>,
32	  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
33	>(({ className, children, ...props }, ref) => (
34	  <DialogPortal>
35	    <DialogOverlay />
36	    <DialogPrimitive.Content
37	      ref={ref}
38	      className={cn(
39	        'fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg',
40	        className,
41	      )}
42	      {...props}
43	    >
44	      {children}
45	      <DialogPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-accent data-[state=open]:text-muted-foreground">
46	        <Cross2Icon className="size-4" />
47	        <span className="sr-only">Close</span>
48	      </DialogPrimitive.Close>
49	    </DialogPrimitive.Content>
50	  </DialogPortal>
51	));
52	DialogContent.displayName = DialogPrimitive.Content.displayName;
53	
54	const DialogHea
... [37975 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/*.ts features/discussions/components/*.tsx app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 26471 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const createDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;

export const createDiscussion = ({
  data,
}: {
  data: CreateDiscussionInput;
}): Promise<Discussion> => {
  return api.post(`/discussions`, data);
};

type UseCreateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof createDiscussion>;
};

export const useCreateDiscussion = ({
  mutationConfig,
}: UseCreateDiscussionOptions = {}) => {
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
    mutationFn: createDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getDiscussionsQueryOptions } from './get-discussions';

export const deleteDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}) => {
  return api.delete(`/discussions/${discussionId}`);
};

type UseDeleteDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof deleteDiscussion>;
};

export const useDeleteDiscussion = ({
  mutationConfig,
}: UseDeleteDiscussionOptions = {}) => {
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
    mutationFn: deleteDiscussion,
  });
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${dis
... [23971 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/558efbf8-3ce7-46eb-b6d8-f67c025c0127/tool-results/bh5qdg9ow.txt",
 "offset": 1,
 "limit": 60
}
````
<details><summary>result, 5030 chars</summary>

````
1	# API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
2	
3	GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).
4	
5	Rules: the shared ones, DOM-DISC-LIST
6	In: DISC
7	Implements: DOM-DISC-LIST
8	
9	# API-DISC-PIN [api_contract]: Pin and unpin endpoints
10	
11	PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.
12	
13	Rules: the shared ones, DOM-DISC-PIN
14	In: DISC
15	Implements: DOM-DISC-PIN
16	
17	# DEC-DISC-URL [decision]: The address holds the list state
18	
19	On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefi
... [2530 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; ursus show DISC; cat specgraph/graph.json | head -20; ursus context DISC-API-WRITE DISC-PIN-UI DISC-FRESH --checks | tail -40; ursus new --help | tail -30; cd apps/react-vite; ls .storybook; cat .storybook/preview.* src/components/ui/form/form.stories.tsx | head -80; grep -n jsdom package.json; cat src/testing/mocks/handlers/__tests__/discussions-pin.test.ts | head -70; cat src/app/routes/app/discussions/__tests__/discussions-page.tsx
````
<details><summary>result, 11046 chars</summary>

````
# DISC [feature]: Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.
--- links out:
contains	API-DISC-LIST	GET /discussions with search, sort and page
contains	API-DISC-PIN	Pin and unpin endpoints
contains	DEC-DISC-URL	The address holds the list state
contains	DISC-API-LIST	List API searches, sorts and pages the team's discussions
contains	DISC-API-PIN	Pin API enforces the admin rule and the limit of 3
contains	DISC-API-WRITE	Create and edit requests cannot set the pinned state
contains	DISC-EMPTY	A search with no matches offers to clear it
contains	DISC-FRESH	The list is current after create, edit and delete
contains	DISC-LINK-LOGIN	A shared link survives signing in
contains	DISC-LINKS	A shared address opens the same view and paging keeps it
contains	DISC-PIN-UI	Admins pin and unpin from the list; everyone sees Pinned
contains	DISC-SEARCH	Search box filters the list after typing pauses
contains	DISC-SORT	Sort select orders the list
contains	DOM-DISC-LIST	Discussion list: matching, ordering and paging
contains	DOM-DISC-PIN	Pinned discussion
--- linked from:
constrains	POL-DISC-CODE	Codebase conventions for the discussions work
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
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-write.test.ts
  for DISC-API-WRITE
  - as admin with 3 pinned: POST with pinned:true creates an unpinned discussion
  - PATCH with pinned:true on an unpinned one leaves it unpinned
  - PATCH of title on a pinned one keeps it pinned
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
  for DISC-PIN-UI
  - admin: Pin on the oldest row moves it first, shows Pinned and Unpin
  - Unpin restores
  - with 3 pinned, Pin on a fourth shows `You can pin at most 3 discussions` exactly once and no Pinned in that row
  - USER: sees Pinned in the pinned row and no Pin or Unpin button
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discu
... [8546 more characters]
````
</details>

I've read the code and graph. Next I'm writing the draft and discard rules into the spec graph, then building them.


**12. MarkChapter** 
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

**13. Bash** 
````
cd /work/bulletproof-react
set -e
V='cd apps/react-vite && yarn vitest run'
ursus new feature APP --title "Team discussion app" --description "The product: the team collaboration app in apps/react-vite, including the mocked API that stands in for the backend."
ursus link APP contains DISC
ursus root APP
ursus new feature DRAFT --parent APP --title "Drafts" --description "Preparing a discussion before the team sees it."

ursus new domain DOM-DRAFT --parent DRAFT --title "Draft discussion" --statement "A discussion is a draft or published (\`draft: boolean\`). It is a draft only if it was saved as one when it was created; publishing ends that, and nothing makes a published discussion a draft again. A published discussion counts as created at the moment of publishing: its createdAt becomes that moment. A draft is edited and deleted like other discussions, but can be neither pinned nor commented on. Who may see it: POL-DRAFT-PRIVATE." --verification "$V src/testing/mocks/handlers/__tests__/discussions-draft.test.ts" --assert "publishing sets createdAt to the time of publishing" --assert "no request turns a published discussion into a draft" --assert "a draft can be edited and deleted by its author, and editing keeps it a draft" --assert "a draft can be neither pinned nor commented on"

ursus new policy POL-DRAFT-PRIVATE --parent DRAFT --title "Nobody but the author learns that a draft exists" --severity hard --statement "Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its title, not through a number that includes it (totals, page counts, limits), not in any other way. Every request by someone else that names a draft, its id included, is answered as for a discussion that does not exist. This binds whatever reads, counts or changes discussions, what is added later too, and the browser: what one person has loaded is not shown to whoever signs in after them." --verification "$V src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx" --assert "another admin of the team and a user do not get a draft in any list, search or total" --assert "GET, PATCH, DELETE, pin, unpin, publish and comment by someone else answer exactly as for an unknown id and change nothing" --assert "after signing out, the next person in the same tab does not see the draft"

ursus new api_contract API-DRAFT --parent DRAFT --title "Drafts in the API" --statement "Every discussion in an answer has \`draft: boolean\`. POST {API_URL}/discussions with \`draft: true\` creates a draft; without it, or with any other value, a published discussion. PUT {API_URL}/discussions/:discussionId/publish takes no body and answers 200 with the published discussion; on a published one it succeeds and changes nothing; 401 when not signed in, 404 \`Discussion not found\` when the caller cannot see the id, 403 for a signed-in non-admin who can. Pinning a draft gives 400 \`A 
... [5355 more characters]
````
<details><summary>result, 1799 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/DRAFT.json
created nodes/domains/DOM-DRAFT.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
created nodes/policies/POL-UNSAVED.json
edited
created nodes/policies/POL-SUCCESS-MSG.json
linked
linked
linked
linked
unlinked
edited
edited
edited
linked
linked
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-WRITE, APP, DRAFT, DOM-DRAFT, POL-DRAFT-PRIVATE, API-DRAFT, DRAFT-API, DRAFT-UI, POL-UNSAVED, POL-SUCCESS-MSG
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
API-DISC-LIST	GET /discussions with search, sort and page	via DOM-DISC-LIST
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds API-DISC-LIST, DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN, DISC-PIN-UI
DEC-DISC-URL	The address holds the list state	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-DRAFT-PRIVATE	Nobody but the author learns that a draft exists	binds 12 nodes
POL-UNSAVED	Nobody loses what they have typed	binds 12 nodes
POL-SUCCESS-MSG	No new success messages	binds 12 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/edit.py <<'EOF'
import sys,re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f,old)
    s=s.replace(old,new,count)
    open(f,'w').write(s)

f='src/testing/mocks/db.ts'
sub(f,"    pinned: Boolean,\n","    pinned: Boolean,\n    draft: Boolean,\n")
sub('src/types/api.ts',"  pinned: boolean;\n","  pinned: boolean;\n  draft: boolean;\n")

f='src/testing/mocks/utils.ts'
open(f,'a').write("""
// the one place that decides who may see a discussion: the own team's, and a
// draft only its author. Anything else is treated as if it did not exist
export function canSeeDiscussion(
  user: { id?: string; teamId?: string } | null,
  discussion: { teamId: string; authorId: string; draft: boolean },
) {
  return (
    !!user &&
    discussion.teamId === user.teamId &&
    (!discussion.draft || discussion.authorId === user.id)
  );
}

export function findVisibleDiscussion(
  user: { id?: string; teamId?: string } | null,
  discussionId: string,
) {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: discussionId } },
  });
  return discussion && canSeeDiscussion(user, discussion) ? discussion : null;
}
""")

f='src/testing/mocks/handlers/discussions.ts'
sub(f,"""  sanitizeUser,
  networkDelay,
} from""","""  sanitizeUser,
  networkDelay,
  canSeeDiscussion,
  findVisibleDiscussion,
} from""")
sub(f,"""  body: string;
};""","""  body: string;
  draft?: boolean;
};""")
# pin
s=open(f).read()
a=s.index("    const where = {\n      id: {\n        equals: discussionId,")
b=s.index("    if (discussion.pinned === pinned) {")
s=s[:a]+"""    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
"""+s[b:]
s=s.replace("const result = db.discussion.update({ where, data: { pinned } });","""const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { pinned },
    });""")
open(f,'w').write(s)
sub(f,"""        .filter((discussion) => discussion.title""","""        // before anything is counted
        .filter((discussion) => canSeeDiscussion(user, discussion))
        .filter((discussion) => discussion.title""")
s=open(f).read()
a=s.index("        const discussion = db.discussion.findFirst({")
b=s.index("        if (!discussion) {",a)
s=s[:a]+"        const discussion = findVisibleDiscussion(user, discussionId);\n\n"+s[b:]
open(f,'w').write(s)
sub(f,"""        ...pickWritableFields(data),
      });""","""        ...pickWritableFields(data),
        draft: data.draft === true,
      });""")
sub(f,"""        requireAdmin(user);
        const result = db.discussion.update({
          where: {
            teamId: {
              equals:
... [15047 more characters]
````
<details><summary>result, 5068 chars</summary>

````
diff --git a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
index 035afd0..c02bba4 100644
--- a/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
+++ b/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
@@ -58,15 +58,17 @@ const DiscussionRoute = () => {
     <>
       <ContentLayout title={discussion.title}>
         <DiscussionView discussionId={discussionId} />
-        <div className="mt-8">
-          <ErrorBoundary
-            fallback={
-              <div>Failed to load comments. Try to refresh the page.</div>
-            }
-          >
-            <Comments discussionId={discussionId} />
-          </ErrorBoundary>
-        </div>
+        {!discussion.draft && (
+          <div className="mt-8">
+            <ErrorBoundary
+              fallback={
+                <div>Failed to load comments. Try to refresh the page.</div>
+              }
+            >
+              <Comments discussionId={discussionId} />
+            </ErrorBoundary>
+          </div>
+        )}
       </ContentLayout>
     </>
   );
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m138[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m138[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:138[0m


/work/bulletproof-react/apps/react-vite/src/components/layouts/dashboard-layout.tsx
  2:1  error  `@tanstack/react-query` import should occur before import of `lucide-react`  import/order

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

   ✓ should create, ren
... [2568 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/features/discussions/components/discussions-list.tsx'
sub(f,"""  draft ? null : <PinDiscussion id={id} pinned={pinned} />;""","""  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;""")
f='src/components/layouts/dashboard-layout.tsx'
sub(f,"import { useQueryClient } from '@tanstack/react-query';\nimport { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';\n","import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';\n") if False else None
s=open(f).read()
s=s.replace("import { useQueryClient } from '@tanstack/react-query';\n","")
s="import { useQueryClient } from '@tanstack/react-query';\n"+s
open(f,'w').write(s)
EOF

cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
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
  const otherAdmin = await createUser({
    role: 'ADMIN',
    teamId: author.teamId,
  });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  await loginAsUser(author);
  return { author, otherAdmin, member, outsider, add };
};

// every request that names a discussion
const requestsFor = (id: string) =>
  [
    ['GET', `/discussions/${id}`],
    ['PATCH', `/discussions/${id}`, { title: 'taken over', body: 'x' }],
    ['DELETE', `/discussions/${id}`],
    ['PUT', `/discussions/${id}/pin`],
    ['DELETE', `/discussions/${id}/pin`],
    ['PUT', `/discussions/${id}/publish`],
    ['GET', `/comments?discussionId=${id}`],
    ['POST', `/comments`, { discussionId: id, body: 'hello' }],
  ] as const;

test('only draft: true creates a draft, and every answer says which it is', async () => {
  await setup();
  const post = async (extra: object) =>
    (await request('POST', '/discussions', { title: 't', body: 'b', ...extra }))
      .body;

  const draft = await post({ draft: true });
  expect(draft.draft).toBe(true);
  for (const extra of [{}, { draft: false }, { draft: 'true' }, { draft: 1 }]) {
    expect((await post(extra)).d
... [16611 more characters]
````
<details><summary>result, 3037 chars</summary>

````
      [0m [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0merrorElement[0m
      [36m</code>[39m
      [0m prop on your route.[0m
    [36m</p>[39m
  [36m</div>[39m
[36m</body>[39m

Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
    [36m<h2>[39m
      [0mUnexpected Application Error![0m
    [36m</h2>[39m
    [36m<h3[39m
      [33mstyle[39m=[32m"font-style: italic;"[39m
    [36m>[39m
      [0mUser does not exist![0m
    [36m</h3>[39m
    [36m<pre[39m
      [33mstyle[39m=[32m"padding: 0.5rem; background-color: rgba(200, 200, 200, 0.5);"[39m
    [36m>[39m
      [0mError: User does not exist!
    [36m</pre>[39m
    [36m<p>[39m
      [0m💿 Hey developer 👋[0m
    [36m</p>[39m
    [36m<p>[39m
      [0mYou can provide a way better UX than this when your app throws errors by providing your own [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0mErrorBoundary[0m
      [36m</code>[39m
      [0m or[0m
      [0m [0m
      [36m<code[39m
        [33mstyle[39m=[32m"padding: 2px 4px; background-color: rgba(200, 200, 200, 0.5);"[39m
      [36m>[39m
        [0merrorElement[0m
      [36m</code>[39m
      [0m prop on your route.[0m
    [36m</p>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ Module.useAuthorization src/lib/authorization.tsx:32:11
     30| 
     31|   if (!user.data) {
     32|     throw Error('User does not exist!');
       |           ^
     33|   }
     34| 
 ❯ DashboardLayout src/components/layouts/dashboard-layout.tsx:93:27
 ❯ renderWithHooks node_modules/react-dom/cjs/react-dom.development.js:15486:18
 ❯ mountIndeterminateComponent node_modules/react-dom/cjs/react-dom.development.js:20103:13
 ❯ beginWork node_modules/react-dom/cjs/react-dom.development.js:21626:16
 ❯ beginWork$1 node_modules/react-dom/cjs/react-dom.development.js:27465:14
 ❯ performUnitOfWork node_modules/react-dom/cjs/react-dom.development.js:26599:12
 ❯ workLoopSync node_modules/react-dom/cjs/react-dom.development.js:26505:5
 ❯ r
... [537 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
a=s.index("  const { router } = await renderApp(\n    <DashboardLayout>")
b=s.index("  // the list is loaded anew")
s=s[:a]+"""  const Login = () => {
    const navigate = useNavigate();
    return <LoginForm onSuccess={() => navigate(PATH)} />;
  };
  await renderApp(
    <ProtectedRoute>
      <DashboardLayout>
        <DiscussionsRoute />
      </DashboardLayout>
    </ProtectedRoute>,
    {
      user: author,
      path: PATH,
      url: PATH,
      routes: [{ path: '/auth/login', element: <Login /> }],
    },
  );
  await screen.findByText('Secret plan', {}, wait);

  await userEvent.click(screen.getByRole('button', { name: 'Open user menu' }));
  await userEvent.click(screen.getByRole('menuitem', { name: 'Sign Out' }));
  await userEvent.type(
    await screen.findByLabelText('Email Address', {}, wait),
    next.email,
  );
  await userEvent.type(screen.getByLabelText('Password'), next.password);
  await userEvent.click(screen.getByRole('button', { name: 'Log in' }));

"""+s[b:]
s=s.replace("import Cookies from 'js-cookie';\n\n","").replace("import { AUTH_COOKIE } from '@/testing/mocks/utils';\n","")
s=s.replace("  loginAsUser,\n","")
s=s.replace("import { useNotifications } from '@/components/ui/notifications';","""import { useNotifications } from '@/components/ui/notifications';
import { LoginForm } from '@/features/auth/components/login-form';
import { ProtectedRoute } from '@/lib/auth';""")
s=s.replace("import { db }","import { db }")
s="import { useNavigate } from 'react-router';\n\n"+s
open(f,'w').write(s)
EOF
npx prettier --write src >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run draft discard 2>&1 | grep -E "✓|✗|×|FAIL|Error:|Unable|Tests|❯ src.*test" | head -60
````
<details><summary>result, 1466 chars</summary>

````
 ✓ src/components/ui/form/__tests__/form-drawer-discard.test.tsx  (13 tests) 932ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (4 tests | 1 failed) 4623ms
   ✓ saves a draft, marked in its row, without a success message 1563ms
   × a submission without the Submit button saves a draft 722ms
   ✓ publishes from the page of the draft 1115ms
   ✓ the next person to sign in here does not get to see the draft 1222ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (10 tests | 1 failed) 11393ms
   ✓ only draft: true creates a draft, and every answer says which it is 1461ms
   ✓ others see neither a draft nor a number that includes it 2457ms
   × a draft answers others exactly like an unknown id and stays unchanged 5003ms
   ✓ publishing makes the draft count as created now, for everyone 619ms
   ✓ a draft cannot be pinned or commented on 410ms
   ✓ the author edits and deletes a draft; no edit changes what it is 616ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/testing/mocks/handlers/__tests__/discussions-draft.test.ts > a draft answers others exactly like an unknown id and stays unchanged
Error: Test timed out in 5000ms.
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > a submission without the Submit button saves a draft
Error: expect(received).toHaveTextContent()
 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:98:22
      Tests  2 failed | 25 passed (27)
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
a=s.index("  const buttons = document.querySelectorAll")
b=s.index("\n",s.index("expect(buttons[0])",a))
s=s[:a]+s[b+1:]
s=s.replace("  // what a browser does for Enter","""  // the default button of a form is its first one: Enter must not publish
  const buttons = document.querySelectorAll('[form="create-discussion"]');
  expect(buttons[0]).toHaveTextContent('Save as draft');
  // what a browser does for Enter""")
open(f,'w').write(s)
f='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(f).read()
i=s.index("  expect(commentCount()).toBe(0);\n});")
s=s[:i]+"  expect(commentCount()).toBe(0);\n  // three users times sixteen delayed requests\n}, 30_000);"+s[i+len("  expect(commentCount()).toBe(0);\n});"):]
open(f,'w').write(s)
EOF
npx prettier --write src >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Error:|Tests|Test Files|Warning: A router" | head -30
cat > /tmp/e2e.mjs <<'EOF'
import { createRequire } from 'module';
const require = createRequire(process.argv[2]+'/x.js');
const { chromium } = require('playwright');
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
const base='http://localhost:3000';
await p.goto(base+'/auth/register');
await p.getByLabel('First Name').fill('A'); await p.getByLabel('Last Name').fill('B');
await p.getByLabel('Email Address').fill('a'+Date.now()+'@x.io'); await p.getByLabel('Password').fill('password123');
await p.getByLabel('Team Name').fill('T'); await p.getByRole('button',{name:'Register'}).click();
await p.waitForURL('**/app');
await p.getByRole('link',{name:'Discussions'}).first().click();
await p.getByRole('button',{name:'Create Discussion'}).click();
await p.getByLabel('Title').fill('Secret'); await p.getByLabel('Body').fill('b');
await p.mouse.click(20,20); console.log('outside asks', await p.getByRole('dialog',{name:'Discard changes?'}).isVisible());
await p.keyboard.press('Escape'); console.log('esc keeps', await p.getByLabel('Title').inputValue());
await p.goBack(); await p.getByRole('button',{name:'Keep editing'}).click(); console.log('back kept', p.url(), await p.getByLabel('Title').inputValue());
await p.screenshot({path:'/tmp/s1.png'});
await p.getByLabel('Title').press('Enter');
await p.getByRole('row',{name:/Secret/}).waitFor();
console.log('row', await p.getByRole('row',{name:/Secret/}).innerText());
await p.getByRole('link',{name:'View'}).click();
await p.getByRole('button',{name:'Publish'}).click();
await p.getByText('Comments:').waitFor(); console.log('published; errors', errs);
await b.close();
EOF
(yarn -s dev --port 3000 >/tmp/dev.log 2>&1 &) ; sleep 6; ls .env*; NP=$(npm root -g); timeout 90 node /tmp/e2e.mjs $NP/.. ; tail -5 /tmp/dev.log
````
<details><summary>result, 511 chars</summary>

````
 Test Files  25 passed (25)
      Tests  97 passed (97)
.env
.env.example
.env.example-e2e
outside asks true
esc keeps Secret
back kept http://localhost:3000/app/discussions Secret
row SecretDraft	December 24, 2026 3:27 PM	View		
Delete Discussion
published; errors []
  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
Browserslist: caniuse-lite is outdated. Please run:
  npx update-browserslist-db@latest
  Why you should do it regularly: https://github.com/browserslist/update-db#readme
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; pkill -f "vite --port\|vite.js --port" ; git status --short
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/discussions.ts'; U='src/testing/mocks/utils.ts'; C='src/testing/mocks/handlers/comments.ts'
F='src/components/ui/form/'
T={'api':'handlers/__tests__/discussions-draft','ui':'discussions/__tests__/discussions-draft','g':'form-drawer-discard'}
M=[
('api',U,"(!discussion.draft || discussion.authorId === user.id)","true"),
('api',U,"discussion.teamId === user.teamId &&",""),
('api',H,".filter((discussion) => canSeeDiscussion(user, discussion))",""),
('api',H,"draft: data.draft === true,","draft: !!data.draft,"),
('api',H,"createdAt: Date.now() },","},"),
('api',H,"if (!discussion.draft) {","if (false) {"),
('api',H,"if (user?.role !== 'ADMIN') {\n          return","if (false) {\n          return"),
('api',H,"if (pinned && discussion.draft)","if (false)"),
('api',H,"if (!findVisibleDiscussion(user, discussionId)) {\n          return HttpResponse.json(null);\n        }\n        const result = db.discussion.update","const result = db.discussion.update"),
('api',H,"if (!findVisibleDiscussion(user, discussionId)) {\n          return HttpResponse.json(null);\n        }\n        const result = db.discussion.delete","const result = db.discussion.delete"),
('api',C,"if (!discussion) {","if (false) {"),
('api',C,"if (discussion.draft) {","if (false) {"),
('api',H,"...(body !== undefined && { body }),","...(body !== undefined && { body }),\n  draft: false,"),
('ui','src/components/layouts/dashboard-layout.tsx',"queryClient.removeQueries({","void ({"),
('ui','src/features/discussions/components/create-discussion.tsx',"!== 'publish'","=== 'draft'"),
('ui','src/features/discussions/components/create-discussion.tsx',"if (data.draft) return;",""),
('ui','src/features/discussions/components/discussions-list.tsx',"draft ? <></> :",""),
('ui','src/features/discussions/components/discussions-list.tsx',"{draft && (","{false && draft && ("),
('ui','src/app/routes/app/discussions/discussion.tsx',"{!discussion.draft && (","{true && ("),
('ui','src/features/discussions/components/publish-discussion.tsx',"usePublishDiscussion();","usePublishDiscussion({ mutationConfig: { onSuccess: () => useNotifications.getState().addNotification({ type: 'success', title: 'Published' }) } });\n  "),
('g',F+'form-drawer.tsx',"if (isDirty) {","if (false) {"),
('g',F+'form-drawer.tsx',"onDiscard={dismiss}","onDiscard={() => setIsCloseRequested(false)}"),
('g',F+'form-drawer.tsx',"dismiss();\n    }","setIsCloseRequested(true);\n    }"),
('g',F+'discard-changes-guard.tsx',"isDirty && currentLocation","false && currentLocation"),
('g',F+'discard-changes-guard.tsx',"if (!isDirty) return;",""),
]
for k,f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    n=s.replace(a,b,1)
    if 'useNotifications.getState' in b: n="import { useNotifications } from '@/components/ui/notifications';\n"+n
    open(f,'w').write(n)
    r
... [278 more characters]
````
<details><summary>result, 4916 chars</summary>

````
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/index.css
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/decisions/DEC-DISC-URL.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer-discard.test.tsx
?? src/components/ui/form/discard-changes-guard.tsx
?? src/components/ui/form/form-dirty-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? ../../specgraph/nodes/api_contracts/API-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-UI.json
?? ../../specgraph/nodes/domains/DOM-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/policies/POL-SUCCESS-MSG.json
?? ../../specgraph/nodes/policies/POL-UNSAVED.json
CAUGHT utils.ts (!discussion.draft || discussion.authorId === user.id)
CAUGHT utils.ts discussion.teamId === user.teamId &&
CAUGHT discussions.ts .filter((discussion) => canSeeDiscussion(user, discussion))
CAUGHT discussions.ts draft: data.draft === true,
CAUGHT discussions.ts createdAt: Date.now() },
CAUGHT discussions.ts if (!discussion.draft) {
CAUGHT discussions.ts if (user?.role !== 'ADMIN') {           return
CAUGHT discussions.ts if (pinned && discussion.draft)
CAUGHT discussions.ts if (!findVisibleDiscussion(user, discussionId)) {           
CAUGHT discussions.ts if (!findVisibleDiscussion(user, discussionId)) {           
CAUGHT comments.ts if (!discussion) {
CAUGHT comments.ts if (discussion.draft)
... [2416 more characters]
````
</details>

The tests caught all 25 deliberate breakages. Now I'm running the repo's e2e smoke test and doing the final graph checks.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout src/index.css; cat playwright.config.ts .env.example-e2e .env; ls node_modules/.bin/playwright; ls /opt/pw-browsers
````
<details><summary>result, 2033 chars</summary>

````
Updated 1 path from the index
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
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truenode_modules/.bin/playwright
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; timeout 200 yarn playwright test --reporter=list 2>&1 | tail -40; git status --short | grep -v specgraph | grep -v "src/"
````
<details><summary>result, 1374 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=list

Running 3 tests using 2 workers

  ✘  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (2ms)


  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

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

  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M .storybook/preview.tsx
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
const launchOptions = { executablePath: '/opt/pw-browsers/chromium' };
export default {
  ...base,
  projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions } })),
};
EOF
timeout 200 yarn playwright test -c pw.tmp.config.ts --reporter=list 2>&1 | tail -30; rm -rf pw.tmp.config.ts test-results; git status --short | grep -v specgraph | grep -v "src/"
````
<details><summary>result, 423 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts --reporter=list

Running 3 tests using 2 workers

  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (4.9s)
  ✓  2 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (5.8s)
  ✓  3 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (16.0s)

  3 passed (22.3s)
Done in 23.03s.
 M .storybook/preview.tsx
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `npx prettier --write src` also reformatted `apps/react-vite/src/index.css`, which I had not touched. Restored it with git.
- (minor) `yarn playwright test` failed: the project's Playwright wants chromium_headless_shell-1217, the workstation has 1243. Ran the e2e tests through a temporary config with `executablePath`, deleted afterwards.
- (minor) The graph had no product-wide node: its root feature was only "Find and pin discussions", so rules for every form and message had nowhere to hang. Added root `APP` and moved `POL-DISC-CODE` onto it.
- (minor) Guess: "every form that can be closed" also covers leaving by Back and reload/tab close (the latter can only show the browser's own dialog).
- (minor) Guess: Enter in the create form, which used to submit, now saves a draft.
EOF
ursus context DOM-DRAFT API-DRAFT DRAFT-API DRAFT-UI POL-UNSAVED --rule-titles | tail -25; ursus check --strict; ursus fmt --check && echo fmt-ok; ursus affected --since HEAD | head -8
git add -A; git status --short
git commit -q -F - <<'EOF'
Add discussion drafts and ask before discarding form input

Drafts can be saved, edited, deleted and published; only their author can
learn that they exist. Every form drawer asks "Discard changes?" before
typed or changed input is lost.

Also in the mocked API: DELETE is limited to the caller's team, a comment
on an unknown or invisible discussion is refused, and signing out clears
cached data.

Open decisions:
- Enter in the create form saves a draft (alternative: submit as before) - DRAFT-UI
- Publish takes one click (alternative: confirmation) - DRAFT-UI
- Publishing a published discussion succeeds, changes nothing (alternative: 400) - API-DRAFT
- Comment on an unknown discussion answers 404, was 200 with a stored comment (needed so a draft answers like an unknown id) - API-DRAFT
- PATCH/DELETE of an invisible discussion answer 200 null, as for unknown ids (alternative: 404 for both) - API-DRAFT
- Back and reload count as closing a form (alternative: only the drawer's controls) - POL-UNSAVED
- A form counts as sent only once sending succeeded - POL-UNSAVED
- Added a product root APP so app-wide rules bind everything; POL-DISC-CODE moved from DISC to it
EOF
ursus sync --code apps/react-vite/src apps/react-vite/.storybook; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 3574 chars</summary>

````
Rules: the shared ones
In: APP

# Binding: rules, by title (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work
- POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
- POL-SUCCESS-MSG [policy]: No new success messages

Shared rules, which bind every node above: POL-DISC-CODE, POL-DRAFT-PRIVATE, POL-UNSAVED, POL-SUCCESS-MSG

# Groups these nodes are in

## DRAFT [feature]: Drafts

Preparing a discussion before the team sees it.

## APP [feature]: Team discussion app

The product: the team collaboration app in apps/react-vite, including the mocked API that stands in for the backend.

Other work in it: DISC (Find and pin discussions)

What to run when the work is done: the same command with `--checks`
ok: 0 error(s), 0 warning(s)
fmt-ok
Changed: DOM-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-WRITE, APP, DRAFT, DOM-DRAFT, POL-DRAFT-PRIVATE, API-DRAFT, DRAFT-API, DRAFT-UI, POL-UNSAVED, POL-SUCCESS-MSG
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
API-DISC-LIST	GET /discussions with search, sort and page	via DOM-DISC-LIST
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via API-DISC-PIN

M  apps/react-vite/.storybook/preview.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
A  apps/react-vite/src/components/ui/form/__tests__/form-drawer-discard.test.tsx
A  apps/react-vite/src/components/ui/form/discard-changes-guard.tsx
A  apps/react-vite/src/components/ui/form/form-dirty-context.ts
M  apps/react-vite/src/components/ui/form/form-drawer.tsx
M  apps/react-vite/src/components/ui/form/form.tsx
M  apps/react-vite/src/features/discussions/api/create-discussion.ts
A  apps/react-vite/src/features/discussions/api/publish-discussion.ts
M  apps/react-vite/src/features/discussions/components/create-discussion.tsx
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/discussions/components/publish-discussion.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
M  apps/reac
... [1074 more characters]
````
</details>

Drafts are built in `apps/react-vite`, and the discard question is on every form drawer. Code and spec graph are in one commit.

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit". A draft shows "Draft" in its list row and has a "Publish" button on its page. It has no Pin button and no comments section.
- **API:** it takes `draft: true` and `PUT /discussions/:id/publish`, and returns `draft` on every discussion. Pinning or commenting on a draft gives 400.
- **Privacy:** others don't see a draft in lists, searches or totals. A request by ID gets the same answer as for a discussion that doesn't exist.
- **Lost text:** Close, X, Escape, clicking outside and Back now ask "Discard changes?" if something changed. Reloading or closing the tab shows the browser's own warning.
- **Messages:** saving a draft and publishing show no success message.

**Problems I found and fixed along the way**
- After signing out, the next person in the same tab could have been shown cached drafts. Signing out now clears the cached data.
- Any admin could delete another team's discussion through the mocked API. Deleting is now limited to the caller's team.

**Decided for you (please overrule if you disagree)**
- **Enter in the create form saves a draft.** It used to submit, and publishing by a stray key can't be undone.
- **Publish takes one click**, with no confirmation. Since there's no way back to a draft, you may want one.
- **Publishing something already published** succeeds and changes nothing.
- **Commenting on an unknown discussion** now gives 404. It used to return 200 and store the comment.
- **Editing or deleting a discussion you can't see** returns 200 with `null`, as an unknown ID already did.
- **A form counts as sent** only once sending succeeds, so a failed or still-pending send asks before closing.
- **Spec graph:** I added a product-wide root, `APP`, so the rules about forms and messages apply to everything.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 97 of 97 passed |
| `yarn check-types`, `yarn lint` | clean |
| End-to-end tests (`yarn playwright test`) | 3 of 3 passed, using a temporary config for the installed Chromium |
| Deliberately breaking the new behaviour | all 25 breakages made a test fail |
| `ursus check --strict`, `fmt --check`, `sync` | ok |

I also tried the draft and discard flow in a real browser, with no page errors. I changed the Storybook preview to use the same kind of router as the app, which the Back warning needs, but I didn't run Storybook.

The work log is in `/work/handoff/worklog.md`.
