# 3 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . specgraph apps/react-vite .claude/skills /work/handoff /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13562 chars</summary>

````
fa485d2 feat(react-vite): discussion drafts and protection of typed text
e4ae258 Initial commit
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--ba
... [11062 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 10224 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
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
  DRAFT [feature]: Discussion drafts
    API-DRAFT [api_contract]: Draft requests of the mocked API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API-HIDE [behavior]: The API hides drafts from everyone but the author
    DRAFT-API-WRITE [behavior]: The API saves, publishes and restricts drafts
    DRAFT-SIGNOUT [behavior]: Signing out forgets what was loaded
    DRAFT-UI [behavior]: Save a draft, see it marked, publish it
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  FORMS [feature]: Closing forms safely
    FORM-CLOSE [behavior]: Closing a changed form asks first
    FORM-LEAVE [behavior]: Leaving the page with a changed form asks first
    POL-KEEP-TEXT [policy]: Nobody loses what they have typed
  POL-QUIET [policy]: No new messages about success

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions of the app

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which
... [7724 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e generators __mocks__ mock-server.ts vite.config.ts
````
<details><summary>result, 10892 chars</summary>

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
... [8392 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussion-access,discussions,comments,users,auth,teams}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 27102 chars</summary>

````
import { db } from '../db';

type Caller = { id: string; teamId: string } | null | undefined;

// someone else's draft must look exactly like a discussion that does not exist,
// so every handler gets discussions through these two
export const isVisibleTo = (
  discussion: { draft: boolean; authorId: string },
  user: Caller,
) => !discussion.draft || discussion.authorId === user?.id;

export const findVisibleDiscussion = (discussionId: string, user: Caller) => {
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
  return discussion && isVisibleTo(discussion, user) ? discussion : null;
};
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

import { findVisibleDiscussion, isVisibleTo } from './discussion-access';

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

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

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

  try 
... [24602 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/*.ts* features/discussions/components/*.tsx features/users/components/*.tsx
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/160e3858-30ae-4883-817e-19f4d91836cf/tool-results/b5qvkg5jk.txt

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

[… 31.5KB omitted …]
            <Textarea
              label="Bio"
              error={formState.errors['bio']}
              registration={register('bio')}
            />
          </>
        )}
      </Form>
    </FormDrawer>
  );
};
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { formatDate } from '@/utils/format';

import { useUsers } from '../api/get-users';

import { DeleteUser } from './delete-user';

export const UsersList = () => {
  const usersQuery = useUsers();

  if (usersQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const users = usersQuery.data?.data;

  if (!users) return null;

  return (
    <Table
      data={users}
      columns={[
        {
          title: 'First Name',
          field: 'firstName',
        },
        {
          title: 'Last Name',
          field: 'lastName',
        },
        {
          title: 'Email',
          field: 'email',
        },
        {
          title: 'Role',
          field: 'role',
        },
        {
          title: 'Created At',
          field: 'createdAt',
          Cell({ entry: { createdAt } }) {
            return <span>{formatDate(createdAt)}</span>;
          },
        },
        {
          title: '',
          field: 'id',
          Cell({ entry: { id } }) {
            return <DeleteUser id={id} />;
          },
        },
      ]}
    />
  );
};
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/users.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form-drawer,form,unsaved-changes-guard,switch}.tsx components/ui/table/{table,pagination}.tsx utils/format.ts lib/{authorization.tsx,auth.tsx,api-client.ts}
````
<details><summary>result, 2220 chars</summary>

````
<persisted-output>
Output too large (33.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/160e3858-30ae-4883-817e-19f4d91836cf/tool-results/bnlqtjwzn.txt

Preview (start and end):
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
[… 31.1KB omitted …]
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
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ls nodes; cd ../apps/react-vite; ursus show POL-DRAFT-PRIVATE DRAFT DISC; ursus context DOM-DRAFT API-DRAFT DRAFT-UI DRAFT-API-WRITE FORM-CLOSE | sed -n '/DOM-DRAFT/,$p'
````
<details><summary>result, 11595 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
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
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "DRAFT",
      "path": "nodes/features/DRAFT.json",
      "expectedType": "feature"
    },
    {
      "id": "FORMS",
      "path": "nodes/features/FORMS.json",
      "expectedType": "feature"
    },
    {

... [9095 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/160e3858-30ae-4883-817e-19f4d91836cf/tool-results/b5qvkg5jk.txt"
}
````
<details><summary>result, 39095 chars</summary>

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
... [36595 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/160e3858-30ae-4883-817e-19f4d91836cf/tool-results/bnlqtjwzn.txt"
}
````
<details><summary>result, 39297 chars</summary>

````
1	import { QueryClient } from '@tanstack/react-query';
2	import { ErrorBoundary } from 'react-error-boundary';
3	import { useParams, LoaderFunctionArgs } from 'react-router';
4	
5	import { ContentLayout } from '@/components/layouts';
6	import { Spinner } from '@/components/ui/spinner';
7	import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
8	import { Comments } from '@/features/comments/components/comments';
9	import {
10	  useDiscussion,
11	  getDiscussionQueryOptions,
12	} from '@/features/discussions/api/get-discussion';
13	import { DiscussionView } from '@/features/discussions/components/discussion-view';
14	
15	export const clientLoader =
16	  (queryClient: QueryClient) =>
17	  async ({ params }: LoaderFunctionArgs) => {
18	    const discussionId = params.discussionId as string;
19	
20	    const discussionQuery = getDiscussionQueryOptions(discussionId);
21	    const commentsQuery = getInfiniteCommentsQueryOptions(discussionId);
22	
23	    const promises = [
24	      queryClient.getQueryData(discussionQuery.queryKey) ??
25	        (await queryClient.fetchQuery(discussionQuery)),
26	      queryClient.getQueryData(commentsQuery.queryKey) ??
27	        (await queryClient.fetchInfiniteQuery(commentsQuery)),
28	    ] as const;
29	
30	    const [discussion, comments] = await Promise.all(promises);
31	
32	    return {
33	      discussion,
34	      comments,
35	    };
36	  };
37	
38	const DiscussionRoute = () => {
39	  const params = useParams();
40	  const discussionId = params.discussionId as string;
41	  const discussionQuery = useDiscussion({
42	    discussionId,
43	  });
44	
45	  if (discussionQuery.isLoading) {
46	    return (
47	      <div className="flex h-48 w-full items-center justify-center">
48	        <Spinner size="lg" />
49	      </div>
50	    );
51	  }
52	
53	  const discussion = discussionQuery.data?.data;
54	
55	  if (!discussion) return null;
56	
57	  return (
58	    <>
59	      <ContentLayout title={discussion.title}>
60	        <DiscussionView discussionId={discussionId} />
61	        {!discussion.draft && (
62	          <div className="mt-8">
63	            <ErrorBoundary
64	              fallback={
65	                <div>Failed to load comments. Try to refresh the page.</div>
66	              }
67	            >
68	              <Comments discussionId={discussionId} />
69	            </ErrorBoundary>
70	          </div>
71	        )}
72	      </ContentLayout>
73	    </>
74	  );
75	};
76	
77	export defau
... [36797 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/react-query.ts src/features/discussions/api/{get-discussion,get-discussions,pin-discussion,publish-discussion,update-discussion,delete-discussion}.ts src/app/routes/app/dashboard.tsx; cat e2e/tests/{smoke,drafts}.spec.ts; cat src/testing/test-utils.tsx src/testing/data-generators.ts; cat src/app/routes/app/discussions/__tests__/{discussions.test.tsx,discussion.test.tsx,discussions-draft.test.tsx,discussions-page.tsx}; grep -rnE "Submit|Publish|name: /close|'Close'|delete|comments/" src --include=*.test.ts* | grep -v "discussions-draft.test.tsx"
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (34.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/160e3858-30ae-4883-817e-19f4d91836cf/tool-results/byquat275.txt

Preview (start and end):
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

[… 32.2KB omitted …]
src/components/ui/form/__tests__/form-drawer.test.tsx:82:    userEvent.click(screen.getAllByRole('button', { name: 'Close' })[0]),
src/components/ui/form/__tests__/form-drawer.test.tsx:83:  X: () => userEvent.click(screen.getAllByRole('button', { name: 'Close' })[1]),
src/components/ui/form/__tests__/form.test.tsx:1:import { SubmitHandler } from 'react-hook-form';
src/components/ui/form/__tests__/form.test.tsx:19:  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;
src/components/ui/form/__tests__/form.test.tsx:22:    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
src/components/ui/form/__tests__/form.test.tsx:32:            Submit
src/components/ui/form/__tests__/form.test.tsx:44:    expect(handleSubmit).toHaveBeenCalledWith(testData, expect.anything()),
src/components/ui/form/__tests__/form.test.tsx:49:  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;
src/components/ui/form/__tests__/form.test.tsx:52:    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
src/components/ui/form/__tests__/form.test.tsx:62:            Submit
src/components/ui/form/__tests__/form.test.tsx:73:  expect(handleSubmit).toHaveBeenCalledTimes(0);
src/components/ui/dialog/__tests__/dialog.test.tsx:44:          <Button type="submit">Submit</Button>
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx:8:  const bodyText = 'Are you sure you want to delete this item?';
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/APP features/DRAFT behaviors/DRAFT-UI behaviors/DISC-FRESH; do cat $f.json; done; ursus new --help | tail -25; ursus link --help; yarn --version
````
<details><summary>result, 6328 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Team discussion app",
  "description": "The React Vite team collaboration app (apps/react-vite) with its mocked API: teams, discussions, comments, users and profiles.",
  "links": {
    "contains": [
      "DRAFT",
      "FORMS",
      "DISC",
      "POL-QUIET"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DRAFT",
  "type": "feature",
  "title": "Discussion drafts",
  "description": "Preparing a discussion privately and publishing it later.",
  "links": {
    "contains": [
      "POL-DRAFT-PRIVATE",
      "DOM-DRAFT",
      "API-DRAFT",
      "DRAFT-API-HIDE",
      "DRAFT-API-WRITE",
      "DRAFT-UI",
      "DRAFT-SIGNOUT"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DRAFT-UI",
  "type": "behavior",
  "title": "Save a draft, see it marked, publish it",
  "expectation": "When an admin clicks `Save as draft` in the Create Discussion form, the draft is stored and listed with `Draft` in its row, and the `Publish` button on its page publishes it.",
  "constraints": [
    "The form has `Save as draft` next to `Submit`. Both validate the same fields.",
    "Decided for the owner: pressing Enter in the Title field saves a draft, not publishes: publishing cannot be undone.",
    "A draft row holds an element whose text is exactly `Draft` in the title cell, and no Pin button.",
    "The page of a draft shows `Publish` and neither comments nor a comment form. After publishing, `Publish` and the `Draft` mark are gone and comments are offered. Decided for the owner: no confirmation before publishing; the page also shows `Draft`."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx",
      "asserts": [
        "Save as draft stores a draft, closes the form and lists it with Draft and without Pin",
        "Enter in Title saves a draft",
        "Submit still publishes",
        "Publish publishes, after which comments are offered",
        "a draft page offers no comment form",
        "Save as draft with empty fields asks for them and stores nothing"
      ]
    },
    {
      "command": "cd apps/react-vite && yarn playwright test drafts",
      "asserts": [
        "in a real browser, Enter saves a draft that can then be published"
      ]
    }
  ],
  "links": {
    "depends
... [3828 more characters]
````
</details>

Still reading the code and tests. Next I'll write the four changes into the spec graph, then implement them.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/discussions/api/{get-discussion,get-discussions,pin-discussion,publish-discussion,update-discussion,delete-discussion}.ts src/app/routes/app/dashboard.tsx
````
<details><summary>result, 7409 chars</summary>

````
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${discussionId}`);
};

export const getDiscussionQueryOptions = (discussionId: string) => {
  return queryOptions({
    queryKey: ['discussions', discussionId],
    queryFn: () => getDiscussion({ discussionId }),
  });
};

type UseDiscussionOptions = {
  discussionId: string;
  queryConfig?: QueryConfig<typeof getDiscussionQueryOptions>;
};

export const useDiscussion = ({
  discussionId,
  queryConfig,
}: UseDiscussionOptions) => {
  return useQuery({
    ...getDiscussionQueryOptions(discussionId),
    ...queryConfig,
  });
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion, Meta } from '@/types/api';

import { DiscussionListParams } from '../utils/list-params';

export const getDiscussions = ({
  q,
  sort,
  page = 1,
}: Partial<DiscussionListParams> = {}): Promise<{
  data: Discussion[];
  meta: Meta;
}> => {
  return api.get(`/discussions`, {
    params: {
      q: q || undefined,
      sort: sort === 'newest' ? undefined : sort,
      page,
    },
  });
};

export const getDiscussionsQueryOptions = (params?: DiscussionListParams) => {
  return queryOptions({
    queryKey: params ? ['discussions', params] : ['discussions'],
    queryFn: () => getDiscussions(params),
  });
};

type UseDiscussionsOptions = {
  params?: DiscussionListParams;
  queryConfig?: QueryConfig<typeof getDiscussionsQueryOptions>;
};

export const useDiscussions = ({
  queryConfig,
  params,
}: UseDiscussionsOptions) => {
  return useQuery({
    ...getDiscussionsQueryOptions(params),
    ...queryConfig,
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
  mutationConfig?: MutationConfig<typeof pinDiscus
... [4909 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat e2e/tests/{smoke,drafts}.spec.ts src/testing/test-utils.tsx src/testing/data-generators.ts
````
<details><summary>result, 10739 chars</summary>

````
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
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`${discussion.body} - updated`)).toBeVisible();

  // create comment:
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(comment.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText(comment.body)).toBeVisible();
  await page
    .getByLabel('Comment Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // delete comment:
  await page.getByRole('button', { name: 'Delete Comment' }).click();
  await expect(
    page.getByText('Are you sure you want to delete this comment?'),
  ).toBeVisible();
  await page
... [8239 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__; cat discussions.test.tsx discussion.test.tsx discussions-draft.test.tsx discussions-page.tsx
````
<details><summary>result, 12739 chars</summary>

````
import type { Mock } from 'vitest';

import { createDiscussion } from '@/testing/data-generators';
import {
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';
import { formatDate } from '@/utils/format';

import { default as DiscussionsRoute } from '../discussions';

beforeAll(() => {
  vi.spyOn(console, 'error').mockImplementation(() => {});
});

afterAll(() => {
  (console.error as Mock).mockRestore();
});

test(
  'should create, render and delete discussions',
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
      name: /delete discussion/i,
    });

    const confirmationDeleteButton = within(confirmationDialog).getByRole(
      'button',
      {
        name: /delete discussion/i,
      },
    );

    await userEvent.click(confirmationDeleteButton);

    await screen.findByText(/discussion deleted/i);

    expect(
      within(row).queryByRole('cell', {
        name: newDiscussion.title,
      }),
    ).not.toBeInTheDocument();
  },
);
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

const
... [10239 more characters]
````
</details>

**15. MarkChapter** 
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

**16. Bash** 
````
cd /work/bulletproof-react
V='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__
A=src/app/routes/app/discussions/__tests__
u() { ursus "$@" >/dev/null || echo FAIL "$@"; }
u new feature CLOSE --title "Closed discussions" --description "Closing a discussion keeps it as the record of what was agreed; reopening makes it changeable again." --parent APP
u new feature MEMBERS --title "People who left" --description "What remains of somebody after they are removed from the team." --parent APP

u new policy POL-CLOSED-FROZEN --severity hard --title "A closed discussion does not change" --parent CLOSE --link constrains:APP \
 --statement "A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing, whatever is added later too. The API refuses such a change with 409 and the body { message: 'Discussion is closed' }, leaving the data unchanged, and the app does not offer it in the first place. Deleting the whole discussion and pinning or unpinning it are still possible, and so is reopening it. What the person removed from the team or renaming themselves changes is how a person is named, not the record." \
 --verification "$V $H/discussions-close.test.ts" --assert "on a closed discussion, edit, new comment and comment deletion are refused with 409 Discussion is closed for admins and authors and change nothing" \
 --rationale "Request of the product owner."

u new policy POL-ASK-FIRST --severity hard --title "What cannot be taken back asks first" --parent APP --link constrains:APP \
 --statement "From now on, everything in the app that cannot be taken back asks first: in a dialog with a button Cancel and a button that has the name of the action, such as Publish. Nothing happens until that second button is clicked; Cancel leaves everything, typed text included, as it was. This holds for every way of doing such an action and for those added later. Today these are: publishing (the Publish button of a draft, and Submit in Create Discussion) and deleting a discussion, a comment or a user. Decided for the owner: what the app can undo or what can be undone by doing the opposite or by deleting does not ask: closing and reopening, pinning, saving a draft, editing, commenting, updating the profile; registering does not ask either. Discarding typed text asks as POL-KEEP-TEXT says, with its own buttons." \
 --verification "$V $A/discussions-confirm.test.tsx" --assert "Publish and Submit change nothing until the confirmation; Cancel changes nothing" \
 --rationale "Publishing has happened by accident."

u new policy POL-COUNTS --severity hard --title "Numbers of things stop at 99+" --parent APP --link constrains:APP \
 --statement "From now on, every number of things that the app shows is exact up to 99 and reads '99+' above that, followed by the noun: '0 comments', '1 comment', '12 comments', '99 comments', '99+ comme
... [8720 more characters]
````
<details><summary>result, 1215 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, DEC-DISC-URL, DISC-FRESH, DRAFT-UI, CLOSE, MEMBERS, POL-CLOSED-FROZEN, POL-ASK-FIRST, POL-COUNTS, POL-FORMER, DOM-CLOSED, API-CLOSE, CLOSE-API, CLOSE-UI, ASK-PUBLISH, COUNT-LIST, FORMER-SHOWN
Changed, but not in what they say: DISC, APP, DRAFT

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI
DEC-DISC-URL	The address holds the list state	binds DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI
POL-CLOSED-FROZEN	A closed discussion does not change	binds 23 nodes
POL-ASK-FIRST	What cannot be taken back asks first	binds 23 nodes
POL-COUNTS	Numbers of things stop at 99+	binds 23 nodes
POL-FORMER	People who left are named Former member	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**17. MarkChapter** 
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

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > /tmp/impl.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) >= 1, (p, old)
    s = s.replace(old, new, count)
    open(p, 'w').write(s)
def write(p, s):
    open(p, 'w').write(s)

sub('types/api.ts', 'export type Discussion = Entity<{', '''// somebody who has left the team is named, and nothing else is known of them
export type Author = Partial<User> & Pick<User, 'firstName' | 'lastName'>;

export type Discussion = Entity<{''')
sub('types/api.ts', '  author: User;\n  pinned: boolean;\n  draft: boolean;\n}>;', '''  author: Author;
  pinned: boolean;
  draft: boolean;
  closed: boolean;
}>;

export type ListedDiscussion = Discussion & { commentCount: number };''')
sub('types/api.ts', 'discussionId: string;\n  author: User;', 'discussionId: string;\n  author: Author;')

sub('utils/format.ts', "dayjs(date).format('MMMM D, YYYY h:mm A');", '''dayjs(date).format('MMMM D, YYYY h:mm A');

const MAX_COUNT = 99;

// how the app shows every number of things
export const formatCount = (
  count: number,
  noun: string,
  plural = `${noun}s`,
) => {
  const shown = count > MAX_COUNT ? `${MAX_COUNT}+` : String(count);
  return `${shown} ${count === 1 ? noun : plural}`;
};''')

sub('testing/mocks/db.ts', '    draft: Boolean,\n', '    draft: Boolean,\n    closed: Boolean,\n')

H='testing/mocks/handlers/'
write(H+'people.ts', '''import { db } from '../db';
import { sanitizeUser } from '../utils';

// all that is told about somebody who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

const findMember = (userId: string, teamId: string | undefined) =>
  db.user.findFirst({
    where: {
      id: {
        equals: userId,
      },
      teamId: {
        equals: teamId,
      },
    },
  });

// every answer that names the author of something goes through one of these two
export const withAuthor = <T extends { authorId: string }>(
  { authorId, ...entry }: T,
  teamId: string | undefined,
) => {
  const author = findMember(authorId, teamId);
  return {
    ...entry,
    author: author ? sanitizeUser(author) : formerMember(),
  };
};

// for answers that hold the authorId, which would still point at the person
export const withoutFormerAuthorId = <T extends { authorId: string }>(
  entry: T,
  teamId: string | undefined,
) => {
  if (findMember(entry.authorId, teamId)) return entry;
  const { authorId: _, ...rest } = entry;
  return rest;
};
''')
write(H+'closed.ts', '''import { HttpResponse } from 'msw';

// what every change inside a closed discussion is answered with
export const closedRefusal = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });
''')

p=H+'discussions.ts'
sub(p, "  sanitizeUser,\n", '')
sub(p, "import { findVisibleDiscussion, isVisibleTo } from './discussion-access';", """import { closedRefusal } from './closed';
import { findVisibleDiscussion, isVisibleT
... [18412 more characters]
````
<details><summary>result, 4859 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/people.ts
  37:21  error  '_' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)

 .../src/app/routes/app/discussions/discussion.tsx  |   5 +-
 .../confirmation-dialog/confirmation-dialog.tsx    |  19 +++-
 .../src/components/ui/form/form-drawer.tsx         |   7 +-
 .../src/features/comments/api/create-comment.ts    |   5 +
 .../src/features/comments/api/delete-comment.ts    |   5 +
 .../features/comments/components/comments-list.tsx |   7 +-
 .../src/features/comments/components/comments.tsx  |   8 +-
 .../comments/components/create-comment.tsx         |   7 +-
 .../features/discussions/api/get-discussions.ts    |   4 +-
 .../features/discussions/api/update-discussion.ts  |   5 +-
 .../discussions/components/create-discussion.tsx   |  95 +++++++++++++-----
 .../discussions/components/discussion-view.tsx     |   6 ++
 .../discussions/components/discussions-list.tsx    |  13 ++-
 .../discussions/components/publish-discussion.tsx  |  34 +++++--
 .../discussions/components/update-discussion.tsx   |   1 +
 apps/react-vite/src/index.css                      |   8 +-
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../src/testing/mocks/handlers/comments.ts         |  49 ++++++---
 .../src/testing/mocks/handlers/discussions.ts      | 110 +++++++++++++++------
 .../react-vite/src/testing/mocks/handlers/users.ts |   4 +-
 apps/react-vite/src/types/api.ts                   |  10 +-
 apps/react-vite/src/utils/format.ts                |  12 +++
 specgraph/graph.json                               |  65 ++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/behaviors/DISC-FRESH.json          |   4 +-
 specgraph/nodes/behaviors/DRAFT-UI.json            |   4 +-
 specgraph/nodes/decisions/DEC-DISC-URL.json        |   2 +-
 specgraph/nodes/features/APP.json                  |   6 +-
 specgraph/nodes/features/DISC.json                 |   3 +-
 specgraph/nodes/features/DRAFT.json                |   3 +-
 30 files changed, 387 insertions(+), 117 deletions(-)
                [36m>[39m
                  [36m<svg[39m
                    [33mclass[39m=[32m"lucide lucide-plus size-4"[39m
                    [33mfill[39m=[32m"none"[39m
                    [33mheight[39m=[32m"24"[39m
                    [33mstroke[39m=[32m"currentColor"[39m
                    [33mstroke-linecap[39m=[32m"rou
... [2359 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src/index.css
python3 - <<'E'
p='src/testing/mocks/handlers/people.ts'
s=open(p).read().replace('''  const { authorId: _, ...rest } = entry;
  return rest;''','''  const rest: Partial<T> = { ...entry };
  delete rest.authorId;
  return rest;''')
open(p,'w').write(s)
E
yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "✓|✗|×|❯ src|FAIL|Error:|Test Files|Tests " | head -60
cat >> /work/handoff/worklog.md <<'E'
- (minor) Ran `npx prettier --write src` in apps/react-vite; it also reformatted src/index.css, which I had not touched and `yarn lint` does not cover. Restored it with git.
E
````
<details><summary>result, 4068 chars</summary>

````
 ✓ src/components/ui/form/__tests__/form-drawer.test.tsx  (18 tests) 1391ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests) 5570ms
   ✓ cuts the newest-first list into pages of 10 with meta 1670ms
   ✓ searches all titles, ignoring case and surrounding spaces 1026ms
   ✓ sorts by newest, oldest and title 1034ms
   ✓ puts matching pinned discussions first, in the chosen sort 1021ms
   ✓ never returns another team's discussions 408ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (7 tests) 11512ms
   ✓ a draft looks to otherAdmin like a discussion that does not exist 4354ms
   ✓ a draft looks to member like a discussion that does not exist 4291ms
   ✓ the author sees the draft, in totals too 410ms
   ✓ only draft: true makes a draft 615ms
   ✓ publishing is one-way and dates the discussion 612ms
   ✓ an own draft can be edited and deleted, not pinned or commented on 820ms
   ✓ publish is refused to a member and without a session 410ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (6 tests) 3924ms
   ✓ an admin pins and unpins, and GET reflects it 1054ms
   ✓ refuses a fourth pin but allows re-pinning 413ms
   ✓ unpinning or deleting a pinned discussion frees its place 1025ms
   ✓ another team's pins do not count and its discussions are 404 613ms
   ✓ a non-admin gets 403 for both methods 410ms
   ✓ a signed-out client gets 401 for both methods 408ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-search.test.tsx  (13 tests) 16192ms
   ✓ requests the whole word once, after a pause, and shows the matches 2054ms
   ✓ drops the page and replaces the history entry 806ms
   ✓ a whitespace-only term gives no q and the term is trimmed 1311ms
   ✓ keeps both a pending search and a sort change (route loader: false) 1005ms
   ✓ keeps both a pending search and a sort change (route loader: true) 987ms
   ✓ a sort change does not undo a search that is still loading 1043ms
   ✓ a search during a loading sort change keeps both and the history 1645ms
   ✓ keeps a trailing space typed while the results load 1482ms
   ✓ does not navigate back after leaving within the pause (0 ms loader) 968ms
   ✓ does not navigate back after leaving within the pause (700 ms loader) 1702ms
   ✓ does not search while a navigation away is loading 1438ms
   ✓ shows the q of an address that changed from outside 975ms
   ✓ goes back to an address set by typing and shows its q 773ms
 ✓ src/app/routes/app/discussions/__tests__
... [1568 more characters]
````
</details>

Those failures are expected, because Submit and Publish now ask first and rows have a new column. I'll update the tests and add the new ones.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/upd.py <<'EOF'
def sub(p, old, new, count=1):
    s=open(p).read(); assert old in s,(p,old); s=s.replace(old,new,count); open(p,'w').write(s)
A='src/app/routes/app/discussions/__tests__/'
p=A+'discussions.test.tsx'
sub(p,'''    await userEvent.click(submitButton);
''','''    await userEvent.click(submitButton);
    await userEvent.click(
      await screen.findByRole('button', { name: 'Publish' }),
    );
''')
sub(p,'${newDiscussion.title} ${formatDate','${newDiscussion.title} 0 comments ${formatDate')
p=A+'discussions-draft.test.tsx'
sub(p,'''  await userEvent.click(screen.getByRole('button', { name: 'Submit' }));
''','''  await userEvent.click(screen.getByRole('button', { name: 'Submit' }));
  await userEvent.click(await screen.findByRole('button', { name: 'Publish' }));
''')
sub(p,'''  await userEvent.click(publish);
''','''  await userEvent.click(publish);
  await confirmPublish();
''')
sub(p,'''  await screen.findByRole('button', { name: 'Create Comment' }, wait);''','''  await confirmPublish();
  await screen.findByRole('button', { name: 'Create Comment' }, wait);''')
sub(p,'const stored = () =>','''const confirmPublish = async () => {
  const dialog = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(dialog).getByRole('button', { name: 'Publish' }),
  );
};

const stored = () =>''')
p='e2e/tests/smoke.spec.ts'
sub(p,'''  await page.getByRole('button', { name: 'Submit' }).click();
''','''  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
''')
p='e2e/tests/drafts.spec.ts'
sub(p,'''  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(''','''  await page.getByRole('button', { name: 'Publish' }).click();
  await page
    .getByRole('dialog', { name: 'Publish Discussion' })
    .getByRole('button', { name: 'Publish' })
    .click();
  await expect(''')
EOF
python3 /tmp/upd.py; grep -n "created discussion in its place" -A45 src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx; cat src/testing/mocks/handlers/__tests__/discussions-draft.test.ts | head -80; cat playwright.config.ts e2e/tests/auth.setup.ts
````
<details><summary>result, 6597 chars</summary>

````
101:test('shows a created discussion in its place', async () => {
102-  await renderDiscussions({
103-    titles: ['Cherry', 'Apple'],
104-    url: '/app/discussions?sort=title',
105-    withLoader: true,
106-  });
107-  await waitFor(() => expect(rowTitles()).toEqual(['Apple', 'Cherry']));
108-
109-  await userEvent.click(
110-    screen.getByRole('button', { name: 'Create Discussion' }),
111-  );
112-  const drawer = await screen.findByRole('dialog');
113-  await userEvent.type(within(drawer).getByLabelText('Title'), 'Banana');
114-  await userEvent.type(within(drawer).getByLabelText('Body'), 'body');
115-  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
116-
117-  await waitFor(() =>
118-    expect(rowTitles()).toEqual(['Apple', 'Banana', 'Cherry']),
119-  );
120-});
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
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const otherAdmin = await createUser({
    role: 'ADMIN',
    teamId: author.teamId,
  });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const add = (extra: object) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  await loginAsUser(author);
  return { author, otherAdmin, member, add };
};

// every request that names one discussion
const byId = (id: string) =>
  [
    ['GET', `/discussions/${id}`],
    ['PATCH', `/discussions/${id}`, { title: 'taken', body: 'over' }],
    ['DELETE', `/discussions/${id}`],
    ['PUT', `/discussions/${id}/pin`],
    ['DELETE', `/discussions/${id}/pin`],
    ['PUT', `/discussions/${id}/publish`],
    ['POST', `/comments`, { discussionId: id, body: 'hi' }],
    ['GET', `/comments?discussionId=${id}`],
  ] as const;

test.each(['otherAdmin', 'member'] as const)(
  'a draft looks to %s like a discussion that do
... [4097 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx'
s=open(p).read()
old="  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));\n\n  await waitFor(() =>\n    expect(rowTitles()).toEqual(['Apple', 'Banana'"
assert old in s
s=s.replace(old,"  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));\n  await userEvent.click(await screen.findByRole('button', { name: 'Publish' }));\n\n  await waitFor(() =>\n    expect(rowTitles()).toEqual(['Apple', 'Banana'")
open(p,'w').write(s)
EOF
mkdir -p src/utils/__tests__
cat > src/utils/__tests__/format.test.ts <<'EOF'
import { formatCount } from '../format';

test.each([
  [0, '0 comments'],
  [1, '1 comment'],
  [2, '2 comments'],
  [99, '99 comments'],
  [100, '99+ comments'],
  [5000, '99+ comments'],
])('formats %i', (count, expected) => {
  expect(formatCount(count, 'comment')).toBe(expected);
});
EOF
H=src/testing/mocks/handlers/__tests__
cat > $H/discussions-close.test.ts <<'EOF'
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
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });
const comments = (discussionId: string) =>
  db.comment.findMany({
    where: { discussionId: { equals: discussionId } },
  });

const CLOSED = { status: 409, body: { message: 'Discussion is closed' } };

const setup = async (extra: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const discussion = await createDiscussion({
    title: 'Agreed',
    teamId: admin.teamId,
    authorId: admin.id,
    ...extra,
  });
  const comment = db.comment.create({
    body: 'yes',
    authorId: member.id,
    discussionId: discussion.id,
  });
  await loginAsUser(admin);
  return { admin, member, discussion, comment };
};

test('an admin closes and reopens; repeating changes nothing', async () => {
  const { discussion } = await setup();
  const url = `/discussions/${discussion.id}`;

  for (const [method, closed] of [
    ['PUT', true],
    ['PUT', true],
    ['DELETE', false],
    ['DELETE', false],
  ] as const) {
    const res = await request(method, `${url}/close`);
    expect(res).toMatchObject({ status: 200, body: { closed } });
    expect(find(discussion.id)!.closed).toBe(closed);
    expect((await request('GET', url)).body.data.closed).toBe(closed);
    expect((await request(
... [19984 more characters]
````
<details><summary>result, 3118 chars</summary>

````
 M e2e/tests/drafts.spec.ts
 M e2e/tests/smoke.spec.ts
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/api/create-comment.ts
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/api/update-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DRAFT-UI.json
 M ../../specgraph/nodes/decisions/DEC-DISC-URL.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/features/DRAFT.json
?? src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-former.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/features/discussions/components/closed-badge.tsx
?? src/testing/mocks/handlers/__tests__/discussions-close.test.ts
?? src/testing/mocks/handlers/__tests__/former-member.test.ts
?? src/testing/mocks/handlers/closed.ts
?? src/testing/mocks/handlers/people.ts
?? src/utils/__tests__/
?? ../../specgraph/nodes/api_contracts/API-CLOSE.json
?? ../../specgraph/nodes/behaviors/ASK-PUBLIS
... [618 more characters]
````
</details>

All 130 tests pass. Next come the browser tests, and then checking that the new tests actually fail when the behaviour is broken.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls -a . | grep env; which playwright; npx playwright --version; timeout 280 npx playwright test --reporter=line 2>&1 | tail -40; git status --short --ignored . | grep -vE "^ ?M|\?\?"
````
<details><summary>result, 1263 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
/opt/node22/bin/playwright
Version 1.59.1

Running 4 tests using 2 workers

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

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  3 did not run
!! .env
!! node_modules/
!! test-results/
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls /opt/pw-browsers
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
timeout 280 npx playwright test -c pw.tmp.config.ts 2>&1 | tail -40
````
<details><summary>result, 746 chars</summary>

````
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/drafts.spec.ts:3:1 › drafts, and typed text survives wrong clicks
[1A[2K[3/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[4/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  4 passed (28.3s)
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf pw.tmp.config.ts test-results e2e/.auth
echo "- (minor) \`yarn playwright test\` uses the repo's Playwright (1.59), which looks for chromium_headless_shell-1217; the workstation preinstalls 1243. Ran it with a temporary config setting launchOptions.executablePath=/opt/pw-browsers/chromium, removed afterwards. All 4 passed." >> /work/handoff/worklog.md
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/'
TH=H+'__tests__/'
A='src/app/routes/app/discussions/__tests__/'
F='src/features/'
D=F+'discussions/components/'
C=F+'comments/components/'
M=[
 ('patch closed', H+'discussions.ts', 'if (discussion.closed) {', 'if (false) {', TH+'discussions-close'),
 ('post comment closed', H+'comments.ts', 'if (discussion.closed) {\n        return', 'if (false) {\n        return', TH+'discussions-close'),
 ('delete comment closed', H+'comments.ts', 'if (discussion?.closed) {', 'if (false) {', TH+'discussions-close'),
 ('delete comment other team', H+'comments.ts', ': HttpResponse.json(null);', ': (undefined as any);\n', TH+'discussions-close'),
 ('close admin', H+'discussions.ts', "return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });\n    }\n    const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return notFound();\n    }\n    if (closed", "}\n    const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return notFound();\n    }\n    if (closed", TH+'discussions-close'),
 ('close draft', H+'discussions.ts', 'if (closed && discussion.draft)', 'if (false)', TH+'discussions-close'),
 ('former team', H+'people.ts', 'teamId: {\n        equals: teamId,\n      },', '', TH+'former-member'),
 ('former authorId', H+'people.ts', 'delete rest.authorId;', '', TH+'former-member'),
 ('former delete user', H+'users.ts', 'result && formerMember()', 'result', TH+'former-member'),
 ('former ui', H+'people.ts', "lastName: 'member'", "lastName: 'x'", A+'discussions-former'),
 ('count 99', 'src/utils/format.ts', 'MAX_COUNT = 99', 'MAX_COUNT = 100', 'src/utils/__tests__/format'),
 ('count own', H+'discussions.ts', 'discussionId: {\n                equals: discussion.id,\n              },', '', A+'discussions-comment-count'),
 ('count create fresh', F+'comments/api/create-comment.ts', "queryClient.invalidateQueries({ queryKey: ['discussions'] });", '', A+'discussions-comment-count'),
 ('count delete fresh', F+'comments/api/delete-comment.ts', "queryClient.invalidateQueries({ queryKey: ['discussions'] });", '', A+'discussions-comment-count'),
 ('row closed', D+'discussions-list.tsx', '{closed && <ClosedBadge />}', '', A+'discussions-close'),
 ('hide update', D+'update-discussion.tsx', 'isTriggerHidden={discussion?.closed}', '', A+'discussions-close'),
 ('hide create comment', C+'create-comment.tsx', 'isTriggerHidden={isClosed}', '', A+'discussions-close'),
 ('hide delete comment', C+'comments-list.tsx', '{!isClosed && 
... [1310 more characters]
````
<details><summary>result, 590 chars</summary>

````
caught patch closed
caught post comment closed
caught delete comment closed
caught delete comment other team
caught close admin
caught close draft
caught former team
caught former authorId
caught former delete user
caught former ui
caught count 99
caught count own
caught count create fresh
caught count delete fresh
caught row closed
caught hide update
caught hide create comment
caught hide delete comment
caught draft no close
caught admin only buttons
caught form stays
caught create asks
caught create cancel
SURVIVED publish asks
 34 files changed, 404 insertions(+), 115 deletions(-)
````
</details>

One mutation survived: the publish test checked too early to notice an immediate publish. I'll fix that and also add a test that the list is current after closing and reopening.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; A=src/app/routes/app/discussions/__tests__; python3 - <<'EOF'
A='src/app/routes/app/discussions/__tests__/'
p=A+'discussions-confirm.test.tsx'
s=open(p).read()
old="""  await answer('Cancel');
  expectNoQuestion();
  expect(stored(user.teamId)).toMatchObject([{ draft: true }]);
"""
assert old in s
s=s.replace(old,"""  await answer('Cancel');
  expectNoQuestion();
  await letRequestsFinish();
  expect(stored(user.teamId)).toMatchObject([{ draft: true }]);
""")
old="""  // longer than the mocked network takes
  await new Promise((resolve) => setTimeout(resolve, 500));
"""
assert old in s
s=s.replace(old,"  await letRequestsFinish();\n")
s=s.replace("const stored = ","""// longer than the mocked network takes
const letRequestsFinish = () =>
  new Promise((resolve) => setTimeout(resolve, 500));

const stored = """)
open(p,'w').write(s)
p=A+'discussions-close.test.tsx'
s=open(p).read()
s+="""
test('the list is current after closing and reopening', async () => {
  const { user } = await setup();
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    clientLoader,
    routes: [{ path: PATH, element: <DiscussionRoute /> }],
  });
  const toggle = async (from: string, to: string) => {
    await userEvent.click(
      await screen.findByRole('link', { name: 'View' }, wait),
    );
    await userEvent.click(
      await screen.findByRole('button', { name: from }, wait),
    );
    await screen.findByRole('button', { name: to }, wait);
    await act(() => router.navigate('/app/discussions'));
    await screen.findByRole('row', { name: /^Agreed/ }, wait);
  };

  await toggle('Close discussion', 'Reopen discussion');
  expect(await screen.findByText('Closed', {}, wait)).toBeInTheDocument();

  await toggle('Reopen discussion', 'Close discussion');
  await waitFor(
    () => expect(screen.queryByText('Closed')).not.toBeInTheDocument(),
    wait,
  );
}, 15000);
"""
open(p,'w').write(s)
EOF
npx prettier --write "$A/*.tsx" >/dev/null
python3 - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M=['); b=s.index('for name,p,old,new,t in M:')
pre=s[:a]
new="""M=[
 ('publish asks', D+'publish-discussion.tsx', '<Button type="button" size="sm" variant="outline">', '<Button type="button" size="sm" variant="outline" onClick={() => publishMutation.mutate({ discussionId: id })}>', A+'discussions-confirm'),
 ('close fresh', F+'discussions/api/close-discussion.ts', 'queryKey: getDiscussionsQueryOptions().queryKey,', "queryKey: ['discussions', discussionIdNone],", A+'discussions-close'),
 ('close fresh list only', F+'discussions/api/close-discussion.ts', 'onSuccess: (...args) => {', 'onSuccess: (...args) => {\\n      queryClient.invalidateQueries({ queryKey: [\\'discussions\\', args[1].discussionId] });\\n      return;', A+'discussions-close'),
 ('update refetch after refusal', F+'discussions/api/update-discussion.ts', 'onSettled: () => {', 'onSuccess_: () 
... [685 more characters]
````
<details><summary>result, 276 chars</summary>

````
caught publish asks
caught close fresh
caught close fresh list only
caught update refetch after refusal
⎯⎯⎯⎯⎯⎯ Failed Tests 21 ⎯⎯⎯⎯⎯⎯⎯
                 Test Files  6 failed (6)
      Tests  21 failed | 2 passed (23)
39
 Test Files  33 passed (33)
      Tests  131 passed (131)
````
</details>

Every mutation is now caught, and against the old sources 21 of the 23 new tests fail. Last step: record the added tests in the graph and check it against its rules.


**26. Bash** 
````
cd /work/bulletproof-react; python3 - <<'E'
import json
def edit(p,f):
    n=json.load(open(p)); f(n); json.dump(n,open(p,'w'),indent=2)
B='specgraph/nodes/behaviors/'
T='cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/'
edit(B+'CLOSE-UI.json', lambda n: n['verification'][0]['asserts'].append("the list shown next after closing and after reopening is current"))
edit(B+'DISC-FRESH.json', lambda n: n['verification'].extend([
 {"command":T+"discussions-close.test.tsx","asserts":["after closing and reopening, the list gains and loses Closed"]},
 {"command":T+"discussions-comment-count.test.tsx","asserts":["after a comment is created or deleted, the list has the new number"]}]))
def smoke(n): n['verification'].append({"command":"cd apps/react-vite && yarn playwright test smoke drafts","asserts":["in a real browser, publishing by Submit and by Publish goes through the confirmation"]})
edit(B+'ASK-PUBLISH.json', smoke)
E
ursus fmt >/dev/null; ursus fmt --check; ursus check --strict; ursus context CLOSE-API CLOSE-UI ASK-PUBLISH COUNT-LIST FORMER-SHOWN | sed -n '1,400p' | grep -v "^$" | head -150
````
<details><summary>result, 11570 chars</summary>

````
ok: 0 error(s), 0 warning(s)
# CLOSE-API [behavior]: The API closes, reopens and keeps closed discussions unchanged
The API closes and reopens discussions and refuses changes to closed ones as API-CLOSE says.
Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED
# CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
An admin closes a discussion on its page with 'Close discussion' and opens it again with 'Reopen discussion'; in the list a closed one has the word 'Closed' in its row, and its page offers nothing that would change it.
- Only admins see the two buttons; a draft page has neither. Neither raises a message about success.
- The page of a closed discussion shows the mark Closed and has no Update Discussion, Create Comment or Delete Comment; comments are still read. Deleting and pinning stay in the list.
- A form that is already open when the page learns that the discussion was closed stays open with its text (POL-KEEP-TEXT); only the button that opens it goes.
Rules: the shared ones
In: CLOSE
Depends on: CLOSE-API
# ASK-PUBLISH [behavior]: Publishing asks first
Publish on a draft page, and Submit in Create Discussion, open a dialog with the buttons Cancel and Publish; only Publish publishes.
- Submit asks only when the fields are valid; Cancel returns to the form as it was. Save as draft and Enter in Title do not ask.
Rules: the shared ones
In: DRAFT
Depends on: DRAFT-UI
# COUNT-LIST [behavior]: The list shows the number of comments
Each row of the discussion list shows how many comments the discussion has, such as '1 comment' or '99+ comments'.
- The list API gives the exact number as commentCount (number) on each entry, counting that discussion's comments only; a draft has 0.
- After a comment is created or deleted the list next shown has the new number.
Rules: the shared ones
In: DISC
# FORMER-SHOWN [behavior]: The app and the API name a removed person Former member
After an admin removes someone from the team, their discussions and comments stay and are shown as by 'Former member'.
Rules: the shared ones
In: MEMBERS
# Binding: rules and contracts
## POL-DISC-CODE [policy, hard]: Codebase conventions of the app
All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) nev
... [9070 more characters]
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react; sed -i 's/What the person removed from the team or renaming themselves changes is how a person is named, not the record\./Removing somebody from the team, or somebody renaming themselves, changes how they are named, not the record./' specgraph/nodes/policies/POL-CLOSED-FROZEN.json
cat >> /work/handoff/worklog.md <<'E'
- (minor) `ursus show ID ID` fails with "unexpected argument" (`ursus context` takes several ids, `show` one). Used `context` instead.
- (minor, guess) "Everything that can't be taken back asks first": decided this means publishing (Publish and also Submit on create) plus the deletes that already ask. Not closing, pinning, editing, commenting, registering. Recorded in POL-ASK-FIRST.
- (minor, guess) The request is silent on closing drafts, on status codes, and on a form already open when a discussion gets closed. Decided and recorded in DOM-CLOSED, API-CLOSE, CLOSE-UI.
- (minor, repo) Seen while reading the mock handlers, not fixed (outside the request): GET /comments and DELETE /comments/:id do not check the team for open discussions; POST /comments lets the body override authorId; PATCH /users/profile accepts role and teamId.
E
ursus fmt >/dev/null; ursus check --strict && git add -A && git commit -q -F - <<'E'
feat(react-vite): closed discussions, confirm publishing, comment counts, former members

- Admins close and reopen discussions; a closed one cannot be changed (409).
- Publishing (Publish, and Submit on create) asks for confirmation first.
- The list shows the number of comments, capped at 99+.
- People no longer in the team are named "Former member" everywhere.

Open decisions:
- Submit in Create Discussion asks too; alternative: only the draft's Publish button (POL-ASK-FIRST)
- Closing, editing, commenting, registering do not ask; alternative: ask (POL-ASK-FIRST)
- Drafts cannot be closed (400); alternative: closable drafts (DOM-CLOSED)
- Close endpoints answer 401/403/404/400 like pin; alternative: other codes (API-CLOSE)
- An open form keeps its text when its discussion gets closed; alternative: remove it (CLOSE-UI)
- The API gives exact comment counts, only the app caps them; alternative: cap in the API (POL-COUNTS)
- DELETE /users/:id answers "Former member" instead of the removed user; alternative: keep the old body (POL-FORMER)
- Former authors' authorId is left out of answers; alternative: keep the id (POL-FORMER)
E
ursus sync --code apps/react-vite/src; git status --short | head; git log --oneline | head -1
````
<details><summary>result, 171 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
a5173ae feat(react-vite): closed discussions, confirm publishing, comment counts, former members
````
</details>

All four changes are built in `apps/react-vite` and committed as one commit (`a5173ae`), with the spec graph updated to match.

**What you asked for**
- **Closing:** admins can close and reopen a discussion on its page, and closed ones say "Closed" in the list. The API has `PUT` and `DELETE /discussions/:id/close`, returns `closed`, and answers 409 `Discussion is closed` to edits, new comments and comment deletions. The app doesn't offer those actions.
- **Asking first:** publishing now opens a dialog with "Cancel" and "Publish".
- **Comment counts:** each list row shows the number of comments, up to "99+ comments".
- **People who left:** they appear as "Former member" in the app and the API.

**What I decided for you (please check)**
- **"Submit" also asks.** Submit in Create Discussion publishes just as the draft's Publish button does, so it gets the same dialog.
- **Other actions don't ask.** Closing, editing, commenting and registering have no dialog; deleting already had one.
- **Drafts can't be closed.** There is nothing agreed in them yet.
- **Open forms keep their text.** If someone else closes a discussion while you're typing, the form stays open and sending it shows the error.
- **Removing a user** now returns only "Former member" from the API. Before, it returned the whole user record, password hash included.
- **No ID for former members.** API answers also leave out their `authorId`.
- **Exact counts in the API.** Only the app cuts them off at "99+".

**Checks**

| Check | Result |
|---|---|
| Unit and integration tests (`vitest`) | 131 of 131 pass |
| Browser tests (Playwright) | 4 of 4 pass, using the preinstalled Chromium through a temporary config |
| Type check and lint | clean |
| `ursus check --strict` and `ursus sync` | clean |

I also broke the new behaviour on purpose, one piece at a time, to confirm the tests notice. One publish test didn't at first; I fixed it. I updated some existing tests for the confirmation step and the new list column.

**Problems I noticed but didn't fix**
- **Names are hidden from regular members.** They only see the date and author on their own comments, so they won't see "Former member" on other people's. This was already so; say if you want names shown to everyone.
- **Security gaps in the mocked API**, worth fixing before a real backend copies them:
  - Comments on open discussions can be read and deleted across teams.
  - A new comment can be posted under someone else's `authorId`.
  - A profile update can change your own role and team.

The work log is in `/work/handoff/worklog.md`.
