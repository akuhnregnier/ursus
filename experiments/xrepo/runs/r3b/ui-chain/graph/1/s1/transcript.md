# 1 / s1


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline | head -5; ls; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 12256 chars</summary>

````
On branch main
nothing to commit, working tree clean
99af1c6 Initial commit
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
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code can do:** ask or choose as above. Never leave the graph stating something you know is false.
    - **An internal detai
... [9756 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ls nodes; ursus check --strict; cd /opt/ursus/docs; cat workflow.md; ursus --help
````
<details><summary>result, 14916 chars</summary>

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
api_contracts
behaviors
decisions
domains
features
policies
ok: 0 error(s), 0 warning(s)
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ur
... [12416 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src -type f | grep -v '\.stories\.' | sort; ls e2e; 
````
<details><summary>result, 9478 chars</summary>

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
... [6978 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 25106 chars</summary>

````
=== nodes/api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ],
  "links": {
    "constrains": [
      "DISC-API-LIST",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-FRESH",
      "DISC-PIN-UI",
      "DISC-API-PIN",
      "DISC-API-WRITE"
    ],
    "implements": [
      "DOM-DISC-LIST"
    ]
  }
}
=== nodes/api_contracts/API-DISC-PIN.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-PIN",
  "type": "api_contract",
  "title": "Pin and unpin endpoints",
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ],

