# 2 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls . specgraph specgraph/* .claude/skills /work/handoff /opt/ursus/docs apps/react-vite | head -150; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 6508 chars</summary>

````
95717e0 Initial commit
specgraph/graph.json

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
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a depen
... [4008 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md; ursus context --outline
````
<details><summary>result, 14341 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it; then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the required flags of the type (listed at the end of `ursus new --help`). `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing the file afterwards. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`
... [11841 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; find features testing app components lib utils types hooks -type f | sort; cat ../package.json | head -30; cat testing/mocks/handlers/discussions.ts testing/mocks/handlers/comments.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 24057 chars</summary>

````
app/index.tsx
app/provider.tsx
app/router.tsx
app/routes/app/dashboard.tsx
app/routes/app/discussions/__tests__/discussion.test.tsx
app/routes/app/discussions/__tests__/discussions-empty.test.tsx
app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
app/routes/app/discussions/__tests__/discussions-links.test.tsx
app/routes/app/discussions/__tests__/discussions-page.tsx
app/routes/app/discussions/__tests__/discussions-pin.test.tsx
app/routes/app/discussions/__tests__/discussions-search.test.tsx
app/routes/app/discussions/__tests__/discussions-sort.test.tsx
app/routes/app/discussions/__tests__/discussions.test.tsx
app/routes/app/discussions/discussion.tsx
app/routes/app/discussions/discussions.tsx
app/routes/app/profile.tsx
app/routes/app/root.tsx
app/routes/app/users.tsx
app/routes/auth/login.tsx
app/routes/auth/register.tsx
app/routes/landing.tsx
app/routes/not-found.tsx
components/errors/main.tsx
components/layouts/auth-layout.tsx
components/layouts/content-layout.tsx
components/layouts/dashboard-layout.tsx
components/layouts/index.ts
components/seo/__tests__/head.test.tsx
components/seo/head.tsx
components/seo/index.ts
components/ui/button/button.stories.tsx
components/ui/button/button.tsx
components/ui/button/index.ts
components/ui/dialog/__tests__/dialog.test.tsx
components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
components/ui/dialog/confirmation-dialog/index.ts
components/ui/dialog/dialog.stories.tsx
components/ui/dialog/dialog.tsx
components/ui/dialog/index.ts
components/ui/drawer/__tests__/drawer.test.tsx
components/ui/drawer/drawer.stories.tsx
components/ui/drawer/drawer.tsx
components/ui/drawer/index.ts
components/ui/dropdown/dropdown.stories.tsx
components/ui/dropdown/dropdown.tsx
components/ui/dropdown/index.ts
components/ui/form/__tests__/form.test.tsx
components/ui/form/error.tsx
components/ui/form/field-wrapper.tsx
components/ui/form/form-drawer.tsx
components/ui/form/form.stories.tsx
components/ui/form/form.tsx
components/ui/form/index.ts
components/ui/form/input.tsx
components/ui/form/label.tsx
components/ui/form/select.tsx
components/ui/form/switch.tsx
components/ui/form/textarea.tsx
components/ui/link/index.ts
components/ui/link/link.stories.tsx
components/ui/link/link.tsx
components/ui/md-preview/index.ts
components/ui/md-preview/md-preview.stories.tsx
components/
... [21557 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ls specgraph/nodes/*; ursus context API-DISC-LIST DISC-PIN-UI DISC-API-WRITE DISC-API-LIST DISC-FRESH; cat /opt/ursus/docs/node-types.md | head -90
````
<details><summary>result, 17473 chars</summary>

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
    }
  ]
}
specgraph/nodes/api_contracts:
API-DISC-LIST.json
API-DISC-PIN.json

specgraph/nodes/behaviors:
DISC-API-LIST.json
DISC-API-PIN.json
DISC-API-WRITE.json
DISC-EMPTY.json
DISC-FRESH.json
DISC-LINK-LOGIN.json
DISC-LINKS.json
DISC-PIN-UI.json
DISC-SEARCH.json
DISC-SORT.json

specgraph/nodes/decisions:
DEC-DISC-URL.json

specgraph/nodes/domains
... [14973 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/*.ts features/discussions/components/*.tsx app/routes/app/discussions/discussion.tsx app/routes/app/discussions/discussions.tsx
````
<details><summary>result, 28459 chars</summary>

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
... [25959 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/users/components/update-profile.tsx features/comments/components/{create-comment,comments}.tsx features/comments/api/create-comment.ts features/auth/components/login-form.tsx hooks/use-disclosure.ts
````
<details><summary>result, 24977 chars</summary>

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

  React.useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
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
          <div>{children}</div>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {submitButton}
        </DrawerFooter>
      </DrawerContent>
    </Drawer>
  );
};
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
      <Con
... [22477 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/data-generators.ts app/router.tsx components/layouts/dashboard-layout.tsx lib/api-client.ts lib/react-query.ts app/routes/app/discussions/__tests__/{discussions-page,discussions-pin.test}.tsx; cat app/routes/app/{users,profile,dashboard}.tsx testing/mocks/handlers/users.ts testing/mocks/handlers/teams.ts
````
<details><summary>result, 27968 chars</summary>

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
... [25468 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/auth.tsx testing/mocks/handlers/auth.ts app/routes/app/root.tsx app/provider.tsx components/ui/form/form.stories.tsx components/ui/form/__tests__/form.test.tsx components/ui/drawer/__tests__/drawer.test.tsx; ls ../.storybook; grep -rn "type: 'success'\|FormDrawer\|useLogout\|<Form$\|<Form " --include=*.tsx --include=*.ts . | grep -v __tests__; cat testing/mocks/handlers/__tests__/discussions-write.test.ts; ls ../node_modules/react-query-auth/dist; cat ../node_modules/react-query-auth/dist/*.mjs | head -80
````
<details><summary>result, 21150 chars</summary>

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
import Cookies from 'js-cookie';
import { HttpResponse, http } from 'msw';

import { env
... [18650 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; cat policies/*.json behaviors/DISC-API-PIN.json features/DISC.json; ursus new --help | tail -30; ursus new policy --help | head -40; ursus root --help; cat /work/bulletproof-react/apps/react-vite/.storybook/preview.tsx
````
<details><summary>result, 7556 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-DISC-CODE",
  "type": "policy",
  "title": "Codebase conventions for the discussions work",
  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
  "severity": "hard",
  "verification": [
    "cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"
  ],
  "links": {
    "constrains": [
      "DISC"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC-API-PIN",
  "type": "behavior",
  "title": "Pin API enforces the admin rule and the limit of 3",
  "expectation": "When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "admin pins and unpins and GET reflects it",
        "fourth pin is 400 with `You can pin at most 3 discussions` and stays unpinned",
        "re-pinning with 3 pinned succeeds",
        "after unpinning or deleting one a new pin succeeds",
        "another team's pins do not count",
        "USER gets 403 for both met
... [5056 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/g.sh <<'EOF'
set -e
T=src/app/routes/app/discussions/__tests__
H=src/testing/mocks/handlers/__tests__
V() { echo "cd apps/react-vite && yarn vitest run $*"; }
ursus new feature APP --title "Bulletproof React app" --description "The team discussion app in apps/react-vite, including the mocked API that stands in for the backend." --link contains:DISC
ursus root APP
ursus new feature DRAFT --title "Discussion drafts" --parent APP --description "Preparing a discussion privately and publishing it to the team."
ursus new feature FORMS --title "Forms keep typed text" --parent APP --description "Closing a form never loses typed text without asking."
ursus new policy POL-DRAFT-PRIVATE --title "A draft is known to its author only" --severity hard --parent APP --link constrains:APP \
 --statement "Until a discussion is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it (totals, page counts, limits), not in any other way. This binds every request, page, message and feature, those added later too. Whoever uses a draft's address or id without being its author gets the same answer (status and body) as for a discussion that does not exist. What a signed-in user has loaded is discarded when the user signs out or another user signs in or registers in the same tab." \
 --verification "$(V $H/discussions-draft.test.ts src/app/routes/app/discussions/__tests__/draft-session.test.tsx)" \
 --assert "list data, total and totalPages leave out other people's drafts, for another admin too" \
 --assert "get, edit, delete, publish, pin, unpin and comment on somebody else's draft answer exactly as for a missing id and change nothing" \
 --assert "after sign out, sign in or registration nothing loaded by the previous user is still cached"
ursus new policy POL-NO-SUCCESS --title "Nothing new announces its success" --severity hard --parent APP --link constrains:APP \
 --statement "Whatever is added from now on shows no message that something has worked. Messages about errors are fine. The only exceptions are the messages the app already had, each for the one action it had it for: 'Discussion Created' (for Submit in the create form only, not for saving a draft), 'Discussion Updated', 'Discussion Deleted', 'Discussion Pinned', 'Discussion Unpinned', 'Comment Created', 'Comment Deleted', 'Profile Updated' and 'User Deleted'." \
 --verification "$(V $T/drafts.test.tsx)" --assert "saving a draft and publishing raise no notification"
ursus new policy POL-FORM-DISCARD --title "Closing a changed form asks first" --severity hard --parent APP --link constrains:APP \
 --statement "Nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog titled 'Discard changes?' with the buttons 'Discard' and 'Keep editing'. A form without changes closes at once, and so does one that was sent successful
... [6652 more characters]
````
<details><summary>result, 1970 chars</summary>

````
created nodes/features/APP.json
APP is now the root
created nodes/features/DRAFT.json
created nodes/features/FORMS.json
created nodes/policies/POL-DRAFT-PRIVATE.json
created nodes/policies/POL-NO-SUCCESS.json
created nodes/policies/POL-FORM-DISCARD.json
created nodes/domains/DOM-DISC-DRAFT.json
created nodes/api_contracts/API-DISC-DRAFT.json
created nodes/behaviors/DRAFT-API.json
created nodes/behaviors/DRAFT-UI.json
linked
linked
linked
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-PIN-UI, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-NO-SUCCESS, POL-FORM-DISCARD, DOM-DISC-DRAFT, API-DISC-DRAFT, DRAFT-API, DRAFT-UI

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN
DISC-API-WRITE	Create and edit requests cannot set the pinned state	via DOM-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds 11 nodes
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN, DISC-API-WRITE
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	A draft is known to its author only	binds 11 nodes
POL-NO-SUCCESS	Nothing new announces its success	binds 11 nodes
POL-FORM-DISCARD	Closing a changed form asks first	binds 11 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph written. Now the code.


**11. Bash** 
````
python3 - <<'EOF'
import json
def ed(p,a,b,k='constraints'):
    d=json.load(open(p))
    if k=='constraints':
        assert any(a in c for c in d[k]),a
        d[k]=[c.replace(a,b) for c in d[k]]
    else:
        assert a in d[k]; d[k]=d[k].replace(a,b)
    json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
ed('nodes/behaviors/DISC-API-WRITE.json','take only `title` and `body` from it','take only `title` and `body` from it (and `draft` when creating, API-DISC-DRAFT)')
ed('nodes/behaviors/DISC-FRESH.json','created, edited or deleted','created, edited, published or deleted','expectation')
EOF
cd ../apps/react-vite && cat > /tmp/code.py <<'EOF'
import re
def sub(p,a,b,n=1):
    s=open(p).read(); assert s.count(a)>=1,(p,a); open(p,'w').write(s.replace(a,b,n))
def w(p,s): open(p,'w').write(s)

sub('src/types/api.ts','  pinned: boolean;\n','  pinned: boolean;\n  draft: boolean;\n')
sub('src/testing/mocks/db.ts','    pinned: Boolean,\n','    pinned: Boolean,\n    draft: Boolean,\n')
sub('src/testing/mocks/utils.ts','export function requireAdmin','''// a draft exists for its author only: for anybody else the answer has to be the
// same as for a discussion that does not exist
export const isVisibleTo = (
  userId: string | undefined,
  discussion: { draft: boolean; authorId: string },
) => !discussion.draft || discussion.authorId === userId;

export const findVisibleDiscussion = (
  user: { id?: string; teamId?: string } | null | undefined,
  discussionId: string,
) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: { equals: discussionId || '' },
      teamId: { equals: user?.teamId },
    },
  });
  return discussion && isVisibleTo(user?.id, discussion) ? discussion : null;
};

export function requireAdmin''')

p='src/testing/mocks/handlers/discussions.ts'
sub(p,'''  networkDelay,
} from '../utils';''','''  networkDelay,
  isVisibleTo,
  findVisibleDiscussion,
} from '../utils';''')
sub(p,'''  body: string;
};
''','''  body: string;
  draft?: unknown;
};
''')
sub(p,'''const findAuthor''','''const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const findAuthor''')
sub(p,'''    const discussion = db.discussion.findFirst({ where });
    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if''','''    const discussion = findVisibleDiscussion(user, discussionId);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: "You can't pin a draft" },
        { status: 400 },
      );
    }
    if''')
sub(p,'''        .filter((discussion) => discussion.title.toLowerCase().includes(q))''','''        // before anything is counted
        .filter((discussion) => isVisibleTo(user?.id, discussion))
        .filter((discussion) => discussion.title.toLowerCase().includes(q))''')
s=open(p).read()
start=s.index('        const d
... [15143 more characters]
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

   ✓ shows the q of an address that changed from outside 970ms
   ✓ goes back to an address set by typing and shows its q 765ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 896ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 128ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 649ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 104ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2568ms
   ✓ offers to clear a search without matches and keeps the sort 796ms
   ✓ does not show the message while the results load 680ms
   ✓ shows the plain empty state without a search 431ms
   ✓ does not show the message on a page past the end of the matches 658ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 116ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1919ms
   ✓ orders the list by the chosen option and writes it to the address 1473ms
   ✓ labels the select from beside it 444ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 21ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 497ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 125ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 14ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 826ms
   ✓ should register new user 
... [498 more characters]
````
</details>

**12. Bash** 
````
sed -i 's/  draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/  draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' src/features/discussions/components/discussions-list.tsx
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const find = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const commentCount = () => db.comment.getAll().length;

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const teamId = author.teamId;
  const otherAdmin = await createUser({ role: 'ADMIN', teamId });
  const member = await createUser({ role: 'USER', teamId });
  const add = (extra: object = {}) =>
    createDiscussion({ teamId, authorId: author.id, createdAt: 1, ...extra });
  const draft = await add({ title: 'Secret', draft: true });
  const published = await add({ title: 'Public' });
  await loginAsUser(author);
  return { author, otherAdmin, member, add, draft, published };
};

test('draft true creates a draft, anything else a published one', async () => {
  await setup();
  const post = (extra: object) =>
    request('POST', '/discussions', { title: 'New', body: 'Text', ...extra });

  expect((await post({ draft: true })).body.draft).toBe(true);
  expect((await post({ draft: 'true' })).body.draft).toBe(true);
  expect((await post({ draft: false })).body.draft).toBe(false);
  expect((await post({})).body.draft).toBe(false);
});

test('the author sees the draft in the list, the total and by its id', async () => {
  const { draft } = await setup();

  const list = await request('GET', '/discussions');
  expect(list.body.meta.total).toBe(2);
  expect(list.body.data.map((d: any) => [d.title, d.draft]).sort()).toEqual([
    ['Public', false],
    ['Secret', true],
  ]);
  const one = await request('GET', `/discussions/${draft.id}`);
  expect(one.body.data).toMatchObject({ title: 'Secret', draft: true });
});

test('other people get no trace of a draft in the list or its numbers', async () => {
  const { otherAdmin, member, add } = await setup();
  // with the drafts there would be a second page
  for (let i = 0; i < 9; i++) await add({ title: `Public ${i}` });
  for (let i = 0; i < 3; i++) await add({ title: `Secret ${i}`, draft: true });

  for (const user of [otherAdmin, member]) {
    await loginAsUser(user);
    const list = await request('GET', '/discussions');
    expect(list.body.meta).toEqual({ page: 1, total: 10, totalPages: 1 });
    expect(JSON.stringify(list.body)).not.toContain('Secret');

... [15534 more characters]
````
<details><summary>result, 6134 chars</summary>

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
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/discussions/__tests__/draft-session.test.tsx
?? src/app/routes/app/discussions/__tests__/drafts.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-guard.tsx
?? src/components/ui/form/form-changes-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
?? ../../specgraph/nodes/api_contracts/API-DISC-DRAFT.json
?? ../../specgraph/nodes/behaviors/DRAFT-API.json
?? ../../specgraph/nodes/behaviors/DRAFT-UI.json
?? ../../specgraph/nodes/domains/DOM-DISC-DRAFT.json
?? ../../specgraph/nodes/features/APP.json
?? ../../specgraph/nodes/features/DRAFT.json
?? ../../specgraph/nodes/features/FORMS.json
?? ../../specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
?? ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? ../../specgraph/nodes/policies/POL-NO-SUCCESS.json

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/draft-session.test.tsx
  40:1  error  Test has no assertions  vitest/expect-expect
  48:1  error  Test has no assertions  vitest/expect-expect

✖ 2 problems (2 errors, 0 warnings)

    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-portal/dist/index.mjs:15:24
    at $921a889cee6df7e8$export$99c2b779aa4e8b8b (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui
... [3634 more characters]
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
p='src/app/routes/app/discussions/__tests__/drafts.test.tsx'
s=open(p).read()
s=s.replace("expect(stored('Quiet')?.draft).toBe(false);","expect(db.discussion.findFirst({ where: { id: { equals: id } } })?.draft).toBe(\n    false,\n  );")
open(p,'w').write(s)
p='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
s=open(p).read()
a=s.index("test('for others a draft answers"); b=s.index("test('the author cannot pin")
blk=s[a:b].rstrip()
assert blk.endswith('});')
blk=blk[:-3]+'}, 30_000);\n\n'
s=s[:a]+blk+s[b:]
open(p,'w').write(s)
p='src/app/routes/app/discussions/__tests__/draft-session.test.tsx'
s=open(p).read()
s=s.replace("  await expectForgotten(client);\n});","  await expectForgotten(client);\n  expect(client.getQueryData(['discussions'])).toBeUndefined();\n});")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -v ✓ | tail -15; yarn -s vitest run src/components/ui/form 2>&1 | grep -B3 -A6 "Warning\|stderr" | head -60
````
<details><summary>result, 4065 chars</summary>

````
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)

stderr | src/app/routes/app/discussions/__tests__/discussions-search.test.tsx > keeps both a pending search and a sort change (route loader: true)
No `HydrateFallback` element provided to render during initial hydration

stderr | src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows an edited title in the list shown next (route loader: true)
No `HydrateFallback` element provided to render during initial hydration


 Test Files  26 passed (26)
      Tests  101 passed (101)
   Start at  00:20:41
   Duration  32.13s (transform 775ms, setup 7.65s, collect 7.99s, tests 69.54s, environment 5.47s, prepare 1.14s)

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 120ms
stderr | src/components/ui/form/__tests__/form-drawer.test.tsx > navigating away asks and only Discard leaves
Warning: An update to Presence inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
--
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
Warning: An update to Presence inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
--
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
Warning: An update to FocusScope inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
--
    at DataRoutes (/work
... [1565 more characters]
````
</details>

All 101 tests, type check and lint pass. Next I'm breaking each stated rule on purpose to confirm a test catches it.


**14. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'
T1='src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
T2='src/app/routes/app/discussions/__tests__/drafts.test.tsx'
T3='src/components/ui/form/__tests__/form-drawer.test.tsx'
T4='src/app/routes/app/discussions/__tests__/draft-session.test.tsx'
F='src/components/ui/form/form-drawer.tsx'; G='src/components/ui/form/discard-changes-guard.tsx'
U='src/testing/mocks/utils.ts'; L='src/features/discussions/components/discussions-list.tsx'; CD='src/features/discussions/components/create-discussion.tsx'
M=[
 ('list filter',H,'.filter((discussion) => isVisibleTo(user?.id, discussion))','',T1),
 ('visibility',U,'!discussion.draft || discussion.authorId === userId','true',T1),
 ('draft boolean',H,'draft: Boolean(data.draft),','draft: data.draft === true,',T1),
 ('pin draft',H,'pinned && discussion.draft','false',T1),
 ('comment draft',C,'if (discussion.draft)','if (false)',T1),
 ('comment missing',C,'if (!discussion) {','if (false) {',T1),
 ('publish date',H,'draft: false, createdAt: Date.now()','draft: false',T1),
 ('publish idempotent',H,'if (!discussion.draft) {','if (false) {',T1),
 ('publish role',H,"""        if (user?.role !== 'ADMIN') {
          return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
        }
        const discussionId""",'        const discussionId',T1),
 ('patch lookup',H,"""        if (!findVisibleDiscussion(user, discussionId)) {
          return notFound();
        }
        const result = db.discussion.update""",'        const result = db.discussion.update',T1),
 ('delete lookup',H,"""        if (!findVisibleDiscussion(user, discussionId)) {
          return notFound();
        }
        const result = db.discussion.delete""",'        const result = db.discussion.delete',T1),
 ('draft badge',L,'                    Draft\n','                    x\n',T2),
 ('pin hidden',L,'draft ? <></> :','',T2),
 ('draft success msg',CD,'if (data.draft) return;','',T2),
 ('enter publishes',CD,"const publish = submitter?.getAttribute('value') === 'publish';","const publish = !submitter || submitter?.getAttribute('value') === 'publish';",T2),
 ('comments on draft','src/app/routes/app/discussions/discussion.tsx','{!discussion.draft && (','{true && (',T2),
 ('ask on close',F,'} else if (hasChanges()) {','} else if (false) {',T3),
 ('done no ask',F,'closeWithoutAsking();\n    }\n  }, [isDone','setCloseRequested(true);\n    }\n  }, [isDone',T3),
 ('blocker',G,'currentLocation.pathname !== nextLocation.pathname && hasChanges()','false',T3),
 ('beforeunload',G,'if (!hasChanges()) return;','return;',T3),
 ('beforeunload clean',G,'if (!hasChanges()) return;','',T3),
 ('clear cache','src/lib/auth.tsx','    clearUserData(queryClient);\n','',T4),
]
for name,p,a,b,t in M:
    s=open(p).read()
    if a not in s: print('NOMATCH',name); continue
    open(p,'w').write(s.replace(a,b,1))
    r=subproce
... [246 more characters]
````
<details><summary>result, 508 chars</summary>

````
list filter caught
visibility caught
draft boolean caught
pin draft caught
comment draft caught
comment missing caught
publish date caught
publish idempotent caught
publish role caught
patch lookup caught
delete lookup caught
draft badge caught
pin hidden caught
draft success msg caught
enter publishes caught
comments on draft caught
ask on close caught
done no ask caught
blocker caught
beforeunload caught
beforeunload clean caught
clear cache caught
 23 files changed, 319 insertions(+), 73 deletions(-)
````
</details>

Every deliberate break was caught. Now a real-browser check: the existing smoke test, plus the behaviour jsdom can't prove (Enter key, browser Back, tab reload).


**15. Bash** 
````
cat playwright.config.ts e2e/tests/smoke.spec.ts e2e/tests/*.setup.ts 2>/dev/null; ls e2e e2e/tests .env*; cat .env; ls node_modules/@playwright/test >/dev/null && echo local; which playwright; npm root -g
````
<details><summary>result, 6862 chars</summary>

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
    .getByLabel('Discussion Cre
... [4362 more characters]
````
</details>

**16. Bash** 
````
cat .env.example-e2e
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig({
  ...base,
  reporter: 'line',
  workers: 1,
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
  webServer: { ...(base.webServer as object), command: 'yarn dev --port 3000', port: 3000, timeout: 60000 },
  use: { ...base.use, baseURL: 'http://localhost:3000' },
});
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('drafts and discard in a real browser', async ({ page }) => {
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
  const q = page.getByRole('dialog', { name: 'Discard changes?' });

  await open();
  await page.getByLabel('Title').fill('Entered');
  await page.getByLabel('Body').fill('text');
  // overlay click
  await page.mouse.click(20, 300);
  await expect(q).toBeVisible();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page.getByLabel('Title')).toHaveValue('Entered');
  await page.goBack();
  await expect(q).toBeVisible();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL(/discussions/);
  let prompted = false;
  page.once('dialog', async (d) => { prompted = d.type() === 'beforeunload'; await d.dismiss(); });
  await page.evaluate(() => window.location.reload());
  await page.waitForTimeout(500);
  expect(prompted).toBe(true);

  await page.getByLabel('Title').press('Enter');
  const row = page.getByRole('row', { name: /Entered/ });
  await expect(row.getByText('Draft', { exact: true })).toBeVisible();

  await open();
  await page.getByLabel('Title').fill('gone');
  await page.keyboard.press('Escape');
  await page.getByRole('button', { name: 'Discard' }).click();
  await expect(page.getByLabel('Title')).toBeHidden();
  await open();
  await page.keyboard.press('Escape');
  await expect(page.getByLabel('Title')).toBeHidden();
  await open();
  await page.getByLabel('Title').fill('gone');
  await page.keyboard.press('Escape');
  await page.screenshot({ path: '/tmp/discard.png' });
  await page.getByRole('button', { name: 'Discard' }).click();

  await row.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();

  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').fill('changed');
  await page.goBack();
  await q.getByRole('button', { name: 'Discard' }).click();
  await expect(page).toHaveURL(/discussions$/);
});
EOF
cp .env /tmp/env.bak; VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts smo
... [25 more characters]
````
<details><summary>result, 1485 chars</summary>

````
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000[1A[2K[3/3] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  1) [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ──────────────

    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed

    Locator: getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })[22m


      27 |   await page.getByLabel('Title').press('Enter');
      28 |   const row = page.getByRole('row', { name: /Entered/ });
    > 29 |   await expect(row.getByText('Draft', { exact: true })).toBeVisible();
         |                                                         ^
      30 |
      31 |   await open();
      32 |   await page.getByLabel('Title').fill('gone');
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:29:57

    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  2 passed (34.2s)
````
</details>

**17. Bash** 
````
cat test-results/tests-zz-tmp-*/error-context.md | head -80
````
<details><summary>result, 1916 chars</summary>

````
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: tests/zz-tmp.spec.ts >> drafts and discard in a real browser
- Location: e2e/tests/zz-tmp.spec.ts:3:1

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })
Expected: visible
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" with timeout 5000ms
  - waiting for getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })

