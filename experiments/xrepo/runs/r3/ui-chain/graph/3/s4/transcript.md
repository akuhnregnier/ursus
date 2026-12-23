# 3 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -3; git status --short; ls; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 10200 chars</summary>

````
8ae0002 feat(react-vite): activity page, muting discussions, friendlier times
bec6980 feat(react-vite): closed discussions, confirmations, comment counts, former members
17db282 feat(react-vite): discussion drafts and a guard against losing typed text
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
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain
... [7700 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat /opt/ursus/docs/{node-types,edge-types,workflow,minimalism}.md; 
````
<details><summary>result, 29082 chars</summary>

````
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
| `behavior` | - | R | - | R (string) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `statement`, `cat
... [26582 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ls specgraph/nodes; ursus --help; cd apps/react-vite; cat package.json; find src -type f | grep -v node_modules | xargs wc -l; ls e2e
````
<details><summary>result, 21079 chars</summary>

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
    },
    {
      "id": "DRAFT",
      "path": "nodes/features/DRAFT.json",
      "expectedType": "feature"
    },
    {
      "id": "FORM",
      "path": "nodes/features/FORM.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-DRAFT",
      "path": "nodes/domains/DOM-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id
... [18579 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-CLOSED CLOSE-API CLOSE-UI DOM-FORMER FORMER-API FORMER-UI POL-DISC-CODE POL-NOTIFY POL-CONFIRM POL-COUNT POL-ACTIVITY POL-MUTE POL-TIME DOM-ACT DOM-MUTE DOM-DISC-LIST API-DISC-LIST; for f in specgraph/nodes/features/*.json; do cat $f; done
````
<details><summary>result, 26595 chars</summary>

````
# DOM-CLOSED [domain]: Closed discussion

{
  "statement": "A discussion is open or closed (`closed: boolean`, false when created). Only an ADMIN of its team closes it or reopens it. A closed discussion is the record of what was agreed: as long as it is closed nothing in it changes, for nobody, admins included (no new comments, none deleted, no edit of title or body). Deleting the whole discussion, pinning and unpinning stay possible. A draft cannot be closed: it has no comments and nothing agreed yet (decided for the owner). Closing can be taken back by reopening.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts",
      "asserts": [
        "every change to the content of a closed discussion is refused and changes nothing",
        "delete, pin and unpin still work",
        "a draft cannot be closed"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], POL-NOTIFY [inherited], POL-CONFIRM [inherited], POL-COUNT [inherited], POL-ACTIVITY [inherited], POL-MUTE [inherited], POL-TIME [inherited]
Within: CLOSE

# CLOSE-API [behavior]: The mocked API keeps a closed discussion unchanged

{
  "expectation": "When a client closes, reopens or tries to change a discussion, the mocked API does or refuses it exactly as API-CLOSE says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts",
      "asserts": [
        "admin closes and reopens, twice each, and GET and the list reflect it",
        "POST cannot create a closed discussion",
        "new comment, comment deletion and edit are 409 `Discussion is closed` for admin and member and change nothing",
        "after reopening they succeed",
        "pin, unpin and delete work on a closed one",
        "a member gets 403, another team 404, a draft 400 and another admin 404 on a draft",
        "another team cannot delete a comment"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], POL-NOTIFY [inherited], DOM-CLOSED [direct], POL-CONFIRM [inherited], POL-COUNT [inherited], DOM-FORMER [direct], POL-ACTIVITY [inherited], POL-MUTE [inherited], POL-TIME [inherited]
Implements: API-CLOSE, DOM-CLOSED
Depends on: DRAFT-API, DISC-API-LIST (2 hops), DISC-API-PIN (2 hops)
Within: CLOSE

# CLOSE-UI [behavior]: Close and reopen on the page; closed ones offer no changes

{
  "expectation": "When an admin clicks `Close discussion` or `
... [24095 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/comments.ts testing/mocks/db.ts testing/mocks/handlers/index.ts types/api.ts; cat features/comments/api/{get-comments,delete-comment,create-comment}.ts features/comments/components/*.tsx
````
<details><summary>result, 20563 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  findVisibleDiscussion,
  networkDelay,
  requireAuth,
  withAuthor,
  recordActivity,
  DISCUSSION_CLOSED,
} from '../utils';

type CreateCommentBody = {
  body: string;
  discussionId: string;
};

export const commentsHandlers = [
  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const url = new URL(request.url);
      const discussionId = url.searchParams.get('discussionId') || '';
      const page = Number(url.searchParams.get('page') || 1);

      const total = db.comment.count({
        where: {
          discussionId: {
            equals: discussionId,
          },
        },
      });

      const totalPages = Math.ceil(total / 10);

      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map((comment) => withAuthor(comment, user?.teamId));
      return HttpResponse.json({
        data: comments,
        meta: {
          page,
          total,
          totalPages,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as CreateCommentBody;
      const discussion = data.discussionId
        ? findVisibleDiscussion(data.discussionId, user)
        : null;
      if (!discussion) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
          { status: 404 },
        );
      }
      if (discussion.draft) {
        return HttpResponse.json(
          { message: 'You cannot comment on a draft' },
          { status: 400 },
        );
      }
      if (discussion.closed) {
        return HttpResponse.json(
          { message: DISCUSSION_CLOSED },
          { status: 409 },
        );
 
... [18063 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/utils.ts testing/test-utils.tsx testing/data-generators.ts; cat testing/mocks/handlers/discussions.ts; cat testing/mocks/handlers/users.ts
````
<details><summary>result, 26721 chars</summary>

````
import Cookies from 'js-cookie';
import { delay } from 'msw';

import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};

export const networkDelay = () => {
  const delayTime = import.meta.env.TEST
    ? 200
    : Math.floor(Math.random() * 700) + 300;
  return delay(delayTime);
};

const omit = <T extends object>(obj: T, keys: string[]): T => {
  const result = {} as T;
  for (const key in obj) {
    if (!keys.includes(key)) {
      result[key] = obj[key];
    }
  }

  return result;
};

export const sanitizeUser = <O extends object>(user: O) =>
  omit<O>(user, ['password', 'iat']);

export function authenticate({
  email,
  password,
}: {
  email: string;
  password: string;
}) {
  const user = db.user.findFirst({
    where: {
      email: {
        equals: email,
      },
    },
  });

  if (user?.password === hash(password)) {
    const sanitizedUser = sanitizeUser(user);
    const encodedToken = encode(sanitizedUser);
    return { user: sanitizedUser, jwt: encodedToken };
  }

  const error = new Error('Invalid username or password');
  throw error;
}

export const AUTH_COOKIE = `bulletproof_react_app_token`;

export function requireAuth(cookies: Record<string, string>) {
  try {
    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    if (!encodedToken) {
      return { error: 'Unauthorized', user: null };
    }
    const decodedToken = decode(encodedToken) as { id: string };

    const user = db.user.findFirst({
      where: {
        id: {
          equals: decodedToken.id,
        },
      },
    });

    if (!user) {
      return { error: 'Unauthorized', user: null };
    }

    return { user: sanitizeUser(user) };
  } catch (err: any) {
    return { error: 'Unauthorized', user: null };
  }
}

export function requireAdmin(user: any) {
  if (user.role !== 'ADMIN') {
    throw Error('Unauthorized');

... [24221 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/router.tsx config/paths.ts lib/authorization.tsx lib/api-client.ts lib/react-query.ts components/layouts/dashboard-layout.tsx app/routes/app/{activity,users}.tsx app/routes/app/discussions/{discussion,discussions}.tsx
````
<details><summary>result, 19588 chars</summary>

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
          path: paths.app.activity.path,
          lazy: () =>
            import('./routes/app/activity').then(convert(queryClient)),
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
  const queryClient = useQueryCl
... [17088 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/{get-discussions,pin-discussion,get-discussion}.ts features/discussions/components/{discussions-list,discussion-view}.tsx features/users/api/delete-user.ts features/discussions/api/delete-discussion.ts
````
<details><summary>result, 12645 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion, Meta } from '@/types/api';

import { DiscussionListParams } from '../utils/list-params';

export type ListedDiscussion = Discussion & { commentCount: number };

export const getDiscussions = ({
  q,
  sort,
  page = 1,
}: Partial<DiscussionListParams> = {}): Promise<{
  data: ListedDiscussion[];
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
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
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
    mutationFn: pinDiscussion,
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
  return api.get(`/discussions/
... [10145 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form,textarea,discard-changes-guard}.tsx features/activity/components/activity-list.tsx features/activity/api/get-activity.ts
````
<details><summary>result, 14662 chars</summary>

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
  // fields are locked meanwhile: what is typed now would not be sent
  isSending?: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
  // false once the action is no longer possible: an open form stays, so that
  // nothing typed is lost, but it cannot be opened again
  isOffered?: boolean;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  isSending = false,
  triggerButton,
  submitButton,
  isOffered = true,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [isDirty, setIsDirty] = React.useState(false);
  const [isAsking, setIsAsking] = React.useState(false);

  const closeNow = React.useCallback(() => {
    setIsAsking(false);
    close();
  }, [close]);

  React.useEffect(() => {
    if (isDone) {
      closeNow();
    }
  }, [isDone, closeNow]);

  if (!isOffered && !isOpen) return null;

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          // Close button, X, Escape and click outside all end up here
          if (isDirty) {
            setIsAsking(true);
          } else {
            closeNow();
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
          <FormDirtyContext.Provider value={setIsDirty}>
            <fieldset disabled={isSending}>{children}</fieldset>
          </FormDirtyContext.Provider>
        </div>
        <DrawerFooter>
          <DrawerClose asChild>
            <Button variant="outline" type="submit">
              Close
            </Button>
          </DrawerClose>
          {submitButton}
        </DrawerFooter>
        {isOpen && isDirty && (
          <DiscardChangesGuard
            isAsking={isAsking}
       
... [12162 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-page.tsx; sed -n 1,140p app/routes/app/discussions/__tests__/discussions-closed.test.tsx; sed -n 1,80p testing/mocks/handlers/__tests__/discussions-close.test.ts; ursus context POL-DISC-CODE FORM-DISCARD DOM-DRAFT ACT-API | sed -n '/FORM-DISCARD/,+25p'; ursus show DISC-COUNT DISC-FRESH
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute, { clientLoader } from '../discussions';

const PATH = '/app/discussions';

// titles are listed from the oldest to the newest
export const renderDiscussions = async ({
  titles,
  url = PATH,
  withLoader = false,
  routes = [],
}: {
  titles: string[];
  url?: string;
  withLoader?: boolean;
  routes?: object[];
}) => {
  const user = await createUser({ role: 'ADMIN' });
  for (const [index, title] of titles.entries()) {
    await createDiscussion({
      title,
      teamId: user.teamId,
      authorId: user.id,
      createdAt: new Date(2024, 0, 1).getTime() + index * 60_000,
    });
  }

  const utils = await renderApp(<DiscussionsRoute />, {
    user,
    path: PATH,
    url,
    clientLoader: withLoader ? clientLoader : undefined,
    routes: [{ path: '/', element: <p>Home page</p> }, ...routes],
  });

  await screen.findByLabelText('Search discussions', {}, { timeout: 4000 });

  return utils;
};

export const numberedTitles = (prefix: string, count: number) =>
  Array.from(
    { length: count },
    (_, index) => `${prefix} ${String(index + 1).padStart(2, '0')}`,
  );

export const rowTitles = () => {
  const table = screen.queryByRole('table');
  if (!table) return [];
  return within(table)
    .getAllByRole('row')
    .slice(1)
    .map((row) => within(row).getAllByRole('cell')[0].textContent);
};

export const searchBox = () =>
  screen.getByLabelText<HTMLInputElement>('Search discussions');

export const sortSelect = () =>
  screen.getByRole<HTMLSelectElement>('combobox', { name: 'Sort by' });

// the query strings of all list requests from now on
export const recordListRequests = () => {
  const requests: URLSearchParams[] = [];
  server.events.on('request:start', ({ request }) => {
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname.endsWith('/discussions')) {
      requests.push(url.searchParams);
    }
  });
  return requests;
};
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

import { default as DiscussionRoute } from '../discussion';
import { default as DiscussionsRoute } from '../discussions';

const setUp = async ({
  role = 'ADMIN',
  closed = false,
  draft = false,
} = {}) => {
  con
... [7539 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; sed -n 1,50p testing/mocks/handlers/__tests__/discussions-close.test.ts; sed -n 140,260p app/routes/app/discussions/__tests__/discussions-closed.test.tsx; grep -n "every\|type\b\|discussion_pinned" testing/mocks/handlers/__tests__/activity.test.ts | head -20; cat lib/auth.tsx | sed -n 40,92p; ursus show FORM-MOCK-STAY; cat ../../../specgraph/nodes/behaviors/{CLOSE-UI,ACT-UI}.json
````
<details><summary>result, 10817 chars</summary>

````
import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { db } from '../../db';

const send = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const closedAnswer = { status: 409, body: { message: 'Discussion is closed' } };

const setUp = async (discussion: object = {}) => {
  const member = await createUser({ role: 'USER' });
  const admin = await createUser({ role: 'ADMIN', teamId: member.teamId });
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
    title: 'Agreed',
    ...discussion,
  });
  const comment = db.comment.create({
    body: 'Yes',
    authorId: member.id,
    discussionId: id,
  });
  await loginAsUser(admin);
  return { admin, member, id, commentId: comment.id };
};

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

test('an admin closes and reopens, and every answer has closed', async () => {
  const { id } = await setUp();
  const path = `/discussions/${id}/close`;

  for (let i = 0; i < 2; i++) {
    expect(await send('PUT', path)).toMatchObject({
      status: 200,
      body: { id, closed: true },
    });
  }
    ['None', '0 comments'],
    ['One', '1 comment'],
    ['Twelve', '12 comments'],
    ['Limit', '99 comments'],
    ['Over', '99+ comments'],
  ]) {
    expect((await row(title)).getByText(text)).toBeInTheDocument();
  }
  expect((await row('One')).getByText('Closed')).toBeInTheDocument();
  expect((await row('None')).queryByText('Closed')).not.toBeInTheDocument();
});

test('the count in the list follows a new comment', async () => {
  const { user, id } = await setUp();
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });
  await screen.findByText('1 comment');

  await router.navigate(`/app/discussions/${id}`);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Comment' }),
  );
  const drawer = await screen.findByRole('dialog', { name: 'Create Comment' });
  await userEvent.type(within(drawer).getByLabelText('Body'), 'More');
  await userEvent.click(within(draw
... [8317 more characters]
````
</details>

I've read the graph and code and settled the design. Now writing the mocked API for answers and reports.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/api.py <<'EOF'
import re
def sub(f, old, new, n=1):
    s=open(f).read(); assert s.count(old)>=1, (f,old); open(f,'w').write(s.replace(old,new,n))
db='testing/mocks/db.ts'
sub(db,"    discussionId: String,\n    createdAt: Date.now,\n  },\n  activity","""    discussionId: String,
    // at most one comment of a discussion has this
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  // open reports only: a finished one is removed. For the admins and nobody else
  report: {
    id: primaryKey(nanoid),
    reason: String,
    reporterId: String,
    commentId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  activity""")
u='testing/mocks/utils.ts'
sub(u,"""    muted: findMutedIds(user?.id).has(discussion.id),
""","""    muted: findMutedIds(user?.id).has(discussion.id),
    answered:
      db.comment.count({
        where: {
          discussionId: { equals: discussion.id },
          isAnswer: { equals: true },
        },
      }) > 0,
""")
c='testing/mocks/handlers/comments.ts'
sub(c,"""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map""","""      // the answer goes first, before the list is cut into pages. The others
      // stay oldest first, also after one of them was updated in the database
      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        })
        .sort(
          (a, b) =>
            Number(b.isAnswer) - Number(a.isAnswer) ||
            a.createdAt - b.createdAt,
        )
        .slice(10 * (page - 1), 10 * page)
        .map""")
sub(c,"""      const result = db.comment.create({
        authorId: user?.id,
        ...data,
      });""","""      // only these come from the client, anything else (e.g. isAnswer) is ignored
      const result = db.comment.create({
        authorId: user?.id,
        body: data.body,
        discussionId: data.discussionId,
      });""")
sub(c,"""        await persistDb('comment');
        // nothing is deleted when a member names somebody else's comment
        if (result) {""","""        await persistDb('comment');
        // nothing is deleted when a member names somebody else's comment
        if (result) {
          db.report.deleteMany({ where: { commentId: { equals: commentId } } });
          await persistDb('report');""")
sub(c,"""export const commentsHandlers = [""","""const setAnswer = async (
  cookies: Record<string, string>,
  commentId: string,
  isAnswer: boolean,
) => {
  await networkDelay();

  try {
    const { user, error } = requireAuth(cookies);
    if (error) {
      return HttpResponse.json({ message: error }, { status: 401 });
    }
    const comment = db.comment.findFirst({
      where: { id: { 
... [43078 more characters]
````
<details><summary>result, 4536 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-answers.test.tsx
  63:31  error  Use `getBy*` queries rather than `queryBy*` for checking element is present  testing-library/prefer-presence-queries

✖ 1 problem (1 error, 0 warnings)

        [0mby [0m
        [0mTakako_Johnson22[0m
        [0m [0m
        [0mAvraham_Yu53[0m
      [36m</span>[39m
    [36m</div>[39m
    [36m<div[39m
      [33mclass[39m=[32m"ml-auto flex gap-2"[39m
    [36m>[39m
      [36m<button[39m
        [33maria-controls[39m=[32m"radix-:r1a:"[39m
        [33maria-expanded[39m=[32m"false"[39m
        [33maria-haspopup[39m=[32m"dialog"[39m
        [33mclass[39m=[32m"inline-flex items-center justify-center whitespace-nowrap font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-8 rounded-md px-3 text-xs"[39m
        [33mdata-state[39m=[32m"closed"[39m
        [33mtype[39m=[32m"button"[39m
      [36m>[39m
        [36m<span[39m
          [33mclass[39m=[32m"mr-2"[39m
        [36m>[39m
          [36m<svg[39m
            [33mclass[39m=[32m"lucide lucide-flag size-4"[39m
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
            [36m<path[39m
              [33md[39m=[32m"M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"[39m
            [36m/>[39m
            [36m<line[39m
              [33mx1[39m=[32m"4"[39m
              [33mx2[39m=[32m"4"[39m
              [33my1[39m=[32m"22"[39m
              [33my2[39m=[32m"15"[39m
            [36m/>[39m
          [36m</svg>[39m
        [36m</span>[39m
        [36m<span[39m
          [33mclass[39m=[32m"mx-2"[39m
        [36m>[39m
          [0mReport[0m
        [36m</span>[39m
      [36m</button>[39m
    [36m</div>[39m
  [36m</div>[39m
  [36m<div[39m
    [33mclass[39m=[32m"prose 
... [2036 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -E "✓|✗|×|FAIL|Error:|AssertionError|Unable|Expected|Received" | grep -vE "✓" | head -60
````
<details><summary>result, 1507 chars</summary>

````
   × Report is at comments of others and sends the reason 944ms
   × own comments, empty reasons and unknown comments are refused 865ms
   × reports go with their comment or discussion, and only those 617ms
   × other members see the answer and its author but no buttons 665ms
     → Unable to find an element with the text: Answer. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > Report is at comments of others and sends the reason
TestingLibraryElementError: Found multiple elements with the role "button" and name "Close"
 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > own comments, empty reasons and unknown comments are refused
AssertionError: expected { status: 200, …(1) } to deeply equal { status: 400, …(1) }
- Expected
+ Received
 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > reports go with their comment or discussion, and only those
AssertionError: expected 5 to be 2 // Object.is equality
- Expected
+ Received
 FAIL  src/app/routes/app/discussions/__tests__/discussion-answers.test.tsx > other members see the answer and its author but no buttons
TestingLibraryElementError: Unable to find an element with the text: Answer. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/setup-tests.ts; python3 -I - <<'EOF'
def sub(f, old, new, n=1):
    s=open(f).read(); assert old in s, (f,old); open(f,'w').write(s.replace(old,new,n))
t='src/testing/mocks/handlers/__tests__/reports.test.ts'
sub(t,"for (const reason of ['', '   ', 5, undefined]) {","for (const reason of ['', '   ', 5, null]) {")
sub(t,"  const { writer, admin, member, id, commentId } = await setUp();\n  const second","  const { writer, admin, member, id, commentId } = await setUp();\n  // the database is shared by the tests of this file\n  const stored = () =>\n    db.report.count({ where: { discussionId: { equals: id } } });\n  const second")
s=open(t).read(); a=s.index("test('reports go with"); b=s.index("test('closed discussions")
s=s[:a]+s[a:b].replace("expect(db.report.count())","expect(stored())")+s[b:]; open(t,'w').write(s)
u='src/app/routes/app/discussions/__tests__/discussion-answers.test.tsx'
sub(u,"""  for (const [index, body] of ['first', 'second'].entries()) {
    db.comment.create({
      body,
      authorId: other.id,
      discussionId: id,
      createdAt: 1000 + index,
    });
  }
  return { user, other, id };""","""  const [, secondId] = ['first', 'second'].map(
    (body, index) =>
      db.comment.create({
        body,
        authorId: other.id,
        discussionId: id,
        createdAt: 1000 + index,
      }).id,
  );
  return { user, other, id, secondId };""")
sub(u,"const { user, other, id } = await setUp({ starts: false });","const { user, other, id, secondId } = await setUp({ starts: false });")
sub(u,"where: { body: { equals: 'second' } },","where: { id: { equals: secondId } },")
sub(u,"expect(\n      within(items()[0]).queryByText('second'),\n    ).toBeInTheDocument(),","expect(within(items()[0]).getByText('second')).toBeInTheDocument(),") if False else None
import re
s=open(u).read()
s=re.sub(r"within\(items\(\)\[0\]\)\.queryByText\('second'\)","within(items()[0]).getByText('second')",s); open(u,'w').write(s)
r='src/app/routes/app/__tests__/reports.test.tsx'
sub(r,"await userEvent.click(within(drawer).getByRole('button', { name: 'Close' }));","await userEvent.keyboard('{Escape}');")
s=open(r).read()
s=s.replace("expect(db.report.count()).toBe(2);","expect(reportsOf(id)).toBe(2);").replace("expect(db.report.count()).toBe(1);","expect(reportsOf(id)).toBe(1);")
s=s.replace("expect(db.report.getAll()).toMatchObject([","expect(\n    db.report.findMany({ where: { discussionId: { equals: id } } }),\n  ).toMatchObject([")
s=s.replace("const setUp = async","const reportsOf = (id: string) =>\n  db.report.count({ where: { discussionId: { equals: id } } });\n\nconst setUp = async")
open(r,'w').write(s)
EOF
npx prettier --write "src/**/__tests__/*.{ts,tsx}" >/dev/null; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Error|Unable|Expected|Received|Tests |Test Files" | head -30
````
<details><summary>result, 4743 chars</summary>

````
import '@testing-library/jest-dom/vitest';

import { initializeDb, resetDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';

vi.mock('zustand');

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());
beforeEach(() => {
  const ResizeObserverMock = vi.fn(() => ({
    observe: vi.fn(),
    unobserve: vi.fn(),
    disconnect: vi.fn(),
  }));

  vi.stubGlobal('ResizeObserver', ResizeObserverMock);

  window.btoa = (str: string) => Buffer.from(str, 'binary').toString('base64');
  window.atob = (str: string) => Buffer.from(str, 'base64').toString('binary');

  initializeDb();
});
afterEach(() => {
  server.resetHandlers();
  resetDb();
});
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary 
... [2243 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s check-types; echo ct=$?; yarn -s lint; echo lint=$?; yarn -s vitest run > /tmp/v.log 2>&1; echo $?; grep -E "^ +×|^ FAIL|^[A-Za-z]*Error|Tests  |Test Files|^[-+] " /tmp/v.log | head -30
````
<details><summary>result, 71 chars</summary>

````
ct=0
lint=0
0
 Test Files  42 passed (42)
      Tests  180 passed (180)
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react; ursus new --help; cat specgraph/nodes/api_contracts/API-CLOSE.json specgraph/nodes/policies/POL-ACTIVITY.json
````
<details><summary>result, 3240 chars</summary>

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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-CLOSE",
  "type": "api_contract",
  "title": "Close and reopen endpoints, and what a closed discussion refuses",
  "statement": "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; 200 with the discussion, persisted like other writes; closing a closed and reopening an open one change nothing. 401 signed out, 403 for a non-admin, 404 `Discussion not found` for an id the caller cannot see, 400 `You cannot close a draft`. Every Discussion in every answer has `closed`; POST and PATCH ignore it in the request. While closed, PATCH /discussions/:id, POST /comments and DELETE /comments/:id answer 409 `Discussion is closed` and change nothing; the older non-admin refusal of PATCH (500) comes first. DELETE /comments/:id answers 404 `Comment not found` for a comment that does not exist or whose discussion the caller cannot see.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts",
      "asserts": [
        "the statuses and messages above",
        "every answer has closed"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-CLOSED"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ACTIVITY",
  "type": "policy",
  "title": "Whatever is done in a discussion is in the act
... [740 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; sed -n 25,90p app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 1742 chars</summary>

````
    authorId: user.id,
    title: 'Summer party',
  });
  const note = (type: string, createdAt = Date.now()) =>
    db.activity.create({
      type,
      actorId: user.id,
      discussionId: id,
      createdAt,
    });
  return { user, id, note };
};

const render = (user: object, url = '/app/activity') =>
  renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });

const rows = async () =>
  within(await screen.findByRole('list', { name: 'Activity' })).getAllByRole(
    'listitem',
  );

test('each entry says who did what where and when, with a link', async () => {
  const { user, id, note } = await setUp();
  const at = new Date(2026, 2, 3, 14, 5).getTime();
  [
    'discussion_created',
    'discussion_edited',
    'comment_added',
    'comment_deleted',
    'discussion_closed',
    'discussion_reopened',
    'discussion_pinned',
    'discussion_unpinned',
  ].forEach((type, i) => note(type, at + i));

  await render(user);

  expect((await rows()).map((row) => row.textContent)).toEqual(
    [
      'unpinned',
      'pinned',
      'reopened',
      'closed',
      'deleted a comment on',
      'commented on',
      'edited',
      'created',
    ].map((action) => `Ann Lee ${action} Summer party3 Mar 2026, 14:05`),
  );
  expect(
    screen.getAllByRole('link', { name: 'Summer party' })[0],
  ).toHaveAttribute('href', `/app/discussions/${id}`);
});

test('pages of 20, and a page past the end shows the last', async () => {
  const { user, note } = await setUp();
  for (let i = 0; i < 25; i++) note('comment_added', i);

  const { router } = await render(user, '/app/activity?page=9');
````
</details>

Code, tests, lint and types now pass (180 tests). Next I'm writing the graph nodes and updating the rules that answers and reports affect.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; python3 -I - <<'EOF'
p='app/routes/app/__tests__/activity.test.tsx'
s=open(p).read()
s=s.replace("""    'discussion_unpinned',
  ].forEach""","""    'discussion_unpinned',
    'answer_marked',
    'answer_unmarked',
  ].forEach""").replace("""  expect((await rows()).map((row) => row.textContent)).toEqual(
    [
      'unpinned',""","""  expect((await rows()).map((row) => row.textContent)).toEqual(
    [
      'unmarked the answer in',
      'marked an answer in',
      'unpinned',""")
open(p,'w').write(s)
EOF
cd /work/bulletproof-react
cat > /tmp/g.py <<'EOF'
import json,subprocess,glob
T='cd apps/react-vite && yarn vitest run '
H='src/testing/mocks/handlers/__tests__/'
def run(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: print(a[:3], r.stdout, r.stderr)
def path(i): return glob.glob(f'specgraph/nodes/*/{i}.json')[0]
def edit(i,f):
    p=path(i); d=json.load(open(p)); f(d); json.dump(d,open(p,'w'),indent=2)
def new(ty,i,title,parent,cmd=None,asserts=(),constraints=None,links=None,**kw):
    a=['new',ty,i,'--title',title]
    if parent: a+=['--parent',parent]
    for k,v in kw.items(): a+=['--'+k,v]
    if cmd:
        a+=['--verification',T+cmd]
        for x in asserts: a+=['--assert',x]
    run(*a)
    if constraints: edit(i,lambda d:d.__setitem__('constraints',constraints))
    for e,ts in (links or {}).items():
        for t in ts: run('link',i,e,t)

new('feature','ANSWER','Answered questions',None,description='Marking a comment of apps/react-vite as the answer of its discussion, including the mocked API.')
new('domain','DOM-ANSWER','The answer of a discussion','ANSWER',H+'answers.test.ts',['one answer at most, also across replacing','only the starter and admins of the team mark and unmark','a closed discussion keeps its answer'],
 statement="A discussion has at most one answer: one of its comments, marked so. The person who started the discussion and the admins of its team may mark a comment and unmark the marked one; nobody else. Marking another comment replaces the answer. It can be taken back, so it asks nothing. Deleting the answer comment leaves the discussion without an answer. While the discussion is closed the answer cannot be marked, replaced or unmarked (DOM-CLOSED). Decided for the owner: any comment can be the answer, the starter's own included.")
new('api_contract','API-ANSWER','Mark and unmark endpoints, isAnswer and answered','ANSWER',H+'answers.test.ts',['the statuses and messages','isAnswer in comments and answered in discussions, both ignored in requests','the answer is first on page 1'],
 statement="PUT {API_URL}/comments/:commentId/answer marks and DELETE on the same URL unmarks; no body; 200 with the comment; marking the answer and unmarking another comment change nothing. In this order: 401 signed out, 404 `Comment not found` for a comment that does not exist or whose discussion the caller cannot see, 403 `Forbidden` for anybod
... [9610 more characters]
````
<details><summary>result, 4788 chars</summary>

````
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/domains/DOM-CLOSED.json
formatted nodes/api_contracts/API-CLOSE.json
formatted nodes/behaviors/CLOSE-UI.json
formatted nodes/policies/POL-CONFIRM.json
formatted nodes/behaviors/FORMER-UI.json
formatted nodes/domains/DOM-ACT.json
formatted nodes/behaviors/ACT-UI.json
formatted nodes/policies/POL-ACTIVITY.json
formatted nodes/policies/POL-MUTE.json
10 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, API-DISC-LIST, POL-NOTIFY, DOM-CLOSED, API-CLOSE, CLOSE-UI, POL-CONFIRM, POL-COUNT, FORMER-UI, DOM-ACT, ACT-UI, POL-ACTIVITY, POL-MUTE, POL-TIME, ANSWER, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORT, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI, REPORT-PAGE

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
CLOSE-API	The mocked API keeps a closed discussion unchanged	via DOM-CLOSED, API-CLOSE
ACT-API	The mocked API records and lists what is done in discussions	via DOM-ACT
API-ACT	GET /activity	via DOM-ACT

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for apps/react-vite	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY, CLOSE, CLOSE-API, DISC-COUNT, MEMBER, DOM-FORMER, FORMER-API, ACT, API-ACT, ACT-API, DOM-MUTE, API-MUTE, MUTE-API, MUTE-UI
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-NOTIFY	No new success notifications	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DRAFT, FORM, DOM-DRAFT, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY, CLOSE, CLOSE-API, DISC-COUNT, MEMBER, DOM-FORMER, FORMER-API, ACT, API-ACT, ACT-API, DOM-MUTE, API-MUTE, MUTE-API, MUTE-UI
DOM-CLOSED	Closed discussion	binds CLOSE-API, MUTE-API
POL-CONFIRM	What cannot be taken back asks first	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-P
... [2288 more characters]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react; cat specgraph/nodes/behaviors/ACT-API.json specgraph/nodes/api_contracts/API-ACT.json
````
<details><summary>result, 2230 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT-API",
  "type": "behavior",
  "title": "The mocked API records and lists what is done in discussions",
  "expectation": "When a signed-in user changes something in a discussion, the mocked API records the entry of DOM-ACT, and GET /activity lists it as API-ACT says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts",
      "asserts": [
        "every type appears, newest first, with actorName and current title",
        "no entry for a draft, a refusal or a request without effect",
        "a published draft appears as discussion_created",
        "a deleted discussion's entries are removed, others stay",
        "20 per page ordered by createdAt, meta, page past the end, invalid page is 1",
        "other teams see nothing, a removed actor is Former member without their id, signed out is 401"
      ]
    }
  ],
  "links": {
    "implements": [
      "API-ACT",
      "DOM-ACT"
    ],
    "depends_on": [
      "CLOSE-API"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-ACT",
  "type": "api_contract",
  "title": "GET /activity",
  "statement": "GET {API_URL}/activity takes an optional page (positive integer, anything else means 1). 200 body: `{ data: { id, type, actorName, discussionId, discussionTitle, createdAt }[], meta: { page, total, totalPages } }`. It holds the entries (DOM-ACT) of the discussions of the caller's team that the caller has not muted, newest first (of two with the same createdAt the later made leads), 20 per page; total and totalPages count only these, and a page past the end has empty data. actorName is first and last name as they are now (`Former member`, DOM-FORMER) and discussionTitle is the current title. 401 when signed out.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts",
      "asserts": [
        "the fields, order, 20 per page and meta",
        "own team only, 401 signed out, former member"
      ]
    }
  ],
  "links": {
    "implements": [
      "DOM-ACT"
    ]
  }
}
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/h.py <<'EOF'
import json
def sub(f,old,new):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,1))
b='apps/react-vite/src/testing/mocks/handlers/__tests__/'
sub(b+'answers.test.ts',"""  expect(await activityTypes()).toEqual([
    'answer_unmarked',
    'answer_marked',
    'answer_marked',
  ]);""","""  expect(await activityTypes()).toEqual([
    'answer_unmarked',
    'answer_marked',
    'answer_marked',
  ]);
  const { data } = (await send('GET', '/activity')).body;
  expect(data[0].actorName).toBe(`${starter.firstName} ${starter.lastName}`);""")
