# 1 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -3; git status --short; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls . specgraph apps/react-vite /opt/ursus/docs /work/handoff; ursus --help
````
<details><summary>result, 18434 chars</summary>

````
4986c9a feat(react-vite): draft discussions and discard confirmation
ab15bf4 Initial commit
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and b
... [15934 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 20941 chars</summary>

````
# Nodes

APP [feature]: Team collaboration app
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
  DRAFT [feature]: Draft discussions
    API-DISC-DRAFT [api_contract]: Draft requests of the discussions and comments API
    DOM-DISC-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API saves, publishes and protects drafts
    DRAFT-SIGNOUT [behavior]: Signing out drops the data the browser holds
    DRAFT-UI [behavior]: Admins save drafts in the form and publish them on their page
  FORMS [feature]: Forms
    FORM-DISCARD [behavior]: A form drawer with changes asks before it goes away

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with
... [18441 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context POL-DISC-CODE POL-DRAFT-PRIVATE POL-NOTIFY POL-DISCARD DOM-DISC-DRAFT API-DISC-DRAFT DRAFT-UI DRAFT-API DRAFT-SIGNOUT FORM-DISCARD DISC-API-LIST DISC-PIN-UI DISC-API-WRITE
````
<details><summary>result, 15302 chars</summary>

````
# POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.


# POL-DRAFT-PRIVATE [policy, hard]: Nobody but its author may learn that a draft exists

Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its title or content, not through a number that includes it, not through an error, a status code or a limit, and not in any other way. This binds every request, page, count and message, also those added later. Whoever else uses the address of a draft, for any request, gets the same answer as for a discussion that does not exist. This includes what the app has loaded in a tab in which the author then signs out.


# POL-NOTIFY [policy, hard]: Nothing new announces success

Whatever is added to the app from now on raises no notification that something has worked, because people can see it. Notifications about errors are fine. The success notifications that stay are exactly these actions: Submit of Create Discussion, update discussion, delete discussion, pin, unpin, create comment, delete comment, update profile and delete user. Another way to do one of them (such as saving a draft) is something new and ra
... [12802 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src e2e __mocks__ -type f | grep -v assets | sort; 
````
<details><summary>result, 10573 chars</summary>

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
... [8073 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,teams,auth}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 27558 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
  canSeeDiscussion,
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

// the discussion with this id, if it is a draft that the user must not see
const isHiddenDraft = (discussionId: string, userId?: string) => {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: discussionId } },
  });
  return !!discussion && !canSeeDiscussion(discussion, userId);
};

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const publish = async (
  cookies: Record<string, string>,
  discussionId: string,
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
    if (!discussion || !canSeeDiscussion(
... [25058 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/* features/discussions/components/* features/discussions/api/*
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (36.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b633c648-b212-46df-b668-ae7be36306e9/tool-results/b1u3vkrwb.txt

Preview (start and end):
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Comment } from '@/types/api';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const createCommentInputSchema = z.object({
  discussionId: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

[… 34.5KB omitted …]
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: unpinDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const updateDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type UpdateDiscussionInput = z.infer<typeof updateDiscussionInputSchema>;

export const updateDiscussion = ({
  data,
  discussionId,
}: {
  data: UpdateDiscussionInput;
  discussionId: string;
}): Promise<Discussion> => {
  return api.patch(`/discussions/${discussionId}`, data);
};

type UseUpdateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof updateDiscussion>;
};

export const useUpdateDiscussion = ({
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
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/*/* app/routes/app/discussions/*.tsx app/routes/app/{users,profile,dashboard}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx lib/{auth,authorization}.tsx utils/format.ts components/ui/form/{form-drawer,discard-changes-guard}.tsx components/layouts/dashboard-layout.tsx
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b633c648-b212-46df-b668-ae7be36306e9/tool-results/bpnsabsjl.txt

Preview (start and end):
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getUsersQueryOptions } from './get-users';

export type DeleteUserDTO = {
  userId: string;
};

export const deleteUser = ({ userId }: DeleteUserDTO) => {
  return api.delete(`/users/${userId}`);
};

type UseDeleteUserOptions = {
  mutationConfig?: MutationConfig<typeof deleteUser>;
};

export const useDeleteUser = ({
[… 31.1KB omitted …]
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
cd /work/bulletproof-react/apps/react-vite/src; cat testing/{test-utils.tsx,data-generators.ts,setup-tests.ts} app/routes/app/discussions/__tests__/{discussions-page.tsx,discussions.test.tsx,discussion.test.tsx}; cat testing/mocks/handlers/__tests__/discussions-draft.test.ts | head -90
````
<details><summary>result, 16125 chars</summary>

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
... [13625 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/b633c648-b212-46df-b668-ae7be36306e9/tool-results/b1u3vkrwb.txt"
}
````
<details><summary>result, 42751 chars</summary>

````
1	import { useMutation, useQueryClient } from '@tanstack/react-query';
2	import { z } from 'zod';
3	
4	import { api } from '@/lib/api-client';
5	import { MutationConfig } from '@/lib/react-query';
6	import { Comment } from '@/types/api';
7	
8	import { getInfiniteCommentsQueryOptions } from './get-comments';
9	
10	export const createCommentInputSchema = z.object({
11	  discussionId: z.string().min(1, 'Required'),
12	  body: z.string().min(1, 'Required'),
13	});
14	
15	export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;
16	
17	export const createComment = ({
18	  data,
19	}: {
20	  data: CreateCommentInput;
21	}): Promise<Comment> => {
22	  return api.post('/comments', data);
23	};
24	
25	type UseCreateCommentOptions = {
26	  discussionId: string;
27	  mutationConfig?: MutationConfig<typeof createComment>;
28	};
29	
30	export const useCreateComment = ({
31	  mutationConfig,
32	  discussionId,
33	}: UseCreateCommentOptions) => {
34	  const queryClient = useQueryClient();
35	
36	  const { onSuccess, ...restConfig } = mutationConfig || {};
37	
38	  return useMutation({
39	    onSuccess: (...args) => {
40	      queryClient.invalidateQueries({
41	        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
42	      });
43	      onSuccess?.(...args);
44	    },
45	    ...restConfig,
46	    mutationFn: createComment,
47	  });
48	};
49	import { useMutation, useQueryClient } from '@tanstack/react-query';
50	
51	import { api } from '@/lib/api-client';
52	import { MutationConfig } from '@/lib/react-query';
53	
54	import { getInfiniteCommentsQueryOptions } from './get-comments';
55	
56	export const deleteComment = ({ commentId }: { commentId: string }) => {
57	  return api.delete(`/comments/${commentId}`);
58	};
59	
60	type UseDeleteCommentOptions = {
61	  discussionId: string;
62	  mutationConfig?: MutationConfig<typeof deleteComment>;
63	};
64	
65	export const useDeleteComment = ({
66	  mutationConfig,
67	  discussionId,
68	}: UseDeleteCommentOptions) => {
69	  const queryClient = useQueryClient();
70	
71	  const { onSuccess, ...restConfig } = mutationConfig || {};
72	
73	  return useMutation({
74	    onSuccess: (...args) => {
75	      queryClient.invalidateQueries({
76	        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
77	      });
78	      onSuccess?.(...args);
79	    },
80	    ...restConfig,
81	    mutationFn: deleteComment,
82	  });
83	};
84	import { infiniteQueryOptions, useInfiniteQuery } from '@tanstack/
... [40251 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/b633c648-b212-46df-b668-ae7be36306e9/tool-results/bpnsabsjl.txt"
}
````
<details><summary>result, 38847 chars</summary>

````
1	import { useMutation, useQueryClient } from '@tanstack/react-query';
2	
3	import { api } from '@/lib/api-client';
4	import { MutationConfig } from '@/lib/react-query';
5	
6	import { getUsersQueryOptions } from './get-users';
7	
8	export type DeleteUserDTO = {
9	  userId: string;
10	};
11	
12	export const deleteUser = ({ userId }: DeleteUserDTO) => {
13	  return api.delete(`/users/${userId}`);
14	};
15	
16	type UseDeleteUserOptions = {
17	  mutationConfig?: MutationConfig<typeof deleteUser>;
18	};
19	
20	export const useDeleteUser = ({
21	  mutationConfig,
22	}: UseDeleteUserOptions = {}) => {
23	  const queryClient = useQueryClient();
24	
25	  const { onSuccess, ...restConfig } = mutationConfig || {};
26	
27	  return useMutation({
28	    onSuccess: (...args) => {
29	      queryClient.invalidateQueries({
30	        queryKey: getUsersQueryOptions().queryKey,
31	      });
32	      onSuccess?.(...args);
33	    },
34	    ...restConfig,
35	    mutationFn: deleteUser,
36	  });
37	};
38	import { queryOptions, useQuery } from '@tanstack/react-query';
39	
40	import { api } from '@/lib/api-client';
41	import { QueryConfig } from '@/lib/react-query';
42	import { User } from '@/types/api';
43	
44	export const getUsers = (): Promise<{ data: User[] }> => {
45	  return api.get(`/users`);
46	};
47	
48	export const getUsersQueryOptions = () => {
49	  return queryOptions({
50	    queryKey: ['users'],
51	    queryFn: getUsers,
52	  });
53	};
54	
55	type UseUsersOptions = {
56	  queryConfig?: QueryConfig<typeof getUsersQueryOptions>;
57	};
58	
59	export const useUsers = ({ queryConfig }: UseUsersOptions = {}) => {
60	  return useQuery({
61	    ...getUsersQueryOptions(),
62	    ...queryConfig,
63	  });
64	};
65	import { useMutation } from '@tanstack/react-query';
66	import { z } from 'zod';
67	
68	import { api } from '@/lib/api-client';
69	import { useUser } from '@/lib/auth';
70	import { MutationConfig } from '@/lib/react-query';
71	
72	export const updateProfileInputSchema = z.object({
73	  email: z.string().min(1, 'Required').email('Invalid email'),
74	  firstName: z.string().min(1, 'Required'),
75	  lastName: z.string().min(1, 'Required'),
76	  bio: z.string(),
77	});
78	
79	export type UpdateProfileInput = z.infer<typeof updateProfileInputSchema>;
80	
81	export const updateProfile = ({ data }: { data: UpdateProfileInput }) => {
82	  return api.patch(`/users/profile`, data);
83	};
84	
85	type UseUpdateProfileOptions = {
86	  mutationConfig?: MutationConfig<typeof updatePr
... [36347 more characters]
````
</details>

I've read the graph, the rules and the code. Next I'm checking a few remaining behaviours (pagination, query caching, lint setup), then writing the spec nodes before any code.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/table/{pagination,table}.tsx src/lib/react-query.ts src/lib/api-client.ts; ls ../../.husky .husky 2>/dev/null; cat e2e/tests/smoke.spec.ts; cat src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx | head -80; grep -rn "author\|role: 'USER'" src --include=*.test.* | head -30; ursus context DISC-FRESH DEC-DISC-URL --checks | head -30
````
<details><summary>result, 21866 chars</summary>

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
... [19366 more characters]
````
</details>

Writing the spec first: three product-wide rules, the closing contract and behaviours, and updates to the nodes the request changes.


**12. Bash** 
````
cd /work/bulletproof-react
T='apps/react-vite'
V="cd $T && yarn vitest run"
H=src/testing/mocks/handlers/__tests__
R=src/app/routes/app/discussions/__tests__
set -e
ursus new policy POL-CLOSED --parent APP --severity hard --title "A closed discussion does not change" \
 --text "A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds every request and control, also those added later. The API refuses such a change with 409 and the message \`Discussion is closed\` and leaves the data unchanged, and the app does not offer it in the first place. Still possible: deleting the whole discussion, pinning and unpinning it, and reopening it. The name shown for a person is not part of the record (POL-FORMER-MEMBER)." \
 --verification "$V $H/discussions-close.test.ts" --assert "comment create, comment delete and edit answer 409 'Discussion is closed' for admins and members and change nothing" --assert "delete, pin and unpin still work on a closed discussion" \
 --verification "$V $R/discussion-close.test.tsx" --assert "a closed discussion's page offers no Update Discussion, Create Comment or Delete Comment"
ursus link POL-CLOSED constrains APP
ursus new policy POL-CONFIRM --parent APP --severity hard --title "What cannot be taken back asks first" \
 --text "Everything in the app that cannot be taken back asks first, also what is added later: a dialog with a \`Cancel\` button and a button that has the name of the action, such as \`Publish\`. Nothing happens until that button is pressed. The one exception is the dialog of POL-DISCARD, whose buttons are \`Discard\` and \`Keep editing\`. Creating something that can be deleted again (a discussion, a comment), and what the same user can switch back (pin, close) or edit again, is not such an action." \
 --verification "$V $R/discussions-draft.test.tsx" --assert "Publish opens a dialog with Cancel and Publish; Cancel publishes nothing" \
 --verification "$V src/features/users/components/__tests__/delete-user.test.tsx $R/discussion.test.tsx" --assert "deleting a user or a comment asks first"
ursus link POL-CONFIRM constrains APP
ursus new policy POL-COUNTS --parent APP --severity hard --title "Numbers of things are capped at 99+" \
 --text "Every number of things that the app shows, also those added later, is shown exactly up to 99 and as \`99+\` above it, as in \`99+ comments\`. It is about what is shown: page numbers are not numbers of things, and the API gives exact numbers." \
 --verification "$V src/utils/__tests__/format.test.ts" --assert "99 is shown as 99, 100 and more as 99+"
ursus link POL-COUNTS constrains APP
ursus new policy POL-FORMER-MEMBER --parent APP --severity hard --title "People who left are Former member" \
 --text "Wherever the app or the API names a person who is not in the team any more, also in places added later, it says \`Former member\`. In the AP
... [5676 more characters]
````
<details><summary>result, 4759 chars</summary>

````
created nodes/policies/POL-CLOSED.json
linked
created nodes/policies/POL-CONFIRM.json
linked
created nodes/policies/POL-COUNTS.json
linked
created nodes/policies/POL-FORMER-MEMBER.json
linked
created nodes/features/CLOSED.json
error: not a valid domain node:
  : "verification" is a required property
  a domain is made with --title --text --verification
error: not a valid api_contract node:
  : "verification" is a required property
  a api_contract is made with --title --text --verification
created nodes/behaviors/CLOSE-API.json
note: CLOSE-API implements API-DISC-CLOSE: there is no node API-DISC-CLOSE yet. Create it, or `ursus unlink CLOSE-API implements API-DISC-CLOSE`; until then `ursus check` fails
note: CLOSE-API implements DOM-DISC-CLOSED: there is no node DOM-DISC-CLOSED yet. Create it, or `ursus unlink CLOSE-API implements DOM-DISC-CLOSED`; until then `ursus check` fails
created nodes/behaviors/CLOSE-UI.json
created nodes/behaviors/DISC-COMMENT-COUNT.json
edited
edited
edited
FAIL: 2 error(s), 0 warning(s)
ERROR [missing_target] CLOSE-API.links.implements -> API-DISC-CLOSE: no such node
ERROR [missing_target] CLOSE-API.links.implements -> DOM-DISC-CLOSED: no such node
Changed: API-DISC-LIST, DISC-PIN-UI, DRAFT-UI, POL-CLOSED, POL-CONFIRM, POL-COUNTS, POL-FORMER-MEMBER, CLOSED, CLOSE-API, CLOSE-UI, DISC-COMMENT-COUNT
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
POL-CLOSED	A closed discussion does not change	binds 20 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 20 nodes
POL-COUNTS	Numbers of things are capped at 99+	binds 20 nodes
POL-FORMER-MEMBER	People who left are Former member	binds 20 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

API-DISC-LIST [api_contract]: GET /discussions with search, sort and page (in DISC, constrains DISC-API-LIST, constrains DISC-API-PIN, constrains DISC-API-WRITE, constra
... [2259 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react
V="cd apps/react-vite && yarn vitest run"
H=src/testing/mocks/handlers/__tests__
ursus new domain DOM-DISC-CLOSED --parent CLOSED --title "Closed discussion" \
 --text "A published discussion is open or closed (\`closed: boolean\`, false when created, shared by everyone in the team). Only an ADMIN of the discussion's team can close or reopen it. What a closed discussion allows is in POL-CLOSED. A draft cannot be closed. Deleting, pinning and the order of the list do not depend on it." \
 --verification "$V $H/discussions-close.test.ts" --assert "new discussions are open; only an admin of the team closes and reopens; a draft cannot be closed"
ursus new api_contract API-DISC-CLOSE --parent CLOSED --title "Close and reopen endpoints" \
 --text "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; neither takes a body; success is 200 with the updated discussion. Closing a closed one and reopening an open one succeed and change nothing. Refusals leave the data unchanged and answer \`{ message }\`: 401 when not signed in; 403 for a signed-in non-admin; 404 \`Discussion not found\` when the caller cannot see such a discussion in their team; for the author of a draft, closing it answers 400 \`You cannot close a draft\`. Every discussion in every answer has the field \`closed\`; create and edit requests cannot set it. On a closed discussion, PATCH {API_URL}/discussions/:id, POST {API_URL}/comments on it and DELETE {API_URL}/comments/:id of one of its comments answer 409 \`Discussion is closed\`." \
 --verification "$V $H/discussions-close.test.ts" --assert "status codes and messages as stated, closed in every discussion answer"
ursus check --strict; ursus context --since HEAD --titles | sed -n '/CLOSE/p'
````
<details><summary>result, 700 chars</summary>

````
created nodes/domains/DOM-DISC-CLOSED.json
created nodes/api_contracts/API-DISC-CLOSE.json
ok: 0 error(s), 0 warning(s)
POL-CLOSED [policy]: A closed discussion does not change (in APP, constrains APP)
CLOSED [feature]: Closed discussions (in APP)
CLOSE-API [behavior]: The mocked API closes, reopens and freezes discussions (in CLOSED, implements API-DISC-CLOSE, implements DOM-DISC-CLOSED)
CLOSE-UI [behavior]: Admins close and reopen a discussion on its page (in CLOSED, depends_on CLOSE-API)
DOM-DISC-CLOSED [domain]: Closed discussion (in CLOSED)
API-DISC-CLOSE [api_contract]: Close and reopen endpoints (in CLOSED)
- POL-CLOSED [policy]: A closed discussion does not change (binds all of them)
````
</details>

Spec checks clean. Now the code, starting with the mocked API.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/edit.py <<'EOF'
import sys
def sub(f, old, new, count=1):
    s = open(f).read()
    n = s.count(old)
    assert n == count or (count == 0 and n), (f, old, n)
    s = s.replace(old, new)
    open(f, 'w').write(s)

sub('src/testing/mocks/db.ts', "    draft: Boolean,\n", "    draft: Boolean,\n    closed: Boolean,\n")

f='src/testing/mocks/utils.ts'
s=open(f).read()
s+='''
// all that is said about somebody who is not in the team
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

const findMember = (userId: string, teamId: string) =>
  db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });

export const presentAuthor = (authorId: string, teamId: string) => {
  const member = findMember(authorId, teamId);
  return member ? sanitizeUser(member) : formerMember();
};

// for answers that carry `authorId`: it must not identify a former member
export const hideFormerAuthorId = <T extends { authorId: string }>(
  entity: T | null,
  teamId: string,
) => {
  if (!entity || findMember(entity.authorId, teamId)) return entity;
  const { authorId: _, ...rest } = entity;
  return rest;
};

export const closedDiscussion = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
'''
s=s.replace("import { delay } from 'msw';","import { HttpResponse, delay } from 'msw';")
open(f,'w').write(s)

f='src/testing/mocks/handlers/discussions.ts'
sub(f, """  sanitizeUser,
  networkDelay,
  canSeeDiscussion,
""", """  networkDelay,
  canSeeDiscussion,
  closedDiscussion,
  hideFormerAuthorId,
  presentAuthor,
""")
s=open(f).read()
a=s.index('const findAuthor'); b=s.index('// the discussion with this id, if it is a draft')
s=s[:a]+s[b:]
open(f,'w').write(s)

# answers of publish and pin
sub(f, """    if (!discussion.draft) {
      return HttpResponse.json(discussion);
    }""", """    if (!discussion.draft) {
      return HttpResponse.json(hideFormerAuthorId(discussion, user.teamId));
    }""")
sub(f, """    if (discussion.pinned === pinned) {
      return HttpResponse.json(discussion);
    }""", """    if (discussion.pinned === pinned) {
      return HttpResponse.json(hideFormerAuthorId(discussion, user.teamId));
    }""")
sub(f, """    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    return HttpResponse.json(result);""", """    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('discussion');
    return HttpResponse.json(hideFormerAuthorId(result, user.teamId));""")

sub(f, "export const discussionsHandlers = [", """const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
  closed: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    if (user?.role !== 'ADMIN') {
      retu
... [14907 more characters]
````
<details><summary>result, 1710 chars</summary>

````
 M src/app/routes/app/discussions/discussion.tsx
 M src/features/comments/api/create-comment.ts
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/behaviors/DRAFT-UI.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/features/DISC.json
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? ../../specgraph/nodes/api_contracts/API-DISC-CLOSE.json
?? ../../specgraph/nodes/behaviors/CLOSE-API.json
?? ../../specgraph/nodes/behaviors/CLOSE-UI.json
?? ../../specgraph/nodes/behaviors/DISC-COMMENT-COUNT.json
?? ../../specgraph/nodes/domains/DOM-DISC-CLOSED.json
?? ../../specgraph/nodes/features/CLOSED.json
?? ../../specgraph/nodes/policies/POL-CLOSED.json
?? ../../specgraph/nodes/policies/POL-CONFIRM.json
?? ../../specgraph/nodes/policies/POL-COUNTS.json
?? ../../specgraph/nodes/policies/POL-FORMER-MEMBER.json
````
</details>

Types pass. Now the tests, starting with a look at the existing draft UI tests, which need updating for the Publish dialog.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-draft.test.tsx; sed -n 1,60p testing/mocks/handlers/__tests__/discussions-list.test.ts
````
<details><summary>result, 7104 chars</summary>

````
import { useNotifications } from '@/components/ui/notifications';
import { paths } from '@/config/paths';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussion';

import { renderDiscussions, rowTitles } from './discussions-page';

const LIST = '/app/discussions';
const PAGE = '/app/discussions/:discussionId';

const successes = () =>
  useNotifications.getState().notifications.filter((n) => n.type === 'success');

const fillAndSave = async () => {
  await userEvent.click(
    screen.getByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog', {
    name: 'Create Discussion',
  });
  await userEvent.type(within(drawer).getByLabelText('Title'), 'Delicate');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'Matter');
  await userEvent.click(
    within(drawer).getByRole('button', { name: 'Save as draft' }),
  );
  return drawer;
};

const openDraftPage = async () => {
  const user = await createUser({ role: 'ADMIN' });
  const draft = await createDiscussion({
    title: 'Delicate',
    draft: true,
    teamId: user.teamId,
    authorId: user.id,
    createdAt: new Date(2024, 0, 1).getTime(),
  });
  await renderApp(<DiscussionRoute />, {
    user,
    path: PAGE,
    url: paths.app.discussion.getHref(draft.id),
  });
  await screen.findByRole('button', { name: 'Publish' });
  return draft;
};

test('Save as draft saves a draft and the row says Draft without Pin, with no success notification', async () => {
  await renderDiscussions({ titles: [] });

  const drawer = await fillAndSave();

  // while saving, both buttons are disabled
  await waitFor(() =>
    expect(
      within(drawer).getByRole('button', { name: /save as draft/i }),
    ).toBeDisabled(),
  );
  expect(
    within(drawer).getByRole('button', { name: /submit/i }),
  ).toBeDisabled();

  await waitFor(() => expect(drawer).not.toBeInTheDocument(), {
    timeout: 4000,
  });
  const row = await screen.findByRole(
    'row',
    { name: /delicate/i },
    { timeout: 4000 },
  );
  expect(within(row).getByText('Draft', { exact: true })).toBeInTheDocument();
  expect(
    within(row).queryByRole('button', { name: 'Pin' }),
  ).not.toBeInTheDocument();
  expect(
    within(row).getByRole('button', { name: 'Delete Discussion' }),
  ).toBeInTheDocument();
  expect(
    db.discussion.f
... [4604 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > /tmp/t.py <<'EOF'
H='testing/mocks/handlers/__tests__/'
R='app/routes/app/discussions/__tests__/'
f=R+'discussions-draft.test.tsx'
s=open(f).read()
confirm='''const confirmPublish = async () => {
  const dialog = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Publish' }),
  );
};

test('Save as draft saves'''
s=s.replace("test('Save as draft saves",confirm,1)
s=s.replace("""  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));

  expect(""","""  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
  await confirmPublish();

  expect(""",1)
s=s.replace("""    await screen.findByRole('button', { name: 'Publish' }, { timeout: 4000 }),
  );
""","""    await screen.findByRole('button', { name: 'Publish' }, { timeout: 4000 }),
  );
  await confirmPublish();
""",1)
s=s.replace("""test('after publishing, the list""","""test('Publish asks first, and Cancel publishes nothing', async () => {
  const { id } = await openDraftPage();
  const publishRequests: string[] = [];
  server.events.on('request:start', ({ request }) => {
    if (request.url.endsWith('/publish')) publishRequests.push(request.url);
  });

  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
  const dialog = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  expect(
    within(dialog).getByRole('button', { name: 'Publish' }),
  ).toBeInTheDocument();
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Cancel' }),
  );

  await waitFor(() => expect(dialog).not.toBeInTheDocument());
  expect(publishRequests).toEqual([]);
  expect(
    db.discussion.findFirst({ where: { id: { equals: id } } })?.draft,
  ).toBe(true);
});

test('after publishing, the list""")
s=s.replace("import { db } from '@/testing/mocks/db';\n","import { db } from '@/testing/mocks/db';\nimport { server } from '@/testing/mocks/server';\n")
open(f,'w').write(s)

open(H+'request.ts','w').write('''import Cookies from 'js-cookie';

import { env } from '@/config/env';

import { AUTH_COOKIE } from '../../utils';

// a request as the signed-in user, see `loginAsUser`
export const request = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: {
      'Content-Type': 'application/json',
      Cookie: `${AUTH_COOKIE}=${Cookies.get(AUTH_COOKIE) ?? ''}`,
    },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};
''')

open(H+'discussions-close.test.ts','w').write('''import { createComment } from '@/testing/data-generators';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { db } from '../../db';

import { request } from './request';

const CLOSED = { status: 409, body: { message: 'Discus
... [21331 more characters]
````
<details><summary>result, 3766 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussion-close.test.tsx 27ms
src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx 29ms
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx 35ms
src/features/users/components/__tests__/delete-user.test.tsx 4ms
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
              [36m>[39m
                [0mSearch discussions[0m
              [36m</label>[39m
              [36m<input[39m
                [33mclass[39m=[32m"h-9 rounded-md border border-input bg-white px-3 py-1 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"[39m
                [33mid[39m=[32m"discussions-search"[39m
                [33mtype[39m=[32m"search"[39m
                [33mvalue[39m=[32m""[39m
              [36m/>[39m
            [36m</div>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[
... [1266 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn vitest run 2>&1 | grep -E "FAIL|Error:|✗|×|Unable|Expected|Received|^ ❯ src|Tests " | head -50
````
<details><summary>result, 1954 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts  (6 tests | 1 failed) 4774ms
   × refusals of close and reopen change nothing 216ms
 ❯ src/app/routes/app/discussions/__tests__/discussion-close.test.tsx  (7 tests | 1 failed) 9459ms
   × only the row of a closed discussion says Closed 4471ms
     → Unable to find an element with the text: Shut. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 6239ms
   × should create, render and delete discussions 6238ms
     → Unable to find role="row" and name "Vision-oriented holistic protocol December 25, 2026 1:12 AM View Pin Delete Discussion"
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/testing/mocks/handlers/__tests__/discussions-close.test.ts > refusals of close and reopen change nothing
AssertionError: expected { status: 404, …(1) } to deeply equal { status: 401, …(1) }
- Expected
+ Received
 ❯ src/testing/mocks/handlers/__tests__/discussions-close.test.ts:77:3
 FAIL  src/app/routes/app/discussions/__tests__/discussion-close.test.tsx > only the row of a closed discussion says Closed
TestingLibraryElementError: Unable to find an element with the text: Shut. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 ❯ src/app/routes/app/discussions/__tests__/discussion-close.test.tsx:140:29
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
TestingLibraryElementError: Unable to find role="row" and name "Vision-oriented holistic protocol December 25, 2026 1:12 AM View Pin Delete Discussion"
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:55:30
      Tests  3 failed | 127 passed (130)
````
</details>

Three failures, all in test code: a leftover login cookie between tests, a flaky setup in my list test, and the existing row name, which now includes the comment count (the graph says to update it).


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/f.py <<'EOF'
def sub(f,o,n):
    s=open(f).read(); assert o in s,(f,o); open(f,'w').write(s.replace(o,n,1))
H='src/testing/mocks/handlers/__tests__/'
R='src/app/routes/app/discussions/__tests__/'
sub(H+'discussions-close.test.ts',"  await both(401, 'Unauthorized');","  Cookies.remove(AUTH_COOKIE);\n  await both(401, 'Unauthorized');")
sub(H+'discussions-close.test.ts',"import { createComment }","import Cookies from 'js-cookie';\n\nimport { createComment }")
sub(H+'discussions-close.test.ts',"import { db } from '../../db';\n","import { db } from '../../db';\nimport { AUTH_COOKIE } from '../../utils';\n")
f=R+'discussion-close.test.tsx'
s=open(f).read()
a=s.index("test('only the row of a closed")
s=s[:a]+'''test('only the row of a closed discussion says Closed', async () => {
  const user = await createUser({ role: 'ADMIN' });
  for (const [title, closed] of [
    ['Open', false],
    ['Shut', true],
  ] as const) {
    await createDiscussion({
      title,
      closed,
      teamId: user.teamId,
      authorId: user.id,
    });
  }
  await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
  });

  const shut = await screen.findByText('Shut', {}, { timeout: 4000 });
  const cell = shut.closest('td')!;
  expect(within(cell).getByText('Closed', { exact: true })).toBeInTheDocument();
  expect(screen.getAllByText('Closed')).toHaveLength(1);
}, 15000);
'''
s=s.replace("import { renderDiscussions } from './discussions-page';\n","")
s=s.replace("import DiscussionRoute from '../discussion';\n","import DiscussionRoute from '../discussion';\nimport DiscussionsRoute from '../discussions';\n")
open(f,'w').write(s)
sub(R+'discussions.test.tsx',"} View Pin Delete Discussion`","} 0 comments View Pin Delete Discussion`")
EOF
python3 /tmp/f.py; npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn vitest run 2>&1 | grep -E "FAIL|Error:|×|Unable|Expected|Received|^ ❯ src|Tests |Test Files" | head -30; yarn -s check-types; yarn -s lint
````
<details><summary>result (error), 263 chars</summary>

````
Exit code 1
 Test Files  33 passed (33)
      Tests  130 passed (130)

/work/bulletproof-react/apps/react-vite/src/testing/mocks/utils.ts
  137:21  error  '_' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/testing/mocks/utils.ts'
s=open(f).read()
o="""  const { authorId: _, ...rest } = entity;
  return rest;"""
assert o in s
s=s.replace(o,"""  const rest: Partial<T> = { ...entity };
  delete rest.authorId;
  return rest;""")
open(f,'w').write(s)
EOF
yarn -s lint && yarn -s check-types && echo LINT-TYPES-OK; which playwright; grep -n "webServer" -A8 playwright.config.ts; cat .env* e2e/tests/auth.setup.ts 2>/dev/null; ls -a
````
<details><summary>result, 2507 chars</summary>

````
LINT-TYPES-OK
/opt/node22/bin/playwright
50:  webServer: {
51-    command: `yarn dev --port ${PORT}`,
52-    timeout: 10 * 1000,
53-    port: PORT,
54-    reuseExistingServer: !process.env.CI,
55-  },
56-});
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
.
..
.env
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook
.vscode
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
ya
... [7 more characters]
````
</details>

All 130 tests, types and lint pass. Next, I'm breaking each stated property in the source on purpose to check that a test catches it.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/'; T=H+'__tests__/'; R='src/app/routes/app/discussions/__tests__/'
C=T+'discussions-close.test.ts'; F=T+'former-member.test.ts'; UI=R+'discussion-close.test.tsx'
M=[
 ('comment post allowed',H+'comments.ts','if (discussion.closed) {','if (false) {',C),
 ('comment delete allowed',H+'comments.ts','if (isClosed) {','if (false) {',C),
 ('edit allowed',H+'discussions.ts','if (isClosed) {','if (false) {',C),
 ('members can close',H+'discussions.ts',"""  closed: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    if (user?.role !== 'ADMIN') {""","""  closed: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    if (!user) {""",C),
 ('draft closable',H+'discussions.ts','if (closed && discussion.draft)','if (false)',C),
 ('former keeps authorId','src/testing/mocks/utils.ts','delete rest.authorId;','',F),
 ('any team member','src/testing/mocks/utils.ts','where: { id: { equals: userId }, teamId: { equals: teamId } },','where: { id: { equals: userId } },',F),
 ('delete user names',H+'users.ts','result && formerMember()','result',F),
 ('count all comments',H+'discussions.ts','where: { discussionId: { equals: discussion.id } },','where: {},',T+'discussions-list.test.ts'),
 ('cap 100','src/utils/format.ts','count > 99','count > 100','src/utils/__tests__/format.test.ts'),
 ('plural','src/features/discussions/components/discussions-list.tsx',"commentCount === 1 ?","false ?",R+'discussions-comment-count.test.tsx'),
 ('no list invalidate create','src/features/comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });",'',R+'discussions-comment-count.test.tsx'),
 ('no list invalidate delete','src/features/comments/api/delete-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });",'',R+'discussions-comment-count.test.tsx'),
 ('update offered','src/features/discussions/components/discussion-view.tsx','{!discussion.closed && (','{true && (',UI),
 ('create comment offered','src/features/comments/components/comments.tsx','{!closed && ','{',UI),
 ('delete comment offered','src/features/comments/components/comments-list.tsx','{!closed && (','{true && (',UI),
 ('close on draft','src/features/discussions/components/discussion-view.tsx','{!discussion.draft && (\n            <CloseDiscussion','{true && (\n            <CloseDiscussion',UI),
 ('members get button','src/features/discussions/components/close-discussion.tsx','[ROLES.ADMIN]','[ROLES.ADMIN, ROLES.USER]',UI),
 ('no row mark','src/features/discussions/components/discussions-list.tsx','{closed && (','{false && (',UI),
 ('publish direct','src/features/discussions/comp
... [819 more characters]
````
<details><summary>result, 630 chars</summary>

````
caught  comment post allowed
caught  comment delete allowed
caught  edit allowed
caught  members can close
caught  draft closable
caught  former keeps authorId
caught  any team member
caught  delete user names
caught  count all comments
caught  cap 100
caught  plural
caught  no list invalidate create
caught  no list invalidate delete
caught  update offered
caught  create comment offered
caught  delete comment offered
caught  close on draft
caught  members get button
caught  no row mark
caught  publish direct
caught  no forget on delete user
31
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true
````
</details>

Every deliberate break was caught. Now the end-to-end smoke test in a real browser.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts | head -48; PORT=3000; (PORT=3000 timeout 280 yarn playwright test --reporter=line 2>&1 | tail -30); git status --short --ignored | grep -v node_modules | grep '!!'
````
<details><summary>result, 2814 chars</summary>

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

yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

Running 3 tests using 2 workers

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

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-c
... [314 more characters]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('walkthrough', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Release date');
  await page.getByLabel('Body').fill('We ship on Friday.');
  await page.getByRole('button', { name: 'Save as draft' }).click();
  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.screenshot({ path: '/tmp/publish.png' });
  await page.getByRole('dialog').getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('Agreed');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText('Agreed')).toBeVisible();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeHidden();
  await page.screenshot({ path: '/tmp/closed.png' });
  await page.reload();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(page.getByRole('cell', { name: '1 comment' })).toBeVisible();
  await page.screenshot({ path: '/tmp/list.png' });
});
EOF
PORT=3000 timeout 280 yarn playwright test -c pw.tmp.config.ts --reporter=line 2>&1 | tail -30
````
<details><summary>result, 716 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts --reporter=line

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › walkthrough
[1A[2K  4 passed (30.6s)
Done in 31.31s.
````
</details>

**23. Read** 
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

**24. Read** 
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

**25. Read** 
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

Everything behaves as intended in the browser. Now I'll remove the temporary files, run the graph's listed checks and write the work log.


**26. Bash** 
````
cd /work/bulletproof-react; rm -rf apps/react-vite/pw.tmp.config.ts apps/react-vite/e2e/tests/zz-tmp.spec.ts apps/react-vite/test-results apps/react-vite/playwright-report apps/react-vite/e2e/.auth /tmp/{publish,closed,list}.png
ursus context --since HEAD --checks | grep -E '^cd ' ; ursus check --strict; ursus fmt --check; ursus affected --since HEAD | head -20; ursus lint | tail -15
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **ursus new, domain and api_contract** (minor): created DOM-DISC-CLOSED and API-DISC-CLOSE without `--verification`, going by the general description of the node types. Both were refused ("verification is a required property"), while nodes linking to them were already written. Wanted: the `ursus-author` skill to say which types require a check (it only says features and layers have none). Added checks and created them.
- **Playwright** (minor): `yarn playwright test` wants browser build 1217, which is not installed (and must not be downloaded). Ran with a temporary config setting `executablePath` to /opt/pw-browsers/chromium, then deleted it.
- **Request vs. POL-DISCARD** (minor, guessed): "everything that can't be taken back asks first ... with a Cancel button" meets the existing discard dialog (`Discard` / `Keep editing`). Kept that dialog and named it as the one exception in POL-CONFIRM.
- **"Can't be taken back"** (minor, guessed): Submit in Create Discussion also publishes without a way back to a draft. Treated creating as not irreversible (it can be deleted) and added no dialog.
EOF
git status --short
````
<details><summary>result, 6168 chars</summary>

````
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # API-DISC-LIST, DOM-DISC-LIST
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  # DISC-PIN-UI
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # DRAFT-UI, POL-CONFIRM
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts  # POL-CLOSED, CLOSE-API, DOM-DISC-CLOSED, API-DISC-CLOSE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx  # POL-CLOSED, CLOSE-UI
cd apps/react-vite && yarn vitest run src/features/users/components/__tests__/delete-user.test.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx  # POL-CONFIRM
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts  # POL-COUNTS
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts  # POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/former-member.test.tsx  # POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts -t comment  # DISC-COMMENT-COUNT
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx  # DISC-COMMENT-COUNT
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t notification  # POL-NOTIFY
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx  # POL-DISCARD
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  # DOM-DISC-PIN, API-DISC-PIN
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  # DEC-DISC-URL
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DISC-PIN-UI, DRAFT-UI, POL-CLOSED, POL-CONFIRM, POL-COUNTS, POL-FORMER-MEMBER, CLOSED, CLOSE-API, CLOSE-UI, DISC-COMMENT-COUNT, DOM-DISC-CLOSED, API-DISC-CLOSE
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pa
... [3668 more characters]
````
</details>

The graph checks are clean. DISC-API-LIST, the one dependent node flagged for re-reading, still holds: the comment count has its own node. Final run and commit.


**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | grep -E "Tests |Test Files"; yarn -s check-types && yarn -s lint && echo LINT-TYPES-OK; cd ../..
git add -A apps/react-vite specgraph && git commit -q -F - <<'EOF'
feat(react-vite): closed discussions, comment counts, former members

Admins can close and reopen a discussion; a closed one refuses every
change with 409. Publishing a draft asks first. The list shows comment
counts, and people who left the team appear as "Former member".

Open decisions:
- A draft cannot be closed (400), alternative: allow it (API-DISC-CLOSE)
- Close and reopen act at once, without a dialog, since each undoes the other (CLOSE-UI, POL-CONFIRM)
- Creating a discussion or comment does not ask, although Submit publishes, alternative: confirm it (POL-CONFIRM)
- The discard dialog keeps `Discard` / `Keep editing` instead of `Cancel` (POL-CONFIRM)
- A closed discussion's page also says `Closed` (CLOSE-UI)
- Authors' displayed names are not part of the frozen record (POL-CLOSED)
- The API gives exact numbers, only the app caps at 99+ (POL-COUNTS, DISC-COMMENT-COUNT)
- Comments are a column after Created At, including `0 comments` (DISC-COMMENT-COUNT)
- Former members' `authorId` is left out too, people moved to another team count as former, and the answer to removing a user names them so (POL-FORMER-MEMBER)
EOF
git status --short; git log --stat --oneline -1 | tail -3; ursus sync --code apps/react-vite/src
````
<details><summary>result, 296 chars</summary>

````
 Test Files  33 passed (33)
      Tests  130 passed (130)
LINT-TYPES-OK
 specgraph/nodes/policies/POL-COUNTS.json           |  21 +++
 specgraph/nodes/policies/POL-FORMER-MEMBER.json    |  27 +++
 47 files changed, 1339 insertions(+), 70 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

All four changes are in `apps/react-vite` (app and mocked API), with the spec graph updated, in one commit.

**What's built**
- **Closing:** admins can close and reopen a discussion on its page, and closed ones say "Closed" in the list. While one is closed, the API answers new comments, comment deletions and edits with 409 `Discussion is closed`, and the app doesn't offer them. Deleting and pinning still work.
- **Publish:** it now asks first, with "Cancel" and "Publish". Deleting a discussion, comment or user already did.
- **Comment counts:** each row shows them, up to "99+ comments". The 99+ cap and the other new product-wide rules are in the graph, so later work has to follow them.
- **People who left:** they appear as "Former member", and the API sends nothing else about them.

**Decided for you (overrule any)**
- **No dialog on creating:** Submit in "Create Discussion" also publishes with no way back to a draft. I didn't count that as irreversible, because the discussion can be deleted. If accidental publishing happens there too, this is the one to change.
- **Discard dialog:** it keeps "Discard" / "Keep editing" rather than "Cancel".
- **Drafts:** they can't be closed.
- **Close and reopen:** neither asks first, since each undoes the other.
- **Closed page:** it also shows "Closed".
- **Exact counts:** the API returns the real number; only the app shows "99+".
- **Former members:** their `authorId` is left out too, and someone moved to another team counts as former.

**Checks**
- `yarn vitest run`: 130 of 130 pass.
- `yarn check-types` and `yarn lint`: clean.
- I broke 21 of the new behaviours in the source on purpose, and a test failed each time.
- Playwright: the existing tests and a temporary walkthrough of the new features passed (4 of 4). This needed a temporary config pointing at the preinstalled Chromium.
- `ursus check --strict` and `ursus sync`: ok.

**Problems I noticed that were already there (not fixed)**
- An admin can delete another team's discussions and comments through the API.
- `POST /comments` lets the client set the `authorId`.
- Members see no author or date on other people's comments, so they won't see "Former member" there either.

A page someone else already has open may still offer commenting just after you close the discussion. The API refuses it, and what they typed stays in the form.

The work log is in `/work/handoff/worklog.md`.