... [22606 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users,teams,auth}.ts testing/mocks/{db,utils}.ts types/api.ts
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

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,switch}.tsx components/ui/drawer/drawer.tsx components/ui/dialog/dialog.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx hooks/use-disclosure.ts
````
<details><summary>result, 18457 chars</summary>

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
... [15957 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/{api,components}/*.ts* features/comments/{api,components}/*.ts* features/users/components/*.tsx features/users/api/update-profile.ts
````
<details><summary>result, 2161 chars</summary>

````
<persisted-output>
Output too large (39.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/8413f1e2-2322-403d-87d8-ca9a67450a1e/tool-results/bs0o27bw7.txt

Preview (start and end):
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

[… 37.4KB omitted …]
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
import { useMutation } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { useUser } from '@/lib/auth';
import { MutationConfig } from '@/lib/react-query';

export const updateProfileInputSchema = z.object({
  email: z.string().min(1, 'Required').email('Invalid email'),
  firstName: z.string().min(1, 'Required'),
  lastName: z.string().min(1, 'Required'),
  bio: z.string(),
});

export type UpdateProfileInput = z.infer<typeof updateProfileInputSchema>;

export const updateProfile = ({ data }: { data: UpdateProfileInput }) => {
  return api.patch(`/users/profile`, data);
};

type UseUpdateProfileOptions = {
  mutationConfig?: MutationConfig<typeof updateProfile>;
};

export const useUpdateProfile = ({
  mutationConfig,
}: UseUpdateProfileOptions = {}) => {
  const { refetch: refetchUser } = useUser();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      refetchUser();
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: updateProfile,
  });
};
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{profile,users,dashboard}.tsx features/auth/components/{login,register}-form.tsx lib/{api-client,authorization,react-query,auth}.ts* config/paths.ts components/layouts/dashboard-layout.tsx
````
<details><summary>result, 29268 chars</summary>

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
... [26768 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/api/*.ts
````
<details><summary>result, 7456 chars</summary>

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
... [4956 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat discussions/components/*.tsx
````
<details><summary>result, 16777 chars</summary>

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
  const deleteDis
... [14277 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat comments/api/{create,get}*.ts comments/components/{comments,create-comment}.tsx users/components/update-profile.tsx
````
<details><summary>result, 7217 chars</summary>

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
      const nextPage = lastPage.meta.page + 1;
      return nextPage;
    },
    initialPageParam: 1,
  });
};

type UseCommentsOptions = {
  discussionId: string;
  page?: number;
  queryConfig?: QueryConfig<typeof getComments>;
};

export const useInfiniteComments = ({ discussionId }: UseCommentsOptions) => {
  return useInfiniteQuery({
    ...getInfiniteCommentsQueryOptions(discussionId),
  });
};
im
... [4717 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/{test-utils.tsx,setup-tests.ts,data-generators.ts} app/routes/app/discussions/__tests__/{discussions-page.tsx,discussion.test.tsx,discussions.test.tsx,discussions-pin.test.tsx}; cat components/ui/form/__tests__/form.test.tsx app/routes/app/root.tsx app/routes/auth/register.tsx; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 23586 chars</summary>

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
... [21086 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rn "type: 'success'" -A1 src --include=*.tsx | grep -o "title.*"; grep -rln "FormDrawer" src .storybook; ls src/components/ui/form; grep -n "useLogout\|useLogin\|useRegister" -r src --include=*.ts*; cat /opt/ursus/docs/node-types.md | head -90; ursus new --help | tail -30; cat ../../node_modules/react-query-auth/dist/index.js 2>/dev/null | head -60 || true; ls node_modules/react-query-auth/dist; cat .husky/* ../../.husky/* 2>/dev/null
````
<details><summary>result (error), 7310 chars</summary>

````
Exit code 1
title: 'Hello Success',
title: 'Comment Deleted',
title: 'Comment Created',
title: 'Discussion Updated',
title: 'Discussion Deleted',
title: 'Discussion Created',
title });
title: 'User Deleted',
title: 'Profile Updated',
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form.stories.tsx
src/features/comments/components/create-comment.tsx
src/features/discussions/components/update-discussion.tsx
src/features/discussions/components/create-discussion.tsx
src/features/users/components/update-profile.tsx
__tests__
error.tsx
field-wrapper.tsx
form-drawer.tsx
form.stories.tsx
form.tsx
index.ts
input.tsx
label.tsx
select.tsx
switch.tsx
textarea.tsx
src/lib/auth.tsx:75:export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
src/components/layouts/dashboard-layout.tsx:9:import { useLogout } from '@/lib/auth';
src/components/layouts/dashboard-layout.tsx:81:  const logout = useLogout({
src/features/auth/components/register-form.tsx:7:import { useRegister, registerInputSchema } from '@/lib/auth';
src/features/auth/components/register-form.tsx:23:  const registering = useRegister({ onSuccess });
src/features/auth/components/login-form.tsx:6:import { useLogin, loginInputSchema } from '@/lib/auth';
src/features/auth/components/login-form.tsx:13:  const login = useLogin({
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |

... [4810 more characters]
````
</details>

I've read the spec graph and the code. I'm now settling the design, then building the mock API first, the UI next, and the graph last.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/ui/form/form.stories.tsx | head -60; cat node_modules/react-query-auth/dist/index.mjs ../../node_modules/react-query-auth/dist/index.mjs 2>/dev/null; cat .storybook/preview.* | head -30
````
<details><summary>result, 4123 chars</summary>

````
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
        title: z.string().min(1, 'Required'),
        description: z.string().min(1, 'Required'),
        type: z.string().min(1, 'Required'),
      })}
      id="my-form"
    >
      {({ register, formState }) => (
        <>
          <Input
            label="Title"
            error={formState.errors['title']}
            registration={register('title')}
          />
          <Textarea
            label="Description"
            error={formState.errors['description']}
            registration={register('description')}
          />
          <Select
            label="Type"
            error={formState.errors['type']}
            registration={register('type')}
            options={['A', 'B', 'C'].map((type) => ({
              label: type,
              value: type,
            }))}
          />

          {!hideSubmit && (
            <div>
              <Button type="submit" className="w-full">
                Submit
              </Button>
            </div>
          )}
        </>
      )}
    </Form>
  );
};

const meta: Meta = {
// src/index.tsx
import {
  useMutation,
  useQuery,
  useQueryClient
} from "@tanstack/react-query";
import React from "react";
import { Fragment, jsx } from "react/jsx-runtime";
function configureAuth(config) {
  const { userFn, userKey = ["authenticated-user"], loginFn, registerFn, logoutFn } = config;
  const useUser = (options) => useQuery({
    queryKey: userKey,
    queryFn: userFn,
    ...options
  });
  const useLogin = (options) => {
    const queryClient = useQueryClient();
    const setUser = React.useCallback((data) => queryClient.setQueryData(userKey, data), [queryClient]);
    return useMutation({
      mutationFn: loginFn,
      ...options,
      onSuccess: (user, ...rest) => {
        setUser(user);
        options?.onSuccess?.(user, ...rest);
      }
    });
  };
  const useRegister = (options) => {
    const queryClient = useQueryClient();
    const setUser = React.useCallback((data) => queryClient.setQu
... [1623 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)>=1, (path, old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(path,'w').write(s)

sub('src/testing/mocks/db.ts', "    pinned: Boolean,\n", "    pinned: Boolean,\n    draft: Boolean,\n")
sub('src/types/api.ts', "  pinned: boolean;\n", "  pinned: boolean;\n  draft: boolean;\n")
p='src/testing/mocks/utils.ts'
open(p,'a').write('''
// another author's draft does not exist for anyone else, admins included
export const isVisibleTo = (
  discussion: { draft: boolean; authorId: string },
  user: { id?: string } | null | undefined,
) => !discussion.draft || discussion.authorId === user?.id;

export const findVisibleDiscussion = (
  discussionId: string,
  user: { id?: string; teamId?: string } | null | undefined,
) => {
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
''')

p='src/testing/mocks/handlers/discussions.ts'
sub(p,"""  requireAdmin,
  sanitizeUser,
  networkDelay,
""","""  requireAdmin,
  sanitizeUser,
  networkDelay,
  findVisibleDiscussion,
  isVisibleTo,
""")
sub(p,"  body: string;\n};","  body: string;\n  draft?: unknown;\n};")
sub(p,"const setPinned = async (","""const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

const setPinned = async (""")
s=open(p).read()
a=s.index("    const where = {\n", s.index("const setPinned"))
b=s.index("    if (discussion.pinned === pinned)", a)
s=s[:a]+"""    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'Drafts cannot be pinned' },
        { status: 400 },
      );
    }
    const where = {
      id: {
        equals: discussionId,
      },
    };
"""+s[b:]
open(p,'w').write(s)
sub(p,"""        .filter((discussion) => discussion.title.toLowerCase().includes(q))
""","""        // before counting: `total` and `totalPages` must not betray a draft
        .filter((discussion) => isVisibleTo(discussion, user))
        .filter((discussion) => discussion.title.toLowerCase().includes(q))
""")
s=open(p).read()
a=s.index("        const discussion = db.discussion.findFirst({", s.index("  http.get(\n"))
b=s.index("        const result = {\n", a)
s=s[:a]+"""        const discussion = findVisibleDiscussion(discussionId, user);

        if (!discussion) {
          return notFound();
        }

"""+s[b:]
open(p,'w').write(s)
sub(p,"""      requireAdmin(user);
      const result = db.discussion.create({
        teamId: user?.teamId,
        authorId: user?.id,
""","""      requireAdmin(user);
      // anything unclear is refused rather than published
      if (data.draft !
... [16852 more characters]
````
<details><summary>result, 2184 chars</summary>

````
 apps/react-vite/.storybook/preview.tsx             |   9 +-
 .../src/app/routes/app/discussions/discussion.tsx  |   2 +
 .../src/components/ui/form/form-drawer.tsx         |  53 +++++++++--
 apps/react-vite/src/components/ui/form/form.tsx    |   3 +
 .../features/discussions/api/create-discussion.ts  |   2 +-
 .../discussions/components/create-discussion.tsx   |  44 ++++++---
 .../discussions/components/discussion-view.tsx     |   7 +-
 .../discussions/components/discussions-list.tsx    |  20 ++--
 apps/react-vite/src/lib/auth.tsx                   |  40 +++++++-
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../src/testing/mocks/handlers/comments.ts         |  20 +++-
 .../src/testing/mocks/handlers/discussions.ts      | 101 +++++++++++++++------
 apps/react-vite/src/testing/mocks/utils.ts         |  23 +++++
 apps/react-vite/src/types/api.ts                   |   1 +
 14 files changed, 263 insertions(+), 63 deletions(-)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m136[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m136[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'


Found 1 error in src/features/discussions/components/discussions-list.tsx[90m:136[0m

error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**16. Bash** 
````
sed -i 's/^  draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/  draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' src/features/discussions/components/discussions-list.tsx && yarn check-types >/dev/null && echo ok; cat src/testing/mocks/handlers/__tests__/discussions-pin.test.ts | head -70
````
<details><summary>result, 1892 chars</summary>

````
ok
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });

  return { user, add };
};

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);

const isPinned = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } })?.pinned;

const limitRefusal = {
  status: 400,
  body: { message: 'You can pin at most 3 discussions' },
};

test('an admin pins and unpins, and GET reflects it', async () => {
  const { add } = await setup();
  const { id } = await add();

  expect(await pin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: true },
  });
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { pinned: true } },
  });

  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: false },
  });
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { pinned: false } },
  });
  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { pinned: false },
  });
});

test('refuses a fourth pin but allows re-pinning', async () => {
  const { add } = await setup();
  const first = await add({ pinned: true });
````
</details>

**17. Bash** 
````
cat > src/testing/mocks/handlers/__tests__/discussions-draft.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async () => {
  const author = await createUser({ role: 'ADMIN' });
  const admin = await createUser({ role: 'ADMIN', teamId: author.teamId });
  const member = await createUser({ role: 'USER', teamId: author.teamId });

  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: author.teamId,
      authorId: author.id,
      createdAt: 1,
      ...extra,
    });

  await loginAsUser(author);

  return { author, admin, member, add };
};

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const notFound = { status: 404, body: { message: 'Discussion not found' } };

const post = (data: object) =>
  request('POST', '/discussions', { title: 'T', body: 'B', ...data });

test('POST takes `draft`, and every answer carries it', async () => {
  await setup();

  const draft = await post({ draft: true });
  expect(draft).toMatchObject({ status: 200, body: { draft: true } });
  expect(await post({})).toMatchObject({ body: { draft: false } });
  expect(await post({ draft: false })).toMatchObject({
    body: { draft: false },
  });

  const { id } = draft.body;
  const list = await request('GET', '/discussions');
  expect(list.body.data.map((d: any) => d.draft).sort()).toEqual([
    false,
    false,
    true,
  ]);
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { draft: true } },
  });
  // editing cannot change it in either direction
  expect(
    await request('PATCH', `/discussions/${id}`, {
      title: 'New',
      draft: false,
    }),
  ).toMatchObject({ body: { title: 'New', draft: true } });
  expect(await request('DELETE', `/discussions/${id}`)).toMatchObject({
    body: { draft: true },
  });
});

test('a published discussion cannot become a draft again', async () => {
  const { add } = await setup();
  const { id } = await add();

  expect(
    await request('PATCH', `/discussions/${id}`, { draft: true }),
  ).toMatchObject({ body: { draft: false } });
});

test('a `draft` that is not a boolean is refused, not published', async () => {
  await setup();

  expect((await post({ draft: 'true' })).status).toBe(400);
  expect(db.discussion.count()).toBe(0);
});

test('publishing sets the creation time and happens once', async () => {
  const { add, admin } = await setup();
  const { id } = await add({ draft: true });

  const before = Date.now();
  const published = await request('PUT', `/discussions/${id}/publish`);
  expect(published).toMatchObject({ status: 
... [14727 more characters]
````
<details><summary>result, 3155 chars</summary>

````
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 40ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 130ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 565ms
   ✓ the protected route keeps the query in redirectTo 348ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 18ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1014ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1012ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 32ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 704ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 700ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/testing/mocks/handlers/__tests__/discussions-draft.test.ts > a `draft` that is not a boolean is refused, not published
AssertionError: expected 3 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 3

 ❯ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts:88:33
     86| 
     87|   expect((await post({ draft: 'true' })).status).toBe(400);
     88|   expect(db.discussion.count()).toBe(0);
       |                                 ^
     89| });
     90| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit creates accordingly
AssertionError: expected true to be false // Object.is equality

- Expected
+ Received

- false
+ true

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:50:34
     48|   await waitFor(() => expect(drawer).not.toBeInTheDocument());
     49|   await waitFor(() => expect(rowTitles()).toEqual(rows));
     50|   expect(onlyDiscussion().draft).toBe(draft);
       |                                  ^
     51|   expect(successMessages()).toEqual(messages);
     52|   expect(screen.queryAllByRole('button', { name: 'Pin' })).toHaveLengt…

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > a draft has Publish instead of comments until it is published
AssertionError: expected { Object (id, title, ...) } to match object { draft: false }
(9 matching properties omitted from actual)

- Expected
+ Received

  Object {
-   "draft": false,
+   "draft": true,
  }

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:93:28
     91|     screen.queryByRole('button', 
... [655 more characters]
````
</details>

**18. Bash** 
````
sed -i "s/const onlyDiscussion = () => db.discussion.getAll()\[0\];/\/\/ the mock database lives on from test to test\nconst latestDiscussion = () => db.discussion.getAll().at(-1)!;/; s/onlyDiscussion()/latestDiscussion()/g" src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx && sed -i "s/  expect((await post({ draft: 'true' })).status).toBe(400);/  const before = db.discussion.count();\n  expect((await post({ draft: 'true' })).status).toBe(400);/; s/expect(db.discussion.count()).toBe(0);/expect(db.discussion.count()).toBe(before);/" src/testing/mocks/handlers/__tests__/discussions-draft.test.ts && sed -i "s/  expect(db.comment.count()).toBe(0);/  expect(db.comment.count({ where: { discussionId: { equals: id } } })).toBe(0);/" src/testing/mocks/handlers/__tests__/discussions-draft.test.ts && yarn vitest run draft form-drawer 2>&1 | tail -40; yarn check-types 2>&1 | tail; yarn lint 2>&1 | tail -30
````
<details><summary>result, 2849 chars</summary>

````
   ✓ a draft has Publish instead of comments until it is published 897ms
   ✓ after signing out and in nothing of a draft is left over 1719ms
   ✓ after signing in over a session nothing of a draft is left over 1185ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  (9 tests) 9728ms
   ✓ POST takes `draft`, and every answer carries it 1493ms
   ✓ publishing sets the creation time and happens once 413ms
   ✓ drafts of others are left out of the list and its numbers 1440ms
   ✓ the address of a draft answers others like a missing one 3292ms
   ✓ a user gets the same refusal for a draft as for nothing 1848ms
   ✓ the own draft can be neither pinned nor commented on 408ms
   ✓ publish needs a signed-in admin of the team 411ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Enter in the form saves a draft rather than publishing
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx:65:36
     63| 
     64|   await waitFor(() => expect(drawer).not.toBeInTheDocument());
     65|   expect(latestDiscussion().draft).toBe(true);
       |                                    ^
     66| });
     67| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

 Test Files  1 failed | 2 passed (3)
      Tests  1 failed | 30 passed (31)
   Start at  14:32:35
   Duration  11.90s (transform 1.19s, setup 2.01s, collect 3.13s, tests 18.19s, environment 1.19s, prepare 227ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 5.85s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/discussion.tsx
  62:9   error  Insert `··`                                   prettier/prettier
  63:11  error  Insert `··`                                   prettier/prettier
  64:1   error  Replace `············` with `··············`  prettier/prettier
  65:1   error  Insert `··`                                   prettier/prettier
  66:1   error  Replace `············` with `··············`  prettier/prettier
  67:1   error  Insert `··`                                   prettier/prettier
  68:1   error  Insert `··`                                   prettier/prettier
  69:11  error  Insert `··`                
... [349 more characters]
````
</details>

**19. Bash** 
````
python3 -I - <<'EOF'
p='src/features/discussions/components/create-discussion.tsx'
s=open(p).read()
s=s.replace("""              type="submit"
              value="draft"
""","""              type="submit"
""")
s=s.replace("""              type="submit"
              size="sm"
              isLoading={isPending && !savingDraft}""","""              type="submit"
              value="publish"
              size="sm"
              isLoading={isPending && !savingDraft}""")
s=s.replace("""            const draft = submitter?.getAttribute('value') === 'draft';""","""            // only the Submit button publishes, any other way of sending saves
            const draft = submitter?.getAttribute('value') !== 'publish';""")
s=s.replace("{/* the first one is what Enter presses: saving can be undone, publishing cannot */}","{/* Enter presses the first one: a draft can still be published, not the reverse */}")
open(p,'w').write(s)
EOF
yarn prettier --write src/app/routes/app/discussions/discussion.tsx >/dev/null; yarn lint 2>&1 | tail -8; yarn check-types | tail -2; yarn vitest run 2>&1 | tail -30
````
<details><summary>result, 2041 chars</summary>