sub(b+'answers.test.ts',"const { first, second } = await setUp();\n\n  await unmark","const { starter, first, second } = await setUp();\n\n  await unmark")
sub(b+'reports.test.ts',"""  await loginAsUser(admin);
  expect(await list()).toHaveLength(1);
});""","""  await loginAsUser(admin);
  expect(await list()).toHaveLength(1);
  await send('PUT', `/discussions/${id}/mute`);
  expect(await list()).toHaveLength(1);
});""")
H='cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/'
def add(p,c,a):
    d=json.load(open(p)); d['verification'].append({'command':c,'asserts':a}); json.dump(d,open(p,'w'),indent=2)
add('specgraph/nodes/domains/DOM-ACT.json',H+'answers.test.ts',['answer_marked and answer_unmarked are recorded with their actor, nothing for requests without effect'])
add('specgraph/nodes/policies/POL-CONFIRM.json','cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/reports.test.tsx',['Done asks first and Cancel changes nothing'])
add('specgraph/nodes/policies/POL-MUTE.json',H+'reports.test.ts',['muting a discussion does not hide its reports'])
add('specgraph/nodes/behaviors/ACT-UI.json','cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx',['the sentences for marking and unmarking an answer'])
add('specgraph/nodes/behaviors/FORMER-UI.json','cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx',['removing a user drops cached reports'])
EOF
python3 -I /tmp/h.py; cat apps/react-vite/src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx
````
<details><summary>result, 1097 chars</summary>

