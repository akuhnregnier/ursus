# 3 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -3; ls . specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 12407 chars</summary>

````
On branch main
nothing to commit, working tree clean
2055a96 feat(react-vite): discussion drafts and discard confirmation
67a4861 Initial commit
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

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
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
    - **
... [9907 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; for f in specgraph/nodes/*/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2068 chars</summary>

````
<persisted-output>
Output too large (39.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/450417f2-1bd0-44f4-8487-e2f4004983ca/tool-results/ba1uuafb6.txt

Preview (start and end):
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
[… 38KB omitted …]
  "severity": "hard",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx",
      "asserts": [
        "Save as draft and Publish raise no notification"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
== specgraph/nodes/policies/POL-UNSAVED.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-UNSAVED",
  "type": "policy",
  "title": "Nobody loses what they have typed",
  "statement": "Whoever closes a form in which they have written or changed something is asked first, in a dialog `Discard changes?` with the buttons `Discard` and `Keep editing`. A form without changes closes at once, and so does one that was sent. This holds for every form in the app that can be closed, those added later too, and for every way of closing it.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx",
      "asserts": [
        "Close button, X, Escape and click beside the form each ask only when changed",
        "Keep editing keeps the text, Discard drops it",
        "browser Back asks, reload is held back"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v __ ; cat package.json | head -40
````
<details><summary>result, 6374 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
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
src/components/seo/head.tsx
src/components/seo/index.ts
src/components/ui/button/button.stories.tsx
src/components/ui/button/button.tsx
src/components/ui/button/index.ts
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.stories.tsx
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/drawer.stories.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.stories.tsx
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/discard-changes-dialog.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/form-drawer.tsx
src/components/ui/form/form-state-context.ts
src/components/ui/form/form.stories.tsx
src/components/ui/form/form.tsx
src/components/ui/form/index.ts
src/components/ui/form/input.tsx
src/components/ui/form/label.tsx
src/components/ui/form/select.tsx
src/components/ui/form/switch.tsx
src/components/ui/form/textarea.tsx
src/components/ui/link/index.ts
src/components/ui/link/link.stories.tsx
src/components/ui/link/link.tsx
src/components/ui/md-preview/index.ts
src/components/ui/md-preview/md-preview.stories.tsx
src/components/ui/md-preview/md-preview.tsx
src/components/ui/notifications/index.ts
src/components/ui/notifications/notification.stories.tsx
src/components/ui/notifications/notification.tsx
src/components/ui/notifications/notifications-store.ts
src/components/ui/notifications/notifications.tsx
src/components/ui/spinner/index.ts
src/components/ui/spinner/spinner.stories.tsx
src/components/ui/spinner/spinner.
... [3874 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for d in features policies domains; do for f in $d/*.json; do echo "== $f"; jq -c 'del(."$schema")' $f; done; done
````
<details><summary>result, 7973 chars</summary>

````
== features/APP.json
{"id":"APP","type":"feature","title":"Team discussions app","description":"The app in apps/react-vite, with the mocked API that stands in for its backend. Rules that constrain this node bind everything in it, what is added later too.","links":{"contains":["DISC","DRAFT","FORM"]}}
== features/DISC.json
{"id":"DISC","type":"feature","title":"Find and pin discussions","description":"Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL"]}}
== features/DRAFT.json
{"id":"DRAFT","type":"feature","title":"Discussion drafts","description":"Preparing a discussion before the team sees it, then publishing it.","links":{"contains":["DOM-DRAFT","API-DRAFT","DRAFT-API","DRAFT-UI","DRAFT-ACCOUNT"]}}
== features/FORM.json
{"id":"FORM","type":"feature","title":"Forms and messages","description":"Behaviour that every form and message of the app shares.","links":{"contains":["POL-UNSAVED","FORM-DISCARD","POL-NO-SUCCESS"]}}
== policies/POL-DISC-CODE.json
{"id":"POL-DISC-CODE","type":"policy","title":"Codebase conventions","statement":"All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-uti
... [5473 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for d in api_contracts behaviors decisions; do for f in $d/*.json; do echo "== $f"; jq -c 'del(."$schema")' $f; done; done
````
<details><summary>result, 23696 chars</summary>

````
== api_contracts/API-DISC-LIST.json
{"id":"API-DISC-LIST","type":"api_contract","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions that the caller may know of (another author's draft is not one, DOM-DRAFT), `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"],"links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== api_contracts/API-DISC-PIN.json
{"id":"API-DISC-PIN","type":"api_contract","title":"Pin and unpin endpoints","statement":"PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team that the caller may know of; 400 `You cannot pin a draft` when pinning the caller's own draft; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"],"links":{"constrains":["DISC-API-PIN","DISC-PIN-UI"],"implements":["DOM-DISC-PIN"]}}
== api_contracts/API-DRAFT.json
{"id":"API-
... [21196 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,discussions,users,teams,auth}.ts testing/mocks/{db,utils}.ts types/api.ts
````
<details><summary>result, 27765 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { networkDelay, requireAuth, sanitizeUser } from '../utils';

import { isHiddenDraft } from './discussions';

type CreateCommentBody = {
  body: string;
  discussionId: string;
};

export const commentsHandlers = [
  http.get(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { error } = requireAuth(cookies);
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
        .map(({ authorId, ...comment }) => {
          const author = db.user.findFirst({
            where: {
              id: {
                equals: authorId,
              },
            },
          });
          return {
            ...comment,
            author: author ? sanitizeUser(author) : {},
          };
        });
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
      const discussion = db.discussion.findFirst({
        where: {
          id: { equals: String(data.discussionId) },
          teamId: { equals: user?.teamId },
        },
      });
      if (!discussion || isHiddenDraft(discussion, user)) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
       
... [25265 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{comments,discussions,users}/components/*.tsx app/routes/app/discussions/*.tsx app/routes/app/{users,dashboard,profile}.tsx
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (37KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/450417f2-1bd0-44f4-8487-e2f4004983ca/tool-results/bfz41e4ln.txt

Preview (start and end):
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';

[… 35.1KB omitted …]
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

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form-drawer,discard-changes-dialog,switch}.tsx components/ui/table/*.tsx components/layouts/dashboard-layout.tsx utils/format.ts lib/{auth,authorization}.tsx lib/api-client.ts components/ui/md-preview/md-preview.tsx
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/450417f2-1bd0-44f4-8487-e2f4004983ca/tool-results/bbnzltuxq.txt

Preview (start and end):
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  triggerButton: React.ReactElement;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
[… 30.1KB omitted …]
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
import createDOMPurify from 'dompurify';
import { parse } from 'marked';

const DOMPurify = createDOMPurify(window);

export type MDPreviewProps = {
  value: string;
};

export const MDPreview = ({ value = '' }: MDPreviewProps) => {
  return (
    <div
      className="prose prose-slate w-full p-2"
      dangerouslySetInnerHTML={{
        __html: DOMPurify.sanitize(parse(value) as string),
      }}
    />
  );
};
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{comments,discussions,users}/api/*.ts testing/{data-generators,test-utils}.ts* ; find . -path '*__tests__*'; cat testing/mocks/handlers/__tests__/discussions-draft.test.ts | head -90
````
<details><summary>result, 23880 chars</summary>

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
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteComment,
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
  page
... [21380 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/features; cat comments/components/*.tsx discussions/components/{discussion-view,discussions-list,create-discussion,update-discussion,publish-discussion,pin-discussion,delete-discussion}.tsx
````
<details><summary>result, 21817 chars</summary>

````
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
};

export const CommentsList = ({ discussionId }: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const comments = commentsQuery.data?.pages.flatMap((page) => page.data);

  if (!comments?.length)
    return (
      <div
        role="list"
        aria-label="comments"
        className="flex h-40 flex-col items-center justify-center bg-white text-gray-500"
      >
        <ArchiveX className="size-10" />
        <h4>No Comments Found</h4>
      </div>
    );

  return (
    <>
      <ul aria-label="comments" className="flex flex-col space-y-3">
        {comments.map((comment, index) => (
          <li
            aria-label={`comment-${comment.body}-${index}`}
            key={comment.id || index}
            className="w-full bg-white p-4 shadow-sm"
          >
            <Authorization
              policyCheck={POLICIES['comment:delete'](
                user.data as User,
                comment,
              )}
            >
              <div className="flex justify-between">
                <div>
                  <span className="text-xs font-semibold">
                    {formatDate(comment.createdAt)}
                  </span>
                  {comment.author && (
                    <span className="text-xs font-bold">
                      {' '}
                      by {comment.author.firstName} {comment.author.lastName}
                    </span>
                  )}
                </div>
                <DeleteComment discussionId={discussionId} id={comment.id} />
              </div>
            </Authorization>

            <MDPreview value={comment.body} />
          </li>
        ))}
      </ul>
      {commentsQuery.hasNextPage && (
        <div className="flex i
... [19317 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; cat features/users/components/*.tsx app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/{users,dashboard}.tsx
````
<details><summary>result, 11081 chars</summary>

````
import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import { useDeleteUser } from '../api/delete-user';

type DeleteUserProps = {
  id: string;
};

export const DeleteUser = ({ id }: DeleteUserProps) => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const deleteUserMutation = useDeleteUser({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'User Deleted',
        });
      },
    },
  });

  if (user.data?.id === id) return null;

  return (
    <ConfirmationDialog
      icon="danger"
      title="Delete User"
      body="Are you sure you want to delete this user?"
      triggerButton={<Button variant="destructive">Delete</Button>}
      confirmButton={
        <Button
          isLoading={deleteUserMutation.isPending}
          type="button"
          variant="destructive"
          onClick={() => deleteUserMutation.mutate({ userId: id })}
        >
          Delete User
        </Button>
      }
    />
  );
};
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
        options=
... [8581 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/{form-drawer,switch}.tsx components/ui/table/table.tsx components/layouts/dashboard-layout.tsx utils/format.ts lib/{auth,authorization}.tsx 
````
<details><summary>result, 22564 chars</summary>

````
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  triggerButton: React.ReactElement;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
  cancelButtonText?: string;
  icon?: 'danger' | 'info';
  isDone?: boolean;
};

export const ConfirmationDialog = ({
  triggerButton,
  confirmButton,
  title,
  body = '',
  cancelButtonText = 'Cancel',
  icon = 'danger',
  isDone = false,
}: ConfirmationDialogProps) => {
  const { close, open, isOpen } = useDisclosure();
  const cancelButtonRef = React.useRef(null);

  useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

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
      <DialogTrigger asChild>{triggerButton}</DialogTrigger>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader className="flex">
          <DialogTitle className="flex items-center gap-2">
            {' '}
            {icon === 'danger' && (
              <CircleAlert className="size-6 text-red-600" aria-hidden="true" />
            )}
            {icon === 'info' && (
              <Info className="size-6 text-blue-600" aria-hidden="true" />
            )}
            {title}
          </DialogTitle>
        </DialogHeader>

        <div className="mt-3 text-center sm:ml-4 sm:mt-0 sm:text-left">
          {body && (
            <div className="mt-2">
              <p>{body}</p>
            </div>
          )}
        </div>

        <DialogFooter>
          {confirmButton}
          <Button ref={cancelButtonRef} variant="outline" onClick={close}>
            {cancelButtonText}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
};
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

import { DiscardChangesDialog, LeaveGuard } from './discard-changes-dialog';
import { FormState, FormState
... [20064 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/; cat components/ui/table/pagination.tsx app/routes/app/discussions/__tests__/{discussion,discussions}.test.tsx app/routes/app/discussions/__tests__/discussions-page.tsx app/routes/app/discussions/__tests__/discussions-draft.test.tsx; cat ../e2e/tests/*.ts; ls ../ ; cat ../mock-server.ts
````
<details><summary>result, 23593 chars</summary>

````
import {
  ChevronLeftIcon,
  ChevronRightIcon,
  DotsHorizontalIcon,
} from '@radix-ui/react-icons';
import * as React from 'react';
import { useSearchParams } from 'react-router';

import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/utils/cn';

import { Link } from '../link';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    className={cn('mx-auto flex w-full justify-center', className)}
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    className={cn('flex flex-row items-center gap-1', className)}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
  <li ref={ref} className={cn('', className)} {...props} />
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  children,
  href,
  ...props
}: PaginationLinkProps) => (
  <Link
    to={href as string}
    aria-current={isActive ? 'page' : undefined}
    className={cn(
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  >
    {children}
  </Link>
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    className={cn('gap-1 pl-2.5', className)}
    {...props}
  >
    <ChevronLeftIcon className="size-4" />
    <span>Previous</span>
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to next page"
    size="default"
    className={cn('gap-1 pr-2.5', className)}
    {...props}
  >
    <span>Next</span>
    <ChevronRightIcon className="size-4" />
  </PaginationLink>
);
PaginationNext.displayName = 'PaginationNext';

const PaginationEllipsis = ({
  className,
  ...props
}:
... [21093 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import sys,re
def sub(f,old,new,count=1):
    s=open(f).read()
    assert s.count(old)>=1,(f,old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)

sub('testing/mocks/db.ts',"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

sub('testing/mocks/utils.ts',"export function authenticate({","""// the author of something in a team, as answers name them: of a person who is
// not in that team (any more) nothing is told
export const findAuthor = (authorId: string, teamId: string | undefined) => {
  const author = db.user.findFirst({ where: { id: { equals: authorId } } });
  return author && author.teamId === teamId
    ? sanitizeUser(author)
    : { firstName: 'Former', lastName: 'member' };
};

// for answers that carry the stored record: the id of a former member goes too
export const withoutFormerAuthorId = <T extends { authorId: string }>(
  record: T | null,
  teamId: string | undefined,
) => {
  if (!record || 'id' in findAuthor(record.authorId, teamId)) return record;
  const { authorId: _, ...rest } = record;
  return rest;
};

export function authenticate({""")

f='testing/mocks/handlers/discussions.ts'
sub(f,"""  sanitizeUser,
  networkDelay,
} from '../utils';""","""  findAuthor,
  withoutFormerAuthorId,
  networkDelay,
} from '../utils';""")
a=open(f).read()
start=a.index("const findAuthor = ")
end=a.index("const setPinned")
a=a[:start]+"""const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
  closed: boolean,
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
      id: { equals: discussionId },
      teamId: { equals: user.teamId },
    };
    const discussion = db.discussion.findFirst({ where });
    if (!discussion || isHiddenDraft(discussion, user)) {
      return HttpResponse.json(
        { message: 'Discussion not found' },
        { status: 404 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(
        withoutFormerAuthorId(discussion, user.teamId),
      );
    }
    if (discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    const result = db.discussion.update({ where, data: { closed } });
    await persistDb('discussion');
    return HttpResponse.json(withoutFormerAuthorId(result, user.teamId));
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

"""+a[end:]
open(f,'w').write(a)

sub(f,"""        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));""","""        .map(
... [20567 more characters]
````
<details><summary>result (error), 1539 chars</summary>

````
Exit code 1
 apps/react-vite/e2e/tests/smoke.spec.ts            |   1 +
 .../src/app/routes/app/discussions/discussion.tsx  |  16 ++-
 apps/react-vite/src/app/routes/app/users.tsx       |  11 ++-
 .../confirmation-dialog/confirmation-dialog.tsx    |  21 +++-
 .../features/comments/components/comments-list.tsx |  26 +++--
 .../src/features/comments/components/comments.tsx  |  23 ++++-
 .../comments/components/create-comment.tsx         |   7 +-
 .../comments/components/delete-comment.tsx         |   9 +-
 .../discussions/components/create-discussion.tsx   | 107 ++++++++++++++++-----
 .../discussions/components/discussion-view.tsx     |  17 +++-
 .../discussions/components/discussions-list.tsx    |  12 ++-
 .../discussions/components/publish-discussion.tsx  |  31 ++++--
 .../src/features/users/components/delete-user.tsx  |   4 +-
 .../src/features/users/components/users-list.tsx   |   8 +-
 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../src/testing/mocks/handlers/comments.ts         |  46 ++++++---
 .../src/testing/mocks/handlers/discussions.ts      |  97 +++++++++++++++----
 apps/react-vite/src/testing/mocks/utils.ts         |  19 ++++
 apps/react-vite/src/types/api.ts                   |  13 ++-
 apps/react-vite/src/utils/format.ts                |   4 +
 20 files changed, 370 insertions(+), 103 deletions(-)

/work/bulletproof-react/apps/react-vite/src/testing/mocks/utils.ts
  68:21  error  '_' is assigned a value but never used  @typescript-eslint/no-unused-vars

✖ 1 problem (1 error, 0 warnings)
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && python3 -I - <<'EOF'
f='src/testing/mocks/utils.ts'
s=open(f).read()
s=s.replace("  const { authorId: _, ...rest } = record;\n  return rest;","  const rest: Partial<T> = { ...record };\n  delete rest.authorId;\n  return rest;")
open(f,'w').write(s)
EOF
mkdir -p /tmp/x
cat > src/testing/mocks/handlers/__tests__/discussions-closed.test.ts <<'EOF'
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { request } from './request';

const setup = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const stranger = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      title: 'Agreed',
      body: 'Text',
      teamId: admin.teamId,
      authorId: admin.id,
      createdAt: 1,
      ...extra,
    });
  const comment = (discussionId: string, authorId: string) =>
    db.comment.create({ discussionId, authorId, body: 'Yes' });
  return { admin, member, stranger, add, comment };
};

const stored = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } });

const commentCount = (discussionId: string) =>
  db.comment.count({ where: { discussionId: { equals: discussionId } } });

const closedAnswer = {
  status: 409,
  body: { message: 'Discussion is closed' },
};

test('an admin closes and reopens, and every answer says so', async () => {
  const { admin, add } = await setup();
  const { id } = await add();
  await loginAsUser(admin);
  const path = `/discussions/${id}`;

  for (let i = 0; i < 2; i++) {
    const answer = await request('PUT', `${path}/close`);
    expect(answer.status).toBe(200);
    expect(answer.body.closed).toBe(true);
  }
  expect((await request('GET', path)).body.data.closed).toBe(true);
  expect((await request('GET', '/discussions')).body.data[0].closed).toBe(true);
  expect((await request('PUT', `${path}/pin`)).body.closed).toBe(true);

  for (let i = 0; i < 2; i++) {
    const answer = await request('DELETE', `${path}/close`);
    expect(answer.status).toBe(200);
    expect(answer.body.closed).toBe(false);
  }
  expect((await request('PATCH', path, { title: 'New' })).body).toMatchObject({
    title: 'New',
    closed: false,
  });
});

test('who may not close, and what cannot be closed', async () => {
  const { admin, member, stranger, add } = await setup();
  const open = await add();
  const closed = await add({ closed: true });
  const draft = await add({ draft: true });

  expect((await request('PUT', `/discussions/${open.id}/close`)).status).toBe(
    401,
  );
  await loginAsUser(member);
  expect((await request('PUT', `/discussions/${open.id}/close`)).status).toBe(
    403,
  );
  expect(
    (await request('DELETE', `/discussions/${closed.id}/close`)).status,
  ).toBe(403);
  await loginAsUser(stranger);
  expect((await request('PUT', `/dis
... [14395 more characters]
````
<details><summary>result, 3412 chars</summary>

````
                [33maria-expanded[39m=[32m"true"[39m
                [33maria-haspopup[39m=[32m"dialog"[39m
                [33mclass[39m=[32m"inline-flex items-center justify-center whitespace-nowrap font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-primary text-primary-foreground shadow hover:bg-primary/90 h-8 rounded-md px-3 text-xs"[39m
                [33mdata-state[39m=[32m"open"[39m
                [33mtype[39m=[32m"button"[39m
              [36m>[39m
                [36m<span[39m
                  [33mclass[39m=[32m"mr-2"[39m
                [36m>[39m
                  [36m<svg[39m
                    [33mclass[39m=[32m"lucide lucide-plus size-4"[39m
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
                      [33md[39m=[32m"M5 12h14"[39m
                    [36m/>[39m
                    [36m<path[39m
                      [33md[39m=[32m"M12 5v14"[39m
                    [36m/>[39m
                  [36m</svg>[39m
                [36m</span>[39m
                [36m<span[39m
                  [33mclass[39m=[32m"mx-2"[39m
                [36m>[39m
                  [0mCreate Discussion[0m
                [36m</span>[39m
              [36m</button>[39m
            [36m</div>[39m
          [36m</div>[39m
          [36m<div[39m
            [33mclass[39m=[32m"mt-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"relative w-full overflow-auto"[39m
            [36m>[39m
              [36m<table[39m
                [33mclass[39m=[32m"w-full caption-bottom text-sm"[39m
              [36m>[39m
                [36m<thead[39m
                  [33mclass[39m=[32m"[&_tr]:border-b"[39m
                [36m>[39m
                  [36m<tr[39m
                    [33mclass
... [912 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -E "✗|×|FAIL|Error:|❯ src" | head -30; cat src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx | sed -n 80,125p
````
<details><summary>result, 2212 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/discussions-closed.test.ts  (5 tests | 1 failed) 3970ms
   × who may not close, and what cannot be closed 212ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  (6 tests | 1 failed) 6774ms
   × shows a created discussion in its place 1562ms
 FAIL  src/testing/mocks/handlers/__tests__/discussions-closed.test.ts > who may not close, and what cannot be closed
AssertionError: expected 404 to be 401 // Object.is equality
 ❯ src/testing/mocks/handlers/__tests__/discussions-closed.test.ts:71:74
 FAIL  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows a created discussion in its place
AssertionError: expected [] to deeply equal [ 'Apple', 'Banana', 'Cherry' ]
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:118:25
    await waitFor(() =>
      expect(rowTitles()).toEqual(numberedTitles('item', 10)),
    );
    expect(router.state.historyAction).toBe('REPLACE');
  },
);

test('replaces an outdated link with the last page, keeping it in the address', async () => {
  const { router } = await renderDiscussions({
    titles: numberedTitles('item', 11),
    url: '/app/discussions?sort=oldest&page=7',
  });

  await waitFor(() =>
    expect(router.state.location.search).toBe('?sort=oldest&page=2'),
  );
  await waitFor(() => expect(rowTitles()).toEqual(['item 11']));
  await act(() => router.navigate(-1));
  expect(router.state.location.pathname).toBe('/');
});

test('shows a created discussion in its place', async () => {
  await renderDiscussions({
    titles: ['Cherry', 'Apple'],
    url: '/app/discussions?sort=title',
    withLoader: true,
  });
  await waitFor(() => expect(rowTitles()).toEqual(['Apple', 'Cherry']));

  await userEvent.click(
    screen.getByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog');
  await userEvent.type(within(drawer).getByLabelText('Title'), 'Banana');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'body');
  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  await waitFor(() =>
    expect(rowTitles()).toEqual(['Apple', 'Banana', 'Cherry']),
  );
});
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx'
sub(f,"""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  await waitFor(() =>
    expect(rowTitles()).toEqual(['Apple', 'Banana', 'Cherry']),""","""  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await userEvent.click(await screen.findByRole('button', { name: 'Publish' }));

  await waitFor(() =>
    expect(rowTitles()).toEqual(['Apple', 'Banana', 'Cherry']),""")
f='src/testing/mocks/handlers/__tests__/discussions-closed.test.ts'
sub(f,"import { db }","import Cookies from 'js-cookie';\n\nimport { db }")
sub(f,"import {\n  createDiscussion,","import { AUTH_COOKIE } from '@/testing/mocks/utils';\nimport {\n  createDiscussion,")
sub(f,"  const draft = await add({ draft: true });\n\n","  const draft = await add({ draft: true });\n\n  Cookies.remove(AUTH_COOKIE);\n")
EOF
npx prettier --write "src/**/*.{ts,tsx}" >/dev/null; yarn -s check-types && yarn -s lint && yarn -s vitest run 2>&1 | grep -E "×|FAIL|Error|Test Files|Tests " | head -30
````
<details><summary>result, 2911 chars</summary>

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
... [411 more characters]
````
</details>

All 109 tests, types and lint pass. Next the end-to-end run, since I changed the smoke spec.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts; ls .env* ; ls node_modules/@playwright/test >/dev/null && node_modules/.bin/playwright --version; npm ls -g 2>/dev/null | grep -i playwright
````
<details><summary>result, 1730 chars</summary>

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
.env
.env.example
.env.example-e2e
Version 1.59.1
├── playwright@1.63.0 -> ./../../node-tools/node_modules/playwright
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .env; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';

export default {
  ...base,
  reporter: 'line',
  outputDir: '/tmp/pw-out',
  webServer: { ...(base.webServer as object), timeout: 90_000 },
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
};
EOF
git status --short --ignored | head -50; timeout 300 node_modules/.bin/playwright test -c pw.tmp.config.ts 2>&1 | tail -40
````
<details><summary>result, 2380 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true M e2e/tests/smoke.spec.ts
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/app/routes/app/users.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/comments/components/delete-comment.tsx
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/users/components/delete-user.tsx
 M src/features/users/components/users-list.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
?? pw.tmp.config.ts
?? src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
?? src/app/routes/app/discussions/__tests__/former-member.test.tsx
?? src/features/discussions/api/close-discussion.ts
?? src/features/discussions/api/reopen-discussion.ts
?? src/features/discussions/components/close-discussion.tsx
?? src/testing/mocks/closed.ts
?? src/testing/mocks/handlers/__tests__/discussions-closed.test.ts
?? src/testing/mocks/handlers/__tests__/former-member.test.ts
?? src/testing/mocks/handlers/__tests__/request.ts
!! ../../.claude/
!! .env
!! dist/
!! e2e/.auth/
!! node_modules/

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (25.4s)
````
</details>

All 3 e2e tests pass. Now the spec graph.


**20. Bash** 
````
cd /work/bulletproof-react; rm apps/react-vite/pw.tmp.config.ts; cat /opt/ursus/docs/node-types.md | head -80; ursus new --help | tail -30
````
<details><summary>result, 5029 chars</summary>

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
| `behavior` | - | R | - | R (array, 1+, no strings) | o | - |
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
- forbidden: `description`, `s
... [2529 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react; V="cd apps/react-vite && yarn vitest run"; H=src/testing/mocks/handlers/__tests__; R=src/app/routes/app/discussions/__tests__
set -e
ursus new feature CLOSE --title "Closed discussions" --description "Closing a discussion so that it stays the record of what was agreed, and reopening it." --parent APP
ursus new feature TEAM --title "People who left" --description "What the app and the API say about someone who is no longer in the team." --parent APP
ursus new domain DOM-CLOSED --title "A closed discussion does not change" --parent CLOSE --link constrains:APP \
 --statement "A published discussion is open or closed (\`closed: boolean\`, false when created; stored data without it loads as open). Only an ADMIN of its team closes and reopens it; a draft cannot be closed. As long as it is closed, nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits, nothing. This binds every way of changing what is in a discussion, those added later too. The API refuses such a request with 409 and the message \`Discussion is closed\`, and the app does not offer it in the first place. Still possible: reading it, reopening it, deleting the whole discussion, pinning and unpinning it. Removing a person from the team is not a change of the discussion: their name in it becomes \`Former member\` (DOM-FORMER)." \
 --verification "$V $H/discussions-closed.test.ts" --assert "no comment is added or deleted and no edit is stored, for admin and member" --assert "a closed discussion can be pinned, unpinned and deleted"
ursus new api_contract API-CLOSED --title "Close and reopen endpoints" --parent CLOSE --link implements:DOM-CLOSED \
 --statement "PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; 200 with the discussion, also when it already is in that state. 401 signed out, 403 for a non-admin, 404 \`Discussion not found\` when the id is no discussion of the caller's team that the caller may know of (DOM-DRAFT), 400 \`You cannot close a draft\` for the caller's own draft. Every discussion in every answer has \`closed: boolean\`. POST /comments and DELETE /comments/:id in a closed discussion, and PATCH of a closed discussion of the caller's team, answer 409 \`{ message: 'Discussion is closed' }\` and change nothing; DELETE /comments/:id does so for every signed-in caller. POST and PATCH /discussions ignore \`closed\`." \
 --verification "$V $H/discussions-closed.test.ts" --assert "PUT and DELETE close and reopen, repeated too, and every answer has closed" --assert "401, 403, 404 and 400 refusals leave the data unchanged" --assert "409 with Discussion is closed"
ursus new behavior CLOSE-API --title "The API closes, reopens and protects closed discussions" --parent CLOSE --link implements:API-CLOSED --link implements:DOM-CLOSED \
 --expectation "When a client calls the mocked API, discussions are closed and reopened as API-CLOSED says and a closed one refuses every change
... [7517 more characters]
````
<details><summary>result, 1818 chars</summary>

````
created nodes/features/CLOSE.json
created nodes/features/TEAM.json
created nodes/domains/DOM-CLOSED.json
created nodes/api_contracts/API-CLOSED.json
created nodes/behaviors/CLOSE-API.json
created nodes/behaviors/CLOSE-UI.json
created nodes/policies/POL-CONFIRM.json
created nodes/policies/POL-COUNTS.json
created nodes/behaviors/DISC-COUNTS.json
created nodes/domains/DOM-FORMER.json
created nodes/behaviors/TEAM-FORMER.json
formatted nodes/policies/POL-DISC-CODE.json
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/behaviors/DISC-API-WRITE.json
formatted nodes/behaviors/DISC-PIN-UI.json
formatted nodes/behaviors/DISC-FRESH.json
formatted nodes/behaviors/DRAFT-UI.json
6 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-DISC-CODE, API-DISC-LIST, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, DRAFT-UI, CLOSE, TEAM, DOM-CLOSED, API-CLOSED, CLOSE-API, CLOSE-UI, POL-CONFIRM, POL-COUNTS, DISC-COUNTS, DOM-FORMER, TEAM-FORMER
Changed, but not in what they say: DISC, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions	binds 20 nodes
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS
DOM-CLOSED	A closed discussion does not change	binds 20 nodes
POL-CONFIRM	What cannot be taken back asks first	binds 20 nodes
POL-COUNTS	Numbers of things stop at 99+	binds 20 nodes
DOM-FORMER	People who are not in the team are Former member	binds 20 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph checks clean. Two properties have no test yet (list freshness after commenting and after closing), so I'll add one and then break the implementation on purpose to see the tests catch it.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; R=src/app/routes/app/discussions/__tests__
cat >> $R/discussions-closed.test.tsx <<'EOF'

test('the list loaded before shows a new comment and the closing', async () => {
  const user = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    title: 'Fresh',
    teamId: user.teamId,
    authorId: user.id,
  });
  const page = `/app/discussions/${id}`;
  const { router } = await renderApp(<DiscussionsRoute />, {
    user,
    path: '/app/discussions',
    url: '/app/discussions',
    routes: [
      { path: '/app/discussions/:discussionId', element: <DiscussionRoute /> },
    ],
  });
  const row = () => screen.findByRole('row', { name: /Fresh/ });
  expect(within(await row()).getByText('0 comments')).toBeInTheDocument();

  await router.navigate(page);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Create Comment' }),
  );
  const drawer = await screen.findByRole('dialog');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'Agreed');
  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  await screen.findByText('Comment Created');
  await router.navigate('/app/discussions');
  expect(await screen.findByText('1 comment')).toBeInTheDocument();

  await router.navigate(page);
  await userEvent.click(
    await screen.findByRole('button', { name: 'Close discussion' }),
  );
  await screen.findByRole('button', { name: 'Reopen discussion' });
  await router.navigate('/app/discussions');
  expect(await screen.findByText('Closed')).toBeInTheDocument();
});
EOF
npx prettier --write "$R/*.tsx" >/dev/null
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/';R='src/app/routes/app/discussions/';F='src/features/'
api=[H+'__tests__/discussions-closed.test.ts',H+'__tests__/former-member.test.ts']
ui=[R+'__tests__/discussions-closed.test.tsx']
M=[
('post',H+'comments.ts','if (discussion.closed) {','if (false) {',api),
('delc',H+'comments.ts','if (discussion?.closed) {','if (false) {',api),
('patch',H+'discussions.ts','if (existing?.closed && ','if (false && ',api),
('admin',H+'discussions.ts',"""  closed: boolean,
) => {
  await networkDelay();""","""  closed: boolean,
) => {
  cookies = { ...cookies };
  await networkDelay();""",None),
('draft',H+'discussions.ts','if (discussion.draft) {\n      return HttpResponse.json(\n        { message: \'You cannot close','if (false) {\n      return HttpResponse.json(\n        { message: \'You cannot close',api),
('team','src/testing/mocks/utils.ts','author && author.teamId === teamId','author',api),
('authorid','src/testing/mocks/utils.ts','delete rest.authorId;','',api),
('cap','src/utils/format.ts','count > 99','count > 100',ui),
('create',F+'comments/components/comments.tsx','!isClosed &&','true &&',ui),
('delbtn',F+'comments/components/comments-list.tsx','!isClosed &&','true &&',ui),
('update',F+'discussions/components/discussion-view.tsx','!discussion.closed &
... [1183 more characters]
````
<details><summary>result, 329 chars</summary>

````
   × the list loaded before shows a new comment and the closing 2027ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 4 passed (5)
post caught
delc caught
patch caught
draft caught
team caught
authorid caught
cap caught
create caught
delbtn caught
update caught
role caught
forget caught
fresh caught
closefresh caught
53
````
</details>

The new freshness test fails on its own, so the last two "caught" results don't count yet. Checking why.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx -t "loaded before" 2>&1 | grep -E -A8 "FAIL|Error:|❯ src" | cut -c1-200 | head -40; git status --short
````
<details><summary>result, 4102 chars</summary>

````
 ❯ src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx  (5 tests | 1 failed | 4 skipped) 2184ms
   × the list loaded before shows a new comment and the closing 2182ms
     → Unable to find an element with the text: 1 comment. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make yo

Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
--
 FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > the list loaded before shows a new comment and the closing
TestingLibraryElementError: Unable to find an element with the text: 1 comment. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text

Ignored nodes: comments, script, style
[36m<body[39m
  [33mstyle[39m=[32m""[39m
[36m>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
--
 ❯ src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx:154:23
    152|   await screen.findByText('Comment Created');
    153|   await router.navigate('/app/discussions');
    154|   expect(await screen.findByText('1 comment')).toBeInTheDocument();
       |                       ^
    155| 
    156|   await router.navigate(page);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯
 M e2e/tests/smoke.spec.ts
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/app/routes/app/users.tsx
 M src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/comments/components/create-comment.tsx
 M src/features/comments/components/delete-comment.tsx
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/users/components/delete-user.tsx
 M src/features/users/components/users-list.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/utils.ts
 M src/ty
... [1602 more characters]
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/react-query.ts; f=src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx; python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx'
s=open(f).read()
s=s.replace("  await screen.findByText('Comment Created');\n  await router.navigate","  await screen.findByText('Comment Created');\n  console.log('AT', router.state.location.pathname, db.comment.count(), screen.queryAllByRole('dialog').length);\n  await router.navigate",1)
s=s.replace("  expect(await screen.findByText('1 comment'))","  await new Promise((r) => setTimeout(r, 1500));\n  console.log('LOC', router.state.location.pathname, screen.queryByRole('table')?.textContent);\n  expect(await screen.findByText('1 comment'))")
open(f,'w').write(s)
EOF
yarn -s vitest run $f -t "loaded before" 2>&1 | grep -E -A3 "^(AT|LOC)|Tests " | cut -c1-300
````
<details><summary>result, 1795 chars</summary>

````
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

export type MutationConfig<
  MutationFnType extends (...args: any) => Promise<any>,
> = UseMutationOptions<
  ApiFnReturnType<MutationFnType>,
  Error,
  Parameters<MutationFnType>[0]
>;
AT /app/discussions/5547aaa8-5ea6-44fd-ba74-9ebb24666808 1 1

stderr | src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > the list loaded before shows a new comment and the closing
Warning: An update to RouterProvider inside a test was not wrapped in act(...).
--
LOC /app/discussions/5547aaa8-5ea6-44fd-ba74-9ebb24666808 undefined

 ❯ src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx  (5 tests | 1 failed | 4 skipped) 3772ms
   × the list loaded before shows a new comment and the closing 3770ms
--
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx > the list loaded before shows a new comment and the closing
TestingLibraryElementError: Unable to find an element with the text: 1 comment. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
--
      Tests  1 failed | 4 skipped (5)
   Start at  16:42:08
   Duration  6.24s (transform 644ms, setup 561ms, collect 998ms, tests 3.77s, environment 322ms, prepare 118ms)
````
</details>

The test's fault: it navigated while the comment drawer was still open, and the unsaved-changes guard blocked it. Waiting for the drawer to close, then rerunning the mutations.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx; python3 -I - <<'EOF'
import re
f='src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx'
s=open(f).read()
a=s.index("  console.log('AT'"); b=s.index("\n",a); s=s[:a]+s[b+1:]
a=s.index("  await new Promise((r) => setTimeout"); b=s.index("  expect(await screen.findByText('1 comment'))"); s=s[:a]+s[b:]
s=s.replace("  await screen.findByText('Comment Created');\n","  await waitFor(() => expect(drawer).not.toBeInTheDocument());\n")
open(f,'w').write(s)
EOF
npx prettier --write $f >/dev/null; yarn -s vitest run $f 2>&1 | grep -E "×|Tests "; python3 -I -c "
src=open('/tmp/mut.py').read().replace('for n,f,a,b,t in M:','for n,f,a,b,t in [m for m in M if m[0] in (\"fresh\",\"closefresh\",\"delbtn\",\"create\")]:')
exec(src)"; git diff --stat | tail -1
````
<details><summary>result, 141 chars</summary>

````
      Tests  5 passed (5)
create caught
delbtn caught
fresh caught
closefresh SURVIVED
 32 files changed, 457 insertions(+), 115 deletions(-)
````
</details>

**26. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx; python3 -I - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx'
s=open(f).read()
a=s.index("  expect(await screen.findByText('1 comment'))")
b=s.index("\n",a)
s=s[:a]+"  await waitFor(async () =>\n    expect(within(await row()).getByText('1 comment')).toBeInTheDocument(),\n  );"+s[b:]
s=s.replace("  expect(await screen.findByText('Closed')).toBeInTheDocument();\n","  await waitFor(async () =>\n    expect(within(await row()).getByText('Closed')).toBeInTheDocument(),\n  );\n")
open(f,'w').write(s)
EOF
npx prettier --write $f >/dev/null; yarn -s vitest run $f 2>&1 | grep -E "×|Tests "; python3 -I -c "
src=open('/tmp/mut.py').read().replace('for n,f,a,b,t in M:','for n,f,a,b,t in [m for m in M if m[0] in (\"fresh\",\"closefresh\")]:')
exec(src)"; yarn -s check-types && yarn -s lint && yarn -s vitest run 2>&1 | grep -E "×|Test Files|Tests "; cd ../..; ursus check --strict; ursus fmt --check && echo fmt-ok; ursus context CLOSE-UI DOM-FORMER DISC-COUNTS POL-CONFIRM | head -60
````
<details><summary>result, 3644 chars</summary>

````
      Tests  5 passed (5)
fresh caught
closefresh caught
 Test Files  31 passed (31)
      Tests  110 passed (110)
ok: 0 error(s), 0 warning(s)
fmt-ok
# CLOSE-UI [behavior]: Admins close and reopen a discussion on its page

{
  "expectation": "When an admin clicks `Close discussion` on the page of a published discussion, it is closed and the page offers no change to it, until `Reopen discussion` is clicked.",
  "constraints": [
    "Both buttons are on the discussion page only and only for admins; neither asks first, since each undoes the other; neither raises a success message (POL-NO-SUCCESS).",
    "The page and the list row of a closed discussion show an element with the text `Closed`. A closed discussion has no `Update Discussion`, `Create Comment` or `Delete Comment`; its comments stay readable.",
    "A page that does not know yet that someone else closed the discussion may still offer a change: the API refuses and its message is shown. After a refused comment deletion the discussion is reloaded; a refused form keeps its text. Decided for the owner."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx",
      "asserts": [
        "Close hides edit and comment controls, Reopen brings them back, no success message",
        "a USER gets neither button and no controls on a closed one",
        "a refused deletion reloads the page as closed",
        "the list row says Closed, others do not"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DRAFT [inherited], POL-UNSAVED [inherited], POL-NO-SUCCESS [inherited], DOM-CLOSED [inherited], POL-CONFIRM [inherited], POL-COUNTS [inherited], DOM-FORMER [inherited]
Implements: DOM-CLOSED
Depends on: CLOSE-API
Within: CLOSE, APP (2 hops)

# DOM-FORMER [domain]: People who are not in the team are Former member

{
  "statement": "Removing someone from the team keeps their discussions and comments. Wherever the app or the API names a person who is not in the team (any more), it says `Former member`; this binds every answer and view, those added later too. In the API such a person is `{ firstName: 'Former', lastName: 'member' }` and nothing else about them: no other field, and no `authorId` beside it.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts",
      "asserts": [
        "removed and moved authors of discuss
... [1144 more characters]
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut2.py <<'EOF'
import subprocess
f='src/testing/mocks/handlers/discussions.ts'
s=open(f).read()
i=s.index('const setClosed'); j=s.index('const setPinned')
block=s[i:j]
for n,a,b in [('close-role',"user?.role !== 'ADMIN'","!user"),('close-team',"      teamId: { equals: user.teamId },\n",""),('pub','draft: false, createdAt','draft: false, createdAt')]:
    if n=='pub': continue
    assert a in block,n
    open(f,'w').write(s[:i]+block.replace(a,b,1)+s[j:])
    r=subprocess.run(['yarn','-s','vitest','run','src/testing/mocks/handlers/__tests__/discussions-closed.test.ts'],capture_output=True)
    open(f,'w').write(s)
    print(n,'caught' if r.returncode else 'SURVIVED')
EOF
python3 -I /tmp/mut2.py
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor. Request "everything that can't be taken back asks first ... a dialog with a `Cancel` button" meets POL-UNSAVED, whose `Discard changes?` dialog has `Keep editing`. Kept that dialog as the one exception and wrote it into POL-CONFIRM.
- minor. The graph said "Only the `Submit` button publishes ... publishing cannot be undone" (DRAFT-UI) and the request speaks of publishing a draft. Guessed that `Submit` of Create Discussion must ask too. This changes what e2e/tests/smoke.spec.ts clicks and the text of POL-DISC-CODE.
- minor. Existing behaviour found while reading: `DELETE /comments/:id` lets an admin of another team delete any comment; only closed discussions are now protected. Also, a USER sees no date or author on other people's comments (the header sits inside the delete permission check). Left both unchanged, outside this task.
- minor. A new UI test navigated while the comment drawer was still open (the unsaved-changes guard blocked it) and, once fixed, `findByText('Closed')` matched the badge of the page being left, so a broken invalidation went unnoticed until a mutation check. Now asserts inside the list row.
EOF
git add -A . ../../specgraph && git commit -q -F - <<'EOF'
feat(react-vite): closed discussions, confirmations, comment counts, former members

- Admins close and reopen a discussion; a closed one refuses every change
  to its content (409) and the app does not offer any.
- Publishing asks first, both for a draft and through Submit in Create
  Discussion.
- The list shows the number of comments, capped at 99+.
- People who are no longer in the team are named `Former member`.

Open decisions:
- Submit of Create Discussion asks before publishing; alternative: only Publish on a draft asks (POL-CONFIRM).
- The `Discard changes?` dialog keeps `Keep editing` instead of `Cancel` (POL-CONFIRM).
- Undoable actions and saving an edit do not ask; alternative: ask before overwriting text (POL-CONFIRM).
- A draft cannot be closed, 400; alternative: allow it (DOM-CLOSED, API-CLOSED).
- DELETE /comments/:id in a closed discussion is 409 for every signed-in caller, other teams too (API-CLOSED).
- A stale page may still offer a change and shows 
... [429 more characters]
````
<details><summary>result, 81 chars</summary>

````
close-role caught
close-team caught
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

All four changes are built in `apps/react-vite`, including the mock API, and committed as one commit. The spec graph is updated to match.

**What you get**
- **Closing:** admins have "Close discussion" and "Reopen discussion" on the discussion page. A closed one says "Closed" in the list and on its page, and the app offers no edit, new comment or comment deletion. The API refuses those with 409 `Discussion is closed`. Pinning and deleting the discussion still work.
- **Asking first:** publishing now asks in a dialog with "Cancel" and "Publish". Deleting discussions, comments and users already asked.
- **Comment counts:** each list row shows them, up to "99+ comments".
- **People who left:** they appear as "Former member", and the API sends nothing else about them.

**What I decided for you (please check)**
- **"Submit" in Create Discussion also asks**, because it publishes just as irreversibly as publishing a draft.
- **The "Discard changes?" dialog is unchanged.** It keeps "Keep editing" rather than "Cancel".
- **Other actions don't ask:** pin, close, save as draft, adding a comment and saving an edit. An edit does overwrite the old text, so say if it should ask too.
- **Drafts can't be closed.**
- **Removing a person renames them in closed discussions too.**
- **Stale pages:** if someone else closes a discussion while you have it open, you may still see a button. The API refuses and the message is shown; a half-written comment or edit is kept.

**Checks**
- **Tests:** all 110 pass, as do the type check and lint.
- **End-to-end:** all 3 Playwright tests pass. The smoke test now also clicks "Publish" after "Submit".
- **Test strength:** I deliberately broke the main new rules in the code, and the tests caught each break after I fixed one weak test.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean.

**Two existing problems I found and left alone**
- **Security:** an admin of another team can delete any comment through `DELETE /comments/:id`, except in closed discussions. I'd fix this next.
- **Missing names:** regular users see no author or date on other people's comments, so they won't see "Former member" there either. It looks like a bug, because the name and date are hidden by the delete-permission check.

The work log is in `/work/handoff/worklog.md`.