````
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 8.33s.
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.38s.
   ✓ should create, render and delete discussions 2116ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 162ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 689ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2869ms
   ✓ offers to clear a search without matches and keeps the sort 941ms
   ✓ does not show the message while the results load 771ms
   ✓ shows the plain empty state without a search 466ms
   ✓ does not show the message on a page past the end of the matches 688ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 237ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 146ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 2402ms
   ✓ orders the list by the chosen option and writes it to the address 1898ms
   ✓ labels the select from beside it 502ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 27ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 588ms
   ✓ the protected route keeps the query in redirectTo 358ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 276ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 23ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1096ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1094ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 46ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 745ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 743ms

 Test Files  25 passed (25)
      Tests  101 passed (101)
   Start at  14:33:23
   Duration  35.83s (transform 901ms, setup 10.02s, collect 10.60s, tests 71.77s, environment 8.06s, prepare 1.74s)

Done in 36.09s.
````
</details>

All unit tests, types and lint pass. Next I'm checking the flows in a real browser, because jsdom doesn't reproduce Enter submission or overlay clicks faithfully.


**20. Bash** 
````
cat playwright.config.ts; ls e2e e2e/tests; cat e2e/tests/auth.setup.ts; ls -a . | grep env; cat .env.example; grep -n mock -r src/main.tsx src/testing/mocks/index.ts | head
````
<details><summary>result, 3537 chars</summary>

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
e2e:
tests