````
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { act, renderHook } from '@testing-library/react';
import * as React from 'react';

import { useDeleteUser } from '@/features/users/api/delete-user';
import { createUser, loginAsUser } from '@/testing/test-utils';

test('removing a member drops what was loaded with their name', async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const leaver = await createUser({ teamId: admin.teamId });
  await loginAsUser(admin);
  const queryClient = new QueryClient();
  queryClient.setQueryData(['discussions', 'x'], {});
  queryClient.setQueryData(['comments', 'x'], {});
  const { result } = renderHook(() => useDeleteUser(), {
    wrapper: ({ children }: { children: React.ReactNode }) => (
      <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
    ),
  });

  await act(() => result.current.mutateAsync({ userId: leaver.id }));

  expect(queryClient.getQueryData(['discussions', 'x'])).toBeUndefined();
  expect(queryClient.getQueryData(['comments', 'x'])).toBeUndefined();
});
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
p='src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx'
s=open(p).read()
s=s.replace("  const { result }","  queryClient.setQueryData(['reports'], {});\n  const { result }").replace("['comments', 'x'])).toBeUndefined();","['comments', 'x'])).toBeUndefined();\n  expect(queryClient.getQueryData(['reports'])).toBeUndefined();")
open(p,'w').write(s)
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess
def run(f,old,new,tests):
    s=open(f).read()
    assert old in s,(f,old)
    open(f,'w').write(s.replace(old,new,1))
    r=subprocess.run(['yarn','-s','vitest','run',*tests],capture_output=True,text=True,timeout=300)
    open(f,'w').write(s)
    print('CAUGHT' if r.returncode else 'SURVIVED', f.split('/')[-1], repr(old[:50]),flush=True)
