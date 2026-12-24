# 3 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status; ls . .claude/skills specgraph /opt/ursus/docs apps/react-vite apps/react-vite/src/{features,app/routes,app/routes/app,testing,testing/mocks,testing/mocks/handlers}; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 18471 chars</summary>

````
aa8e85e feat: answers to discussions and reports of comments
ba8487a feat: activity page, muted discussions and relative times
99cbe51 feat: closed discussions, confirmations, comment counts, former members
5d4608a Add discussion drafts and ask before discarding form input
3c55fe5 Initial commit
On branch main
nothing to commit, working tree clean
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

apps/react-vite/src/app/routes:
app
auth
landing.tsx
not-found.tsx

apps/react-vite/src/app/routes/app:
__tests__
activity.tsx
dashboard.tsx
discussions
profile.tsx
reports.tsx
root.tsx
users.tsx

apps/react-vite/src/features:
activity
auth
comments
discussions
reports
teams
users

apps/react-vite/src/testing:
data-generators.ts
mocks
setup-tests.ts
test-utils.tsx

apps/react-vite/src/testing/mocks:
activity.ts
answers.ts
browser.ts
closed.ts
db.ts
discussion-visibility.ts
handlers
index.ts
mutes.ts
people.ts
present-discussion.ts
reports.ts
server.ts
utils.ts

