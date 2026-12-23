# 2 / s4


**1. Bash** 
````
git log --oneline|head -5 && git status --short && ls -a && ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 12546 chars</summary>

````
1e64f9c Add Activity page, muting of discussions, and relative times
5d1376f Close discussions, confirm publishing, count comments, name former members
288c271 Add draft discussions and ask before discarding form changes
2b2d30a Initial commit
.
..
.claude
.git
.github
.gitignore
.husky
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
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no m
... [10046 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json; cd specgraph/nodes; ls -R; ursus --help; cat /opt/ursus/docs/cli.md | head -80
````
<details><summary>result, 12768 chars</summary>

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
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "FORMS",
      "path": "nodes/features/FORMS.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DRAFT-PRIVATE",
      "path": "nodes/policies/POL-DRAFT-PRIVATE.json",
      "expectedType": "policy"
    },

... [10268 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files src e2e | grep -v '\.stories' ; cat package.json; git show --stat HEAD | head -90
````
<details><summary>result, 15263 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/times.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-former.test.tsx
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
src/components/ui/form/__tests__/form-drawer.test.tsx
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/d
... [12763 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/* policies/* domains/*; do echo "== $f"; jq -c 'del(."$schema",.type,.metadata)' $f; done
````
<details><summary>result, 17855 chars</summary>

````
== features/ACTIVITY.json
{"id":"ACTIVITY","title":"See what is new, and mute what does not matter","description":"The Activity page, the record of what is done in discussions and each person's muting, in apps/react-vite including the mocked API.","links":{"contains":["POL-ACTIVITY-COMPLETE","POL-MUTED-SILENT","DOM-ACTIVITY","API-ACTIVITY","ACT-API","ACT-PAGE","DOM-MUTE","API-DISC-MUTE","DISC-API-MUTE","DISC-MUTE-UI"]}}
== features/APP.json
{"id":"APP","title":"Team discussion app","description":"The product in apps/react-vite: a team's discussions, comments, users and profiles, including the mocked API that stands in for the backend.","links":{"contains":["DISC","FORMS","POL-DRAFT-PRIVATE","POL-NO-SUCCESS-MSG","POL-CONFIRM-FINAL","POL-COUNTS","POL-FORMER-MEMBER","MEMBER-FORMER","ACTIVITY","POL-TIMES"]}}
== features/DISC.json
{"id":"DISC","title":"Find, pin, draft and close discussions","description":"Search, sort, linkable list state, pinning, drafts, closing and comment counts of discussions in apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DOM-DRAFT","API-DISC-DRAFT","DISC-API-DRAFT","DISC-DRAFT-UI","DISC-SIGNIN-CACHE","DOM-DISC-CLOSED","API-DISC-CLOSE","DISC-API-CLOSE","DISC-CLOSE-UI","DISC-COUNT"]}}
== features/FORMS.json
{"id":"FORMS","title":"Forms","description":"What all forms of the app have in common.","links":{"contains":["POL-FORM-DISCARD","FORM-DISCARD"]}}
== policies/POL-ACTIVITY-COMPLETE.json
{"id":"POL-ACTIVITY-COMPLETE","title":"Whatever is done in a discussion shows up in the activity","statement":"Activity spares people asking each other what is new, so it is complete: whatever anybody does in a discussion, through whatever is added later too, is recorded as an entry of the activity (DOM-ACTIVITY), with a type of its own if none fits. Decided for the owner, what is not such a doing: a request that is refused or changes nothing; whatever happens to a draft, which only its author may know of (POL-DRAFT-PRIVATE); muting and unmuting, which concern nobody else; reading; and deleting the discussion, which takes its entries along.","severity":"hard","verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts","assert
... [15355 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,discussions,activity,activity-log,people,index,closed}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 29893 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { networkDelay, requireAuth } from '../utils';

import { recordActivity } from './activity-log';
import { closedRefusal } from './closed';
import { findVisibleDiscussion } from './discussions';
import { presentAuthor, presentRecord } from './people';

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
        .map(({ authorId, ...comment }) => ({
          ...comment,
          author: presentAuthor(authorId, user?.teamId),
        }));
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
      const discussion = findVisibleDiscussion(data.discussionId, user);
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

... [27393 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/*.tsx features/comments/api/*.ts app/router.tsx app/routes/app/discussions/discussion.tsx app/routes/app/users.tsx config/paths.ts components/layouts/dashboard-layout.tsx lib/authorization.tsx
````
<details><summary>result, 25881 chars</summary>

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
  closed: boolean;
};

export const CommentsList = ({ discussionId, closed }: CommentsListProps) => {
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
              <Authorization
                policyCheck={
                  !closed &&
                  POLICIES['comment:delete'](user.data as User, comment)
                }
              >
                <DeleteComment discussionId={discussionId} id={comment.id} />
              </Authorization>
            </div>

            <MDPreview value={comment.body} />
          </li>
        ))}
      </ul>
      {commentsQuery.hasNextPage && (
     
... [23381 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in api_contracts/API-DISC-LIST api_contracts/API-DISC-MUTE behaviors/DISC-API-MUTE behaviors/DISC-MUTE-UI behaviors/MEMBER-FORMER behaviors/DISC-API-WRITE behaviors/FORM-DISCARD behaviors/DISC-COUNT; do echo "== $f"; jq -c 'del(."$schema",.type)' $f.json; done
````
<details><summary>result, 7824 chars</summary>

````
== api_contracts/API-DISC-LIST
{"id":"API-DISC-LIST","title":"GET /discussions with search, sort and page","statement":"GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team, without other people's drafts. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each listed Discussion carries `muted` (API-DISC-MUTE) and `comments: number` (all its comments). Each Discussion carries `closed: boolean` (false by default, also in the mock model), `pinned: boolean` and `draft: boolean` next to its other fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned; `draft` likewise defaults to false).","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"],"links":{"constrains":["DISC-API-LIST","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-FRESH","DISC-PIN-UI","DISC-API-PIN","DISC-API-WRITE"],"implements":["DOM-DISC-LIST"]}}
== api_contracts/API-DISC-MUTE
{"id":"API-DISC-MUTE","title":"PUT and DELETE /discussions/:id/mute","statement":"PUT {API_URL}/discussions/:id/mute mutes and DELETE on the same URL unmutes for the caller; no body; 200 with the discussion, persisted; repeating changes nothing and answers 200. 401 signed out, 404 `Discussion not found` when the caller cannot see the id. Every answer that holds a discussion has `muted: boolean`, the caller's own; POST and PATCH /discussions ignore `muted`. Deleting a discussion forgets who muted it.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-mute.test.ts","asserts":["PUT and DELETE are persisted and repeatable","every answer holding a discussion has muted","401 and 404 as stated, changing nothing"]}],"links":{"implements":["DOM-MUTE"]}}
== behaviors/DISC-API-MUTE
{"id":"DISC-API-MUTE","title":"The mocked API mutes and unmutes","expectation":"When a client mutes or unmutes a discussion, the mocked API acts as API-DISC-MUTE says.","constraints":["Handlers make answers that hold a discussion with pres
... [5324 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,mute-discussion}.tsx features/discussions/api/mute-discussion.ts features/activity/components/activity-list.tsx features/users/components/delete-user.tsx features/users/api/delete-user.ts; cat testing/mocks/handlers/users.ts testing/mocks/handlers/muted.ts
````
<details><summary>result, 18046 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { CloseDiscussion } from './close-discussion';
import { MuteDiscussion } from './mute-discussion';
import { PublishDiscussion } from './publish-discussion';

export const DiscussionView = ({ discussionId }: { discussionId: string }) => {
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

  const discussion = discussionQuery?.data?.data;

  if (!discussion) return null;

  return (
    <div>
      <span className="text-xs font-bold">
        {formatDate(discussion.createdAt)}
      </span>
      {discussion.author && (
        <span className="ml-2 text-sm font-bold">
          by {discussion.author.firstName} {discussion.author.lastName}
        </span>
      )}
      {discussion.closed && (
        <span className="ml-2 rounded-md border px-2 py-0.5 text-xs font-medium text-muted-foreground">
          Closed
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          <MuteDiscussion id={discussionId} muted={discussion.muted} />
          {discussion.draft && <PublishDiscussion id={discussionId} />}
          {!discussion.draft && (
            <CloseDiscussion id={discussionId} closed={discussion.closed} />
          )}
          {!discussion.closed && (
            <UpdateDiscussion discussionId={discussionId} />
          )}
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
              <div className="mt-1 max-w-2xl text-sm text-gray-500">
                <MDPreview value={discussion.body} />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/c
... [15546 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form}.tsx testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts lib/api-client.ts lib/react-query.ts; cat app/routes/app/discussions/__tests__/discussions-closed.test.tsx | head -80; head -60 testing/mocks/handlers/__tests__/discussions-mute.test.ts; grep -rn "toEqual\|Object.keys" testing/mocks/handlers/__tests__ | head -30
````
<details><summary>result, 23620 chars</summary>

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

import { DiscardDialog } from './discard-dialog';
import { FormGuardContext } from './form-guard-context';
import { NavigationGuard } from './navigation-guard';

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
  const [isDirty, setDirty] = React.useState(false);
  const [isConfirming, setConfirming] = React.useState(false);
  const isSent = React.useRef(false);

  const guard = React.useMemo(
    () => ({
      setDirty,
      setSent: () => {
        isSent.current = true;
      },
    }),
    [],
  );

  const closeForm = React.useCallback(() => {
    isSent.current = false;
    setDirty(false);
    setConfirming(false);
    close();
  }, [close]);

  React.useEffect(() => {
    // an earlier form of this drawer may succeed while a new one is being written
    if (isDone && isSent.current) {
      closeForm();
    }
  }, [isDone, closeForm]);

  const hasChanges = isOpen && isDirty;

  React.useEffect(() => {
    if (!hasChanges) return;
    // reloading or closing the tab: the browser asks with its own dialog
    const ask = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', ask);
    return () => window.removeEventListener('beforeunload', ask);
  }, [hasChanges]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(nextOpen) => {
        if (nextOpen) {
          open();
        } else if (isDirty) {
          setConfirming(true);
        } else {
          closeForm();
        }
      }}
    >
      <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>
      <DrawerContent className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]">
        <div className="flex flex-col">
          <DrawerHeader>
            <DrawerTitle>{title}</DrawerTitle>
          </DrawerHeader>
          <FormGuardContext.Provider value={guard}>
            <div>{children}</div>
          </FormGuardContext.Provider>
    
... [21120 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/discussions/components/{create,delete}-discussion.tsx features/discussions/api/delete-discussion.ts features/activity/api/get-activity.ts features/users/api/update-profile.ts components/ui/form/textarea.tsx lib/auth.tsx; cat ../e2e/tests/smoke.spec.ts ../playwright.config.ts
````
<details><summary>result, 20571 chars</summary>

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
  // without one, the dialog is opened and closed through `open`
  triggerButton?: React.ReactElement;
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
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
  open: controlledOpen,
  onOpenChange,
}: ConfirmationDialogProps) => {
  const disclosure = useDisclosure();
  const isOpen = controlledOpen ?? disclosure.isOpen;
  const { open } = disclosure;
  const closeSelf = disclosure.close;
  const close = React.useCallback(() => {
    closeSelf();
    onOpenChange?.(false);
  }, [closeSelf, onOpenChange]);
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
      {triggerButton && <DialogTrigger asChild>{triggerButton}</DialogTrigger>}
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
... [18071 more characters]
````
</details>

I've read the graph and code and settled the design. Next I'm writing the mocked API, then the UI, tests and spec nodes.


**11. Bash** 
````
cat > /tmp/api.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)>=1, (p,old)
    s=s.replace(old,new,count)
    open(p,'w').write(s)

sub('testing/mocks/db.ts', "    closed: Boolean,\n", "    closed: Boolean,\n    // the comment marked as the answer, empty without one\n    answerId: String,\n")
sub('testing/mocks/db.ts', "  // one person's muting of one discussion\n", """  // one person's open report of one comment
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    discussionId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  // one person's muting of one discussion
""")

p='testing/mocks/handlers/muted.ts'
sub(p, "import { presentRecord } from './people';", "import { presentRecord } from './people';")
sub(p, """export const presentDiscussion = <T extends { id: string; authorId: string }>(
  discussion: T,
  viewer?: Viewer | null,
) => ({
  ...presentRecord(discussion, viewer?.teamId),
  muted: isMuted(discussion.id, viewer?.id),
});""", """export const presentDiscussion = <
  T extends { id: string; authorId: string; answerId: string },
>(
  discussion: T,
  viewer?: Viewer | null,
) => {
  const { answerId, ...rest } = presentRecord(discussion, viewer?.teamId);
  return {
    ...rest,
    answered: Boolean(answerId),
    muted: isMuted(discussion.id, viewer?.id),
  };
};""")

p='testing/mocks/handlers/discussions.ts'
sub(p, """        .map(({ authorId, ...discussion }) => ({
          ...discussion,""", """        .map(({ authorId, answerId, ...discussion }) => ({
          ...discussion,
          answered: Boolean(answerId),""")
sub(p, "return HttpResponse.json({ ...result, muted: false });", "return HttpResponse.json(presentDiscussion(result, user));")
sub(p, """        db.mute.deleteMany(ofIt);
        await persistDb('activity');""", """        db.mute.deleteMany(ofIt);
        // its comments cannot be reached any more, so their reports are gone
        db.report.deleteMany(ofIt);
        await persistDb('report');
        await persistDb('activity');""")

p='testing/mocks/handlers/comments.ts'
sub(p, """      const total = db.comment.count({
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
        .map(({ authorId, ...comment }) => ({
          ...comment,
          author: presentAuthor(authorId, user?.teamId),
        }));""", """      const all = db.comment.findMany({
        where: {
          discussionId: {
            equals: discussionId,
          },
        },
      });

      const total = all.length;

      const totalPages = Math.ceil(total / 10);

      const answerId = answerOf(discussionId
... [27957 more characters]
````
<details><summary>result (error), 1013 chars</summary>

````
Exit code 1
51:              // eg. src/features/discussions should not import from src/features/comments, etc.
53:                target: './src/features/auth',
58:                target: './src/features/comments',
63:                target: './src/features/discussions',
68:                target: './src/features/teams',
73:                target: './src/features/users',

/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/comments.ts
   11:1   error  `./discussions` import should occur before import of `./find-comment`                                                import/order
  229:12  error  Replace `⏎····`${env.API_URL}/comments/:commentId/answer`,⏎···` with ``${env.API_URL}/comments/:commentId/answer`,`  prettier/prettier
  232:1   error  Delete `··`                                                                                                          prettier/prettier

✖ 3 problems (3 errors, 0 warnings)
  3 errors and 0 warnings potentially fixable with the `--fix` option.
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && sed -n 40,100p .eslintrc.cjs; python3 - <<'EOF'
p='src/testing/mocks/handlers/reports.ts'
s=open(p).read()
a=s.index('// the report with its comment'); b=s.index('export const reportsHandlers')
s=s[:a]+s[b:]
s=s.replace('findTeamReport(report, user)','findVisibleComment(report.commentId, user)')
open(p,'w').write(s)
EOF
````
<details><summary>result, 2016 chars</summary>

````
        'plugin:testing-library/react',
        'plugin:jest-dom/recommended',
        'plugin:tailwindcss/recommended',
        'plugin:vitest/legacy-recommended',
      ],
      rules: {
        'import/no-restricted-paths': [
          'error',
          {
            zones: [
              // disables cross-feature imports:
              // eg. src/features/discussions should not import from src/features/comments, etc.
              {
                target: './src/features/auth',
                from: './src/features',
                except: ['./auth'],
              },
              {
                target: './src/features/comments',
                from: './src/features',
                except: ['./comments'],
              },
              {
                target: './src/features/discussions',
                from: './src/features',
                except: ['./discussions'],
              },
              {
                target: './src/features/teams',
                from: './src/features',
                except: ['./teams'],
              },
              {
                target: './src/features/users',
                from: './src/features',
                except: ['./users'],
              },
              // enforce unidirectional codebase:

              // e.g. src/app can import from src/features but not the other way around
              {
                target: './src/features',
                from: './src/app',
              },

              // e.g src/features and src/app can import from these shared modules but not the other way around
              {
                target: [
                  './src/components',
                  './src/hooks',
                  './src/lib',
                  './src/types',
                  './src/utils',
                ],
                from: ['./src/features', './src/app'],
              },
            ],
          },
        ],
        'import/no-cycle': 'error',
        'linebreak-style': ['error', 'unix'],
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
p='.eslintrc.cjs'
s=open(p).read()
z=lambda n:f"""              {{
                target: './src/features/{n}',
                from: './src/features',
                except: ['./{n}'],
              }},
"""
s=s.replace(z('discussions'), z('discussions')+z('reports'))
open(p,'w').write(s)
EOF
mkdir -p /tmp/x
cat > src/testing/mocks/handlers/__tests__/answers.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async (discussionProperties: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const starter = await createUser({ role: 'USER', teamId: admin.teamId });
  const other = await createUser({ role: 'USER', teamId: admin.teamId });
  const stranger = await createUser({ role: 'ADMIN' });
  const discussion = await createDiscussion({
    teamId: admin.teamId,
    authorId: starter.id,
    ...discussionProperties,
  });
  // 12 comments: two pages
  const comments = Array.from({ length: 12 }, (_, i) =>
    db.comment.create({
      discussionId: discussion.id,
      authorId: other.id,
      body: `c${i}`,
      createdAt: i + 1,
    }),
  );
  return { admin, starter, other, stranger, discussion, comments };
};

const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const mark = (id: string) => request('PUT', `/comments/${id}/answer`);
const unmark = (id: string) => request('DELETE', `/comments/${id}/answer`);
const page = async (discussionId: string, n = 1) =>
  (
    await request('GET', `/comments?discussionId=${discussionId}&page=${n}`)
  ).body.data.map((c: any) => [c.body, c.isAnswer]);
const answered = async (discussionId: string) => {
  const one = (await request('GET', `/discussions/${discussionId}`)).body.data;
  const [row] = (await request('GET', '/discussions')).body.data;
  expect(row.answered).toBe(one.answered);
  expect(one).not.toHaveProperty('answerId');
  expect(row).not.toHaveProperty('answerId');
  return one.answered;
};
const activity = async () =>
  (await request('GET', '/activity')).body.data.map((e: any) => e.type);

test(
  'there is one answer, first before paging, replaced and unmarked',
  { timeout: 30000 },
  async () => {
    const { starter, discussion, comments } = await setup();
    await loginAsUser(starter);
    expect(await answered(discussion.id)).toBe(false);

    // one that would be on the second page
    expect(await mark(comments[11].id)).toMatchObject({
      status: 200,
      body: { id: comments[11].id, isAnswer: true },
    });
    expect(await answered(discussion.id)).toBe(true);
    expect((await page(discussion.id))[0]).toEqual(['c11', true]);
    expect((await page(discussion.id))[1]).toEqual(['c0', false]);
    expect(awai
... [18555 more characters]
````
<details><summary>result, 2644 chars</summary>

````
            [36m<rect[39m
              [33mheight[39m=[32m"5"[39m
              [33mrx[39m=[32m"1"[39m
              [33mwidth[39m=[32m"20"[39m
              [33mx[39m=[32m"2"[39m
              [33my[39m=[32m"3"[39m
            [36m/>[39m
            [36m<path[39m
              [33md[39m=[32m"M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"[39m
            [36m/>[39m
            [36m<path[39m
              [33md[39m=[32m"m9.5 17 5-5"[39m
            [36m/>[39m
            [36m<path[39m
              [33md[39m=[32m"m9.5 12 5 5"[39m
            [36m/>[39m
          [36m</svg>[39m
          [36m<h4>[39m
            [0mNo Open Reports[0m
          [36m</h4>[39m
        [36m</div>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/app/routes/app/__tests__/reports.test.tsx:156:23
    154|   const { user } = await setup();
    155|   await openReports(user);
    156|   expect(await screen.findByRole('link', { name: 'Reports' })).toHaveA…
       |                       ^
    157|     'href',
    158|     '/app/reports',

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/4]⎯

 FAIL  src/testing/mocks/handlers/__tests__/answers.test.ts > only who started the discussion and admins of the team choose
AssertionError: expected 404 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 404

 ❯ src/testing/mocks/handlers/__tests__/answers.test.ts:108:37
    106|     const id = comments[0].id;
    107| 
    108|     expect((await mark(id)).status).toBe(401);
       |                                     ^
    109|     await loginAsUser(other);
    110|     expect((await mark(id)).status).toBe(403);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/4]⎯

 FAIL  src/testing/mocks/handlers/__tests__/reports.test.ts > refused reports are not kept
AssertionError: expected 404 to be 401 // Object.is equality

- Expected
+ Received

- 401
+ 404

 ❯ src/testing/mocks/handlers/__tests__/reports.test.ts:105:45
    103|   const comment = add('text');
    104| 
    105|   expect((await report(comment.id)).status).toBe(401);
       |                                             ^
    106|   expect((await request('GET', '/reports')).status).toBe(401);
    107|   await loginAsUser(member);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/4]⎯

 Test Files  3 failed | 38 passed (41)
      Tests  4 failed | 167 passed (
... [144 more characters]
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
for p,anchor in [('src/testing/mocks/handlers/__tests__/answers.test.ts','    const id = comments[0].id;\n'),('src/testing/mocks/handlers/__tests__/reports.test.ts',"  const comment = add('text');\n")]:
    s=open(p).read()
    s=s.replace(anchor, anchor+"    // the cookie of an earlier test would sign somebody in\n    Cookies.remove(AUTH_COOKIE);\n",1)
    s="import Cookies from 'js-cookie';\n\n"+s.replace("import { db } from '@/testing/mocks/db';\n","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';\n")
    open(p,'w').write(s)
p='src/app/routes/app/__tests__/reports.test.tsx'
s=open(p).read()
s=s.replace("import { useNotifications }","import { DashboardLayout } from '@/components/layouts';\nimport { useNotifications }")
a=s.index("test('the page and its link")
s=s[:a]+'''test('the page is for admins only', async () => {
  const { user, theirs, discussion } = await setup('USER');
  db.report.create({
    commentId: theirs.id,
    discussionId: discussion.id,
    reporterId: user.id,
    reason: 'Spam',
  });
  await openReports(user);
  expect(
    await screen.findByText('Only admin can view this.'),
  ).toBeInTheDocument();
  expect(screen.queryByRole('list', { name: 'reports' })).not.toBeInTheDocument();
});

test.each([
  ['ADMIN', ['/app/reports']],
  ['USER', []],
])('the navigation of %s leads to Reports: %j', async (role, targets) => {
  const { user } = await setup(role);
  await renderApp(<DashboardLayout>page</DashboardLayout>, { user });
  await screen.findByText('page');
  expect(
    screen
      .queryAllByRole('link', { name: 'Reports' })
      .map((link) => link.getAttribute('href')),
  ).toEqual(targets);
});
'''
open(p,'w').write(s)
EOF
yarn -s eslint --fix "src/**/__tests__/{answers,reports,discussions-answer}.test.{ts,tsx}"; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "FAIL|Tests |Test Files|Error:|❯ src" | head -30
````
<details><summary>result, 425 chars</summary>

````
 ❯ src/app/routes/app/__tests__/reports.test.tsx  (5 tests | 1 failed) 2695ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/reports.test.tsx > an admin reads the open reports and is asked before Done removes one
AssertionError: expected 2 to be 1 // Object.is equality
 ❯ src/app/routes/app/__tests__/reports.test.tsx:134:31
 Test Files  1 failed | 40 passed (41)
      Tests  1 failed | 171 passed (172)
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/reports.test.tsx'
s=open(p).read()
a=s.index("const openDiscussion")
s=s[:a]+'''// the mocked database keeps what earlier tests of this file stored
const reportsOf = (commentId: string) =>
  db.report.findMany({ where: { commentId: { equals: commentId } } });

'''+s[a:]
s=s.replace("expect(db.report.count()).toBe(0);\n\n    await send();","expect(reportsOf(theirs.id)).toEqual([]);\n\n    await send();")
s=s.replace("expect(db.report.getAll()).toMatchObject([","expect(reportsOf(theirs.id)).toMatchObject([")
s=s.replace("expect(db.report.count()).toBe(1);","expect(reportsOf(theirs.id)).toHaveLength(1);")
s=s.replace("expect(db.report.count()).toBe(0);","expect(reportsOf(theirs.id)).toEqual([]);")
open(p,'w').write(s)
EOF
yarn -s eslint --fix src/app/routes/app/__tests__/reports.test.tsx; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "FAIL|Tests |Test Files|Error:|❯ src" | head -30; grep -n "count()" src/testing/mocks/handlers/__tests__/reports.test.ts
````
<details><summary>result, 227 chars</summary>

````
 Test Files  41 passed (41)
      Tests  172 passed (172)
130:  expect(db.report.count()).toBe(0);
147:    expect(db.report.count()).toBe(4);
151:    expect(db.report.count()).toBe(2);
158:    expect(db.report.count()).toBe(0);
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react && ursus new --help | head -60; cat specgraph/nodes/behaviors/ACT-PAGE.json
````
<details><summary>result, 3126 chars</summary>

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
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT-PAGE",
  "type": "behavior",
  "title": "The Activity page",
  "expectation": "When a signed-in user, of any role, chooses `Activity` in the navigation, /app/activity lists their activity, newest first, 20 per page, each entry saying who did what in which discussion and when, with a link to the discussion.",
  "constraints": [
    "An entry reads `<actorName> <verb> <discussionTitle>`, the title being the link; verbs: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned. A list with accessible name `activity`; `No Activity Yet` when there is none.",
    "The page is the `page` query parameter; a page past the end is r
... [626 more characters]
````
</details>

Backend, UI and tests pass (172/172). Now I'm tidying redundant cache invalidations, adding a few missing tests, then updating the spec graph.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git checkout -q src/features/users/api/delete-user.ts src/features/comments/api/delete-comment.ts src/features/discussions/api/delete-discussion.ts && python3 - <<'EOF'
p='src/features/reports/api/create-report.ts'
s=open(p).read()
a=s.index('type UseCreateReportOptions')
s=s[:a]+'''type UseCreateReportOptions = {
  mutationConfig?: MutationConfig<typeof createReport>;
};

export const useCreateReport = ({
  mutationConfig,
}: UseCreateReportOptions = {}) => {
  return useMutation({
    ...mutationConfig,
    mutationFn: createReport,
  });
};
'''
s=s.replace("import { useMutation, useQueryClient }","import { useMutation }")
open(p,'w').write(s)

p='src/testing/mocks/handlers/__tests__/reports.test.ts'
s=open(p).read()
s=s.replace("""    await loginAsUser(admin);
    expect(await reports()).toEqual([""","""    // reports are open work, not news: muting does not hide them
    await loginAsUser(admin);
    await request('PUT', `/discussions/${discussion.id}/mute`);
    expect(await reports()).toEqual([""")
s=s.replace("""test(
  'reports are gone with their comment""","""test(
  'a report on a closed discussion is taken',
  { timeout: 20000 },
  async () => {
    const { member, discussion, add } = await setup();
    const comment = add('text');
    db.discussion.update({
      where: { id: { equals: discussion.id } },
      data: { closed: true },
    });
    await loginAsUser(member);
    expect((await report(comment.id)).status).toBe(200);
  },
);

test(
  'reports are gone with their comment""")
s=s.replace("    expect(db.report.count()).toBe(0);\n  },\n);\n\ntest(\n  'a report on","    expect(db.report.count()).toBe(0);\n  },\n);\n\ntest(\n  'a report on")
# independent of what earlier tests stored
s=s.replace("""    const first = add('first');""","""    db.report.deleteMany({ where: { id: { contains: '' } } });
    const first = add('first');""")
open(p,'w').write(s)

p='src/testing/mocks/handlers/__tests__/answers.test.ts'
s=open(p).read()
s=s.replace("""    await request('DELETE', `/comments/${comments[0].id}`);
    expect(await answered""","""    const added = await request('POST', '/comments', {
      discussionId: discussion.id,
      body: 'late',
    });
    expect(added.body.isAnswer).toBe(false);
    expect(
      (await request('DELETE', `/comments/${comments[0].id}`)).body.isAnswer,
    ).toBe(true);
    expect(await answered""")
open(p,'w').write(s)

p='src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx'
s=open(p).read()
s=s.replace("import DiscussionRoute","import ActivityRoute from '../../activity';\nimport DiscussionRoute")
s+='''
test('the activity says who marked and unmarked an answer', async () => {
  const { user, discussion } = await setup();
  ['answer_marked', 'answer_unmarked'].forEach((type, i) =>
    db.activity.create({
      type,
      actorId: user.id,
      discussionId: discussion.id,
      createdAt: i + 1,
    }),
  );
  await renderApp(<Activity
... [12606 more characters]
````
<details><summary>result, 2269 chars</summary>

````
 Test Files  41 passed (41)
      Tests  174 passed (174)
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/policies/POL-CONFIRM-FINAL.json
formatted nodes/domains/DOM-DISC-CLOSED.json
formatted nodes/policies/POL-ACTIVITY-COMPLETE.json
formatted nodes/policies/POL-MUTED-SILENT.json
formatted nodes/domains/DOM-ACTIVITY.json
formatted nodes/behaviors/ACT-PAGE.json
7 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: API-DISC-LIST, POL-CONFIRM-FINAL, DOM-DISC-CLOSED, POL-ACTIVITY-COMPLETE, POL-MUTED-SILENT, DOM-ACTIVITY, ACT-PAGE, ANSWERS, REPORTS, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, POL-REPORT-CONFIDENTIAL, DOM-REPORT, API-REPORTS, REPORT-API, REPORT-SEND-UI, REPORT-PAGE
Changed, but not in what they say: POL-DISC-CODE, APP

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
API-DISC-CLOSE	Close, reopen and refusals of a closed discussion	via DOM-DISC-CLOSED
DISC-API-CLOSE	The API closes, reopens and protects closed discussions	via DOM-DISC-CLOSED
DISC-CLOSE-UI	Close and reopen on the page; closed ones offer no change	via DOM-DISC-CLOSED
API-ACTIVITY	GET /activity	via DOM-ACTIVITY
ACT-API	The mocked API records and lists activity	via DOM-ACTIVITY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
POL-CONFIRM-FINAL	What cannot be taken back asks first	binds 40 nodes
DOM-DISC-CLOSED	Closed discussion	binds 40 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion shows up in the activity	binds 40 nodes
POL-MUTED-SILENT	A muted discussion does not make itself heard	binds 40 nodes
DOM-ACTIVITY	Activity entry	binds 40 nodes
DOM-ANSWER	The answer of a discussion	binds 40 nodes
POL-REPORT-CONFIDENTIAL	A report is between the person and the admins	binds 40 nodes
DOM-REPORT	Report of a comment	binds 40 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
0 finding(s)
components: 1 (largest 61 node(s))
````
</details>

**18. Bash** 
````
cat specgraph/nodes/behaviors/{DISC-CLOSE-UI,DISC-API-CLOSE,ACT-API}.json specgraph/nodes/api_contracts/{API-DISC-CLOSE,API-ACTIVITY}.json | jq -c '[.id,.expectation,.statement,.constraints]'
sed -i 's/`Reported by ${user.firstName} ${user.lastName}, ${formatDate(createdAt)}`/`Reported by ${user.firstName} ${user.lastName}, 3 Mar 2026, 14:05`/; /import { formatDate }/d' apps/react-vite/src/app/routes/app/__tests__/reports.test.tsx
cat > /tmp/mutate.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'
ans=H+'__tests__/answers.test.ts'; rep=H+'__tests__/reports.test.ts'
au='src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx'
ru='src/app/routes/app/__tests__/reports.test.tsx'
R='src/features/reports/components/'
D='src/app/routes/app/discussions/discussion.tsx'
M=[
('starter/admin only',H+'comments.ts',"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",ans),
('closed 409',H+'comments.ts',"    if (discussion.closed) {\n      return closedRefusal();\n    }\n    // unmarking","    // unmarking",ans),
('answer first',H+'comments.ts',".sort((a, b) => Number(b.id === answerId) - Number(a.id === answerId))","",ans),
('unmark other',H+'comments.ts',"(discussion.answerId === commentId) !== isAnswer","true",ans),
('clear on delete',H+'comments.ts',"data: { answerId: '' },","data: {},",ans),
('answer activity',H+'comments.ts',"      await recordActivity(\n        isAnswer","      if (0) await recordActivity(\n        isAnswer",ans),
('comment team',H+'find-comment.ts',"comment && findVisibleDiscussion(comment.discussionId, user);","comment && db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } });",ans+' '+rep),
('GET admin',H+'reports.ts',"if (user?.role !== 'ADMIN') {","if (!user) {",rep),
('DELETE admin',H+'reports.ts',"""        if (user?.role !== 'ADMIN') {""","""        if (!user) {""",rep),
('DELETE team',H+'reports.ts',"!report || !findVisibleComment(report.commentId, user)","!report",rep),
('GET team',H+'reports.ts',"if (!found) return [];","if (!found) return [];\n          void 0;",None),
('own',H+'reports.ts',"found.comment.authorId === user?.id","false",rep),
('trim',H+'reports.ts',"data.reason.trim()","data.reason",rep),
('order',H+'reports.ts',".sort((a, b) => b.createdAt - a.createdAt)",".sort((a, b) => a.createdAt - b.createdAt)",rep),
('gone with comment',H+'comments.ts',"db.report.deleteMany({ where: { commentId: { equals: result.id } } });","",rep),
('gone with discussion',H+'discussions.ts',"db.report.deleteMany(ofIt);","",rep),
('ui closed',"src/features/comments/components/comments-list.tsx","canMarkAnswer && !closed","canMarkAnswer",au),
('ui policy','src/lib/authorization.tsx',"user.role === 'ADMIN' || discussion.author?.id === user.id","true",au),
('badge','src/features/discussions/components/discussions-list.tsx',"{answered && (","{true && (",au),
('own button',D,"comment.author.id !== user.data?.id && (","true && (",ru),
('send asks',R+'report-comment.tsx',"onSubmit={
... [1433 more characters]
````
<details><summary>result, 4804 chars</summary>

````
["DISC-CLOSE-UI","When an admin clicks `Close discussion` or `Reopen discussion` on a discussion's page, it is closed or open again, and while it is closed neither the page nor the list offers any change of its content, and its list row says `Closed`.",null,["The buttons are for admins only, not on the page of a draft, and ask no question (they undo each other).","The page of a closed discussion shows `Closed` next to date and author (decided for the owner), and its comments without `Create Comment` and `Delete Comment`.","The row's title cell holds an element whose text is exactly `Closed`."]]
["DISC-API-CLOSE","When a client closes, reopens or changes a discussion, the mocked API acts as API-DISC-CLOSE says.",null,null]
["ACT-API","When something is done in a discussion the mocked API records it, and GET /activity answers as API-ACTIVITY says.",null,["Handlers report what they did through recordActivity in handlers/activity-log.ts, after the change is stored."]]
["API-DISC-CLOSE",null,"PUT {API_URL}/discussions/:id/close closes and DELETE on the same URL reopens; no body; 200 with the updated discussion, persisted; closing a closed or reopening an open one changes nothing and answers 200. 401 signed out, 403 non-admin, 404 `Discussion not found` when the caller cannot see the id, 400 `You cannot close a draft` for one's own draft. Every answer that holds a discussion has `closed`. On a closed discussion PATCH, POST /comments and DELETE /comments/:id (for any comment of it, whoever asks) answer 409 `{ message: 'Discussion is closed' }` and change nothing; the refusals by sign-in and role of PATCH come first. POST and PATCH /discussions ignore `closed`.",null]
["API-ACTIVITY",null,"GET {API_URL}/activity?page=N answers 200 `{ data: [{ id, type, actorName, discussionId, discussionTitle, createdAt }], meta: { page, total, totalPages } }`: that page of the caller's activity (DOM-ACTIVITY). `actorName` is first and last name. A page that is not a positive integer means 1; a page past the end has empty data with the true meta. 401 signed out. Type ActivityEntry in src/types/api.ts.",null]
starter/admin only caught
closed 409 caught
answer first caught
unmark other caught
clear on delete caught
answer activity caught
comment team caught
GET admin caught
DELETE admin caught
DELETE team caught
own caught
trim caught
order caught
gone with comment caught
gone with discussion caught
ui closed caught
ui policy caught
badge caught
own button caught
send asks caught
do
... [2304 more characters]
````
</details>

**19. Bash** 
````
python3 - <<'EOF'
p='src/app/routes/app/__tests__/reports.test.tsx'
s=open(p).read()
s=s.replace("import { db } from '@/testing/mocks/db';\n","import { db } from '@/testing/mocks/db';\nimport { server } from '@/testing/mocks/server';\n")
s=s.replace("const openDiscussion =","""// what was sent to change the reports: a request takes a while to arrive in
// the database, so looking there right after a click proves nothing
const watchReportRequests = () => {
  const sent: string[] = [];
  server.events.on('request:start', ({ request }) => {
    if (request.method !== 'GET' && request.url.includes('/reports')) {
      sent.push(request.method);
    }
  });
  return sent;
};

afterEach(() => server.events.removeAllListeners());

const openDiscussion =""")
s=s.replace("""    await openDiscussion(user, discussion.id);
    // one""","""    const sent = watchReportRequests();
    await openDiscussion(user, discussion.id);
    // one""")
s=s.replace("""    expect(reportsOf(theirs.id)).toEqual([]);

    await send();""","""    expect(sent).toEqual([]);

    await send();""")
s=s.replace("""    await openReports(user);
    const item""","""    const sent = watchReportRequests();
    await openReports(user);
    const item""")
s=s.replace("""    expect(reportsOf(theirs.id)).toHaveLength(1);
""","""    expect(sent).toEqual([]);
""")
open(p,'w').write(s)
EOF
yarn -s eslint --fix src/app/routes/app/__tests__/reports.test.tsx; sed -i 's/^for name,p,a,b,t in M:/M=[m for m in M if m[0] in ("done asks","send asks")]\n# cancel that still sends\nM.append(("cancel sends",R+"report-comment.tsx","onOpenChange={(open) => !open \&\& setToSend(undefined)}","onOpenChange={(open) => { if (!open \&\& toSend) { onSend(toSend); setToSend(undefined); } }}",ru))\nfor name,p,a,b,t in M:/' /tmp/mutate.py; python3 /tmp/mutate.py; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "FAIL|Tests |Test Files" ; ls -a . | grep env; ls e2e; git status --short --ignored | grep '!!'
````
<details><summary>result, 256 chars</summary>

````
send asks caught
done asks caught
cancel sends caught
GET team caught
 Test Files  41 passed (41)
      Tests  174 passed (174)
.env
.env.example
.env.example-e2e
vite-env.d.ts
tests
!! ../../.claude/
!! .env
!! e2e/.auth/
!! node_modules/
!! test-results/
````
</details>

**20. Bash** 
````
ls mocked-db.json 2>/dev/null; cat .env; (yarn -s vite-node mock-server.ts > /tmp/mock.log 2>&1 &); sleep 5; timeout 200 yarn -s playwright test --reporter=line 2>&1 | tail -30
````
<details><summary>result, 1210 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true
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

**21. Bash** 
````
pkill -f mock-server.ts; rm -f mocked-db.json
cat > tmp-pw.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig({
  ...base,
  reporter: 'line',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
});
EOF
cat > e2e/tests/tmp-flow.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('answer and report in a browser', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('How do we deploy?');
  await page.getByLabel('Body').fill('Question');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'View' }).click();
  for (const body of ['first reply', 'second reply']) {
    await page.getByRole('button', { name: 'Create Comment' }).click();
    await page.getByLabel('Body').fill(body);
    await page.getByRole('button', { name: 'Submit' }).click();
    await expect(page.getByText(body)).toBeVisible();
  }
  await page.getByRole('button', { name: 'Mark as answer' }).nth(1).click();
  await expect(page.getByRole('listitem').filter({ hasText: 'reply' }).first()).toContainText('Answer');
  await page.screenshot({ path: '/tmp/answer.png', fullPage: true });
  // somebody else's comment, put into the stored mock data
  await page.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db')!);
    db.comment.push({ id: 'x', body: 'rude reply', authorId: 'gone', discussionId: db.discussion[0].id, createdAt: Date.now() });
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await page.reload();
  await page.getByRole('button', { name: 'Report' }).click();
  await page.getByLabel('Reason').fill('Not kind');
  await page.getByRole('button', { name: 'Send report' }).click();
  await page.getByRole('dialog', { name: /Send Report$/ }).getByRole('button', { name: 'Send report' }).click();
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await page.getByRole('link', { name: 'Reports' }).click();
  await expect(page.getByText('Reason: Not kind')).toBeVisible();
  await page.screenshot({ path: '/tmp/reports.png', fullPage: true });
  await page.getByRole('button', { name: 'Done' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Done' }).click();
  await expect(page.getByText('No Open Reports')).toBeVisible();
});
EOF
timeout 250 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | tail -30
````
<details><summary>result, 590 chars</summary>

````
Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/tmp-flow.spec.ts:3:1 › answer and report in a browser
[1A[2K  4 passed (38.9s)
````
</details>

**22. Read** 
````
{
 "file_path": "/tmp/answer.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**23. Read** 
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

**24. Bash** 
````
rm -rf tmp-pw.config.ts e2e/tests/tmp-flow.spec.ts test-results e2e/.auth/user.json mocked-db.json; git status --short | head -50; cd ../..; cat .husky/pre-commit; git config core.hooksPath
````
<details><summary>result (error), 2371 chars</summary>

````
Exit code 1
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/authorization.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/handlers/muted.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/ACT-PAGE.json
 M ../../specgraph/nodes/domains/DOM-ACTIVITY.json
 M ../../specgraph/nodes/domains/DOM-DISC-CLOSED.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
 M ../../specgraph/nodes/policies/POL-CONFIRM-FINAL.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-MUTED-SILENT.json
?? src/app/routes/app/__tests__/reports.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/set-comment-answer.ts
?? src/features/comments/components/mark-answer.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/__tests__/answers.test.ts
?? src/testing/mocks/handlers/__tests__/reports.test.ts
?? src/testing/mocks/handlers/find-comment.ts
?? src/testing/mocks/handlers/reports.ts
?? ../../specgraph/nodes/api_contracts/API-ANSWER.json
?? ../../specgraph/nodes/api_contracts/API-REPORTS.json
?? ../../specgraph/nodes/behaviors/ANSWER-API.json
?? ../../specgraph/nodes/behaviors/ANSWER-UI.json
?? ../../specgraph/nodes/behaviors/REPORT-API.json
?? ../../specgraph/nodes/behaviors/REPORT-PAGE.json
?? ../../specgraph/nodes/behaviors/REPORT-SEND-UI.json
?? ../../specgraph/nodes/domains/DOM-ANSWER.json
?? ../../specgraph/nodes/domains/DOM-REPORT.json
?? ../../specgraph/nodes/features/ANSWERS.json
?? ../../specgraph/nodes/features/REPORTS.json
?? ../../specgraph/nodes/policies/POL-REPORT-CONFIDENTIAL.json
yarn --cwd apps/nextjs-app lint-staged && yarn --cwd apps/nextjs-pages lint-staged && yarn --cwd apps/react-vite lint-staged
````
</details>

Everything passes, including the browser run. Now a last graph check, then the work log and commit.


**25. Bash** 
````
cd /work/bulletproof-react && ursus check --strict && ursus fmt --check; ursus context --subtree ANSWERS REPORTS > /tmp/ctx.txt; grep -E "^#" /tmp/ctx.txt | head -50; sed -n '/Named in the text/,$p' /tmp/ctx.txt; ursus show DEC-DISC-URL | jq -r .statement 2>/dev/null | head
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Closed discussions vs. answers** (guess, minor). The request is silent on closed discussions; DOM-DISC-CLOSED forbids later additions that change content. Decided: marking/unmarking is 409 and not offered; reporting stays possible.
- **POL-ACTIVITY-COMPLETE vs. confidential reports** (graph conflict, major). "Whatever anybody does in a discussion ... is recorded" would have published reports. Added reports and `Done` to the policy's exceptions.
- **POL-MUTED-SILENT vs. Reports page** (guess, minor). Unclear whether the list of open reports "points out what is new". Decided it is a work list; muted discussions' reports stay.
- **POL-CONFIRM-FINAL vs. "Send report"** (guess, major). The request names a form with "Send report", but a sent report cannot be withdrawn. Added a confirmation after it, and one for `Done`.
- **Repo: eslint cross-feature zones are a hand-written list** (minor). A new feature is unchecked until added. Added `reports`; `activity` is still missing from the list (not touched).
- **Tests: mock db and login cookie survive between tests of one file** (minor). Signed-out and count assertions failed at first; tests now clear the cookie / filter by id.
- **Tests: "nothing happened" checks passed with broken code** (minor). Counting rows right after a click ran before the delayed request arrived; a mutation check showed it. Tests now record the requests sent.
- **Playwright** (minor). The project's Playwright wants a browser build that is not installed. Ran with a temporary config pointing to /opt/pw-browsers/chromium, then removed it.
- **Cleanup** (minor). After the e2e run I removed `test-results/` and `e2e/.auth/user.json`, ignored files that were already there before; the next e2e run recreates them.
- **Seen, not changed** (minor, older than this task): POST /comments lets the client override `authorId` (spread of the body), which would also let someone report-proof or frame a comment; GET /comments does not check team or draft; DELETE /comments/:id lets an admin of another team delete.
EOF
sed -i "s/which would also let someone report-proof or frame a comment/so a comment can be posted under someone else's name (which reports would then show)/" /work/handoff/worklog.md
git add -A && git status --short | grep -v '^[AM] ' ; git commit -qF - <<'EOF'
Add marked answers and confidential comment reports

- PUT/DELETE /comments/:id/answer, `isAnswer` in comments, `answered` in
  discussions; the answer is first, the list says Answered
- POST/GET/DELETE /reports, Report at comments, admin page /app/reports
- Reports are removed with their comment or its discussion

Open decisions:
- A clo
... [1572 more characters]
````
<details><summary>result, 2842 chars</summary>

````
ok: 0 error(s), 0 warning(s)
# ANSWERS [feature]: Mark the answer of a discussion
# DOM-ANSWER [domain]: The answer of a discussion
# API-ANSWER [api_contract]: PUT and DELETE /comments/:id/answer
# ANSWER-API [behavior]: The mocked API marks the answer
# ANSWER-UI [behavior]: Choosing and finding the answer
# REPORTS [feature]: Report comments to the admins
# POL-REPORT-CONFIDENTIAL [policy]: A report is between the person and the admins
# DOM-REPORT [domain]: Report of a comment
# API-REPORTS [api_contract]: POST, GET and DELETE /reports
# REPORT-API [behavior]: The mocked API keeps reports
# REPORT-SEND-UI [behavior]: Report at a comment
# REPORT-PAGE [behavior]: The page Reports
# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)
## POL-DISC-CODE [policy]: Codebase conventions for the discussions work
## POL-DRAFT-PRIVATE [policy]: Nobody but its author learns that a draft exists
## POL-FORM-DISCARD [policy]: Nobody loses what they have typed
## POL-NO-SUCCESS-MSG [policy]: No new success messages
## POL-CONFIRM-FINAL [policy]: What cannot be taken back asks first
## POL-COUNTS [policy]: Numbers of things stop at 99+
## POL-FORMER-MEMBER [policy]: Who left the team is only ever Former member
## DOM-DISC-CLOSED [domain]: Closed discussion
## POL-ACTIVITY-COMPLETE [policy]: Whatever is done in a discussion shows up in the activity
## POL-MUTED-SILENT [policy]: A muted discussion does not make itself heard
## POL-TIMES [policy]: Times read Today, Yesterday or a date
## DOM-ACTIVITY [domain]: Activity entry
## DOM-MUTE [domain]: Muted discussion
# Groups these nodes are in
## APP [feature]: Team discussion app
On /app/discussions the search term, sort and page are the query parameters `q`, `sort` (`newest`|`oldest`|`title`) and `page`, read with the meaning in DOM-DISC-LIST. Defaults are never written: no `q` when there is no search, no `sort=newest`, no `page=1`. The only other list state is the text being typed in the search box. The route clientLoader, the list and the query key all derive q, sort and page from the address through one shared parser in the discussions feature, so the loader prefetches exactly what the list reads. React Query keys for lists stay under the `['discussions', ...]` prefix and include q, sort and page. Create and delete invalidate `getDiscussionsQueryOptions().queryKey`; called without arguments it must still be exa
... [342 more characters]
````
</details>

Both features are built in `apps/react-vite`, including the mocked API, and committed with the spec graph as one commit (`0031223`).

**What you get**
- **Answers:** whoever started the discussion, and admins, can mark or unmark a comment. The answer comes first on the page with the word "Answer", and the list shows "Answered". Deleting the answer leaves the discussion unanswered.
- **Reports:** "Report" appears at other people's comments and opens a form with "Reason" and "Send report". Admins get `/app/reports`, where "Done" removes a report. Reports are deleted along with their comment or discussion.

**Decisions for you**

The first four change or extend existing rules; the commit message has the wording for the first three.
- **Closed discussions:** the answer can't be marked or unmarked there (409), but comments can still be reported.
- **Activity:** marking and unmarking an answer show up in it. Reports never do, because they are confidential.
- **Muting:** an admin who muted a discussion still sees its reports, since they are work to do rather than news.
- **Confirmations:** "Send report" and "Done" both ask first, because neither can be undone. This adds a step your request didn't mention.
- **Admins' own comments:** admins see all of their team's reports, including ones about their own comments.
- **Repeat reports:** the same person can report a comment more than once.
- **Other limits:** you can't report your own comment, and handled reports are deleted with no history.

**Checks**
- **Tests:** `yarn vitest run` passed 174 of 174.
- **Types and lint:** `yarn check-types` and `yarn lint` are clean.
- **Spec graph:** `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync` is ok.
- **Browser:** the two existing e2e tests, their login setup and a temporary test of the new flows passed (4 of 4). This used the preinstalled Chromium through a temporary config, which I removed.
- **Test strength:** I deliberately broke key rules in the code to see that a test fails. One check, on "Done" asking first, didn't catch it, so I fixed the test and it does now.

**Older problems I noticed but didn't fix** (worth a follow-up)
- `POST /comments` lets a client set `authorId`, so a comment can be posted under someone else's name, and a report would then blame that person.
- `GET /comments` doesn't check the team or draft status.
- An admin of another team can delete a comment.

The work log is at `/work/handoff/worklog.md`.