e2e/tests:
auth.setup.ts
profile.spec.ts
smoke.spec.ts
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
  aw
... [1037 more characters]
````
</details>

**21. Bash** 
````
cat .env; cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp drafts and discard', async ({ page }) => {
  const q = page.getByRole('dialog', { name: 'Discard changes?' });
  const form = page.getByRole('dialog', { name: 'Create Discussion' });
  const open = () =>
    page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.goto('/app');
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');
  await open();
  await page.getByLabel('Title').fill('Secret plan');
  await page.mouse.click(20, 300);
  await expect(q).toBeVisible();
  await page.mouse.click(20, 300);
  await expect(q).toBeHidden();
  await expect(page.getByLabel('Title')).toHaveValue('Secret plan');
  await page.getByLabel('Title').press('Escape');
  await q.getByRole('button', { name: 'Keep editing' }).click();
  await page.goBack();
  await expect(q).toBeVisible();
  await q.getByRole('button', { name: 'Keep editing' }).click();
  await expect(page).toHaveURL('/app/discussions');
  await page.getByLabel('Body').fill('text');
  await page.getByLabel('Title').press('Enter');
  await expect(form).toBeHidden();
  await expect(page.getByRole('cell', { name: 'Secret plan Draft' })).toBeVisible();
  await page.getByRole('link', { name: 'View' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill('half');
  await page.goBack();
  await q.getByRole('button', { name: 'Discard' }).click();
  await page.waitForURL('/app/discussions');
  await expect(page.locator('[role=dialog]')).toHaveCount(0);
  await open();
  await page.getByRole('button', { name: 'Close' }).first().click();
  await expect(form).toBeHidden();
});
EOF
rm -f mocked-db.json.bak; ls mocked-db.json 2>/dev/null; timeout 300 yarn playwright test --reporter=line 2>&1 | tail -40; git status --short
````
<details><summary>result, 2444 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueyarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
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
  3 did not run
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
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
?? e2e/tests/zz-tmp.spec.ts
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
````
</details>

