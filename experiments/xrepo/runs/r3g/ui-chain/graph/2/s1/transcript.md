# 2 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -3; git status --short; ls . specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 18541 chars</summary>

````
3450985 Initial commit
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose
... [16041 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 15870 chars</summary>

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
... [13370 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v '\.stories\.' ; cat package.json; cd src; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 27136 chars</summary>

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
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form.tsx
src/components/ui/form/index.ts
src/components/ui/form/input.tsx
src/components/ui/form/label.tsx
src/components/ui/form/select.tsx
src/components/ui/form/switch.tsx
src/components/ui/form/textarea.tsx
src/components/ui/link/index.ts
src/components/ui/link/link.tsx
src/components/ui/md-preview/index.ts
src/components/ui/md-preview
... [24636 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/*.ts features/discussions/components/*.tsx features/discussions/utils/* app/routes/app/discussions/*.tsx
````
<details><summary>result, 29516 chars</summary>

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
... [27016 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/drawer/{drawer,form-drawer}.tsx components/ui/dialog/{dialog,confirmation-dialog/confirmation-dialog}.tsx components/ui/form/form.tsx components/ui/form/form-drawer.tsx
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
import * as DrawerPrimitive from '@radix-ui/react-dialog';
import { Cross2Icon } from '@radix-ui/react-icons';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

const Drawer = DrawerPrimitive.Root;

const DrawerTrigger = DrawerPrimitive.Trigger;

const DrawerClose = DrawerPrimitive.Close;

const DrawerPortal = DrawerPrimitive.Portal;

const DrawerOverlay = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Overlay>,
  React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Overlay>
>(({ className, ...props }, ref) => (
  <DrawerPrimitive.Overlay
    className={cn(
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
    ref={ref}
  />
));
DrawerOverlay.displayName = DrawerPrimitive.Overlay.displayName;

const drawerVariants = cva(
  'fixed z-50 gap-4 bg-background p-6 shadow-lg transition ease-in-out data-[state=closed]:duration-300 data-[state=open]:duration-500 data-[state=open]:animate-in data-[state=closed]:animate-out',
  {
    variants: {
      side: {
        top: 'inset-x-0 top-0 border-b data-[state=closed]:slide-out-to-top data-[state=open]:slide-in-from-top',
        bottom:
          'inset-x-0 bottom-0 border-t data-[state=closed]:slide-out-to-bottom data-[state=open]:slide-in-from-bottom',
        left: 'inset-y-0 left-0 h-full w-3/4 border-r data-[state=closed]:slide-out-to-left data-[state=open]:slide-in-from-left sm:max-w-sm',
        right:
          'inset-y-0 right-0 h-full w-3/4 border-l data-[state=closed]:slide-out-to-right data-[state=open]:slide-in-from-right sm:max-w-sm',
      },
    },
    defaultVariants: {
      side: 'right',
    },
  },
);

type DrawerContentProps = React.ComponentPropsWithoutRef<
  typeof DrawerPrimitive.Content
> &
  VariantProps<typeof drawerVariants>;

const DrawerContent = React.forwardRef<
  React.ElementRef<typeof DrawerPrimitive.Content>,
  DrawerContentProps
>(({ side = 'right', className, children, ...props }, ref) => (
  <DrawerPortal>
    <DrawerOverlay />
    <DrawerPrimitive.Content
      ref={ref}
      className={cn(drawerVariants({ side }), className)}
      {...props}
    >
      {children}
      <DrawerPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outlin
... [7539 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/form.tsx | grep -v '^$' | sed -n '1,400p' | grep -v className
````
<details><summary>result, 9248 chars</summary>

````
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
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Overlay>
  <DialogPrimitive.Overlay
    ref={ref}
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
    )}
    {...props}
  />
));
DialogOverlay.displayName = DialogPrimitive.Overlay.displayName;
const DialogContent = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
  <DialogPortal>
    <DialogOverlay />
    <DialogPrimitive.Content
      ref={ref}
        'fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg',
      )}
      {...props}
    >
      {children}
      </DialogPrimitive.Close>
    </DialogPrimitive.Content>
  </DialogPortal>
));
DialogContent.displayName = DialogPrimitive.Content.displayName;
const DialogHeader = ({
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
      'flex flex-col space-y-1.5 text-center sm:text-left',
    )}
    {...props}
  />
);
DialogHeader.displayName = 'DialogHeader';
const DialogFooter = ({
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
      'flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2',
    )}
    {...props}
  />
);
DialogFooter.displayName = 'DialogFooter';
const DialogTitle = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Title>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Title>
  <DialogPrimitive.Title
    ref={ref}
      'text-lg font-semibold leading-none tracking-tight',
    )}
    {...props}
  />
));
Dialog
... [6748 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features; cat auth/components/*.tsx users/components/{update-profile,users-list,delete-user}.tsx comments/components/{comments,create-comment,comments-list}.tsx comments/api/create-comment.ts; cd ..; cat components/layouts/{dashboard,content,auth}-layout.tsx lib/api-client.ts
````
<details><summary>result, 26743 chars</summary>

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
... [24243 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/mocks/handlers/{users,teams,auth}.ts app/router.tsx app/routes/app/{dashboard,users,profile,root}.tsx; cat app/routes/app/discussions/__tests__/{discussions-pin.test.tsx,discussions-page.tsx}; cat testing/setup-tests.ts testing/data-generators.ts; cat ../e2e/tests/smoke.spec.ts; ursus show DISC DISC-PIN-UI DISC-API-WRITE --checks
````
<details><summary>result, 28519 chars</summary>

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
... [26019 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/auth.tsx src/components/ui/form/__tests__/form.test.tsx src/components/ui/drawer/__tests__/drawer.test.tsx src/components/ui/button/button.tsx src/app/provider.tsx; ls .storybook src/components/ui/form/*stor* ; cat .storybook/preview*; grep -rn "FormDrawer" src plopfile* generators 2>/dev/null | grep -v "^src/features"; cat src/app/routes/app/discussions/__tests__/discussion.test.tsx
````
<details><summary>result, 14315 chars</summary>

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
import { SubmitHandler } from 'react-hook-form';
import { z } from 'zod';

import { Butt
... [11815 more characters]
````
</details>

Design is settled: drafts in the mock API, a discard guard in the shared form drawer, and graph nodes for both. Writing the graph now, then the code.


**10. Bash** 
````
cd /work/bulletproof-react; grep -rn "type: 'success'" apps/react-vite/src; cat specgraph/graph.json | head -30; ursus show DISC POL-DISC-CODE | tail -20; ursus new --help; grep -n staleTime -B3 -A3 apps/react-vite/src/lib/react-query.ts
````
<details><summary>result, 5806 chars</summary>

````
apps/react-vite/src/components/ui/notifications/notification.stories.tsx:33:      type: 'success',
apps/react-vite/src/features/comments/components/delete-comment.tsx:21:          type: 'success',
apps/react-vite/src/features/comments/components/create-comment.tsx:23:          type: 'success',
apps/react-vite/src/features/discussions/components/update-discussion.tsx:25:          type: 'success',
apps/react-vite/src/features/discussions/components/delete-discussion.tsx:20:          type: 'success',
apps/react-vite/src/features/discussions/components/create-discussion.tsx:19:          type: 'success',
apps/react-vite/src/features/discussions/components/pin-discussion.tsx:16:    addNotification({ type: 'success', title });
apps/react-vite/src/features/users/components/delete-user.tsx:19:          type: 'success',
apps/react-vite/src/features/users/components/update-profile.tsx:20:          type: 'success',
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

A
... [3306 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react
set -e
U='cd apps/react-vite && yarn vitest run'
API="$U src/testing/mocks/handlers/__tests__/discussions-draft.test.ts"
UI="$U src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx"
GUARD="$U src/components/ui/form/__tests__/form-drawer.test.tsx"
FORMS="$U src/app/routes/app/discussions/__tests__/forms-discard.test.tsx"
SESS="$U src/lib/__tests__/auth-cache.test.tsx"

ursus new feature APP --title "Team discussion app" --text "The product: teams, discussions and comments (apps/react-vite)."
ursus link APP contains DISC
ursus new feature DRAFT --parent APP --title "Drafts" --text "Prepare a discussion before the team sees it."
ursus new feature FORMS --parent APP --title "Forms" --text "Entering data in the app."
ursus root APP
ursus link POL-DISC-CODE constrains APP
ursus unlink POL-DISC-CODE constrains DISC

ursus new policy POL-DRAFT-PRIVATE --severity hard --title "A draft is private to its author" \
 --text "Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it (totals, page counts, limits, badges), not in any other way, including data left in the browser for the next person who signs in. Every request by somebody else that names a draft's address or id, whatever it asks for, is answered and has the same effect as for a discussion that does not exist. This binds everything that reads, counts, lists or acts on discussions or what hangs on them, including what is added later." \
 --verification "$API" --assert "other admins and other teams get the same answers as for a missing id and change nothing" --assert "list, totals and page count leave out others' drafts" \
 --verification "$SESS" --assert "cached discussions are gone after logout, login and register"
ursus link POL-DRAFT-PRIVATE constrains APP

ursus new policy POL-FORM-DISCARD --severity hard --title "Typed text is not lost without asking" \
 --text "Nobody loses what they have typed. Whoever closes a form in which they have written or changed something is asked first, in a dialog 'Discard changes?' with the buttons 'Discard' and 'Keep editing'. A form without changes closes at once, and so does one that was sent. This holds for every form in the app that can be closed, including those added later, and for every way of closing it." \
 --verification "$GUARD" --assert "every way of closing a changed form asks; unchanged and sent forms close at once" \
 --verification "$FORMS" --assert "each closable form of the app asks"
ursus link POL-FORM-DISCARD constrains APP

ursus new policy POL-NO-SUCCESS-MSG --severity hard --title "No new messages that something has worked" \
 --text "Whatever is added from now on shows no message that something has worked. Messages about errors are fine. The one exception are the messages that these existing actions already show: creating a discussion with 'Submit', updating, deleting, pinning and unpinning a discussion,
... [5843 more characters]
````
<details><summary>result, 4996 chars</summary>

````
created nodes/features/APP.json
linked
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
APP is now the root
linked
unlinked
created nodes/policies/POL-DRAFT-PRIVATE.json
linked
created nodes/policies/POL-FORM-DISCARD.json
linked
created nodes/policies/POL-NO-SUCCESS-MSG.json
linked
created nodes/domains/DOM-DRAFT.json
created nodes/api_contracts/API-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
created nodes/behaviors/DRAFT-SESSION.json
created nodes/behaviors/FORM-GUARD.json
edited
edited
linked
edited
linked
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-PIN-UI, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-FORM-DISCARD, POL-NO-SUCCESS-MSG, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SESSION, FORM-GUARD
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN
DISC-API-WRITE	Create and edit requests cannot set the pinned state	via DOM-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN, DISC-API-WRITE
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	A draft is private to its author	binds 11 nodes
POL-FORM-DISCARD	Typed text is not lost without asking	binds 11 nodes
POL-NO-SUCCESS-MSG	No new messages that something has worked	binds 11 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging (in DISC, constrains API-DISC-LIST, constrains DISC-API-LIST, constrains DISC-EMPTY, constrains DISC-FRESH, constrains DISC-LINKS, constrains DISC-SEARCH, constrains DISC-SORT, de
... [2496 more characters]
````
</details>

Graph is in. Now the code: mock API first, then client.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
ursus edit DRAFT-UI --replace "pressing Enter in the create form does what it did before drafts had a button if that were 'Save as draft': it saves a draft, the choice that can be undone by publishing later." "pressing Enter in a field of the create form saves a draft, not a published discussion, because a draft can still be published and publishing cannot be taken back."
cat > /tmp/p.py <<'EOF'
import re
def sub(f, old, new, n=1):
    s=open(f).read()
    assert s.count(old)>=1, (f, old)
    s=s.replace(old,new,n)
    open(f,'w').write(s)
H='src/testing/mocks/handlers/'
open('src/testing/mocks/discussion-access.ts','w').write('''import { db } from './db';

type Viewer = { id: string; teamId: string } | null | undefined;

// a draft exists only for its author: whatever reads, counts or acts on
// discussions has to treat one of somebody else as not being there
export const isHiddenDraft = (
  discussion: { draft: boolean; authorId: string },
  viewer: Viewer,
) => discussion.draft && discussion.authorId !== viewer?.id;

export const findVisibleDiscussion = (id: string, viewer: Viewer) => {
  const discussion = db.discussion.findFirst({
    where: { id: { equals: id }, teamId: { equals: viewer?.teamId } },
  });
  return discussion && !isHiddenDraft(discussion, viewer) ? discussion : null;
};

// for writes that are not limited to the team: true for a draft the viewer
// must not know about, whichever team it is in
export const isDraftOutOfReach = (id: string, viewer: Viewer) => {
  const discussion = db.discussion.findFirst({ where: { id: { equals: id } } });
  return !!discussion?.draft && !findVisibleDiscussion(id, viewer);
};
''')
sub('src/testing/mocks/db.ts','    pinned: Boolean,\n','    pinned: Boolean,\n    draft: Boolean,\n')
sub('src/types/api.ts','  pinned: boolean;\n','  pinned: boolean;\n  draft: boolean;\n')
f=H+'discussions.ts'
sub(f,"import { db, persistDb } from '../db';\n","""import { db, persistDb } from '../db';
import {
  findVisibleDiscussion,
  isDraftOutOfReach,
  isHiddenDraft,
} from '../discussion-access';
""")
sub(f,"  body: string;\n};","  body: string;\n  draft?: boolean;\n};")
sub(f,"""    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {""","""    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {""")
sub(f,"""    if (discussion.pinned === pinned) {""","""    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {""")
sub(f,"""        .filter((discussion) => discussion.title""","""        .filter((discussion) => !isHiddenDraft(discussion, user))
        .filter((discussion) => discussion.title""")
s=open(f).read()
a=s.index("        const discussion = db.discussion.findFirst({\n          where: {\n            id")
b=s.index("        if (!discussion) {",a)
s=s[:a]+"        const 
... [16637 more characters]
````
<details><summary>result, 2682 chars</summary>

````
edited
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

 apps/react-vite/.storybook/preview.tsx             |  9 +--
 .../src/app/routes/app/discussions/discussion.tsx  | 20 +++---
 .../src/components/ui/form/form-drawer.tsx         | 56 +++++++++++++---
 .../src/components/ui/form/form.stories.tsx        |  3 +-
 apps/react-vite/src/components/ui/form/form.tsx    | 14 +++-
 .../comments/components/create-comment.tsx         |  1 +
 .../features/discussions/api/create-discussion.ts  |  2 +-
 .../discussions/components/create-discussion.tsx   | 46 +++++++++----
 .../discussions/components/discussion-view.tsx     |  4 +-
 .../discussions/components/discussions-list.tsx    | 12 ++--
 .../discussions/components/update-discussion.tsx   |  1 +
 .../features/users/components/update-profile.tsx   |  1 +
 apps/react-vite/src/index.css                      |  8 ++-
 apps/react-vite/src/lib/auth.tsx                   | 41 +++++++++++-
 apps/react-vite/src/testing/mocks/db.ts            |  1 +
 .../src/testing/mocks/handlers/comments.ts         | 15 +++++
 .../src/testing/mocks/handlers/discussions.ts      | 75 ++++++++++++++++++----
 apps/react-vite/src/types/api.ts                   |  1 +
 specgraph/graph.json                               | 61 ++++++++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |  2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |  2 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |  3 +-
 specgraph/nodes/domains/DOM-DISC-LIST.json        
... [182 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
git checkout src/index.css
python3 - <<'EOF'
f='src/features/discussions/components/discussions-list.tsx'
s=open(f).read().replace('draft ? null : <PinDiscussion','draft ? <></> : <PinDiscussion');open(f,'w').write(s)
EOF
echo "- prettier over \`src\` (no format script in the repo) also reformatted the untouched src/index.css; wanted only my files; reverted it. minor" >> /work/handoff/worklog.md
mkdir -p src/components/ui/form/__tests__
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import Axios from 'axios';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

// without the interceptors of the app's client, to see status and body
const http = Axios.create({
  baseURL: env.API_URL,
  validateStatus: () => true,
});

const byId = (id: string) =>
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
  const created = await http.post('/discussions', {
    title: 'Secret',
    body: 'Body',
    draft: true,
  });
  return {
    author,
    admin,
    member,
    outsider,
    published,
    draft: created.data,
  };
};

const list = async () => (await http.get('/discussions')).data;

const answer = ({ status, data }: { status: number; data: unknown }) => ({
  status,
  data,
});

const requestsFor = (id: string) => [
  () => http.get(`/discussions/${id}`),
  () => http.patch(`/discussions/${id}`, { title: 'Changed', body: 'x' }),
  () => http.put(`/discussions/${id}/publish`),
  () => http.put(`/discussions/${id}/pin`),
  () => http.delete(`/discussions/${id}/pin`),
  () => http.post('/comments', { discussionId: id, body: 'Hi' }),
  () => http.get(`/comments?discussionId=${id}`),
  () => http.delete(`/discussions/${id}`),
];

test('only draft: true makes a draft, and every answer says which it is', async () => {
  const { draft, published } = await setup();
  expect(draft.draft).toBe(true);

  for (const value of [undefined, false, 'true', 1]) {
    const { data } = await http.post('/discussions', {
      title: 'Other',
      body: 'b',
      draft: value,
    });
    expect(data.draft).toBe(false);
  }

  const { data } = await list();
  expect(data.find((d: any) => d.id === draft.id).draft).toBe(true);
  expect(data.find((d: any) => d.id === published.id).draft).toBe(false);
  expect((await http.get(`/discussions/${draft.id}`)).data.data.draft).toB
... [17772 more characters]
````
<details><summary>result, 3744 chars</summary>

````
Updated 1 path from the index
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
                [33mclass[39m=[32m"flex flex-col ga
... [1244 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run 2>&1 | grep -E "✓|✗|×|FAIL|Error:|AssertionError|Expected|Received|TestingLibrary" | grep -v "✓" | head -30
````
<details><summary>result, 737 chars</summary>

````
   × the answer to an earlier sending leaves a newly opened form 133ms
   × Submit publishes as before 1053ms
   × Enter in the create form saves a draft 1541ms
 FAIL  src/components/ui/form/__tests__/form-drawer.test.tsx > the answer to an earlier sending leaves a newly opened form
TestingLibraryElementError: Unable to find a label with the text of: Title
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit publishes as before
AssertionError: expected true to be false // Object.is equality
- Expected
+ Received
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Enter in the create form saves a draft
AssertionError: expected [ 'Secret', 'Public' ] to include 'SecretDraft'
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
def sub(f,a,b,n=1):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,n))
f='src/features/discussions/components/create-discussion.tsx'
sub(f,'''            {/* first of the two, so that Enter saves a draft */}''','''            {/* first of the two, so that Enter in a field saves a draft */}''')
s=open(f).read()
s=s.replace('''              name="draft"
''','')
s=s.replace('''              type="submit"
              size="sm"
              isLoading={isPending && !savingDraft}''','''              type="submit"
              name="publish"
              size="sm"
              isLoading={isPending && !savingDraft}''')
s=s.replace("const draft = submitter?.getAttribute('name') === 'draft';","// only 'Submit' publishes: in doubt the text stays private\n            const draft = submitter?.getAttribute('name') !== 'publish';")
open(f,'w').write(s)
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
sub(f,"const openCreateForm = async () => {","const openCreateForm = async () => {\n  // the mock database outlives a test\n  db.discussion.deleteMany({ where: { title: { equals: 'Secret' } } });")
f='src/lib/__tests__/auth-cache.test.tsx'
s=open(f).read().replace("test('registering forgets","// eslint-disable-next-line vitest/expect-expect -- asserted in run\ntest('registering forgets")
open(f,'w').write(s)
EOF
npx prettier --write src/features/discussions src/app >/dev/null; yarn vitest run form-drawer discussions-draft 2>&1 | grep -v "^ *\x1b\[3[36]m" | grep -E "×|FAIL|Error|Tests|body|role=|Edit|Open" | head -40
````
<details><summary>result, 3239 chars</summary>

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
... [739 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run form-drawer -t earlier 2>&1 | grep -E "❯ src|^ +[0-9]+\||\^" | head -20
````
<details><summary>result, 529 chars</summary>

````
 ❯ src/components/ui/form/__tests__/form-drawer.test.tsx  (15 tests | 1 failed | 14 skipped) 213ms
     68| const open = () =>
     69|   userEvent.click(screen.getByRole('button', { name: 'Open' }));
     70| const title = () => screen.getByLabelText<HTMLInputElement>('Title');
       |                            ^
     71| const type = (text = ' new') => userEvent.type(title(), text);
     72| const form = () => screen.queryByRole('dialog', { name: 'Edit' });
 ❯ src/components/ui/form/__tests__/form-drawer.test.tsx:203:10
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n '193,210p' src/components/ui/form/__tests__/form-drawer.test.tsx
````
<details><summary>result, 292 chars</summary>

````
  await setup();
  await type();
  await userEvent.click(button('Send'));
  await userEvent.click(screen.getAllByText('Close')[0]);
  await userEvent.click(button('Discard'));
  await open();
  await type(' again');

  act(() => finish(true));

  expect(title()).toHaveValue('Old again');
});
````
</details>

Debugging the last failing drawer test.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cp src/components/ui/form/form-drawer.tsx /tmp/fd; sed -i "s/    if (isDone \&\& wasSent.current) {/    console.log('EFF', isDone, wasSent.current, isOpen);\n    if (isDone \&\& wasSent.current) {/; s/        if (nextOpen) {/        console.log('OC', nextOpen, isChanged);\n        if (nextOpen) {/; s/        wasSent.current = true;/        console.log('SENT');\n        wasSent.current = true;/" src/components/ui/form/form-drawer.tsx; yarn vitest run form-drawer -t earlier 2>&1 | grep -E "^(EFF|OC|SENT)"; cp /tmp/fd src/components/ui/form/form-drawer.tsx
````
<details><summary>result, 104 chars</summary>

````
EFF false false false
OC true false
SENT
OC false true
OC true false
OC false false
EFF true false false
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/components/ui/form/form-drawer.tsx'
s=open(f).read()
def sub(a,b):
    global s; assert a in s,a; s=s.replace(a,b,1)
sub('  const wasSent = React.useRef(false);\n','''  const wasSent = React.useRef(false);
  // the same for rendering: the ref is for the effect, which must not run
  // while `isDone` still holds the answer to an earlier sending
  const [hasSent, setSent] = React.useState(false);
''')
sub('        wasSent.current = true;\n','        wasSent.current = true;\n        setSent(true);\n')
sub('          wasSent.current = false;\n','          wasSent.current = false;\n          setSent(false);\n')
sub('disabled={isSending}','disabled={isSending && hasSent}')
open(f,'w').write(s)
EOF
ursus edit FORM-GUARD --replace 'While it is being sent its fields are locked;' 'While it is being sent the fields of the form that sent it are locked;'
yarn vitest run 2>&1 | grep -E "×|FAIL|Tests|Test Files|TestingLibraryElementError|Assertion" | head; yarn -s check-types; yarn -s lint | tail; yarn -s build 2>&1 | tail -5; git status --short
````
<details><summary>result, 2653 chars</summary>

````
edited
 Test Files  27 passed (27)
      Tests  107 passed (107)
dist/assets/browser-RP7Pgrcz.js          50.29 kB │ gzip:  15.47 kB
dist/assets/discussion-CE_lfNYF.js       64.91 kB │ gzip:  22.04 kB
dist/assets/db-BtB-Gswo.js              466.26 kB │ gzip: 134.41 kB
dist/assets/index-Dkf7nC22.js           496.02 kB │ gzip: 159.08 kB
✓ built in 5.91s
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
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/app/routes/app/discussions/__tests__/forms-discard.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-dialog.tsx
?? src/components/ui/form/form-guard.ts
?? src/components/ui/form/leave-guard.tsx
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/auth-cache.test.tsx
?? src/testing/mocks/discussion-access.ts
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? ../../specgraph/nodes/api_contracts/API-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-SESSION.json
?? ../../specgraph/nodes/behaviors/DRAFT-UI.json
?? ../../specgraph/nodes/behaviors/FORM-GUARD.json
?? ../../specgraph/nodes/domains/DOM-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/features/FORMS.json
?? ../../specgrap
... [153 more characters]
````
</details>

All 107 tests, types, lint and build pass. jsdom doesn't behave like a browser on form submitters and nested dialogs, so I'm checking in real Chromium next.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts .env* e2e/tests/auth.setup.ts; which playwright; ls node_modules/.bin/playwright; playwright --version
````
<details><summary>result, 3647 chars</summary>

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
  await page.getByLabel('Last 
... [1147 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir -p e2e/zz_tmp
cat > zz.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
export default defineConfig({
  testDir: './e2e', workers: 1, timeout: 60000, reporter: 'list',
  use: { baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    { name: 'c', testMatch: /(smoke|drafts)\.spec\.ts/, use: { storageState: 'e2e/.auth/user.json' }, dependencies: ['setup'] },
  ],
  webServer: { command: 'yarn dev --port 3000', port: 3000, timeout: 60000 },
});
EOF
cat > e2e/zz_tmp/drafts.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';
test('drafts and discard', async ({ page }) => {
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');
  const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
  const q = page.getByRole('dialog', { name: 'Discard changes?' });
  const form = page.getByRole('dialog', { name: 'Create Discussion' });
  await open();
  await page.getByLabel('Title').fill('Secret');
  await page.getByLabel('Body').fill('text');
  for (const way of ['Escape', 'outside', 'Close', 'back']) {
    if (way === 'Escape') await page.keyboard.press('Escape');
    if (way === 'outside') await page.mouse.click(20, 300);
    if (way === 'Close') await form.getByRole('button', { name: 'Close' }).first().click();
    if (way === 'back') await page.goBack();
    await expect(q).toBeVisible();
    await expect(q.getByRole('button', { name: 'Keep editing' })).toBeFocused();
    await q.getByRole('button', { name: 'Keep editing' }).click();
    await expect(q).toBeHidden();
    await expect(page.getByLabel('Title')).toHaveValue('Secret');
    await expect(page).toHaveURL('/app/discussions');
  }
  // forward navigation after a blocked back keeps history intact
  await page.getByLabel('Title').press('Enter');
  await expect(form).toBeHidden();
  const row = page.getByRole('row', { name: /Secret/ });
  await expect(row.getByText('Draft', { exact: true })).toBeVisible();
  await expect(page.getByText('Discussion Created')).toHaveCount(0);
  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Publish' })).toHaveCount(0);

  // discard closes everything and leaves the page usable
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('abc');
  await page.keyboard.press('Escape');
  await q.getByRole('button', { name: 'Discard' }).click();
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await expect(page.getByLabel('Body')).toHaveValue('');
  await p
... [502 more characters]
````
<details><summary>result, 2270 chars</summary>

````
Running 3 tests using 1 worker

[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.7s)
  ✓  2 [c] › e2e/tests/smoke.spec.ts:7:1 › smoke (15.5s)
  ✘  3 [c] › e2e/zz_tmp/drafts.spec.ts:2:1 › drafts and discard (8.1s)


  1) [c] › e2e/zz_tmp/drafts.spec.ts:2:1 › drafts and discard ──────────────────────────────────────

    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeFocused[2m([22m[2m)[22m failed

    Locator:  getByRole('dialog', { name: 'Discard changes?' }).getByRole('button', { name: 'Keep editing' })
    Expected: focused
    Received: inactive
    Timeout:  5000ms

    Call log:
    [2m  - Expect "toBeFocused" with timeout 5000ms[22m
    [2m  - waiting for getByRole('dialog', { name: 'Discard changes?' }).getByRole('button', { name: 'Keep editing' })[22m
    [2m    9 × locator resolved to <button type="button" class="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2">…</button>[22m
    [2m      - unexpected value "inactive"[22m


      16 |     if (way === 'back') await page.goBack();
      17 |     await expect(q).toBeVisible();
    > 18 |     await expect(q.getByRole('button', { name: 'Keep editing' })).toBeFocused();
         |                                                                   ^
      19 |     await q.getByRole('button', { name: 'Keep editing' }).click();
      20 |     await expect(q).toBeHidden();
      21 |     await expect(page.getByLabel('Title')).toHaveValue('Secret');
        at /work/bulletproof-react/apps/react-vite/e2e/zz_tmp/drafts.spec.ts:18:67

    Error Context: test-results/zz_tmp-drafts-drafts-and-discard-c/error-context.md

  1 failed
    [c] › e2e/zz_tmp/drafts.spec.ts:2:1 › drafts and discard ───────────────────────────────────────
  2 passed (31.2s)
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/toBeFocused();/toBeFocused();\n    console.log('ok', way);/; s/for (const way of \['Escape'/for (const way of ['Escape'/; s/if (way === 'Escape') await page.keyboard.press('Escape');/console.log('try', way, await page.evaluate(() => document.activeElement?.outerHTML.slice(0, 60)));\n    if (way === 'Escape') await page.keyboard.press('Escape');/" e2e/zz_tmp/drafts.spec.ts; node_modules/.bin/playwright test -c zz.config.ts drafts 2>&1 | grep -E "^(try|ok)|✓|✘|Error|Received"
````
<details><summary>result, 493 chars</summary>

````
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.4s)
try Escape <textarea class="flex min-h-[60px] w-full rounded-md border 
ok Escape
try outside <body data-scroll-locked="1" style="pointer-events: none;"><
  ✘  2 [c] › e2e/zz_tmp/drafts.spec.ts:2:1 › drafts and discard (8.6s)
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeFocused[2m([22m[2m)[22m failed
    Received: inactive
    Error Context: test-results/zz_tmp-drafts-drafts-and-discard-c/error-context.md
````
</details>

In real Chromium, focus drops to the page after "Keep editing". Fixing that so it returns to the field.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/components/ui/form/discard-dialog.tsx'
s=open(f).read()
def sub(a,b):
    global s; assert a in s,a; s=s.replace(a,b,1)
sub("import { Button }","import * as React from 'react';\n\nimport { Button }")
sub('''}: DiscardDialogProps) => (
  <Dialog open={isOpen} onOpenChange={(open) => !open && onKeepEditing()}>
    <DialogContent className="sm:max-w-[425px]" aria-describedby={undefined}>''','''}: DiscardDialogProps) => {
  // without a trigger the dialog does not know where the focus came from
  const focusedBefore = React.useRef<HTMLElement | null>(null);

  return (
    <Dialog open={isOpen} onOpenChange={(open) => !open && onKeepEditing()}>
      <DialogContent
        className="sm:max-w-[425px]"
        aria-describedby={undefined}
        onOpenAutoFocus={() => {
          focusedBefore.current = document.activeElement as HTMLElement;
        }}
        onCloseAutoFocus={(event) => {
          event.preventDefault();
          focusedBefore.current?.focus();
        }}
      >''')
sub('''    </DialogContent>
  </Dialog>
);''','''      </DialogContent>
    </Dialog>
  );
};''')
open(f,'w').write(s)
EOF
npx prettier --write src/components/ui/form/discard-dialog.tsx >/dev/null; node_modules/.bin/playwright test -c zz.config.ts drafts 2>&1 | grep -E "^(try|ok)|✓|✘|Error|Received|^ +>"
````
<details><summary>result, 585 chars</summary>

````
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.7s)
try Escape <textarea class="flex min-h-[60px] w-full rounded-md border 
ok Escape
try outside <textarea class="flex min-h-[60px] w-full rounded-md border 
  ✘  2 [c] › e2e/zz_tmp/drafts.spec.ts:2:1 › drafts and discard (8.1s)
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeFocused[2m([22m[2m)[22m failed
    Received: inactive
    > 19 |     await expect(q.getByRole('button', { name: 'Keep editing' })).toBeFocused();
    Error Context: test-results/zz_tmp-drafts-drafts-and-discard-c/error-context.md
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/components/ui/form/form-drawer.tsx'
s=open(f).read()
a='<DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">'
assert a in s
s=s.replace(a,'''<DrawerContent
        className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]"
        // or the click would take the focus away from the question it raises
        onPointerDownOutside={(event) =>
          event.detail.originalEvent.preventDefault()
        }
      >''')
open(f,'w').write(s)
EOF
node_modules/.bin/playwright test -c zz.config.ts drafts 2>&1 | grep -E "^(try|ok)|✓|✘|Error|Received|^ +>|Locator"
````
<details><summary>result, 462 chars</summary>

````
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.6s)
try Escape <textarea class="flex min-h-[60px] w-full rounded-md border 
ok Escape
try outside <textarea class="flex min-h-[60px] w-full rounded-md border 
ok outside
try Close <textarea class="flex min-h-[60px] w-full rounded-md border 
ok Close
try back <button class="inline-flex items-center justify-center white
ok back
  ✓  2 [c] › e2e/zz_tmp/drafts.spec.ts:2:1 › drafts and discard (12.3s)
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
rm -rf zz.config.ts e2e/zz_tmp e2e/.auth test-results playwright-report
python3 - <<'EOF'
f='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(f).read()
a="test('leaving the page asks first'"
s=s.replace(a,'''test('Keep editing returns to the field', async () => {
  await setup();
  await type();
  await userEvent.keyboard('{Escape}');

  await userEvent.click(button('Keep editing'));

  await waitFor(() => expect(title()).toHaveFocus());
});