C='src/testing/mocks/handlers/comments.ts'; R='src/testing/mocks/handlers/reports.ts'
A=['src/testing/mocks/handlers/__tests__/answers.test.ts']; T=['src/testing/mocks/handlers/__tests__/reports.test.ts']
U=['discussion-answers.test']; P=['app/__tests__/reports.test']
run(C,"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",A)
run(C,"discussionId: { equals: discussion.id },\n          isAnswer","isAnswer",A)
run(C,"if (discussion.closed) {\n      return HttpResponse.json({ message","if (false) {\n      return HttpResponse.json({ message",A)
run(C,"if (comment.isAnswer === isAnswer) {","if (false) {",A)
run(C,"Number(b.isAnswer) - Number(a.isAnswer) ||","",A)
run(C,"a.createdAt - b.createdAt,","0,",A)
run(C,"body: data.body,","...data,",A)
run(C,"db.report.deleteMany({ where: { commentId: { equals: commentId } } });","",T)
run('src/testing/mocks/handlers/discussions.ts',"db.report.deleteMany(ofDiscussion);","",T)
run(R,"comment.authorId === user?.id","false",T)
run(R,"!comment || !findVisibleDiscussion(comment.discussionId, user)","!comment",T)
run(R,"data.reason.trim()","data.reason",T)
run(R,".sort((a, b) => b.createdAt - a.createdAt)","",T)
run(R,"!comment || !findVisibleDiscussion(report.discussionId, user)","!comment",T)
run(R,"!report || !findVisibleDiscussion(report.discussionId, user)","!report",T)
run(R,"if (user?.role !== 'ADMIN') {","if (false) {",T)
run('src/features/comments/components/comments-list.tsx',"canMarkAnswer && !isClosed","canMarkAnswer",U)
run('src/features/comments/components/comments-list.tsx',"comment.author?.id !== user.data?.id &&","",P)
run('src/app/routes/app/discussions/discussion.tsx',"discussion.author?.id === user.data?.id","false",U)
run('src/features/comments/api/mark-answer.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });","",U)
run('src/features/reports/components/report-comment.tsx',"onClick={() => createReportMutation.reset()}","",P)
run('src/components/layouts/dashboard-layout.tsx',"checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {\n      name: 'Reports'","true && {\n      name: 'Reports'",P)
EOF
python3 -I /tmp/mut.py; git diff --stat | tail -3
````
<details><summary>result, 1567 chars</summary>

````
CAUGHT comments.ts "user?.role !== 'ADMIN' && discussion.authorId !== "
CAUGHT comments.ts 'discussionId: { equals: discussion.id },\n         '
CAUGHT comments.ts 'if (discussion.closed) {\n      return HttpResponse'
CAUGHT comments.ts 'if (comment.isAnswer === isAnswer) {'
CAUGHT comments.ts 'Number(b.isAnswer) - Number(a.isAnswer) ||'
SURVIVED comments.ts 'a.createdAt - b.createdAt,'
CAUGHT comments.ts 'body: data.body,'
CAUGHT comments.ts 'db.report.deleteMany({ where: { commentId: { equal'
CAUGHT discussions.ts 'db.report.deleteMany(ofDiscussion);'
CAUGHT reports.ts 'comment.authorId === user?.id'
CAUGHT reports.ts '!comment || !findVisibleDiscussion(comment.discuss'
CAUGHT reports.ts 'data.reason.trim()'
SURVIVED reports.ts '.sort((a, b) => b.createdAt - a.createdAt)'
CAUGHT reports.ts '!comment || !findVisibleDiscussion(report.discussi'
CAUGHT reports.ts '!report || !findVisibleDiscussion(report.discussio'
CAUGHT reports.ts "if (user?.role !== 'ADMIN') {"
CAUGHT comments-list.tsx 'canMarkAnswer && !isClosed'
CAUGHT comments-list.tsx 'comment.author?.id !== user.data?.id &&'
CAUGHT discussion.tsx 'discussion.author?.id === user.data?.id'
CAUGHT mark-answer.ts "queryClient.invalidateQueries({ queryKey: ['discus"
SURVIVED report-comment.tsx 'onClick={() => createReportMutation.reset()}'
CAUGHT dashboard-layout.tsx 'checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {\n'
 specgraph/nodes/policies/POL-NOTIFY.json           |  4 +-
 specgraph/nodes/policies/POL-TIME.json             |  4 +-
 32 files changed, 349 insertions(+), 49 deletions(-)
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(f,old,new):
    s=open(f).read(); assert old in s,(f,old); open(f,'w').write(s.replace(old,new,1))
a='src/testing/mocks/handlers/__tests__/answers.test.ts'
sub(a,"""  await unmark(last);
  expect((await comments(id))[0].body).toBe('first');""","""  await unmark(last);
  // oldest first, whatever the order they were stored in
  comment('early', 500);
  expect((await comments(id))[0].body).toBe('early');""")
r='src/testing/mocks/handlers/__tests__/reports.test.ts'
sub(r,"""  expect(writer.firstName).toBe('Wanda');""","""  // newest first, whatever the order they were stored in
  db.report.create({
    reason: 'Old',
    reporterId: writer.id,
    commentId,
    discussionId: id,
    createdAt: 1,
  });
  db.report.create({
    reason: 'Future',
    reporterId: writer.id,
    commentId,
    discussionId: id,
    createdAt: Date.now() + 60_000,
  });
  const reasons = (await list()).map((r: any) => r.reason);
  expect([reasons[0], reasons.at(-1)]).toEqual(['Future', 'Old']);""")
s=open(r).read().replace("['Also']);","['Future', 'Also', 'Old']);"); open(r,'w').write(s)
c='src/features/reports/components/report-comment.tsx'
sub(c,"""          // the form of the next report starts afresh
          onClick={() => createReportMutation.reset()}
""","")
u='src/app/routes/app/__tests__/reports.test.tsx'
sub(u,"""  expect(within(again).getByLabelText('Reason')).toHaveValue('');""","""  expect(within(again).getByLabelText('Reason')).toHaveValue('');
  await userEvent.type(within(again).getByLabelText('Reason'), 'Again');
  await userEvent.click(
    within(again).getByRole('button', { name: 'Send report' }),
  );
  await waitFor(() => expect(again).not.toBeInTheDocument());""")
EOF
python3 -I - <<'EOF'
exec(open('/tmp/mut.py').read().split("C='src")[0])
run('src/testing/mocks/handlers/comments.ts','a.createdAt - b.createdAt,','0,',['handlers/__tests__/answers'])
run('src/testing/mocks/handlers/reports.ts','.sort((a, b) => b.createdAt - a.createdAt)','',['handlers/__tests__/reports'])
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types; echo $?; yarn -s lint; echo $?; yarn -s vitest run >/tmp/v.log 2>&1; echo $?; grep -E "^ +×|Tests  |Test Files|^ FAIL" /tmp/v.log; cd ../..; ursus fmt --check; ursus check --strict; cat package.json apps/react-vite/playwright.config.ts; ls apps/react-vite/e2e/tests apps/react-vite/.env*
````
<details><summary>result, 2542 chars</summary>

````
CAUGHT comments.ts 'a.createdAt - b.createdAt,'
CAUGHT reports.ts '.sort((a, b) => b.createdAt - a.createdAt)'
0
0
0
 Test Files  42 passed (42)
      Tests  180 passed (180)
would change nodes/policies/POL-CONFIRM.json
would change nodes/behaviors/FORMER-UI.json
would change nodes/domains/DOM-ACT.json
would change nodes/behaviors/ACT-UI.json
would change nodes/policies/POL-MUTE.json
ok: 0 error(s), 0 warning(s)
{
  "name": "bulletproof-react",
  "private": true,
  "version": "1.0.0",
  "description": "A simple, scalable, and powerful architecture for building production ready React applications.",
  "scripts": {
    "prepare": "cd ./apps/nextjs-app && yarn && cd ../nextjs-pages && yarn && cd ../react-vite && yarn"
  },
  "author": "alan2207",
  "license": "MIT"
}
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
apps/react-vite/.env
apps/react-vite/.env.example
apps/react-vite/.env.example-e2e

apps/react-vite/e2e/tests:
a
... [42 more characters]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react; ursus fmt >/dev/null; ursus fmt --check && ursus check --strict; cd apps/react-vite; cat .env .env.example-e2e; ls node_modules/.bin/playwright; which playwright
````
<details><summary>result, 303 chars</summary>

````
ok: 0 error(s), 0 warning(s)
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000node_modules/.bin/playwright
/opt/node22/bin/playwright
````
</details>

Tests, lint, types and the graph check are clean. Now a quick run in a real browser against the mocked app.


**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (yarn -s vite --port 3111 --strictPort > /tmp/vite.log 2>&1 &); sleep 5; cat > /tmp/e.cjs <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  const errors = []; p.on('pageerror', (e) => errors.push(e.message));
  const base = 'http://localhost:3111';
  const click = (name) => p.getByRole('button', { name, exact: true }).first().click();
  const register = async (email, team) => {
    await p.goto(base + '/auth/register');
    await p.getByLabel('First Name').fill(email.split('@')[0]);
    await p.getByLabel('Last Name').fill('Test');
    await p.getByLabel('Email Address').fill(email);
    await p.getByLabel('Password').fill('password');
    if (team) await p.getByLabel('Team Name').fill(team);
    else {
      await p.getByRole('switch').click();
      await p.getByLabel('Team', { exact: true }).selectOption({ index: 1 });
    }
    await click('Register');
    await p.waitForURL('**/app');
  };
  const comment = async (text) => {
    await click('Create Comment');
    await p.getByLabel('Body').fill(text);
    await click('Submit');
    await p.getByText(text).waitFor();
  };
  await register('admin@x.com', 'Team');
  await p.goto(base + '/app/discussions');
  await click('Create Discussion');
  await p.getByLabel('Title').fill('How?');
  await p.getByLabel('Body').fill('Question');
  await click('Submit'); await click('Publish');
  await p.getByRole('link', { name: 'View' }).click();
  await comment('first answer');
  await p.context().clearCookies();
  await register('member@x.com');
  await p.goto(base + '/app/discussions');
  await p.getByRole('link', { name: 'View' }).click();
  await comment('second answer');
  await click('Report');
  await p.getByLabel('Reason').fill('rude');
  await click('Send report');
  await p.getByRole('dialog').waitFor({ state: 'detached' });
  await p.context().clearCookies();
  await p.goto(base + '/auth/login');
  await p.getByLabel('Email Address').fill('admin@x.com');
  await p.getByLabel('Password').fill('password');
  await click('Log in');
  await p.waitForURL('**/app');
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByRole('link', { name: 'View' }).click();
  await p.getByRole('button', { name: 'Mark as answer' }).nth(1).click();
  await p.getByRole('button', { name: 'Unmark answer' }).waitFor();
  await p.getByRole('list', { name: 'comments' }).getByRole('listitem').first().getByText('second answer').waitFor();
  await p.screenshot({ path: '/tmp/discussion.png' });
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByText('Answered').waitFor();
  await p.getByRole('link', { name: 'Reports' }).click();
  await p.getByText('Reason: rude').waitFor();
  await p.screenshot({ path: '/tmp/reports.png' });
  await cli
... [300 more characters]
````
<details><summary>result, 121 chars</summary>

````
locator.selectOption: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByLabel('Team', { exact: true })[22m

1
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 55,118p src/features/auth/components/register-form.tsx; cat src/components/ui/form/select.tsx | sed -n 18,40p
````
<details><summary>result, 2751 chars</summary>

````
              error={formState.errors['email']}
              registration={register('email')}
            />
            <Input
              type="password"
              label="Password"
              error={formState.errors['password']}
              registration={register('password')}
            />

            <div className="flex items-center space-x-2">
              <Switch
                checked={chooseTeam}
                onCheckedChange={setChooseTeam}
                className={`${
                  chooseTeam ? 'bg-blue-600' : 'bg-gray-200'
                } relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2`}
                id="choose-team"
              />
              <Label htmlFor="airplane-mode">Join Existing Team</Label>
            </div>

            {chooseTeam && teams ? (
              <Select
                label="Team"
                error={formState.errors['teamId']}
                registration={register('teamId')}
                options={teams?.map((team) => ({
                  label: team.name,
                  value: team.id,
                }))}
              />
            ) : (
              <Input
                type="text"
                label="Team Name"
                error={formState.errors['teamName']}
                registration={register('teamName')}
              />
            )}
            <div>
              <Button
                isLoading={registering.isPending}
                type="submit"
                className="w-full"
              >
                Register
              </Button>
            </div>
          </>
        )}
      </Form>
      <div className="mt-2 flex items-center justify-end">
        <div className="text-sm">
          <Link
            to={paths.auth.login.getHref(redirectTo)}
            className="font-medium text-blue-600 hover:text-blue-500"
          >
            Log In
          </Link>
        </div>
      </div>
    </div>
  );
};

