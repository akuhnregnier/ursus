# 1 / s2


**1. Bash** 
````
git log --oneline|head -3 && git status --short && ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 14795 chars</summary>

````
63e7f30 Add discussion drafts and ask before discarding form input
24765de Initial commit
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
    - The graph does not say what the code already has: where a dependency may be missing, `--ba
... [12295 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline; cat specgraph/graph.json | head -40; ls specgraph/nodes; ursus --help
````
<details><summary>result, 13186 chars</summary>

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
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Drafts in the API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts private and publishes them
    DRAFT-UI [behavior]: Saving, recognising and publishing a draft
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  POL-SUCCESS-MSG [policy]: No new success messages
  POL-UNSAVED [policy]: Nobody loses what they have typed

# Rules that bind them

## POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions 
... [10686 more characters]
````
</details>

**3. Bash** 
````
ursus context DRAFT-UI DRAFT-API DISC-PIN-UI DISC-FRESH --rule-titles; ursus show POL-DISC-CODE | tail -15; cat /opt/ursus/docs/node-types.md | head -80
````
<details><summary>result, 12392 chars</summary>

````
# DRAFT-UI [behavior]: Saving, recognising and publishing a draft

The Create Discussion form has the button 'Save as draft' next to 'Submit'. The row of a draft in the list has the word 'Draft' and no Pin button. The page of a draft has a 'Publish' button, which publishes it, and no comments section.
- Pressing Enter in the form saves a draft: a key pressed by mistake must not publish. Publishing takes one click, without a confirmation.

Rules: the shared ones
In: DRAFT
Implements: DOM-DRAFT
Depends on: DRAFT-API

# DRAFT-API [behavior]: The mocked API keeps drafts private and publishes them

The mocked API creates, lists, shows, changes and publishes drafts as API-DRAFT says.

Rules: the shared ones
In: DRAFT
Implements: API-DRAFT, DOM-DRAFT

# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.
- Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.
- The button's text and accessible name are exactly `Pin` or `Unpin`. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as DeleteDiscussion does). It shows a loading state while its request runs.
- The mutation hook lives in src/features/discussions/api and, on success, invalidates all discussion lists (DEC-DISC-URL).
- A refused pin shows the API's message to the admin. The api client interceptor already raises an error notification with that message: add no second one. The row stays unpinned.
- Decided for the owner: success raises a notification `Discussion Pinned` / `Discussion Unpinned`, like the other discussion mutations. The button stays enabled with 3 pinned, so that the refusal can explain why. Pinning is offered only in the list, not on the discussion page.
- The existing discussions.test.tsx expects the row name `<title> <date> View Delete Discussion`; for an admin it becomes `<title> <date> View Pin Delete Discussion`.

Rules: the shared ones, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL
In: DISC
Depends on: DISC-API-PIN

# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited or deleted, the list next shown (any search, sort or page) reflects it.
- `useUpdateDiscussion` today refetches only
... [9892 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files src e2e | grep -v '\.stories\|assets'; cat src/testing/mocks/handlers/{discussions,comments,users,auth}.ts src/testing/mocks/utils.ts src/testing/mocks/db.ts src/types/api.ts
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/cdfef3fb-3f2c-4c17-9dc0-fa29a0a0c8dd/tool-results/b7689srwd.txt

Preview (first 2KB):
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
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
src/components/errors/main.tsx
src/components/layouts/auth-layout.tsx
src/components/layouts/content-layout.tsx
src/components/layouts/dashboard-layout.tsx
src/components/layouts/index.ts
src/components/seo/__tests__/head.test.tsx
src/components/seo/head.tsx
src/components/seo/index.ts
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.tsx
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing && cat mocks/handlers/{discussions,comments,users}.ts mocks/utils.ts mocks/db.ts ../types/api.ts
````
<details><summary>result, 22850 chars</summary>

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
    const discussion = findVisibleDiscussion(user, discussionId);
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
   
... [20350 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat mocks 2>/dev/null; cat testing/mocks/handlers/{auth,teams}.ts; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts
````
<details><summary>result, 9871 chars</summary>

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
 
... [7371 more characters]
````
</details>

**7. Bash** 
````
cat app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/users.tsx app/routes/app/profile.tsx features/discussions/components/{discussions-list,discussion-view,publish-discussion,delete-discussion,update-discussion}.tsx features/comments/components/*.tsx
````
<details><summary>result, 24439 chars</summary>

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
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteComment
... [21939 more characters]
````
</details>

**8. Bash** 
````
cat features/comments/api/*.ts features/discussions/api/{publish,delete,get}-discussion*.ts features/users/components/*.tsx features/users/api/*.ts components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/table/{table,pagination}.tsx components/layouts/dashboard-layout.tsx lib/{api-client.ts,auth.tsx,authorization.tsx}; ls features/*/components features/*/api utils
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/cdfef3fb-3f2c-4c17-9dc0-fa29a0a0c8dd/tool-results/bo1etqhlc.txt

Preview (first 2KB):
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

export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;

export const createComment = ({
  data,
}: {
  data: CreateCommentInput;
}): Promise<Comment> => {
  return api.post('/comments', data);
};

type UseCreateCommentOptions = {
  discussionId: string;
  mutationConfig?: MutationConfig<typeof createComment>;
};

export const useCreateComment = ({
  mutationConfig,
  discussionId,
}: UseCreateCommentOptions) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: createComment,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getInfiniteCommentsQueryOptions } from './get-comments';

export const deleteComment = ({ commentId }: { commentId: string }) => {
  return api.delete(`/comments/${commentId}`);
};

type UseDeleteCommentOptions = {
  discussionId: string;
  mutationConfig?: MutationConfig<typeof deleteComment>;
};

export const useDeleteComment = ({
  mutationConfig,
  discussionId,
}: UseDeleteCommentOptions) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
...
</persisted-output>
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/cdfef3fb-3f2c-4c17-9dc0-fa29a0a0c8dd/tool-results/bo1etqhlc.txt"
}
````
<details><summary>result, 46370 chars</summary>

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
... [43870 more characters]
````
</details>

Short update: I've read the graph and the code, and I'm settling the design. Next I'll check the form drawer and query settings, then write the spec nodes before the code.


**10. Bash** 
````
cat components/ui/form/form-drawer.tsx components/ui/drawer/drawer.tsx lib/react-query.ts utils/format.ts; grep -rn "Keep editing" --include=*.ts* . ../e2e; grep -rn "authorId\|\.length}\|total}" --include=*.ts* app features components | grep -v __tests__; grep -rn "Publish" app/routes/app/discussions/__tests__/*.tsx | head -30; ursus show DRAFT-UI POL-UNSAVED --json | head -80; grep -n '"derived_from"' -r ../../../specgraph | head
````
<details><summary>result, 11499 chars</summary>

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
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();
  const [isDirty, setIsDirty] = React.useState(false);
  const [isCloseRequested, setIsCloseRequested] = React.useState(false);

  // closes without asking: the form was sent or its changes were discarded
  const dismiss = React.useCallback(() => {
    setIsCloseRequested(false);
    close();
  }, [close]);

  React.useEffect(() => {
    if (isDone) {
      dismiss();
    }
  }, [isDone, dismiss]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          if (isDirty) {
            setIsCloseRequested(true);
          } else {
            close();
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
          <div>
            <FormDirtyContext.Provider value={setIsDirty}>
              {children}
            </FormDirtyContext.Provider>
          </div>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {submitButton}
        </DrawerFooter>
        <DiscardChangesGuard
          isDirty={isDirty}
          isCloseRequested={isCloseRequested}
          onKeepEditing={() => setIsCloseRequested(false)}
          onDiscard={dismiss}
        />
      </DrawerContent>
    </Drawer>
  );
};
import * as DrawerPrimitive from '@radix-ui/react-dialog';
import { Cross2Icon } from '@radix-ui/react-icons';
import { cva, type VariantProps } from 'class-varian
... [8999 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react && set -e
V='cd apps/react-vite && yarn vitest run'
ursus new feature CLOSE --parent APP --title "Closed discussions" --description "Closing a discussion keeps it as the record of what was agreed."
ursus new policy POL-CLOSED --title "A closed discussion does not change" --severity hard --link constrains:APP \
 --statement "A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits, nothing, whatever is added to the app later too. The API refuses such a change with 409 \`{ message: 'Discussion is closed' }\` and the app does not offer it in the first place. Still possible: reopening it, deleting the whole discussion, and pinning or unpinning it." \
 --constraint "How a person in it is named is not part of its content: POL-FORMER applies in closed discussions too." \
 --verification "$V src/testing/mocks/__tests__/close-api.test.ts src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx" \
 --assert "comment, comment deletion and edit are refused with 409 and change nothing, admins included" --assert "the page of a closed discussion offers none of them" --assert "delete and pin still work"
ursus new api_contract API-CLOSE --parent CLOSE --title "Close and reopen endpoints" \
 --statement "Every discussion in an answer has \`closed: boolean\`, false when created; create and edit requests cannot set it. PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; success is 200 with the discussion, and closing a closed one or reopening an open one changes nothing. Refusals: 401 when not signed in, 404 \`Discussion not found\` when the caller cannot see the id, 403 for a signed-in non-admin who can, 400 \`A draft cannot be closed\` for closing a draft. A change that POL-CLOSED forbids gives 409 to whoever can see the discussion, before any check of their role; anyone else is answered as for an id that does not exist, and nothing changes." \
 --verification "$V src/testing/mocks/__tests__/close-api.test.ts" --assert "closed is false when new and cannot be set by create or edit" --assert "admin closes and reopens; 401, 403, 404 for another team, 400 for a draft" --assert "another team gets no 409 and changes nothing"
ursus new behavior CLOSE-API --parent CLOSE --title "The mocked API closes, reopens and protects closed discussions" \
 --expectation "The mocked API closes and reopens discussions and refuses changes to closed ones as API-CLOSE and POL-CLOSED say." --link implements:API-CLOSE \
 --verification "$V src/testing/mocks/__tests__/close-api.test.ts" --assert "closes, reopens and refuses as the contract says" --assert "after reopening, comments and edits work again"
ursus new behavior CLOSE-UI --parent CLOSE --title "Admins close and reopen a discussion on its page" \
 --expectation "The page of a published discussion has for admins the button 'Close discussion
... [4820 more characters]
````
<details><summary>result, 1510 chars</summary>

````
created nodes/features/CLOSE.json
created nodes/policies/POL-CLOSED.json
created nodes/api_contracts/API-CLOSE.json
created nodes/behaviors/CLOSE-API.json
created nodes/behaviors/CLOSE-UI.json
created nodes/policies/POL-CONFIRM.json
created nodes/policies/POL-COUNTS.json
created nodes/behaviors/DISC-COUNT.json
created nodes/policies/POL-FORMER.json
edited
error: asserts need exactly one verification: the command they belong to
error: asserts need exactly one verification: the command they belong to
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, CLOSE, POL-CLOSED, API-CLOSE, CLOSE-API, CLOSE-UI, POL-CONFIRM, POL-COUNTS, DISC-COUNT, POL-FORMER
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CLOSED	A closed discussion does not change	binds 22 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 22 nodes
POL-COUNTS	Numbers of things stop at 99+	binds 22 nodes
POL-FORMER	People who left are named Former member	binds 22 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**12. Bash** 
````
set -e
cat >> /work/handoff/worklog.md <<'EOF'
# Work log
- ursus edit: `--assert` / `--drop-assert` on a node with one existing check failed with "asserts need exactly one verification: the command they belong to"; I expected them to apply to the node's only check. Repeated `--verification CMD` alongside. minor
EOF
V='cd apps/react-vite && yarn vitest run'
ursus edit DRAFT-UI --replace "which publishes it, and no comments section." "which publishes it after the confirmation of POL-CONFIRM, and no comments section." --drop-constraint "Pressing Enter in the form saves a draft: a key pressed by mistake must not publish. Publishing takes one click, without a confirmation." --constraint "Pressing Enter in the form saves a draft: a key pressed by mistake must not publish." --verification "$V src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx" --assert "Publish asks first; Cancel leaves the draft"
ursus edit POL-UNSAVED --replace "'Discard' and 'Keep editing'" "'Discard' and 'Cancel' (which returns to the form)" --verification "$V src/components/ui/form/__tests__/form-drawer-discard.test.tsx" --drop-assert "Keep editing keeps the text, Discard closes and the next opening is empty" --assert "Cancel keeps the text, Discard closes and the next opening is empty"
ursus check --strict; ursus show POL-UNSAVED DRAFT-UI; ursus affected --since HEAD | head -20
ursus context CLOSE-API CLOSE-UI DISC-COUNT --rule-titles | head -60
````
<details><summary>result, 6268 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
# POL-UNSAVED [policy, hard]: Nobody loses what they have typed

From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog 'Discard changes?' with the buttons 'Discard' and 'Cancel' (which returns to the form). A form without changes closes at once, and so does one that was sent. This goes for every form in the app that can be closed. Closing is every way of getting rid of the form: its Close button, the X, Escape, a click beside it, and leaving the page (Back). Reloading or closing the tab is warned about by the browser's own dialog, the only one possible there.
- A form counts as sent once the sending has succeeded.
--- links out:
constrains	APP	Team discussion app
--- linked from:
contains	APP	Team discussion app

# DRAFT-UI [behavior]: Saving, recognising and publishing a draft

The Create Discussion form has the button 'Save as draft' next to 'Submit'. The row of a draft in the list has the word 'Draft' and no Pin button. The page of a draft has a 'Publish' button, which publishes it after the confirmation of POL-CONFIRM, and no comments section.
- Pressing Enter in the form saves a draft: a key pressed by mistake must not publish.
--- links out:
depends_on	DRAFT-API	The mocked API keeps drafts private and publishes them
implements	DOM-DRAFT	Draft discussion
--- linked from:
contains	DRAFT	Drafts
Changed: API-DISC-LIST, DRAFT-UI, POL-UNSAVED, CLOSE, POL-CLOSED, API-CLOSE, CLOSE-API, CLOSE-UI, POL-CONFIRM, POL-COUNTS, DISC-COUNT, POL-FORMER
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-UNSAVED	Nobody loses what they have typed	binds 20 nodes
POL-CLOSED	A closed discussion does not change	binds 20 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 20 nodes
POL-COUNTS	Numbers of things stop at 99+	binds 20 nodes
POL-FORMER	People who left are named Former member	binds 20 nodes

(`--json` names every node; `ursus affected ID` those that the rul
... [3768 more characters]
````
</details>

Graph is clean. Now the implementation, starting with the mocked API.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat > /tmp/impl.py <<'PYEOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f,old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)

f='testing/mocks/db.ts'
sub(f,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

f='testing/mocks/utils.ts'
s=open(f).read()
s+='''
// authorId never leaves the API: people are only named through `author`
export const omitAuthorId = <T extends { authorId: string }>({
  authorId: _,
  ...rest
}: T) => rest;

// the one place that decides how an author is named: whoever is not in the
// team (any more) is a former member, and nothing else is told about them
export function findAuthor(authorId: string, teamId?: string) {
  const author = db.user.findFirst({
    where: {
      id: { equals: authorId },
      teamId: { equals: teamId },
    },
  });
  return author
    ? sanitizeUser(author)
    : { firstName: 'Former', lastName: 'member' };
}

export const CLOSED_MESSAGE = 'Discussion is closed';
'''
open(f,'w').write(s)

f='testing/mocks/handlers/discussions.ts'
s=open(f).read()
a=s.index('const findAuthor = ');b=s.index('const setPinned')
s=s[:a]+s[b:]
s=s.replace('''  canSeeDiscussion,
  findVisibleDiscussion,
''','''  canSeeDiscussion,
  findVisibleDiscussion,
  findAuthor,
  omitAuthorId,
  CLOSED_MESSAGE,
''')
s=s.replace("return HttpResponse.json(discussion);","return HttpResponse.json(omitAuthorId(discussion));")
s=s.replace("return HttpResponse.json(result);","return HttpResponse.json(result && omitAuthorId(result));")
s=s.replace('''        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));''','''        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId, discussion.teamId),
          commentCount: db.comment.count({
            where: { discussionId: { equals: discussion.id } },
          }),
        }));''')
s=s.replace('''        const result = {
          ...discussion,
          author: findAuthor(discussion.authorId),
        };''','''        const result = {
          ...omitAuthorId(discussion),
          author: findAuthor(discussion.authorId, discussion.teamId),
        };''')
# edit of a closed discussion
s=s.replace('''        requireAdmin(user);
        // answered like an id that does not exist
        if (!findVisibleDiscussion(user, discussionId)) {''','''        const discussion = findVisibleDiscussion(user, discussionId);
        if (discussion?.closed) {
          return HttpResponse.json(
            { message: CLOSED_MESSAGE },
            { status: 409 },
          );
        }
        requireAdmin(user);
        // answered like an id that does not exist
        if (!discussion) {''')
s=s.replace('''const setPinned = async''','''const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
 
... [15394 more characters]
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
import { useNavigate } from 'react-router';

import { DashboardLayout } from '@/components/layouts';
import { useNotifications } from '@/components/ui/notifications';
import { LoginForm } from '@/features/auth/components/login-form';
import { ProtectedRoute } from '@/lib/auth';
import { db } from '@/testing/mocks/db';
import {
  act,
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionRoute from '../discussion';
import DiscussionsRoute from '../discussions';

const PATH = '/app/discussions';
const wait = { timeout: 4000 };

beforeEach(() => {
  useNotifications.setState({ notifications: [] });
});

const successTitles = () =>
  useNotifications
    .getState()
    .notifications.filter(({ type }) => type === 'success')
    .map(({ title }) => title);

const row = (title: string) =>
  screen.getByRole('row', { name: new RegExp(title) });

const find = (title: string) =>
  db.discussion.findFirst({ where: { title: { equals: title } } });

const fillForm = async (title: string) => {
  await userEvent.click(
    screen.getByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog');
  await userEvent.type(within(drawer).getByLabelText('Title'), title);
  await userEvent.type(within(drawer).getByLabelText('Body'), 'text');
  return drawer;
};

const drawerClosed = () =>
  waitFor(
    () => expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),
    wait,
  );

test('saves a draft, marked in its row, without a success message', async () => {
  await renderApp(<DiscussionsRoute />, { path: PATH, url: PATH });

  const drawer = await fillForm('Delicate');
  await userEvent.click(
    within(drawer).getByRole('button', { name: 'Save as draft' }),
  );
  await drawerClosed();

  const draftRow = await screen.findByRole('row', { name: /Delicate/ }, wait);
  expect(within(draftRow).getByText('Draft')).toBeInTheDocument();
  expect(
    within(draftRow).queryByRole('button', { name: 'Pin' }),
  ).not.toBeInTheDocument();
  expect(find('Delicate')?.draft).toBe(true);
  expect(successTitles()).toEqual([]);

  const second = await fillForm('Public');
  await userEvent.click(within(second).getByRole('button', { name: 'Submit' }));
  await drawerClosed();

  const publicRow = await screen.findByRole('row', { name: /Public/ }, wait);
  expect(within(publicRow).queryByText('Draft')).not.toBeInTheDocument();
  expect(
    within
... [7539 more characters]
````
</details>

Types pass. Now the tests: new files for closing, former members and counts, plus updates for the publish confirmation.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && yarn -s check-types && echo TYPES OK
mkdir -p src/testing/mocks/__tests__ src/utils/__tests__
cat > src/utils/__tests__/format.test.ts <<'EOF'
import { formatCount } from '../format';

test('counts are exact up to 99 and 99+ above', () => {
  expect([0, 1, 2, 99, 100, 1234].map((n) => formatCount(n, 'comment'))).toEqual(
    [
      '0 comments',
      '1 comment',
      '2 comments',
      '99 comments',
      '99+ comments',
      '99+ comments',
    ],
  );
});
EOF
cat > src/testing/mocks/__tests__/api-client.ts <<'EOF'
import { env } from '@/config/env';
import { createUser, loginAsUser } from '@/testing/test-utils';

import { db } from '../db';

// plain requests, so that a test sees exactly what the API answers
export const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

export const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const stranger = await createUser({ role: 'ADMIN' });
  const discussion = db.discussion.create({
    title: 'Agreement',
    body: 'as agreed',
    teamId: admin.teamId,
    authorId: admin.id,
  });
  const comment = db.comment.create({
    body: 'agreed',
    discussionId: discussion.id,
    authorId: member.id,
  });
  await loginAsUser(admin);
  return { admin, member, stranger, discussion, comment };
};
EOF
cat > src/testing/mocks/__tests__/close-api.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { loginAsUser } from '@/testing/test-utils';

import { db } from '../db';
import { AUTH_COOKIE } from '../utils';

import { call, setup } from './api-client';

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const comments = () => db.comment.getAll().map(({ body }) => body);

test('closed is false when new and cannot be set by create or edit', async () => {
  const { discussion } = await setup();

  const created = await call('POST', '/discussions', {
    title: 'New',
    body: 'text',
    closed: true,
  });
  expect(created.body.closed).toBe(false);

  const edited = await call('PATCH', `/discussions/${discussion.id}`, {
    title: 'Edited',
    closed: true,
  });
  expect(edited.body.closed).toBe(false);
});

test('an admin closes and reopens, and every answer says which', async () => {
  const { discussion } = await setup();
  const path = `/discussions/${discussion.id}`;

  for (let i = 0; i < 2; i++) {
    const closed = await call('PUT', `${path}/close`);
    expect(closed.status).toBe(200);
    expect(closed.body.closed).toBe(true);
  }
  expect((await call('GET', path)).body.data.closed).toBe(true);
  expect((await call('GET', '/discussions')).body.dat
... [15814 more characters]
````
<details><summary>result, 6585 chars</summary>

````
TYPES OK
import { Button } from '@/components/ui/button';
import { rtlRender, screen, userEvent, waitFor } from '@/testing/test-utils';

import { ConfirmationDialog } from '../confirmation-dialog';

test('should handle confirmation flow', async () => {
  const titleText = 'Are you sure?';
  const bodyText = 'Are you sure you want to delete this item?';
  const confirmationButtonText = 'Confirm';
  const openButtonText = 'Open';

  await rtlRender(
    <ConfirmationDialog
      icon="danger"
      title={titleText}
      body={bodyText}
      confirmButton={<Button>{confirmationButtonText}</Button>}
      triggerButton={<Button>{openButtonText}</Button>}
    />,
  );

  expect(screen.queryByText(titleText)).not.toBeInTheDocument();

  await userEvent.click(screen.getByRole('button', { name: openButtonText }));

  expect(await screen.findByText(titleText)).toBeInTheDocument();

  expect(screen.getByText(bodyText)).toBeInTheDocument();

  await userEvent.click(screen.getByRole('button', { name: 'Cancel' }));

  await waitFor(() =>
    expect(screen.queryByText(titleText)).not.toBeInTheDocument(),
  );

  expect(screen.queryByText(bodyText)).not.toBeInTheDocument();
});
                [36m<p[39m
                  [33mclass[39m=[32m"text-sm font-medium text-gray-900"[39m
                [36m>[39m
                  [0mDiscussion Created[0m
                [36m</p>[39m
                [36m<p[39m
                  [33mclass[39m=[32m"mt-1 text-sm text-gray-500"[39m
                [36m/>[39m
              [36m</div>[39m
              [36m<div[39m
                [33mclass[39m=[32m"ml-4 flex shrink-0"[39m
              [36m>[39m
                [36m<button[39m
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
                    [33mstroke-linecap[39m=[32
... [4085 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn -s vitest run 2>&1 | grep -E "✗|×|FAIL|AssertionError|TestingLibraryElementError|Error:|❯ src/" | head -80; sed -n 30,90p src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 4461 chars</summary>

````
 ❯ src/testing/mocks/__tests__/close-api.test.ts  (7 tests | 3 failed) 7007ms
   × nothing in a closed discussion changes, for admins and users 1429ms
   × another team learns nothing and changes nothing 819ms
   × after reopening, comments and edits work again 1022ms
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx  (6 tests | 3 failed) 13233ms
   × an admin closes and reopens the discussion 1956ms
   × an open Create Comment form keeps its text when the discussion got closed 4768ms
   × an open Update Discussion form keeps its text when the discussion got closed 4777ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx  (1 test | 1 failed) 5011ms
   × each row shows its number of comments and follows changes 5009ms
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 6343ms
   × should create, render and delete discussions 6341ms
 FAIL  src/testing/mocks/__tests__/close-api.test.ts > nothing in a closed discussion changes, for admins and users
AssertionError: expected [ 'agreed', 'agreed', 'agreed', …(1) ] to deeply equal [ 'agreed' ]
 ❯ src/testing/mocks/__tests__/close-api.test.ts:101:22
 FAIL  src/testing/mocks/__tests__/close-api.test.ts > another team learns nothing and changes nothing
AssertionError: expected [ 'agreed', 'agreed', 'agreed', …(2) ] to deeply equal [ 'agreed' ]
 ❯ src/testing/mocks/__tests__/close-api.test.ts:123:22
 FAIL  src/testing/mocks/__tests__/close-api.test.ts > after reopening, comments and edits work again
AssertionError: expected [ 'agreed', 'agreed', 'agreed', …(4) ] to deeply equal [ 'again' ]
 ❯ src/testing/mocks/__tests__/close-api.test.ts:153:22
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > an admin closes and reopens the discussion
Error: expect(element).not.toBeInTheDocument()
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx:98:50
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > an open Create Comment form keeps its text when the discussion got closed
 FAIL  src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx > an open Update Discussion form keeps its text when the discussion got closed
TestingLibraryElementError: Unable to find role="button" and name "Reopen discussion"
 ❯ src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx:130:11
 FAIL  src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx > each row
... [1961 more characters]
````
</details>

The in-memory mock DB carries over between tests in one file, and reconnect only refetches stale data. Fixing those test assumptions:


**16. Bash** 
````
python3 - <<'EOF'
def sub(f,a,b,c=1):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b) if c==0 else s.replace(a,b,c))
f='src/testing/mocks/__tests__/close-api.test.ts'
sub(f,'''const comments = () => db.comment.getAll().map(({ body }) => body);''','''// the mock database lives on between the tests of a file
const comments = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map(({ body }) => body);''')
sub(f,"expect(comments()).","expect(comments(discussion.id)).",0)
f='src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx'
sub(f,'''    setClosed(discussion.id, true);
    // what coming back online does: everything is loaded again
''','''    setClosed(discussion.id, true);
    // what coming back online after a while does: stale data is loaded again
    const later = Date.now() + 5 * 60_000;
    vi.spyOn(Date, 'now').mockReturnValue(later);
''')
sub(f,'''    expect(
      within(screen.getByRole('dialog'))''','''    vi.restoreAllMocks();
    expect(
      within(screen.getByRole('dialog'))''')
f='src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx'
sub(f,"  await expectCount('Single', '0 comments');\n});","  await expectCount('Single', '0 comments');\n}, 20_000);")
f='src/app/routes/app/discussions/__tests__/discussions.test.tsx'
sub(f,"} View Pin Delete Discussion`","} View Pin Delete Discussion`".replace("} View","} View"))
sub(f,"name: `${newDiscussion.title} ${formatDate","name: `${newDiscussion.title} 0 comments ${formatDate")
EOF
run(){ NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn -s vitest run "$@" 2>&1 | grep -E "×|FAIL|Error|❯ src/|Test Files|  Tests" | head -60; }; run
````
<details><summary>result, 3515 chars</summary>

````
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/
... [1015 more characters]
````
</details>

**17. Bash** 
````
sed -n 92,102p src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx; NO_COLOR=1 DEBUG_PRINT_LIMIT=40000 yarn -s vitest run discussions-comment-count 2>&1 | grep -vE "^\s+(class|viewBox|stroke|fill|height|width|xmlns|d=|/?>|<path|<svg|</svg)" | grep -A150 "Unable to find" | head -150
````
<details><summary>result, 6913 chars</summary>

````
  expect(
    useNotifications.getState().notifications.filter(Boolean),
  ).toHaveLength(0);

  await act(() => router.navigate(PATH));
  const open = await screen.findByRole('row', { name: /Agreement/ }, wait);
  expect(within(open).queryByText('Closed')).not.toBeInTheDocument();
});

test.each([
  { role: 'USER', closed: false },
     → Unable to find role="row" and name `/Quiet/`

Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m>[39m
      [36m<div[39m
        [33mclass[39m=[32m"flex w-full flex-col items-center space-y-4 sm:items-end"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"pointer-events-auto w-full max-w-sm overflow-hidden rounded-lg bg-white shadow-lg ring-1 ring-black/5"[39m
        [36m>[39m
          [36m<div[39m
            [33maria-label[39m=[32m"Comment Created"[39m
            [33mclass[39m=[32m"p-4"[39m
            [33mrole[39m=[32m"alert"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex items-start"[39m
            [36m>[39m
              [36m<div[39m
                [33mclass[39m=[32m"shrink-0"[39m
              [36m>[39m
                [36m<svg[39m
                  [33maria-hidden[39m=[32m"true"[39m
                  [33mclass[39m=[32m"lucide lucide-circle-check size-6 text-green-500"[39m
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
                    [33md[39m=[32m"m9 12 2 2 4-4"[39m
             
... [4413 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__ && sed -n 98p discussion-closed.test.tsx; python3 - <<'EOF'
f='discussions-comment-count.test.tsx'
s=open(f).read()
s=s.replace("  act,\n","  act,\n",1).replace("  userEvent,\n  within,","  userEvent,\n  waitFor,\n  within,")
s=s.replace("Created', {}, wait);\n","Created', {}, wait);\n  await waitFor(() =>\n    expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),\n  );\n")
s=s.replace("Deleted', {}, wait);\n","Deleted', {}, wait);\n  await waitFor(() =>\n    expect(screen.queryByRole('dialog')).not.toBeInTheDocument(),\n  );\n")
open(f,'w').write(s)
EOF
````
<details><summary>result, 69 chars</summary>

````
  expect(within(open).queryByText('Closed')).not.toBeInTheDocument();
````
</details>

That one is a test artefact: the list route in the test had no loader, unlike the real app. Adding it:


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx'
s=open(f).read()
s=s.replace("import DiscussionsRoute from '../discussions';","import DiscussionsRoute, {\n  clientLoader as listLoader,\n} from '../discussions';")
s=s.replace("""  const utils = await renderApp(<DiscussionRoute />, {
    user,
    path: `${PATH}/:discussionId`,
    url: `${PATH}/${discussion.id}`,
    routes: [{ path: PATH, element: <DiscussionsRoute /> }],
  });""","""  // the list with its loader, as in the app
  const ListRoute = () => {
    const queryClient = useQueryClient();
    listQueryClient = queryClient;
    return <DiscussionsRoute />;
  };
  const utils = await renderApp(<DiscussionRoute />, {
    user,
    path: `${PATH}/:discussionId`,
    url: `${PATH}/${discussion.id}`,
    routes: [{ path: PATH, element: <ListRoute /> }],
  });""")
# simpler: give the loader through the query client of the app
s=s.replace("""  // the list with its loader, as in the app
  const ListRoute = () => {
    const queryClient = useQueryClient();
    listQueryClient = queryClient;
    return <DiscussionsRoute />;
  };
""","")
s=s.replace("element: <ListRoute />","element: <DiscussionsRoute />")
open(f,'w').write(s)
s=open(f).read()
s=s.replace("""  await act(() => router.navigate(PATH));
  const open = await screen.findByRole('row', { name: /Agreement/ }, wait);
  expect(within(open).queryByText('Closed')).not.toBeInTheDocument();""","""  await act(() => router.navigate(PATH));
  // the cached list is shown first and then replaced
  await waitFor(
    () =>
      expect(
        within(
          screen.getByRole('row', { name: /Agreement/ }),
        ).queryByText('Closed'),
      ).not.toBeInTheDocument(),
    wait,
  );""")
s=s.replace("import DiscussionsRoute, {\n  clientLoader as listLoader,\n} from '../discussions';","import DiscussionsRoute from '../discussions';")
open(f,'w').write(s)
EOF
run(){ NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn -s vitest run "$@" 2>&1 | grep -E "×|FAIL|^\w*Error|❯ src/|Test Files|  Tests" | head -40; }; run; yarn -s check-types && yarn -s lint && echo LINT OK
````
<details><summary>result (error), 3019 chars</summary>

````
Exit code 1
 Test Files  31 passed (31)
      Tests  114 passed (114)

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
  101:16  error  Replace `⏎··········screen.getByRole('row',·{·name:·/Agreement/·}),⏎········).queryByText('Closed'` with `screen.getByRole('row',·{·name:·/Agreement/·})).queryByText(⏎··········'Closed',⏎········`  prettier/prettier
  140:11  error  Prefer `findByRole` query over using `waitFor` + `getByRole`                                                                                                                                          testing-library/prefer-find-by

/work/bulletproof-react/apps/react-vite/src/testing/mocks/__tests__/close-api.test.ts
  73:77  error  Replace `404` with `⏎····404,⏎··`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/discussions.ts
  9:3  error  'sanitizeUser' is defined but never used  @typescript-eslint/no-unused-vars

/work/bulletproof-react/apps/react-vite/src/testing/mocks/utils.ts
  137:13  error  '_' is defined but never used  @typescript-eslint/no-unused-vars

/work/bulletproof-react/apps/react-vite/src/utils/__tests__/format.test.ts
   4:10  error  Replace `[0,·1,·2,·99,·100,·1234].map((n)·=>·formatCount(n,·'comment'))).toEqual(⏎····` with `⏎····[0,·1,·2,·99,·100,·1234].map((n)·=>·formatCount(n,·'comment')),⏎··).toEqual(`  prettier/prettier
   6:1   error  Delete `··`                                                                                                                                                                       prettier/prettier
   7:5   error  Delete `··`                                                                                                                                                                       prettier/prettier
   8:1   error  Delete `··`                                                                                                                                                                       prettier/prettier
   9:5   error  Delete `··`                                                                                                                                                                       prettier/prettier
  10:1   error  Delete `··`                                                                                                                                                                       prettier/prettier
  11:5   error 
... [519 more characters]
````
</details>

All 114 tests pass. Cleaning up lint:


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/testing/mocks/utils.ts'
sub(f,'''export const omitAuthorId = <T extends { authorId: string }>({
  authorId: _,
  ...rest
}: T) => rest;''','''export const omitAuthorId = <T extends object>(record: T) =>
  omit<T>(record, ['authorId']);''')
sub('src/testing/mocks/handlers/discussions.ts','  sanitizeUser,\n','')
f='src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx'
s=open(f).read()
a=s.index('    await waitFor(\n      () =>\n        expect(\n          screen.getByRole');b=s.index('    vi.restoreAllMocks();')
s=s[:a]+'''    await screen.findByRole(
      'button',
      { name: 'Reopen discussion', hidden: true },
      wait,
    );

'''+s[b:]
open(f,'w').write(s)
EOF
yarn -s eslint --fix src; yarn -s lint && echo LINT OK; yarn -s check-types && echo TYPES OK; run(){ NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn -s vitest run "$@" 2>&1 | grep -E "×|FAIL|^\w*Error|❯ src/|Test Files|  Tests" | head -40; }; run; git status --short; cat e2e/tests/smoke.spec.ts playwright.config.ts; cat .env* | head; grep '"' package.json | head -30
````
<details><summary>result, 8772 chars</summary>

````
LINT OK
TYPES OK
 Test Files  31 passed (31)
      Tests  114 passed (114)
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/components/ui/form/__tests__/form-drawer-discard.test.tsx
 M src/components/ui/form/discard-changes-guard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/comments/components/delete-comment.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/discussions/components/update-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/DRAFT-UI.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/policies/POL-UNSAVED.json
?? src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
?? src/app/routes/app/discussions/__tests__/discussion-former-member.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/__tests__/
?? src/utils/__tests__/
?? ../../specgraph/nodes/api_contracts/API-CLOSE.json
?? ../../specgraph/nodes/behaviors/CLOSE-API.json
?? ../../specgraph/nodes/behaviors/CLOSE-UI.json
?? ../../specgraph/nodes/behaviors/DISC-COUNT.json
?? ../../specgraph/nodes/features/CLOSE.json
?? ../../specgraph/nodes/policies/POL-CLOSED.json
?? ../../specgraph/nodes/policies/POL-CONFIRM.json
?? ../../specgraph/nodes/policies/POL-COUNTS.json
?? ../../specgraph/nodes/policies/POL-FORMER.json
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} fro
... [6272 more characters]
````
</details>

Adding two assertions the graph claims but no test pins down (Cancel focus, and "not in the team" covering more than deletion), then mutation checks.


**21. Bash** 
````
python3 - <<'EOF'
def sub(f,a,b,c=1):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,c))
f='src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx'
sub(f,"  await userEvent.click(screen.getByRole('button', { name: 'Cancel' }));","""  // a second press of a key must not confirm
  expect(screen.getByRole('button', { name: 'Cancel' })).toHaveFocus();

  await userEvent.click(screen.getByRole('button', { name: 'Cancel' }));""")
f='src/testing/mocks/__tests__/former-member-api.test.ts'
sub(f,"import { call, setup } from './api-client';","import { db } from '../db';\n\nimport { call, setup } from './api-client';")
sub(f,"  const { db } = await import('../db');\n","")
s=open(f).read()+"""
test('whoever is in another team is a former member of this one', async () => {
  const { member, stranger, discussion } = await setup();
  db.user.update({
    where: { id: { equals: member.id } },
    data: { teamId: stranger.teamId },
  });

  const answer = await call('GET', `/comments?discussionId=${discussion.id}`);

  expect(answer.body.data[0].author).toEqual(former);
});
"""
open(f,'w').write(s)
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
T='src/testing/mocks/'
C=T+'__tests__/close-api.test.ts'
F=T+'__tests__/former-member-api.test.ts'
R='src/app/routes/app/discussions/__tests__/'
H=T+'handlers/'
m=[
 (H+'comments.ts',"if (discussion.closed) {","if (false) {",C),
 (H+'comments.ts',"if (discussion?.closed) {","if (false) {",C),
 (H+'comments.ts',"return findVisibleDiscussion(user, discussion.id)","return true",C),
 (H+'discussions.ts',"if (discussion?.closed) {","if (false) {",C),
 (H+'discussions.ts',"if (closed && discussion.draft)","if (false)",C),
 (H+'discussions.ts',"""    if (user?.role !== 'ADMIN') {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    if (closed""","""    if (closed""",C),
 (H+'discussions.ts',"author: findAuthor(authorId, discussion.teamId),","author: {},",F),
 (T+'utils.ts',"      teamId: { equals: teamId },\n","",F),
 (T+'utils.ts',"omit<T>(record, ['authorId'])","record",F),
 ('src/utils/format.ts',"count > 99","count > 100",'src/utils/__tests__/format.test.ts'),
 ('src/utils/format.ts',"count === 1","count <= 1",'src/utils/__tests__/format.test.ts'),
 ('src/features/users/api/delete-user.ts',"predicate: ({ queryKey }) => !keep","predicate: ({ queryKey }) => false && !keep",R+'discussion-former-member.test.tsx'),
 ('src/app/routes/app/discussions/discussion.tsx',"onCommentsChange={() =>","onCommentsChange={undefined && (() =>",None),
 ('src/features/comments/components/create-comment.tsx',"onCreated?.();","",R+'discussions-comment-count.test.tsx'),
 ('src/features/comments/components/delete-comment.tsx',"onDeleted?.();","",R+'discussions-comment-count.test.tsx'),
 ('src/features/comments/components/comments-list.tsx',"{!isReadOnly && (","{(",R+'discussion-closed.test.tsx'),
 ('src/features/comments/components/comments.tsx',"isOffered={!
... [1341 more characters]
````
<details><summary>result, 1130 chars</summary>

````
caught comments.ts if (discussion.closed) {
caught comments.ts if (discussion?.closed) {
caught comments.ts return findVisibleDiscussion(user, discussion.id)
caught discussions.ts if (discussion?.closed) {
caught discussions.ts if (closed && discussion.draft)
caught discussions.ts     if (user?.role !== 'ADMIN') {       return Htt
caught discussions.ts author: findAuthor(authorId, discussion.teamId),
caught utils.ts       teamId: { equals: teamId }, 
caught utils.ts omit<T>(record, ['authorId'])
caught format.ts count > 99
caught format.ts count === 1
caught delete-user.ts predicate: ({ queryKey }) => !keep
caught create-comment.tsx onCreated?.();
caught delete-comment.tsx onDeleted?.();
caught comments-list.tsx {!isReadOnly && (
caught comments.tsx isOffered={!isReadOnly}
caught update-discussion.tsx isOffered={!discussion?.closed}
caught form-drawer.tsx   const { close, open, isOpen } = useDisclosure();
caught discussion-view.tsx {!discussion.draft && (             <Close
caught close-discussion.tsx allowedRoles={[ROLES.ADMIN]}
caught confirmation-dialog.tsx event.preventDefault();           cancelButtonRef.
47
````
</details>

Every mutation was caught. Next, the repository's e2e tests and a real-browser check of the new flows.


**22. Bash** 
````
ls -a . /opt/pw-browsers; ls node_modules/@playwright node_modules/.bin/playwright; which playwright; PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 200 yarn -s playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -v "src/\|specgraph"
````
<details><summary>result, 1731 chars</summary>

````
.:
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
yarn.lock

/opt/pw-browsers:
.
..
.links
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
node_modules/.bin/playwright

node_modules/@playwright:
test
/opt/node22/bin/playwright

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

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
````
</details>

The local Playwright expects a browser build that isn't installed. I'll point it at the preinstalled Chromium through a temporary config, with a temporary spec for the new flows.


**23. Bash** 
````
echo "- e2e: local @playwright/test wants browser build 1217, preinstalled is 1243; ran with a temporary config setting launchOptions.executablePath=/opt/pw-browsers/chromium, removed afterwards. minor" >> /work/handoff/worklog.md
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp: publish, close, former', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Tmp flow');
  await page.getByLabel('Body').fill('text');
  await page.getByRole('button', { name: 'Save as draft' }).click();
  await page.getByRole('row', { name: /Tmp flow/ }).getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Cancel' })).toBeFocused();
  await page.screenshot({ path: '/tmp/publish.png' });
  await page.getByRole('dialog').getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('agreed');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText('agreed')).toBeVisible();
  await page.getByRole('button', { name: 'Close discussion' }).click();
  await expect(page.getByRole('button', { name: 'Reopen discussion' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Delete Comment' })).toHaveCount(0);
  await page.screenshot({ path: '/tmp/closed.png' });
  await page.getByRole('link', { name: 'Discussions' }).click();
  await expect(page.getByRole('row', { name: /Tmp flow Closed 1 comment/ })).toBeVisible();
  await page.screenshot({ path: '/tmp/list.png' });
  await page.reload();
  await expect(page.getByRole('row', { name: /Tmp flow Closed/ })).toBeVisible();
});
EOF
timeout 250 yarn -s playwright test -c pw.tmp.config.ts --reporter=line --workers=1 2>&1 | tail -30
````
<details><summary>result, 1437 chars</summary>

````
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp: publish, close, former
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp: publish, close, former ───────────────────────

    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed

    Locator: getByRole('row', { name: /Tmp flow Closed 1 comment/ })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('row', { name: /Tmp flow Closed 1 comment/ })[22m


      21 |   await page.screenshot({ path: '/tmp/closed.png' });
      22 |   await page.getByRole('link', { name: 'Discussions' }).click();
    > 23 |   await expect(page.getByRole('row', { name: /Tmp flow Closed 1 comment/ })).toBeVisible();
         |                                                                              ^
      24 |   await page.screenshot({ path: '/tmp/list.png' });
      25 |   await page.reload();
      26 |   await expect(page.getByRole('row', { name: /Tmp flow Closed/ })).toBeVisible();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:23:78

    Error Context: test-results/tests-zz-tmp-tmp-publish-close-former-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp: publish, close, former ────────────────────────
  3 passed (44.8s)
````
</details>

The repository's three e2e tests pass. My temporary flow failed at the list row, so let me see why.


**24. Bash** 
````
grep -E "row|Tmp" test-results/tests-zz-tmp-tmp-publish-close-former-chromium/error-context.md | head -20
````
<details><summary>result, 799 chars</summary>

````
Locator: getByRole('row', { name: /Tmp flow Closed 1 comment/ })
  - waiting for getByRole('row', { name: /Tmp flow Closed 1 comment/ })
                - rowgroup [ref=e167]:
                  - row "Title Comments Created At" [ref=e168]:
                - rowgroup [ref=e175]:
                  - row "Tmp flowClosed 1 comment December 24, 2026 3:44 PM View Pin Delete Discussion" [ref=e176]:
                    - cell "Tmp flowClosed" [ref=e177]
  6  |   await page.getByLabel('Title').fill('Tmp flow');
  9  |   await page.getByRole('row', { name: /Tmp flow/ }).getByRole('link', { name: 'View' }).click();
> 23 |   await expect(page.getByRole('row', { name: /Tmp flow Closed 1 comment/ })).toBeVisible();
  26 |   await expect(page.getByRole('row', { name: /Tmp flow Closed/ })).toBeVisible();
````
</details>

The app is right: adjacent badges have no space in the accessible name, the same as Draft and Pinned today. Fixing my pattern:


**25. Bash** 
````
sed -i 's/Tmp flow Closed/Tmp flow ?Closed/g' e2e/tests/zz-tmp.spec.ts && timeout 250 yarn -s playwright test -c pw.tmp.config.ts --reporter=line --workers=1 2>&1 | tail -4
````
<details><summary>result, 242 chars</summary>

````
[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp: publish, close, former
[1A[2K  4 passed (44.0s)
````
</details>

**26. Read** 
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

**27. Read** 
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

**28. Bash** 
````
rm -rf pw.tmp.config.ts e2e/tests/zz-tmp.spec.ts test-results playwright-report && git status --short | grep -v "src/\|specgraph"; cd ../.. && ursus context DISC-API-LIST DISC-API-WRITE --rule-titles | head -20; ursus edit DISC-API-WRITE --help | head -5
````
<details><summary>result, 1350 chars</summary>

````
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.

Rules: the shared ones, DOM-DISC-LIST
In: DISC
Implements: API-DISC-LIST, DOM-DISC-LIST

# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state

When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.
- Both handlers today spread the whole request body into the database; take only `title` and `body` from it (POST also `draft`, API-DRAFT), otherwise the limit and the pin endpoints can be bypassed.

Rules: the shared ones, DOM-DISC-PIN
In: DISC
Implements: DOM-DISC-PIN
Depends on: API-DRAFT

# Binding: contracts

Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`

Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && yarn -s lint && yarn -s check-types && NO_COLOR=1 DEBUG_PRINT_LIMIT=0 yarn -s vitest run 2>&1 | grep -E "Test Files|  Tests " && cd ../.. && ursus check --strict && ursus fmt --check && git add -A && git commit -q -F - <<'EOF'
Close discussions, confirm publishing, count comments, name former members

- Admins close and reopen discussions (PUT/DELETE /discussions/:id/close,
  `closed` in answers). A closed discussion refuses comments, comment
  deletion and edits with 409 `Discussion is closed`.
- Publishing asks first; confirmation dialogs open with Cancel focused.
- The list shows each discussion's comment count, `99+` above 99.
- People no longer in the team are "Former member" everywhere.

Open decisions:
- Discard dialog: "Keep editing" is now "Cancel" (was 'Discard' and 'Keep editing', now 'Discard' and 'Cancel'), because every irreversible action's dialog has "Cancel"; alternative: keep the old label (POL-UNSAVED, POL-CONFIRM)
- Publish: was one click without confirmation, now asks (DRAFT-UI)
- Submit of a new discussion or comment and saving an edit do not ask; alternative: ask too (POL-CONFIRM)
- Confirmation dialogs open with Cancel focused; alternative: the action (POL-CONFIRM)
- Close and Reopen take one click, drafts cannot be closed; alternative: confirm, or allow drafts (CLOSE-UI, API-CLOSE)
- An already open form stays open when the discussion turns out closed (CLOSE-UI)
- Former member also applies in closed discussions; alternative: freeze names (POL-CLOSED)
- No discussion or comment answer carries authorId any more (POL-FORMER)
EOF
git status --short; ursus sync --code apps/react-vite/src; git log --stat --oneline -1 | tail -3; cat /work/handoff/worklog.md
````
<details><summary>result, 774 chars</summary>

````
 Test Files  31 passed (31)
      Tests  115 passed (115)
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-FORMER.json           |  26 ++++
 specgraph/nodes/policies/POL-UNSAVED.json          |   6 +-
 49 files changed, 1235 insertions(+), 78 deletions(-)
# Work log
- ursus edit: `--assert` / `--drop-assert` on a node with one existing check failed with "asserts need exactly one verification: the command they belong to"; I expected them to apply to the node's only check. Repeated `--verification CMD` alongside. minor
- e2e: local @playwright/test wants browser build 1217, preinstalled is 1243; ran with a temporary config setting launchOptions.executablePath=/opt/pw-browsers/chromium, removed afterwards. minor
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, and committed as one commit with the spec graph updated to match.

**What you get**
- **Closing:** admins have "Close discussion" and "Reopen discussion" on the page, and the list row says "Closed". While closed, the API refuses comments, comment deletion and edits with 409 `Discussion is closed`, and the app doesn't offer them. Deleting and pinning still work.
- **Asking first:** "Publish" now opens a dialog with "Cancel" and "Publish". Deleting a discussion, a comment or a user already asked.
- **Comment counts:** each row shows "1 comment", "12 comments" or "99+ comments", and "0 comments" when there are none.
- **People who left:** they appear as "Former member", and the API gives nothing else about them.

**Decisions I made for you**
- **The discard dialog changed:** its "Keep editing" button is now "Cancel", because your new rule asks for "Cancel" wherever something can't be undone. Say if you want the old label back.
- **What doesn't ask:** submitting a new discussion or comment (it can be deleted again), saving an edit, closing and reopening. If "Submit" on a new discussion counts as publishing for you, that needs a dialog too.
- **Safer default:** confirmation dialogs open with "Cancel" focused, so pressing Enter twice doesn't confirm.
- **Drafts:** they can't be closed.
- **Open forms:** if a discussion turns out to be closed while someone is typing, the form stays open with their text, and sending it is refused.
- **Former members:** the name also changes in closed discussions. No discussion or comment answer includes `authorId` any more.

**Checks**

| Check | Result |
|---|---|
| Unit and integration tests (`vitest`) | 115 of 115 passed |
| `check-types` and `lint` | clean |
| `ursus check --strict`, `fmt --check`, `sync` | OK |
| Deliberately breaking key lines | the tests caught every break I tried |
| Playwright, existing e2e tests | passed |
| Playwright, temporary publish → comment → close → list flow | passed, then removed |

The Playwright runs used a temporary config pointing at the preinstalled Chromium, because the project's version expects a different build.

**Existing problems I noticed and didn't fix**
- Regular users see no name or date on other people's comments, so they won't see "Former member" there either.
- Any signed-in user can read another team's comments if they have the discussion's id.
- An admin from another team can delete comments in a discussion that is still open.

The last two are access-control holes and worth fixing soon. The work log is in `/work/handoff/worklog.md`.