```

# Page snapshot

```yaml
- generic:
  - generic:
    - generic:
      - generic:
        - img
      - button:
        - img
    - alert "Error" [ref=e2]:
      - generic [ref=e3]:
        - img [ref=e5]
        - generic [ref=e9]:
          - paragraph [ref=e10]: Error
          - paragraph [ref=e11]: Network Error
        - button "Close" [ref=e13] [cursor=pointer]:
          - generic [ref=e14]: Close
          - img [ref=e15]
    - generic:
      - complementary:
        - navigation:
          - generic:
            - link:
              - /url: /
              - img
              - generic: Bulletproof React
          - link:
            - /url: /app
            - img
            - text: Dashboard
          - link:
            - /url: /app/discussions
            - img
            - text: Discussions
          - link:
            - /url: /app/users
            - img
            - text: Users
      - generic:
        - banner:
          - button:
            - generic:
              - generic: Open user menu
              - img
        - main:
          - generic:
            - generic:
              - heading [level=1]: Discussions
            - generic:
              - generic:
                - generic:
                  - generic:
````
</details>

**18. Bash** 
````
cat src/testing/mocks/index.ts; sed -n 40,120p public/mockServiceWorker.js; grep -rn "CLIENT_CLOSED" -B4 -A4 node_modules/msw/lib/browser/index.mjs | head -30
````
<details><summary>result, 2644 chars</summary>