export const Select = (props: SelectFieldProps) => {
  const { label, options, error, className, defaultValue, registration } =
    props;
  return (
    <FieldWrapper label={label} error={error}>
      <select
        className={cn(
          'mt-1 block w-full rounded-md border-gray-600 py-2 pl-3 pr-10 text-base focus:border-blue-500 focus:outline-none focus:ring-blue-500 sm:text-sm',
          className,
        )}
        defau
... [251 more characters]
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/await p.getByLabel('Team', { exact: true }).selectOption/await p.locator('select').selectOption/" /tmp/e.cjs; timeout 150 node /tmp/e.cjs; echo $?
````
<details><summary>result, 914 chars</summary>

````
locator.selectOption: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for locator('select')[22m
[2m    - locator resolved to <select name="teamId" class="mt-1 block w-full rounded-md border-gray-600 py-2 pl-3 pr-10 text-base focus:border-blue-500 focus:outline-none focus:ring-blue-500 sm:text-sm">…</select>[22m
[2m  - attempting select option action[22m
[2m    2 × waiting for element to be visible and enabled[22m
[2m      - did not find some options[22m
[2m    - retrying select option action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible and enabled[22m
[2m      - did not find some options[22m
[2m    - retrying select option action[22m
[2m      - waiting 100ms[22m
[2m    58 × waiting for element to be visible and enabled[22m
[2m       - did not find some options[22m
[2m     - retrying select option action[22m
[2m       - waiting 500ms[22m

1
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i "s/selectOption({ index: 1 })/selectOption({ index: 0 })/" /tmp/e.cjs; timeout 150 node /tmp/e.cjs; echo $?
````
<details><summary>result, 12 chars</summary>

````
flow ok []
0
````
</details>

**28. Read** 
````
{
 "file_path": "/tmp/discussion.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**29. Read** 
````
{
 "file_path": "/tmp/reports.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**30. Bash** 
````
cd /work/bulletproof-react; pkill -f "vite --port 3111"; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph rules vs. request: activity.** POL-ACTIVITY wants every change in a discussion listed; a report must stay confidential. Exempted reports and `Done` in the policy text. (major: following it literally would leak reports)
- **Graph rules vs. request: muting.** Unclear whether POL-MUTE ("notice about others' actions") hides reports of muted discussions from the Reports page. Wanted the policy to say whether work queues count. Decided: not hidden; wrote it into the policy. (major)
- **Graph rules: confirmation.** POL-CONFIRM: `Done` cannot be taken back, so it asks, although the request only names the button. Sending a report cannot be withdrawn either; decided the form is enough. (major)
- **Graph rules: notifications.** POL-NOTIFY assumes the user can see the result of a success; after `Send report` there is nothing to see. Kept to the rule: the form just closes. (minor)
- **Existing code.** Comment time and author were only rendered for people allowed to delete the comment, so members did not see who wrote others' comments, against FORMER-UI. Fixed while adding the buttons. (major)
- **Existing code.** `POST /comments` spread the request body into the record, so a client could set `authorId` (and now `isAnswer`). It takes `body` and `discussionId` only now. (major)
- **Existing code, not changed.** `GET /comments` checks neither team nor draft visibility. Out of scope. (major, open)
- **Tests.** The mocked database is not emptied between tests of one file (`resetDb` clears localStorage only); first versions of my count assertions saw other tests' rows. Scoped them by id. (minor)
- **ursus.** `ursus show` takes one id only, unlike `context`. `ursus new` has no flag for `constraints`, so node files were edited by hand, then `ursus fmt`. New features had to be linked to each of the seven policies one by one. (minor)
EOF
ursus fmt --check; ursus check --strict; git add -A; git status --short; git commit -qF - <<'EOF'
feat(react-vite): answers and reports for comments

The discussion's starter and admins can mark one comment as the answer;
it is listed first and the discussion reads Answered. Everyone can report
somebody else's comment; admins handle open reports at /app/reports.

Also fixes comment time and author being hidden from people who may not
delete the comment, and POST /comments accepting any field of the record.

Open decisions:
- Reports stay visible when the admin muted the discussion, rather than being hidden (POL-MUTE)
- Reports and Done record no activity (POL-ACTIVITY)
- Done asks first; Send report does not (POL-CONFIRM)
- No feedback after sending a report beyond the form closing (REPORT-UI)
- A closed discussion refuses mark/unmark but takes reports (DOM-CLOSED, DOM-REPORT)
- Marking answers is in the activity, as two new types (DOM-ACT)
- Own comments cannot be reported (400); repeated reports are allowed; reporters
... [431 more characters]
````
<details><summary>result, 3113 chars</summary>

````
ok: 0 error(s), 0 warning(s)
M  apps/react-vite/src/app/router.tsx
M  apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
A  apps/react-vite/src/app/routes/app/discussions/__tests__/discussion-answers.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx
M  apps/react-vite/src/app/routes/app/discussions/discussion.tsx
A  apps/react-vite/src/app/routes/app/reports.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/config/paths.ts
M  apps/react-vite/src/features/activity/components/activity-list.tsx
A  apps/react-vite/src/features/comments/api/mark-answer.ts
M  apps/react-vite/src/features/comments/components/comments-list.tsx
M  apps/react-vite/src/features/comments/components/comments.tsx
A  apps/react-vite/src/features/comments/components/mark-answer.tsx
M  apps/react-vite/src/features/discussions/components/discussions-list.tsx
A  apps/react-vite/src/features/reports/api/create-report.ts
A  apps/react-vite/src/features/reports/api/delete-report.ts
A  apps/react-vite/src/features/reports/api/get-reports.ts
A  apps/react-vite/src/features/reports/components/report-comment.tsx
A  apps/react-vite/src/features/reports/components/reports-list.tsx
M  apps/react-vite/src/features/users/api/delete-user.ts
M  apps/react-vite/src/testing/mocks/db.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/answers.test.ts
A  apps/react-vite/src/testing/mocks/handlers/__tests__/reports.test.ts
M  apps/react-vite/src/testing/mocks/handlers/comments.ts
M  apps/react-vite/src/testing/mocks/handlers/discussions.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
A  apps/react-vite/src/testing/mocks/handlers/reports.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-ANSWER.json
M  specgraph/nodes/api_contracts/API-CLOSE.json
M  specgraph/nodes/api_contracts/API-DISC-LIST.json
A  specgraph/nodes/api_contracts/API-REPORT.json
M  specgraph/nodes/behaviors/ACT-UI.json
A  specgraph/nodes/behaviors/ANSWER-API.json
A  specgraph/nodes/behaviors/ANSWER-UI.json
M  specgraph/nodes/behaviors/CLOSE-UI.json
M  specgraph/nodes/behaviors/FORMER-UI.json
A  specgraph/nodes/behaviors/REPORT-API.json
A  specgraph/nodes/behaviors/REPORT-PAGE.json
A  specgraph/nodes/behaviors/REPORT-UI.json
M  specgraph/nodes/domains/DOM-ACT.json
A  specgr
... [613 more characters]
````
</details>

Answers and reports are both built in `apps/react-vite`, including the mocked API, the spec graph and tests, and committed as one commit (`d57087b`).

**What you get**
- **Answers:** the person who started a discussion, or an admin, can mark or unmark a comment. The answer shows first with the word "Answer", and the list row says "Answered". Marking and unmarking also appear in Activity.
- **Reports:** there is a "Report" button on other people's comments. Admins get the "Reports" page, where "Done" removes a report. Reports are not visible to anyone else, and they are deleted with their comment or discussion.

**Decisions for you to check**
- **Muted discussions:** their reports still show on the Reports page, so muting doesn't hide moderation work.
- **Activity:** reports and "Done" are never recorded there, to keep them confidential.
- **Confirmation:** "Done" asks first because it can't be undone. "Send report" doesn't ask.
- **Feedback after reporting:** the form just closes, with no success message, following the existing notification rule. If reporters should see a confirmation, that rule needs an exception.
- **Closed discussions:** the answer can't be changed, but comments can still be reported.
- **Limits:** you can't report your own comment. The same person can report a comment twice and can't withdraw a report.
- **Smaller choices:** any comment can be the answer, including the starter's own. Reports are listed newest first, without paging, each with a link to its discussion.

**Fixed along the way**
- Members couldn't see the time or author on comments they weren't allowed to delete. They can now.
- Posting a comment accepted any field from the request, including someone else's author ID. It now takes only the text and the discussion.

**Still open:** fetching comments (`GET /comments`) doesn't check the caller's team or whether the discussion is a draft. I didn't change this, and I'd fix it next.

**Checks**
- **Tests:** `yarn vitest run` passed (180 of 180).
- **Lint and types:** `yarn lint` and `yarn check-types` are clean.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` are OK.
- **Browser:** my own Playwright script ran report, mark answer, "Answered" and "Done" against the mocked app with no page errors. I didn't run the repository's e2e tests.

The work log is in `/work/handoff/worklog.md`.
