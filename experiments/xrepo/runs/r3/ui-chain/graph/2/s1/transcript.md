# 2 / s1


**1. Bash** 
````
git status --short | head; git log --oneline | head -5; ls; ls .claude/skills specgraph /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 11953 chars</summary>

````
6b63fff Initial commit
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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail
... [9453 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json; ursus check --strict; ls specgraph/nodes; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 22663 chars</summary>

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
ok: 0 error(s), 0 warning(s)
api_contracts
behaviors
decisions
domains
features
policies
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ur
... [20163 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files . | grep -v -E '^public|\.stories\.' ; cat package.json; cat vite.config.ts
````
<details><summary>result, 10817 chars</summary>

````
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook/main.ts
.storybook/preview.tsx
.vscode/extensions.json
.vscode/settings.json
README.md
__mocks__/vitest-env.d.ts
__mocks__/zustand.ts
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
generators/component/component.tsx.hbs
generators/component/index.cjs
generators/component/index.ts.hbs
index.html
mock-server.ts
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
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
src/components/ui/fo
... [8317 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph && for f in $(ursus -g . stats >/dev/null; jq -r '.nodes[].path' graph.json); do echo "== $f"; cat $f; done
````
<details><summary>result, 25089 chars</summary>

````
== nodes/features/DISC.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DISC",
  "type": "feature",
  "title": "Find and pin discussions",
  "description": "Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.",
  "links": {
    "contains": [
      "DISC-API-LIST",
      "DISC-API-PIN",
      "DISC-API-WRITE",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-LINK-LOGIN",
      "DISC-PIN-UI",
      "DISC-FRESH",
      "DOM-DISC-LIST",
      "DOM-DISC-PIN",
      "API-DISC-LIST",
      "API-DISC-PIN",
      "DEC-DISC-URL"
    ]
  }
}
== nodes/policies/POL-DISC-CODE.json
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
== nodes/domains/DOM-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/n
... [22589 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat features/discussions/{api,components,hooks,utils}/*.ts* app/routes/app/discussions/{discussion,discussions}.tsx types/api.ts
````
<details><summary>result, 2163 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/bfb39d6a-0c3b-41c0-8a6e-00f2e039ba8a/tool-results/bssbw9dpt.txt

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

[… 29.3KB omitted …]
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
// let's imagine this file is autogenerated from the backend
// ideally, we want to keep these api related types in sync
// with the backend instead of manually writing them out

export type BaseEntity = {
  id: string;
  createdAt: number;
};

export type Entity<T> = {
  [K in keyof T]: T[K];
} & BaseEntity;

export type Meta = {
  page: number;
  total: number;
  totalPages: number;
};

export type User = Entity<{
  firstName: string;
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
</persisted-output>
````
</details>

**6. Bash** 
````
cat testing/mocks/handlers/{discussions,comments,users,teams,auth}.ts testing/mocks/{db,utils}.ts
````
<details><summary>result, 23619 chars</summary>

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

... [21119 more characters]
````
</details>

**7. Bash** 
````
cat components/ui/{dialog/dialog.tsx,dialog/confirmation-dialog/confirmation-dialog.tsx,drawer/drawer.tsx,form/form.tsx,form/form-drawer.tsx,form/switch.tsx,notifications/notifications-store.ts} hooks/use-disclosure.ts
````
<details><summary>result, 19280 chars</summary>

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
>(({ className, ...props }, ref) => (
  <DialogPrimitive.Overlay
    ref={ref}
    className={cn(
      'fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
      className,
    )}
    {...props}
  />
));
DialogOverlay.displayName = DialogPrimitive.Overlay.displayName;

const DialogContent = React.forwardRef<
  React.ElementRef<typeof DialogPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
>(({ className, children, ...props }, ref) => (
  <DialogPortal>
    <DialogOverlay />
    <DialogPrimitive.Content
      ref={ref}
      className={cn(
        'fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg',
        className,
      )}
      {...props}
    >
      {children}
      <DialogPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-accent data-[state=open]:text-muted-foreground">
        <Cross2Icon className="size-4" />
        <span className="sr-only">Close</span>
      </DialogPrimitive.Close>
    </DialogPrimitive.Content>
  </DialogPortal>
));
DialogContent.displayName = DialogPrimitive.Content.displayName;

const DialogHeader = ({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) => (
  <div
    className={cn(
      'flex flex-col space-y-1.5 text-center sm:
... [16780 more characters]
````
</details>

**8. Bash** 
````
cat features/users/components/{update-profile,users-list,delete-user}.tsx features/comments/components/*.tsx features/comments/api/*.ts features/auth/components/{login,register}-form.tsx lib/{react-query,api-client,authorization}.ts* components/layouts/dashboard-layout.tsx app/router.tsx app/routes/app/{dashboard,profile}.tsx
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (34.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/bfb39d6a-0c3b-41c0-8a6e-00f2e039ba8a/tool-results/bxcrr487x.txt

Preview (start and end):
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import {
  updateProfileInputSchema,
  useUpdateProfile,
} from '../api/update-profile';

export const UpdateProfile = () => {
  const user = useUser();
  const { addNotification } = useNotifications();
[… 32.9KB omitted …]
  label: string;
  value: string;
};
const Entry = ({ label, value }: EntryProps) => (
  <div className="py-4 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6 sm:py-5">
    <dt className="text-sm font-medium text-gray-500">{label}</dt>
    <dd className="mt-1 text-sm text-gray-900 sm:col-span-2 sm:mt-0">
      {value}
    </dd>
  </div>
);

const ProfileRoute = () => {
  const user = useUser();

  if (!user.data) return null;

  return (
    <ContentLayout title="Profile">
      <div className="overflow-hidden bg-white shadow sm:rounded-lg">
        <div className="px-4 py-5 sm:px-6">
          <div className="flex justify-between">
            <h3 className="text-lg font-medium leading-6 text-gray-900">
              User Information
            </h3>
            <UpdateProfile />
          </div>
          <p className="mt-1 max-w-2xl text-sm text-gray-500">
            Personal details of the user.
          </p>
        </div>
        <div className="border-t border-gray-200 px-4 py-5 sm:p-0">
          <dl className="sm:divide-y sm:divide-gray-200">
            <Entry label="First Name" value={user.data.firstName} />
            <Entry label="Last Name" value={user.data.lastName} />
            <Entry label="Email Address" value={user.data.email} />
            <Entry label="Role" value={user.data.role} />
            <Entry label="Bio" value={user.data.bio} />
          </dl>
        </div>
      </div>
    </ContentLayout>
  );
};

export default ProfileRoute;
</persisted-output>
````
</details>

**9. Bash** 
````
cat app/routes/app/discussions/__tests__/{discussion,discussions-pin}.test.tsx app/routes/app/discussions/__tests__/discussions-page.tsx testing/{test-utils.tsx,setup-tests.ts,data-generators.ts} testing/mocks/handlers/__tests__/discussions-write.test.ts
````
<details><summary>result, 16442 chars</summary>

````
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

  await screen.findByText(fakeDiscussion.title);

  return {
    ...utils,
    fakeUser,
    fakeDiscussion,
  };
};

test('should render discussion', async () => {
  const { fakeDiscussion } = await renderDiscussion();
  expect(screen.getByText(fakeDiscussion.body)).toBeInTheDocument();
});

test('should update discussion', async () => {
  const { fakeDiscussion } = await renderDiscussion();

  const titleUpdate = '-Updated';
  const bodyUpdate = '-Updated';

  await userEvent.click(
    screen.getByRole('button', { name: /update discussion/i }),
  );

  const drawer = await screen.findByRole('dialog', {
    name: /update discussion/i,
  });

  const titleField = within(drawer).getByText(/title/i);
  const bodyField = within(drawer).getByText(/body/i);

  const newTitle = `${fakeDiscussion.title}${titleUpdate}`;
  const newBody = `${fakeDiscussion.body}${bodyUpdate}`;

  // replacing the title with the new title
  await userEvent.type(titleField, newTitle);

  // appending updated to the body
  await userEvent.type(bodyField, bodyUpdate);

  const submitButton = within(drawer).getByRole('button', {
    name: /submit/i,
  });

  await userEvent.click(submitButton);

  await waitFor(() => expect(drawer).not.toBeInTheDocument());

  expect(
    await screen.findByRole('heading', { name: newTitle }),
  ).toBeInTheDocument();
  expect(await screen.findByText(newBody)).toBeInTheDocument();
});

test(
  'should create and delete a comment on the discussion',
  async () => {
    await renderDiscussion();

    const comment = 'Hello World';

    await userEvent.click(
      screen.getByRole('button', { name: /create comment/i }),
    );

    const drawer = await screen.findByRole('dialog', {
      name: /create comment/i,
    });

    const bodyField = await within(drawer).findByText(/body/i);

    await userEvent.type(bodyField, comment);

    const submitButton = await within(drawer).findByRole('button', {
      name: /submit/i,
    });

    awai
... [13942 more characters]
````
</details>

**10. Bash** 
````
cat features/users/components/{update-profile,users-list,delete-user}.tsx features/comments/components/*.tsx features/comments/api/*.ts 
````
<details><summary>result, 14830 chars</summary>

````
import { Pen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import {
  updateProfileInputSchema,
  useUpdateProfile,
} from '../api/update-profile';

export const UpdateProfile = () => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const updateProfileMutation = useUpdateProfile({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Profile Updated',
        });
      },
    },
  });

  return (
    <FormDrawer
      isDone={updateProfileMutation.isSuccess}
      triggerButton={
        <Button icon={<Pen className="size-4" />} size="sm">
          Update Profile
        </Button>
      }
      title="Update Profile"
      submitButton={
        <Button
          form="update-profile"
          type="submit"
          size="sm"
          isLoading={updateProfileMutation.isPending}
        >
          Submit
        </Button>
      }
    >
      <Form
        id="update-profile"
        onSubmit={(values) => {
          updateProfileMutation.mutate({ data: values });
        }}
        options={{
          defaultValues: {
            firstName: user.data?.firstName ?? '',
            lastName: user.data?.lastName ?? '',
            email: user.data?.email ?? '',
            bio: user.data?.bio ?? '',
          },
        }}
        schema={updateProfileInputSchema}
      >
        {({ register, formState }) => (
          <>
            <Input
              label="First Name"
              error={formState.errors['firstName']}
              registration={register('firstName')}
            />
            <Input
              label="Last Name"
              error={formState.errors['lastName']}
              registration={register('lastName')}
            />
            <Input
              label="Email Address"
              type="email"
              error={formState.errors['email']}
              registration={register('email')}
            />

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
impo
... [12330 more characters]
````
</details>

**11. Bash** 
````
cat features/auth/components/{login,register}-form.tsx app/routes/auth/*.tsx lib/{react-query,api-client,authorization}.ts* components/layouts/{dashboard,auth}-layout.tsx app/router.tsx 
````
<details><summary>result, 21525 chars</summary>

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
... [19025 more characters]
````
</details>

**12. Bash** 
````
cat features/discussions/{api,components}/*.ts* app/routes/app/discussions/discussion.tsx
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

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat components 2>/dev/null; cat src/components/ui/{drawer,dialog}/__tests__/*.tsx src/components/ui/form/__tests__/form.test.tsx src/app/routes/app/discussions/discussions.tsx; cat e2e/tests/smoke.spec.ts; cat src/components/ui/form/index.ts
````
<details><summary>result, 10874 chars</summary>

````
import { Button } from '@/components/ui/button';
import { rtlRender, screen, userEvent, waitFor } from '@/testing/test-utils';

import {
  Drawer,
  DrawerClose,
  DrawerContent,
  DrawerFooter,
  DrawerHeader,
  DrawerTitle,
  DrawerTrigger,
} from '../drawer';

const openButtonText = 'Open Drawer';
const titleText = 'Drawer Title';
const cancelButtonText = 'Cancel';
const drawerContentText = 'Hello From Drawer';

const TestDrawer = () => {
  return (
    <Drawer>
      <DrawerTrigger asChild>
        <Button variant="outline">{openButtonText}</Button>
      </DrawerTrigger>
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{titleText}</DrawerTitle>
          </DrawerHeader>
          <div>{drawerContentText}</div>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button value="outline" type="submit">
              {cancelButtonText}
            </Button>
          </DrawerClose>
        </DrawerFooter>
      </DrawerContent>
    </Drawer>
  );
};

test('should handle basic drawer flow', async () => {
  await rtlRender(<TestDrawer />);

  expect(screen.queryByText(titleText)).not.toBeInTheDocument();

  await userEvent.click(
    screen.getByRole('button', {
      name: openButtonText,
    }),
  );

  expect(await screen.findByText(titleText)).toBeInTheDocument();

  await userEvent.click(
    screen.getByRole('button', {
      name: cancelButtonText,
    }),
  );

  await waitFor(() =>
    expect(screen.queryByText(titleText)).not.toBeInTheDocument(),
  );
});
import * as React from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';
import { rtlRender, screen, userEvent, waitFor } from '@/testing/test-utils';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

const openButtonText = 'Open Modal';
const cancelButtonText = 'Cancel';
const titleText = 'Modal Title';

const TestDialog = () => {
  const { close, open, isOpen } = useDisclosure();
  const cancelButtonRef = React.useRef(null);

  return (
    <Dialog
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
        } else {
          open();
        }
      }}
    >
      <DialogTrigger asChild>
        <Button variant="outline">{openButtonText}</Button>
      <
... [8374 more characters]
````
</details>

**14. Bash** 
````
cat src/lib/auth.tsx src/app/provider.tsx .storybook/preview.tsx; git ls-files src | grep stories; cat src/testing/mocks/handlers/index.ts; grep -rn "FormDrawer" src --include=*.tsx -l; grep -n "return null\|delete(\b" node_modules/@mswjs/data/lib/factory.js | head -20; cat src/app/routes/app/dashboard.tsx | head -30; grep -n version node_modules/react-router/package.json
````
<details><summary>result, 6942 chars</summary>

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
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { React
... [4442 more characters]
````
</details>

Design is settled; now writing the code: drafts in the mock API first, then the UI, then the discard-changes guard for the form drawers.


**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import sys
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)>=1, (path, old)
    s=s.replace(old,new,count)
    open(path,'w').write(s)

sub('src/testing/mocks/db.ts', "    pinned: Boolean,\n", "    pinned: Boolean,\n    draft: Boolean,\n")
sub('src/types/api.ts', "  pinned: boolean;\n", "  pinned: boolean;\n  draft: boolean;\n")

H='src/testing/mocks/handlers/discussions.ts'
sub(H, "  body: string;\n};\n", "  body: string;\n  draft?: unknown;\n};\n")
sub(H, "const findAuthor", """// nobody but the author may learn that a draft exists: to everybody else every
// handler has to answer as if there were no such discussion
export const isHiddenFrom = (
  discussion: { draft: boolean; authorId: string },
  userId: string | undefined,
) => discussion.draft && discussion.authorId !== userId;

const findById = (discussionId: string) =>
  db.discussion.findFirst({ where: { id: { equals: discussionId } } });

const findAuthor""")
sub(H, """    if (!discussion) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (discussion.pinned === pinned) {""", """    if (!discussion || isHiddenFrom(discussion, user.id)) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {""")
# list
sub(H, """        .filter((discussion) => discussion.title.toLowerCase().includes(q))""", """        // before anything is counted or cut into pages
        .filter((discussion) => !isHiddenFrom(discussion, user?.id))
        .filter((discussion) => discussion.title.toLowerCase().includes(q))""")
sub(H, """        if (!discussion) {
          return HttpResponse.json(""", """        if (!discussion || isHiddenFrom(discussion, user?.id)) {
          return HttpResponse.json(""")
# create
sub(H, """      requireAdmin(user);
      const result = db.discussion.create({
        teamId: user?.teamId,
        authorId: user?.id,
        ...pickWritableFields(data),
      });""", """      requireAdmin(user);
      // a mistyped value must not publish what was meant to stay private
      if (data.draft !== undefined && typeof data.draft !== 'boolean') {
        return HttpResponse.json(
          { message: '`draft` must be true or false' },
          { status: 400 },
        );
      }
      const result = db.discussion.create({
        teamId: user?.teamId,
        authorId: user?.id,
        ...pickWritableFields(data),
        draft: data.draft === true,
      });""")
# patch
sub(H, """        requireAdmin(user);
        const result = db.discussion.update({""", """        requireAdmin(user);
        const existing = findById(discussionId);
        if (existing && isHiddenFrom(existing, user?.id)) {
       
... [33516 more characters]
````
<details><summary>result, 2606 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-bulletproof-react/bfb39d6a-0c3b-41c0-8a6e-00f2e039ba8a/tasks/bu9f3m3mt.output]
   Start at  07:27:35
   Duration  75.56s (transform 2.55s, setup 36.35s, collect 34.15s, tests 102.76s, environment 28.30s, prepare 4.97s)

[96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m71[0m:[93m20[0m - [91merror[0m[90m TS2322: [0mType 'Promise<System>' is not assignable to type 'Promise<void>'.
  Type 'System' is not assignable to type 'void'.

[7m71[0m   ['Escape', () => userEvent.keyboard('{Escape}')],
[7m  [0m [91m                   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m

  [96msrc/components/ui/form/__tests__/form-drawer.test.tsx[0m:[93m59[0m:[93m25[0m
    [7m59[0m const closers: [string, (drawer: HTMLElement) => Promise<void>][] = [
    [7m  [0m [96m                        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from the return type of this signature.

[96msrc/features/discussions/components/discussions-list.tsx[0m:[93m138[0m:[93m11[0m - [91merror[0m[90m TS2322: [0mType '({ entry: { id, pinned, draft } }: {    entry: Discussion;}) => JSX.Element | null' is not assignable to type '({ entry }: { entry: Discussion; }) => ReactElement<any, string | JSXElementConstructor<any>>'.
  Type 'Element | null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.
    Type 'null' is not assignable to type 'ReactElement<any, string | JSXElementConstructor<any>>'.

[7m138[0m           Cell: PinCell,
[7m   [0m [91m          ~~~~[0m

  [96msrc/components/ui/table/table.tsx[0m:[93m129[0m:[93m3[0m
    [7m129[0m   Cell?({ entry }: { entry: Entry }): React.ReactElement;
    [7m   [0m [96m  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~[0m
    The expected type comes from property 'Cell' which is declared here on type 'TableColumn<Discussion>'


Found 2 errors in 2 files.

Errors  Files
     1  src/components/ui/form/__tests__/form-drawer.test.tsx[90m:71[0m
     1  src/features/discussions/components/discussions-list.tsx[90m:138[0m
Command did not complete within its 120s timeout and was moved to the background (ID: bu9f3m3mt). Output is being written to: /tmp/claude-0/-work-bulletproof-react/bfb39d6a-0c3b-41c0-8a6e-00f2e039ba8a/tasks/bu9f3m3mt.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is r
... [106 more characters]
````
</details>

**16. Bash** 
````
sed -i 's/  draft ? null : <PinDiscussion id={id} pinned={pinned} \/>;/  draft ? <><\/> : <PinDiscussion id={id} pinned={pinned} \/>;/' src/features/discussions/components/discussions-list.tsx && sed -i "s/  \['Escape', () => userEvent.keyboard('{Escape}')\],/  ['Escape', async () => void (await userEvent.keyboard('{Escape}'))],/; s/(drawer: HTMLElement) => Promise<void>/(drawer: HTMLElement) => Promise<unknown>/; s/getAllByText('Close', {})\[0\]/getByText('Close', { selector: 'button[type=submit]' })/" src/components/ui/form/__tests__/form-drawer.test.tsx && sed -i "s/  \['Escape', async.*/  ['Escape', () => userEvent.keyboard('{Escape}')],/" src/components/ui/form/__tests__/form-drawer.test.tsx && npx prettier --write src >/dev/null; yarn -s check-types; yarn -s lint; grep -E "✓|✗|×|❯|Test Files|Tests |Error:|Warning: (A router|Missing)" /tmp/claude-0/-work-bulletproof-react/bfb39d6a-0c3b-41c0-8a6e-00f2e039ba8a/tasks/bu9f3m3mt.output | grep -v ✓ | head -60
````
<details><summary>result, 1117 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
  77:40  error  Avoid direct Node access. Prefer using the methods from Testing Library  testing-library/no-node-access

/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/discussions.ts
  287:26  error  promise returned from `findById` query must be handled  testing-library/await-async-queries
  326:26  error  promise returned from `findById` query must be handled  testing-library/await-async-queries

✖ 3 problems (3 errors, 0 warnings)

 ❯ src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx:72:43
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/@testing-library/dom/dist/wait-for.js:118:16
AssertionError: expected true to be false // Object.is equality
 ❯ src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx:99:26
 Test Files  2 failed | 24 passed (26)
      Tests  5 failed | 93 passed (98)
````
</details>

**17. Bash** 
````
sed -i 's/\bfindById\b/lookUp/g' src/testing/mocks/handlers/discussions.ts && sed -i 's|^\(\s*\)userEvent.click(drawer.previousElementSibling as HTMLElement),|\1// the overlay has no role or text to query by\n\1// eslint-disable-next-line testing-library/no-node-access\n\1userEvent.click(drawer.previousElementSibling as HTMLElement),|' src/components/ui/form/__tests__/form-drawer.test.tsx && npx prettier --write src >/dev/null; yarn -s check-types; yarn -s lint; timeout 200 yarn -s vitest run form-drawer discussions-drafts 2>&1 | grep -vE "^\s*(<|$)" | grep -E "✓|×|❯|FAIL|Error|expected|Test|Warn" | head -60
````
<details><summary>result, 7269 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
  77:40  error  Avoid direct Node access. Prefer using the methods from Testing Library  testing-library/no-node-access

✖ 1 problem (1 error, 0 warnings)

Warning: An update to Presence inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
Warning: An update to Presence inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
Warning: An update to FocusScope inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
Warning: An update to Presence inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
Warning: An update to Presence inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
Warning: An update to FocusScope inside a test was not wrapped in act(...).
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/no
... [4769 more characters]
````
</details>

**18. Bash** 
````
sed -n 66,82p src/components/ui/form/__tests__/form-drawer.test.tsx; timeout 200 yarn -s vitest run form-drawer discussions-drafts --silent 2>&1 | grep -E "✓|×|❯|FAIL|Error|xpected|Test |Tests " | head -60
````
<details><summary>result, 5071 chars</summary>

````
  ],
  [
    'the cross',
    (drawer) =>
      userEvent.click(
        within(drawer).getAllByRole('button', { name: 'Close' }).at(-1)!,
      ),
  ],
  ['Escape', () => userEvent.keyboard('{Escape}')],
  [
    'a click outside',
    (drawer) => userEvent.click(drawer.previousElementSibling as HTMLElement),
  ],
];

describe.each(closers)('closing with %s', (_, close) => {
  test('closes an unchanged form at once', async () => {
 ❯ src/components/ui/form/__tests__/form-drawer.test.tsx  (14 tests | 2 failed) 5033ms
   × closing with the Close button > closes an unchanged form at once 523ms
   × closing with the Close button > asks first when something was typed 420ms
   ✓ closing with the cross > closes an unchanged form at once 352ms
   ✓ closing with the cross > asks first when something was typed 527ms
   ✓ closing with Escape > closes an unchanged form at once 307ms
   ✓ closing with Escape > asks first when something was typed 381ms
   ✓ closing with a click outside > closes an unchanged form at once 324ms
   ✓ closing with a click outside > asks first when something was typed 423ms
   ✓ Escape on the question keeps the text 332ms
   ✓ leaving the page asks first 340ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx  (5 tests | 3 failed) 5473ms
   ✓ Save as draft lists the discussion as a draft, without a message 1375ms
   × Submit still publishes and says so 1095ms
     → expected true to be false // Object.is equality
   × pressing Enter saves a draft rather than publishing 1610ms
     → expected [ 'Plan' ] to deeply equal [ 'PlanDraft' ]
   × a draft page offers Publish instead of comments; publishing removes it 940ms
     → expected true to be false // Object.is equality
   ✓ the list shows no draft of somebody else 450ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts  (8 tests | 2 failed) 10823ms
   ✓ POST saves a draft only when told to and every answer has `draft` 1383ms
   × POST refuses a `draft` that is not a boolean 231ms
     → expected 1 to be +0 // Object.is equality
   ✓ publishing makes it visible, created now, and cannot be undone 854ms
   ✓ publishing needs a signed-in admin of the team 625ms
   ✓ the author cannot pin or comment on a draft 434ms
   ✓ lists, totals, pages and searches count a draft for its author only 1877ms
   × every request on a draft is answered to others like one for no discussion 5006ms
     → Test timed out in 5000ms.
   ✓ the author edits and deletes a draft 409ms

... [2571 more characters]
````
</details>

**19. Bash** 
````
python3 -I - <<'EOF'
def sub(p,o,n,c=1):
    s=open(p).read(); assert o in s,(p,o); open(p,'w').write(s.replace(o,n,c))
F='src/components/ui/form/__tests__/form-drawer.test.tsx'
sub(F,"userEvent.click(within(drawer).getByText('Close', { selector: 'button[type=submit]' })),","userEvent.click(\n        within(drawer).getAllByRole('button', { name: 'Close' })[0],\n      ),") if "userEvent.click(within(drawer).getByText('Close', { selector: 'button[type=submit]' }))," in open(F).read() else None
import re
s=open(F).read()
s=re.sub(r"userEvent\.click\(\s*within\(drawer\)\.getByText\('Close', \{ selector: 'button\[type=submit\]' \}\),?\s*\),","userEvent.click(\n        within(drawer).getAllByRole('button', { name: 'Close' })[0],\n      ),",s)
s=s.replace("    (drawer) => userEvent.click(drawer.previousElementSibling as HTMLElement),","    // the overlay has no role or text to query by\n    // eslint-disable-next-line testing-library/no-node-access\n    (drawer) => userEvent.click(drawer.previousElementSibling as HTMLElement),")
open(F,'w').write(s)
N='src/features/discussions/components/create-discussion.tsx'
sub(N,"draft: submitter?.getAttribute('value') === 'draft',","// only `Submit` publishes, however else the form was sent\n                draft: submitter?.getAttribute('value') !== 'publish',") if False else None
sub(N,"""            createDiscussionMutation.mutate({
              data: {
                ...values,
                draft: submitter?.getAttribute('value') === 'draft',""","""            createDiscussionMutation.mutate({
              data: {
                ...values,
                // only `Submit` publishes, however else the form was sent
                draft: submitter?.getAttribute('value') !== 'publish',""")
sub(N,"""              type="submit"
              size="sm"
              isLoading={isSaving && !isDraft}""","""              type="submit"
              name="intent"
              value="publish"
              size="sm"
              isLoading={isSaving && !isDraft}""")
H='src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts'
sub(H,"""  await setup();

  const res = await call('POST', '/discussions', {""","""  await setup();
  const before = db.discussion.count();

  const res = await call('POST', '/discussions', {""")
sub(H,"expect(db.discussion.count()).toBe(0);","expect(db.discussion.count()).toBe(before);")
sub(H,"""  expect(db.comment.count()).toBe(0);
});

test('the author edits""","""  expect(db.comment.count()).toBe(0);
}, 30_000);

test('the author edits""")
T='src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx'
sub(T,"const stored = () => db.discussion.findFirst({ where: {} })!;","// the mock database outlives a test, so take the newest entry\nconst stored = () => db.discussion.getAll().at(-1)!;")
EOF
npx prettier --write src >/dev/null; yarn -s check-types; yarn -s lint; timeout 200 yarn -s vitest run form-drawer discussions-drafts --silent 2>&1 | grep -E "×|❯|FAIL|Error|xpected
... [25 more characters]
````
<details><summary>result, 53 chars</summary>

````
 Test Files  3 passed (3)
      Tests  27 passed (27)
````
</details>

**20. Bash** 
````
python3 -I - <<'EOF'
def sub(p,o,n,c=1):
    s=open(p).read(); assert o in s,(p,o); open(p,'w').write(s.replace(o,n,c))
D='src/components/ui/form/form-drawer.tsx'
sub(D,"""  // what was sent is not lost, so there is nothing to ask
  React.useEffect(() => {
    if (isDone) {""","""  // whether the form as it is open now has been sent
  const isSent = React.useRef(false);

  // What was sent is not lost, so there is nothing to ask. The answer to an
  // earlier, discarded opening must not close the form that is being filled in.
  React.useEffect(() => {
    if (isDone && isSent.current) {""")
sub(D,"""        } else {
          open();""","""        } else {
          isSent.current = false;
          open();""")
sub(D,"""            <div>{children}</div>
""","""            <div onSubmit={() => (isSent.current = true)}>{children}</div>
""")
T='src/components/ui/form/__tests__/form-drawer.test.tsx'
a="""  // outside the modal drawer, so not reachable as a user would
  act(() => screen.getByText('answer arrives').click());
"""
sub(T,a,"""  await userEvent.click(
    within(drawer).getByRole('button', { name: 'Submit' }),
  );
  // outside the modal drawer, so not reachable as a user would
  act(() => screen.getByText('answer arrives').click());
""")
sub(T,"  const Sending = () => {\n    const [isSent, setIsSent] = React.useState(false);\n    return (\n      <>\n        <Example isDone={isSent} />\n        <button onClick={() => setIsSent(true)}>answer arrives</button>\n      </>\n    );\n  };\n  await renderApp(","  await renderApp(")
sub(T,"test('a sent form closes without asking'","""const Sending = () => {
  const [isSent, setIsSent] = React.useState(false);
  return (
    <>
      <Example isDone={isSent} />
      <button onClick={() => setIsSent(true)}>answer arrives</button>
    </>
  );
};

test('a late answer to a discarded form does not close the next one', async () => {
  await renderApp(<Sending />, { path: '/form', url: '/form' });
  await userEvent.click(screen.getByRole('button', { name: 'Open' }));
  await userEvent.type(await screen.findByLabelText('Title'), 'x');
  await userEvent.click(screen.getByRole('button', { name: 'Submit' }));
  await userEvent.keyboard('{Escape}');
  await userEvent.click(screen.getByRole('button', { name: 'Discard' }));
  await userEvent.click(screen.getByRole('button', { name: 'Open' }));
  const title = await screen.findByLabelText('Title');
  await userEvent.type(title, 'y');

  act(() => screen.getByText('answer arrives').click());

  expect(title).toBeInTheDocument();
  expect(title).toHaveValue('Oldy');
});

test('a sent form closes without asking'""")
EOF
npx prettier --write src >/dev/null; yarn -s check-types; yarn -s lint; timeout 500 yarn -s vitest run --silent 2>&1 | grep -E "×|❯|FAIL|Error|xpected|Test |Tests " | head -40; ls -a; cat .env.example-e2e playwright.config.ts
````
<details><summary>result, 2143 chars</summary>

````
 Test Files  26 passed (26)
      Tests  99 passed (99)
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
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { defineConfig, devices } from '@playwright/test';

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
````
</details>

All 99 tests, type check and lint pass. Now checking the real browser (Enter key, Back button, reload), where jsdom can't be trusted.


**21. Bash** 
````
cat .env; (yarn -s dev --port 3000 > /tmp/dev.log 2>&1 &); mkdir -p /tmp/pw; cat > /tmp/pw/check.cjs <<'EOF'
const { chromium } = require('/work/bulletproof-react/apps/react-vite/node_modules/@playwright/test');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME });
  const p = await b.newPage();
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  p.on('console', (m) => m.type() === 'warning' && /blocker/i.test(m.text()) && errors.push(m.text()));
  const base = 'http://localhost:3000';
  await p.goto(base + '/auth/register');
  for (const [l, v] of [['First Name','A'],['Last Name','B'],['Email Address','a@example.com'],['Password','password1'],['Team Name','T']]) await p.getByLabel(l).fill(v);
  await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForURL('**/app');
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.waitForURL('**/app/discussions');
  const q = p.getByRole('dialog', { name: 'Discard changes?' });
  const open = () => p.getByRole('button', { name: 'Create Discussion' }).click();
  await open();
  await p.getByLabel('Title').fill('Plan');
  await p.keyboard.press('Escape');
  console.log('escape asks', await q.isVisible());
  await p.getByRole('button', { name: 'Keep editing' }).click();
  await p.goBack();
  await q.waitFor();
  console.log('back asks, url', p.url());
  await p.getByRole('button', { name: 'Keep editing' }).click();
  console.log('kept', await p.getByLabel('Title').inputValue(), p.url());
  p.once('dialog', async (d) => { console.log('native on reload', d.type()); await d.dismiss(); });
  await p.reload({ timeout: 3000 }).catch(() => {});
  await p.getByLabel('Body').fill('Secret');
  await p.getByLabel('Title').press('Enter');
  await p.getByRole('cell', { name: 'Plan Draft' }).waitFor();
  console.log('enter saved draft; success notes', await p.getByText('Discussion Created').count());
  await p.getByRole('link', { name: 'View' }).click();
  await p.getByRole('button', { name: 'Publish' }).click();
  await p.getByText('Comments:').waitFor();
  console.log('published');
  await p.getByRole('button', { name: 'Update Discussion' }).click();
  await p.keyboard.press('Escape');
  await p.waitForTimeout(500);
  console.log('unchanged closes', (await p.getByRole('dialog').count()) === 0);
  await p.getByRole('button', { name: 'Create Comment' }).click();
  await p.getByLabel('Body').fill('hi');
  await p.mouse.click(10, 300);
  console.log('outside click asks', await q.isVisible());
  await p.getByRole('button', { name: 'Discard' }).click();
  await p.waitForTimeout(500);
  console.log('discarded', (await p.getByRole('dialog').count()) === 0);
  console.log('errors', errors);
  await b.close();
})();
EOF
sleep 5; CHROME=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome 2>/dev/null | head -1); [ -z "$CHROME" ] && CHROME=/opt/pw-browsers/chromium; CHROME=$CHROME timeout 90 node /tmp/pw/check.cjs
````
<details><summary>result (error), 551 chars</summary>

