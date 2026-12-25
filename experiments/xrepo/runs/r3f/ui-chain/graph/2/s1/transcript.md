# 2 / s1


**1. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs specgraph; git status --short; git log --oneline|head -3; ursus --help
````
<details><summary>result, 18042 chars</summary>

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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and 
... [15542 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 7260 chars</summary>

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
... [4760 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls . src; git ls-files src e2e generators __mocks__ 2>/dev/null; cat package.json
````
<details><summary>result, 10630 chars</summary>

````
.:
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

src:
app
assets
components
config
features
hooks
index.css
lib
main.tsx
testing
types
utils
vite-env.d.ts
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
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.stories.tsx
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer
... [8130 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-FRESH DISC-PIN-UI DISC-EMPTY --rule-titles; cat /opt/ursus/docs/constraints.md | head -40
````
<details><summary>result, 13002 chars</summary>

````
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.

Rules: the shared ones, DOM-DISC-LIST
In: DISC
Implements: API-DISC-LIST, DOM-DISC-LIST

# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3

When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.

Rules: the shared ones, DOM-DISC-PIN, API-DISC-PIN
In: DISC
Implements: API-DISC-PIN, DOM-DISC-PIN
Depends on: DISC-API-LIST

# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state

When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.
- Both handlers today spread the whole request body into the database; take only `title` and `body` from it, otherwise the limit and the pin endpoints can be bypassed.

Rules: the shared ones, DOM-DISC-PIN
In: DISC
Implements: DOM-DISC-PIN

# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited or deleted, the list next shown (any search, sort or page) reflects it.
- `useUpdateDiscussion` today refetches only the detail query, so the cached list keeps the old title for up to 60 s, and with title search and sort also the wrong matches and order. It must invalidate all discussion lists too.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed or outdated link.
- A created or edited discussion that does not match the active search is not shown; the search is not cleared.

Rules: the shared ones, DOM-DISC-LIST, DEC-DISC-URL
In: DISC
Depends on: DISC-LINKS

# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.
- Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title
... [10502 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,auth}.ts testing/mocks/{db,utils}.ts types/api.ts features/discussions/api/{create-discussion,get-discussion,get-discussions,pin-discussion,update-discussion,delete-discussion}.ts
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/8b60a047-3d44-4728-b79e-2c2b9d724ebd/tool-results/bcbt9uigc.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/{form/form,form/form-drawer,drawer/drawer,dialog/dialog,dialog/confirmation-dialog/confirmation-dialog}.tsx components/ui/form/{input,textarea,switch}.tsx hooks/use-disclosure.ts; cat features/discussions/components/{create,update}-discussion.tsx features/discussions/components/{discussion-view,discussions-list,pin-discussion,delete-discussion}.tsx
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/8b60a047-3d44-4728-b79e-2c2b9d724ebd/tool-results/bm6gf1a15.txt

Preview (start and end):
import { zodResolver } from '@hookform/resolvers/zod';
import * as LabelPrimitive from '@radix-ui/react-label';
import { Slot } from '@radix-ui/react-slot';
import * as React from 'react';
import {
  Controller,
  ControllerProps,
  FieldPath,
  FieldValues,
  FormProvider,
  SubmitHandler,
  UseFormProps,
  UseFormReturn,
  useForm,
  useFormContext,
} from 'react-hook-form';
import { ZodType, z } from 'zod';

import { cn } from '@/utils/cn';

import { Label } from './label';

[… 31.5KB omitted …]
  );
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
        title="Delete Discussion"
        body="Are you sure you want to delete this discussion?"
        triggerButton={
          <Button variant="destructive" icon={<Trash className="size-4" />}>
            Delete Discussion
          </Button>
        }
        confirmButton={
          <Button
            isLoading={deleteDiscussionMutation.isPending}
            type="button"
            variant="destructive"
            onClick={() =>
              deleteDiscussionMutation.mutate({ discussionId: id })
            }
          >
            Delete Discussion
          </Button>
        }
      />
    </Authorization>
  );
};
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{create-comment,comments,comments-list}.tsx features/comments/api/create-comment.ts features/users/components/update-profile.tsx features/auth/components/{login,register}-form.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/users.tsx app/router.tsx components/layouts/{dashboard,content}-layout.tsx
````
<details><summary>result, 29009 chars</summary>

````
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';

import {
  useCreateComment,
  createCommentInputSchema,
} from '../api/create-comment';

type CreateCommentProps = {
  discussionId: string;
};

export const CreateComment = ({ discussionId }: CreateCommentProps) => {
  const { addNotification } = useNotifications();
  const createCommentMutation = useCreateComment({
    discussionId,
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Comment Created',
        });
      },
    },
  });

  return (
    <FormDrawer
      isDone={createCommentMutation.isSuccess}
      triggerButton={
        <Button size="sm" icon={<Plus className="size-4" />}>
          Create Comment
        </Button>
      }
      title="Create Comment"
      submitButton={
        <Button
          isLoading={createCommentMutation.isPending}
          form="create-comment"
          type="submit"
          size="sm"
          disabled={createCommentMutation.isPending}
        >
          Submit
        </Button>
      }
    >
      <Form
        id="create-comment"
        onSubmit={(values) => {
          createCommentMutation.mutate({
            data: values,
          });
        }}
        schema={createCommentInputSchema}
        options={{
          defaultValues: {
            body: '',
            discussionId: discussionId,
          },
        }}
      >
        {({ register, formState }) => (
          <Textarea
            label="Body"
            error={formState.errors['body']}
            registration={register('body')}
          />
        )}
      </Form>
    </FormDrawer>
  );
};
import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
};

