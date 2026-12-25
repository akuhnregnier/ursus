# 1 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -5; ls; ls specgraph specgraph/* .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16128 chars</summary>

````
7d065ff feat(react-vite): answers to discussions and confidential comment reports
bf32c98 feat(react-vite): activity page, muting discussions, relative times
f688d6f feat(react-vite): closed discussions, comment counts, former members
4986c9a feat(react-vite): draft discussions and discard confirmation
ab15bf4 Initial commit
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
specgraph/graph.json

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
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): t
... [13628 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/minimalism.md | head -80
````
<details><summary>result, 22968 chars</summary>

````
# Nodes

APP [feature]: Team collaboration app
  ACTIVITY [feature]: Activity and muting
    ACTIVITY-API [behavior]: The mocked API records and lists activity and mutes
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    API-DISC-MUTE [api_contract]: Mute and unmute endpoints
    DOM-ACTIVITY [domain]: Activity entry
    MUTE-UI [behavior]: Mute and Unmute on the page of a discussion
  ANSWER [feature]: Answers
    ANSWER-API [behavior]: The mocked API marks, unmarks and lists answers
    ANSWER-UI [behavior]: Mark the answer on the page of a discussion
    API-ANSWER [api_contract]: Mark and unmark the answer
    DOM-ANSWER [domain]: Answer of a discussion
  CLOSED [feature]: Closed discussions
    API-DISC-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and freezes discussions
    CLOSE-UI [behavior]: Admins close and reopen a discussion on its page
    DOM-DISC-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: The list shows how many comments each discussion has
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  DRAFT [feature]: Draft discussions
    API-DISC-DRAFT [api_contract]: Draft requests of the discussions and comments API
    DOM-DISC-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API saves, publishes and protects drafts
    DRAFT-SIGNOUT [behav
... [20468 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-DISC-DRAFT DOM-DISC-CLOSED DOM-ACTIVITY ACTIVITY-API ACTIVITY-UI FORM-DISCARD DRAFT-SIGNOUT ANSWER-API DOM-ANSWER DISC-FRESH DISC-COMMENT-COUNT --rule-titles
````
<details><summary>result, 15825 chars</summary>

````
# DOM-DISC-DRAFT [domain]: Draft discussion

A discussion is a draft or published (`draft: boolean`, false unless it was saved as a draft). The author of a draft is the admin who saved it. Publishing turns a draft into a published discussion that the team sees; its createdAt becomes the moment of publishing, which also is its place in every order. There is no way back to a draft. The author edits and deletes a draft like any other discussion; a draft can be neither pinned nor commented on.

Rules: the shared ones
In: DRAFT

# DOM-DISC-CLOSED [domain]: Closed discussion

A published discussion is open or closed (`closed: boolean`, false when created, shared by everyone in the team). Only an ADMIN of the discussion's team can close or reopen it. What a closed discussion allows is in POL-CLOSED. A draft cannot be closed. Deleting, pinning and the order of the list do not depend on it.

Rules: the shared ones
In: CLOSED

# DOM-ACTIVITY [domain]: Activity entry

An entry records who did what in which discussion and when. Its type is one of `discussion_created` (created published, or a draft published: the publisher, at the moment of publishing), `discussion_edited` (title or body changed), `comment_added`, `comment_deleted` (by whoever deleted it, not the comment's author), `discussion_closed`, `discussion_reopened`, `answer_marked` (also when it replaces another) and `answer_unmarked`. A team's activity is its entries newest first, entries of the same moment latest first, 20 per page, the caller's own actions included. It starts empty: nothing is made up for what happened before entries were recorded. Muting hides entries and does not remove them: after unmuting they are there again, those from the muted time included. An entry names the person and the discussion title as they are now, not as they were.

Rules: the shared ones
In: ACTIVITY

# ACTIVITY-API [behavior]: The mocked API records and lists activity and mutes

When a client changes, mutes or asks for the activity of discussions, the mocked API acts as API-ACTIVITY, API-DISC-MUTE and DOM-ACTIVITY say.

Rules: the shared ones
In: ACTIVITY
Implements: API-ACTIVITY, API-DISC-MUTE, DOM-ACTIVITY

# ACTIVITY-UI [behavior]: The Activity page

Everyone has `Activity` in the navigation, leading to `/app/activity`. It lists the activity newest first, each entry as a sentence with its time: `Ann Lee commented on Summer party`, with `created`, `edited`, `commented on`, `deleted a comment on`, `closed`, `reopened`,
... [13325 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json | head -30; find src e2e -type f -not -path '*/components/ui/*' | grep -v node_modules | sort; cat src/app/routes/app/dashboard.tsx
````
<details><summary>result, 8449 chars</summary>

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
e2e/.auth/user.json
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/comment-report.test.tsx
src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-comment-count.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/former-member.test.tsx
src/app/routes/app/discussions/discussion.t
... [5949 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/activity.ts testing/mocks/handlers/discussions.ts; cat testing/mocks/handlers/comments.ts testing/mocks/handlers/index.ts testing/mocks/db.ts
````
<details><summary>result, 28540 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  canSeeDiscussion,
  isMuted,
  networkDelay,
  parsePage,
  presentAuthor,
  requireAuth,
} from '../utils';

const PAGE_SIZE = 20;

export const activityHandlers = [
  http.get(`${env.API_URL}/activity`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const page = parsePage(new URL(request.url).searchParams.get('page'));

      const entries = db.activity
        .findMany({ where: { teamId: { equals: user!.teamId } } })
        // entries of the same moment: the latest first, the sort keeps that
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        .flatMap((entry) => {
          const discussion = db.discussion.findFirst({
            where: { id: { equals: entry.discussionId } },
          });
          if (
            !discussion ||
            !canSeeDiscussion(discussion, user!.id) ||
            isMuted(discussion.id, user!.id)
          ) {
            return [];
          }
          return [{ entry, discussion }];
        });

      const total = entries.length;

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ entry, discussion }) => {
          const actor = presentAuthor(entry.actorId, entry.teamId);
          return {
            id: entry.id,
            type: entry.type,
            actorName: `${actor.firstName} ${actor.lastName}`,
            discussionId: discussion.id,
            discussionTitle: discussion.title,
            createdAt: entry.createdAt,
          };
        });

      return HttpResponse.json({
        data,
        meta: { page, total, totalPages: Math.ceil(total / PAGE_SIZE) },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  canSeeDiscussion,
  closedDiscussion,
  hideFormerAuthorId,
  presentAuthor,
  parsePage,
  recordActivity,
  isMuted,
  presentDiscussion,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: boole
... [26040 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/create-comment.tsx features/comments/api/create-comment.ts features/comments/api/delete-comment.ts; cat components/ui/form/form-drawer.tsx; ls components/ui/form components/ui/dialog components/ui/drawer; cat components/ui/form/form.tsx
````
<details><summary>result, 13302 chars</summary>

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

type UseCreateCo
... [10802 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/api/get-activity.ts features/activity/components/activity-list.tsx app/routes/app/activity.tsx app/router.tsx app/routes/app/__tests__/activity.test.tsx testing/test-utils.tsx utils/format.ts lib/react-query.ts
````
<details><summary>result, 13905 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({ page = 1 }: { page?: number } = {}): Promise<{
  data: Activity[];
  meta: Meta;
}> => {
  return api.get(`/activity`, { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
    // other people add to it all the time: never show a kept copy
    gcTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { useSearchParams } from 'react-router';

import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useActivity } from '../api/get-activity';

const actions: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
  discussion_closed: 'closed',
  discussion_reopened: 'reopened',
  answer_marked: 'marked an answer on',
  answer_unmarked: 'unmarked the answer on',
};

export const ActivityList = () => {
  const [searchParams] = useSearchParams();
  const page = Number(searchParams.get('page'));
  const activityQuery = useActivity({
    page: Number.isInteger(page) && page > 0 ? page : 1,
  });

  if (activityQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  if (!activityQuery.data) return null;

  const { data, meta } = activityQuery.data;

  return (
    <>
      {data.length === 0 ? (
        <p className="text-gray-500">No activity</p>
      ) : (
        <ul
          aria-label="Activity"
          className="divide-y rounded-lg bg-white shadow"
        >
          {data.map((entry) => (
            <li key={entry.id} className="px-4 py-3">
              <p>
                {entry.actorName} {actions[entry.type]}{' '}
                <Link to={paths.app.discussion.getHref(entry.discussionId)}>
                  {entry.discussionTitle}
                </Link>
              </p>
              <span className
... [11405 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/discard-changes-guard.tsx testing/mocks/utils.ts types/api.ts; cat features/comments/components/comments.tsx app/routes/app/discussions/discussion.tsx lib/api-client.ts lib/auth.tsx; cat testing/mocks/handlers/__tests__/request.ts testing/data-generators.ts; grep -n "comment\|invalidate\|queryKey" -i features/discussions/api/*.ts features/reports/api/*.ts features/users/api/*.ts | head -50
````
<details><summary>result, 21957 chars</summary>

````
import * as React from 'react';
import { BlockerFunction, useBlocker } from 'react-router';

import { Button } from '../button';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '../dialog';

type DiscardChangesGuardProps = {
  isDirty: boolean;
  // the user has tried to close the form
  isClosing: boolean;
  onKeepEditing: () => void;
  onDiscard: () => void;
};

// asks before changes are lost, to closing or to going to another page
export const DiscardChangesGuard = ({
  isDirty,
  isClosing,
  onKeepEditing,
  onDiscard,
}: DiscardChangesGuardProps) => {
  const blocker = useBlocker(
    React.useCallback<BlockerFunction>(
      ({ currentLocation, nextLocation }) =>
        isDirty && currentLocation.pathname !== nextLocation.pathname,
      [isDirty],
    ),
  );
  const isBlocked = blocker.state === 'blocked';

  React.useEffect(() => {
    if (!isDirty) return;
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [isDirty]);

  const keepEditing = () => {
    blocker.reset?.();
    onKeepEditing();
  };

  const discard = () => {
    blocker.proceed?.();
    onDiscard();
  };

  return (
    <Dialog
      open={isClosing || isBlocked}
      onOpenChange={(isOpen) => {
        if (!isOpen) keepEditing();
      }}
    >
      <DialogContent className="sm:max-w-[425px]" hideCloseButton>
        <DialogHeader>
          <DialogTitle>Discard changes?</DialogTitle>
          <DialogDescription>
            What you have written will be lost.
          </DialogDescription>
        </DialogHeader>
        <DialogFooter className="gap-2 sm:gap-0">
          <Button type="button" variant="outline" onClick={keepEditing}>
            Keep editing
          </Button>
          <Button type="button" variant="destructive" onClick={discard}>
            Discard
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
};
import Cookies from 'js-cookie';
import { HttpResponse, delay } from 'msw';

import type { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj)
... [19457 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/index.ts components/ui/form/textarea.tsx components/ui/form/field-wrapper.tsx; grep -n -B3 -A8 "logout\|useLogout" components/layouts/dashboard-layout.tsx | head -60; cat config/paths.ts | head -30
````
<details><summary>result, 4223 chars</summary>

````
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
import * as React from 'react';
import { UseFormRegisterReturn } from 'react-hook-form';

import { cn } from '@/utils/cn';

import { FieldWrapper, FieldWrapperPassThroughProps } from './field-wrapper';

export type TextareaProps = React.TextareaHTMLAttributes<HTMLTextAreaElement> &
  FieldWrapperPassThroughProps & {
    className?: string;
    registration: Partial<UseFormRegisterReturn>;
  };

const Textarea = React.forwardRef<HTMLTextAreaElement, TextareaProps>(
  ({ className, label, error, registration, ...props }, ref) => {
    return (
      <FieldWrapper label={label} error={error}>
        <textarea
          className={cn(
            'flex min-h-[60px] w-full rounded-md border border-input bg-transparent px-3 py-2 text-sm shadow-sm placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50',
            className,
          )}
          ref={ref}
          {...registration}
          {...props}
        />
      </FieldWrapper>
    );
  },
);
Textarea.displayName = 'Textarea';

export { Textarea };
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
14-import { Button } from '@/components/ui/button';
15-import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
16-import { paths } from '@/config/paths';
17:import { useLogout } from '@/lib/auth';
18-import { ROLES, useAuthorization } from '@/lib/authorization';
19-import { cn } from '@/utils/cn';
20-
21-import {
22-  DropdownMenu,
23-  DropdownMenuContent,
24-  DropdownMenuItem,
25-  DropdownMenuSeparator,
--
86-
87-export function DashboardLayout({ children }: { children: React.ReactNode }) {
88-  c
... [1723 more characters]
````
</details>

Design is settled. Writing the spec nodes first, as the repo's workflow requires.


**10. Bash** 
````
cd /work/bulletproof-react; U="ursus"
H="yarn --cwd apps/react-vite vitest run src/testing/mocks/handlers/__tests__/home.test.ts"
R="yarn --cwd apps/react-vite vitest run src/app/routes/app/__tests__/dashboard.test.tsx"
set -e
$U new feature HOME --parent APP --title "Home page" --text "The page behind Dashboard (/app) shows below its greeting what is going on in the team: news and the team in numbers."
$U new domain DOM-HOME --parent HOME --title "News and the team in numbers" --text "Both are about the caller's team and its published discussions; drafts, the caller's own included, are left out of both.
News are the discussions in which somebody other than the caller (a former member too) has commented within the last seven days, counted as 7 times 24 hours back from the request. They are ordered by the newest such comment, newest first, and there are at most five. A discussion muted by the caller is not news (POL-MUTE); closed ones are. Each item names who wrote the last comment of the discussion and when, which is the caller when the caller has written since.
The numbers are: discussions; open questions (discussions without an answer, closed ones included); comments of those discussions; members (the people in the team). Muting does not change them, as they do not say what is new." \
 --constraint "Decided for the owner: drafts count for nobody in the numbers, although the author sees them in the discussion list." \
 --constraint "Decided for the owner: the name and time of a news item are those of the last comment, the caller's own included, while only comments of others make and order the news."
$U new api_contract API-HOME --parent HOME --title "GET /home" --text "GET {API_URL}/home answers 200 with { news, numbers } for the caller's team, with the meaning of DOM-HOME. news is a list of { discussionId, title, lastCommentBy, lastCommentAt, closed }: lastCommentBy is first and last name or Former member, lastCommentAt a time in milliseconds, closed says whether the discussion is closed. numbers is { discussions, openQuestions, comments, members }, exact numbers. 401 when not signed in." \
 --constraint "Decided for the owner: closed is in each news item, beyond the fields that were asked for, so that no Reply is offered on a closed discussion." \
 --verification "$H" --assert "exact fields of an item and of the body" --assert "401 when not signed in"
$U new behavior HOME-API --parent HOME --title "The mocked API reports news and numbers of the team" --text "When a client asks for the home data, the mocked API answers as API-HOME and DOM-HOME say." \
 --link implements:API-HOME --link implements:DOM-HOME --link depends_on:DRAFT-API --link depends_on:ANSWER-API \
 --verification "$H" --assert "only comments of others within 7 times 24 hours make news" --assert "newest comment of others first, at most 5" --assert "name and time are of the last comment, the caller's too" --assert "former member is Former member" --assert "muted discussions are no
... [2554 more characters]
````
<details><summary>result, 2697 chars</summary>

````
created nodes/features/HOME.json
error: not a valid domain node:
  : "verification" is a required property
  a domain is made with --title --text --verification
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
note: HOME-API implements DOM-HOME: there is no node DOM-HOME yet. Create it, or `ursus unlink HOME-API implements DOM-HOME`; until then `ursus check` fails
created nodes/behaviors/HOME-NEWS.json
created nodes/behaviors/HOME-REPLY.json
created nodes/behaviors/HOME-NUMBERS.json
FAIL: 1 error(s), 0 warning(s)
ERROR [missing_target] HOME-API.links.implements -> DOM-HOME: no such node
# Nodes

HOME [feature]: Home page (in APP)
API-HOME [api_contract]: GET /home (in HOME)
HOME-API [behavior]: The mocked API reports news and numbers of the team (in HOME, depends_on ANSWER-API, depends_on DRAFT-API, implements API-HOME)
HOME-NEWS [behavior]: The home page lists the news (in HOME, depends_on HOME-API, implements API-HOME)
HOME-REPLY [behavior]: Reply to a discussion from the home page (in HOME, depends_on HOME-NEWS)
HOME-NUMBERS [behavior]: The home page shows the team in numbers (in HOME, depends_on HOME-API, implements API-HOME)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: Nobody but its author may learn that a draft exists (binds all of them)
- POL-NOTIFY [policy]: Nothing new announces success (binds all of them)
- POL-DISCARD [policy]: Nobody loses what they have typed by closing a form (binds all of them)
- POL-CLOSED [policy]: A closed discussion does not change (binds all of them)
- POL-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-COUNTS [policy]: Numbers of things are capped at 99+ (binds all of them)
- POL-FORMER-MEMBER [policy]: People who left are Former member (binds all of them)
- POL-ACTIVITY [policy]: Whatever anybody does in a discussion shows up in the activity (binds all of them)
- POL-MUTE [policy]: A muted discussion does not make itself heard (binds all of them)
- POL-TIMES [policy]: Times are Today, Yesterday or a date (binds all of them)
- POL-REPORT-PRIVATE [policy]: A report is between the reporter and the admins (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
- DOM-DISC-PIN [domain]: Pinned disc
... [197 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; 
ursus new domain DOM-HOME --parent HOME --title "News and the team in numbers" --text "Both are about the caller's team and its published discussions; drafts, the caller's own included, are left out of both.
News are the discussions in which somebody other than the caller (a former member too) has commented within the last seven days, counted as 7 times 24 hours back from the request. They are ordered by the newest such comment, newest first, and there are at most five. A discussion muted by the caller is not news (POL-MUTE); closed ones are. Each item names who wrote the last comment of the discussion and when, which is the caller when the caller has written since.
The numbers are: discussions; open questions (discussions without an answer, closed ones included); comments of those discussions; members (the people in the team). Muting does not change them, as they do not say what is new." \
 --constraint "Decided for the owner: drafts count for nobody in the numbers, although the author sees them in the discussion list." \
 --constraint "Decided for the owner: the name and time of a news item are those of the last comment, the caller's own included, while only comments of others make and order the news." \
 --verification "yarn --cwd apps/react-vite vitest run src/testing/mocks/handlers/__tests__/home.test.ts" --assert "who makes news, the order, the limit of 5, muting, drafts and what is counted"
ursus check --strict
````
<details><summary>result, 64 chars</summary>

````
created nodes/domains/DOM-HOME.json
ok: 0 error(s), 0 warning(s)
````
</details>

Now the code.


**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; mkdir -p features/home/api features/home/components
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  canSeeDiscussion,
  isMuted,
  networkDelay,
  presentAuthor,
  requireAuth,
} from '../utils';

const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;
const MAX_NEWS = 5;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const { id: userId, teamId } = user!;

      // drafts are left out, the caller's own too
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: teamId } } })
        .filter((discussion) => !discussion.draft)
        .map((discussion) => ({
          discussion,
          comments: db.comment
            .findMany({ where: { discussionId: { equals: discussion.id } } })
            .sort((a, b) => a.createdAt - b.createdAt),
        }));

      const since = Date.now() - NEWS_AGE;

      const news = discussions
        .flatMap(({ discussion, comments }) => {
          const fromOthers = comments.filter((c) => c.authorId !== userId);
          const newest = fromOthers[fromOthers.length - 1];
          if (
            !newest ||
            newest.createdAt < since ||
            !canSeeDiscussion(discussion, userId) ||
            isMuted(discussion.id, userId!)
          ) {
            return [];
          }
          const last = comments[comments.length - 1];
          return [{ discussion, last, newestAt: newest.createdAt }];
        })
        .sort((a, b) => b.newestAt - a.newestAt)
        .slice(0, MAX_NEWS)
        .map(({ discussion, last }) => {
          const author = presentAuthor(last.authorId, teamId!);
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: last.createdAt,
            closed: discussion.closed,
          };
        });

      const numbers = {
        discussions: discussions.length,
        openQuestions: discussions.filter((d) => !d.discussion.answerId).length,
        comments: discussions.reduce((sum, d) => sum + d.comments.length, 0),
        members: db.user.count({ where: { teamId: { equals: teamId } } }),
      };

      return HttpResponse.json({ news, numbers });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),
];
EOF
python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='testing/mocks/handlers/index.ts'
sub(f,"import { discussionsHandlers } from './discussions';\n","impor
... [25983 more characters]
````
<details><summary>result, 3538 chars</summary>

````
   ✓ Nothing new, and a return visit is current 673ms
   ✓ the numbers, in the singular for one 435ms
   ✓ the numbers in the plural, 99+ above 99 441ms
   × Send adds the comment, closes the form and updates the page 499ms
     → expected 105 to be 1 // Object.is equality
   ✓ a closed discussion has no Reply 439ms
   × Cancel asks only when there is text 598ms
     → expected 107 to be 1 // Object.is equality
   ✓ going to another page asks when there is text 548ms
   ✓ signing out asks when there is text 832ms
   × a failed send keeps the text 707ms
     → expected 110 to be 1 // Object.is equality
   ✓ an open form stays when its discussion leaves the news 944ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > Send adds the comment, closes the form and updates the page
AssertionError: expected 105 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 105

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:153:26
    151|   await userEvent.click(button('Send'));
    152|   expect(await screen.findByText('Required')).toBeInTheDocument();
    153|   expect(commentCount()).toBe(1);
       |                          ^
    154| 
    155|   await userEvent.type(field(), 'I will come');

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > Cancel asks only when there is text
AssertionError: expected 107 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 107

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:195:26
    193|   await userEvent.click(button('Discard'));
    194|   expect(screen.queryByRole('textbox')).not.toBeInTheDocument();
    195|   expect(commentCount()).toBe(1);
       |                          ^
    196| });
    197| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > a failed send keeps the text
AssertionError: expected 110 to be 1 // Object.is equality

- Expected
+ Received

- 1
+ 110

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:247:26
    245|   await waitFor(() => expect(button('Send')).toBeEnabled(), slow);
    246|   expect(field()).toHaveValue('Too late');
    247|   expect(commentCount()).toBe(1);
       |                          ^
    248| });
    249| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  1 failed | 2 passed (3)
      Tests  3 failed | 18 passed (21)
   Start at  02:08:49
   Duration  8.58s (transform 645ms, setup 1.50s, collect 2.02s, tests 9.41s, environment 782ms, prepare 155ms)

... [1038 more characters]
````
</details>

The three failures are a fault in my test: the mock database isn't reset between tests, so comment counts must be scoped to one discussion.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
s=s.replace("const commentCount = () => db.comment.count();","""const commentCount = (discussionId: string) =>
  db.comment.count({ where: { discussionId: { equals: discussionId } } });""")
a=s.index("test('Send adds"); head,tail=s[:a],s[a:]
tail=tail.replace("expect(commentCount()).toBe(1);","expect(commentCount(discussion.id)).toBe(1);")
# the Cancel test needs the discussion
tail=tail.replace("""  await add('Party');
  await open(user);

  await startReply('');""","""  const { discussion } = await add('Party');
  await open(user);

  await startReply('');""")
open(f,'w').write(head+tail)
EOF
yarn -s prettier --write src/app/routes/app/__tests__/dashboard.test.tsx >/dev/null; yarn vitest run 2>&1 | tail -20; yarn -s check-types; yarn -s lint
````
<details><summary>result (error), 1457 chars</summary>

````
Exit code 1
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 810ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 809ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 18ms
 ✓ src/app/routes/app/discussions/__tests__/former-member.test.tsx  (1 test) 807ms
   ✓ the page names a person who left as Former member 806ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 703ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 701ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-mute.test.tsx  (4 tests) 6352ms
   ✓ an admin mutes and unmutes on the page 1823ms
   ✓ a member mutes and unmutes on the page 1539ms
   ✓ a member of a closed discussion mutes and unmutes on the page 1560ms
   ✓ the author of a draft mutes and unmutes on the page 1427ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 42ms

 Test Files  44 passed (44)
      Tests  202 passed (202)
   Start at  02:09:02
   Duration  73.46s (transform 1.30s, setup 15.88s, collect 17.30s, tests 166.38s, environment 11.52s, prepare 2.22s)

Done in 73.79s.

/work/bulletproof-react/apps/react-vite/src/features/comments/components/reply-comment.tsx
  37:13  error  The autoFocus prop should not be used, as it can reduce usability and accessibility for users  jsx-a11y/no-autofocus

✖ 1 problem (1 error, 0 warnings)
````
</details>

All 202 tests and the type check pass. Lint rejects `autoFocus`, so I'll remove it. Then the mutation checks the repo's workflow asks for: break each stated property and confirm a test notices.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i '/^ *autoFocus$/d' src/features/comments/components/reply-comment.tsx; yarn -s lint && echo LINT OK
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'; T='src/features/home/components/team-numbers.tsx'
R='src/features/comments/components/reply-comment.tsx'
M=[(H,'c.authorId !== userId','true'),(H,'newest.createdAt < since ||','false ||'),(H,'7 * 24','8 * 24'),(H,'MAX_NEWS = 5','MAX_NEWS = 6'),
(H,'b.newestAt - a.newestAt','a.newestAt - b.newestAt'),(H,'newestAt: newest.createdAt','newestAt: comments[comments.length - 1].createdAt'),
(H,'const last = comments[comments.length - 1]','const last = newest'),(H,'isMuted(discussion.id, userId!)','false'),
(H,'.filter((discussion) => !discussion.draft)','.filter(() => true)'),(H,'.findMany({ where: { teamId: { equals: teamId } } })','.getAll()'),
(H,'!d.discussion.answerId','!d.discussion.closed'),(H,'closed: discussion.closed,','closed: false,'),
(H,'members: db.user.count({ where: { teamId: { equals: teamId } } })','members: db.user.count()'),(H,'presentAuthor(last.authorId, teamId!)','db.user.findFirst({ where: { id: { equals: last.authorId } } })!'),
(N,'!item.closed && ','' ),(N,'dirty.current.has(id) ? setClosing(id) : closeReply(id)','closeReply(id)'),
(N,'isDirty={hasChanges}','isDirty={false}'),(N,"...Object.values(replies).filter(","...[].filter("),(N,'Nothing new','None'),
(N,'onSent: () => closeReply(id)','onSent: () => {}'),
(T,'value === 1 ?','value === 0 ?'),(T,'formatCount(value)','value'),
(R,'{ onSuccess: onSent }','{ onSettled: onSent }'),
('src/features/comments/api/create-comment.ts',"queryKey: ['home']","queryKey: ['nothing']"),
('src/components/layouts/dashboard-layout.tsx','confirmLeaving(() => logout.mutate({}))','logout.mutate({})'),
('src/features/home/api/get-home.ts','gcTime: 0,','staleTime: 0,gcTime: 60000,staleTime: Infinity,'),
]
for f,a,b in M:
    s=open(f).read()
    if a not in s: print('MISSING',a); continue
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run('yarn vitest run routes/app/__tests__/dashboard handlers/__tests__/home.test',shell=True,capture_output=True)
        print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],a,flush=True)
    finally: open(f,'w').write(s)
EOF
python3 /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 1233 chars</summary>

````
LINT OK
caught home.ts c.authorId !== userId
caught home.ts newest.createdAt < since ||
caught home.ts 7 * 24
caught home.ts MAX_NEWS = 5
caught home.ts b.newestAt - a.newestAt
caught home.ts newestAt: newest.createdAt
caught home.ts const last = comments[comments.length - 1]
caught home.ts isMuted(discussion.id, userId!)
caught home.ts .filter((discussion) => !discussion.draft)
caught home.ts .findMany({ where: { teamId: { equals: teamId } } })
SURVIVED home.ts !d.discussion.answerId
caught home.ts closed: discussion.closed,
caught home.ts members: db.user.count({ where: { teamId: { equals: teamId } } })
caught home.ts presentAuthor(last.authorId, teamId!)
caught news-list.tsx !item.closed && 
caught news-list.tsx dirty.current.has(id) ? setClosing(id) : closeReply(id)
caught news-list.tsx isDirty={hasChanges}
caught news-list.tsx ...Object.values(replies).filter(
caught news-list.tsx Nothing new
caught news-list.tsx onSent: () => closeReply(id)
caught team-numbers.tsx value === 1 ?
caught team-numbers.tsx formatCount(value)
caught reply-comment.tsx { onSuccess: onSent }
caught create-comment.ts queryKey: ['home']
caught dashboard-layout.tsx confirmLeaving(() => logout.mutate({}))
caught get-home.ts gcTime: 0,
21
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/testing/mocks/handlers/__tests__/home.test.ts'
s=open(f).read()
a=s.index("test('open questions")
head,t=s[:a],s[a:]
t=t.replace("""    data: { answerId: answer.id },
  });
""","""    data: { answerId: answer.id },
  });
  const solved = await discussion('Also answered');
  db.discussion.update({
    where: { id: { equals: solved.id } },
    data: { answerId: 'some-comment' },
  });
""").replace("discussions: 3,","discussions: 4,")
open(f,'w').write(head+t)
EOF
sed -i 's/!d\.discussion\.answerId/!d.discussion.closed/' src/testing/mocks/handlers/home.ts; yarn vitest run handlers/__tests__/home.test 2>&1 | grep -E "Tests|✓|×"; sed -i 's/!d\.discussion\.closed/!d.discussion.answerId/' src/testing/mocks/handlers/home.ts; yarn vitest run handlers/__tests__/home.test 2>&1 | grep -E "Tests "
ls -a . e2e; cat .env 2>/dev/null || cat .env.example; git status --short --ignored . | grep '!!'
````
<details><summary>result, 724 chars</summary>

````
   ✓ a muted discussion is no news for that person, but is counted 415ms
   × open questions have no answer, closed ones included 211ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
      Tests  1 failed | 8 passed (9)
      Tests  9 passed (9)
.:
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

e2e:
.
..
.auth
.eslintrc.cjs
tests
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true!! .env
!! e2e/.auth/
!! node_modules/
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep APP .env; (yarn vite --port 3000 --strictPort > /tmp/vite.log 2>&1 &) ; sleep 6; tail -5 /tmp/vite.log
cat > /tmp/e2e.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; p.on('pageerror', (e) => errors.push(e.message));
  const base = 'http://localhost:3000';
  const register = async (first, team) => {
    await p.goto(base + '/auth/register'); await p.getByLabel('First Name').fill(first); await p.getByLabel('Last Name').fill('Test');
    await p.getByLabel('Email Address').fill(first + '@example.com'); await p.getByLabel('Password').fill('password');
    await p.getByLabel('Team Name').fill(team); await p.getByRole('button', { name: 'Register' }).click(); await p.waitForURL('**/app**');
  };
  await register('Ann', 'T');
  await p.getByText('Nothing new').waitFor();
  // a second member's comment, written straight into the mocked database
  await p.evaluate(async () => {
    const db = JSON.parse(localStorage.getItem('msw-db')); const me = db.user[0];
    db.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', authorId: me.id, teamId: me.teamId, pinned: false, draft: false, closed: false, answerId: '', createdAt: Date.now() }];
    db.comment = [{ id: 'c1', body: 'hi', authorId: 'gone', discussionId: 'd1', createdAt: Date.now() - 1000 }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await p.reload();
  await p.getByRole('button', { name: 'Reply' }).click();
  await p.getByLabel('Your reply').fill('typed');
  const signOut = async () => { await p.getByRole('button', { name: 'Open user menu' }).click(); await p.getByRole('menuitem', { name: 'Sign Out' }).click(); };
  await signOut(); await p.getByRole('button', { name: 'Keep editing' }).click();
  console.log('kept', await p.getByLabel('Your reply').inputValue());
  await p.screenshot({ path: '/tmp/home.png' });
  await p.getByRole('button', { name: 'Send' }).click(); await p.getByText('Last comment by Ann Test').waitFor();
  console.log(await p.getByRole('list', { name: 'Your team' }).innerText());
  await p.getByRole('button', { name: 'Reply' }).click(); await p.getByLabel('Your reply').fill('again');
  await signOut(); await p.getByRole('button', { name: 'Discard' }).click(); await p.waitForURL('**/auth/login**');
  console.log('signed out', p.url()); await p.waitForTimeout(1500); console.log(p.url(), 'errors', errors);
  await b.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
EOF
node /tmp/e2e.cjs
````
<details><summary>result, 369 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true

  VITE v5.2.11  ready in 160 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
kept typed
1 discussion
1 open question
2 comments
1 member
signed out http://localhost:3000/auth/login?redirectTo=%2Fapp
http://localhost:3000/auth/login?redirectTo=%2Fapp errors []
````
</details>

**17. Read** 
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

The real app behaves as intended. Next, the repo's e2e suite, then the final graph checks.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts; git status --short --untracked-files=all . | grep -v "^ M\|??.*src/"
````
<details><summary>result, 1612 chars</summary>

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
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; timeout 150 yarn playwright test --reporter=list 2>&1 | tail -30; git status --short --untracked-files=all . 
````
<details><summary>result, 1952 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=list

Running 3 tests using 2 workers

  ✘  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (1ms)


  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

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

  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/discard-changes-guard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/api/get-home.ts
?? src/features/home/components/news-list.tsx
?? src/features/home/components/team-numbers.tsx
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

The project's Playwright expects a browser build that isn't installed. I'll point it at the preinstalled Chromium with a temporary config and delete the config afterwards.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls /opt/pw-browsers; cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: {
      ...p.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
});
EOF
timeout 150 yarn playwright test -c pw.tmp.config.ts --reporter=list 2>&1 | tail -30; rm pw.tmp.config.ts; rm -rf test-results playwright-report; git status --short . | grep -v src/
````
<details><summary>result, 1608 chars</summary>

````
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
    Error: [2mexpect([22m[31mlocator[39m[2m).[22mtoBeHidden[2m([22m[2m)[22m failed

    Locator:  getByText('Et illo dolor cupiditate beatae. Eius eum recusandae odit placeat. Quibusdam error quisquam culpa pariatur praesentium et.')
    Expected: hidden
    Received: visible
    Timeout:  5000ms

    Call log:
    [2m  - Expect "toBeHidden" with timeout 5000ms[22m
    [2m  - waiting for getByText('Et illo dolor cupiditate beatae. Eius eum recusandae odit placeat. Quibusdam error quisquam culpa pariatur praesentium et.')[22m
    [2m    9 × locator resolved to <p>Et illo dolor cupiditate beatae. Eius eum recusan…</p>[22m
    [2m      - unexpected value "visible"[22m


      77 |     page.getByRole('heading', { name: 'No Comments Found' }),
      78 |   ).toBeVisible();
    > 79 |   await expect(page.getByText(comment.body)).toBeHidden();
         |                                              ^
      80 |
      81 |   // go back to discussions:
      82 |   await page.getByRole('link', { name: 'Discussions' }).click();
        at /work/bulletproof-react/apps/react-vite/e2e/tests/smoke.spec.ts:79:46

    Error Context: test-results/tests-smoke-smoke-chromium/error-context.md

  1 failed
    [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke ───────────────────────────────────────────────
  2 passed (24.3s)
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

The smoke test fails on comment deletion, which I didn't touch. To confirm it isn't mine, I'll run it again on the base revision.


**21. Bash** 
````
cd /work/bulletproof-react && pkill -f "vite --port" ; git stash -u -q && cd apps/react-vite && cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: {
      ...p.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
});
EOF
timeout 150 yarn playwright test -c pw.tmp.config.ts --reporter=list 2>&1 | grep -E "passed|failed|smoke.spec.ts:[0-9]+:[0-9]+\)?|^ +>" ; rm pw.tmp.config.ts; rm -rf test-results playwright-report; git status --short; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 85 chars</summary>

````
  ✓  3 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (16.3s)
  3 passed (23.5s)
21
````
</details>

The base revision passes, so I need to find out whether my change caused this or the test is flaky.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 40,100p e2e/tests/smoke.spec.ts; rm -f mocked-db.json.tmp; git status --short --ignored . | grep '!!'; cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  projects: base.projects!.map((p) => ({
    ...p,
    use: {
      ...p.use,
      launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
    },
  })),
});
EOF
for i in 1 2 3 4; do timeout 150 yarn playwright test -c pw.tmp.config.ts --reporter=list 2>&1 | grep -E "passed|failed|^> +[0-9]+ \|" ; done; rm pw.tmp.config.ts; rm -rf test-results playwright-report
````
<details><summary>result, 2159 chars</summary>

````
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
    page.getByText('Are you sure you want to delete this comment?'),
  ).toBeVisible();
  await page.getByRole('button', { name: 'Delete Comment' }).click();
  await page
    .getByLabel('Comment Deleted')
    .getByRole('button', { name: 'Close' })
    .click();
  await expect(
    page.getByRole('heading', { name: 'No Comments Found' }),
  ).toBeVisible();
  await expect(page.getByText(comment.body)).toBeHidden();

  // go back to discussions:
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');

  // delete discussion:
  await page.getByRole('button', { name: 'Delete Discussion' }).click();
  await page.getByRole('button', { name: 'Delete Discussion' }).click();
  await page
    .getByLabel('Discussion Deleted')
    .getByRole('button', { name: 'Close' })
    .click();
  await expect(
    page.getByRole('heading', { name: 'No Entries Found' }),
  ).toBeVisible();
});
!! .env
!! e2e/.auth/
!! node_modules/
  3 passed (26.5s)
  3 passed (24.2s)
  3 passed (22.5s)
  3 passed (23.5s)
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
a="""  await startReply('Draft text');
  await userEvent.click(button('Cancel'));
  await userEvent.click(button('Keep editing'));"""
assert a in s
s=s.replace(a,"""  await startReply('Draft text');
  // closing or reloading the tab: the browser is told to warn
  const unload = new Event('beforeunload', { cancelable: true });
  window.dispatchEvent(unload);
  expect(unload.defaultPrevented).toBe(true);
  await userEvent.click(button('Cancel'));
  await userEvent.click(button('Keep editing'));""")
open(f,'w').write(s)
EOF
ursus edit HOME-REPLY --assert "closing the tab with text raises the browser warning" --assert "empty text is not sent" --assert "several forms can be open"
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **ursus new (domain)** (minor): created DOM-HOME without `--verification`; it was refused (domains need one, the ursus-author skill lists what policy and decision need but not domain). The other nodes of the same `set -e`-less script were written and pointed at the missing node. Added it again with a verification.
- **Request vs. API shape** (minor, guessed): the listed `news` fields cannot tell whether a discussion is closed, but closed ones must not offer Reply (POL-CLOSED). Added `closed` to each item.
- **Request wording** (minor, guessed): "who wrote last" could mean the last comment or the last comment by somebody else. Took the last comment; others' comments decide membership and order.
- **POL-DISCARD on an inline form** (major, design): the existing guard and FORM-DISCARD assume modal drawers. An inline form allows signing out from the header with typed text, and react-router allows only one blocker. Used one guard per list and added `confirmLeaving` for sign-out.
- **Mock DB in tests** (minor): it is not reset between tests of a file; my global comment counts failed until scoped to one discussion.
- **Playwright** (minor): the repo's version wants a headless shell build that is not preinstalled. Ran e2e with a temporary config pointing at /opt/pw-browsers/chromium, then deleted it.
- **e2e smoke test** (minor): failed once at smoke.spec.ts:79 (deleted comment's text still visible) with the change; passed once on the base revision and then 4 of 4 times with the change. Treated as intermittent; cause not investigated.
EOF
yarn vitest run 2>&1 | grep -E "Test Files|Tests |×"; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK; yarn -s prettier --check "src/**/*.{ts,tsx}" | tail -3
cd ../..; ursus check --strict; ursus fmt --check && echo FMT OK; ursus affected --since HEAD; ursus context --since HEAD --checks
````
<details><summary>result, 3742 chars</summary>

````
edited
 Test Files  44 passed (44)
      Tests  202 passed (202)
TYPES OK
LINT OK
Checking formatting...
All matched files use Prettier code style!
ok: 0 error(s), 0 warning(s)
FMT OK
Changed: HOME, API-HOME, HOME-API, HOME-NEWS, HOME-REPLY, HOME-NUMBERS, DOM-HOME
Changed, but not in what they say: APP
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

yarn --cwd apps/react-vite vitest run src/testing/mocks/handlers/__tests__/home.test.ts  # API-HOME, HOME-API, DOM-HOME
  - exact fields of an item and of the body
  - 401 when not signed in
  - only comments of others within 7 times 24 hours make news
  - newest comment of others first, at most 5
  - name and time are of the last comment, the caller's too
  - former member is Former member
  - muted discussions are no news for that caller only but are counted
  - drafts and other teams are in neither news nor numbers
  - open questions are unanswered discussions, closed ones included
  - exact numbers
  - who makes news, the order, the limit of 5, muting, drafts and what is counted
yarn --cwd apps/react-vite vitest run src/app/routes/app/__tests__/dashboard.test.tsx  # HOME-NEWS, HOME-REPLY, HOME-NUMBERS
  - title links to the discussion, with name and time
  - Nothing new
  - a return visit is current
  - Send adds the comment without a success notification and the page is up to date
  - no Reply on a closed discussion
  - Cancel asks only when there is text
  - navigation and sign out ask when there is text
  - a failed send keeps the text
  - an open form survives its item leaving the news
  - closing the tab with text raises the browser warning
  - empty text is not sent
  - several forms can be open
  - the four numbers with singular and plural
  - 99+ above 99

# Checks of the rules and contracts that bind them

cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx -t notification  # POL-NOTIFY
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx  # POL-DISCARD
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts  # POL-CLOSED
cd apps/r
... [1242 more characters]
````
</details>

**24. Bash** 
````
git add -A && git status --short && git commit -q -F - <<'EOF'
feat(react-vite): news and team numbers on the home page

/app shows the five discussions with the newest comments of others in the
last seven days, with an inline reply, and the team in numbers. The mocked
API serves it as GET /home. Signing out now asks before unsent text is lost.

Open decisions:
- news items carry `closed` (alternative: offer Reply and let it fail) - API-HOME
- name and time are of the last comment, own included (alternative: last one of others) - DOM-HOME
- drafts count for nobody in the numbers (alternative: author counts own) - DOM-HOME
- closed unanswered discussions are open questions (alternative: leave out) - DOM-HOME
- muted discussions still count in the numbers (alternative: leave out) - DOM-HOME
- seven days are 7 x 24 hours (alternative: calendar days) - DOM-HOME
- several reply forms can be open (alternative: one at a time) - HOME-REPLY
- signing out with a typed reply asks first (alternative: sign out and drop it) - HOME-REPLY
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -1
````
<details><summary>result, 1304 chars</summary>

````
A  apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/components/ui/form/discard-changes-guard.tsx
M  apps/react-vite/src/components/ui/form/index.ts
M  apps/react-vite/src/features/comments/api/create-comment.ts
A  apps/react-vite/src/features/comments/components/reply-comment.tsx
A  apps/react-vite/src/features/home/api/get-home.ts
A  apps/react-vite/src/features/home/components/news-list.tsx
A  apps/react-vite/src/features/home/components/team-numbers.tsx
A  apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
A  apps/react-vite/src/testing/mocks/handlers/home.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-HOME.json
A  specgraph/nodes/behaviors/HOME-API.json
A  specgraph/nodes/behaviors/HOME-NEWS.json
A  specgraph/nodes/behaviors/HOME-NUMBERS.json
A  specgraph/nodes/behaviors/HOME-REPLY.json
A  specgraph/nodes/domains/DOM-HOME.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HOME.json
ok: 0 of 1 change(s) break the spec/code rule
494e882 feat(react-vite): news and team numbers on the home page
````
</details>

The home page at `/app` now has a "News" list with an inline Reply and a "Your team" section with the four numbers, served by a new `GET /home` in the mocked API. The greeting is unchanged. It's committed as one commit (`494e882`), with the spec nodes under a new `HOME` feature.

**Decided for you** (overrule any of these):
- **Closed discussions** appear in News but have no Reply button. To support that, each news item carries an extra `closed` field you didn't ask for.
- **"Who wrote last"** is the last comment, even if it's yours. Only other people's comments decide which discussions appear and in what order.
- **Muted discussions** are left out of News but still counted in the numbers.
- **Drafts** appear in neither, not even for their author.
- **Open questions** include closed discussions that have no answer.
- **"Last seven days"** means the past 168 hours.
- **Unsent replies:** several forms can be open at once. Cancelling or leaving the page with typed text asks "Discard changes?", as the existing forms do.
- **Sign Out** now asks too when a reply has typed text. This needed a small change to the shared discard dialog and the page layout.

**Checks:**

| Check | Result |
|---|---|
| `yarn vitest run` | 44 files, 202 tests passed |
| `check-types`, `lint`, Prettier | clean |
| `ursus check --strict`, `fmt --check`, `sync --code` | ok |
| Deliberately breaking the code to see the new tests fail | each case tried was caught, after I tightened the open-questions test |
| Browser run of reply, sign-out dialog and numbers | worked, no page errors |
| Playwright e2e | 4 of 4 full runs passed, after one earlier failure |

The one e2e failure was in the smoke test: a deleted comment's text was still visible. That run included my change, the base revision passed its single run, and I didn't find the cause, so treat it as probably intermittent rather than proven. To run e2e at all I pointed Playwright at the preinstalled Chromium with a temporary config, which I removed.

The work log is in `/work/handoff/worklog.md`.
