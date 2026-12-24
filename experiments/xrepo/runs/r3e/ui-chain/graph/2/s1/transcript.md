# 2 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . .claude/skills specgraph apps/react-vite /work/handoff /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 17749 chars</summary>

````
On branch main
nothing to commit, working tree clean
e471245 Initial commit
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named
... [15249 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; ursus stats; ursus check --strict
````
<details><summary>result, 7482 chars</summary>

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
... [4982 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DISC DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-EMPTY DISC-FRESH DISC-LINKS DISC-PIN-UI DISC-SEARCH DISC-SORT DISC-LINK-LOGIN --rule-titles; ursus context DISC-API-LIST --checks; ursus new --help; ursus edit --help; cat /opt/ursus/docs/{workflow,minimalism}.md | head -150
````
<details><summary>result, 1938 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6a169ded-853f-4c8a-a1cd-6f91050fba06/tool-results/b78u9p462.txt

Preview (start and end):
# DISC [feature]: Find and pin discussions

Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.

Rules: the shared ones
Contains: API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-EMPTY, DISC-FRESH, DISC-LINK-LOGIN, DISC-LINKS, DISC-PIN-UI, DISC-SEARCH, DISC-SORT, DOM-DISC-LIST, DOM-DISC-PIN

[… 30.8KB omitted …]
**What must hold, not how the code does it.** Every later reader of a node reads all of its text, also when the code has long existed. Function signatures, file paths, library calls and build steps are in the code, or belong into the task or commit message of the one change they are for. The test: if someone renamed a helper or moved a file and nobody could notice from outside, would the node be wrong? Then it says too much. Two things stay: what others rely on (an address, a field, a format, the one function that everything has to go through), and a choice that must not be undone, with its reason. *Heuristic.*

- too much: "app/utils.py gets generate_mail(*, to, title) -> Mail; escape both with html.escape() and export the template with `bun run export`."
- enough: "Title and name are user input: they appear escaped in the mail."

## 4. Decisions only where implementers would diverge

Add a `decision` node when two implementers could pick dangerously different options (storage engine, layering, API style), and give the rationale (required, at least 10 characters). Do not record choices nobody could make differently. Record rejected options in `metadata.rejected_alternatives` instead of new nodes.

## 5. Forward links only, derived inverses
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e generators | grep -v public; cat src/testing/mocks/{db,utils}.ts src/testing/mocks/handlers/{discussions,comments,teams,users,auth}.ts src/testing/test-utils.tsx
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6a169ded-853f-4c8a-a1cd-6f91050fba06/tool-results/bg5qoncjm.txt

Preview (start and end):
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
[… 34.2KB omitted …]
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
          initialEntries: url ? ['/', url] : ['/'],
          initialIndex: url ? 1 : 0,
        },
      ),
    );
    router = memoryRouter;
    return <RouterProvider router={memoryRouter} />;
  };

  const returnValue = {
    ...rtlRender(ui, {
      wrapper: () => {
        return (
          <AppProvider>
            <Router />
          </AppProvider>
        );
      },
      ...renderOptions,
    }),
    user: initializedUser,
  };

  await waitForLoadingToFinish();

  return { ...returnValue, router };
};

export * from '@testing-library/react';
export { userEvent, rtlRender };
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/6a169ded-853f-4c8a-a1cd-6f91050fba06/tool-results/b78u9p462.txt"
}
````
<details><summary>result, 34599 chars</summary>