````
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};

  switch (event.data) {
    case 'KEEPALIVE_REQUEST': {
      sendToClient(client, {
        type: 'KEEPALIVE_RESPONSE',
      })
      break
    }

    case 'INTEGRITY_CHECK_REQUEST': {
      sendToClient(client, {
        type: 'INTEGRITY_CHECK_RESPONSE',
        payload: {
          packageVersion: PACKAGE_VERSION,
          checksum: INTEGRITY_CHECKSUM,
        },
      })
      break
    }

    case 'MOCK_ACTIVATE': {
      activeClientIds.add(clientId)

      sendToClient(client, {
        type: 'MOCKING_ENABLED',
        payload: true,
      })
      break
    }

    case 'MOCK_DEACTIVATE': {
      activeClientIds.delete(clientId)
      break
    }

    case 'CLIENT_CLOSED': {
      activeClientIds.delete(clientId)

      const remainingClients = allClients.filter((client) => {
        return client.id !== clientId
      })

      // Unregister itself when there are no more clients
      if (remainingClients.length === 0) {
        self.registration.unregister()
      }

      break
    }
  }
})

self.addEventListener('fetch', function (event) {
  const { request } = event

  // Bypass navigation requests.
  if (request.mode === 'navigate') {
    return
  }

  // Opening the DevTools triggers the "only-if-cached" request
  // that cannot be handled by the worker. Bypass such requests.
  if (request.cache === 'only-if-cached' && request.mode !== 'same-origin') {
    return
  }

  // Bypass all requests when there are no active clients.
  // Prevents the self-unregistered worked from handling requests
  // after it's been deleted (still remains active until the next reload).
  if (activeClientIds.size === 0) {
    return
  }

  // Generate unique request ID.
  const requestId = crypto.randomUUID()
  event.respondWith(handleRequest(event, requestId))
})