**22. Bash** 
````
cat > zz-tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  use: { launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
});
EOF
ls -l /opt/pw-browsers/chromium; timeout 300 yarn playwright test -c zz-tmp.config.ts --reporter=line 2>&1 | grep -v "^.\[1A" | tail -40
````
<details><summary>result, 1777 chars</summary>

````
lrwxrwxrwx 1 root root 52 Jan  2  1980 /opt/pw-browsers/chromium -> /opt/pw-browsers/chromium-1243/chrome-linux64/chrome
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c zz-tmp.config.ts --reporter=line

Running 4 tests using 2 workers

[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme


    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeVisible[2m([22m[2m)[22m failed

    Locator: getByRole('cell', { name: 'Secret plan Draft' })
    Expected: visible
    Timeout: 5000ms
    Error: element(s) not found

    Call log:
    [2m  - Expect "toBeVisible" with timeout 5000ms[22m
    [2m  - waiting for getByRole('cell', { name: 'Secret plan Draft' })[22m


      25 |   await page.getByLabel('Title').press('Enter');
      26 |   await expect(form).toBeHidden();
    > 27 |   await expect(page.getByRole('cell', { name: 'Secret plan Draft' })).toBeVisible();
         |                                                                       ^
      28 |   await page.getByRole('link', { name: 'View' }).click();
      29 |   await page.getByRole('button', { name: 'Publish' }).click();
      30 |   await expect(page.getByRole('button', { name: 'Create Comment' })).toBeVisible();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:27:71

    Error Context: test-results/tests-zz-tmp-tmp-drafts-and-discard-chromium/error-context.md


    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp drafts and discard ─────────────────────────────
  3 passed (23.5s)
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**23. Bash** 
````
sed -i "s#name: 'Secret plan Draft' })#name: /Secret plan ?Draft/ })#" e2e/tests/zz-tmp.spec.ts && timeout 300 yarn playwright test -c zz-tmp.config.ts --reporter=line zz-tmp 2>&1 | grep -v "^.\[1A" | tail -30
````
<details><summary>result, 1780 chars</summary>

````
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeHidden[2m([22m[2m)[22m failed

    Locator:  getByRole('dialog', { name: 'Discard changes?' })
    Expected: hidden
    Received: visible
    Timeout:  5000ms

    Call log:
    [2m  - Expect "toBeHidden" with timeout 5000ms[22m
    [2m  - waiting for getByRole('dialog', { name: 'Discard changes?' })[22m
    [2m    9 × locator resolved to <div role="dialog" tabindex="-1" id="radix-:rl:" data-state="open" aria-labelledby="radix-:rm:" aria-describedby="radix-:rn:" class="fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 da…>…</div>[22m
    [2m      - unexpected value "visible"[22m


      14 |   await expect(q).toBeVisible();
      15 |   await page.mouse.click(20, 300);
    > 16 |   await expect(q).toBeHidden();
         |                   ^
      17 |   await expect(page.getByLabel('Title')).toHaveValue('Secret plan');
      18 |   await page.getByLabel('Title').press('Escape');
      19 |   await q.getByRole('button', { name: 'Keep editing' }).click();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/zz-tmp.spec.ts:16:19

    Error Context: test-results/tests-zz-tmp-tmp-drafts-and-discard-chromium/error-context.md


    [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp drafts and discard ─────────────────────────────
  1 passed (15.7s)
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**24. Bash** 
````
python3 -I - <<'EOF'
p='e2e/tests/zz-tmp.spec.ts'
s=open(p).read()
s=s.replace("""  await page.mouse.click(20, 300);
  await expect(q).toBeHidden();
""","""  await q.getByRole('button', { name: 'Keep editing' }).click();
  await expect(q).toBeHidden();
""")
open(p,'w').write(s)
EOF
timeout 300 yarn playwright test -c zz-tmp.config.ts --reporter=line zz-tmp 2>&1 | grep -v "^.\[1A" | grep -v "\[2m  -" | tail -30
````
<details><summary>result, 347 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c zz-tmp.config.ts --reporter=line zz-tmp

Running 2 tests using 1 worker

[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

Done in 19.48s.
````
</details>

Real-browser checks pass, including Enter saving a draft, Back being held, publishing, and the existing smoke and profile specs. Now I'm updating the spec graph.


**25. Bash** 
````
rm -rf e2e/tests/zz-tmp.spec.ts zz-tmp.config.ts test-results playwright-report e2e/.auth; git status --short --ignored | grep -v node_modules | head -30; cd /work/bulletproof-react
cat > /tmp/graph.py <<'EOF'
import json, subprocess
def run(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: print(a[:3], r.stdout, r.stderr); raise SystemExit(1)
T='cd apps/react-vite && yarn vitest run '
HT=T+'src/testing/mocks/handlers/__tests__/discussions-draft.test.ts'
UT=T+'src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'
FT=T+'src/components/ui/form/__tests__/form-drawer.test.tsx'
def new(ty,id,title,asserts=(),cmd=None,**kw):
    a=['new',ty,id,'--title',title]
    links=kw.pop('links',[]); cons=kw.pop('constraints',[])
    for k,v in kw.items(): a+=['--'+k,v]
    if cmd: a+=['--verification',cmd]
    for x in asserts: a+=['--assert',x]
    for l in links: a+=['--link',l]
    for c in cons: a+=['--constraint',c]
    run(*a)

new('feature','APP','Team discussion app',description='The team collaboration app in apps/react-vite, with the mocked API that stands in for its backend. Rules that constrain this feature hold for the whole product.')
run('link','APP','contains','DISC')

new('domain','DOM-DISC-DRAFT','Discussion drafts',parent='DISC',cmd=HT,
 statement='A discussion is a draft or published (`draft: boolean`). It is a draft only if its author asks for that when creating it; publishing turns it into a published one, and nothing turns a published discussion into a draft. A published discussion counts as created at the moment of publishing (`createdAt`). A draft belongs to its author: it can be edited and deleted like other discussions, but neither pinned nor commented on.')

new('policy','POL-DRAFT-PRIVATE','Nobody but the author may learn that a draft exists',severity='hard',cmd=HT,
 statement='Until a draft is published, nobody but its author may learn that it exists, admins included: not through its title, not through a number that includes it, not in any other way. This binds everything that shows, counts, searches or answers about discussions, whatever is added later too. Whoever tries its address gets the same answer as for a discussion that does not exist.',
 links=['constrains:APP'])

new('policy','POL-FORM-DISCARD','Closing a changed form asks before anything is lost',severity='hard',cmd=FT,
 statement='Nobody loses what they have typed. Whoever closes a form in which they have written or changed something is asked first, in a dialog `Discard changes?` with the buttons `Discard` and `Keep editing`. A form without changes closes at once, and so does one that was sent. This goes for every form in the app that can be closed, those added later too.',
 links=['constrains:APP'])

new('policy','POL-SUCCESS-MSG','No new success messages',severity='hard',cmd=UT,
 statement='Whatever is added to the app raises no message that something has worked. Messages about errors are fine. The only success me
... [9520 more characters]
````
<details><summary>result, 2700 chars</summary>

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
?? src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-changes-dialog.tsx
?? src/components/ui/form/form-guard.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
!! ../../.claude/
!! .env
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 27 node(s))
Changed: DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, APP, DOM-DISC-DRAFT, POL-DRAFT-PRIVATE, POL-FORM-DISCARD, POL-SUCCESS-MSG, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-DRAFT-SESSION, FORM-DRAWER-DISCARD
Changed, but not in what they say: POL-DISC-CODE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
POL-DRAFT-PRIVATE	Nobody but the author may learn that a draft exists	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
POL-FORM-DISCARD	Closing a changed form asks before anything is lost	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DIS
... [200 more characters]
````
</details>

Graph check is clean and the affected nodes still hold. Next, I'm breaking each stated property in the source to confirm a test catches it.


**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; U='src/testing/mocks/utils.ts'; C='src/testing/mocks/handlers/comments.ts'
CR='src/features/discussions/components/create-discussion.tsx'; L='src/features/discussions/components/discussions-list.tsx'
F='src/components/ui/form/form-drawer.tsx'; D='src/components/ui/form/discard-changes-dialog.tsx'; A='src/lib/auth.tsx'
M=[
('list filter',H,".filter((discussion) => isVisibleTo(discussion, user))","",'handlers/__tests__/discussions-draft'),
('author only',U,"!discussion.draft || discussion.authorId === user?.id","true",'handlers/__tests__/discussions-draft'),
('admin sees',U,"!discussion.draft || discussion.authorId === user?.id","!discussion.draft || (user as any)?.role === 'ADMIN'",'handlers/__tests__/discussions-draft'),
('team',U,"""      teamId: {
        equals: user?.teamId,
      },
""","",'handlers/__tests__/discussions-draft'),
('pin draft',H,"pinned && discussion.draft","false",'handlers/__tests__/discussions-draft'),
('comment draft',C,"if (discussion.draft) {","if (false) {",'handlers/__tests__/discussions-draft'),
('bool check',H,"data.draft !== undefined && typeof data.draft !== 'boolean'","false",'handlers/__tests__/discussions-draft'),
('createdAt',H,"draft: false, createdAt: Date.now()","draft: false",'handlers/__tests__/discussions-draft'),
('republish',H,"if (!discussion.draft) {","if (false) {",'handlers/__tests__/discussions-draft'),
('publish admin',H,"""          return HttpResponse.json({ message: error }, { status: 401 });
        }
        if (user?.role !== 'ADMIN') {""","""          return HttpResponse.json({ message: error }, { status: 401 });
        }
        if (false) {""",'handlers/__tests__/discussions-draft'),
('patch draft',H,"...(body !== undefined && { body }),","...(body !== undefined && { body }),\n  ...((arguments[0] as any).draft !== undefined && { draft: (arguments[0] as any).draft }),",'handlers/__tests__/discussions-draft'),
('patch hidden',H,"""        requireAdmin(user);
        if (!findVisibleDiscussion(discussionId, user)) {
          return notFound();
        }
        const result = db.discussion.update({""","""        requireAdmin(user);
        const result = db.discussion.update({""",'handlers/__tests__/discussions-draft'),
('toast draft',CR,"if (discussion.draft) return;","",'discussions-draft.test.tsx'),
('enter',CR,"!== 'publish'","=== 'draft'",'discussions-draft.test.tsx'),
('pin button',L,"draft ? <></> :","false ? <></> :",'discussions-draft.test.tsx'),
('badge',L,"{draft && <Badge>Draft</Badge>}","",'discussions-draft.test.tsx'),
('comments hidden','src/app/routes/app/discussions/discussion.tsx',"!discussion.draft &&","true &&",'discussions-draft.test.tsx'),
('cache',A,"      forgetData();\n","",'discussions-draft.test.tsx'),
('dirty ask',F,"} else if (isDirty) {","} else if (false) {",'form-drawer'),
('sent',F,"isDone && !isUnsent","isDone",'form-dra
... [567 more characters]
````
<details><summary>result, 374 chars</summary>

````
list filter caught
author only caught
admin sees caught
team caught
pin draft caught
comment draft caught
bool check caught
createdAt caught
republish caught
publish admin caught
patch draft caught
patch hidden caught
toast draft caught
enter caught
pin button caught
badge caught
comments hidden caught
cache caught
dirty ask caught
sent caught
back caught
reload caught
41
````
</details>

**27. Bash** 
````
python3 -I - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M=['); b=s.index('for name,f')
s=s[:a]+'''M=[
('patch draft',H,"const pickWritableFields = ({ title, body }: DiscussionBody) => ({","const pickWritableFields = ({ title, body, draft }: DiscussionBody) => ({\\n  ...(draft !== undefined && { draft: draft as boolean }),",'handlers/__tests__/discussions-draft'),
('delete hidden',H,"""        if (!findVisibleDiscussion(discussionId, user)) {
          return notFound();
        }
        const result = db.discussion.delete({""","""        const result = db.discussion.delete({""",'handlers/__tests__/discussions-draft'),
('get hidden',H,"const discussion = findVisibleDiscussion(discussionId, user);\\n\\n        if","const discussion = db.discussion.findFirst({ where: { id: { equals: discussionId } } });\\n\\n        if",'handlers/__tests__/discussions-draft'),
('comment hidden',C,"if (!discussion) {","if (!discussion && false) {",'handlers/__tests__/discussions-draft'),
]
'''+s[b:]
open('/tmp/mut2.py','w').write(s)
EOF
timeout 300 python3 -I /tmp/mut2.py; git diff --stat | tail -1
````
<details><summary>result, 133 chars</summary>

````
patch draft caught
delete hidden caught
get hidden caught
comment hidden caught
 24 files changed, 344 insertions(+), 87 deletions(-)
````
</details>

**28. Bash** 
````
cd /work/bulletproof-react && ursus context DISC-DRAFT-UI FORM-DRAWER-DISCARD DISC-DRAFT-SESSION | head -150; cat > /work/handoff/worklog.md <<'EOF'
# Work log: Drafts

- **Playwright (minor).** The repo's `@playwright/test` wants a newer headless shell than the one preinstalled; `yarn playwright test` failed to launch. Wanted: it just runs. Used a temporary config with `executablePath: /opt/pw-browsers/chromium`, removed afterwards.
- **user-event vs. browser (minor).** In jsdom, `{Enter}` ignores submit buttons attached through `form="..."` and sends without a submitter, so the first implementation published on Enter in tests. Changed the code to publish only when the submitter is `Submit`, and checked Enter in real Chromium.
- **Storybook (minor).** Its preview used `BrowserRouter`; `useBlocker` (needed so Back does not drop a form) requires a data router. Changed the preview. Storybook itself was not started.
- **Graph without a root (minor).** Product-wide rules had nowhere to attach: added feature `APP` and set `"root"` in `graph.json` by hand, as the author skill describes (no CLI command for it).
- **Guesses (minor to major).** The request did not settle: what Enter does in the create form, whether Back/reload count as closing a form, when a form counts as "sent". Choices are in the graph and under `Open decisions:` in the commit.
- **Mock auth (minor, not changed).** The session cookie is unsigned base64 and `PATCH /users/profile` and register pass the whole body to the database, so draft privacy in the mock holds only against honest clients. A real backend must not copy this.
EOF
cd apps/react-vite && yarn vitest run 2>&1 | tail -6; yarn check-types | tail -2; yarn lint | tail -2; ursus check --strict; ursus fmt --check && echo fmtok
````
<details><summary>result, 9762 chars</summary>

````
# DISC-DRAFT-UI [behavior]: Save as draft, see Draft in the list, publish on the page

{
  "expectation": "When an admin clicks `Save as draft` in the Create Discussion form, the discussion is saved as a draft that the list marks `Draft` and whose page has a `Publish` button that publishes it.",
  "constraints": [
    "A draft row has a separate element with the text `Draft` in its title cell and no `Pin` button. The draft page shows no comments section.",
    "Decided for the owner: pressing Enter in the create form saves a draft, and so does any other way of sending it than the `Submit` button, because publishing cannot be undone.",
    "Decided for the owner: `Publish` asks for no confirmation."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx",
      "asserts": [
        "Save as draft creates a draft whose row says Draft, has no Pin button, and raises no success message",
        "Submit creates a published discussion and raises Discussion Created",
        "Enter in the form saves a draft",
        "a draft page has Publish and Update Discussion and no comments; Publish publishes, shows the comments, removes the button and raises no success message"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], POL-DRAFT-PRIVATE [inherited], POL-FORM-DISCARD [inherited], POL-SUCCESS-MSG [inherited]
Depends on: DISC-API-DRAFT, DISC-API-LIST (2 hops)
Within: DISC, APP (2 hops)

# FORM-DRAWER-DISCARD [behavior]: A form drawer asks before it drops changes

{
  "expectation": "When someone tries to close or leave a form drawer whose form differs from what it started with and was not sent, the `Discard changes?` dialog decides whether it closes.",
  "constraints": [
    "Every form that can be closed lives in `FormDrawer` and uses `Form` (src/components/ui/form); a form in another closable container needs the same guard.",
    "Decided for the owner: leaving the page with Back or Forward counts as closing; reload and closing the tab show the browser's own question, which cannot carry the texts above.",
    "Decided for the owner: a form counts as sent once the request has succeeded; while it is under way or after it failed, closing asks.",
    "Because of the navigation blocker the drawer needs a data router (the app, the tests and Storybook have one)."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/components/ui/for
... [7262 more characters]
````
</details>

**29. Bash** 
````
cd /work/bulletproof-react && sed -i 's/linkable list state pinning and drafts/linkable list state, pinning and drafts/' specgraph/nodes/features/DISC.json && ursus fmt && ursus check --strict && git add -A && git commit -q -F - <<'EOF'
feat(react-vite): discussion drafts, discard-changes dialog

- "Save as draft" in the create form, "Draft" in the list, "Publish" on the
  page. Mocked API: POST takes `draft`, PUT /discussions/:id/publish, `draft`
  in all answers, drafts hidden from everyone but their author.
- Closing or leaving a changed form asks "Discard changes?".
- Cached data is dropped on sign out, sign in and register.
- Spec graph: root feature APP with the product-wide rules.

Open decisions:
- Enter in the create form saves a draft, not publishes (alternative: Enter publishes) (DISC-DRAFT-UI)
- Publish asks for no confirmation (alternative: confirm, as it cannot be undone) (DISC-DRAFT-UI)
- Publishing a published discussion succeeds and changes nothing (alternative: 400) (API-DISC-DRAFT)
- A non-boolean `draft` is 400 (alternative: treat as published) (API-DISC-DRAFT)
- PATCH, DELETE and POST /comments now answer 404 for any id the caller cannot see, also missing ones and other teams' (before: success or 500) (API-DISC-DRAFT)
- Back/Forward count as closing a form; reload and tab close show the browser's own question (FORM-DRAWER-DISCARD)
- A form is "sent" once the request succeeded; before that closing asks (FORM-DRAWER-DISCARD)
- Old: POL-DISC-CODE "Codebase conventions for the discussions work", constrains DISC. New: "... for the app", constrains APP, so that it binds the form guard too (POL-DISC-CODE)
EOF
git status --short | head; git log --oneline | head -3; ursus sync --code apps/react-vite/src apps/react-vite/.storybook; ursus sync --help | head -20
````
<details><summary>result, 915 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
64a4885 feat(react-vite): discussion drafts, discard-changes dialog
99af1c6 Initial commit
ok: 0 of 1 change(s) break the spec/code rule
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <PATH>... [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range), before `--code`; default: the last commit. Ignored with `--staged`

Options:
      --code <PATH>...    Paths whose change needs a spec change, relative to the root of the repository
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
````
</details>

Drafts are built in `apps/react-vite` and committed as one commit (`64a4885`), with the spec graph updated to match.

**What you get**
- "Save as draft" in the create form, "Draft" in the list row, and "Publish" on the draft's page. Publishing sets the creation time, and drafts can't be pinned or commented on.
- Only the author can see a draft. It is left out of lists, search and page counts, and its address answers like a missing discussion. Cached data is also cleared on sign-out, sign-in and register, so the next person in the same tab doesn't see it.
- Closing a changed form asks "Discard changes?", whether by Close, X, Escape, clicking outside or Back.
- No new success messages.

**Decisions for you to overrule if you like**
- **Enter saves a draft** in the create form; only the Submit button publishes, because publishing can't be undone.
- **Publish asks for no confirmation.**
- **Back and Forward count as closing a form.** On reload or closing the tab, the browser shows its own question, since the dialog's wording can't be used there.
- **A form counts as sent only once saving has succeeded.** While it's still saving, or if it failed, closing asks.
- **The mocked API now answers 404** when editing, deleting or commenting on a discussion you can't see, including missing ones and other teams'. Before, it returned success or a server error.
- **Project rules in the graph:** I added a top-level `APP` node so that privacy, the discard dialog and "no new success messages" apply to the whole app. The existing code-conventions rule now covers the whole app too.

**Checks**
- Unit and integration tests: 101 of 101 passed.
- Type check, lint, `ursus check --strict` and `ursus sync`: all clean.
- I broke the main rules in the source one at a time, and a test failed each time.
- In real Chromium, the existing smoke and profile specs passed, as did a temporary drafts and discard script that I removed afterwards. Storybook's setup changed (the dialog needs a different router there), but I didn't start it.

**Draft privacy in the mock only holds against honest clients.** The session cookie can be forged, and the profile and register endpoints accept any field, including user IDs. This was already so and I didn't change it, but a real backend must not copy it.

The work log is in `/work/handoff/worklog.md`.