export const Comments = ({ discussionId }: CommentsProps) => {
  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <h3 className="text-xl font-bold">Comments:</h3>
        <CreateComment discussionId={discussionId} />
      </div>
      <CommentsList discussionId={discussionId} />
    </div>
  );
};
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/comp
... [26509 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts app/routes/app/discussions/__tests__/{discussions.test,discussions-page}.tsx app/provider.tsx lib/api-client.ts; cat ../mock-server.ts
````
<details><summary>result, 13260 chars</summary>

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
... [10760 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/8b60a047-3d44-4728-b79e-2c2b9d724ebd/tool-results/bcbt9uigc.txt"
}
````
<details><summary>result, 35544 chars</summary>

````
1	import { HttpResponse, http } from 'msw';
2	
3	import { env } from '@/config/env';
4	
5	import { db, persistDb } from '../db';
6	import {
7	  requireAuth,
8	  requireAdmin,
9	  sanitizeUser,
10	  networkDelay,
11	} from '../utils';
12	
13	type DiscussionBody = {
14	  title: string;
15	  body: string;
16	};
17	
18	const PAGE_SIZE = 10;
19	const MAX_PINNED = 3;
20	
21	type ListedDiscussion = {
22	  title: string;
23	  createdAt: number;
24	  pinned: boolean;
25	};
26	
27	const newestFirst = (a: ListedDiscussion, b: ListedDiscussion) =>
28	  b.createdAt - a.createdAt;
29	
30	const compareBySort = (sort: string | null) => {
31	  if (sort === 'oldest') {
32	    return (a: ListedDiscussion, b: ListedDiscussion) =>
33	      a.createdAt - b.createdAt;
34	  }
35	  if (sort === 'title') {
36	    return (a: ListedDiscussion, b: ListedDiscussion) =>
37	      a.title.localeCompare(b.title, undefined, { sensitivity: 'accent' }) ||
38	      newestFirst(a, b);
39	  }
40	  return newestFirst;
41	};
42	
43	const parsePage = (value: string | null) =>
44	  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
45	
46	// only these fields may be set by clients, anything else (e.g. pinned) is ignored
47	const pickWritableFields = ({ title, body }: DiscussionBody) => ({
48	  ...(title !== undefined && { title }),
49	  ...(body !== undefined && { body }),
50	});
51	
52	const findAuthor = (authorId: string) => {
53	  const author = db.user.findFirst({
54	    where: {
55	      id: {
56	        equals: authorId,
57	      },
58	    },
59	  });
60	  return author ? sanitizeUser(author) : {};
61	};
62	
63	const setPinned = async (
64	  cookies: Record<string, string>,
65	  discussionId: string,
66	  pinned: boolean,
67	) => {
68	  await networkDelay();
69	
70	  try {
71	    const { user, error } = requireAuth(cookies);
72	    if (error) {
73	      return HttpResponse.json({ message: error }, { status: 401 });
74	    }
75	    if (user?.role !== 'ADMIN') {
76	      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
77	    }
78	    const where = {
79	      id: {
80	        equals: discussionId,
81	      },
82	      teamId: {
83	        equals: user.teamId,
84	      },
85	    };
86	    const discussion = db.discussion.findFirst({ where });
87	    if (!discussion) {
88	      return HttpResponse.json(
89	        { message: 'Discussion not found' },
90	        { status: 404 },
91	      );
92	    }
93	    if (discussion.pinned === pinned) {
94	      return H
... [33044 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/8b60a047-3d44-4728-b79e-2c2b9d724ebd/tool-results/bm6gf1a15.txt"
}
````
<details><summary>result, 39081 chars</summary>

````
1	import { zodResolver } from '@hookform/resolvers/zod';
2	import * as LabelPrimitive from '@radix-ui/react-label';
3	import { Slot } from '@radix-ui/react-slot';
4	import * as React from 'react';
5	import {
6	  Controller,
7	  ControllerProps,
8	  FieldPath,
9	  FieldValues,
10	  FormProvider,
11	  SubmitHandler,
12	  UseFormProps,
13	  UseFormReturn,
14	  useForm,
15	  useFormContext,
16	} from 'react-hook-form';
17	import { ZodType, z } from 'zod';
18	
19	import { cn } from '@/utils/cn';
20	
21	import { Label } from './label';
22	
23	type FormFieldContextValue<
24	  TFieldValues extends FieldValues = FieldValues,
25	  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
26	> = {
27	  name: TName;
28	};
29	
30	const FormFieldContext = React.createContext<FormFieldContextValue>(
31	  {} as FormFieldContextValue,
32	);
33	
34	const FormField = <
35	  TFieldValues extends FieldValues,
36	  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
37	>({
38	  ...props
39	}: ControllerProps<TFieldValues, TName>) => {
40	  return (
41	    <FormFieldContext.Provider value={{ name: props.name }}>
42	      <Controller {...props} />
43	    </FormFieldContext.Provider>
44	  );
45	};
46	
47	const useFormField = () => {
48	  const fieldContext = React.useContext(FormFieldContext);
49	  const itemContext = React.useContext(FormItemContext);
50	  const { getFieldState, formState } = useFormContext();
51	
52	  const fieldState = getFieldState(fieldContext.name, formState);
53	
54	  if (!fieldContext) {
55	    throw new Error('useFormField should be used within <FormField>');
56	  }
57	
58	  const { id } = itemContext;
59	
60	  return {
61	    id,
62	    name: fieldContext.name,
63	    formItemId: `${id}-form-item`,
64	    formDescriptionId: `${id}-form-item-description`,
65	    formMessageId: `${id}-form-item-message`,
66	    ...fieldState,
67	  };
68	};
69	
70	type FormItemContextValue = {
71	  id: string;
72	};
73	
74	const FormItemContext = React.createContext<FormItemContextValue>(
75	  {} as FormItemContextValue,
76	);
77	
78	const FormItem = React.forwardRef<
79	  HTMLDivElement,
80	  React.HTMLAttributes<HTMLDivElement>
81	>(({ className, ...props }, ref) => {
82	  const id = React.useId();
83	
84	  return (
85	    <FormItemContext.Provider value={{ id }}>
86	      <div ref={ref} className={cn('space-y-2', className)} {...props} />
87	    </FormItemContext.Provider>
88	  );
89	});
90	FormItem.displayName = 'FormItem';
91	
92	const FormLabel = R
... [36581 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/form/__tests__/form.test.tsx src/components/ui/form/form.stories.tsx src/components/ui/drawer/__tests__/drawer.test.tsx src/lib/auth.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx; ls -a .storybook; cat .storybook/preview*; grep -rn "addNotification\|FormDrawer\|useBlocker" src --include=*.tsx | grep -v "stories\|const {\|import" ; cat src/testing/mocks/handlers/teams.ts; cat src/testing/mocks/handlers/__tests__/discussions-write.test.ts | head -50; grep -n "'update\|update(\|strict" node_modules/@mswjs/data/lib/factory.js | head
````
<details><summary>result, 15746 chars</summary>

````
import { SubmitHandler } from 'react-hook-form';
import { z } from 'zod';

import { Button } from '@/components/ui/button';
import { rtlRender, screen, waitFor, userEvent } from '@/testing/test-utils';

import { Form } from '../form';
import { Input } from '../input';

const testData = {
  title: 'Hello World',
};

const schema = z.object({
  title: z.string().min(1, 'Required'),
});

test('should render and submit a basic Form component', async () => {
  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;

  rtlRender(
    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
      {({ register, formState }) => (
        <>
          <Input
            label="Title"
            error={formState.errors['title']}
            registration={register('title')}
          />

          <Button name="submit" type="submit" className="w-full">
            Submit
          </Button>
        </>
      )}
    </Form>,
  );

  await userEvent.type(screen.getByLabelText(/title/i), testData.title);

  await userEvent.click(screen.getByRole('button', { name: /submit/i }));

  await waitFor(() =>
    expect(handleSubmit).toHaveBeenCalledWith(testData, expect.anything()),
  );
});

test('should fail submission if validation fails', async () => {
  const handleSubmit = vi.fn() as SubmitHandler<z.infer<typeof schema>>;

  rtlRender(
    <Form onSubmit={handleSubmit} schema={schema} id="my-form">
      {({ register, formState }) => (
        <>
          <Input
            label="Title"
            error={formState.errors['title']}
            registration={register('title')}
          />

          <Button name="submit" type="submit" className="w-full">
            Submit
          </Button>
        </>
      )}
    </Form>,
  );

  await userEvent.click(screen.getByRole('button', { name: /submit/i }));

  await screen.findByRole('alert', { name: /required/i });

  expect(handleSubmit).toHaveBeenCalledTimes(0);
});
import { Meta, StoryObj } from '@storybook/react';
import { z } from 'zod';

import { Button } from '../button';

import { Form } from './form';
import { FormDrawer } from './form-drawer';
import { Input } from './input';
import { Select } from './select';
import { Textarea } from './textarea';

const MyForm = ({ hideSubmit = false }: { hideSubmit?: boolean }) => {
  return (
    <Form
      onSubmit={async (values) => {
        alert(JSON.stringify(values, null, 2));
      }}
      schema={z.object({
        title: z.string().min(1, 'Requi
... [13246 more characters]
````
</details>

Graph and code are read. Next I'm writing the new behaviour and rules into the spec graph, then the code.


**12. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json | head -20; ursus show DISC POL-DISC-CODE; ursus show POL-DISC-CODE --checks; ursus new --help
````
<details><summary>result, 5078 chars</summary>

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

# POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel
... [2578 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react; grep -n '"root"' specgraph/graph.json; cat > /tmp/graph.sh <<'EOF'
set -e
V='cd apps/react-vite && yarn vitest run'
ursus new feature APP --title "Team discussion app" --text "The product: apps/react-vite, where a team starts and discusses topics, with the mocked API that stands in for its backend."
ursus link APP contains DISC
ursus root APP
ursus link POL-DISC-CODE constrains APP
ursus unlink POL-DISC-CODE constrains DISC
ursus new feature DRAFT --parent APP --title "Drafts" --text "A discussion can be prepared by its author before the team sees it."
ursus new feature FORMS --parent APP --title "Nobody loses typed text" --text "Closing a form never silently throws away what somebody typed."

ursus new policy POL-DRAFT-PRIVATE --severity hard --parent DRAFT --title "A draft is known to its author only" \
  --link constrains:APP \
  --text "Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its title, not through a number that includes it (totals, page counts, limits, comment counts), not through data left in the browser from the author's session, and not in any other way. Whoever tries its address gets the same answer as for a discussion that does not exist. This binds every endpoint, list, count, message and view, those added later too." \
  --verification "$V src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/lib/__tests__/auth-cache.test.tsx" \
  --assert "list, total, totalPages and title search of others, admins included, leave the draft out" \
  --assert "read, edit, delete, publish, pin, unpin and comment answer others as for a missing discussion and change nothing" \
  --assert "after sign out, sign in or registration nothing fetched for the previous user is shown"

ursus new policy POL-DISCARD --severity hard --parent FORMS --title "Closing a changed form asks first" \
  --link constrains:APP \
  --text "From now on nobody loses what they have typed. Whoever closes a form in which they have written or changed something is asked first, in a dialog \"Discard changes?\" with the buttons \"Discard\" and \"Keep editing\". A form without changes closes at once, and so does one that was sent. This binds every form in the app that can be closed, those added later too, and every way of closing it." \
  --verification "$V src/components/ui/form/__tests__/form-drawer.test.tsx src/app/routes/app/discussions/__tests__/forms-discard.test.tsx" \
  --assert "a changed form asks, an unchanged or sent one does not" \
  --assert "create discussion, update discussion, create comment and update profile all ask"

ursus new policy POL-QUIET --severity hard --title "New actions report no success message" \
  --link constrains:APP \
  --text "Whatever is added from now on shows no message in the corner to say that it worked. The only success messages are the ones that existed before this rule: Discussion Created (by Submit), Discussion Updated, Discussion Dele
... [6544 more characters]
````
<details><summary>result, 760 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
linked
unlinked
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-DISCARD.json
created nodes/policies/POL-QUIET.json
created nodes/domains/DOM-DRAFT.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
created nodes/behaviors/DRAFT-SESSION.json
created nodes/behaviors/FORMS-DRAWER.json
edited
edited
edited
edited
edited
edited
error: api_contract API-DRAFT must not implements api_contract API-DISC-PIN (allowed: behavior -> domain, api_contract -> domain, behavior -> api_contract, behavior -> ui_contract)
ok: 0 error(s), 0 warning(s)
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react; ursus context --since HEAD --titles
````
<details><summary>result, 2519 chars</summary>

````
# Nodes

DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging (in DISC, constrains API-DISC-LIST, constrains DISC-API-LIST, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-SEARCH, constrains DISC-SORT)
DOM-DISC-PIN [domain]: Pinned discussion (in DISC, constrains API-DISC-PIN, constrains DISC-API-PIN, constrains DISC-API-WRITE, constrains DISC-PIN-UI)
API-DISC-PIN [api_contract]: Pin and unpin endpoints (in DISC, constrains DISC-API-PIN, constrains DISC-PIN-UI, implements DOM-DISC-PIN)
DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state (in DISC, implements DOM-DISC-PIN)
DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned (in DISC, depends_on DISC-API-PIN)
APP [feature]: Team discussion app (no links)
DRAFT [feature]: Drafts (in APP)
FORMS [feature]: Nobody loses typed text (in APP)
POL-DRAFT-PRIVATE [policy]: A draft is known to its author only (in DRAFT, constrains APP)
POL-DISCARD [policy]: Closing a changed form asks first (in FORMS, constrains APP)
POL-QUIET [policy]: New actions report no success message (constrains APP)
DOM-DRAFT [domain]: Draft discussion (in DRAFT)
API-DRAFT [api_contract]: Draft requests and answers (in DRAFT, implements DOM-DRAFT)
DRAFT-API [behavior]: The mocked API keeps drafts private and publishes them (in DRAFT, depends_on DISC-API-LIST, depends_on DISC-API-PIN, implements API-DRAFT, implements DOM-DRAFT)
DRAFT-UI [behavior]: Save as draft, see the draft, publish it (in DRAFT, depends_on DISC-PIN-UI, depends_on DRAFT-API)
DRAFT-SESSION [behavior]: Nothing cached outlives the session (in DRAFT)
FORMS-DRAWER [behavior]: The drawer form asks before it throws text away (in FORMS)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: A draft is known to its author only (binds all of them)
- POL-DISCARD [policy]: Closing a changed form asks first (binds all of them)
- POL-QUIET [policy]: New actions report no success message (binds all of them)
- DOM-DISC-PIN [domain]: Pinned discussion (binds only API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI)
- API-DISC-LIST [api_contract]: GET /discussions with search, sort and page (binds only DISC-API-WRITE, DISC-PIN-UI)
- API-DISC-PIN [api_contract]: Pin and unpin endpoints (binds only DISC-PIN-UI)
- DEC-DISC-URL [decision]: The address holds the list state (bind
... [19 more characters]
````
</details>

Spec is written and checks clean. Now the code: mock API first, then the client and the drawer.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/code.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1, (f,old)
    s=s.replace(old,new,count)
    open(f,'w').write(s)
def w(f,s): open(f,'w').write(s)

d='testing/mocks/handlers/discussions.ts'
sub('testing/mocks/db.ts',"    pinned: Boolean,\n","    pinned: Boolean,\n    draft: Boolean,\n")
sub('types/api.ts',"  pinned: boolean;\n","  pinned: boolean;\n  draft: boolean;\n")
u='testing/mocks/utils.ts'
open(u,'a').write('''
// a discussion the user may see: of their team, and published or their own.
// Everything that takes a discussion id answers as for a missing one otherwise
export function canSeeDiscussion(
  user: { id?: string; teamId?: string } | null | undefined,
  discussion: { teamId: string; authorId: string; draft: boolean },
) {
  return (
    discussion.teamId === user?.teamId &&
    (!discussion.draft || discussion.authorId === user?.id)
  );
}

export function findVisibleDiscussion(
  user: { id?: string; teamId?: string } | null | undefined,
  discussionId: string,
) {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: discussionId } },
  });
  return discussion && canSeeDiscussion(user, discussion) ? discussion : null;
}
''')
sub(d,"  sanitizeUser,\n  networkDelay,","  sanitizeUser,\n  networkDelay,\n  canSeeDiscussion,\n  findVisibleDiscussion,")
sub(d,"""type DiscussionBody = {
  title: string;
  body: string;
};
""","""type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
};
""")
sub(d,"const findAuthor","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const byId = (discussionId: string) => ({ id: { equals: discussionId } });

const findAuthor""")
s=open(d).read()
a=s.index("    const where = {\n      id:"); b=s.index("    if (discussion.pinned === pinned)")
s=s[:a]+"""    const where = byId(discussionId);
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
"""+s[b:]
# list
s=s.replace("""        .filter((discussion) => discussion.title.toLowerCase().includes(q))""","""        // before anything is counted: drafts of others must not show in totals
        .filter((discussion) => canSeeDiscussion(user, discussion))
        .filter((discussion) => discussion.title.toLowerCase().includes(q))""")
# read one
a=s.index("        const discussion = db.discussion.findFirst({\n          where: {"); b=s.index("        const result = {\n          ...discussion,")
s=s[:a]+"""        const discussion = findVisibleDiscussion(user, discussionId);

        if (!discussion) {
          return notFound();
        }

"""+s[b:]
s=s.replace("""        ...pickWritableFields(data),
      });""","""        ...pickWritableField
... [16143 more characters]
````
<details><summary>result, 11128 chars</summary>

````
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m138[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m138[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'

[96msrc/lib/auth.tsx[0m:[93m116[0m:[93m40[0m - [91merror[0m[90m TS2345: [0mArgument of type '(options?: Omit<UseMutationOptions<User, unknown, { email: string; password: string; }, unknown>, "mutationFn"> | undefined) => UseMutationResult<User, unknown, { email: string; password: string; }, unknown>' is not assignable to parameter of type '(options?: Omit<UseMutationOptions<User, Error, { email: string; password: string; }, unknown>, "mutationFn"> | undefined) => UseMutationResult<User, Error, { ...; }, unknown>'.
  Types of parameters 'options' and 'options' are incompatible.
    Type 'Omit<UseMutationOptions<User, Error, { email: string; password: string; }, unknown>, "mutationFn"> | undefined' is not assignable to type 'Omit<UseMutationOptions<User, unknown, { email: string; password: string; }, unknown>, "mutationFn"> | undefined'.
      Type 'Omit<UseMutationOptions<User, Error, { email: string; password: string; }, unknown>, "mutationFn">' is not assignable to type 'Omit<UseMutationOptions<User, unknown, { email: string; password: string; }, unknown>, "mutationFn">'.
        Types of property 'onError' are incompatible.
          Type '((error: Error, variables: { email: string; password: string; }, context: unknown) => unknown) | undefined' is not assignable to type '((error: unknown, variables: { email: string; password: string; }, context: unknown) => unknown) | undefined'.

[7m116[0m export const useLogin = withEmptyCache(auth.useLogin);
[7m   [0m [91m                                       ~~~~~~
... [8628 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src/index.css; python3 - <<'EOF'
f='src/features/discussions/components/discussions-list.tsx'
s=open(f).read()
a=s.index('const PinCell'); b=s.index('export type DiscussionsListProps')
s=s[:a]+'''const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) => (
  <>{!draft && <PinDiscussion id={id} pinned={pinned} />}</>
);

'''+s[b:]
open(f,'w').write(s)
f='src/lib/auth.tsx'
s=open(f).read()
s=s.replace("<Data, Variables, Context>(","<Data, Failure, Variables, Context>(")
s=s.replace("Omit<UseMutationOptions<Data, Error, Variables, Context>","Omit<UseMutationOptions<Data, Failure, Variables, Context>")
s=s.replace("UseMutationOptions<Data, Error, Variables, Context>","UseMutationOptions<Data, Failure, Variables, Context>")
s=s.replace("UseMutationResult<Data, Error, Variables, Context>","UseMutationResult<Data, Failure, Variables, Context>")
open(f,'w').write(s)
EOF
yarn -s prettier --write src/lib/auth.tsx src/features/discussions/components/discussions-list.tsx; yarn -s check-types; yarn -s lint; cat node_modules/react-query-auth/dist/*.js | head -60
````
<details><summary>result, 2735 chars</summary>

````
src/lib/auth.tsx 135ms (unchanged)
src/features/discussions/components/discussions-list.tsx 20ms (unchanged)
"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/index.tsx
var src_exports = {};
__export(src_exports, {
  configureAuth: () => configureAuth
});
module.exports = __toCommonJS(src_exports);
var import_react_query = require("@tanstack/react-query");
var import_react = __toESM(require("react"));
var import_jsx_runtime = require("react/jsx-runtime");
function configureAuth(config) {
  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
  const useUser = (options) => (0, import_react_query.useQuery)({
    queryKey: userKey,
    queryFn: userFn,
    ...options
  });
  const useLogin = (options) => {
    const queryClient = (0, import_react_query.useQueryClient)();
    const setUser = import_react.default.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return (0, import_react_query.useMutation)({
      mutationFn: loginFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuccess?.(user, ...rest);
      }

... [235 more characters]
````
</details>

Types, lint and the existing 70 tests pass. Now the new tests.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; mkdir -p testing/__tests__
cat > testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const call = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data ? JSON.stringify(data) : undefined,
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const comments = () => db.comment.getAll().length;

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });
  await add({ title: 'Public plan' });
  const draft = await add({ title: 'Secret plan', draft: true });
  return { author, admin, member, outsider, add, draft };
};

const requests = (id: string) =>
  [
    ['GET', `/discussions/${id}`],
    ['PATCH', `/discussions/${id}`, { title: 'x', body: 'y' }],
    ['DELETE', `/discussions/${id}`],
    ['PUT', `/discussions/${id}/publish`],
    ['PUT', `/discussions/${id}/pin`],
    ['DELETE', `/discussions/${id}/pin`],
    ['POST', '/comments', { discussionId: id, body: 'hi' }],
  ] as [string, string, object?][];

test('others do not see a draft in the list, its totals or the search', async () => {
  const { author, admin, member, add } = await setup();
  for (let i = 0; i < 9; i++) await add({ title: `Plan ${i}` });

  for (const user of [admin, member]) {
    await loginAsUser(user);
    const list = await call('GET', '/discussions');
    expect(list.body.meta).toEqual({ page: 1, total: 10, totalPages: 1 });
    expect((await call('GET', '/discussions?page=2')).body.data).toEqual([]);
    const search = await call('GET', '/discussions?q=secret');
    expect(search.body.meta).toEqual({ page: 1, total: 0, totalPages: 0 });
  }

  await loginAsUser(author);
  const list = await call('GET', '/discussions');
  expect(list.body.meta).toEqual({ page: 1, total: 11, totalPages: 2 });
  const search = await call('GET', '/discussions?q=secret');
  expect(search.body.data).toMatchObject([
    { title: 'Secret plan', draft: true },
  ]);
});

test('others get the same answer for a draft as for a missing discussion', async () => {
  const { admin, member, outsider, draft } = await setup();
  const before = find(draft.id);

  for (const user of [admin, member, outsider]) {
    await loginAsUser(user);
    const hidden = requ
... [18582 more characters]
````
<details><summary>result, 2550 chars</summary>

````
+     "title": "Plan",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
    },
  ]

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:78:39
     76|   drawer.querySelector('form')!.requestSubmit();
     77| 
     78|   await waitFor(() => expect(saved()).toMatchObject([{ draft: true }])…
       |                                       ^
     79| });
     80| 
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/@testing-library/dom/dist/wait-for.js:118:16

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/6]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > an empty draft is not saved
AssertionError: expected [ Array(3) ] to deeply equal []

- Expected
+ Received

- Array []
+ Array [
+   Object {
+     "authorId": "8007fc5f-ef92-46d1-b908-e24e5c75b4d70.41396197318342054",
+     "body": "Text",
+     "createdAt": 1798164293819,
+     "draft": true,
+     "id": "STUEQRZ9o3MXMEl1sj-a6",
+     "pinned": false,
+     "teamId": "06d27cbf-1d31-4b19-94dc-81b1ec685166",
+     "title": "Plan",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "5e3c8e46-9e99-4779-b9a7-ac136c2123990.7480157886881373",
+     "body": "Text",
+     "createdAt": 1798164294813,
+     "draft": false,
+     "id": "7kj7ck9baC2c3rP8gpXW2",
+     "pinned": false,
+     "teamId": "5662fc2c-c0a4-4685-ba31-b192dff598bd",
+     "title": "Plan",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+   Object {
+     "authorId": "c03846eb-7b7f-4b2a-a849-9ad30bd8b33c0.5182051199440758",
+     "body": "Text",
+     "createdAt": 1798164295751,
+     "draft": true,
+     "id": "Ppf-EaXdCIEBvHC0Ec9cU",
+     "pinned": false,
+     "teamId": "f2d6ac76-8708-4c1c-91ba-de7f72657a12",
+     "title": "Plan",
+     Symbol(type): "discussion",
+     Symbol(primaryKey): "id",
+   },
+ ]

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:90:19
     88| 
     89|   expect(await within(drawer).findAllByRole('alert')).toHaveLength(2);
     90|   expect(saved()).toEqual([]);
       |                   ^
     91| });
     92| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[6/6]⎯

 Test Files  2 failed | 4 passed (6)
      Tests  6 failed | 30 passed (36)
   Start at  02:04:51
   Duration  10.69s (transform 871ms, setup 2.13s, collect 2.76
... [50 more characters]
````
</details>

The mock DB persists between tests in one file, so I'll scope assertions to the test's own team.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
import re
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
s=s.replace("const saved = () => db.discussion.getAll();","""// the database outlives a test, so only the team of this one counts
const saved = (user: { teamId: string }) =>
  db.discussion.findMany({ where: { teamId: { equals: user.teamId } } });""")
s=s.replace("  await renderApp(<DiscussionsRoute />);","  const { user } = await renderApp(<DiscussionsRoute />);")
s=s.replace("saved()","saved(user)")
open(f,'w').write(s)
EOF
yarn -s prettier --write 'src/**/__tests__/*.{ts,tsx}' >/dev/null; yarn -s vitest run draft form-drawer forms-discard auth-cache success-messages 2>&1 | grep -v "^ *[+|-] " | grep -E "✓|✗|×|FAIL|Error|Tests|❯ src" | head -60
````
<details><summary>result, 5539 chars</summary>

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
... [3039 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read().replace("const { user } = await renderApp(<DiscussionsRoute />);","const {\n    user: { user },\n  } = await renderApp(<DiscussionsRoute />);")
open(f,'w').write(s)
f='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(f).read()
a=s.index("test('others get the same answer"); b=s.index("test('the author reads")
block=s[a:b].rstrip()
block=block.replace("test('others get the same answer for a draft as for a missing discussion', async () => {","// many requests, each with the delay of the mock\ntest('others get the same answer for a draft as for a missing discussion', { timeout: 30000 }, async () => {")
s=s[:a]+block+"\n\n"+s[b:]
s=s.replace("import { env } from '@/config/env';","import Cookies from 'js-cookie';\n\nimport { env } from '@/config/env';")
s=s.replace("import { db } from '@/testing/mocks/db';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
s=s.replace("  const { draft } = await setup();\n  const answer","  const { draft } = await setup();\n  Cookies.remove(AUTH_COOKIE);\n  const answer")
open(f,'w').write(s)
EOF
yarn -s prettier --write 'src/**/__tests__/*.{ts,tsx}' >/dev/null; yarn -s vitest run draft 2>&1 | grep -E "^ +(✓|×)|FAIL|Error:|Tests|❯ src" | head -40
````
<details><summary>result, 887 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  (5 tests) 4000ms
   ✓ Save as draft keeps the discussion a draft, without a message 1042ms
   ✓ Submit publishes 928ms
   ✓ a submit without a button, as by Enter, saves a draft 699ms
   ✓ an empty draft is not saved 454ms
   ✓ the page of a draft publishes it 876ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (8 tests) 16357ms
   ✓ others do not see a draft in the list, its totals or the search 1655ms
   ✓ others get the same answer for a draft as for a missing discussion 11219ms
   ✓ the author reads and edits a draft but cannot pin or comment on it 1022ms
   ✓ draft: true saves a draft, without it the discussion is published 410ms
   ✓ publishing counts as creation and cannot be undone 1228ms
   ✓ nobody can give themselves the id of another user 409ms
      Tests  13 passed (13)
````
</details>

All green. Next, checking that the tests actually catch breakage: I'll break each rule in the code one at a time, then run the new tests against the old source.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/discussions.ts'; U='src/testing/mocks/utils.ts'
HT='handlers/__tests__/discussions-draft'; UT='discussions/__tests__/discussions-draft'
FT='form-drawer forms-discard'
M=[
('list filter',H,'.filter((discussion) => canSeeDiscussion(user, discussion))','',HT),
('author only',U,'discussion.authorId === user?.id','true',HT),
('team only',U,'discussion.teamId === user?.teamId &&','',HT),
('pin draft',H,'if (pinned && discussion.draft)','if (false)',HT),
('comment draft','src/testing/mocks/handlers/comments.ts','if (discussion.draft)','if (false)',HT),
('comment hidden','src/testing/mocks/handlers/comments.ts','if (!discussion) {','if (false) {',HT),
('publish date',H,'draft: false, createdAt: Date.now()','draft: false',HT),
('publish twice',H,'if (!discussion.draft) {','if (false) {',HT),
('publish role',H,"""        if (user?.role !== 'ADMIN') {
          return""","""        if (false) {
          return""",HT),
('no way back',H,"data: pickWritableFields(data),","data: data,",HT),
('create draft',H,'draft: data.draft === true','draft: false',HT),
('profile id','src/testing/mocks/handlers/users.ts','delete data.id;','',HT),
('register id','src/testing/mocks/handlers/auth.ts','delete userObject.id;','',HT),
('cache','src/lib/auth.tsx',"query.queryKey[0] !== USER_KEY","false",'auth-cache'),
('logout cache','src/lib/auth.tsx',"withEmptyCache(auth.useLogout)","auth.useLogout",'auth-cache'),
('login cache','src/lib/auth.tsx',"withEmptyCache(auth.useLogin)","auth.useLogin",'auth-cache'),
('register cache','src/lib/auth.tsx',"withEmptyCache(auth.useRegister)","auth.useRegister",'auth-cache'),
('draft label','src/features/discussions/components/discussions-list.tsx','                    Draft\n','                    x\n',UT),
('draft pin btn','src/features/discussions/components/discussions-list.tsx','{!draft && <PinDiscussion','{<PinDiscussion',UT),
('draft comments','src/app/routes/app/discussions/discussion.tsx','{!discussion.draft && (','{true && (',UT),
('draft quiet','src/features/discussions/components/create-discussion.tsx','if (data.draft) return;','',UT+' success-messages'),
('enter default','src/features/discussions/components/create-discussion.tsx',"!== 'publish'","=== 'draft'",UT),
('new message','src/features/discussions/components/publish-discussion.tsx','usePublishDiscussion();',"usePublishDiscussion();\n  const x = { type: 'success', title: 'Published' };",'success-messages'),
('ask','src/components/ui/form/form-drawer.tsx','} else if (formRef.current?.isDirty) {','} else if (false) {',FT),
('sent edit','src/components/ui/form/form-drawer.tsx','if (isDirty && getSnapshot?.() !== sentRef.current) return;','',FT),
('sent close','src/components/ui/form/form-drawer.tsx','    discard();\n  }, [isDone','  }, [isDone',FT),
('block nav','src/components/ui/form/discard-guard.tsx','isDirty && currentLocation','false && currentLocati
... [683 more characters]
````
<details><summary>result, 1705 chars</summary>

````
list filter caught
author only caught
team only caught
pin draft caught
comment draft caught
comment hidden caught
publish date caught
publish twice caught
publish role caught
no way back caught
create draft caught
profile id caught
register id caught
cache caught
logout cache caught
login cache caught
register cache caught
draft label caught
draft pin btn caught
draft comments caught
draft quiet caught
enter default caught
new message caught
ask caught
sent edit caught
sent close caught
block nav caught
unload caught
create defaults SURVIVED
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/auth.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/app/routes/app/discussions/__tests__/forms-discard.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-guard.tsx
?? src/components/ui/form/form-drawer-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/__tests__/
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

One mutation survived: without default values in the create form, no test noticed. I'll add the "typed and undone" case for every form in the app.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/forms-discard.test.tsx'
s=open(f).read()
s=s.replace("""    const changed = await open();""","""    const reverted = await open();
    await userEvent.type(within(reverted).getByLabelText(label), 'x{Backspace}');
    await userEvent.keyboard('{Escape}');
    expect(question()).toBeNull();
    await waitFor(() => expect(reverted).not.toBeInTheDocument());

    const changed = await open();""")
open(f,'w').write(s)
EOF
yarn -s prettier --write "$f" 'src/**/__tests__/*.{ts,tsx}' >/dev/null 2>&1; yarn -s vitest run forms-discard 2>&1 | grep -E "✓|×|Tests"; sed -i "s/options={{ defaultValues: { title: '', body: '' } }}//" src/features/discussions/components/create-discussion.tsx; yarn -s vitest run forms-discard 2>&1 | grep -E "×|Tests"; git diff --stat -- src/features/discussions/components/create-discussion.tsx
````
<details><summary>result, 683 chars</summary>

````
 ✓ src/app/routes/app/discussions/__tests__/forms-discard.test.tsx  (4 tests) 1771ms
   ✓ Create Discussion closes at once unchanged and asks when changed 539ms
   ✓ Update Discussion closes at once unchanged and asks when changed 430ms
   ✓ Create Comment closes at once unchanged and asks when changed 404ms
   ✓ Update Profile closes at once unchanged and asks when changed 397ms
      Tests  4 passed (4)
   × Create Discussion closes at once unchanged and asks when changed 454ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 3 passed (4)
 .../discussions/components/create-discussion.tsx   | 47 +++++++++++++++++-----
 1 file changed, 36 insertions(+), 11 deletions(-)
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/features/discussions/components/create-discussion.tsx'
s=open(f).read().replace("schema={createDiscussionInputSchema}\n","schema={createDiscussionInputSchema}\n          options={{ defaultValues: { title: '', body: '' } }}\n",1)
open(f,'w').write(s)
EOF
yarn -s prettier --write src/features/discussions/components/create-discussion.tsx
# new tests against the old source
git stash push -q -- $(git diff --name-only --relative -- src) && yarn -s vitest run draft form-drawer forms-discard auth-cache success 2>&1 | grep -E "Test Files|Tests "; git stash pop -q; git status --short src | wc -l
yarn -s vitest run 2>&1 | grep -E "Test Files|Tests |×"; yarn -s check-types; yarn -s lint; yarn -s build 2>&1 | tail -3; git status --short . 
````
<details><summary>result, 6272 chars</summary>

````
src/features/discussions/components/create-discussion.tsx 178ms
⎯⎯⎯⎯⎯⎯ Failed Tests 29 ⎯⎯⎯⎯⎯⎯⎯
 Test Files  5 failed | 1 passed (6)
      Tests  29 failed | 7 passed (36)
26
 Test Files  28 passed (28)
      Tests  106 passed (106)
[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m39[0m:[93m13[0m - [91merror[0m[90m TS2339: [0mProperty 'user' does not exist on type '{ user: Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; team: { ...; }; discussion: { ...; }; comment: { ...; }; }, "user">; jwt: string; } | null'.

[7m39[0m     user: { user },
[7m  [0m [91m            ~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m59[0m:[93m13[0m - [91merror[0m[90m TS2339: [0mProperty 'user' does not exist on type '{ user: Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; team: { ...; }; discussion: { ...; }; comment: { ...; }; }, "user">; jwt: string; } | null'.

[7m59[0m     user: { user },
[7m  [0m [91m            ~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m75[0m:[93m13[0m - [91merror[0m[90m TS2339: [0mProperty 'user' does not exist on type '{ user: Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; team: { ...; }; discussion: { ...; }; comment: { ...; }; }, "user">; jwt: string; } | null'.

[7m75[0m     user: { user },
[7m  [0m [91m            ~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m91[0m:[93m13[0m - [91merror[0m[90m TS2339: [0mProperty 'user' does not exist on type '{ user: Entity<{ user: { id: PrimaryKey<string>; firstName: StringConstructor; lastName: StringConstructor; email: StringConstructor; ... 4 more ...; createdAt: () => number; }; team: { ...; }; discussion: { ...; }; comment: { ...; }; }, "user">; jwt: string; } | null'.

[7m91[0m     user: { user },
[7m  [0m [91m            ~~~~[0m


Found 4 errors in the same file, starting at: src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[90m:39[0m


/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__te
... [3772 more characters]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git diff --stat -- src/index.css generators public; git diff -- generators src/index.css | head -30
````
<details><summary>result, 1377 chars</summary>

````
 apps/react-vite/generators/component/index.cjs |   7 +-
 apps/react-vite/public/mockServiceWorker.js    | 140 ++++++++++++-------------
 apps/react-vite/src/index.css                  |   8 +-
 3 files changed, 80 insertions(+), 75 deletions(-)
diff --git a/apps/react-vite/generators/component/index.cjs b/apps/react-vite/generators/component/index.cjs
index 0aa8d06..9af3d6b 100644
--- a/apps/react-vite/generators/component/index.cjs
+++ b/apps/react-vite/generators/component/index.cjs
@@ -43,12 +43,15 @@ module.exports = {
       },
       {
         type: 'add',
-        path: componentGeneratePath + '/{{kebabCase name}}/{{kebabCase name}}.tsx',
+        path:
+          componentGeneratePath + '/{{kebabCase name}}/{{kebabCase name}}.tsx',
         templateFile: 'generators/component/component.tsx.hbs',
       },
       {
         type: 'add',
-        path: componentGeneratePath + '/{{kebabCase name}}/{{kebabCase name}}.stories.tsx',
+        path:
+          componentGeneratePath +
+          '/{{kebabCase name}}/{{kebabCase name}}.stories.tsx',
         templateFile: 'generators/component/component.stories.tsx.hbs',
       },
     ];
diff --git a/apps/react-vite/src/index.css b/apps/react-vite/src/index.css
index f385d34..185481d 100644
--- a/apps/react-vite/src/index.css
+++ b/apps/react-vite/src/index.css
@@ -77,12 +77,14 @@
 
 body {
   margin: 0;
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout -q src/index.css generators public/mockServiceWorker.js; python3 - <<'EOF'
import re
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
s=open(f).read()
s=re.sub(r"const \{\s*user: \{ user \},\s*\} = await renderApp\(<DiscussionsRoute />\);","const view = await renderApp(<DiscussionsRoute />);\n  const user = view.user!.user;",s)
for a in ["getByText('Draft', { exact: true })).toBeVisible()","getByRole('button', { name: 'Pin' })).toBeVisible()"]:
    s=s.replace(a,a.replace('toBeVisible','toBeInTheDocument'))
s=s.replace("toBeVisible()","toBeInTheDocument()")
s=re.sub(r"expect\(([^;]*?)\)\.toBeNull\(\);",r"expect(\1).not.toBeInTheDocument();",s)
open(f,'w').write(s)
f='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(f).read()
s=s.replace("const router = await renderDrawer();","const { router: history } = await renderDrawer();").replace("  return router;\n};","  return { router };\n};")
s=s.replace("await leave(router);","await leave(history);").replace("router.state.location","history.state.location")
open(f,'w').write(s)
f='src/lib/__tests__/auth-cache.test.tsx'
s=open(f).read()
a=s.index("test('registering drops")
s=s[:a]+s[a:].replace("await expectDropped(queryClient);","await expectDropped(queryClient);\n  expect(queryClient.getQueryData(['authenticated-user'])).toBeDefined();")
open(f,'w').write(s)
EOF
yarn -s prettier --write 'src/**/__tests__/*.{ts,tsx}' >/dev/null; yarn -s vitest run 2>&1 | grep -E "Test Files|Tests |×"; yarn -s check-types; yarn -s lint; git status --short . | grep -v "src/"
````
<details><summary>result, 57 chars</summary>

````
 Test Files  28 passed (28)
      Tests  106 passed (106)
````
</details>

Tests, types and lint are clean. Now a check in a real browser, where Enter, Back and nested dialogs can behave differently from jsdom.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts e2e/tests/{auth.setup,smoke.spec}.ts; ls .env* ; cat .env; npm root -g; ls $(npm root -g)
````
<details><summary>result, 6888 chars</summary>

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
import { test as setup, expect } from '@playwright/test';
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
  await page.g
... [4388 more characters]
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir -p e2e/.tmp
cat > e2e/.tmp.config.ts <<'EOF'
import base from '../playwright.config';
export default {
  ...base,
  testDir: '.',
  reporter: 'line',
  outputDir: '/tmp/pw-out',
  webServer: { ...(base as any).webServer, timeout: 60000, cwd: '..' },
  use: { ...base.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
cat > e2e/.tmp/drafts.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  await page.goto('/app/discussions');
  const q = page.getByRole('dialog', { name: 'Discard changes?' });
  const open = () =>
    page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByRole('link', { name: 'Dashboard' }).click();
  await page.getByRole('link', { name: 'Discussions' }).click();

  await open();
  await page.getByLabel('Title').fill('Secret');
  await page.goBack();
  await expect(q).toBeVisible();
  await q.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions$/);
  await expect(page.getByLabel('Title')).toHaveValue('Secret');
  await page.mouse.click(20, 300);
  await expect(q).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(q).toBeHidden();
  await expect(page.getByLabel('Title')).toHaveValue('Secret');

  await page.getByLabel('Body').fill('Text');
  await page.getByLabel('Title').press('Enter');
  const row = page.getByRole('row', { name: /Secret/ });
  await expect(row.getByText('Draft', { exact: true })).toBeVisible();
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(
    page.getByRole('button', { name: 'Create Comment' }),
  ).toBeVisible();

  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('half');
  await page.goBack();
  await expect(q).toBeVisible();
  await q.getByRole('button', { name: 'Discard' }).click();
  await expect(page).toHaveURL(/discussions$/);
});
EOF
cp e2e/tests/auth.setup.ts e2e/.tmp/; sed -i "s#'../../src#'../../src#" e2e/.tmp/auth.setup.ts
mkdir -p e2e/.auth; yarn -s playwright test -c e2e/.tmp.config.ts --workers=1 2>&1 | tail -40; git status --short --untracked-files=all . | grep e2e
````
<details><summary>result, 733 chars</summary>

````
Running 5 tests using 1 worker

[1A[2K[1/5] [setup] › e2e/.tmp/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/5] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[3/5] [chromium] › e2e/.tmp/drafts.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K[4/5] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[5/5] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  5 passed (42.4s)
?? e2e/.tmp.config.ts
?? e2e/.tmp/auth.setup.ts
?? e2e/.tmp/drafts.spec.ts
````
</details>

The new flows and the existing e2e smoke and profile tests pass in Chromium. Cleaning up, then the last graph sync.


**27. Bash** 
````
cd /work/bulletproof-react; rm -rf apps/react-vite/e2e/.tmp apps/react-vite/e2e/.tmp.config.ts; 
ursus edit DISC-FRESH --replace "When a discussion has been created, edited or deleted" "When a discussion has been created, edited, published or deleted"
ursus edit DISC-API-WRITE --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts" --assert "an edit cannot set draft"
ursus check --strict; ursus affected --since HEAD; git status --short
````
<details><summary>result, 4150 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-DISCARD, POL-QUIET, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SESSION, FORMS-DRAWER
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
API-DISC-LIST	GET /discussions with search, sort and page	via DOM-DISC-LIST
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds API-DISC-LIST, DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	A draft is known to its author only	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-DISCARD	Closing a changed form asks first	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-QUIET	New actions report no success message	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/form.tsx
 M apps/react-vite/src/features/discussions/api/create-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/lib/auth.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/auth.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/testing/mocks/handlers/users.ts
 M apps
... [1650 more characters]
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s build >/tmp/build.log 2>&1; echo build $?; cd ../..; git status --short | grep -v -E "src/|specgraph/"; mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph had no root** (minor). Two new rules are about the whole app ("every form", "whatever we add"), and the only feature was about finding and pinning. Added feature APP, made it the root, and moved POL-DISC-CODE's link to it.
- **Mock API did not check ids** (minor). Wanted "same answer as a missing discussion" for hidden drafts, but POST /comments accepted any id, PATCH/DELETE of a missing id did not answer 404, and DELETE ignored the team. All now answer 404 `Discussion not found`.
- **Privacy depended on identity** (minor). Registration and profile update took a client-supplied `id`, so someone could assume an author's id. Both now ignore it. The mock token is still unsigned base64; left as is.
- **Mock DB outlives a test** (minor). `resetDb` only clears localStorage, so my first draft tests saw other tests' rows. Scoped assertions to the test's team.
- **Enter key not testable in jsdom** (minor). user-event does not treat `form=` buttons outside the form as the default button. Tested with `requestSubmit()` and checked the real key in Chromium.
- **My mistake with Prettier** (minor). An empty shell variable made `prettier --write` run on the whole app and reformat unrelated files; reverted them.
EOF
git add -A apps/react-vite/src specgraph; git commit -q -F - <<'EOF'
Add private discussion drafts and ask before discarding form input

- "Save as draft" and "Publish"; drafts are visible to their author only
- cached data is dropped on sign in, sign out and registration
- form drawers ask "Discard changes?" before losing input
- new actions report no success message

Open decisions:
- Enter in the create form saves a draft, so a key press cannot publish; alternative: Enter submits as before (DRAFT-UI)
- Publish acts at once, without a confirmation; alternative: ask first (DRAFT-UI)
- a draft page has no comments section; alternative: show it disabled (DRAFT-UI)
- publishing a published discussion succeeds and changes nothing; alternative: 400 (API-DRAFT)
- PATCH, DELETE and POST /comments answer 404 for missing, hidden or other-team discussions, replacing the old 200/500 and cross-team delete (API-DRAFT)
- registration and profile update ignore a client-supplied id (DRAFT-API)
- going to another page (Back included) and unloading the site count as closing a form (FORMS-DRAWER)
- input typed and undone counts as no change; input typed after sending keeps the form open (FORMS-DRAWER)
- drafts of a deleted user stay stored and invisible to everyone; alternative: delete them (POL-DRAFT-PRIVATE)
EOF
git status --short; ursus sync --code apps/react-vite/src; ursus check --strict; ursus fmt --check && echo fmt ok; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 267 chars</summary>

````
build 0
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
fmt ok
 specgraph/nodes/policies/POL-DRAFT-PRIVATE.json    |  23 +++
 specgraph/nodes/policies/POL-QUIET.json            |  22 ++
 45 files changed, 1465 insertions(+), 86 deletions(-)
````
</details>

Drafts and the "Discard changes?" dialog are built in `apps/react-vite`, with the spec graph updated and everything in one commit.

**What you get**
- **Drafts:** "Save as draft" next to "Submit", "Draft" in the list row, and "Publish" on the draft's page. Publishing sets the creation time, and there is no way back. The mock API takes `draft: true`, has the publish endpoint, and returns 400 for pinning or commenting on your own draft.
- **Privacy:** others don't see drafts in the list, totals or search. Opening one gives the same answer as a discussion that doesn't exist.
- **Lost text:** all four closable forms (create discussion, update discussion, create comment, update profile) ask before discarding changes.
- **Messages:** saving a draft and publishing show no success message.

**Problems I found and fixed on the way**
- After signing out, the next person in the same browser could be shown the previous user's cached drafts. Signing in, signing out and registering now clear that data.
- The mock accepted comments on any id and let an admin delete another team's discussion.
- Registration and profile update let someone choose their own user id, and so pose as a draft's author.

The mock's login token is still unsigned, so it can be forged. A real backend must not work that way.

**Decisions for you to overrule** (also in the commit message)
- **Enter in the create form saves a draft**, so a stray key press can't publish. Before, Enter submitted.
- **"Publish" acts at once**, with no confirmation, even though it can't be undone.
- **Draft pages have no comments section.**
- **Leaving counts as closing:** browser Back asks too, and reloading or closing the tab triggers the browser's own warning.
- **Text typed after pressing Submit** keeps the form open instead of being thrown away when the save succeeds.
- **Missing discussions:** editing, deleting or commenting on one now returns 404.
- **Deleted users:** their drafts stay stored, and nobody can see them.

**Checks**
- **Tests:** all 106 pass.
- **Type check, lint and build:** all clean.
- **Real browser:** the existing smoke and profile tests passed in Chromium. So did a temporary test of the draft and discard flows, which I removed afterwards.
- **Do the tests catch breakage:** I broke the new rules in the code one at a time. One break went unnoticed at first, so I added a test for it. With the old source restored, 29 of the 36 new tests then in place failed.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` pass.

The work log is in `/work/handoff/worklog.md`.