'''+a)
open(f,'w').write(s)
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/'
D='src/features/discussions/'
F='src/components/ui/form/'
M=[
(H+'handlers/discussions.ts','.filter((discussion) => !isHiddenDraft(discussion, user))','','discussions-draft.test.ts'),
(H+'discussion-access.ts','return discussion && !isHiddenDraft(discussion, viewer) ? discussion : null;','return discussion;','discussions-draft.test.ts'),
(H+'discussion-access.ts','return !!discussion?.draft && !findVisibleDiscussion(id, viewer);','return false;','discussions-draft.test.ts'),
(H+'handlers/discussions.ts','if (pinned && discussion.draft) {','if (false) {','discussions-draft.test.ts'),
(H+'handlers/discussions.ts',"data: { draft: false, createdAt: Date.now() },","data: { draft: false },",'discussions-draft.test.ts'),
(H+'handlers/discussions.ts',"if (!discussion.draft) {","if (false) {",'discussions-draft.test.ts'),
(H+'handlers/comments.ts','if (discussion.draft) {','if (false) {','discussions-draft.test.ts'),
(D+'components/discussions-list.tsx','draft ? <></> :','false ? <></> :','discussions-draft.test.tsx'),
(D+'components/create-discussion.tsx','if (data.draft) return;','','discussions-draft.test.tsx'),
('src/app/routes/app/discussions/discussion.tsx','{!discussion.draft && (','{true && (','discussions-draft.test.tsx'),
('src/lib/auth.tsx','      forgetLoadedData(queryClient);\n','','auth-cache'),
(F+'form-drawer.tsx','} else if (isChanged) {','} else if (false) {','form-drawer'),
(F+'form-drawer.tsx','{isChanged && <LeaveGuard onDiscard={discard} />}','','form-drawer'),
(F+'form-drawer.tsx','isDone && wasSent.current','isDone','form-drawer'),
(F+'form-drawer.tsx','disabled={isSending && hasSent}','disabled={false}','form-drawer'),
(F+'discard-dialog.tsx','focusedBefore.current?.focus();','','form-drawer'),
(F+'form.tsx','guard?.setChanged(isDirty);','guard?.setChanged(false);','forms-discard'),
]
for f,a,b,t in M:
    o=open(f).read(); assert a in o,(f,a)
    open(f,'w').write(o.replace(a,b,1))
    r=subprocess.run(['yarn','vitest','run',t],capture_output=True)
    open(f,'w').write(o)
    print('caught' if r.returncode else 'MISSED', f.split('/')[-1], a[:50].strip())
EOF
python3 /tmp/mut.py; git status --short | grep -v specgraph | wc -l
````

**26. Bash** 
````
cd /work/bulletproof-react; ursus edit FORM-GUARD --replace "'Keep editing' (also Escape) returns to the unchanged form and address" "'Keep editing' (also Escape) returns to the unchanged form, the focused field and the address"; ursus edit FORM-GUARD --assert "Keep editing returns the focus to the field"; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD; ursus context DRAFT-API DRAFT-UI DRAFT-SESSION FORM-GUARD | head -c 3000 >/dev/null; cd apps/react-vite; yarn vitest run 2>&1 | grep -E "Tests |Test Files|×"; yarn -s check-types; echo types $?; yarn -s lint; echo lint $?
````
<details><summary>result, 964 chars</summary>

````
caught discussions.ts .filter((discussion) => !isHiddenDraft(discussion,
caught discussion-access.ts return discussion && !isHiddenDraft(discussion, vi
caught discussion-access.ts return !!discussion?.draft && !findVisibleDiscussi
caught discussions.ts if (pinned && discussion.draft) {
caught discussions.ts data: { draft: false, createdAt: Date.now() },
caught discussions.ts if (!discussion.draft) {
caught comments.ts if (discussion.draft) {
caught discussions-list.tsx draft ? <></> :
caught create-discussion.tsx if (data.draft) return;
caught discussion.tsx {!discussion.draft && (
caught auth.tsx forgetLoadedData(queryClient);
caught form-drawer.tsx } else if (isChanged) {
caught form-drawer.tsx {isChanged && <LeaveGuard onDiscard={discard} />}
caught form-drawer.tsx isDone && wasSent.current
caught form-drawer.tsx disabled={isSending && hasSent}
caught discard-dialog.tsx focusedBefore.current?.focus();
caught form.tsx guard?.setChanged(isDirty);
28
````
</details>
<details><summary>result, 2035 chars</summary>

````
edited
error: the node has 2 checks: put --verification COMMAND before the asserts, with the one they belong to:
  cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/forms-discard.test.tsx
ok: 0 error(s), 0 warning(s)
0
Changed: DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-PIN-UI, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-FORM-DISCARD, POL-NO-SUCCESS-MSG, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SESSION, FORM-GUARD
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN
DISC-API-WRITE	Create and edit requests cannot set the pinned state	via DOM-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN, DISC-API-WRITE
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	A draft is private to its author	binds 11 nodes
POL-FORM-DISCARD	Typed text is not lost without asking	binds 11 nodes
POL-NO-SUCCESS-MSG	No new messages that something has worked	binds 11 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 Test Files  27 passed (27)
      Tests  108 passed (108)
types 0
lint 0
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react
G='cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx'
ursus edit FORM-GUARD --verification "$G" --assert "Keep editing returns the focus to the field"
ursus show FORM-GUARD --checks
cat >> /work/handoff/worklog.md <<'EOF'
- `ursus edit FORM-GUARD --assert ...` on a node with two checks was refused and asked for `--verification` first; clear message, redid it. minor
- jsdom/userEvent submits on Enter without a `submitter` (buttons linked by `form=` are ignored), unlike browsers; made only an explicit 'Submit' publish. minor
- The mswjs mock database is not emptied between tests of one file (`resetDb` clears localStorage only); a draft test saw an earlier test's record. Cleared by title in the test. minor
- Focus and outside-click behaviour of the nested discard dialog was wrong in Chromium while all jsdom tests passed; found with a temporary Playwright script, fixed. major
EOF
ursus check --strict && git add -A && git status --short | head -50 && git commit -q -F - <<'EOF'
Add private discussion drafts and ask before discarding typed text

Drafts: "Save as draft" and "Publish", `draft` on discussions,
PUT /discussions/:id/publish. A draft is visible to its author only.
Loaded data is dropped on login, logout and registration.

Forms: a changed form in a drawer asks "Discard changes?" before it is
closed or left.

Open decisions:
- Enter in the create form saves a draft; alternative: publish as before (DRAFT-UI)
- Publish asks no confirmation; alternative: confirm dialog (DRAFT-UI)
- Publishing a published discussion is 200 and changes nothing; alternative: 400 (DOM-DRAFT)
- Editing a draft neither publishes nor re-dates it (DOM-DRAFT)
- A draft page has no comments section; alternative: show it empty (DRAFT-UI)
- POST /comments for a missing or invisible discussion (also another team's) is now 404; before it stored the comment. Needed so a draft answers like a missing id (API-DRAFT)
- PATCH and DELETE of another's draft answer like a missing id today (200, null) (POL-DRAFT-PRIVATE, API-DRAFT)
- Loaded data is dropped on sign-in and sign-out (DRAFT-SESSION)
- Leaving the page inside the app asks too; reload and tab close raise the browser's warning (FORM-GUARD)
- Fields are locked while their form is being sent (FORM-GUARD)
- The existing success messages stay, also when they appear for a draft (update, delete) (POL-NO-SUCCESS-MSG)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/.storybook; git status --short; git log --oneline | head -2
````
<details><summary>result, 3468 chars</summary>

````
edited
# FORM-GUARD [behavior]: Closing a changed form asks first

cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  - Close, X, Escape and outside click ask when changed, not when unchanged or restored
  - Keep editing keeps the text, Discard empties it
  - back navigation asks and reload warns
  - accepted closes, refused keeps, locked while sending, earlier answer does not close a new form
  - Keep editing returns the focus to the field
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/forms-discard.test.tsx
  - create and update discussion, create comment and update profile ask
ok: 0 error(s), 0 warning(s)
M  apps/react-vite/.storybook/preview.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/forms-discard.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
A  apps/react-vite/src/components/ui/form/discard-dialog.tsx
M  apps/react-vite/src/components/ui/form/form-drawer.tsx
A  apps/react-vite/src/components/ui/form/form-guard.ts
M  apps/react-vite/src/components/ui/form/form.stories.tsx
M  apps/react-vite/src/components/ui/form/form.tsx
A  apps/react-vite/src/components/ui/form/leave-guard.tsx
M  apps/react-vite/src/features/comments/components/create-comment.tsx
M  apps/react-vite/src/features/discussions/api/create-discussion.ts
A  apps/react-vite/src/features/discussions/api/publish-discussion.ts
M  apps/react-vite/src/features/discussions/components/create-discussion.tsx
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/discussions/components/publish-discussion.tsx
M  apps/react-vite/src/features/discussions/components/update-discussion.tsx
M  apps/react-vite/src/features/users/components/update-profile.tsx
A  apps/react-vite/src/lib/__tests__/auth-cache.test.tsx
M  apps/react-vite/src/lib/auth.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/discussion-access.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json

... [968 more characters]
````
</details>

Drafts and the "Discard changes?" prompt are built in `apps/react-vite`, and the code and spec graph are committed together as one commit (`34042d8`).

**What you get**
- **Drafts:** "Save as draft" next to "Submit", "Draft" in the list row, and "Publish" on the draft's page. The mock API takes `draft: true` and `PUT /discussions/:id/publish`, and returns 400 for pinning or commenting on a draft.
- **Privacy:** only the author sees a draft, including in totals and page counts. Anyone else using its address gets the same answer as for a missing discussion. Loaded data is also cleared on sign-in, sign-out and registration, so the next person on the same browser doesn't see it.
- **Lost text:** all four drawer forms (create discussion, edit discussion, comment, profile) ask before closing with changes, including on browser back. Reload and tab close show the browser's own warning.
- **Messages:** saving a draft and publishing show no success message.

**Decisions I made for you (please overrule any)**
- Pressing Enter in the create form now **saves a draft**; before, it published. Publishing can't be undone, so only "Submit" publishes.
- Publish asks no confirmation, and a draft page has no comments section.
- Commenting on a discussion that doesn't exist, or belongs to another team, now returns 404. Before, the comment was stored, and drafts couldn't look "missing" without this.
- Form fields are locked while the form is being sent.
- Editing or deleting a draft still shows the existing "Discussion Updated" and "Deleted" messages.

**Checks**
- Vitest: 108 of 108 pass.
- Type check, lint and `ursus check --strict` pass, and `ursus sync` is ok. The build passed before my last two focus fixes.
- I broke 17 key behaviours on purpose, one at a time, and the tests caught every one.
- In real Chromium, the existing smoke test and a temporary drafts script passed. That run found two focus bugs in the discard dialog that the other tests had missed; both are fixed.

**Limits and an existing problem**
- Privacy is only enforced by the mock API, so a real backend has to apply the same rules.
- If someone else signs in from a second tab, a tab already open keeps what it had loaded.
- The browser's history may keep a draft page's title.
- **Not fixed, outside this request:** an admin can delete another team's published discussion by its ID. Drafts are protected from this, and I'd fix the rest next.

The work log is in `/work/handoff/worklog.md`.