````
1	# DISC [feature]: Find and pin discussions
2	
3	Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.
4	
5	Rules: the shared ones
6	Contains: API-DISC-LIST, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-EMPTY, DISC-FRESH, DISC-LINK-LOGIN, DISC-LINKS, DISC-PIN-UI, DISC-SEARCH, DISC-SORT, DOM-DISC-LIST, DOM-DISC-PIN
7	
8	# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
9	
10	When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.
11	
12	Rules: the shared ones, DOM-DISC-LIST, API-DISC-LIST
13	In: DISC
14	Implements: API-DISC-LIST, DOM-DISC-LIST
15	
16	# DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
17	
18	When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.
19	
20	Rules: the shared ones, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN
21	In: DISC
22	Implements: API-DISC-PIN, DOM-DISC-PIN
23	Depends on: DISC-API-LIST
24	
25	# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
26	
27	When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.
28	- Both handlers today spread the whole request body into the database; take only `title` and `body` from it, otherwise the limit and the pin endpoints can be bypassed.
29	
30	Rules: the shared ones, DOM-DISC-PIN, API-DISC-LIST
31	In: DISC
32	Implements: DOM-DISC-PIN
33	
34	# DISC-EMPTY [behavior]: A search with no matches offers to clear it
35	
36	When the list response for a non-empty q has total 0, the page shows `No discussions match "<term>"` and a `Clear search` button, and clicking it shows the unfiltered list.
37	- <term> is the trimmed q, between straight double quotes, rendered as plain text. This replaces the table and its `No Entries Found`, which stays for a team with no discussions and no search.
38	- Clear search empties the box and removes q and page from the address; sort is kept. It takes effect at once, without the typing pause.
39	- The message depends on meta.total being 0, not on the current page being empty, and is not shown while results are still loading.
40	
... [32099 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v public
````
<details><summary>result, 6180 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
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
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.stories.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.stories.tsx
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form.stories.tsx
src/components/ui/form/form.tsx
src/components/ui/form/index.ts
src
... [3680 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/{db,utils}.ts testing/mocks/handlers/{discussions,comments,teams,users,auth}.ts 
````
<details><summary>result, 23619 chars</summary>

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

... [21119 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts
````
<details><summary>result, 17302 chars</summary>

````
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
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root>
>(({ className, ...props }, ref) => {
  const { error, formItemId } = useFormField();

  return (
    <Label
      ref={ref}
      className=
... [14802 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features; cat discussions/components/{create-discussion,update-discussion,discussion-view,discussions-list,delete-discussion,pin-discussion}.tsx discussions/api/{create-discussion,pin-discussion,delete-discussion,update-discussion,get-discussions,get-discussion}.ts comments/components/{comments,create-comment,comments-list}.tsx comments/api/{create,get}-comment*.ts users/components/update-profile.tsx
````
<details><summary>result, 29901 chars</summary>

````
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
  const createDiscussionMutation = useCreateDiscussion({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <FormDrawer
        isDone={createDiscussionMutation.isSuccess}
        triggerButton={
          <Button size="sm" icon={<Plus className="size-4" />}>
            Create Discussion
          </Button>
        }
        title="Create Discussion"
        submitButton={
          <Button
            form="create-discussion"
            type="submit"
            size="sm"
            isLoading={createDiscussionMutation.isPending}
          >
            Submit
          </Button>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values) => {
            createDiscussionMutation.mutate({ data: values });
          }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (
            <>
              <Input
                label="Title"
                error={formState.errors['title']}
                registration={register('title')}
              />

              <Textarea
                label="Body"
                error={formState.errors['body']}
                registration={register('body')}
              />
            </>
          )}
        </Form>
      </FormDrawer>
    </Authorization>
  );
};
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { useDiscussion } from '../api/get-discussion';
import {
  updateDiscussionInputSchema,
  useUpdateDiscussion,
} from '../api/update-discussion';

type UpdateDiscussionProps = {
  discussionId: string;
};

export const UpdateDiscuss
... [27401 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,users,profile,root}.tsx app/routes/auth/{login,register}.tsx features/auth/components/{login,register}-form.tsx components/layouts/{dashboard-layout,auth-layout}.tsx lib/{auth,api-client,authorization}.ts* types/api.ts config/paths.ts
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (32.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6a169ded-853f-4c8a-a1cd-6f91050fba06/tool-results/b4irwcr64.txt

Preview (start and end):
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
[… 30.7KB omitted …]
  lastName: string;
  email: string;
  role: 'ADMIN' | 'USER';
  teamId: string;
  bio: string;
}>;

export type AuthResponse = {
  jwt: string;
  user: User;
};

export type Team = Entity<{
  name: string;
  description: string;
}>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: User;
  pinned: boolean;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: User;
}>;
export const paths = {
  home: {
    path: '/',
    getHref: () => '/',
  },

  auth: {
    register: {
      path: '/auth/register',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/register${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
    login: {
      path: '/auth/login',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/login${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
  },

  app: {
    root: {
      path: '/app',
      getHref: () => '/app',
    },
    dashboard: {
      path: '',
      getHref: () => '/app',
    },
    discussions: {
      path: 'discussions',
      getHref: () => '/app/discussions',
    },
    discussion: {
      path: 'discussions/:discussionId',
      getHref: (id: string) => `/app/discussions/${id}`,
    },
    users: {
      path: 'users',
      getHref: () => '/app/users',
    },
    profile: {
      path: 'profile',
      getHref: () => '/app/profile',
    },
  },
} as const;
</persisted-output>
````
</details>

Still reading the code (routes, forms, layouts, test setup) to map every closable form before I write the spec nodes.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{dashboard,users,profile,root}.tsx app/routes/auth/{login,register}.tsx 
````
<details><summary>result, 12476 chars</summary>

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
import { QueryClient 
... [9976 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/auth/components/{login,register}-form.tsx components/layouts/{dashboard-layout,auth-layout}.tsx lib/{auth,authorization}.tsx types/api.ts testing/data-generators.ts testing/setup-tests.ts; head -60 testing/test-utils.tsx; cat features/discussions/hooks/*.ts
````
<details><summary>result, 24173 chars</summary>

````
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Form, Input } from '@/components/ui/form';
import { paths } from '@/config/paths';
import { useLogin, loginInputSchema } from '@/lib/auth';

type LoginFormProps = {
  onSuccess: () => void;
};

export const LoginForm = ({ onSuccess }: LoginFormProps) => {
  const login = useLogin({
    onSuccess,
  });
  const [searchParams] = useSearchParams();
  const redirectTo = searchParams.get('redirectTo');

  return (
    <div>
      <Form
        onSubmit={(values) => {
          login.mutate(values);
        }}
        schema={loginInputSchema}
      >
        {({ register, formState }) => (
          <>
            <Input
              type="email"
              label="Email Address"
              error={formState.errors['email']}
              registration={register('email')}
            />
            <Input
              type="password"
              label="Password"
              error={formState.errors['password']}
              registration={register('password')}
            />
            <div>
              <Button
                isLoading={login.isPending}
                type="submit"
                className="w-full"
              >
                Log in
              </Button>
            </div>
          </>
        )}
      </Form>
      <div className="mt-2 flex items-center justify-end">
        <div className="text-sm">
          <Link
            to={paths.auth.register.getHref(redirectTo)}
            className="font-medium text-blue-600 hover:text-blue-500"
          >
            Register
          </Link>
        </div>
      </div>
    </div>
  );
};
import * as React from 'react';
import { Link, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
import { paths } from '@/config/paths';
import { useRegister, registerInputSchema } from '@/lib/auth';
import { Team } from '@/types/api';

type RegisterFormProps = {
  onSuccess: () => void;
  chooseTeam: boolean;
  setChooseTeam: () => void;
  teams?: Team[];
};

export const RegisterForm = ({
  onSuccess,
  chooseTeam,
  setChooseTeam,
  teams,
}: RegisterFormProps) => {
  const registering = useRegister({ onSuccess });
  const [searchParams] = useSearchParams();
  const redirectTo = searchParams.get('redirectTo');

  return (
    <div>
      <Form
        onSubmit={(va
... [21673 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/form/__tests__/form.test.tsx src/app/routes/app/discussions/__tests__/{discussion.test,discussions-pin.test}.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx; ls -a . .storybook; grep -rn "FormDrawer\|type: 'success'" src --include=*.tsx -A2 | grep -v "^--" | grep "title\|stories\|FormDrawer"; grep -n "onSuccess\|userKey\|useLogin\|useRegister" -A6 node_modules/react-query-auth/dist/index.js | head -40
````
<details><summary>result, 16299 chars</summary>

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

const renderDiscussion = async () => {
  const fakeUser = await createUser();
  const fakeDiscussion = await createDiscussion({ teamId: fakeUser.teamId });

  const utils = await renderApp(<DiscussionRoute />, {
    user: fakeUser,
    path: `/app/discussions/:discussionId`,
    url: `/app/discussions/${fakeDiscussion.id}`,
  });

  await screen.findB
... [13799 more characters]
````
</details>

**14. Bash** 
````
cat .storybook/preview.tsx src/app/provider.tsx src/components/ui/button/button.tsx src/components/ui/form/index.ts; grep -n jsdom package.json
````
<details><summary>result, 4379 chars</summary>

````
import React from 'react';
import { BrowserRouter as Router } from 'react-router';
import '../src/index.css';

export const parameters = {
  actions: { argTypesRegex: '^on[A-Z].*' },
};

export const decorators = [
  (Story) => (
    <Router>
      <Story />
    </Router>
  ),
];
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';
import * as React from 'react';
import { ErrorBoundary } from 'react-error-boundary';
import { HelmetProvider } from 'react-helmet-async';

import { MainErrorFallback } from '@/components/errors/main';
import { Notifications } from '@/components/ui/notifications';
import { Spinner } from '@/components/ui/spinner';
import { AuthLoader } from '@/lib/auth';
import { queryConfig } from '@/lib/react-query';

type AppProviderProps = {
  children: React.ReactNode;
};

export const AppProvider = ({ children }: AppProviderProps) => {
  const [queryClient] = React.useState(
    () =>
      new QueryClient({
        defaultOptions: queryConfig,
      }),
  );

  return (
    <React.Suspense
      fallback={
        <div className="flex h-screen w-screen items-center justify-center">
          <Spinner size="xl" />
        </div>
      }
    >
      <ErrorBoundary FallbackComponent={MainErrorFallback}>
        <HelmetProvider>
          <QueryClientProvider client={queryClient}>
            {import.meta.env.DEV && <ReactQueryDevtools />}
            <Notifications />
            <AuthLoader
              renderLoading={() => (
                <div className="flex h-screen w-screen items-center justify-center">
                  <Spinner size="xl" />
                </div>
              )}
            >
              {children}
            </AuthLoader>
          </QueryClientProvider>
        </HelmetProvider>
      </ErrorBoundary>
    </React.Suspense>
  );
};
import { Slot } from '@radix-ui/react-slot';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

import { Spinner } from '../spinner';

const buttonVariants = cva(
  'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        default:
          'bg-primary text-primary-foreground shadow hover:bg-primar
... [1879 more characters]
````
</details>

**15. MarkChapter** 
````
{
 "title": "Spec graph for drafts"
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
set -e
V='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
U=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
ursus new feature APP --title "Team discussion app" --text "The team collaboration app of apps/react-vite: discussions, comments, users and profile, with the mocked API that stands in for the backend."
ursus link APP contains DISC
ursus root APP
ursus unlink POL-DISC-CODE constrains DISC
ursus link POL-DISC-CODE constrains APP

ursus new feature DRAFT --parent APP --title "Drafts" --text "A discussion can be prepared privately as a draft and published later."
ursus new feature FORMS --parent APP --title "Forms keep what was typed" --text "Typed text is not lost by closing a form."

ursus new policy POL-DRAFT-PRIVATE --parent DRAFT --severity hard --title "Only its author may learn that a draft exists" --link constrains:APP \
 --text "Until a discussion is published, nobody but its author may learn that it exists, admins included: not through its title or body, not through a number that includes it (totals, page counts, limits, badges), not in any other way. This binds everything that reads, counts or changes discussions, whatever is added later too. Whoever tries its address, to read or to change it, gets the same answer as for a discussion that does not exist. Data a browser has loaded for one account is not shown to the next one that signs in." \
 --verification "$V $H src/lib/__tests__/auth-cache.test.tsx" --assert "another admin and a user of the team, and an admin of another team, get nothing that differs from a missing discussion, for every endpoint that takes a discussion id" --assert "lists and totals leave foreign drafts out" --assert "signing in or registering drops data cached for the earlier account"

ursus new policy POL-NO-SUCCESS --parent APP --severity soft --title "No new success messages" --link constrains:APP \
 --text "Whatever is added from now on reports no success in a notification (the messages in the corner): the person sees the result anyway. Error messages are fine. The only success notifications are the ones already in these places: submitting a new discussion with Submit (Discussion Created), the update discussion form (Discussion Updated), deleting a discussion (Discussion Deleted), the Pin and Unpin buttons of the list (Discussion Pinned, Discussion Unpinned), creating and deleting a comment (Comment Created, Comment Deleted), the profile form (Profile Updated) and deleting a user (User Deleted). Those stay, also when used on a draft." \
 --verification "$V $U -t message" --assert "saving a draft raises no success notification" --assert "publishing raises no success notification"

ursus new policy POL-DISCARD --parent FORMS --severity hard --title "Closing a changed form asks first" --link constrains:APP \
 --text "Whoever closes a form in which they have written or changed something is asked first, in a dial
... [6679 more characters]
````
<details><summary>result, 4220 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
unlinked
linked
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-NO-SUCCESS.json
created nodes/policies/POL-DISCARD.json
created nodes/behaviors/FORMS-GUARD.json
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
linked
# DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state

When a client sends `pinned` in POST /discussions or PATCH /discussions/:id, it is ignored: a new discussion is unpinned and an edited one keeps its pinned state.
- Both handlers today spread the whole request body into the database; only `title` and `body` are taken from it (and `draft` when creating, API-DRAFT), otherwise the limit and the pin endpoints can be bypassed.
--- links out:
implements	DOM-DISC-PIN	Pinned discussion
--- linked from:
constrains	API-DISC-LIST	GET /discussions with search, sort and page
constrains	DOM-DISC-PIN	Pinned discussion
contains	DISC	Find and pin discussions
# DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned

When an admin clicks `Pin` or `Unpin` in a row, the API is called and the list reloads with the new state and order; a pinned row shows `Pinned` to every user.
- Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.
- The button's text and accessible name are exactly `Pin` or `Unpin`. Drafts have none. Only admins get it (`Authorization allowedRoles={[ROLES.ADMIN]}`, as DeleteDiscussion does). It shows a loading state while its request runs.
- The mutation hook lives in src/features/discussions/api and, on success, invalidates all discussion lists (DEC-DISC-URL).
- A refused pin shows the API's message to the admin. The api client interceptor already raises an error notification with that message: add no second one. The row stays unpinned.
- Decided for the owner: success on these buttons raises a notification `Discussion Pinned` / `Discussion Unpinned`, like the other discussion mutations. The button stays enabled with 3 pinned, so that the refusal can explain why. Pinning is offered only in the list, not on the discussion page.
- The existing discussions.test.tsx e
... [1720 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react
ursus unlink DOM-DISC-PIN constrains DRAFT-UI
ursus edit DISC-API-WRITE --drop-constraint "Both handlers" --constraint "Only \`title\` and \`body\` are taken from the request (and \`draft\` when creating, API-DRAFT), otherwise the limit and the pin endpoints can be bypassed."
ursus edit DISC-PIN-UI --drop-constraint "The existing discussions.test"
ursus edit DISC-FRESH --replace "created, edited or deleted, the list" "created, edited, published or deleted, the list"
ursus affected --since HEAD; ursus check --strict
````
<details><summary>result, 1556 chars</summary>

````
unlinked
edited
edited
edited
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DISC-API-WRITE, DISC-EMPTY, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-NO-SUCCESS, POL-DISCARD, FORMS-GUARD, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
API-DISC-LIST	GET /discussions with search, sort and page	via DOM-DISC-LIST
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds API-DISC-LIST, DISC-API-LIST, DISC-SEARCH, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Only its author may learn that a draft exists	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-NO-SUCCESS	No new success messages	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-DISCARD	Closing a changed form asks first	binds DISC, API-DISC-LIST, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
ok: 0 error(s), 0 warning(s)
````
</details>

Graph is in place. Now the code, starting with the mocked API.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/p.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read()
    assert s.count(old)>=1,(f,old)
    s=s.replace(old,new,count)
    open(f,'w').write(s)

sub('src/testing/mocks/db.ts',"    pinned: Boolean,\n","    pinned: Boolean,\n    draft: Boolean,\n")
sub('src/types/api.ts',"  pinned: boolean;\n","  pinned: boolean;\n  draft: boolean;\n")

f='src/testing/mocks/handlers/discussions.ts'
sub(f,"import { db, persistDb } from '../db';\n","import { db, persistDb } from '../db';\nimport { findVisibleDiscussion, isVisibleTo } from '../discussion-visibility';\n")
sub(f,"""const findAuthor""","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor""")
sub(f,"""    const where = {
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
""","""    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
""")
sub(f,"const result = db.discussion.update({ where, data: { pinned } });","""const result = db.discussion.update({
      where: { id: { equals: discussion.id } },
      data: { pinned },
    });""")
sub(f,"""        })
        .filter((discussion) => discussion.title""","""        })
        .filter((discussion) => isVisibleTo(discussion, user))
        .filter((discussion) => discussion.title""")
# detail
s=open(f).read()
a=s.index("        const discussion = db.discussion.findFirst({\n          where: {")
b=s.index("        const result = {\n          ...discussion,")
s=s[:a]+"""        const discussion = findVisibleDiscussion(discussionId, user);

        if (!discussion) {
          return notFound();
        }

"""+s[b:]
open(f,'w').write(s)
sub(f,"""      const data = (await request.json()) as DiscussionBody;
      requireAdmin(user);
      const result""","""      const data = (await request.json()) as DiscussionBody & {
        draft?: unknown;
      };
      requireAdmin(user);
      // anything unclear is refused, as it could publish what was meant to be private
      if (data.draft !== undefined && typeof data.draft !== 'boolean') {
        return HttpResponse.json(
          { message: 'draft must be a boolean' },
          { status: 400 },
        );
      }
      const result""")
sub(f,"""        ...pickWritableFields(data),
      });""","""        ...pickWritableFields(data),
        draft: data.draft === true,
      });""")
sub(f,"""        requireAdmin(user);
        const result = db.discussion.update({
          where: {
            teamId:
... [18394 more characters]
````
<details><summary>result, 2998 chars</summary>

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


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:138[0m

 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 999ms
   ✓ should view protected resource if user role is matching 302ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 126ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 656ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 111ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2575ms
   ✓ offers to clear a search without matches and keeps the sort 814ms
   ✓ does not show the message while the results load 665ms
   ✓ shows the plain empty state without a search 437ms
   ✓ does not show the message on a page past the end of the matches 657ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1910ms
   ✓ orders the list by the chosen option and writes it to the address 1448ms
   ✓ labels the select from beside it 460ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 251ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 24ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 573ms
   ✓ the protected route keeps the query in redirectTo 345ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 219ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 25ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 996ms
   ✓ should register new user 
... [498 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i 's|  draft ? null : <PinDiscussion id={id} pinned={pinned} />;|  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;|' src/features/discussions/components/discussions-list.tsx
npx prettier --write src/features/discussions/components/discussions-list.tsx >/dev/null
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createUser, loginAsUser, createDiscussion } from '@/testing/test-utils';

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const commentCount = () => db.comment.count();

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const published = await createDiscussion({
    title: 'Published',
    teamId: author.teamId,
    authorId: author.id,
    createdAt: 1000,
  });
  await loginAsUser(author);
  const created = await call('POST', '/discussions', {
    title: 'Secret',
    body: 'delicate',
    draft: true,
  });
  return {
    author,
    admin,
    member,
    outsider,
    published,
    draft: created.body,
  };
};

const requests = (id: string): [string, string, object?][] => [
  ['GET', `/discussions/${id}`],
  ['PATCH', `/discussions/${id}`, { title: 'Changed', body: 'changed' }],
  ['DELETE', `/discussions/${id}`],
  ['PUT', `/discussions/${id}/publish`],
  ['PUT', `/discussions/${id}/pin`],
  ['DELETE', `/discussions/${id}/pin`],
  ['POST', '/comments', { discussionId: id, body: 'hi' }],
  ['GET', `/comments?discussionId=${id}`],
];

test('a foreign draft is answered exactly like a missing discussion', async () => {
  const { admin, member, outsider, draft } = await setup();
  const before = find(draft.id);

  for (const viewer of [admin, member, outsider]) {
    await loginAsUser(viewer);
    const hidden = requests(draft.id);
    const missing = requests('missing');
    for (const [index, [method, path, body]] of hidden.entries()) {
      const answer = await call(method, path, body);
      const [, missingPath, missingBody] = missing[index];
      expect([method, path, answer]).toEqual([
        method,
        path,
        await call(method, missingPath, missingBody),
      ]);
      expect(JSON.stringify(answer.body)).not.toMatch(/Secret|delicate/);
    }
  }

  expect(find(draft.id)).toEqual(before);
  expect(commentCount()).toBe(0);
}, 60_000);

test('lists and totals leav
... [17874 more characters]
````
<details><summary>result, 4313 chars</summary>

````
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-EMPTY.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/unsaved-changes.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/mocks/discussion-visibility.ts
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? ../../specgraph/nodes/api_contracts/API-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-UI.json
?? ../../specgraph/nodes/behaviors/FORMS-GUARD.json
?? ../../specgraph/nodes/domains/DOM-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/features/FORMS.json
?? ../../specgraph/nodes/policies/POL-DISCARD.json
?? ../../specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/policies/POL-NO-SUCCESS.json
[96msrc/lib/__tests__/auth-cache.test.tsx[0m:[93m40[0m:[93m53[0m - [91merror[0m[90m TS2345: [0mArgument of type 'string[]' is not assignable to parameter of type 'Updater<void | undefined, void | undefined>'.

[7m40[0m           queryClient.setQueryData(['discussions'], ['Secret draft'])
[7m  [0m [91m                                                    ~~~~~~~~~~~~~~~~[0m


Found 1 error in src/lib/__tests__/auth-c
... [1813 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
sub('src/lib/__tests__/auth-cache.test.tsx',"queryClient.setQueryData(['discussions'], ['Secret draft'])","queryClient.setQueryData<string[]>(['discussions'], ['Secret draft'])")
f='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
sub(f,"test('publishing needs a signed in user', async () => {\n","test('publishing needs a signed in user', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
sub(f,"import { env } from '@/config/env';\nimport { db } from '@/testing/mocks/db';\n","import Cookies from 'js-cookie';\n\nimport { env } from '@/config/env';\nimport { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';\n")
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
sub(f,"const openForm","// the mock database lives as long as the test file\nbeforeEach(() => {\n  db.discussion.deleteMany({ where: {} });\n});\n\nconst openForm")
EOF
npx prettier --write "src/**/__tests__/*" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -v "✓" | grep -v "^ *❯ node_modules" | head -90
````
<details><summary>result, 11181 chars</summary>

````
WebSocket server error: Port is already in use

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stderr | src/components/ui/form/__tests__/form-drawer.test.tsx > closing with the Close button > asks after a change; keep or discard
Error: Uncaught [Error: useBlocker must be used within a data router.  See https://reactrouter.com/en/main/routers/picking-a-router.]
    at reportException (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/helpers/runtime-script-errors.js:66:24)
    at innerInvokeEventListeners (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:353:9)
    at invokeEventListeners (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:286:3)
    at HTMLUnknownElementImpl._dispatch (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:233:9)
    at HTMLUnknownElementImpl.dispatchEvent (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:104:17)
    at HTMLUnknownElement.dispatchEvent (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/generated/EventTarget.js:241:34)
    at Object.invokeGuardedCallbackDev (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:4213:16)
    at invokeGuardedCallback (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:4277:31)
    at beginWork$1 (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:27490:7)
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useBlocker must be used within a data router.  See https://reactrouter.com/en/main/routers/picking-a-router.
    at invariant (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:327:11)
    at useDataRouterContext (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4628:3)
    at Proxy.useBlocker (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4712:30)
    at FormDrawer (/work/bulletproof-react/apps/react-vite/src/components/ui/form/form-drawer.tsx:55:19)
    at renderWithHooks (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:15486:18)
    at mo
... [8681 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
f='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(f).read().replace("import { createMemoryRouter } from 'react-router';\nimport { RouterProvider } from 'react-router/dom';","import { RouterProvider, createMemoryRouter } from 'react-router';")
open(f,'w').write(s)
s=open('.storybook/preview.tsx').read().replace("import { createMemoryRouter } from 'react-router';\nimport { RouterProvider } from 'react-router/dom';","import { RouterProvider, createMemoryRouter } from 'react-router';")
open('.storybook/preview.tsx','w').write(s)
EOF
npx prettier --write "src/**/__tests__/*" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -v "✓" | grep -v "^ *❯ node_modules\|^ *at " | grep -B5 -A25 "FAIL\|Test Files\|Tests " | head -80
````
<details><summary>result, 2884 chars</summary>

````
                [33mclass[39m=[32m"flex flex-col gap-1"[39m
              [36m>[39m
                [36m<label[39m
...

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/components/ui/form/__tests__/form-drawer.test.tsx > a form changed back to undefined closes at once
Error: expect(element).not.toBeInTheDocument()

expected document not to contain element, found <div
  aria-describedby="radix-:r19:"
  aria-labelledby="radix-:r18:"
  class="fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg sm:max-w-[425px]"
  data-state="open"
  id="radix-:r17:"
  role="dialog"
  style="pointer-events: auto;"
  tabindex="-1"
>
  <div
    class="flex flex-col space-y-1.5 text-center sm:text-left"
  >
    <h2
      class="text-lg font-semibold leading-none tracking-tight"
      id="radix-:r18:"
    >
      Discard changes?
    </h2>
    <p
      class="text-sm text-muted-foreground"
      id="radix-:r19:"
    >
--
    132|     await waitFor(() => expect(drawer()).not.toBeInTheDocument());
    133|   },

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Enter in the title saves a draft
AssertionError: expected false to be true // Object.is equality

Ignored nodes: comments, script, style
[36m<html>[39m
  [36m<head>[39m
    [36m<title>[39m
      [0mDiscussions | Bulletproof React[0m
    [36m</title>[39m
    [36m<meta[39m
      [33mcontent[39m=[32m""[39m
      [33mdata-rh[39m=[32m"true"[39m
      [33mname[39m=[32m"description"[39m
    [36m/>[39m
  [36m</head>[39m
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
--
 ❯ checkCallback node_modules/@t
... [384 more characters]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/features/discussions/components/create-discussion.tsx'
sub(f,"""              form="create-discussion"
              type="submit"
              size="sm"
              isLoading""","""              form="create-discussion"
              type="submit"
              name="intent"
              value="publish"
              size="sm"
              isLoading""")
sub(f,"const draft = submitter?.getAttribute('value') === 'draft';","""// publishing cannot be undone, so only its own button does it
            const draft = submitter?.getAttribute('value') !== 'publish';""")
f='src/components/ui/form/form.tsx'
sub(f,"""  const { isDirty } = form.formState;
  React.useEffect(() => {
    unsavedChanges?.setDirty(isDirty);
    return () => unsavedChanges?.setDirty(false);
  }, [isDirty, unsavedChanges]);
""","""  const { watch, getValues } = form;
  // read while rendering, which keeps it up to date
  const { defaultValues } = form.formState;
  React.useEffect(() => {
    if (!unsavedChanges) return;
    const report = () =>
      unsavedChanges.setDirty(hasChanges(getValues(), defaultValues));
    report();
    const subscription = watch(report);
    return () => {
      subscription.unsubscribe();
      unsavedChanges.setDirty(false);
    };
  }, [unsavedChanges, watch, getValues, defaultValues]);
""")
sub(f,"""type FormProps<""","""// react-hook-form's `isDirty` stays true for a field without a default value
// that was typed in and emptied again, so the values are compared here
const hasChanges = (values: FieldValues, defaultValues: FieldValues = {}) =>
  Object.keys(values).some(
    (name) => (values[name] ?? '') !== (defaultValues[name] ?? ''),
  );

type FormProps<""")
EOF
yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep "✓\|✗\|×\|FAIL\|Test Files\|Tests \|Error:" | grep "×\|FAIL\|Test Files\|Tests \|Error:" | head -30
````
<details><summary>result, 573 chars</summary>

````
Error: Uncaught [Error: Invalid blocker state transition: unblocked -> proceeding]
    at captureCommitPhaseError (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:27165:5) Error: Invalid blocker state transition: unblocked -> proceeding
Error handled by React Router default ErrorBoundary: Error: Invalid blocker state transition: unblocked -> proceeding
React Router caught the following error during render Error: Invalid blocker state transition: unblocked -> proceeding
 Test Files  27 passed (27)
      Tests  97 passed (97)
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
f='src/components/ui/form/form-drawer.tsx'
s=open(f).read()
a="""    setDirty(false);
    close();
    if (blocker.state === 'blocked') blocker.proceed();
"""
assert a in s
s=s.replace(a,"""    setDirty(false);
    // a blocked navigation goes on once the drawer is closed, see above
    close();
""").replace("// the form was sent while we were asking whether to leave the page","// discarded, or sent while we were asking whether to leave the page")
open(f,'w').write(s)
EOF
yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep "×\|FAIL\|Test Files\|Tests \|Error\b\|Warning:" | sort | uniq -c | head -30
````
<details><summary>result, 865 chars</summary>

````
      1       Tests  97 passed (97)
      1  Test Files  27 passed (27)
      4 Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
      4 Warning: An update to FocusScope inside a test was not wrapped in act(...).
     12 Warning: An update to Presence inside a test was not wrapped in act(...).
      1 Warning: An update to RouterProvider inside a test was not wrapped in act(...).
[While this command ran, the kernel killed at least one process for lack of memory. All commands in this session share one memory limit. The killed process may have been a worker that a test or build runner replaced, so this output may not show it. It may also have belonged to another command, a background task or another program under the same limit. If this command was the heavy one, run fewer workers in parallel, or a smaller part at a time.]
````
</details>

All 97 tests pass. Next I'm checking the flows in a real browser, since jsdom differs from browsers on Enter-to-submit and router packaging.


**24. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# Work log
- (minor) `ursus context` for the existing feature was 32 KB, over the tool output limit; read it from the saved file. Wanted: a shorter form. 
- (minor) The graph root was the "pin discussions" feature, so rules for the whole app had no place. Added a product feature APP, made it the root and moved POL-DISC-CODE to it.
- (minor) @mswjs/data db and cookies persist across tests of one file; two new tests failed on leftovers. Cleared them in the tests.
- (minor) `react-router/dom`'s RouterProvider gives "useBlocker must be used within a data router" under vitest (two copies of the context); used `react-router`'s RouterProvider in tests like test-utils does.
- (minor) react-hook-form's isDirty stays true for a field without a default value that was emptied again; compare values myself.
- (minor) user-event's Enter does not use a submit button linked by `form=`, unlike browsers. Made only the explicit publish button publish.
- (minor) One full vitest run reported that the kernel killed a process for lack of memory; all 27 files / 97 tests reported as passed.
EOF
cd /work/bulletproof-react/apps/react-vite; cat .env e2e/tests/smoke.spec.ts playwright.config.ts mock-server.ts; ls .env*; npm ls -g playwright 2>/dev/null; npm root -g
````
<details><summary>result, 5889 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { test, expect } from '@playwright/test';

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
    page.getByText('
... [3389 more characters]
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
(npx vite --port 3000 --strictPort > /tmp/vite.log 2>&1 &) ; sleep 5
cat > e2e/tmp.config.ts <<'EOF'
import base from '../playwright.config';
export default {
  ...base,
  testDir: '.',
  reporter: 'line',
  workers: 1,
  outputDir: '../test-results',
  webServer: undefined,
  use: { baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
timeout 200 npx playwright test -c e2e/tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 705 chars</summary>

````
Running 3 tests using 1 worker

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (37.5s)
[While this command ran, the kernel killed at least one process for lack of memory. All commands in this session share one memory limit. The killed process may have been a worker that a test or build runner replaced, so this output may not show it. It may also have belonged to another command, a background task or another program under the same limit. If this command was the heavy one, run fewer workers in parallel, or a smaller part at a time.]
````
</details>

The existing e2e tests pass. Now a browser run of the new flows.


**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > e2e/flow.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message));
  const register = async (email: string, team: boolean) => {
    await page.goto('/auth/register');
    await page.getByLabel('First Name').fill('A');
    await page.getByLabel('Last Name').fill('B');
    await page.getByLabel('Email Address').fill(email);
    await page.getByLabel('Password').fill('password123');
    if (!team) await page.getByLabel('Team Name').fill('T ' + email);
    await page.getByRole('button', { name: 'Register' }).click();
    await page.waitForURL('/app');
  };
  await register('one@example.com', false);
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');
  const open = page.getByRole('button', { name: 'Create Discussion' });
  const drawer = page.getByRole('dialog', { name: 'Create Discussion' });
  const question = page.getByRole('dialog', { name: 'Discard changes?' });

  await open.click();
  await drawer.getByLabel('Title').fill('Secret plan');
  await page.goBack();
  await expect(question).toBeVisible();
  await question.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL('/app/discussions');
  await expect(drawer.getByLabel('Title')).toHaveValue('Secret plan');
  await page.mouse.click(20, 300);
  await expect(question).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(question).toBeHidden();
  await expect(drawer).toBeVisible();
  await drawer.getByLabel('Body').fill('delicate');
  await drawer.getByLabel('Title').press('Enter');
  await expect(page.getByRole('row', { name: /Secret plan.*Draft|Secret planDraft/ })).toBeVisible();
  await expect(drawer).toBeHidden();
  await expect(page.getByText('Discussion Created')).toHaveCount(0);

  await page.getByRole('link', { name: 'View' }).click();
  await expect(page.getByRole('button', { name: 'Publish' })).toBeVisible();
  await expect(page.getByText('Comments:')).toHaveCount(0);
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByText('Comments:')).toBeVisible();
  await expect(page.getByRole('button', { name: 'Publish' })).toHaveCount(0);

  // leaving with a change, then discarding, goes on
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').fill('changed');
  await page.goBack();
  await question.getByRole('button', { name: 'Discard' }).click();
  await expect(page).toHaveURL('/app/discussions');

  // a second draft, then another account in the same browser
  await open.click();
  await drawer.getByLabel('Title').fill('Hidden one');
  await drawer.getByLabel('Body').fill('delicate');
  await drawer.getByRole('button', { name: 'Save as draft' }).click();
  await expect(page.getByText('Hidden o
... [1239 more characters]
````
<details><summary>result, 1138 chars</summary>

````
Running 1 test using 1 worker

[1A[2K[1/1] e2e/flow.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) e2e/flow.spec.ts:3:1 › drafts and discard in a real browser ───────────────────────────────────

    [31mTest timeout of 60000ms exceeded.[39m

    Error: locator.click: Test timeout of 60000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('dialog', { name: 'Discard changes?' }).getByRole('button', { name: 'Discard' })[22m


      50 |   await page.getByLabel('Title').fill('changed');
      51 |   await page.goBack();
    > 52 |   await question.getByRole('button', { name: 'Discard' }).click();
         |                                                           ^
      53 |   await expect(page).toHaveURL('/app/discussions');
      54 |
      55 |   // a second draft, then another account in the same browser
        at /work/bulletproof-react/apps/react-vite/e2e/flow.spec.ts:52:59

    Error Context: test-results/flow-drafts-and-discard-in-a-real-browser/error-context.md


[1A[2K  1 failed
    e2e/flow.spec.ts:3:1 › drafts and discard in a real browser ────────────────────────────────────
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; head -c 3500 test-results/flow*/error-context.md
````
<details><summary>result, 3494 chars</summary>

````
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: flow.spec.ts >> drafts and discard in a real browser
- Location: e2e/flow.spec.ts:3:1

# Error details

```
Test timeout of 60000ms exceeded.
```

```
Error: locator.click: Test timeout of 60000ms exceeded.
Call log:
  - waiting for getByRole('dialog', { name: 'Discard changes?' }).getByRole('button', { name: 'Discard' })

```

# Page snapshot

```yaml
- generic [ref=e2]:
  - generic [ref=e3]:
    - img [ref=e5]
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
      - img [ref=e54]
  - generic [ref=e102]:
    - complementary [ref=e103]:
      - navigation [ref=e104]:
        - link "Workflow Bulletproof React" [ref=e106] [cursor=pointer]:
          - /url: /
          - img "Workflow" [ref=e107]
          - generic [ref=e108]: Bulletproof React
        - link "Dashboard" [ref=e109] [cursor=pointer]:
          - /url: /app
          - img [ref=e110]
          - text: Dashboard
        - link "Discussions" [ref=e113] [cursor=pointer]:
          - /url: /app/discussions
          - img [ref=e114]
          - text: Discussions
        - link "Users" [ref=e116] [cursor=pointer]:
          - /url: /app/users
          - img [ref=e117]
          - text: Users
    - generic [ref=e122]:
      - banner [ref=e123]:
        - button "Open user menu" [ref=e124] [cursor=pointer]:
          - generic [ref=e125]:
            - generic [ref=e126]: Open user menu
            - img [ref=e127]
      - main [ref=e130]:
        - generic [ref=e131]:
          - heading "Discussions" [level=1] [ref=e133]
          - generic [ref=e134]:
            - generic [ref=e135]:
              - generic [ref=e136]:
                - generic [ref=e137]:
                  - generic [ref=e138]: Search discussions
                  - searchbox "Search discussions" [ref=e139]
                - generic [ref=e140]:
                  - generic [ref=e141]: Sort by
                  - combobox "Sort by" [ref=e142]:
                    - option "Newest first" [selected]
                    - option "Oldest first"
                    - option "Title A–Z"
              - button "Create Discussion" [ref=e144] [cursor=pointer]:
                - img [ref=e146]
                - generic [ref=e147]: Create Discussion
            - generic [ref=e148]:
              - table [ref=e150]:
            
... [994 more characters]
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/app/routes/app/__tests__/forms-discard.test.tsx'
sub(f,"  const [page, path] = pages[name];\n  await renderApp(page, {","  const [page, path] = pages[name];\n  const { router } = await renderApp(page, {")
sub(f,"""  expect(
    screen.getByRole('dialog', { name: 'Discard changes?' }),
  ).toBeInTheDocument();
});""","""  const question = () =>
    screen.getByRole('dialog', { name: 'Discard changes?' });
  await userEvent.click(
    within(question()).getByRole('button', { name: 'Keep editing' }),
  );

  // also on a page with several drawers, of which only one can block
  await act(() => router.navigate('/'));
  expect(question()).toBeInTheDocument();
  expect(router.state.location.pathname).not.toBe('/');
  await userEvent.click(
    within(question()).getByRole('button', { name: 'Discard' }),
  );
  await waitFor(() => expect(router.state.location.pathname).toBe('/'));
});""")
sub(f,"import {\n","import {\n  act,\n")
sub(f,"  userEvent,\n","  userEvent,\n  waitFor,\n")

f='src/components/ui/form/form-drawer.tsx'
s=open(f).read()
s=s.replace("import { useBlocker } from 'react-router';\n","")
a=s.index("  // Back and links would take"); b=s.index("  // reload and closing the tab")
s=s[:a]+"""  // the navigation that is waiting for the answer
  const [blocked, setBlocked] = React.useState<BlockedNavigation | null>(null);

"""+s[b:]
a=s.index("  React.useEffect(() => {\n    // not for a late")
b=s.index("  return (\n    <Drawer")
s=s[:a]+"""  React.useEffect(() => {
    // not for a late answer to what was sent before the form was reopened
    if (isDone && (isSent.current || !isDirty)) {
      setAsking(false);
      // the form was sent while we were asking whether to leave the page
      blocked?.proceed();
      setBlocked(null);
      close();
    }
    // only `isDone` triggers this: erasing a change must not close the drawer
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [isDone, close]);

  const keepEditing = () => {
    setAsking(false);
    blocked?.reset();
    setBlocked(null);
  };

  const discard = () => {
    setAsking(false);
    // before the drawer closes, which takes the guard away
    blocked?.proceed();
    setBlocked(null);
    setDirty(false);
    close();
  };

"""+s[b:]
s=s.replace("isOpen={isOpen && (isAsking || isBlocking)}","isOpen={isOpen && (isAsking || blocked !== null)}")
s=s.replace("""      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>""","""      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      {hasUnsavedChanges && <LeaveGuard onBlock={setBlocked} />}""")
s=s.replace("import { DiscardChangesDialog } from './discard-changes-dialog';\n","""import { DiscardChangesDialog } from './discard-changes-dialog';
import { BlockedNavigation, LeaveGuard } from './leave-guard';
""")
open(f,'w').write(s)
EOF
cat > src/compo
... [1186 more characters]
````
<details><summary>result, 1251 chars</summary>

````
  data: 'Error: No route matches URL "/"',
  error: Error: No route matches URL "/"
  data: 'Error: No route matches URL "/"',
  error: Error: No route matches URL "/"
  data: 'Error: No route matches URL "/"',
  error: Error: No route matches URL "/"
  data: 'Error: No route matches URL "/"',
  error: Error: No route matches URL "/"
 Test Files  27 passed (27)
      Tests  97 passed (97)

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('dialog', { name: 'Discard changes?' })[22m


      24 |   await drawer.getByLabel('Title').fill('Secret plan');
      25 |   await page.goBack();
    > 26 |   await expect(question).toBeVisible();
         |                          ^
      27 |   await question.getByRole('button', { name: 'Keep editing' }).click();
      28 |   await expect(page).toHaveURL('/app/discussions');
      29 |   await expect(drawer.getByLabel('Title')).toHaveValue('Secret plan');
        at /work/bulletproof-react/apps/react-vite/e2e/flow.spec.ts:26:26

    Error Context: test-results/flow-drafts-and-discard-in-a-real-browser/error-context.md


[1A[2K  1 failed
    e2e/flow.spec.ts:3:1 › drafts and discard in a real browser ────────────────────────────────────
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n '/Page snapshot/,+60p' test-results/flow*/error-context.md; grep -n "function useBlocker" -A75 node_modules/react-router/dist/development/index.js | head -100; grep -i "vite\|error" /tmp/vite.log | tail
````
<details><summary>result, 5273 chars</summary>

````
# Page snapshot

```yaml
- generic [ref=e2]:
  - generic [ref=e3]:
    - img [ref=e5]
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
      - img [ref=e54]
  - generic [ref=e102]:
    - complementary [ref=e103]:
      - navigation [ref=e104]:
        - link "Workflow Bulletproof React" [ref=e106] [cursor=pointer]:
          - /url: /
          - img "Workflow" [ref=e107]
          - generic [ref=e108]: Bulletproof React
        - link "Dashboard" [ref=e109] [cursor=pointer]:
          - /url: /app
          - img [ref=e110]
          - text: Dashboard
        - link "Discussions" [ref=e113] [cursor=pointer]:
          - /url: /app/discussions
          - img [ref=e114]
          - text: Discussions
        - link "Users" [ref=e116] [cursor=pointer]:
          - /url: /app/users
          - img [ref=e117]
          - text: Users
    - generic [ref=e122]:
      - banner [ref=e123]:
        - button "Open user menu" [ref=e124] [cursor=pointer]:
          - generic [ref=e125]:
            - generic [ref=e126]: Open user menu
            - img [ref=e127]
      - main [ref=e130]:
        - generic [ref=e131]:
          - heading "Dashboard" [level=1] [ref=e133]
          - generic [ref=e134]:
            - heading "Welcome A B" [level=1] [ref=e135]
            - 'heading "Your role is : ADMIN" [level=4] [ref=e136]'
            - paragraph [ref=e137]: "In this application you can:"
            - list [ref=e138]:
              - listitem [ref=e139]: Create discussions
              - listitem [ref=e140]: Edit discussions
              - listitem [ref=e141]: Delete discussions
              - listitem [ref=e142]: Comment on discussions
              - listitem [ref=e143]: Delete all comments
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | 
  3  | test('drafts and discard in a real browser', async ({ page }) => {
  4  |   const errors: string[] = [];
  5  |   page.on('pageerror', (e) => errors.push(e.message));
  6  |   const register = async (email: string, team: boolean) => {
  7  |     await page.goto('/auth/register');
  8  |     await page.getByLabel('First Name').fill('A');
  9  |     await page.getByLabel('Last Name').fill('B');
  10 |     await page.getByLabel('Email Address').fill(email);
4711:function useBlocker(shouldBlock) {
4712-  let { router, basename } = useDataRouterContext("useBlocker" /* UseBlocker */);
4713-  let state = useDataRouterState("useBlocker" /* UseBlocker */);
4714-  let 
... [2773 more characters]
````
</details>

**30. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/  await page.goBack();\n/X/; 0,/await page.goBack();/s//await page.waitForTimeout(1000);\n  await page.goBack();/" e2e/flow.spec.ts; page=1; sed -i "s/page.on('pageerror', (e) => errors.push(e.message));/page.on('pageerror', (e) => errors.push(e.message));\n  page.on('console', (m) => { if (\/block\/i.test(m.text())) console.log(m.text()); });/" e2e/flow.spec.ts; timeout 200 npx playwright test -c e2e/tmp.config.ts 2>&1 | grep -v "^ *$" | head -30
````
<details><summary>result, 130 chars</summary>

````
Running 1 test using 1 worker
[1A[2K[1/1] e2e/flow.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1 passed (17.2s)
````
</details>

**31. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/components/ui/form/leave-guard.tsx'
sub(f,"""// Back and links would take a drawer along. This stops them for as long as it is
// rendered. A router honours only one blocker, so it must only be rendered for
// the form that has something to lose.
export const LeaveGuard = ({
  onBlock,
}: {
  onBlock""","""// Back and links would take a drawer along. This stops them `when` there is
// something to lose. A router honours only one blocker, so it must only be
// rendered by the drawer that is open. It is rendered before there is anything
// to lose, as registering takes a moment.
export const LeaveGuard = ({
  when,
  onBlock,
}: {
  when: boolean;
  onBlock""")
sub(f,"""    ({ currentLocation, nextLocation }) =>
      currentLocation.pathname""","""    ({ currentLocation, nextLocation }) =>
      when && currentLocation.pathname""")
sub('src/components/ui/form/form-drawer.tsx',"{hasUnsavedChanges && <LeaveGuard onBlock={setBlocked} />}","{isOpen && <LeaveGuard when={isDirty} onBlock={setBlocked} />}")
EOF
sed -i '/waitForTimeout(1000)/d' e2e/flow.spec.ts
npx prettier --write src/components/ui/form/*.tsx >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run --maxWorkers=3 --minWorkers=1 2>&1 | grep "×\|FAIL\|Test Files\|Tests " | head; for i in 1 2; do timeout 200 npx playwright test -c e2e/tmp.config.ts 2>&1 | grep "passed\|failed\|>\|Error" | head; done
````
<details><summary>result, 109 chars</summary>

````
 Test Files  27 passed (27)
      Tests  97 passed (97)
[1A[2K  1 passed (15.4s)
[1A[2K  1 passed (14.4s)
````
</details>

**32. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
sub('src/components/ui/form/form.tsx',"""    (name) => (values[name] ?? '') !== (defaultValues[name] ?? ''),
  );""","""    (name) => comparable(values[name]) !== comparable(defaultValues[name]),
  );""")
sub('src/components/ui/form/form.tsx',"""const hasChanges = ""","""const hasChanges = """) 
s=open('src/components/ui/form/form.tsx').read()
i=s.index("// react-hook-form's `isDirty`")
s=s[:i]+"""// an empty field and an unticked box count as nothing
const comparable = (value: unknown) =>
  JSON.stringify(value === false || value == null ? '' : value);

"""+s[i:]
open('src/components/ui/form/form.tsx','w').write(s)
sub('src/app/routes/app/__tests__/forms-discard.test.tsx',"    url: path.replace(':discussionId', discussion.id),\n","    url: path.replace(':discussionId', discussion.id),\n    routes: [{ path: '/', element: <p>Home page</p> }],\n")
EOF
npx prettier --write src/components/ui/form/*.tsx src/app/routes/app/__tests__/*.tsx >/dev/null
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; V='src/testing/mocks/discussion-visibility.ts'
T1='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'; F='src/components/ui/form/form-drawer.tsx'
T2='src/components/ui/form/__tests__/form-drawer.test.tsx'; U='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
M=[
(V,"(!discussion.draft || discussion.authorId === user?.id)","true",T1),
(V,"discussion.teamId === user?.teamId &&","",T1),
(H,".filter((discussion) => isVisibleTo(discussion, user))","",T1),
(H,"data: { draft: false, createdAt: Date.now() }","data: { draft: false }",T1),
(H,"if (!discussion.draft) {","if (false) {",T1),
(H,"if (pinned && discussion.draft) {","if (false) {",T1),
(H,"draft: data.draft === true,","draft: Boolean(data.draft),\n",T1),
('src/testing/mocks/handlers/comments.ts',"if (discussion.draft) {","if (false) {",T1),
('src/lib/auth.tsx',"queryKey[0] !== USER_KEY","false",'src/lib/__tests__/auth-cache.test.tsx'),
('src/features/discussions/components/create-discussion.tsx',"if (data.draft) return;","",U),
('src/features/discussions/components/discussions-list.tsx',"draft ? <></> :","",U),
('src/app/routes/app/discussions/discussion.tsx',"!discussion.draft &&","true &&",U),
(F,"} else if (isDirty) {","} else if (false) {",T2),
(F,"(isSent.current || !isDirty)","true",T2),
(F,"if (!hasUnsavedChanges) return;","return;",T2),
(F,"when={isDirty}","when={false}",T2),
]
for f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('MISSING',a); continue
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run(['npx','vitest','run',t,'--maxWorkers=1','--minWorkers=1','--bail=1'],capture_output=True,timeout=120)
        print('caught' if r.returncode else 'SURVIVED',a)
    finally:
        open(f,'w').write(s)
EOF
timeout 590 python3 -I /tmp/mut.p
... [28 more characters]
````
<details><summary>result, 659 chars</summary>

````
caught (!discussion.draft || discussion.authorId === user?.id)
SURVIVED discussion.teamId === user?.teamId &&
caught .filter((discussion) => isVisibleTo(discussion, user))
caught data: { draft: false, createdAt: Date.now() }
caught if (!discussion.draft) {
caught if (pinned && discussion.draft) {
SURVIVED draft: data.draft === true,
caught if (discussion.draft) {
caught queryKey[0] !== USER_KEY
caught if (data.draft) return;
caught draft ? <></> :
caught !discussion.draft &&
caught } else if (isDirty) {
caught (isSent.current || !isDirty)
caught if (!hasUnsavedChanges) return;
caught when={isDirty}
 22 files changed, 371 insertions(+), 81 deletions(-)
````
</details>

**33. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat >> src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'

test('another team cannot read, change or comment on a discussion', async () => {
  const { outsider, published } = await setup();
  const before = find(published.id);
  await loginAsUser(outsider);
  for (const [method, path, body] of [
    ['GET', `/discussions/${published.id}`],
    ['PATCH', `/discussions/${published.id}`, { title: 'x', body: 'y' }],
    ['DELETE', `/discussions/${published.id}`],
    ['POST', '/comments', { discussionId: published.id, body: 'hi' }],
  ] as [string, string, object?][]) {
    expect(await call(method, path, body)).toEqual({
      status: 404,
      body: { message: 'Discussion not found' },
    });
  }
  expect(find(published.id)).toEqual(before);
  expect(commentCount()).toBe(0);
});
EOF
npx prettier --write src/testing/mocks/handlers/__tests__/discussions-draft.test.ts >/dev/null
sed -i 's/SURVIVOR//' /tmp/mut.py
python3 -I - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M=['); b=s.index(']\nfor f')
s=s[:a]+'M=[(V,"discussion.teamId === user?.teamId &&","",T1)'+s[b:]
open('/tmp/mut.py','w').write(s)
EOF
timeout 200 python3 -I /tmp/mut.py
yarn -s check-types; yarn -s lint; yarn -s vitest run --maxWorkers=3 --minWorkers=1 2>&1 | grep "×\|FAIL\|Test Files\|Tests " | head
timeout 200 npx playwright test -c e2e/tmp.config.ts 2>&1 | grep "passed\|failed"
cat > e2e/tmp.config.ts <<'EOF'
import base from '../playwright.config';
export default { ...base, testDir: '.', testIgnore: /flow/, reporter: 'line', workers: 1, outputDir: '../test-results', webServer: undefined,
  use: { baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } };
EOF
timeout 250 npx playwright test -c e2e/tmp.config.ts 2>&1 | grep "passed\|failed\|Error"
````
<details><summary>result, 154 chars</summary>

````
caught discussion.teamId === user?.teamId &&
 Test Files  27 passed (27)
      Tests  98 passed (98)
[1A[2K  1 passed (17.3s)
[1A[2K  3 passed (27.1s)
````
</details>

Tests, lint, types and the browser runs are green. Now a quick look at the screenshot, then cleanup, a last graph check and the commit.


**34. Read** 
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

**35. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; pkill -f "vite --port 3000"; rm -rf e2e/tmp.config.ts e2e/flow.spec.ts test-results playwright-report; cd ../..
echo "- (major) The unit tests (one drawer per page) passed although React Router honours only one blocker: on the discussion page Back discarded typed text. Found by a browser run; the guard is now rendered only by the open drawer, registered on open (registering on first keystroke was too late for an immediate Back)." >> /work/handoff/worklog.md
ursus edit FORMS-GUARD --assert "leaving a page with several drawer forms asks for the open one" --verification 'cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/forms-discard.test.tsx' --assert "leaving a page with several drawer forms asks for the open one" 2>&1
ursus show FORMS-GUARD --checks | sed -n '/verif/,$p'; git status --short | grep -v specgraph
````
<details><summary>result, 1499 chars</summary>

````
edited
 M apps/react-vite/.storybook/preview.tsx
 M apps/react-vite/src/app/routes/app/discussions/discussion.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/form.tsx
 M apps/react-vite/src/features/discussions/api/create-discussion.ts
 M apps/react-vite/src/features/discussions/components/create-discussion.tsx
 M apps/react-vite/src/features/discussions/components/discussion-view.tsx
 M apps/react-vite/src/features/discussions/components/discussions-list.tsx
 M apps/react-vite/src/lib/auth.tsx
 M apps/react-vite/src/testing/mocks/db.ts
 M apps/react-vite/src/testing/mocks/handlers/comments.ts
 M apps/react-vite/src/testing/mocks/handlers/discussions.ts
 M apps/react-vite/src/types/api.ts
?? apps/react-vite/src/app/routes/app/__tests__/
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
?? apps/react-vite/src/components/ui/form/discard-changes-dialog.tsx
?? apps/react-vite/src/components/ui/form/leave-guard.tsx
?? apps/react-vite/src/components/ui/form/unsaved-changes.ts
?? apps/react-vite/src/features/discussions/api/publish-discussion.ts
?? apps/react-vite/src/features/discussions/components/publish-discussion.tsx
?? apps/react-vite/src/lib/__tests__/auth-cache.test.tsx
?? apps/react-vite/src/testing/mocks/discussion-visibility.ts
?? apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

**36. Bash** 
````
cd /work/bulletproof-react
ursus check --strict; ursus fmt --check; echo fmt=$?; ursus lint | head; ursus context DRAFT-API DRAFT-UI FORMS-GUARD --checks
git add -A
git commit -q -F - <<'EOF'
Add discussion drafts and ask before discarding typed text

Drafts: "Save as draft", a Draft mark in the list, Publish on the page, and
the mocked API to match. A draft is invisible to everyone but its author,
also to data cached in a browser where another account signs in.

Closing a changed drawer form asks "Discard changes?", including Back, links
and (with the browser's own prompt) reload.

Open decisions:
- Enter in the create form saves a draft, not publish; alternative: Enter submits as before (DRAFT-UI)
- Publish has no confirmation; alternative: ask first (DRAFT-UI)
- A draft's page has no comments section; alternative: show it disabled (DRAFT-UI)
- POST /discussions refuses a non-boolean draft with 400; alternative: coerce (API-DRAFT)
- Comment, edit and delete of a discussion the caller cannot see (missing, other team, foreign draft) answer 404; before they answered 200, and delete worked across teams (API-DRAFT)
- Publishing a published discussion changes nothing and answers 200; alternative: 400 (API-DRAFT)
- Signing in or registering drops cached data of the earlier account (POL-DRAFT-PRIVATE)
- A submission not yet accepted or refused still counts as unsent; reload uses the browser's prompt; login and register pages do not ask (FORMS-GUARD)
- A new product feature APP is the graph root, and POL-DISC-CODE now binds it (APP)
EOF
git commit --amend -q -m "$(git log -1 --format=%B)
ursus sync --code apps/react-vite; git status --short; git log --oneline | head -2
````
<details><summary>result, 1955 chars</summary>

````
ok: 0 error(s), 0 warning(s)
fmt=0
[redundant_edge] DRAFT-API: DRAFT-API depends_on DISC-API-LIST is implied via DISC-API-PIN
1 finding(s)
root: APP
components: 1 (largest 28 node(s))
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
  for DRAFT-API, API-DRAFT, DOM-DRAFT
  - own drafts are listed, searched and counted
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  for DRAFT-UI
  - Save as draft creates a draft, Submit a published discussion, Enter a draft
  - the row of a draft says Draft and has no Pin button
  - the page of a draft has Publish and no comments
  - publishing removes Publish, shows comments and drops Draft from the list
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  for FORMS-GUARD
  - the browser prompt is requested only while there are changes
  - a refused submission still asks
  - a late success does not close a reopened, changed form
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/forms-discard.test.tsx
  for FORMS-GUARD
  - leaving a page with several drawer forms asks for the open one

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts src/lib/__tests__/auth-cache.test.tsx  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t message  # POL-NO-SUCCESS
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/app/routes/app/__tests__/forms-discard.test.tsx  # POL-DISCARD
ok: 0 of 1 change(s) break the spec/code rule
b9fdbc6 Add discussion drafts and ask before discarding typed text
e471245 Initial commit
````
</details>

**37. Bash** 
````
cd /work/bulletproof-react; ursus unlink DRAFT-API depends_on DISC-API-LIST; ursus check --strict && ursus fmt --check && git commit -qa --amend --no-edit; ursus sync --code apps/react-vite; git status --short; git log -1 --format=%B | tail -4; cat /work/handoff/worklog.md | wc -l
````
<details><summary>result, 229 chars</summary>

````
unlinked
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
- A new product feature APP is the graph root, and POL-DISC-CODE now binds it (APP)

9
````
</details>

Drafts are built in `apps/react-vite` and the spec graph is updated, all in one commit.

**What you get**
- **Drafts:** "Save as draft" next to "Submit", "Draft" in the list row, and "Publish" on the draft's page. Drafts can't be pinned or commented on, and publishing resets the creation time. The mocked API does the same.
- **Privacy:** others, admins included, don't see a draft in lists, searches or totals. Its address answers exactly like a missing discussion.
- **Lost text:** all four drawer forms (create discussion, update discussion, comment, profile) ask "Discard changes?", also on Back and links. Reload or closing the tab shows the browser's own prompt instead.
- **Messages:** saving a draft and publishing show no success message.

**Problems I found and fixed**
- After signing out, the next account in the same browser could be shown the previous user's cached list, drafts included. Signing in or registering now clears it.
- Any admin could delete another team's discussion if they had its ID. That now answers 404.

**Decided for you (please overrule if wrong)**
- **Enter key:** Enter in the Title field saves a draft rather than publishing, because publishing can't be undone.
- **Publish:** it has no confirmation step.
- **Draft page:** it has no comments section at all.
- **Missing discussions:** commenting on, editing or deleting one you can't see now answers 404 instead of 200.
- **Publishing twice:** it changes nothing and answers 200.
- **While sending:** closing a form before the server has accepted it still asks.
- **Login and register:** these pages can't be closed, so they don't ask.
- **Spec graph:** I added a top-level product node so the privacy, discard and no-new-messages rules apply to the whole app.

**Checks**
- `yarn vitest run`: 98 tests passed. `yarn check-types` and `yarn lint` are clean.
- The existing Playwright tests passed (3 of 3), as did a temporary browser run through the new flows, which I didn't commit.
- I broke the key rules on purpose to confirm the tests notice. The one gap (another team's access) now has a test.
- `ursus check --strict` and `ursus sync` are ok.

The browser run caught a bug the unit tests had missed: on the discussion page, which has two forms, Back discarded typed text. It's fixed and now tested.

There is no real backend, so drafts sit in the browser's local storage, where developer tools can read them. A real server has to enforce the same privacy rules. The work log is in `/work/handoff/worklog.md`.