async function handleRequest(event, requestId) {
  const client = await resolveMainClient(event)
  const response = await getResponse(event, client, requestId)
1116-      context.worker = worker;
1117-      context.registration = registration;
1118-      context.events.addListener(window, "beforeunload", () => {
1119-        if (worker.state !== "redundant") {
1120:          context.workerChannel.send("CLIENT_CLOSED");
1121-        }
... [144 more characters]
````
</details>

**19. Bash** 
````
python3 - <<'EOF'
p='src/testing/mocks/index.ts'
s=open(p).read()
s=s.replace("""    await initializeDb();
""","""    await initializeDb();
    // The worker stops mocking on `beforeunload`, but the page stays when the
    // user cancels the prompt. Registered before the worker's own listener.
    window.addEventListener('beforeunload', (event) => {
      if (event.defaultPrevented) event.stopImmediatePropagation();
    });
""")
open(p,'w').write(s)
p='src/components/ui/form/discard-changes-guard.tsx'
s=open(p).read()
s=s.replace("""    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);""","""    // capture: it has to be prevented before other listeners see the event
    window.addEventListener('beforeunload', warn, true);
    return () => window.removeEventListener('beforeunload', warn, true);""")
open(p,'w').write(s)
EOF
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts smoke zz-tmp 2>&1 | grep -v "^\s*$" | tail -20
````
<details><summary>result, 1134 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed
    Locator: getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found
    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })[22m
      27 |   await page.getByLabel('Title').press('Enter');
      28 |   const row = page.getByRole('row', { name: /Entered/ });
    > 29 |   await expect(row.getByText('Draft', { exact: true })).toBeVisible();
         |                                                         ^
      30 |
      31 |   await open();
      32 |   await page.getByLabel('Title').fill('gone');
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:29:57
    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md
[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  2 passed (34.0s)
````
</details>

**20. Bash** 
````
grep -n -A3 'alert\|row\|dialog' test-results/tests-zz-tmp-*/error-context.md | head -50; grep -n "enableMocking" -r src --include=*.ts* | head
````
<details><summary>result, 2172 chars</summary>

````
9:- Name: tests/zz-tmp.spec.ts >> drafts and discard in a real browser
10-- Location: e2e/tests/zz-tmp.spec.ts:3:1
11-
12-# Error details
--
17:Locator: getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })
18-Expected: visible
19-Timeout: 5000ms
20-Error: element(s) not found
--
24:  - waiting for getByRole('row', { name: /Entered/ }).getByText('Draft', { exact: true })
25-
26-```
27-
--
38:    - alert "Error" [ref=e2]:
39-      - generic [ref=e3]:
40-        - img [ref=e5]
41-        - generic [ref=e9]:
--
95:  - dialog "Create Discussion" [ref=e20]:
96-    - generic [ref=e21]:
97-      - heading "Create Discussion" [level=2] [ref=e23]
98-      - generic [ref=e25]:
--
122:  3  | test('drafts and discard in a real browser', async ({ page }) => {
123-  4  |   await page.goto('/app');
124-  5  |   await page.getByRole('link', { name: 'Discussions' }).click();
125-  6  |   const open = () => page.getByRole('button', { name: 'Create Discussion' }).click();
126:  7  |   const q = page.getByRole('dialog', { name: 'Discard changes?' });
127-  8  | 
128-  9  |   await open();
129-  10 |   await page.getByLabel('Title').fill('Entered');
--
141:  22 |   page.once('dialog', async (d) => { prompted = d.type() === 'beforeunload'; await d.dismiss(); });
142-  23 |   await page.evaluate(() => window.location.reload());
143-  24 |   await page.waitForTimeout(500);
144-  25 |   expect(prompted).toBe(true);
--
147:  28 |   const row = page.getByRole('row', { name: /Entered/ });
148:> 29 |   await expect(row.getByText('Draft', { exact: true })).toBeVisible();
149-     |                                                         ^ Error: expect(locator).toBeVisible() failed
150-  30 | 
151-  31 |   await open();
--
165:  45 |   await row.getByRole('link', { name: 'View' }).click();
166-  46 |   await page.getByRole('button', { name: 'Publish' }).click();
167-  47 |   await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
168-  48 | 
src/testing/mocks/index.ts:3:export const enableMocking = async () => {
src/main.tsx:6:import { enableMocking } from './testing/mocks';
src/main.tsx:11:enableMocking().then(() => {
````
</details>

**21. Bash** 
````
cat > e2e/tests/zz-dbg.spec.ts <<'EOF'
import { test } from '@playwright/test';

test('dbg', async ({ page }) => {
  page.on('console', (m) => console.log('console', m.text().slice(0, 200)));
  page.on('requestfailed', (r) => console.log('failed', r.method(), r.url()));
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  const probe = () =>
    page.evaluate(async () => {
      try {
        return (await fetch('https://api.bulletproofapp.com/teams')).status;
      } catch (e) {
        return String(e);
      }
    });
  console.log('before', await probe());
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  console.log('open', await probe());
  await page.getByLabel('Title').fill('x');
  await page.evaluate(() => {
    window.addEventListener('beforeunload', (e) =>
      console.log('late listener, prevented=' + e.defaultPrevented),
    );
  });
  page.once('dialog', (d) => d.dismiss());
  await page.evaluate(() => window.location.reload());
  await page.waitForTimeout(500);
  console.log('after', await probe());
});
EOF
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts zz-dbg 2>&1 | grep -v "^\s*$" | grep -i "before\|open\|after\|listener\|failed\|passed" | head -30
````
<details><summary>result, 418 chars</summary>

````
failed GET https://rsms.me/inter/inter.css
[1A[2Kconsole Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED
[1A[2Kbefore [33m200[39m
[1A[2Kopen [33m200[39m
[1A[2Kconsole late listener, prevented=true
[1A[2Kfailed GET https://api.bulletproofapp.com/teams
[1A[2Kconsole Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED
[1A[2Kafter TypeError: Failed to fetch
[1A[2K  2 passed (10.6s)
````
</details>

**22. Bash** 
````
grep -rn "beforeunload\|pagehide" node_modules/msw/lib/browser/index.mjs; grep -n '"version"' node_modules/msw/package.json; grep -n "PACKAGE_VERSION =" public/mockServiceWorker.js
````
<details><summary>result, 130 chars</summary>

````
1118:      context.events.addListener(window, "beforeunload", () => {
3:  "version": "2.2.14",
11:const PACKAGE_VERSION = '2.2.14'
````
</details>

**23. Bash** 
````
sed -i "s/  await page.evaluate(() => {\n    window.addEventListener/&/; s/  page.once('dialog', (d) => d.dismiss());/  await page.evaluate(() => {\n    const sw = navigator.serviceWorker.controller!;\n    const post = ServiceWorker.prototype.postMessage;\n    ServiceWorker.prototype.postMessage = function (m: any) { console.log('listener post', m); return post.call(this, m); };\n    console.log('listener sw', sw.state);\n  });\n&/" e2e/tests/zz-dbg.spec.ts; VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts zz-dbg 2>&1 | grep -v "^\s*$" | grep -i "before\|open\|after\|listener\|passed" | head -30
````
<details><summary>result, 251 chars</summary>

````
[1A[2Kbefore [33m200[39m
[1A[2Kopen [33m200[39m
[1A[2Kconsole listener sw activated
[1A[2Kconsole listener post CLIENT_CLOSED
[1A[2Kconsole late listener, prevented=true
[1A[2Kafter TypeError: Failed to fetch
[1A[2K  2 passed (10.3s)
````
</details>

A short note on progress: cancelling a reload still breaks the mock in the dev server, so I'm tracing the listener order.


**24. Bash** 
````
sed -i "s/      if (event.defaultPrevented) event.stopImmediatePropagation();/      console.log('listener mine', event.defaultPrevented);\n&/" src/testing/mocks/index.ts; ss -ltnp | grep -c :3000; VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts zz-dbg 2>&1 | grep -v "^\s*$" | grep -i "before\|open\|after\|listener\|passed" | head -30
````
<details><summary>result, 330 chars</summary>

````
/bin/bash: line 1: ss: command not found
0
[1A[2Kbefore [33m200[39m
[1A[2Kopen [33m200[39m
[1A[2Kconsole listener sw activated
[1A[2Kconsole listener mine false
[1A[2Kconsole listener post CLIENT_CLOSED
[1A[2Kconsole late listener, prevented=true
[1A[2Kafter TypeError: Failed to fetch
[1A[2K  2 passed (10.6s)
````
</details>

**25. Bash** 
````
python3 - <<'EOF'
p='src/testing/mocks/index.ts'
s=open(p).read()
a=s.index('    // The worker stops mocking'); b=s.index('    return worker.start();')
s=s[:a]+'    keepMockingIfPageStays();\n'+s[b:]
s=s.replace("""export const enableMocking""","""// The worker stops mocking on `beforeunload`, but the page stays when the user
// cancels the browser's prompt (unsaved changes in a form). The timer runs only
// in that case, after the worker's own listener has run.
const keepMockingIfPageStays = () => {
  let keepAlive: number | undefined;
  window.addEventListener('beforeunload', (event) => {
    window.setTimeout(() => {
      const worker = navigator.serviceWorker.controller;
      if (!event.defaultPrevented || !worker) return;
      worker.postMessage('MOCK_ACTIVATE');
      keepAlive ??= window.setInterval(
        () => worker.postMessage('KEEPALIVE_REQUEST'),
        5000,
      );
    });
  });
};

export const enableMocking""")
open(p,'w').write(s)
p='src/components/ui/form/discard-changes-guard.tsx'
s=open(p).read()
s=s.replace("""    // capture: it has to be prevented before other listeners see the event
""","").replace("'beforeunload', warn, true)","'beforeunload', warn)")
open(p,'w').write(s)
EOF
rm e2e/tests/zz-dbg.spec.ts; VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts smoke zz-tmp 2>&1 | grep -v "^\s*$" | tail -20
````
<details><summary>result, 1289 chars</summary>

````
    Expected: hidden
    Received: visible
    Timeout:  5000ms
    Call log:
    [2m  - Expect "toBeHidden" with timeout 5000ms[22m
    [2m  - waiting for getByLabel('Title')[22m
    [2m    9 × locator resolved to <input name="title" class="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50"/>[22m
    [2m      - unexpected value "visible"[22m
      36 |   await open();
      37 |   await page.keyboard.press('Escape');
    > 38 |   await expect(page.getByLabel('Title')).toBeHidden();
         |                                          ^
      39 |   await open();
      40 |   await page.getByLabel('Title').fill('gone');
      41 |   await page.keyboard.press('Escape');
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:38:42
    Error Context: test-results/tests-zz-tmp-drafts-and-discard-in-a-real-browser-chromium/error-context.md
[1A[2K  1 failed
    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser ───────────────
  2 passed (34.1s)
````
</details>

**26. Bash** 
````
grep -n "dialog\|heading\|textbox\|button \"" test-results/tests-zz-tmp-*/error-context.md | head -30
````
<details><summary>result, 645 chars</summary>

````
69:              - heading [level=1]: Discussions
114:  - dialog:
117:        - heading [level=2]: Create Discussion
124:                - textbox
129:                - textbox
140:  - dialog "Discard changes?" [ref=e3]:
141:    - heading "Discard changes?" [level=2] [ref=e5]
143:      - button "Keep editing" [active] [ref=e7] [cursor=pointer]:
145:      - button "Discard" [ref=e9] [cursor=pointer]:
147:    - button "Close" [ref=e11] [cursor=pointer]:
161:  7  |   const q = page.getByRole('dialog', { name: 'Discard changes?' });
176:  22 |   page.once('dialog', async (d) => { prompted = d.type() === 'beforeunload'; await d.dismiss(); });
````
</details>

**27. Bash** 
````
sed -n 112,140p test-results/tests-zz-tmp-*/error-context.md
````
<details><summary>result, 692 chars</summary>

````
                        - /url: /app/discussions
                        - text: "1"
  - dialog:
    - generic:
      - generic:
        - heading [level=2]: Create Discussion
      - generic:
        - generic:
          - generic:
            - generic:
              - text: Title
              - generic:
                - textbox
          - generic:
            - generic:
              - text: Body
              - generic:
                - textbox
    - generic:
      - button:
        - generic: Close
      - button:
        - generic: Save as draft
      - button:
        - generic: Submit
    - button:
      - img
      - generic: Close
  - dialog "Discard changes?" [ref=e3]:
````
</details>

**28. Bash** 
````
cp src/components/ui/form/form-drawer.tsx /tmp/fd.bak
sed -i "s/      if (hasChanges) changedForms.current.add(formId);/      console.log('DBG report', formId, hasChanges);\n&/; s/        if (isOpen) {/        console.log('DBG openchange', isOpen, [...changedForms.current].join());\n&/" src/components/ui/form/form-drawer.tsx
sed -i "s/^test('drafts and discard in a real browser', async ({ page }) => {/&\n  page.on('console', (m) => m.text().startsWith('DBG') \&\& console.log(m.text()));/" e2e/tests/zz-tmp.spec.ts
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts setup zz-tmp 2>&1 | grep DBG
````
<details><summary>result, 693 chars</summary>

````
DBG openchange true 
[1A[2KDBG report :rh: false
[1A[2KDBG report :rh: false
[1A[2KDBG report :rh: false
[1A[2KDBG report :rh: false
[1A[2KDBG report :rh: true
[1A[2KDBG openchange false :rh:
[1A[2KDBG report :rh: false
[1A[2KDBG openchange true 
[1A[2KDBG report :rv: false
[1A[2KDBG report :rv: false
[1A[2KDBG report :rv: false
[1A[2KDBG report :rv: false
[1A[2KDBG report :rv: true
[1A[2KDBG openchange false :rv:
[1A[2KDBG report :rv: false
[1A[2KDBG openchange true 
[1A[2KDBG report :r17: false
[1A[2KDBG report :r17: false
[1A[2KDBG report :r17: false
[1A[2KDBG report :r17: false
[1A[2KDBG report :r17: true
[1A[2KDBG openchange false :r17:
````
</details>

**29. Bash** 
````
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts setup zz-tmp 2>&1 | grep -v "^\s*$" | grep -v DBG | grep -A14 "Error:" | head -30
````
<details><summary>result, 979 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeHidden[2m([22m[2m)[22m failed
    Locator:  getByLabel('Title')
    Expected: hidden
    Received: visible
    Timeout:  5000ms
    Call log:
    [2m  - Expect "toBeHidden" with timeout 5000ms[22m
    [2m  - waiting for getByLabel('Title')[22m
    [2m    9 × locator resolved to <input name="title" class="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50"/>[22m
    [2m      - unexpected value "visible"[22m
      37 |   await open();
      38 |   await page.keyboard.press('Escape');
    > 39 |   await expect(page.getByLabel('Title')).toBeHidden();
         |                                          ^
      40 |   await open();
````
</details>

Progress: cancelling a reload now works. A freshly reopened, untouched form still asks in the real browser, so I'm logging which field RHF thinks changed.


**30. Bash** 
````
cp src/components/ui/form/form.tsx /tmp/form.bak
sed -i "s/    reportChanges?.(formKey, isDirty);/    if (isDirty) console.log('DBG dirty', JSON.stringify(form.getValues()), JSON.stringify(form.formState.dirtyFields), JSON.stringify(form.formState.defaultValues));\n&/" src/components/ui/form/form.tsx
sed -i "s/  }, \[reportChanges, formKey, isDirty\]);/  }, [reportChanges, formKey, isDirty, form]);/" src/components/ui/form/form.tsx
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts setup zz-tmp 2>&1 | grep "DBG dirty"
````
<details><summary>result, 140 chars</summary>

````
[1A[2KDBG dirty {"title":"","body":""} {} {}
[1A[2KDBG dirty {"title":"","body":""} {} {}
[1A[2KDBG dirty {"title":"","body":""} {} {}
````
</details>

**31. Bash** 
````
cp /tmp/form.bak src/components/ui/form/form.tsx; cp /tmp/fd.bak src/components/ui/form/form-drawer.tsx; sed -i "/page.on('console'/d" e2e/tests/zz-tmp.spec.ts
python3 - <<'EOF'
p='src/components/ui/form/form.tsx'
s=open(p).read()
s=s.replace("""  const { isDirty } = form.formState;

  React.useEffect(() => {
    reportChanges?.(formKey, isDirty);
    return () => reportChanges?.(formKey, false);
  }, [reportChanges, formKey, isDirty]);
""","""  // not `isDirty`: under StrictMode it is true for an untouched form without
  // default values, and so is `dirtyFields` for a field that was emptied again
  const { dirtyFields, defaultValues } = form.formState;
  const values: Record<string, unknown> = reportChanges ? form.watch() : {};
  const hasChanges = Object.keys(dirtyFields).some(
    (name) => !isSameValue(values[name], defaultValues?.[name]),
  );

  React.useEffect(() => {
    reportChanges?.(formKey, hasChanges);
    return () => reportChanges?.(formKey, false);
  }, [reportChanges, formKey, hasChanges]);
""")
s=s.replace("""const Form = <""","""const isBlank = (value: unknown) =>
  value === undefined || value === null || value === '' || value === false;

const isSameValue = (a: unknown, b: unknown) =>
  a === b || (isBlank(a) && isBlank(b));

const Form = <""")
open(p,'w').write(s)
p='src/components/ui/form/__tests__/form-drawer.test.tsx'
s=open(p).read()
s=s.replace("rtlRender(<RouterProvider router={router} />);","""// as in the app, where react-hook-form behaves differently because of it
  rtlRender(
    <React.StrictMode>
      <RouterProvider router={router} />
    </React.StrictMode>,
  );""")
s=s.replace("""test('a changed prefilled field""","""test('a field that was typed in and emptied again does not ask', async () => {
  await open();
  await userEvent.type(title(), 'a');
  await userEvent.type(title(), '{Backspace}');

  await userEvent.keyboard('{Escape}');

  await waitFor(() => expect(drawer()).not.toBeInTheDocument());
  expect(question()).not.toBeInTheDocument();
});

test('a changed prefilled field""")
open(p,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run src/components/ui/form 2>&1 | grep "Tests \|×\|→"
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts smoke zz-tmp 2>&1 | grep -v "^\s*$" | tail -20
````
<details><summary>result, 552 chars</summary>

````
      Tests  17 passed (17)
Running 3 tests using 1 worker
[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
[1A[2K[2/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[3/3] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › drafts and discard in a real browser
[1A[2K  3 passed (36.9s)
````
</details>

Everything passes in real Chromium. I'll keep that browser check as a permanent e2e test (with its own user, so it can't disturb the smoke test), then glance at the dialog.


**32. Bash** 
````
python3 - <<'EOF'
s=open('e2e/tests/zz-tmp.spec.ts').read()
s=s.replace("""import { test, expect } from '@playwright/test';
""","""import { test, expect } from '@playwright/test';

import { createUser } from '../../src/testing/data-generators';

// a user of its own: the smoke test expects its team to have no discussions
test.use({ storageState: { cookies: [], origins: [] } });
""")
s=s.replace("""  await page.goto('/app');
""","""  const user = createUser();
  await page.goto('/auth/register');
  await page.getByLabel('First Name').fill(user.firstName);
  await page.getByLabel('Last Name').fill(user.lastName);
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').fill(user.password);
  await page.getByLabel('Team Name').fill(user.teamName);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');

""")
s=s.replace("  await page.screenshot({ path: '/tmp/discard.png' });\n","")
s=s.replace("  // overlay click\n","  // a click outside\n")
s=s.replace("  let prompted = false;","  // cancelling a reload keeps the text, and the mocked API keeps answering\n  let prompted = false;")
s=s.replace("  await page.getByLabel('Title').press('Enter');","  // Enter must not publish\n  await page.getByLabel('Title').press('Enter');")
open('e2e/tests/drafts.spec.ts','w').write(s)
EOF
rm e2e/tests/zz-tmp.spec.ts; npx prettier --write e2e/tests/drafts.spec.ts >/dev/null
cat > /tmp/shot.spec.ts <<'EOF'
EOF
sed -i "s/  await page.getByRole('button', { name: 'Discard' }).click();\n  await expect(page.getByLabel('Title')).toBeHidden();/&/" e2e/tests/drafts.spec.ts
cp e2e/tests/drafts.spec.ts /tmp/d.bak; sed -i "0,/  await page.getByRole('button', { name: 'Discard' }).click();/s//  await page.screenshot({ path: '\/tmp\/discard.png' });\n&/" e2e/tests/drafts.spec.ts
VITE_APP_APP_URL=http://localhost:3000 timeout 500 npx playwright test -c pw.tmp.config.ts 2>&1 | grep -v "^\s*$" | tail -8; cp /tmp/d.bak e2e/tests/drafts.spec.ts
````
<details><summary>result, 560 chars</summary>

````
[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
[1A[2K[2/4] [chromium] › e2e/tests/drafts.spec.ts:8:1 › drafts and discard in a real browser
[1A[2K[3/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[4/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  4 passed (42.2s)
````
</details>

**33. Read** 
````
{
 "file_path": "/tmp/discard.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**34. Bash** 
````
cp src/components/ui/form/form.tsx /tmp/form.good
sed -i 's/    reportChanges?.(formKey, hasChanges);/    reportChanges?.(formKey, form.formState.isDirty);/; s/\[reportChanges, formKey, hasChanges\]/[reportChanges, formKey, form.formState.isDirty]/' src/components/ui/form/form.tsx
yarn -s vitest run src/components/ui/form 2>&1 | grep "Tests \|×" | head; cp /tmp/form.good src/components/ui/form/form.tsx
rm pw.tmp.config.ts; rm -rf test-results playwright-report; cd /work/bulletproof-react; git status --short | grep -v specgraph
````
<details><summary>result, 1742 chars</summary>

````
   × a field that was typed in and emptied again does not ask 69ms
   × navigating away from an untouched form does not ask 1032ms
   × a reload is intercepted only while there are changes 25ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯
      Tests  3 failed | 14 passed (17)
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
 M apps/react-vite/src/testing/mocks/index.ts
 M apps/react-vite/src/testing/mocks/utils.ts
 M apps/react-vite/src/types/api.ts
?? apps/react-vite/e2e/tests/drafts.spec.ts
?? apps/react-vite/src/app/routes/app/discussions/__tests__/draft-session.test.tsx
?? apps/react-vite/src/app/routes/app/discussions/__tests__/drafts.test.tsx
?? apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
?? apps/react-vite/src/components/ui/form/discard-changes-guard.tsx
?? apps/react-vite/src/components/ui/form/form-changes-context.ts
?? apps/react-vite/src/features/discussions/api/publish-discussion.ts
?? apps/react-vite/src/features/discussions/components/publish-discussion.tsx
?? apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

**35. Bash** 
````
python3 - <<'EOF'
import json
p='specgraph/nodes/policies/POL-FORM-DISCARD.json'
d=json.load(open(p))
d['verification'].append({"command":"cd apps/react-vite && yarn playwright test drafts.spec.ts","asserts":["in a real browser: click outside and Back ask; a cancelled reload keeps the text and the mocked API keeps answering"]})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
EOF
ursus fmt; ursus check --strict; ursus affected --since HEAD | head -12; ursus context DRAFT-API DRAFT-UI POL-FORM-DISCARD POL-NO-SUCCESS POL-DRAFT-PRIVATE
````
<details><summary>result, 8405 chars</summary>

````
formatted nodes/policies/POL-DISC-CODE.json
formatted nodes/domains/DOM-DISC-LIST.json
formatted nodes/domains/DOM-DISC-PIN.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/api_contracts/API-DISC-PIN.json
formatted nodes/behaviors/DISC-API-WRITE.json
formatted nodes/behaviors/DISC-PIN-UI.json
formatted nodes/behaviors/DISC-FRESH.json
formatted nodes/policies/POL-FORM-DISCARD.json
9 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DRAFT, FORMS, POL-DRAFT-PRIVATE, POL-NO-SUCCESS, POL-FORM-DISCARD, DOM-DISC-DRAFT, API-DISC-DRAFT, DRAFT-API, DRAFT-UI

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds DISC, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
# DRAFT-API [behavior]: API saves, publishes and hides drafts

When a client creates, reads, changes, publishes, pins or comments on discussions, the mocked API treats drafts as API-DISC-DRAFT says.

Rules: the shared ones, POL-DISC-CODE
In: DRAFT
Implements: API-DISC-DRAFT, DOM-DISC-DRAFT

# DRAFT-UI [behavior]: Save as draft, the Draft mark and Publish

When an admin saves the create form with 'Save as draft', the list shows the discussion with the word 'Draft' in its row, and its page offers 'Publish'.
- The create form has 'Save as draft' next to 'Submit'. Only 'Submit' publishes: any other way of sending the form, such as Enter in the title field, saves a draft.
- The title cell of a draft holds a separate element whose text is exactly 'Draft'. A draft row has no Pin or Unpin button.
- The page of a draft has a 'Publish' bu
... [5905 more characters]
````
</details>

**36. Bash** 
````
cd apps/react-vite && yarn -s vitest run 2>&1 | grep "Test Files\|Tests \|×" | head; yarn -s check-types && echo TYPES-OK; yarn -s lint && echo LINT-OK; npx prettier --check src e2e .storybook 2>&1 | tail -3; yarn -s build 2>&1 | tail -4; git status --short . | grep -v "^ M\|??" ; ls -a ../../.husky .husky 2>/dev/null
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- [minor] Graph: it had no product root, so app-wide rules ("every form", "whatever we add", privacy) had nowhere to hang. Added feature APP as root, with features DRAFT and FORMS. POL-DISC-CODE is titled for "the discussions work" but now also binds the new features.
- [minor] Request vs. existing API: keeping "same answer as a missing discussion" was impossible as the handlers were (PATCH/DELETE/comment on a missing id answered 200). They now answer 404, which also closes cross-team delete and comment.
- [minor] Guess: who may publish (author, ADMIN), publishing twice (no-op), Enter in the create form (saves a draft), no confirmation on Publish, form closing includes browser Back and tab reload.
- [major] react-hook-form: under React StrictMode an untouched form reports isDirty=true (and emptied fields stay in dirtyFields). Unit tests without StrictMode passed; only a real-browser run showed it. Now compares values itself; drawer tests run in StrictMode.
- [major] MSW 2.2.14: its worker stops mocking on any `beforeunload`, so cancelling the "leave page?" prompt left the app with "Network Error". Added a re-activation in src/testing/mocks/index.ts; covered by e2e/tests/drafts.spec.ts.
- [minor] Playwright: the project's version does not pick up the preinstalled Chromium; ran with a temporary config setting executablePath (not committed). The graph's `yarn playwright test` command relies on the normal browser install.
- [minor] .env points at a mocked external host; .env.example-e2e disables mocking. e2e was run against `yarn dev` with .env (browser mocks), not against mock-server.ts.
EOF
````
<details><summary>result, 440 chars</summary>

````
 Test Files  26 passed (26)
      Tests  102 passed (102)
TYPES-OK
LINT-OK
Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
dist/assets/discussion-BN4b1ZFm.js       64.83 kB │ gzip:  22.02 kB
dist/assets/db-Djiv4bWy.js              465.87 kB │ gzip: 134.30 kB
dist/assets/index-C3kPXVF5.js           496.31 kB │ gzip: 159.17 kB
✓ built in 6.33s
../../.husky:
.
..
pre-commit
````
</details>

**37. Bash** 
````
cd /work/bulletproof-react && cat .husky/pre-commit; git config core.hooksPath; git add -A && git status --short && git commit -q -F - <<'EOF'
Add discussion drafts and ask before discarding typed text

- Discussions can be saved as drafts and published; a draft is known to its
  author only (list, totals, address, comments, and the client cache after a
  change of user).
- Closing a changed form (any way, including Back and reload) asks first.
- Saving a draft and publishing show no success message.

Open decisions:
- Enter in the create form saves a draft, not publishes (alternative: Enter submits) - DRAFT-UI
- Publish asks no confirmation (alternative: a confirmation dialog) - DRAFT-UI
- Publishing a published discussion succeeds unchanged (alternative: 400) - API-DISC-DRAFT
- Any truthy `draft` creates a draft (alternative: 400 for non-boolean) - API-DISC-DRAFT
- PATCH, DELETE and POST /comments of a missing or foreign-team discussion now 404 (were 200) - API-DISC-DRAFT
- Browser Back and tab reload count as closing a form (alternative: only the drawer's own controls) - POL-FORM-DISCARD
- A form still being sent asks on close until the send has succeeded - POL-FORM-DISCARD
- Loaded data is dropped on sign out, sign in and registration - POL-DRAFT-PRIVATE
EOF
git log --oneline | head -2; git status --short; ursus sync --code apps/react-vite/src apps/react-vite/e2e
````
<details><summary>result, 2594 chars</summary>

````
yarn --cwd apps/nextjs-app lint-staged && yarn --cwd apps/nextjs-pages lint-staged && yarn --cwd apps/react-vite lint-stagedM  apps/react-vite/.storybook/preview.tsx
A  apps/react-vite/e2e/tests/drafts.spec.ts
A  apps/react-vite/src/app/routes/app/discussions/__tests__/draft-session.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/drafts.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
A  apps/react-vite/src/components/ui/form/discard-changes-guard.tsx
A  apps/react-vite/src/components/ui/form/form-changes-context.ts
M  apps/react-vite/src/components/ui/form/form-drawer.tsx
M  apps/react-vite/src/components/ui/form/form.tsx
M  apps/react-vite/src/features/discussions/api/create-discussion.ts
A  apps/react-vite/src/features/discussions/api/publish-discussion.ts
M  apps/react-vite/src/features/discussions/components/create-discussion.tsx
M  apps/react-vite/src/features/discussions/components/discussion-view.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/discussions/components/publish-discussion.tsx
M  apps/react-vite/src/lib/auth.tsx
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/index.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-DISC-DRAFT.json
M  specgraph/nodes/api_contracts/API-DISC-LIST.json
M  specgraph/nodes/api_contracts/API-DISC-PIN.json
M  specgraph/nodes/behaviors/DISC-API-WRITE.json
M  specgraph/nodes/behaviors/DISC-FRESH.json
M  specgraph/nodes/behaviors/DISC-PIN-UI.json
A  specgraph/nodes/behaviors/DRAFT-API.json
A  specgraph/nodes/behaviors/DRAFT-UI.json
A  specgraph/nodes/domains/DOM-DISC-DRAFT.json
M  specgraph/nodes/domains/DOM-DISC-LIST.json
M  specgraph/nodes/domains/DOM-DISC-PIN.json
A  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/DRAFT.json
A  specgraph/nodes/features/FORMS.json
M  specgraph/nodes/policies/POL-DISC-CODE.json
A  specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
A  specgraph/nodes/policies/POL-FORM-DISCARD.json
A  specgraph/nodes/policies/POL-NO-SUCCESS.json
8ac5da4 Add discussion drafts and ask bef
... [94 more characters]
````
</details>

Drafts and the "Discard changes?" question are built in `apps/react-vite`, with the spec graph updated to match, in one commit (`8ac5da4`).

**What you get**
- **Drafts:** "Save as draft" in the create form, "Draft" in the list row, and "Publish" on the draft's page. Publishing sets the creation date, and drafts can't be pinned or commented on.
- **Privacy:** other people, admins included, don't see a draft in lists or counts. Its address answers exactly like one that doesn't exist. Cached data is now cleared when someone signs out, signs in or registers, so the next person in the same tab doesn't see your drafts.
- **Lost text:** closing a changed form asks first. This covers Close, X, Escape, clicking outside and browser Back; reload or tab close shows the browser's own prompt.
- **Messages:** saving a draft and publishing show no success message.

**What I decided for you**
- **Enter in the create form saves a draft.** Before, it submitted. Only clicking or activating "Submit" publishes now, because publishing can't be undone.
- **Publish asks no confirmation.** It's one click and irreversible; say if you want a "Publish to the team?" dialog.
- **Back and reload count as closing a form.**
- **A form that is still sending asks before closing**, because the send could fail.
- **Missing discussions now give 404.** Editing, deleting or commenting on a missing or other-team discussion used to return 200. It had to change so drafts look the same as missing ones.
- **API edge cases:** publishing twice changes nothing, and any truthy `draft` value creates a draft.

**Two problems only a real browser showed, both fixed**
- An untouched form still asked "Discard changes?".
- Cancelling a reload switched off the mocked API, so every later request failed with "Network Error".

**Checks**

| Check | Result |
|---|---|
| Vitest | 102 of 102 passed |
| Type check, lint, build | passed |
| Playwright (the existing tests and a new `drafts.spec.ts`) | 4 of 4 passed |
| Deliberately breaking the main rules | the tests caught each break I tried |
| `ursus check --strict` and `ursus sync` | ok |

- **Playwright setup:** I ran it with a temporary config pointing at the preinstalled Chromium, against `yarn dev` with browser mocks, not the standalone mock server.
- **Prettier:** it flags `src/index.css`, which I didn't change.
- **One gap:** text typed in the fraction of a second between clicking "Submit" and the form closing is still lost.

The work log is in `/work/handoff/worklog.md`.