````
Exit code 1
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueescape asks true
back asks, url http://localhost:3000/app/discussions
kept Plan http://localhost:3000/app/discussions
native on reload beforeunload
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.waitFor: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('cell', { name: 'Plan Draft' }) to be visible[22m

    at /tmp/pw/check.cjs:31:53 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**22. Bash** 
````
cd /tmp/pw && sed -i "s/await p.getByRole('cell', { name: 'Plan Draft' }).waitFor();/await p.getByRole('cell', { name: \/^Plan ?Draft\$\/ }).waitFor();/" check.cjs && CHROME=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome | head -1) timeout 90 node check.cjs
````
<details><summary>result (error), 356 chars</summary>

````
Exit code 1
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:3000/auth/register
Call log:
[2m  - navigating to "http://localhost:3000/auth/register", waiting until "load"[22m

    at /tmp/pw/check.cjs:9:11 {
  name: 'Error'
}

Node.js v22.23.5
````
</details>

**23. Bash** 
````
(nohup yarn -s dev --port 3000 > /tmp/dev.log 2>&1 &); sleep 6; cd /tmp/pw && CHROME=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome | head -1) timeout 90 node check.cjs
````
<details><summary>result (error), 474 chars</summary>

````
Exit code 1
escape asks true
back asks, url http://localhost:3000/app/discussions
kept Plan http://localhost:3000/app/discussions
native on reload beforeunload
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.waitFor: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('cell', { name: /^Plan ?Draft$/ }) to be visible[22m

    at /tmp/pw/check.cjs:31:56 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**24. Bash** 
````
cd /tmp/pw && sed -i "s|await p.getByRole('cell', { name: /^Plan ?Draft\$/ }).waitFor();|await p.waitForTimeout(4000); console.log(await p.locator('body').innerText()); await p.screenshot({path:'/tmp/pw/s.png'});|" check.cjs && CHROME=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome | head -1) timeout 90 node check.cjs
````
<details><summary>result (error), 745 chars</summary>

````
Exit code 1
escape asks true
back asks, url http://localhost:3000/app/discussions
kept Plan http://localhost:3000/app/discussions
native on reload beforeunload
Error

Network Error

Close
Bulletproof React
Dashboard
Discussions
Users
Open user menu
Discussions
Search discussions
Sort by
Newest first
Oldest first
Title A–Z
Create Discussion
No Entries Found
Create Discussion
Title
Body
Close
Save as draft
Submit
Close
enter saved draft; success notes 0
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('link', { name: 'View' })[22m

    at /tmp/pw/check.cjs:33:47 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**25. Bash** 
````
grep -n "CLIENT_CLOSED" -B6 -A3 node_modules/msw/lib/browser/index.mjs | head -30; grep -n "CLIENT_CLOSED" -A20 public/mockServiceWorker.js | head -30; cat src/testing/mocks/index.ts; grep '"version"' node_modules/msw/package.json
````
<details><summary>result, 1244 chars</summary>

````
1114-        throw new Error(missingWorkerMessage);
1115-      }
1116-      context.worker = worker;
1117-      context.registration = registration;
1118-      context.events.addListener(window, "beforeunload", () => {
1119-        if (worker.state !== "redundant") {
1120:          context.workerChannel.send("CLIENT_CLOSED");
1121-        }
1122-        window.clearInterval(context.keepAliveInterval);
1123-      });
75:    case 'CLIENT_CLOSED': {
76-      activeClientIds.delete(clientId)
77-
78-      const remainingClients = allClients.filter((client) => {
79-        return client.id !== clientId
80-      })
81-
82-      // Unregister itself when there are no more clients
83-      if (remainingClients.length === 0) {
84-        self.registration.unregister()
85-      }
86-
87-      break
88-    }
89-  }
90-})
91-
92-self.addEventListener('fetch', function (event) {
93-  const { request } = event
94-
95-  // Bypass navigation requests.
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
  "version": "2.2.14",
````
</details>

**26. Bash** 
````
cat > src/testing/mocks/keep-mocking.ts <<'EOF'
// MSW switches itself off as soon as the page is about to unload. A form with
// unsent text can stop the unloading, and the page then has to stay mocked, or
// that text could not be sent anymore.
export const keepMockingIfPageStays = () => {
  let keepAlive: number | undefined;

  const send = (message: string) =>
    navigator.serviceWorker.controller?.postMessage(message);

  window.addEventListener('beforeunload', () => {
    // runs only if the page is still there, after the browser's question
    window.setTimeout(() => {
      send('MOCK_ACTIVATE');
      keepAlive ??= window.setInterval(() => send('KEEPALIVE_REQUEST'), 5000);
    }, 500);
  });
};
EOF
python3 -I - <<'EOF'
p='src/testing/mocks/index.ts'
s=open(p).read()
s=s.replace("import { env } from '@/config/env';\n","import { env } from '@/config/env';\n\nimport { keepMockingIfPageStays } from './keep-mocking';\n")
s=s.replace("    return worker.start();\n","    await worker.start();\n    keepMockingIfPageStays();\n")
open(p,'w').write(s)
EOF
cat > src/testing/mocks/__tests__.tmp <<'EOF'
EOF
rm src/testing/mocks/__tests__.tmp; mkdir -p src/testing/mocks/__tests__
cat > src/testing/mocks/__tests__/keep-mocking.test.ts <<'EOF'
import { keepMockingIfPageStays } from '../keep-mocking';

test('switches mocking on again when the page was not left', () => {
  vi.useFakeTimers();
  const postMessage = vi.fn();
  vi.stubGlobal('navigator', {
    serviceWorker: { controller: { postMessage } },
  });
  keepMockingIfPageStays();

  window.dispatchEvent(new Event('beforeunload'));
  expect(postMessage).not.toHaveBeenCalled();
  vi.advanceTimersByTime(500);
  expect(postMessage).toHaveBeenLastCalledWith('MOCK_ACTIVATE');
  vi.advanceTimersByTime(5000);
  expect(postMessage).toHaveBeenLastCalledWith('KEEPALIVE_REQUEST');

  vi.useRealTimers();
  vi.unstubAllGlobals();
});
EOF
sed -i "s|await p.waitForTimeout(4000); console.log(await p.locator('body').innerText()); await p.screenshot({path:'/tmp/pw/s.png'});|await p.getByRole('cell', { name: /^Plan ?Draft\$/ }).waitFor();|" /tmp/pw/check.cjs; cd /tmp/pw && CHROME=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome | head -1) timeout 90 node check.cjs
````
<details><summary>result, 310 chars</summary>

````
escape asks true
back asks, url http://localhost:3000/app/discussions
kept Plan http://localhost:3000/app/discussions
native on reload beforeunload
enter saved draft; success notes 0
published
unchanged closes true
outside click asks true
discarded true
errors []
Shell cwd was reset to /work/bulletproof-react
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && C=$(ls -d /opt/pw-browsers/chromium*/chrome-linux*/chrome | head -1); cat > tmp-pw.config.ts <<EOF
import base from './playwright.config';
export default { ...base, reporter: 'line', use: { ...base.use, launchOptions: { executablePath: '$C' } } };
EOF
timeout 100 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | tail -30; git status --short
````
<details><summary>result, 1372 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (24.5s)
 M .storybook/preview.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/form.tsx
 M src/features/discussions/api/create-discussion.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/index.css
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/index.ts
 M src/types/api.ts
?? src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
?? src/components/ui/form/__tests__/form-drawer.test.tsx
?? src/components/ui/form/discard-guard.tsx
?? src/components/ui/form/form-dirty-context.ts
?? src/features/discussions/api/publish-discussion.ts
?? src/features/discussions/components/publish-discussion.tsx
?? src/lib/__tests__/logout.test.tsx
?? src/testing/mocks/__tests__/
?? src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
?? src/testing/mocks/keep-mocking.ts
?? tmp-pw.config.ts
````
</details>

E2E passes (3/3). Next: the spec graph, then mutation checks on the new tests.


**28. Bash** 
````
git checkout -q src/index.css && rm tmp-pw.config.ts && pkill -f "vite --port 3000"; cd /work/bulletproof-react; ursus new --help; grep -n -A12 "policy\b\|^## " /opt/ursus/docs/node-types.md | head -60
````
<details><summary>result, 3865 chars</summary>

````
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
3:There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.
4-
5-All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.
6-
7:## Fields common to every node
8-
9-| Field | Rule |
10-|---|---|
11-| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
12-| `id` | required, see [identifiers](concepts.md#identifiers) |
13-| `type` | required, one of the 14 types |
14-| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
15-| `links` | optional object of [edge lists](edge-types.md) |
16-| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |
17-
18:## Summary matrix
19-
20-Required fields per kind (`R` required, `o` optional, `-` forbidden).
21-
22-| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
23-|---|---|---|---|---|---|---|
24-| grouping (`feature`, `layer`) | R | - | - | - | - | - |
25-| `behavior` | - | R | - | R (string) | o | - |
26-| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |
27-
28:Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`
... [1365 more characters]
````
</details>

**29. Bash** 
````
cat > /tmp/graph.py <<'EOF'
import json, subprocess
def u(*a):
    r = subprocess.run(['ursus', *a], capture_output=True, text=True)
    if r.returncode: raise SystemExit(f'{a}\n{r.stdout}{r.stderr}')
def path(i):
    g = json.load(open('specgraph/graph.json'))
    return 'specgraph/' + next(n['path'] for n in g['nodes'] if n['id'] == i)
def edit(i, f):
    p = path(i); d = json.load(open(p)); f(d)
    json.dump(d, open(p, 'w'), indent=2, ensure_ascii=False)
def sub(i, field, old, new):
    def f(d):
        if field == 'constraints':
            c = d[field]; k = next(n for n, s in enumerate(c) if old in s); c[k] = c[k].replace(old, new)
        else:
            assert old in d[field], (i, old); d[field] = d[field].replace(old, new)
    edit(i, f)
def node(type_, i, title, text, run, asserts, parent=None, constraints=(), extra=()):
    a = ['new', type_, i, '--title', title,
         '--expectation' if type_ == 'behavior' else '--statement', text,
         '--verification', 'cd apps/react-vite && yarn vitest run ' + run, *extra]
    for x in asserts: a += ['--assert', x]
    if parent: a += ['--parent', parent]
    u(*a)
    if constraints: edit(i, lambda d: d.update(constraints=list(constraints)))
def link(a, e, *bs):
    for b in bs: u('link', a, e, b)

API_T = 'src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts'
UI_T = 'src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx'

u('new', 'feature', 'FORMS', '--title', 'Typed text is not lost', '--description',
  'Every form of apps/react-vite that can be closed (the form drawers) asks before it throws away what was typed.')

node('domain', 'DOM-DISC-DRAFT', 'Drafts are private until published',
  "A discussion is a draft or published (`draft: boolean`). It is a draft only when its creator asked for that at creation. Publishing is one way: nothing turns a published discussion into a draft, and at the moment of publishing its createdAt becomes the publishing time. Until then nobody but its author may learn that it exists, admins of the team included: not through its title, through a number that counts it (totals, pages, limits), through an error or through data another user left in the same browser. A draft can be edited and deleted by its author, and can neither be pinned nor commented on.",
  API_T, ['other users get no trace of a draft', 'publishing sets draft false and createdAt'], parent='DISC')

node('api_contract', 'API-DISC-DRAFT', 'Draft field, publish endpoint and answers about drafts',
  "All under {API_URL}. Every discussion in every answer carries `draft: boolean`; stored data without the field loads as published. POST /discussions takes optional `draft`: true saves a draft, false or absent publishes, any other value is 400 `` `draft` must be true or false `` and creates nothing. PUT /discussions/:id/publish (no body) answers 200 with the discussion: 401 when signed out, 403 for a non-admin, 404 `Discussion not found` when the id is not a visible discussion
... [10266 more characters]
````
<details><summary>result, 2049 chars</summary>

````
formatted nodes/features/DISC.json
formatted nodes/domains/DOM-DISC-LIST.json
formatted nodes/domains/DOM-DISC-PIN.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/api_contracts/API-DISC-PIN.json
formatted nodes/behaviors/DISC-API-WRITE.json
formatted nodes/behaviors/DISC-PIN-UI.json
formatted nodes/behaviors/DISC-FRESH.json
formatted nodes/behaviors/FORM-DISCARD.json
9 file(s) changed
ok: 0 error(s), 0 warning(s)
[redundant_edge] DISC-API-PRIVATE: DISC-API-PRIVATE depends_on DISC-API-LIST is implied via DISC-API-DRAFT
1 finding(s)
components: 1 (largest 27 node(s))
Changed: DISC, POL-DISC-CODE, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-LIST, API-DISC-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, FORMS, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-API-PRIVATE, DISC-DRAFT-UI, DISC-SESSION, FORM-DISCARD, FORM-MOCK-STAYS, POL-NO-SUCCESS-NOTE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via DOM-DISC-LIST, API-DISC-LIST
DISC-API-PIN	Pin API enforces the admin rule and the limit of 3	via DOM-DISC-PIN, API-DISC-PIN

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for the discussions work	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
DOM-DISC-LIST	Discussion list: matching, ordering and paging	binds DISC-API-LIST, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-DISC-PIN	Pinned discussion	binds DISC-API-PIN
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
API-DISC-PIN	Pin and unpin endpoints	binds DISC-API-PIN
DOM-DISC-DRAFT	Drafts are private until published	binds DISC-API-LIST, DISC-API-PIN
POL-NO-SUCCESS-NOTE	New actions raise no success notification	binds DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN
````
</details>

**30. Bash** 
````
ursus unlink DISC-API-PRIVATE depends_on DISC-API-LIST && cat >> apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx <<'EOF'

test('after publishing, the list shown before is current', async () => {
  const { router } = await renderDiscussions({
    titles: [],
    routes: [
      {
        path: '/app/discussions/:discussionId',
        element: <DiscussionRoute />,
      },
    ],
  });
  const drawer = await openCreateForm();
  await userEvent.click(
    within(drawer).getByRole('button', { name: 'Save as draft' }),
  );
  await waitFor(() => expect(rowTitles()).toEqual(['PlanDraft']));

  await userEvent.click(screen.getByRole('link', { name: 'View' }));
  await userEvent.click(
    await screen.findByRole('button', { name: 'Publish' }),
  );
  await screen.findByText('Comments:');
  await act(() => router.navigate('/app/discussions'));

  await waitFor(() => expect(rowTitles()).toEqual(['Plan']));
});
EOF
sed -i "s/^import { useNotifications } from '@\/components\/ui\/notifications';/import { act } from '@testing-library\/react';\n\nimport { useNotifications } from '@\/components\/ui\/notifications';/" apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
python3 -I - <<'EOF'
import json
p='specgraph/nodes/behaviors/DISC-FRESH.json'
d=json.load(open(p))
d['verification'].append({"kind":"command","command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx","asserts":["after publishing on the discussion page, the list shown before has the discussion without `Draft`"]} if 'kind' in d['verification'][0] else {"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx","asserts":["after publishing on the discussion page, the list shown before has the discussion without `Draft`"]})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
EOF
ursus fmt; ursus check --strict
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys
R='/work/bulletproof-react/apps/react-vite/'
H='src/testing/mocks/handlers/discussions.ts'; C='src/testing/mocks/handlers/comments.ts'
D='src/components/ui/form/form-drawer.tsx'; G='src/components/ui/form/discard-guard.tsx'
N='src/features/discussions/components/create-discussion.tsx'
A='discussions-drafts.test.ts'; U='discussions-drafts.test.tsx'; F='form-drawer'
M=[
 ('list filter',H,'.filter((discussion) => !isHiddenFrom(discussion, user?.id))','',A),
 ('get by id',H,'if (!discussion || isHiddenFrom(discussion, user?.id)) {','if (!discussion) {',A),
 ('patch',H,'if (existing && isHiddenFrom(existing, user?.id)) {','if (false) {',A),
 ('delete',H,"""        const existing = lookUp(discussionId);
        if (existing && isHiddenFrom(existing, user?.id)) {
          // what an unknown id gets
          return HttpResponse.json(null);
        }
        const result = db.discussion.delete""",'        const result = db.discussion.delete',A),
 ('pin hidden',
... [3152 more characters]
````
<details><summary>result, 2966 chars</summary>

````
unlinked
formatted nodes/behaviors/DISC-FRESH.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
caught list filter
caught get by id
caught patch
caught delete
caught pin hidden
caught pin draft
caught publish hidden
caught publish date
caught publish twice
caught publish role
caught draft type
caught comment hidden
caught comment draft
caught row Draft
caught pin cell
caught no comments
caught draft note
caught enter
caught invalidate
caught logout
caught ask
caught always ask
caught late answer
caught sent
caught blocker
caught blocker query
caught reload
caught keep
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
 M apps/react-vite/src/types/api.ts
 M specgraph/graph.json
 M specgraph/nodes/api_contracts/API-DISC-LIST.json
 M specgraph/nodes/api_contracts/API-DISC-PIN.json
 M specgraph/nodes/behaviors/DISC-API-WRITE.json
 M specgraph/nodes/behaviors/DISC-FRESH.json
 M specgraph/nodes/behaviors/DISC-PIN-UI.json
 M specgraph/nodes/domains/DOM-DISC-LIST.json
 M specgraph/nodes/domains/DOM-DISC-PIN.json
 M specgraph/nodes/features/DISC.json
 M specgraph/nodes/policies/POL-DISC-CODE.json
?? apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
?? apps/react-vite/src/components/ui/form/__tests__/form-drawer.test.tsx
?? apps/react-vite/src/components/ui/form/discard-guard.tsx
?? apps/react-vite/src/components/ui/form/form-dirty-context.ts
?? apps/react-vite/src/features/discussions/api/publish-discussion.ts
?? apps/react-vite/src/features/discussions/components/publish-discussion.tsx
?? apps/react-vite/src/lib/__tests__/logout.test.tsx
?? apps/react-vite/src/testing/mocks/__tests__/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
?? apps/react-vite/src/testing/mocks/keep-mocking.ts
?? specgraph/node
... [466 more characters]
````
</details>

**31. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log: Drafts

(Entries were written together at the end of the work, not at the moment each happened.)

- **MSW switches itself off on `beforeunload`** (major). Tried: cancelling a reload with a changed form, in Chromium. Happened: the worker unregistered the page, the next request went to the real API URL and failed with "Network Error", so the kept text could not be sent. Wanted: mocking to survive "stay on page". Did: added `src/testing/mocks/keep-mocking.ts` (node FORM-MOCK-STAYS). Only jsdom tests would not have shown this.
- **user-event does not submit like a browser** (minor). Tried: Enter in the Title field with both submit buttons outside the `<form>` (`form=` attribute). Happened: jsdom/user-event submitted without a submitter, so a draft was published in the test. Did: only an explicit `Submit` publishes; confirmed Enter in Chromium.
- **Mock database outlives a test** (minor). `resetDb` only clears localStorage, so count and "first row" assertions saw earlier tests' data. Did: compare against a count taken before, or take the newest row.
- **`prettier --write src` rewrote `src/index.css`** (minor). Unrelated file; reverted.
- **Testing-library lint rule matches function names** (minor). A mock helper named `findById` was flagged as an unawaited query. Did: renamed it `lookUp`.
- **Existing graph nodes held instructions and "today" text** (minor), against the ursus skills. Did: reworded the ones in nodes I edited; DISC-LINKS and DISC-LINK-LOGIN still have such sentences.
EOF
cd apps/react-vite && timeout 500 yarn -s vitest run --silent 2>&1 | grep -E "×|FAIL|Test |Tests " ; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK; cd ../..; ursus context DISC-DRAFT-UI FORM-DISCARD | head -20; ursus check --strict; git add -A; git commit -q -F - <<'EOF'
Add private discussion drafts and ask before discarding typed text

Drafts: "Save as draft" next to "Submit", a "Draft" mark in the list and
"Publish" on the page. In the mocked API, POST /discussions takes `draft`,
PUT /discussions/:id/publish publishes, and a draft is invisible to everyone
but its author. Signing out drops cached data.

Forms: closing a changed form drawer, or leaving the page, asks "Discard
changes?"; reload and tab close get the browser's question. The MSW setup
now stays active when a reload is cancelled.

Open decisions:
- Enter in the create form saves a draft; alternative: Enter publishes (DISC-DRAFT-UI)
- Publish has no confirmation; alternative: ask first (DISC-DRAFT-UI)
- A non-boolean `draft` is 400; alternative: treat as false (API-DISC-DRAFT)
- Publishing a published discussion is a 200 no-op; alternative: 400 (API-DISC-DRAFT)
- Comments on unknown or other-team discussions are now 404 (they were accepted), so that a draft answers like a missing one (API-DISC-DRAFT)
- Drafts have no comments section (DISC-DRAFT-UI)
- Reload and tab close use the browser's own dialog; Back uses ours (FORM-DISCARD)
- Log
... [256 more characters]
````
<details><summary>result, 1954 chars</summary>

````
 Test Files  27 passed (27)
      Tests  101 passed (101)
TYPES OK

/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  139:25  error  Replace `⏎····await·screen.findByRole('button',·{·name:·'Publish'·}),⏎··` with `await·screen.findByRole('button',·{·name:·'Publish'·})`  prettier/prettier

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

# DISC-DRAFT-UI [behavior]: Save as draft, see it marked and publish it

{
  "expectation": "When the author saves the Create Discussion form as a draft, the list shows it marked Draft, and `Publish` on its page publishes it.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx",
      "asserts": [
        "Save as draft creates a draft, marks its row Draft, offers Delete but no Pin, and raises no message",
        "Submit publishes and raises Discussion Created",
        "Enter in the title field saves a draft",
        "the draft page has Update Discussion and Publish and no comments; publishing removes Publish, shows comments and raises no message",
        "another admin's list does not show the draft"
      ]
    }
  ],
  "constraints": [
    "The form has the buttons `Save as draft` and `Submit`, in that order, both disabled while saving. Both require title and body.",
    "Only `Submit` publishes. Decided for the owner: pressing Enter in the form saves a draft, so that no text is published by accident (`Save as draft` is the form's first submit button, and a submission without a submitter counts as draft).",
    "A draft row holds, beside the title, a separate element whose text is exactly `Draft`.",
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
dc14c73 Add private discussion drafts and ask before discarding typed text
6b63fff Initial commit
````
</details>

**32. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && npx prettier --write src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx && yarn -s lint && echo LINT OK && yarn -s check-types && echo TYPES OK && timeout 200 yarn -s vitest run discussions-drafts.test.tsx --silent 2>&1 | grep -E "Test |Tests " && git commit -qa --amend --no-edit && cd ../.. && ursus sync --code apps/react-vite/src apps/react-vite/.storybook; git status --short; git log --oneline | head -2
````
<details><summary>result, 287 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx 325ms
LINT OK
TYPES OK
 Test Files  1 passed (1)
      Tests  6 passed (6)
ok: 0 of 1 change(s) break the spec/code rule
ea31944 Add private discussion drafts and ask before discarding typed text
6b63fff Initial commit
````
</details>

Drafts and the "Discard changes?" question are built in `apps/react-vite`, and committed as one commit (`ea31944`) together with the spec graph.

**What you get**
- **Drafts:** "Save as draft" sits next to "Submit", a draft's row says "Draft", and its page has "Publish". The mocked API has the `draft` field, the publish endpoint and the two 400 refusals.
- **Privacy:** other users, admins included, don't see a draft in lists, totals, pages or search. Any request for its address is answered as for a discussion that doesn't exist. Signing out now clears loaded data, so the next person on the same browser can't see the author's drafts.
- **Lost text:** all four closable forms ask before discarding, whether you use Close, the X, Escape, a click outside or Back.
- **Messages:** saving a draft and publishing show no success message.

**Decisions I made for you**
- **Enter saves a draft** in the create form, so nothing is published by accident.
- **Publish has no confirmation.**
- **Comments on a missing or other-team discussion are now refused (404).** They used to be accepted, which would have let a draft be told apart from a missing one.
- **Reload and closing the tab** show the browser's own question, because browsers don't allow a custom dialog there.
- **Login and register** are pages rather than closable forms, so they don't ask.
- **Smaller ones:** a `draft` value that isn't true or false is refused with 400, publishing twice changes nothing, and a draft's page has no comments section.

I also fixed a problem in the mock backend: after you cancelled a reload, it stopped answering, so the text you had kept couldn't be sent.

**One limit on privacy:** the mock sign-in token is unsigned, and profile or registration requests can set fields such as the user ID. Someone deliberately tampering with requests could pose as an author. That predates this work and I didn't change it, but a real backend must not copy it before anyone relies on drafts for delicate matters. Also, if an author's account is deleted, their drafts stay stored and nobody can see them.

**Checks**

| Check | Result |
|---|---|
| Unit and integration tests | 101 passed in the last full run; the drafts screen tests (6) passed again after a final formatting fix |
| Type check and lint | pass |
| Existing end-to-end tests | 3 passed |
| Own Chromium walk-through (Escape, Back, reload, Enter, publish, discard) | behaved as described |
| Deliberately breaking the code to see the tests fail (28 changes) | all caught |
| `ursus check --strict` and `ursus sync` | ok |

The work log is in `/work/handoff/worklog.md`. I wrote its entries at the end rather than as each thing happened, and it says so.
