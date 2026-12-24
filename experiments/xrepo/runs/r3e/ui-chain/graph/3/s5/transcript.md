# 3 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls -a . specgraph .claude/skills /work/handoff apps/react-vite; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15517 chars</summary>

````
3beeeda Mark answers to discussions and report comments to the admins
8bbc574 Add the team's activity page, muting of discussions and plain times
2d221de Close discussions, ask before publishing, count comments, name former members
7b0e6a6 Add draft discussions and ask before discarding form input
a96f306 Initial commit
.:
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
.
..
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

apps/react-vite:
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

specgraph:
.
..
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the
... [13017 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; ls /opt/ursus/docs
````
<details><summary>result, 16238 chars</summary>

````
# Nodes

APP [feature]: Team collaboration app
  ACT [feature]: Activity
    ACT-API-LIST [behavior]: The API serves the team's activity
    ACT-API-MUTE [behavior]: The API keeps who muted what
    ACT-MUTE-UI [behavior]: Mute and Unmute on the discussion's page
    ACT-PAGE [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    API-DISC-MUTE [api_contract]: Mute and unmute endpoints
    DOM-ACT [domain]: Activity entry
    DOM-DISC-MUTE [domain]: Muted discussion
  ANSWER [feature]: Answered questions
    ANSWER-API [behavior]: The API keeps which comment answers a discussion
    ANSWER-UI [behavior]: Mark and unmark the answer, Answered in the list
    API-ANSWER [api_contract]: PUT and DELETE /comments/:id/answer
    DOM-ANSWER [domain]: Answer
  CLOSE [feature]: Closed discussions
    API-DISC-CLOSE [api_contract]: Close and reopen endpoints
    DISC-CLOSE-API [behavior]: The API closes, reopens and keeps closed discussions as they are
    DISC-CLOSE-UI [behavior]: Close and reopen on the page, Closed in the list
    DOM-DISC-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: Each row shows the number of comments
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit, delete and publish
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
    DRAFT [feature]: Draft discussions
      API-DISC-DRAFT [api_contract]: Draft and publish endpoints
      DISC-DRAFT-API [behavior]: The API saves and publishes drafts and refuses pin an
... [13738 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-ACT DOM-ANSWER DOM-DISC-MUTE DOM-DISC-CLOSED DOM-DISC-DRAFT FORM-DISCARD DISC-COMMENT-COUNT PEOPLE-REMOVED ACT-API-LIST ACT-PAGE --rule-titles
````
<details><summary>result, 12726 chars</summary>

````
# DOM-ACT [domain]: Activity entry

An entry says that a person did something in a discussion at a moment. Its type is one of discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned, discussion_unpinned, answer_marked and answer_unmarked. The person is who did it (for a deleted comment who deleted it, not who wrote it). A discussion enters the activity as discussion_created when the team learns of it: when it is created published, or when its draft is published. Deleting a discussion removes its entries. The actor's name and the discussion's title are the current ones. Nothing that happened before activity was recorded has an entry.
- Decided for the owner: pinning and unpinning are things done in a discussion and have entries, with two types beyond the owner's first list.
- Decided for the owner: publishing a draft is discussion_created; nothing done to a draft is ever recorded, not even for its author.
- Decided for the owner: an edit that leaves title and body as they were records nothing.
- Decided for the owner: marking an answer, also in place of another one, is one answer_marked; unmarking is answer_unmarked. Deleting the answer is comment_deleted only.

Rules: the shared ones
In: ACT

# DOM-ANSWER [domain]: Answer

A comment is the answer of its discussion or not (isAnswer: boolean, false when created; no create request sets it). A discussion has at most one answer: marking another comment replaces it. A discussion is answered (answered: boolean) while it has one; deleting the answer leaves it unanswered. The person who started the discussion, while in the team, and the ADMINs of its team mark and unmark; nobody else does.

Rules: the shared ones
In: ANSWER

# DOM-DISC-MUTE [domain]: Muted discussion

Each person mutes and unmutes discussions for themselves; a discussion is not muted until they do. It changes nothing for anybody else and nothing about the discussion itself. Everyone who can see a discussion can mute it, a draft's author the draft too. Muting hides past and later entries from that person; unmuting shows them all again.

Rules: the shared ones
In: ACT

# DOM-DISC-CLOSED [domain]: Closed discussion

A discussion is closed or not (closed: boolean, false when created; no create or edit request sets it). Only an ADMIN of the discussion's team closes and reopens it. Decided for the owner: a draft cannot be closed, so a closed discussion is never published or unpublis
... [10226 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; ls -R src | grep -v node_modules; cat src/app/routes/app/dashboard.tsx src/app/router.tsx src/testing/mocks/handlers/{index,comments,activity}.ts src/testing/mocks/db.ts
````
<details><summary>result, 26536 chars</summary>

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
... [24036 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/*comment*.ts features/comments/api/set-answer.ts features/comments/components/{create-comment,comments-list}.tsx features/discussions/api/{delete-discussion,create-discussion,publish-discussion,mute-discussion,close-discussion,get-discussions}.ts
````
<details><summary>result, 17350 chars</summary>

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
      // the discussion lists show the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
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
      // the discussion lists show the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      // nor is a report of the deleted comment shown until reloaded
      queryClient.removeQueries({ queryKey: ['reports'] });
      onSuccess?.(...a
... [14850 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/api/get-activity.ts features/activity/components/activity-list.tsx app/routes/app/activity.tsx testing/mocks/{visibility,people,muted,comments,paging,closed,utils}.ts testing/test-utils.tsx testing/data-generators.ts utils/format.ts lib/react-query.ts lib/api-client.ts
````
<details><summary>result, 17871 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({
  page,
}: {
  page: number;
}): Promise<{ data: Activity[]; meta: Meta }> => {
  return api.get('/activity', { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useActivity } from '../api/get-activity';

const deeds: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
  discussion_closed: 'closed',
  discussion_reopened: 'reopened',
  discussion_pinned: 'pinned',
  discussion_unpinned: 'unpinned',
  answer_marked: 'marked an answer in',
  answer_unmarked: 'unmarked the answer in',
};

export const ActivityList = ({ page }: { page: number }) => {
  const activityQuery = useActivity({ page });

  if (activityQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  if (!activityQuery.data) return null;

  const { data: entries, meta } = activityQuery.data;

  if (!entries.length) {
    return <p className="text-gray-500">No activity yet</p>;
  }

  return (
    <>
      <ul aria-label="Activity" className="divide-y bg-white shadow">
        {entries.map((entry) => (
          <li key={entry.id} className="flex justify-between gap-4 px-4 py-3">
            <span>
              {entry.actorName} {deeds[entry.type]}{' '}
              <Link to={paths.app.discussion.getHref(entry.discussionId)}>
                {entry.discussionTitle}
              </Link>
            </span>
            <span className="shrink-0 text-sm text-gray-500">
              {formatDate(entry.createdAt)}
            </span>
          </li>
        ))}
      </ul>
      {meta.totalPages > 1 && (
        <TablePagination
          totalPages=
... [15371 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,leave-guard,textarea,unsaved-changes}.ts* components/ui/form/index.ts app/routes/app/__tests__/activity.test.tsx; cat features/users/api/delete-user.ts features/users/api/update-profile.ts components/layouts/content-layout.tsx
````
<details><summary>result, 17964 chars</summary>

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
import { useTrackForm } from './unsaved-changes';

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

  re
... [15464 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,users}.ts; cat lib/auth.tsx lib/authorization.tsx; grep -n "Activity\|type ListedDiscussion" -A8 types/api.ts; cat app/routes/app/discussions/__tests__/discussions-fresh.test.tsx | head -60; cat ../e2e/tests/smoke.spec.ts; ursus show ACT DISC-DRAFT-SESSION API-REPORT POL-DISC-CODE --checks | head -60; python3 -c "import json;d=json.load(open('../../../specgraph/graph.json'));print(json.dumps(d,indent=1)[:2500])"
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (34.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/9d9f0906-59ff-4ce2-8848-74f6275d610b/tool-results/btsba2mib.txt

Preview (first 2KB):
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { forgetDiscussion, recordActivity } from '../activity';
import { isAnswered } from '../answers';
import { closedRefusal } from '../closed';
import { db, persistDb } from '../db';
import { isMuted, setMuted } from '../muted';
import { parsePage } from '../paging';
import { presentAuthor, presentRecord } from '../people';
import { requireAuth, requireAdmin, networkDelay } from '../utils';
import { isHiddenDraft, isVisibleTo } from '../visibility';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: unknown;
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

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

// the answer that carries a stored discussion (none if nothing was found),
// as the asking user sees it
const answer = <T extends { id: string; authorId: string; teamId: string }>(
  discussion: T | null,
  userId: string | undefined,
) =>
  HttpResponse.json(
    discussion
      ? {
          ...presentRecord(discussion, discussion.teamId),
          muted: isMuted(userId, discussion.id),
...
</persisted-output>
````
</details>

I've read the spec graph and the main app code, and I'm now checking the remaining handlers, auth and tests before I write the new spec nodes.


**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/discussions.ts | sed -n 75,460p
````
<details><summary>result, 10440 chars</summary>

````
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
    if (!discussion || !isVisibleTo(discussion, user.id)) {
      return notFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'A draft cannot be pinned' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return answer(discussion, user.id);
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
      return HttpResponse.json(
        { message: `You can pin at most ${MAX_PINNED} discussions` },
        { status: 400 },
      );
    }
    const result = db.discussion.update({ where, data: { pinned } });
    await recordActivity(
      pinned ? 'discussion_pinned' : 'discussion_unpinned',
      user.id,
      result,
    );
    await persistDb('discussion');
    return answer(result, user.id);
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

const publish = async (
  cookies: Record<string, string>,
  discussionId: string,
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
    if (!discussion || !isVisibleTo(discussion, user.id)) {
      return notFound();
    }
    if (!discussion.draft) {
      return answer(discussion, user.id);
    }
    const result = db.discussion.update({
      where,
      data: { draft: false, createdAt: Date.now() },
    });
    await recordActivity('discu
... [7940 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/users.ts testing/mocks/handlers/teams.ts; cat lib/auth.tsx; cat ../e2e/tests/smoke.spec.ts
````
<details><summary>result, 10194 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import { formerMember } from '../people';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

type ProfileBody = {
  email: string;
  firstName: string;
  lastName: string;
  bio: string;
};

export const usersHandlers = [
  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const result = db.user
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        .map(sanitizeUser);

      return HttpResponse.json({ data: result });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as ProfileBody;
      const result = db.user.update({
        where: {
          id: {
            equals: user?.id,
          },
        },
        data,
      });
      await persistDb('user');
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const userId = params.userId as string;
      requireAdmin(user);
      const result = db.user.delete({
        where: {
          id: {
            equals: userId,
          },
          teamId: {
            equals: user?.teamId,
          },
        },
      });
      await persistDb('user');
      // they are not in the team any more: nothing else about them is said
      return HttpResponse.json(result && formerMember());
    } catch (error: any) {
      return HttpResponse.json(
... [7694 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; python3 -c "import json;d=json.load(open('specgraph/graph.json'));print(json.dumps(d,indent=1)[:2000])"; ls specgraph/nodes | head; ursus show ACT-PAGE DISC-DRAFT-SESSION --checks
````
<details><summary>result, 3696 chars</summary>

````
{
 "specgraphVersion": "1.0.0",
 "root": "APP",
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
   "path": "nodes/features/APP.js
api_contracts
behaviors
decisions
domains
features
policies
# ACT-PAGE [behavior]: The Activity page

'Activity' is in the navigation for everyone and leads to /app/activity, which lists the entries of API-ACT, 20 per page, the page in the address as ?page=N. Each entry reads '<actor> <did what> <title>' with the time, the title linking to the discussion: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer in, unmarked the answer in. Opening
... [1196 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react; ursus show POL-FORM-DISCARD POL-NO-SUCCESS-MSG POL-CLOSED-FROZEN POL-MUTED-QUIET APP --checks; ursus show POL-DRAFT-PRIVATE POL-FORMER-MEMBER POL-TIMES POL-COUNTS --checks | grep -v '^$' | head -70; ursus new --help
````
<details><summary>result, 10005 chars</summary>

````
# POL-FORM-DISCARD [policy, hard]: Closing a changed form asks first

Every form that can be closed, those added later too, asks before it throws away input: whoever closes a form in which they have written or changed something is asked in a dialog 'Discard changes?' with the buttons 'Discard' and 'Keep editing'. A form without changes closes at once, and so does one that was sent. Closable forms are built on the shared FormDrawer with the shared Form, which do this.
--- checks:
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  - a changed form asks before it closes
--- links out:
constrains	APP	Team collaboration app
--- linked from:

# POL-NO-SUCCESS-MSG [policy, hard]: No new success messages

Whatever is added from now on shows no message that something has worked; the person can see it anyway. Messages about errors are fine. The only success messages are those of these actions: Submit in the Create Discussion form (never Save as draft), editing, deleting, pinning and unpinning a discussion, creating and deleting a comment, deleting a user, and updating the profile.
--- checks:
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
  - saving a draft and publishing show no message
--- links out:
constrains	APP	Team collaboration app
--- linked from:

# POL-CLOSED-FROZEN [policy, hard]: Nothing in a closed discussion changes

A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes, for nobody, admins included: no new comments, none deleted, no edits, and nothing that is added later either. The API refuses any such request with 409 and the message 'Discussion is closed', and the app does not offer it in the first place. Still possible: deleting the whole discussion, pinning and unpinning it, reopening it, each person muting and unmuting it for themselves, and reporting a comment in it and being done with such a report, which change nothing in it. Removing a person from the team deletes nothing they wrote; only their name then reads as POL-FORMER-MEMBER says.
--- checks:
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
  - delete and pin of a closed discussion still work
  - a closed discussion's page offers no Update Discussion, Create Comment or Delete Comment
  - creating a comment, deleting a com
... [7505 more characters]
````
</details>

**13. MarkChapter** 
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

**14. Bash** 
````
set -e
H='cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts'
U='cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx'
R='cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard-reply.test.tsx'
ursus new feature HOME --title "Home page" --parent APP --text "The page behind 'Dashboard' (/app) shows people what is going on in their team: what others have said lately, with a way to answer at once, and the team in numbers."

ursus new domain DOM-HOME --title "News and numbers of a team" --parent HOME --text "Both are what one member sees of their team.
News: the discussions in which somebody other than this person commented within the last seven days (7 times 24 hours before now, the limit included). Each is dated and named by the latest comment of somebody else; comments of the person themselves neither add a discussion, move it, nor remove it. The five latest by that date, newest first (of equal times the later recorded first). A comment by somebody who has left counts. Muted discussions are left out before the five are taken.
Numbers: of the team's published discussions, muted ones included: how many there are, how many are open questions (without an answer, closed ones included), how many comments they have, and how many members the team has. Drafts, the person's own too, are not counted, so that all members see the same numbers.
- Decided for the owner: a discussion stays in the news after the person has replied; 'who wrote last' is the latest comment of somebody else, not the person's own.
- Decided for the owner: a person's own draft is not yet one of the team's discussions." \
  --verification "$H" --assert "only comments of others within seven days make news; own comments change nothing" --assert "the five latest, newest first, ties by later recorded" --assert "muted discussions are left out of the news before the five are taken, and still counted" --assert "numbers count the team's published discussions, unanswered ones, their comments and the members, nothing of drafts or other teams"

ursus new api_contract API-HOME --title "GET /home" --parent HOME --text "GET {API_URL}/home answers 200 with { news: [{ discussionId, title, lastCommentBy, lastCommentAt, closed }], numbers: { discussions, openQuestions, comments, members } }, as DOM-HOME says for the caller and their team. lastCommentBy is first and last name, lastCommentAt the comment's timestamp, closed whether the discussion is closed, and the numbers are exact. 401 when not signed in.
- Decided for the owner: closed is in each news entry beyond the fields asked for, so that no reply is offered where none is possible." \
  --link depends_on:DOM-HOME --verification "$H" --assert "the body has exactly these fields" --assert "a removed person is Former member" --assert "401 when not signed in" --assert "numbers above 99 are exact"

ursus new behavior HOME-API --title "The API serves the home page" --
... [3214 more characters]
````
<details><summary>result, 755 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-NEWS-UI.json
created nodes/behaviors/HOME-NUMBERS-UI.json
created nodes/behaviors/HOME-REPLY.json
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: APP, POL-FORM-DISCARD, FORM-DISCARD, HOME, DOM-HOME, API-HOME, HOME-API, HOME-NEWS-UI, HOME-NUMBERS-UI, HOME-REPLY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-FORM-DISCARD	Closing a changed form asks first	binds 52 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**15. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > src/components/ui/form/form-panel.tsx <<'EOF'
import * as React from 'react';
import { create } from 'zustand';

import { useDisclosure } from '@/hooks/use-disclosure';

import { Button } from '../button';

import { DiscardDialog } from './discard-dialog';
import { LeaveGuard } from './leave-guard';
import { TrackedForm, TrackFormContext } from './unsaved-changes';

// the panels that hold changes: several can be open, but the router takes only
// one blocker, so only the first of them guards against leaving the page
const useChangedPanels = create<{ ids: string[] }>(() => ({ ids: [] }));

const useGuardsThePage = (isChanged: boolean) => {
  const id = React.useId();

  React.useEffect(() => {
    if (!isChanged) return;
    useChangedPanels.setState(({ ids }) => ({ ids: [...ids, id] }));
    return () =>
      useChangedPanels.setState(({ ids }) => ({
        ids: ids.filter((other) => other !== id),
      }));
  }, [id, isChanged]);

  return useChangedPanels(({ ids }) => ids[0] === id);
};

type FormPanelProps = {
  isDone: boolean;
  submitButton: React.ReactElement;
  onClose: () => void;
  children: React.ReactNode;
};

// a form that opens in place; like FormDrawer it asks before input is lost
export const FormPanel = ({
  isDone,
  submitButton,
  onClose,
  children,
}: FormPanelProps) => {
  const { close: closeQuestion, open: ask, isOpen: isAsking } = useDisclosure();
  const [form, setForm] = React.useState<TrackedForm | null>(null);
  const formRef = React.useRef(form);
  formRef.current = form;
  const closeRef = React.useRef(onClose);
  closeRef.current = onClose;
  const isChanged = !!form?.isDirty;
  const guardsThePage = useGuardsThePage(isChanged);

  const discard = React.useCallback(() => {
    closeQuestion();
    closeRef.current();
  }, [closeQuestion]);

  React.useEffect(() => {
    // input that differs from what was sent stays, whatever has succeeded
    if (isDone && !formRef.current?.hasUnsentInput()) {
      discard();
    }
  }, [isDone, discard]);

  return (
    <div className="space-y-3">
      <TrackFormContext.Provider value={setForm}>
        {children}
      </TrackFormContext.Provider>
      <div className="flex justify-end gap-2">
        <Button
          variant="outline"
          size="sm"
          onClick={() => (isChanged ? ask() : discard())}
        >
          Cancel
        </Button>
        {submitButton}
      </div>
      <DiscardDialog
        open={isAsking}
        onDiscard={discard}
        onKeepEditing={closeQuestion}
      />
      {guardsThePage && <LeaveGuard onDiscard={discard} />}
    </div>
  );
};
EOF
echo "export * from './form-panel';" >> src/components/ui/form/index.ts

cat > src/features/comments/components/reply-form.tsx <<'EOF'
import { Button } from '@/components/ui/button';
import { Form, FormPanel, Textarea } from '@/components/ui/form';

import {
  useCreateComment,
  createCommentInputSchema,
} from '../api/create-comme
... [26825 more characters]
````
<details><summary>result, 3085 chars</summary>

````
import { db } from './db';

export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/index.css
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? src/app/routes/app/__tests__/dashboard-reply.test.tsx
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/form-panel.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-NEWS-UI.json
?? ../../specgraph/nodes/behaviors/HOME-NUMBERS-UI.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
    224|   },
    225| );

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/5]⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > says Nothing new and the numbers in the singular
AssertionError: expected [ '1 discussion', …(3) ] to deeply equal [ '1 discussion', …(3) ]

- Expected
+ Received

  Array [
    "1 discussion",
    "1 open question",
-   "1 comment",
+   "0 comments",
    "1 member",
  ]

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:75:27
     73|     screen.getByRole('heading', { name: 'Your team' }),
     74|   ).toBeInTheDocument();
     75|   expect(await numbers()).toEqual([
       |                           ^
     76|     '1 discussion',
     77|     '1 open question',

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/5]⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > the numbers are plural otherwise and stop at 99+
AssertionError: expected [ '1 discussion', …(3) ] to deeply equal [ '1 discussion', …(3) ]

- Expected
+ Received

  Array [
    "1 discussion",
-   "0 open questions",
+   "1 open question",
    "99+ comments",
    "2 members",
  ]

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:100:27
     98|   await open(user);
     99| 
    100|   expect(await numbers()).toEqual([
       |                           ^
    101
... [585 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout src/index.css
python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(p).read()
s=s.replace("const { user, other } = await setup();","const { user, other, topic } = await setup();")
s=s.replace("discussionId: db.discussion.getAll()[0].id,","discussionId: topic.id,")
s=s.replace("""  db.comment.update({
    where: { id: { equals: db.comment.getAll()[100].id } },
    data: { isAnswer: true },
  });
""","""  db.comment.create({
    authorId: user.id,
    discussionId: many.id,
    isAnswer: true,
  });
""")
open(p,'w').write(s)
p='src/app/routes/app/__tests__/dashboard-reply.test.tsx'
s=open(p).read()
s=s.replace("""const { router } = await setup();
  db.discussion.update({
    where: { title: { equals: 'Party' } },""","""const { router, topics } = await setup();
  db.discussion.update({
    where: { id: { equals: topics[0].id } },""")
s=s.replace("""const { user } = await setup();
    const field""","""const { user, topics } = await setup();
    const field""")
s=s.replace("""    db.discussion.update({
      where: { title: { equals: 'Party' } },""","""    db.discussion.update({
      where: { id: { equals: topics[0].id } },""")
s=s.replace("""    const { user } = await setup();
    await reply('Party', 'Still here');
    db.mute.create({
      userId: user.id,
      discussionId: db.discussion.findFirst({
        where: { title: { equals: 'Party' } },
      })!.id,
    });""","""    const { user, topics } = await setup();
    await reply('Party', 'Still here');
    db.mute.create({ userId: user.id, discussionId: topics[0].id });""")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard*.tsx; yarn vitest run dashboard 2>&1 | tail -80
````
<details><summary>result, 5224 chars</summary>

````
Updated 1 path from the index
src/app/routes/app/__tests__/dashboard-reply.test.tsx 161ms (unchanged)
src/app/routes/app/__tests__/dashboard.test.tsx 19ms (unchanged)
stderr | src/app/routes/app/__tests__/dashboard-reply.test.tsx > two changed forms: one dialog, and the other still guards after one closes
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:87:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:25:24)
    at wrapper

stderr | src/app/routes/app/__tests__/dashboard-reply.test.tsx > two changed forms: one dialog, and the other still guards after one closes
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:87:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modu
... [2724 more characters]
````
</details>

Everything for the new page passes. Next I'll break each stated property on purpose to check that a test catches it.


**18. MarkChapter** 
````
{
 "title": "Verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'
T='src/features/home/components/team-numbers.tsx'; P='src/components/ui/form/form-panel.tsx'
R='src/features/comments/components/reply-form.tsx'; C='src/features/comments/api/create-comment.ts'
G='src/features/home/api/get-home.ts'
M=[('own comments',H,"comment.authorId !== user?.id && ","",'home.test'),
('7 days',H,"7 * 24 *","8 * 24 *",'home.test'),
('five',H,"NEWS_SIZE = 5","NEWS_SIZE = 6",'home.test'),
('order',H,".sort((a, b) => b.createdAt - a.createdAt)","",'home.test'),
('ties',H,"        .reverse()\n","",'home.test'),
('muted',H,".filter(({ discussionId }) => !isMuted(user?.id, discussionId))","",'home.test'),
('drafts',H,".filter((discussion) => !discussion.draft)",".filter(() => true)",'home.test'),
('team disc',H,"findMany({ where: { teamId: { equals: user?.teamId } } })","getAll()",'home.test'),
('team comments',H,".filter((comment) => byId.has(comment.discussionId))",".filter(() => true)",'home.test'),
('team members',H,"where: { teamId: { equals: user?.teamId } },\n          }),","}),",'home.test'),
('open q',H,"discussions.filter(({ id }) => !isAnswered(id)).length","discussions.length",'home.test'),
('former',H,"presentAuthor(authorId, user?.teamId)","{ firstName: 'Ann', lastName: 'Lee' }",'home.test'),
('401',H,"status: 401","status: 400",'home.test'),
('nothing new',N,"Nothing new","None",'dashboard.test'),
('link',N,"getHref(entry.discussionId)","getHref('x')",'dashboard.test'),
('writer',N,"{entry.lastCommentBy}, ","",'dashboard.test'),
('singular',T,"'open question'","'open questions'",'dashboard.test'),
('99+',T,"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`",'dashboard.test'),
('gc',G,"gcTime: 0,","",'dashboard.test'),
('closed reply',N,"&& !entry.closed","",'dashboard-reply'),
('success msg/invalidate',C,"queryClient.invalidateQueries({ queryKey: ['home'] });","",'dashboard-reply'),
('cancel ask',P,"isChanged ? ask() : discard()","discard()",'dashboard-reply'),
('leave guard',P,"{guardsThePage && <LeaveGuard onDiscard={discard} />}","",'dashboard-reply'),
('one guard',P,"ids[0] === id","ids.includes(id)",'dashboard-reply'),
('done close',P,"      discard();\n    }","    }",'dashboard-reply'),
('keep open',N,"    ...replying.filter(","    ...[].filter(",'dashboard-reply'),
]
for name,f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('MISSING',name); continue
    open(f,'w').write(s.replace(a,b,1))
    try: r=subprocess.run(['yarn','vitest','run',t],capture_output=True,text=True,timeout=200)
    finally: open(f,'w').write(s)
    print(name,'caught' if r.returncode else 'NOT CAUGHT',flush=True)
EOF
timeout 590 python3 /tmp/mutate.py; git status --short
````
<details><summary>result, 1448 chars</summary>

````
own comments caught
7 days caught
five caught
order NOT CAUGHT
ties caught
muted caught
drafts caught
team disc caught
team comments caught
team members caught
open q caught
former caught
401 caught
nothing new caught
link caught
writer caught
singular caught
99+ caught
gc caught
closed reply caught
success msg/invalidate caught
cancel ask caught
leave guard caught
one guard NOT CAUGHT
done close caught
keep open caught
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? src/app/routes/app/__tests__/dashboard-reply.test.tsx
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/form-panel.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-NEWS-UI.json
?? ../../specgraph/nodes/behaviors/HOME-NUMBERS-UI.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/testing/mocks/handlers/__tests__/home.test.ts'
s=open(p).read()
s=s.replace("""  discussions.forEach((discussion, i) => comment(discussion, (7 - i) * 1000));
  // an older""","""  // recorded in another order than written
  for (const i of [3, 6, 0, 5, 1, 4, 2]) {
    comment(discussions[i], (7 - i) * 1000);
  }
  // an older""")
open(p,'w').write(s)
p='src/app/routes/app/__tests__/dashboard-reply.test.tsx'
s=open(p).read()
s=s.replace("""    const { router } = await setup();
    await reply('Party', 'one');""","""    // the router takes one blocker only and warns about a second
    const warn = vi.spyOn(console, 'warn');
    const { router } = await setup();
    await reply('Party', 'one');""")
s=s.replace("""    router.navigate('/elsewhere');
    await waitFor(() => expect(question()).toBeInTheDocument());
  },
);""","""    router.navigate('/elsewhere');
    await waitFor(() => expect(question()).toBeInTheDocument());
    expect(warn).not.toHaveBeenCalledWith(
      expect.stringContaining('one blocker'),
    );
  },
);""")
open(p,'w').write(s)
EOF
python3 - <<'EOF'
s=open('/tmp/mutate.py').read()
a=s.index("M=[(");b=s.index("]\nfor name")
s=s[:a]+'''M=[('order',H,".sort((a, b) => b.createdAt - a.createdAt)","",'home.test'),
('one guard',P,"ids[0] === id","ids.includes(id)",'dashboard-reply'),
('success msg',R,"useCreateComment({ discussionId })","useCreateComment({ discussionId, mutationConfig: { onSuccess: () => useNotifications.getState().addNotification({ type: 'success', title: 'x' }) } });\\nimport { useNotifications } from '@/components/ui/notifications'",'dashboard-reply'),
'''+s[b:]
open('/tmp/mutate.py','w').write(s)
EOF
timeout 590 python3 /tmp/mutate.py; npx prettier --check src; git diff --stat src/index.css; yarn vitest run 2>&1 | tail -6; yarn check-types; yarn lint
````
<details><summary>result, 531 chars</summary>

````
order caught
one guard caught
success msg caught
Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
 Test Files  46 passed (46)
      Tests  210 passed (210)
   Start at  23:07:22
   Duration  77.44s (transform 1.47s, setup 20.04s, collect 19.83s, tests 167.60s, environment 13.24s, prepare 2.64s)

Done in 77.76s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 6.61s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 15.43s.
````
</details>

Tests, types and lint pass, and each deliberate break is now caught. Next I'll run the real app in a browser, along with the repository's smoke test.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts .env .env.example-e2e; ls e2e e2e/tests; npm root -g; ls $(npm root -g)
````
<details><summary>result, 2054 chars</summary>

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
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000e2e:
tests

e2e/tests:
auth.setup.ts
profile.spec.ts
smoke.spec.ts
/opt/node22/lib/node_modules
@anthropic-ai
chromedriver
corepack
docx
eslint
http-server
nodemon
npm
playwright
pnpm
prettier
serve
ts-node
typescript
yarn
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'line', outputDir: '/tmp/pw-out', use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } };
EOF
ls /opt/pw-browsers; timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30
cat > shot.tmp.mjs <<'EOF'
import { chromium } from '@playwright/test';
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const page = await browser.newPage();
const errors = [];
page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
const base = 'http://localhost:3000';
await page.goto(base + '/auth/register');
await page.waitForTimeout(1500);
await page.getByLabel('First Name').fill('Sam');
await page.getByLabel('Last Name').fill('Rae');
await page.getByLabel('Email Address').fill('sam@example.com');
await page.getByLabel('Password').fill('password123');
await page.getByLabel('Team Name').fill('Crew');
await page.getByRole('button', { name: 'Register' }).click();
await page.getByRole('heading', { name: 'Your team' }).waitFor();
// another member's comment, written into the mocked database
await page.evaluate(() => {
  const db = JSON.parse(localStorage.getItem('msw-db'));
  const me = db.user[0];
  db.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', authorId: me.id, teamId: me.teamId, createdAt: Date.now() - 1e6, pinned: false, draft: false, closed: false }];
  db.comment = [{ id: 'c1', body: 'hi', authorId: 'gone', discussionId: 'd1', createdAt: Date.now() - 5e5, isAnswer: false }];
  localStorage.setItem('msw-db', JSON.stringify(db));
});
await page.reload();
await page.getByRole('button', { name: 'Reply' }).click();
await page.getByLabel('Your reply').fill('See you there');
await page.screenshot({ path: '/tmp/home-reply.png', fullPage: true });
await page.getByRole('button', { name: 'Send' }).click();
await page.getByText('2 comments').waitFor();
await page.screenshot({ path: '/tmp/home.png', fullPage: true });
console.log('errors', errors);
await browser.close();
EOF
(yarn dev --port 3000 >/tmp/dev.log 2>&1 &) ; sleep 5; timeout 100 node shot.tmp.mjs; pkill -f "vite.*--port 3000"; git status --short
````
<details><summary>result, 1972 chars</summary>

````
chromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (28.3s)
Done in 28.99s.
errors [
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED',
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED'
]
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? pw.tmp.config.ts
?? shot.tmp.mjs
?? src/app/routes/app/__tests__/dashboard-reply.test.tsx
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/form-panel.tsx
?? src/features/comments/components/reply-form.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-NEWS-UI.json
?? ../../specgraph/nodes/behaviors/HOME-NUMBERS-UI.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

**23. Read** 
````
{
 "file_path": "/tmp/home-reply.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react; rm apps/react-vite/pw.tmp.config.ts apps/react-vite/shot.tmp.mjs
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major): inline reply vs. POL-FORM-DISCARD.** The rule said closable forms are built on the FormDrawer; the request wants the reply form "right there". Added a shared `FormPanel` (same ask-before-discard behaviour) and widened the rule's last sentence to allow it.
- **Guess (major): "in which somebody else commented most recently" / "who wrote last".** Could mean "the last comment is by somebody else" (entry disappears after replying) or "ranked by others' comments". Chose the second; `lastCommentBy` is the latest writer other than the viewer. Recorded in DOM-HOME.
- **Guess (minor): success message after Send.** POL-NO-SUCCESS-MSG lists "creating a comment" as an exception, but also says anything added from now on shows none. Show none.
- **Guess (minor): closed discussions.** The requested news fields do not say whether a discussion is closed, but POL-CLOSED-FROZEN forbids offering Reply there. Added `closed` to the entry.
- **Guess (minor): drafts and "Your team".** Own drafts are not counted, so all members see the same numbers.
- **Repository (minor):** `src/index.css` fails `prettier --check` at the base revision, so `prettier --write src` changed a file I had not touched. Reverted it.
EOF
ursus context DOM-HOME API-HOME HOME-API HOME-NEWS-UI HOME-NUMBERS-UI HOME-REPLY --rule-titles | tail -30; ursus check --strict; ursus fmt --check; echo $?
git add -A; git status --short
git commit -q -F - <<'EOF'
Show news and the team's numbers on the home page

/app lists the five discussions others commented on in the last seven
days, with a reply form in place, and counts the team's discussions, open
questions, comments and members. The mocked API serves GET /home. A shared
FormPanel asks before discarding input of a form that opens in a page.

Open decisions:
- News are ranked and named by the latest comment of somebody else, so a replied entry stays; alternative: only discussions whose last comment is by somebody else (DOM-HOME)
- Own drafts are not counted in the numbers; alternative: count them for their author (DOM-HOME)
- News entries also carry `closed`, and closed ones have no Reply (API-HOME, HOME-REPLY)
- Reply shows no success message; alternative: 'Comment Created' as in the drawer (HOME-REPLY)
- POL-FORM-DISCARD old: "Closable forms are built on the shared FormDrawer with the shared Form, which do this." New: "Closable forms are built with the shared Form on the shared FormDrawer, or on the shared FormPanel where the form opens in place inside a page; these do this." Reason: the reply form opens in place.
- The old greeting block stays whole, with News and Your team below it; alternative: greeting line only (HOME-NEWS-UI)
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --stat -1 | tail -5
````
<details><summary>result, 3466 chars</summary>

````
# Binding: rules, by title (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions
- POL-DRAFT-PRIVATE [policy]: Nobody but its author learns that a draft exists
- POL-NO-SUCCESS-MSG [policy]: No new success messages
- POL-FORM-DISCARD [policy]: Closing a changed form asks first
- POL-ASK-IRREVERSIBLE [policy]: What cannot be taken back asks first
- POL-COUNTS [policy]: Numbers of things stop at 99+
- POL-FORMER-MEMBER [policy]: A person who left is a Former member
- POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes
- POL-ACTIVITY-COMPLETE [policy]: Whatever anybody does in a discussion is in the activity
- POL-MUTED-QUIET [policy]: A muted discussion does not make itself heard
- POL-TIMES [policy]: Times read Today, Yesterday or the date
- POL-REPORT-CONFIDENTIAL [policy]: A report is between the reporter and the admins

Shared rules, which bind every node above: POL-DISC-CODE, POL-DRAFT-PRIVATE, POL-NO-SUCCESS-MSG, POL-FORM-DISCARD, POL-ASK-IRREVERSIBLE, POL-COUNTS, POL-FORMER-MEMBER, POL-CLOSED-FROZEN, POL-ACTIVITY-COMPLETE, POL-MUTED-QUIET, POL-TIMES, POL-REPORT-CONFIDENTIAL

# Groups these nodes are in

## HOME [feature]: Home page

The page behind 'Dashboard' (/app) shows people what is going on in their team: what others have said lately, with a way to answer at once, and the team in numbers.

## APP [feature]: Team collaboration app

The app of apps/react-vite, where teams hold discussions, comment on them, see what happened in them, close them, mark answers, report comments, see on the home page what is new and manage their members, including the mocked API that stands in for the backend.

Named or linked above but not included: DOM-ACT (Activity entry)
What to run when the work is done: the same command with `--checks`
ok: 0 error(s), 0 warning(s)
0
A  apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
A  apps/react-vite/src/components/ui/form/form-panel.tsx
M  apps/react-vite/src/components/ui/form/index.ts
M  apps/react-vite/src/features/comments/api/create-comment.ts
A  apps/react-vite/src/features/comments/components/reply-form.tsx
A  apps/react-vite/src/features/home/api/get-home.ts
A  apps/react-vite/src/features/home/components/news-list.tsx
A  apps/react-vite/src/features/home/components/team-numbers.tsx
A  apps/react-vite/src/testing/mocks/handlers/__tests__/home
... [966 more characters]
````
</details>

The `/app` page now shows **News** and **Your team** below the greeting, fed by a new `GET /home` in the mocked API. Code, tests and spec graph are in one commit.

**What you get**
- **News:** up to five discussions that others commented on in the last seven days, each with a linked title, who wrote and when. If there are none it says "Nothing new". Muted discussions and drafts are left out.
- **Reply:** opens a form in the entry with "Your reply", "Send" and "Cancel". It asks "Discard changes?" before throwing away typed text, including when you leave the page.
- **Your team:** discussions, open questions, comments and members, shown as "99+" above 99.

**Decided for you (please check)**
- **Who counts as last writer:** news is ranked and named by the latest comment from *somebody else*, so an entry stays after you reply. The alternative is to drop it once you have written last.
- **Closed discussions:** they appear in News but have no Reply button, because nothing in a closed discussion may change. For this, each news entry in the API also carries `closed`.
- **Drafts:** they are not counted, your own included, so everyone sees the same numbers.
- **No success message** after Send; the form just closes and the numbers update.
- **A rule I changed:** the graph said closable forms use the slide-out drawer. It now also allows a new shared `FormPanel` for forms that open inside a page.
- **Greeting:** I kept the whole existing block, including the role and the "you can" list, so News starts below it.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 210 of 210 passed |
| `yarn check-types`, `yarn lint` | clean |
| Playwright end-to-end tests, including the smoke test | 3 of 3 passed, using a temporary config pointing at the preinstalled Chromium |
| `ursus check --strict`, `ursus sync` | no errors or warnings |
| Deliberately breaking the new behaviour | the tests caught every break tried, after I strengthened two that first missed one |

I also tried the reply flow in the running app in a browser. The only console errors were two failed resource loads (`ERR_TUNNEL_CONNECTION_FAILED`).

`src/index.css` already failed the Prettier check before this change, and I left it alone. The work log is in `/work/handoff/worklog.md`.