apps/react-vite/src/testing/mocks/handlers:
__tests__
activity.ts
auth.ts
comments.ts
discussions.ts
index.ts
reports.ts
teams.ts
users.ts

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
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them
... [15971 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 15281 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACT [feature]: Activity
    ACT-API [behavior]: The mocked API records and lists the activity
    ACT-UI [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    DOM-ACT [domain]: Activity entry
    POL-ACT-COMPLETE [policy]: Everything done in a discussion shows in the activity
    POL-TIMES [policy]: How times are shown
  ANSWERS [feature]: Answers
    ANSWER-API [behavior]: The mocked API keeps the answer of a discussion
    ANSWER-UI [behavior]: Mark and unmark the answer at a comment
    API-ANSWER [api_contract]: Mark and unmark the answer
    DOM-ANSWER [domain]: Answer of a discussion
  CLOSE [feature]: Closed discussions
    CLOSE-API [behavior]: The mocked API closes, reopens and freezes discussions
    CLOSE-UI [behavior]: Admins close and reopen on the page; the app offers no change to a closed one
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COUNT [behavior]: Each row shows the number of comments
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
    API-DRAFT [api_contract]: Draft creation, publishing and refusals
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API creates, publishes and protects drafts
    DRAFT-UI [behavior]: Authors save, see and publish drafts
  FORMS [feature]: Forms
    FORM-DISCARD [behavior]: A closing form drawer asks before it discards changes
  MUTE [feature]: Muted d
... [12781 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/routes/app/activity.tsx app/router.tsx testing/mocks/handlers/{activity,comments,discussions,index}.ts testing/mocks/{activity,present-discussion,discussion-visibility,closed,answers,utils,db,people}.ts; ls -R features testing app components lib utils config; cat ../package.json
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (44.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/e0ae272c-7e24-4b50-9c9a-5eba739a2995/tool-results/bgfh7fb84.txt

Preview (first 2KB):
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
import { ContentLayout } from '@/components/layouts';
import { ActivityList } from '@/features/activity/components/activity-list';

const ActivityRoute = () => {
  return (
    <ContentLayout title="Activity">
      <ActivityList />
    </ContentLayout>
  );
};

export default ActivityRoute;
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
...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/e0ae272c-7e24-4b50-9c9a-5eba739a2995/tool-results/bgfh7fb84.txt"
}
````
<details><summary>result, 53400 chars</summary>

````
1	import { ContentLayout } from '@/components/layouts';
2	import { useUser } from '@/lib/auth';
3	import { ROLES } from '@/lib/authorization';
4	
5	const DashboardRoute = () => {
6	  const user = useUser();
7	  return (
8	    <ContentLayout title="Dashboard">
9	      <h1 className="text-xl">
10	        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
11	      </h1>
12	      <h4 className="my-3">
13	        Your role is : <b>{user.data?.role}</b>
14	      </h4>
15	      <p className="font-medium">In this application you can:</p>
16	      {user.data?.role === ROLES.USER && (
17	        <ul className="my-4 list-inside list-disc">
18	          <li>Create comments in discussions</li>
19	          <li>Delete own comments</li>
20	        </ul>
21	      )}
22	      {user.data?.role === ROLES.ADMIN && (
23	        <ul className="my-4 list-inside list-disc">
24	          <li>Create discussions</li>
25	          <li>Edit discussions</li>
26	          <li>Delete discussions</li>
27	          <li>Comment on discussions</li>
28	          <li>Delete all comments</li>
29	        </ul>
30	      )}
31	    </ContentLayout>
32	  );
33	};
34	
35	export default DashboardRoute;
36	import { ContentLayout } from '@/components/layouts';
37	import { ActivityList } from '@/features/activity/components/activity-list';
38	
39	const ActivityRoute = () => {
40	  return (
41	    <ContentLayout title="Activity">
42	      <ActivityList />
43	    </ContentLayout>
44	  );
45	};
46	
47	export default ActivityRoute;
48	import { QueryClient, useQueryClient } from '@tanstack/react-query';
49	import { useMemo } from 'react';
50	import { createBrowserRouter } from 'react-router';
51	import { RouterProvider } from 'react-router/dom';
52	
53	import { paths } from '@/config/paths';
54	import { ProtectedRoute } from '@/lib/auth';
55	
56	import {
57	  default as AppRoot,
58	  ErrorBoundary as AppRootErrorBoundary,
59	} from './routes/app/root';
60	
61	const convert = (queryClient: QueryClient) => (m: any) => {
62	  const { clientLoader, clientAction, default: Component, ...rest } = m;
63	  return {
64	    ...rest,
65	    loader: clientLoader?.(queryClient),
66	    action: clientAction?.(queryClient),
67	    Component,
68	  };
69	};
70	
71	export const createAppRouter = (queryClient: QueryClient) =>
72	  createBrowserRouter([
73	    {
74	      path: paths.home.path,
75	      lazy: () => import('./routes/landing').then(convert(queryClient)),
76	    },
77	    {
78	      path: paths.auth.re
... [50900 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react; ursus context ACT-UI DOM-ANSWER CLOSE-API CLOSE-UI DOM-DRAFT PEOPLE-FORMER POL-TIMES; ursus show APP DRAFT MUTE MUTE-UI; cat specgraph/graph.json | head -60
````
<details><summary>result, 18589 chars</summary>

````
# ACT-UI [behavior]: The Activity page

When anybody signed in picks 'Activity' in the navigation, /app/activity lists what happened, newest first, 20 per page: each entry says who did what in which discussion and when, with the title linking to the discussion.
- An entry reads '<name> <what> <title>', what being: started, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned. The time follows it.
- The page is ?page=N, absent for page 1. A page past the end replaces its address with the last page. Without entries it says 'No Entries Found'.
- Every visit asks the server again and shows nothing loaded before.

Rules: the shared ones
In: ACT
Depends on: ACT-API

# DOM-ANSWER [domain]: Answer of a discussion

A comment is the answer of its discussion or not (isAnswer: boolean, false when written). A discussion has at most one answer: marking another comment replaces it. A discussion is answered while it has one, so deleting that comment leaves it unanswered. Only the person who started the discussion and admins of its team mark and unmark. Marking and unmarking change the discussion, so a closed discussion refuses both. Only the mark and unmark actions set it, never writing a comment.

Rules: the shared ones
In: ANSWERS

# CLOSE-API [behavior]: The mocked API closes, reopens and freezes discussions

When a client closes or reopens a discussion, or tries to change a closed one, the mocked API answers as API-CLOSE and DOM-CLOSED say.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSED

# CLOSE-UI [behavior]: Admins close and reopen on the page; the app offers no change to a closed one

When an admin clicks 'Close discussion' on a discussion's page, it closes without a dialog or success message, the button becomes 'Reopen discussion', and Update Discussion, Create Comment and Delete Comment are gone for everyone until it is reopened; its row in the list holds the word 'Closed'.
- Only admins get the two buttons; a draft has neither. The comments stay readable.
- Decided for the owner: the page of a closed discussion also shows 'Closed', so that members see why they cannot comment.
- When a change is refused because the page was out of date, the app reloads the discussion and stops offering the change; a form that is already open stays open with its input.
- Every comment shows its date and author to every reader, also to one who may not delete it.

Rules: the shared ones
In: CLOSE
Depends on: CLOSE-API

# DOM-DRAFT [doma
... [16089 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{api/create-comment.ts,api/get-comments.ts,components/create-comment.tsx,components/comments.tsx,components/delete-comment.tsx} features/activity/{api/get-activity.ts,components/activity-list.tsx} features/discussions/api/{create-discussion,delete-discussion,publish-discussion,close-discussion,mute-discussion,update-discussion}.ts features/users/api/delete-user.ts; ls features/comments/api; cat features/comments/api/{delete-comment,mark-answer}.ts
````
<details><summary>result, 20915 chars</summary>

````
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

  const { onSuccess, onError, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the lists show the number of comments; by key, as features are apart
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    onError: (...args) => {
      // e.g. closed meanwhile: reload, so that the change is not offered again
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onError?.(...args);
    },
    ...restConfig,
    mutationFn: createComment,
  });
};
import { infiniteQueryOptions, useInfiniteQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Comment, Meta } from '@/types/api';

export const getComments = ({
  discussionId,
  page = 1,
}: {
  discussionId: string;
  page?: number;
}): Promise<{ data: Comment[]; meta: Meta }> => {
  return api.get(`/comments`, {
    params: {
      discussionId,
      page,
    },
  });
};

export const getInfiniteCommentsQueryOptions = (discussionId: string) => {
  return infiniteQueryOptions({
    queryKey: ['comments', discussionId],
    queryFn: ({ pageParam = 1 }) => {
      return getComments({ discussionId, page: pageParam as number });
    },
    getNextPageParam: (lastPage) => {
      if (lastPage?.meta?.page === lastPage?.meta?.totalPages) return undefined;
      const nextPage = lastPage.meta.page 
... [18415 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{index.ts,form.tsx,form-drawer.tsx,discard-guard.tsx,textarea.tsx,form-drawer-context.ts} config/paths.ts utils/format.ts components/ui/date-time/date-time.tsx lib/react-query.ts lib/api-client.ts lib/auth.tsx components/layouts/content-layout.tsx components/ui/link/link.tsx; cat components/layouts/dashboard-layout.tsx
````
<details><summary>result, 27638 chars</summary>

````
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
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

import { FormDrawerContext } from './form-drawer-context';
import { Label } from './label';

type FormFieldContextValue<
  TFieldValues extends FieldValues = FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
> = {
  name: TName;
};

const FormFieldContext = React.createContext<FormFieldContextValue>(
  {} as FormFieldContextValue,
);

const FormField = <
  TFieldValues extends FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
>({
  ...props
}: ControllerProps<TFieldValues, TName>) => {
  return (
    <FormFieldContext.Provider value={{ name: props.name }}>
      <Controller {...props} />
    </FormFieldContext.Provider>
  );
};

const useFormField = () => {
  const fieldContext = React.useContext(FormFieldContext);
  const itemContext = React.useContext(FormItemContext);
  const { getFieldState, formState } = useFormContext();

  const fieldState = getFieldState(fieldContext.name, formState);

  if (!fieldContext) {
    throw new Error('useFormField should be used within <FormField>');
  }

  const { id } = itemContext;

  return {
    id,
    name: fieldContext.name,
    formItemId: `${id}-form-item`,
    formDescriptionId: `${id}-form-item-description`,
    formMessageId: `${id}-form-item-message`,
    ...fieldState,
  };
};

type FormItemContextValue = {
  id: string;
};

const FormItemContext = React.createContext<FormItemContextValue>(
  {} as FormItemContextValue,
);

const FormItem = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const id = React.useId();

  return (
    <FormItemContext.Provider value={{ id }}>
      <div ref={ref} className={cn('space-y-2', className)} {...props} />
    </FormItemContext.Provider>
  );
});
FormItem.displayName = 'FormItem';

const FormLabel = React.forwardRef<
  Reac
... [25138 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/{test-utils.tsx,setup-tests.ts,data-generators.ts} app/routes/app/__tests__/activity.test.tsx testing/mocks/handlers/{users,teams}.ts; grep -rn "dashboard\|Dashboard\|Welcome" --include=*.ts* . ../e2e | grep -v "DashboardLayout"
````
<details><summary>result, 14468 chars</summary>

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
... [11968 more characters]
````
</details>

**9. MarkChapter** 
````
{
 "title": "Spec graph for the home page"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus context ACT-API --checks | head -30; ursus new --help | tail -25; mkdir -p /work/handoff
````
<details><summary>result, 3235 chars</summary>

````
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  for ACT-API, POL-ACT-COMPLETE, API-ACT, DOM-ACT
  - entries of every type, paged and ordered as API-ACT says
  - a former member is named Former member
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts src/lib/__tests__/sign-out.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for POL-NO-SUCCESS-MSG
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/forms-discard.test.tsx
  for POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run discussions-drafts.test.tsx discussion.test.tsx discussions.test.tsx confirm.test.tsx
  for POL-CONFIRM
cd apps/react-vite && yarn vitest run format.test.ts
  for POL-COUNTS
cd apps/react-vite && yarn vitest run former-member
  for POL-FORMER
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts
  for POL-ACT-COMPLETE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity-mute.test.ts
  for POL-MUTED
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts src/components/ui/date-time
  for POL-TIMES
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts src/components/ui/date-time src/app/routes/app/__tests__/times.test.tsx
  for POL-TIMES
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/reports.test.ts
  for POL-REPORT-PRIVATE

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      
... [735 more characters]
````
</details>

Writing the home page into the spec graph first, then the code.


**11. Bash** 
````
cd /work/bulletproof-react
T="cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts"
U="cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home.test.tsx"
R="cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home-reply.test.tsx"
ursus new feature HOME --parent APP --title "Home page" --description "The page behind 'Dashboard' shows what is going on in the team."
ursus new domain DOM-HOME --parent HOME --title "News and numbers of a team" \
 --statement "News are the discussions of the caller's team whose latest comment was written by somebody else than the caller, not more than 7 times 24 hours ago: the five with the newest such comments, newest first (of two with the same time the later written first). Drafts have no news, and a discussion the caller has muted is none. The numbers count the team's published discussions (discussions), those of them without an answer (openQuestions), their comments (comments) and the people in the team now (members). Drafts are counted for nobody, their author included. Muted and closed discussions are counted like any other. Decided for the owner: a discussion in which the caller wrote last is no news, even if somebody else commented shortly before; so replying takes it off the list. Decided for the owner: a closed discussion can be news, and an unanswered closed one is an open question. Decided for the owner: every person sees the same numbers, so a draft is left out also for its author." \
 --verification "$T" --assert "only others' latest comment makes news" --assert "7 days" --assert "five, newest first" --assert "drafts and muted discussions are no news" --assert "what the four numbers count"
ursus new api_contract API-HOME --parent HOME --title "GET /home" \
 --statement "GET {API_URL}/home answers 200 with { news, numbers } for the caller, as DOM-HOME says. Each entry of news has exactly discussionId, title, lastCommentBy (first and last name of who wrote the latest comment), lastCommentAt (its createdAt) and closed (whether the discussion is closed). numbers has exactly discussions, openQuestions, comments and members, all exact. 401 when signed out. Decided for the owner: closed is part of an entry, beyond the fields asked for, so that no reply is offered where none is accepted." \
 --link depends_on:DOM-HOME --verification "$T" --assert "shape of the body" --assert "former member named" --assert "401 signed out" --assert "exact numbers above 99" --assert "own team only"
ursus new behavior HOME-API --parent HOME --title "The mocked API tells news and numbers" \
 --expectation "When a client asks for GET /home, the mocked API answers as API-HOME and DOM-HOME say." \
 --link implements:API-HOME --link implements:DOM-HOME --verification "$T" --assert "answer as API-HOME and DOM-HOME say"
ursus new behavior HOME-UI --parent HOME --title "The home page shows news and the team in numbers" \
 --expectation "When anybody signed in opens /app ('Das
... [2148 more characters]
````
<details><summary>result, 383 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
ok: 0 error(s), 0 warning(s)
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP
Nothing else is reached.
````
</details>

Now the API, types and feature code.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat >> types/api.ts <<'EOF'

export type HomeNews = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
  closed: boolean;
};

export type Home = {
  news: HomeNews[];
  numbers: {
    discussions: number;
    openQuestions: number;
    comments: number;
    members: number;
  };
};
EOF
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { isAnswered } from '../answers';
import { db } from '../db';
import { isMuted } from '../mutes';
import { findAuthor } from '../people';
import { networkDelay, requireAuth } from '../utils';

const NEWS_LIMIT = 5;
const NEWS_PERIOD = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // nothing about a draft is counted or told, not even to its author
      const discussions = db.discussion.findMany({
        where: {
          teamId: { equals: user?.teamId },
          draft: { equals: false },
        },
      });
      const ids = new Set(discussions.map((discussion) => discussion.id));
      const comments = db.comment
        .getAll()
        .filter((comment) => ids.has(comment.discussionId));

      // of two with the same time the later written counts as the later one
      const latest = new Map(
        [...comments]
          .sort((a, b) => a.createdAt - b.createdAt)
          .map((comment) => [comment.discussionId, comment]),
      );
      const since = Date.now() - NEWS_PERIOD;

      const news = discussions
        .filter((discussion) => !isMuted(user?.id, discussion.id))
        .flatMap((discussion) => {
          const comment = latest.get(discussion.id);
          return comment &&
            comment.authorId !== user?.id &&
            comment.createdAt >= since
            ? [{ discussion, comment }]
            : [];
        })
        .sort((a, b) => b.comment.createdAt - a.comment.createdAt)
        .slice(0, NEWS_LIMIT)
        .map(({ discussion, comment }) => {
          const { firstName, lastName } = findAuthor(
            user?.teamId,
            comment.authorId,
          );
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${firstName} ${lastName}`,
            lastCommentAt: comment.createdAt,
            closed: discussion.closed,
          };
        });

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.length,
          openQuestions: discussions.filter(({ id }) => !isAnswered(id)).length,
          comments: comments.length,
          members: db.user.count({
            where: { teamId: { equals: user?.teamId } },
         
... [15281 more characters]
````
<details><summary>result, 1385 chars</summary>

````
import * as React from 'react';
import { type FieldError } from 'react-hook-form';

import { Error } from './error';
import { Label } from './label';

type FieldWrapperProps = {
  label?: string;
  className?: string;
  children: React.ReactNode;
  error?: FieldError | undefined;
};

export type FieldWrapperPassThroughProps = Omit<
  FieldWrapperProps,
  'className' | 'children'
>;

export const FieldWrapper = (props: FieldWrapperProps) => {
  const { label, error, children } = props;
  return (
    <div>
      <Label>
        {label}
        <div className="mt-1">{children}</div>
      </Label>
      <Error errorMessage={error?.message} />
    </div>
  );
};
import * as LabelPrimitive from '@radix-ui/react-label';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

const labelVariants = cva(
  'text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70',
);

const Label = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root> &
    VariantProps<typeof labelVariants>
>(({ className, ...props }, ref) => (
  <LabelPrimitive.Root
    ref={ref}
    className={cn(labelVariants(), className)}
    {...props}
  />
));
Label.displayName = LabelPrimitive.Root.displayName;

export { Label };
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
python3 - <<'EOF'
p='components/ui/form/inline-form.tsx'
s=open(p).read()
s=s.replace("""          onKeep={() => setAsking(false)}""","""          onKeep={() => {
            afterClose.current = undefined;
            setAsking(false);
          }}""")
open(p,'w').write(s)
EOF
mkdir -p testing/mocks/handlers/__tests__
head -60 testing/mocks/handlers/__tests__/activity-helpers.ts testing/mocks/handlers/__tests__/activity.test.ts; cat lib/__tests__/sign-out.test.tsx | head -50
````
<details><summary>result, 4282 chars</summary>

````
==> testing/mocks/handlers/__tests__/activity-helpers.ts <==
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

export const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

// the whole first page, as whoever is signed in sees it
export const activity = async (page?: string) =>
  (await request('GET', `/activity${page ? `?page=${page}` : ''}`)).body;

export const entries = async () =>
  (await activity()).data.map(
    (entry: any) => `${entry.type} ${entry.discussionTitle}`,
  );

export const setup = async (extra: object = {}) => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  await loginAsUser(admin);
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
    title: 'Summer party',
    ...extra,
  });
  return { admin, member, id, url: `/discussions/${id}` };
};

export const addEntry = (
  discussionId: string,
  actorId: string,
  createdAt: number,
  type = 'comment_added',
) => db.activity.create({ discussionId, actorId, createdAt, type });

==> testing/mocks/handlers/__tests__/activity.test.ts <==
import { db } from '@/testing/mocks/db';
import { createDiscussion, loginAsUser } from '@/testing/test-utils';

import {
  activity,
  addEntry,
  entries,
  request,
  setup,
} from './activity-helpers';

test('every action records its type, actor, discussion and time', async () => {
  const { admin, member, url } = await setup();
  const before = Date.now();

  const created = await request('POST', '/discussions', {
    title: 'Offsite',
    body: 'where?',
  });
  await request('PATCH', url, { title: 'Summer fest' });
  await loginAsUser(member);
  const comment = await request('POST', '/comments', {
    discussionId: url.split('/')[2],
    body: 'yes',
  });
  await request('DELETE', `/comments/${comment.body.id}`);
  await loginAsUser(admin);
  await request('PUT', `${url}/close`);
  await request('DELETE', `${url}/close`);
  await request('PUT', `${url}/pin`);
  await request('DELETE', `${url}/pin`);

  const { data, meta } = await activity();
  expect(
    data.map((e: any) => [
... [1782 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > testing/mocks/handlers/__tests__/home.test.ts <<'EOF'
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser } from '@/testing/test-utils';

import { request, setup } from './activity-helpers';

const HOUR = 60 * 60 * 1000;
const DAY = 24 * HOUR;

const home = async () => (await request('GET', '/home')).body;
const titles = async () => (await home()).news.map((e: any) => e.title);

const comment = (
  discussionId: string,
  authorId: string,
  age: number,
  extra: object = {},
) =>
  db.comment.create({
    discussionId,
    authorId,
    body: 'x',
    createdAt: Date.now() - age,
    ...extra,
  });

const world = async () => {
  const { admin, member, id } = await setup();
  const discussion = async (title: string, extra: object = {}) =>
    (
      await createDiscussion({
        teamId: admin.teamId,
        authorId: admin.id,
        title,
        ...extra,
      })
    ).id;
  return { admin, member, id, discussion };
};

test('news are the discussions in which somebody else wrote last', async () => {
  const { admin, member, id, discussion } = await world();
  comment(id, admin.id, 2 * HOUR);
  comment(id, member.id, HOUR);
  const answeredByMe = await discussion('I wrote last');
  comment(answeredByMe, member.id, 2 * HOUR);
  comment(answeredByMe, admin.id, HOUR);
  await discussion('No comments');

  const { news } = await home();
  expect(news).toEqual([
    {
      discussionId: id,
      title: 'Summer party',
      lastCommentBy: `${member.firstName} ${member.lastName}`,
      lastCommentAt: expect.any(Number),
      closed: false,
    },
  ]);
  expect(Date.now() - news[0].lastCommentAt).toBeLessThan(HOUR + 60_000);
});

test('news reach back 7 days', async () => {
  const { member, id, discussion } = await world();
  comment(id, member.id, 7 * DAY - 60_000);
  comment(await discussion('Too old'), member.id, 7 * DAY + 60_000);

  expect(await titles()).toEqual(['Summer party']);
});

test('at most five, the newest comment first', async () => {
  const { member, discussion } = await world();
  // created in another order than commented on
  for (const hours of [4, 1, 6, 3, 5, 2]) {
    comment(await discussion(`${hours}h`), member.id, hours * HOUR);
  }

  expect(await titles()).toEqual(['1h', '2h', '3h', '4h', '5h']);
});

test('of two comments with the same time the later written counts', async () => {
  const { admin, member, id } = await world();
  const createdAt = Date.now() - HOUR;
  comment(id, member.id, 0, { createdAt });
  comment(id, admin.id, 0, { createdAt });

  expect(await titles()).toEqual([]);
});

test('drafts, muted discussions and other teams are no news', async () => {
  const { admin, member, id, discussion } = await world();
  comment(id, member.id, HOUR);
  const muted = await discussion('Muted');
  comment(muted, member.id, HOUR);
  db.mute.create({ userId: admin.id, discussionId: muted });
  // somebody else's mute is none o
... [12281 more characters]
````
<details><summary>result, 3338 chars</summary>

````
    at $6cc32821e9371a1c$export$d9b273488cd8ce6f (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:94:26)
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at $d08ef79370b62062$export$e44a253a59704894 (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dropdown-menu/dist/index.mjs:30:34)
    at header
    at div
    at div
    at DashboardLayout (/work/bulletproof-react/apps/react-vite/src/components/layouts/dashboard-layout.tsx:89:28)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper

 ❯ src/app/routes/app/__tests__/home-reply.test.tsx  (10 tests | 1 failed) 6321ms
   ✓ Send adds the comment, without a success message 1064ms
   × an empty reply is not sent 482ms
     → expected [ Array(5) ] to have a length of 2 but got 5
   ✓ a closed discussion is marked and has no Reply 434ms
   ✓ Cancel closes an untouched form at once 468ms
   ✓ Cancel asks before it discards 570ms
   ✓ one form at a time: Reply elsewhere asks first 641ms
   ✓ Reply elsewhere moves an untouched form at once 472ms
   ✓ leaving the page asks first 508ms
   ✓ an entr
... [838 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/app/routes/app/__tests__/home-reply.test.tsx'
s=open(p).read()
s=s.replace("""  await open();
  await click('Send');
""","""  await open();
  const before = db.comment.count();
  await click('Send');
""").replace("expect(db.comment.getAll()).toHaveLength(2);","expect(db.comment.count()).toBe(before);")
open(p,'w').write(s)
p='src/app/routes/app/__tests__/home.test.tsx'
s=open(p).read()
s=s.replace("db.comment.getAll()[0].createdAt","db.comment.findFirst({\n    where: { discussionId: { equals: id } },\n  })!.createdAt")
open(p,'w').write(s)
EOF
npx prettier --write src >/dev/null; yarn -s vitest run 2>&1 | grep -E "✓|×|Test Files|Tests |FAIL|Warning:|Error:|→" | grep -v "✓" | sort | uniq -c | head -30; yarn -s check-types; yarn -s lint; git status
````
<details><summary>result, 2671 chars</summary>

````
      1       Tests  207 passed (207)
      1  Test Files  47 passed (47)
      6 Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
      6 Warning: An update to FocusScope inside a test was not wrapped in act(...).
      2 Warning: An update to Menu inside a test was not wrapped in act(...).
      2 Warning: An update to PopperContent inside a test was not wrapped in act(...).
     16 Warning: An update to Presence inside a test was not wrapped in act(...).
      4 Warning: An update to RouterProvider inside a test was not wrapped in act(...).

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/home-reply.test.tsx
  35:57  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document
  62:59  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/home.test.tsx
  61:59  error  Prefer .toBeInTheDocument() for asserting DOM node existence  jest-dom/prefer-in-document

✖ 3 problems (3 errors, 0 warnings)
  3 errors and 0 warnings potentially fixable with the `--fix` option.

On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   src/app/routes/app/dashboard.tsx
	modified:   src/components/layouts/dashboard-layout.tsx
	modified:   src/components/ui/form/discard-guard.tsx
	modified:   src/components/ui/form/index.ts
	modified:   src/features/comments/api/create-comment.ts
	modified:   src/index.css
	modified:   src/testing/mocks/handlers/index.ts
	modified:   src/types/api.ts
	modified:   ../../specgraph/graph.json
	modified:   ../../specgraph/nodes/features/APP.json

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	src/app/routes/app/__tests__/home-helpers.tsx
	src/app/routes/app/__tests__/home-reply.test.tsx
	src/app/routes/app/__tests__/home.test.tsx
	src/components/ui/form/discard-dialog.tsx
	src/components/ui/form/inline-form.tsx
	src/components/ui/form/unsaved-input.ts
	src/features/comments/components/reply-form.tsx
	src/features/home/
	src/testing/mocks/handlers/__tests__/home.test.ts
	src/testing/mocks/handlers/home.ts
	../../specgraph/nodes/api_contracts/API-HOME.json
	../../specgraph/nodes/behaviors/HOME-API.json
	../../specgraph/nodes/behaviors/HOME-REPLY.json
	../../specgraph/nodes/behav
... [171 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
git checkout src/index.css; npx eslint --fix src/app/routes/app/__tests__/home*.tsx; yarn -s lint && yarn -s check-types && yarn -s vitest run home 2>&1 | grep -E "Tests |Test Files"
printf '%s\n' "## Work log" "- Ran \`npx prettier --write src\`; it also reformatted the untouched src/index.css (the repo's own file is not prettier-clean). Restored it with git checkout. minor." >> /work/handoff/worklog.md
````
<details><summary>result, 83 chars</summary>

````
Updated 1 path from the index
 Test Files  3 passed (3)
      Tests  24 passed (24)
````
</details>

Checks pass. Next, breaking each stated property on purpose to make sure a test notices.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; I='src/components/ui/form/inline-form.tsx'; N='src/features/home/components/news-list.tsx'
L='src/components/layouts/dashboard-layout.tsx'; T='src/features/home/components/team-numbers.tsx'; C='src/features/comments/api/create-comment.ts'
G='src/features/home/api/get-home.ts'; O='src/features/home/components/home-overview.tsx'; R='src/features/comments/components/reply-form.tsx'
M=[
(H,"comment.authorId !== user?.id &&",""),
(H,"comment.createdAt >= since","true"),
(H,"7 * 24","8 * 24"),(H,"7 * 24","6 * 24"),
(H,"NEWS_LIMIT = 5","NEWS_LIMIT = 6"),
(H,"b.comment.createdAt - a.comment.createdAt","0"),
(H,".sort((a, b) => a.createdAt - b.createdAt)",".sort((a, b) => b.createdAt - a.createdAt)"),
(H,".filter((discussion) => !isMuted(user?.id, discussion.id))",""),
(H,"draft: { equals: false },",""),
(H,"teamId: { equals: user?.teamId },\n          draft","draft"),
(H,".filter((comment) => ids.has(comment.discussionId))",""),
(H,"!isAnswered(id)","true"),
(H,"where: { teamId: { equals: user?.teamId } },\n          }),",""+"}),"),
(H,"if (error) {","if (false) {"),
(H,"closed: discussion.closed","closed: false"),
(T,"'open question'","'question'"),
(T,"formatCount(numbers.members, 'member')","`${numbers.members} members`"),
(G,"gcTime: 0,",""),
(N,"Nothing new","Nothing"),
(N,"entry.closed ? (","false ? ("),
(N,"? [...news, replying]","? news"),
(N,"form.current.close(() => setReplying(entry));","setReplying(entry);"),
(I,"if (isDirty.current) {\n        setAsking","if (false) {\n        setAsking"),
(I,"<DiscardGuard","{false && <DiscardGuard"),
(I,"afterClose.current = undefined;",""),
(I,"useUnsavedInput(isDirty);",""),
(I,"      onClose();\n      // only","      // only"),
(L,"if (hasUnsavedInput()) {","if (false) {"),
(L,"discardUnsavedInput();",""),
(C,"queryClient.invalidateQueries({ queryKey: ['home'] });\n      onSuccess","onSuccess"),
(C,"queryClient.invalidateQueries({ queryKey: ['home'] });\n      onError","onError"),
(R,"useCreateComment({ discussionId })","useCreateComment({ discussionId, mutationConfig: { onSuccess: () => useNotifications.getState().addNotification({type:'success',title:'x'}) } })"),
]
for f,a,b in M:
    s=open(f).read()
    if a not in s: print("MISSING",f,a); continue
    n=s.replace(a,b,1)
    if f==I and a=="<DiscardGuard": n=n.replace("onDiscard={closeNow}\n        />","onDiscard={closeNow}\n        />}")
    if f==R: n="import { useNotifications } from '@/components/ui/notifications';\n"+n
    open(f,'w').write(n)
    try:
        r=subprocess.run("yarn -s vitest run home",shell=True,capture_output=True,text=True,timeout=200)
        print("caught " if r.returncode else "SURVIVED ",f.split('/')[-1],repr(a[:50]),flush=True)
    finally:
        open(f,'w').write(s)
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 2746 chars</summary>

````
caught  home.ts 'comment.authorId !== user?.id &&'
caught  home.ts 'comment.createdAt >= since'
caught  home.ts '7 * 24'
caught  home.ts '7 * 24'
caught  home.ts 'NEWS_LIMIT = 5'
caught  home.ts 'b.comment.createdAt - a.comment.createdAt'
caught  home.ts '.sort((a, b) => a.createdAt - b.createdAt)'
caught  home.ts '.filter((discussion) => !isMuted(user?.id, discuss'
caught  home.ts 'draft: { equals: false },'
caught  home.ts 'teamId: { equals: user?.teamId },\n          draft'
caught  home.ts '.filter((comment) => ids.has(comment.discussionId)'
caught  home.ts '!isAnswered(id)'
caught  home.ts 'where: { teamId: { equals: user?.teamId } },\n     '
caught  home.ts 'if (error) {'
caught  home.ts 'closed: discussion.closed'
caught  team-numbers.tsx "'open question'"
SURVIVED  team-numbers.tsx "formatCount(numbers.members, 'member')"
caught  get-home.ts 'gcTime: 0,'
caught  news-list.tsx 'Nothing new'
caught  news-list.tsx 'entry.closed ? ('
caught  news-list.tsx '? [...news, replying]'
caught  news-list.tsx 'form.current.close(() => setReplying(entry));'
caught  inline-form.tsx 'if (isDirty.current) {\n        setAsking'
caught  inline-form.tsx '<DiscardGuard'
SURVIVED  inline-form.tsx 'afterClose.current = undefined;'
caught  inline-form.tsx 'useUnsavedInput(isDirty);'
caught  inline-form.tsx '      onClose();\n      // only'
caught  dashboard-layout.tsx 'if (hasUnsavedInput()) {'
caught  dashboard-layout.tsx 'discardUnsavedInput();'
caught  create-comment.ts "queryClient.invalidateQueries({ queryKey: ['home']"
caught  create-comment.ts "queryClient.invalidateQueries({ queryKey: ['home']"
caught  reply-form.tsx 'useCreateComment({ discussionId })'
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/discard-guard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/home-helpers.tsx
?? src/app/routes/app/__tests__/home-reply.test.tsx
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/discard-dialog.tsx
?? src/components/ui/form/inline-form.tsx
?? src/components/ui/form/unsaved-input.ts
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HO
... [246 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/components/ui/form/inline-form.tsx'
s=open(p).read()
a=s.index("          onKeep={() => {"); b=s.index("          onDiscard={closeNow}",a)
s=s[:a]+"          onKeep={() => setAsking(false)}\n"+s[b:]
open(p,'w').write(s)
p='src/app/routes/app/__tests__/home.test.tsx'
s=open(p).read()
s=s.replace("""test('says Nothing new without news'""","""test('a team of one has 1 member', async () => {
  await render(await createUser());

  expect((await numbers())[3]).toBe('1 member');
});

test('says Nothing new without news'""").replace("import { screen, waitFor, within }","import { createUser, screen, waitFor, within }")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/home.test.tsx src/components/ui/form/inline-form.tsx
cat playwright.config.ts; cat e2e/tests/smoke.spec.ts | head -50; ls e2e e2e/*; ls .env*; cat .env
````
<details><summary>result, 3620 chars</summary>

````
src/app/routes/app/__tests__/home.test.tsx 159ms (unchanged)
src/components/ui/form/inline-form.tsx 28ms (unchanged)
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
  await page.getByLabel('Body').fill(discuss
... [1120 more characters]
````
</details>

Now a check in a real browser: the existing e2e smoke test, then a scripted run of the home page.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'line', outputDir: '/tmp/pw-out', webServer: { ...base.webServer, timeout: 60000 }, projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })) };
EOF
ls e2e; timeout 250 npx playwright test -c tmp-pw.config.ts 2>&1 | tail -30; git status --short | grep -v "^ M\|src/"
````
<details><summary>result, 818 chars</summary>

````
tests

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (23.8s)
?? tmp-pw.config.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
rm -rf tmp-pw.config.ts
(npx vite --port 3111 > /tmp/vite.log 2>&1 &) ; sleep 6
cat > /tmp/shot.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
(async()=>{
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'}); const p=await b.newPage({viewport:{width:1200,height:850}});
 const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('http://localhost:3111/auth/register');
 await p.getByLabel('First Name').fill('Ann'); await p.getByLabel('Last Name').fill('Lee');
 await p.getByLabel('Email Address').fill('ann@example.com'); await p.getByLabel('Password').fill('password123');
 await p.getByLabel('Team Name').fill('Acme'); await p.getByRole('button',{name:'Register'}).click();
 await p.getByText('Nothing new').waitFor();
 await p.evaluate(()=>{const d=JSON.parse(localStorage.getItem('msw-db'));const u=d.user[0];
  d.user.push({...u,id:'bob',firstName:'Bob',lastName:'Ray',email:'bob@example.com',role:'USER'});
  d.discussion=[['a','Summer party',false],['b','Offsite budget',true]].map(([id,title,closed])=>({id,title,body:'x',authorId:u.id,teamId:u.teamId,pinned:false,draft:false,closed,createdAt:Date.now()-9e6}));
  d.comment=['a','b'].map((id,i)=>({id:'c'+id,body:'hi',authorId:'bob',discussionId:id,isAnswer:false,createdAt:Date.now()-3600000*(i+1)}));
  localStorage.setItem('msw-db',JSON.stringify(d));});
 await p.reload(); await p.getByRole('button',{name:'Reply'}).click(); await p.getByLabel('Your reply').fill('On my way');
 await p.screenshot({path:'/tmp/home.png',fullPage:true});
 await p.getByRole('button',{name:'Open user menu'}).click(); await p.getByRole('menuitem',{name:'Sign Out'}).click();
 await p.getByRole('button',{name:'Keep editing'}).click();
 console.log('kept', await p.getByLabel('Your reply').inputValue());
 await p.getByRole('button',{name:'Send'}).click(); await p.getByText('3 comments').waitFor();
 console.log(await p.getByRole('list',{name:'news'}).innerText()); console.log(errs); await b.close();
})();
EOF
node /tmp/shot.cjs; pkill -f "port 3111"
````
<details><summary>result, 74 chars</summary>

````
kept On my way
Offsite budget

Bob Ray wrote last, Today, 16:43

Closed
[]
````
</details>

**21. Read** 
````
{
 "file_path": "/tmp/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
yarn -s vitest run 2>&1 | grep -E "Test Files|Tests " ; yarn -s check-types && echo types ok; yarn -s lint && echo lint ok
cd ../..; ursus check --strict; ursus fmt --check && echo fmt ok; ursus affected --since HEAD; git status --short; ursus context HOME-API HOME-UI HOME-REPLY --rule-titles | head -80
````
<details><summary>result, 6160 chars</summary>

````
 Test Files  47 passed (47)
      Tests  208 passed (208)
types ok
lint ok
ok: 0 error(s), 0 warning(s)
fmt ok
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP
Nothing else is reached.
 M apps/react-vite/src/app/routes/app/dashboard.tsx
 M apps/react-vite/src/components/layouts/dashboard-layout.tsx
 M apps/react-vite/src/components/ui/form/discard-guard.tsx
 M apps/react-vite/src/components/ui/form/index.ts
 M apps/react-vite/src/features/comments/api/create-comment.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/types/api.ts
 M specgraph/graph.json
 M specgraph/nodes/features/APP.json
?? apps/react-vite/src/app/routes/app/__tests__/home-helpers.tsx
?? apps/react-vite/src/app/routes/app/__tests__/home-reply.test.tsx
?? apps/react-vite/src/app/routes/app/__tests__/home.test.tsx
?? apps/react-vite/src/components/ui/form/discard-dialog.tsx
?? apps/react-vite/src/components/ui/form/inline-form.tsx
?? apps/react-vite/src/components/ui/form/unsaved-input.ts
?? apps/react-vite/src/features/comments/components/reply-form.tsx
?? apps/react-vite/src/features/home/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? apps/react-vite/src/testing/mocks/handlers/home.ts
?? specgraph/nodes/api_contracts/API-HOME.json
?? specgraph/nodes/behaviors/HOME-API.json
?? specgraph/nodes/behaviors/HOME-REPLY.json
?? specgraph/nodes/behaviors/HOME-UI.json
?? specgraph/nodes/domains/DOM-HOME.json
?? specgraph/nodes/features/HOME.json
# HOME-API [behavior]: The mocked API tells news and numbers

When a client asks for GET /home, the mocked API answers as API-HOME and DOM-HOME say.

Rules: the shared ones
In: HOME
Implements: API-HOME, DOM-HOME

# HOME-UI [behavior]: The home page shows news and the team in numbers

When anybody signed in opens /app ('Dashboard'), below the greeting the heading 'News' lists the news, each with its title as a link to the discussion, who wrote last and when, or says 'Nothing new' if there are none; the heading 'Your team' shows the numbers of discussions, open questions, comments and members.
- Every visit asks the server again and shows nothing loaded before.

Rules: the shared ones
In: HOME
Depends on: HOME-API

# HOME-REPLY [behavior]: Reply to news on the home page

When somebody clicks 'Reply' at an entry of the news, a form opens right there with the field 'Your reply' and the buttons 'Send' and 'Cancel'; Send adds it as a comment to that dis
... [3660 more characters]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react
echo "- A new test counted all comments and got other tests' rows too: the mocked db keeps data between tests of one file (resetDb only clears localStorage). Counted relative to before instead. minor." >> /work/handoff/worklog.md
git add -A && git commit -q -F - <<'EOF'
feat: home page with news, replies and team numbers

The page behind "Dashboard" lists the five discussions in which somebody
else wrote last within seven days, lets people reply there, and shows the
team in numbers. Adds GET /home to the mocked API and an inline form that
asks before it discards typed input, also on sign out.

Open decisions:
- News only where the latest comment is somebody else's (so replying removes it); alternative: any recent comment by another person (DOM-HOME)
- Drafts are counted for nobody, their author included; alternative: authors count their own (DOM-HOME)
- Closed discussions appear in news and count as open questions when unanswered; alternative: leave them out (DOM-HOME)
- Muted discussions are no news but are counted (DOM-HOME, following POL-MUTED)
- News entries carry an extra field `closed`; they show "Closed" and no Reply (API-HOME, HOME-REPLY)
- One reply form at a time; its entry stays while it is open (HOME-REPLY)
- Sign Out asks "Discard changes?" when a reply is typed (HOME-REPLY)
- Send raises no success message (HOME-REPLY, following POL-NO-SUCCESS-MSG)
EOF
ursus sync --code apps/react-vite/src; git status --short; cat /work/handoff/worklog.md
````
<details><summary>result, 417 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
## Work log
- Ran `npx prettier --write src`; it also reformatted the untouched src/index.css (the repo's own file is not prettier-clean). Restored it with git checkout. minor.
- A new test counted all comments and got other tests' rows too: the mocked db keeps data between tests of one file (resetDb only clears localStorage). Counted relative to before instead. minor.
````
</details>

The home page at `/app` now shows **News** and **Your team** below the greeting, fed by a new `GET /home` in the mocked API. Code, tests and spec graph are in one commit.

- **News:** up to five discussions, each with a title link, who wrote last and when, or "Nothing new". **Reply** opens the form in place, with "Your reply", **Send** and **Cancel**.
- **Your team:** discussions, open questions, comments and members, using the app's usual number format (so "99+" above 99).
- **Typed replies:** the app's "nobody loses what they've typed" rule applies here too. Cancel, Reply on another entry, leaving the page and Sign Out all ask "Discard changes?" first.

**Decisions for you to overrule** (also listed in the commit message and recorded in the graph):
- **What counts as news:** only discussions where the *latest* comment is someone else's, so replying takes one off the list. The other reading is any recent comment by someone else, even if you answered afterwards.
- **Drafts:** left out of news and numbers for everyone, including their author.
- **Muted discussions:** not shown in News, but still counted in the numbers.
- **Closed discussions:** they can appear in News, marked "Closed" with no Reply button. Unanswered ones count as open questions.
- **Extra API field:** each news entry also has `closed`, so the page knows not to offer Reply.
- **One reply form at a time:** its entry stays on the page while the form is open.
- **No "sent" message:** the app's rules allow no new success messages.

**Checks**
- **Tests:** all 208 pass. The full run prints React `act(...)` warnings.
- **Lint and types:** both pass.
- **Spec graph:** `ursus check --strict`, `fmt --check` and `sync` are clean.
- **Breaking the code on purpose:** I changed the lines behind the new behaviour one at a time to see whether a test failed. Two changes went unnoticed: I added a test for "1 member" and removed the other line, which had no visible effect.
- **Browser:** the three existing end-to-end tests pass, run with a temporary config pointing at the preinstalled Chromium. A scripted run of the new page (reply, Sign Out, send) behaved as expected.

The work log is in `/work/handoff/worklog.md`, with two minor entries.
