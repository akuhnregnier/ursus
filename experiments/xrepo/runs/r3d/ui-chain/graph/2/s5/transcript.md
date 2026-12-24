# 2 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline|head -5; ls . specgraph .claude/skills /opt/ursus/docs apps/react-vite; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 17713 chars</summary>

````
80dbd6c Mark comments as answers and report comments to admins
3d293e3 Add the Activity page, muting and relative times
62e00fe Close discussions, ask before publishing, count comments, Former member
1a3b985 Add private drafts and ask before discarding typed text
5d56ace Initial commit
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
test-results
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a fi
... [15213 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 15198 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACT [feature]: Activity
    ACT-API [behavior]: The API records and lists activity
    ACT-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    API-MUTE [api_contract]: Mute and unmute endpoints
    DOM-ACTIVITY [domain]: Activity entry
    DOM-MUTE [domain]: Muted discussion
    MUTE-API [behavior]: The API mutes per person
    MUTE-UI [behavior]: Mute and Unmute on the discussion page
  ANSWER [feature]: Answers
    ANSWER-API [behavior]: The API marks, unmarks and protects answers
    ANSWER-UI [behavior]: Mark as answer at the comment; Answer and Answered are shown
    API-ANSWER [api_contract]: Mark and unmark answer endpoints
    DOM-ANSWER [domain]: Answer of a discussion
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The API closes, reopens and protects closed discussions
    CLOSE-UI [behavior]: Close and reopen on the page; Closed in the list
    DOM-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: Each row shows the number of comments
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Drafts in the API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The API saves, publishes and protects drafts
    DRAFT-SWITCH-USER [behavior]: The next user sees noth
... [12698 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src __mocks__ e2e generators -type f | grep -v '\.png' | sort
````
<details><summary>result, 12675 chars</summary>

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
... [10175 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx testing/mocks/handlers/{discussions,comments,activity,index}.ts testing/mocks/{db,utils}.ts
````
<details><summary>result, 2220 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/f339835e-45c6-4360-956b-02bdea5be47d/tool-results/bnps74bil.txt

Preview (first 2KB):
import { ContentLayout } from '@/components/layouts';
import { useUser } from '@/lib/auth';
import { ROLES } from '@/lib/authorization';

const DashboardRoute = () => {
  const user = useUser();
  return (
    <ContentLayout title="Dashboard">
      <h1 className="text-xl">
        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
      </h1>
      <h4 className="my-3">
        Your role is : <b>{user.data?.role}</b>
      </h4>
      <p className="font-medium">In this application you can:</p>
      {user.data?.role === ROLES.USER && (
        <ul className="my-4 list-inside list-disc">
          <li>Create comments in discussions</li>
          <li>Delete own comments</li>
        </ul>
      )}
      {user.data?.role === ROLES.ADMIN && (
        <ul className="my-4 list-inside list-disc">
          <li>Create discussions</li>
          <li>Edit discussions</li>
          <li>Delete discussions</li>
          <li>Comment on discussions</li>
          <li>Delete all comments</li>
        </ul>
      )}
    </ContentLayout>
  );
};

export default DashboardRoute;
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  isVisibleTo,
  findVisibleDiscussion,
  isMutedBy,
  presentAuthor,
  presentDiscussion,
  recordActivity,
  closedRefusal,
  deleteReportsOf,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
  draft?: boolean;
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/{components/create-comment.tsx,components/comments.tsx,api/create-comment.ts,api/delete-comment.ts,api/mark-answer.ts} features/activity/{api/get-activity.ts,components/activity-list.tsx} features/discussions/api/{delete,publish,mute}-discussion.ts features/users/api/delete-user.ts features/users/api/update-profile.ts
````
<details><summary>result, 13885 chars</summary>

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
  closed: boolean;
  onChange: () => void;
};

export const CreateComment = ({
  discussionId,
  closed,
  onChange,
}: CreateCommentProps) => {
  const { addNotification } = useNotifications();
  const createCommentMutation = useCreateComment({
    discussionId,
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'Comment Created',
        });
        onChange();
      },
      onError: onChange,
    },
  });

  return (
    <FormDrawer
      isDone={createCommentMutation.isSuccess}
      hideTrigger={closed}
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
import { Comment } from '@/types/api';

import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
  // a closed discussion takes no comments and loses none
  closed: boolean;
  // whether the user may say which comment answers the discussion
  canMarkAnswer: boolean;
  // what else is offered at a comment, from outside this feature
  renderCommentAction?: (comment: Comment) => React.ReactNode;
  // after a comment was added, deleted or (
... [11385 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,discard-guard,use-unsaved-changes,textarea,field-wrapper}.ts* utils/format.ts lib/{react-query,auth}.ts* app/router.tsx testing/test-utils.tsx testing/data-generators.ts config/paths.ts types/api.ts
````
<details><summary>result, 27231 chars</summary>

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
import { useReportDirty } from './use-unsaved-changes';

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
... [24731 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/comments.ts utils.ts db.ts; cat handlers/index.ts; sed -n 40,200p handlers/discussions.ts
````
<details><summary>result, 20483 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  findVisibleDiscussion,
  networkDelay,
  requireAuth,
  presentAuthor,
  presentComment,
  findVisibleComment,
  deleteReportsOf,
  closedRefusal,
  recordActivity,
} from '../utils';

type CreateCommentBody = {
  body: string;
  discussionId: string;
};

const setAnswer = async (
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
    const found = findVisibleComment(commentId, user);
    if (!found) {
      return HttpResponse.json(
        { message: 'Comment not found' },
        { status: 404 },
      );
    }
    const { comment, discussion } = found;
    if (user?.role !== 'ADMIN' && discussion.authorId !== user?.id) {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    const refusal = closedRefusal(discussion);
    if (refusal) {
      return refusal;
    }
    let updated = discussion;
    if ((discussion.answerId === comment.id) !== isAnswer) {
      updated = db.discussion.update({
        where: { id: { equals: discussion.id } },
        data: { answerId: isAnswer ? comment.id : '' },
      })!;
      await persistDb('discussion');
      await recordActivity(
        isAnswer ? 'answer_marked' : 'answer_unmarked',
        updated,
        user?.id,
      );
    }
    return HttpResponse.json(presentComment(comment, updated));
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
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

      const discussion = db.discussion.findFirst({
        where: { id: { equals: discussionId } },
      });
      const all = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
  
... [17983 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-ANSWER API-ACTIVITY DOM-MUTE --rule-titles; ursus context TEAM-FORMER CLOSE-UI --rule-titles; ursus context DOM-DRAFT API-DRAFT --rule-titles; cd apps/react-vite/src; cat app/routes/app/__tests__/activity-page.test.tsx | head -60; cat app/routes/app/root.tsx components/layouts/content-layout.tsx; cat features/comments/components/comments-list.tsx
````
<details><summary>result, 19414 chars</summary>

````
# DOM-ANSWER [domain]: Answer of a discussion

A discussion has at most one answer, one of its own comments (`isAnswer`); a discussion with one is `answered`. Only the person who started the discussion and the admins of its team can mark a comment or unmark it. Marking another comment replaces the answer. Deleting the answer leaves the discussion unanswered. On a closed discussion the answer stays as it is (POL-CLOSED-RECORD). Marking and unmarking can be taken back and do not ask. Decided for the owner: any comment can be marked, one's own included.

Rules: the shared ones
In: ANSWER

# API-ACTIVITY [api_contract]: GET /activity

GET {API_URL}/activity?page=1 answers 200 `{ data, meta: { page, total, totalPages } }` with the entries of the caller's team's discussions, newest first, 20 per page. Each has exactly `id`, `type`, `actorName` (first and last name, or `Former member`), `discussionId`, `discussionTitle`, `createdAt`. Page is read as in the discussion list (anything but a positive integer means 1); a page past the end has `data: []` and the true totals. Muted discussions count in neither data nor totals. 401 when not signed in.

Rules: the shared ones
In: ACT
Implements: DOM-ACTIVITY

# DOM-MUTE [domain]: Muted discussion

Each person mutes and unmutes a discussion for themselves (`muted: boolean`, false until they mute it), any discussion they can see, closed ones included. Unmuting brings back all its entries. Deleting the discussion forgets who muted it.

Rules: the shared ones
In: ACT

# Binding: contracts

## DOM-ACTIVITY [domain]: Activity entry

An entry says who did what in which discussion and when. Types: `discussion_created` (created published, or a draft published, at that moment), `discussion_edited`, `comment_added`, `comment_deleted`, `discussion_closed`, `discussion_reopened`, `answer_marked` (also when it replaces another), `answer_unmarked`. A request that changes nothing (refused, repeated, or an edit with the same title and body) adds none. Decided for the owner: what is done to a draft adds none, also not later, as a draft is private and nobody else knows of it. Decided for the owner: pinning and unpinning arrange the list and are nothing done in a discussion, so they add none; neither does muting, which is a person's own. Entries of a deleted discussion are deleted with it. Who and which title are read when the activity is shown: the actor's current name (POL-FORMER-MEMBER) and the discussion's current title. What happened be
... [16914 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/app/routes/app/discussions/discussion.tsx src/components/ui/form/index.ts src/components/ui/button/button.tsx src/lib/api-client.ts; grep -rn "activity'" src --include=*.ts* | grep -i querykey; grep -rn "dashboard\|/app'\|Welcome\|getHref(), {" e2e src --include=*.ts* | grep -v "paths.ts\|router.tsx"; cat e2e/tests/smoke.spec.ts playwright.config.ts; ursus search dashboard
````
<details><summary>result, 13111 chars</summary>

````
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { ErrorBoundary } from 'react-error-boundary';
import { useParams, LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { Spinner } from '@/components/ui/spinner';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { Comments } from '@/features/comments/components/comments';
import {
  useDiscussion,
  getDiscussionQueryOptions,
} from '@/features/discussions/api/get-discussion';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
import { DiscussionView } from '@/features/discussions/components/discussion-view';
import { ReportComment } from '@/features/reports/components/report-comment';
import { useUser } from '@/lib/auth';
import { POLICIES } from '@/lib/authorization';
import { User } from '@/types/api';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ params }: LoaderFunctionArgs) => {
    const discussionId = params.discussionId as string;

    const discussionQuery = getDiscussionQueryOptions(discussionId);
    const commentsQuery = getInfiniteCommentsQueryOptions(discussionId);

    const promises = [
      queryClient.getQueryData(discussionQuery.queryKey) ??
        (await queryClient.fetchQuery(discussionQuery)),
      queryClient.getQueryData(commentsQuery.queryKey) ??
        (await queryClient.fetchInfiniteQuery(commentsQuery)),
    ] as const;

    const [discussion, comments] = await Promise.all(promises);

    return {
      discussion,
      comments,
    };
  };

const DiscussionRoute = () => {
  const params = useParams();
  const discussionId = params.discussionId as string;
  const discussionQuery = useDiscussion({
    discussionId,
  });
  const queryClient = useQueryClient();
  const user = useUser();

  // the discussion and the lists show what comments there are
  const refreshDiscussions = () =>
    queryClient.invalidateQueries({
      queryKey: getDiscussionsQueryOptions().queryKey,
    });

  if (discussionQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussion = discussionQuery.data?.data;

  if (!discussion) return null;

  return (
    <>
      <ContentLayout title={discussion.title}>
        <DiscussionView discussionId={discussionId} />
        {!discussion.draft && (
         
... [10611 more characters]
````
</details>

I've read the graph and the code. I'm now writing the spec nodes for the home page, then the code.


**10. Bash** 
````
cd /work/bulletproof-react; set -e
ursus new feature HOME --parent APP --title "Home page" --description "The page behind Dashboard (/app) shows what is going on in the team: news and the team in numbers, below the greeting."
ursus new domain DOM-HOME-NEWS --parent HOME --title "News: where others commented lately" --description "News are one user's view of the published discussions of their team in which somebody else (also someone who has left since) commented within the last 7 days (7 times 24 hours up to the request). The user's own comments neither put a discussion there nor move it. Muted discussions are left out (POL-MUTE) before the list is cut. They are ordered by the newest comment of somebody else, newest first, and only the first 5 are news. Who wrote last and when is the discussion's newest comment, whoever wrote it, the user included: so a reply shows on the item without moving it. Closed discussions are news too. Decided for the owner: the rolling 7 times 24 hours, and naming the user when they wrote last."
ursus new domain DOM-HOME-NUMBERS --parent HOME --title "The team in numbers" --description "Four numbers about the caller's team, the same for every member: its published discussions; its open questions, which are the published discussions without an answer (DOM-ANSWER), closed ones included; the comments of its published discussions; its members, the people in the team now. Drafts count in none, the caller's own included. Muted discussions count: the numbers do not point out what is new. Decided for the owner: all of this about drafts, closed and muted discussions."
ursus new api_contract API-HOME --parent HOME --title "GET /home" --description "GET {API_URL}/home answers 200 \`{ news, numbers }\` for the caller's team. \`news\` is an array of \`{ discussionId, title, lastCommentBy, lastCommentAt, closed }\` as DOM-HOME-NEWS says and in its order: \`title\` is the current title, \`lastCommentBy\` first and last name or \`Former member\`, \`lastCommentAt\` a timestamp in milliseconds, \`closed\` whether the discussion is closed. \`numbers\` is \`{ discussions, openQuestions, comments, members }\`, exact numbers as DOM-HOME-NUMBERS says. 401 when not signed in. Decided for the owner: \`closed\` is given so that no reply is offered where none is possible." --link implements:DOM-HOME-NEWS --link implements:DOM-HOME-NUMBERS
ursus new behavior HOME-API --parent HOME --title "The API gives news and numbers" --expectation "When a signed-in user asks for GET /home, the mocked API answers as API-HOME says." --link implements:API-HOME \
 --verification "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts" \
 --assert "exact fields; 401 when not signed in" --assert "only others' comments of the last 7 days make news; 5 at most, ordered by the newest of them" --assert "last writer and time are the newest comment, own included; Former member for who left" --assert "muted discussions are no news but are co
... [3182 more characters]
````
<details><summary>result, 4527 chars</summary>

````
created nodes/features/HOME.json
error: not a valid domain node:
  : "statement" is a required property
  : "verification" is a required property
  /description: a domain node has no such field
  a domain is made with --title --statement --verification
error: not a valid domain node:
  : "statement" is a required property
  : "verification" is a required property
  /description: a domain node has no such field
  a domain is made with --title --statement --verification
error: not a valid api_contract node:
  : "statement" is a required property
  : "verification" is a required property
  /description: a api_contract node has no such field
  a api_contract is made with --title --statement --verification
created nodes/behaviors/HOME-API.json
note: HOME-API implements API-HOME: there is no node API-HOME yet. Create it, or `ursus unlink HOME-API implements API-HOME`; until then `ursus check` fails
created nodes/behaviors/HOME-NEWS-UI.json
created nodes/behaviors/HOME-REPLY-UI.json
created nodes/behaviors/HOME-NUMBERS-UI.json
# HOME-API [behavior]: The API gives news and numbers

When a signed-in user asks for GET /home, the mocked API answers as API-HOME says.

Rules: the shared ones
In: HOME

# HOME-NEWS-UI [behavior]: The home page lists the news

When somebody opens /app, the greeting is followed by the heading `News` and the news (DOM-HOME-NEWS): each with the title as a link to the discussion, who wrote last and when. Without any it says `Nothing new`. Each visit loads them anew, so nothing outdated from an earlier visit is shown.

Rules: the shared ones
In: HOME
Depends on: HOME-API

# HOME-REPLY-UI [behavior]: Reply to a discussion from the news

When somebody clicks `Reply` at a news item, a form opens there with the field `Your reply` and the buttons `Send` and `Cancel`; `Send` adds a comment to that discussion, after which the form closes and the item shows the new last writer and time.
- An empty reply is not sent and the field says `Required`.
- A closed discussion has no `Reply` button. A refused reply leaves the form open with its text, shows the API's message and loads the news again.
- An open form and its item stay, also when the discussion drops out of the news, until the form is sent or cancelled. Forms of several items can be open at once.
- Leaving the page with a changed reply asks as `Cancel` does (POL-DISCARD).
- Decided for the owner: sending raises no `Comment Created` message, as this is a new control and the item shows the reply (POL
... [2027 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react
V="cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts"
ursus new domain DOM-HOME-NEWS --parent HOME --title "News: where others commented lately" --statement "News are one user's view of the published discussions of their team in which somebody else (also someone who has left since) commented within the last 7 days (7 times 24 hours up to the request). The user's own comments neither put a discussion there nor move it. Muted discussions are left out (POL-MUTE) before the list is cut. They are ordered by the newest comment of somebody else, newest first, and only the first 5 are news. Who wrote last and when is the discussion's newest comment, whoever wrote it, the user included: so a reply shows on the item without moving it. Closed discussions are news too. Decided for the owner: the rolling 7 times 24 hours, and naming the user when they wrote last." --verification "$V" --assert "others' comments within 7 days only; own ones do not count" --assert "5 at most, by the newest comment of somebody else" --assert "last writer is the newest comment, own included" --assert "muted and drafts left out"
ursus new domain DOM-HOME-NUMBERS --parent HOME --title "The team in numbers" --statement "Four numbers about the caller's team, the same for every member: its published discussions; its open questions, which are the published discussions without an answer (DOM-ANSWER), closed ones included; the comments of its published discussions; its members, the people in the team now. Drafts count in none, the caller's own included. Muted discussions count: the numbers do not point out what is new. Decided for the owner: all of this about drafts, closed and muted discussions." --verification "$V" --assert "drafts and other teams count nowhere; muted and closed count" --assert "open questions are those without an answer"
ursus new api_contract API-HOME --parent HOME --title "GET /home" --statement "GET {API_URL}/home answers 200 \`{ news, numbers }\` for the caller's team. \`news\` is an array of \`{ discussionId, title, lastCommentBy, lastCommentAt, closed }\` as DOM-HOME-NEWS says and in its order: \`title\` is the current title, \`lastCommentBy\` first and last name or \`Former member\`, \`lastCommentAt\` a timestamp in milliseconds, \`closed\` whether the discussion is closed. \`numbers\` is \`{ discussions, openQuestions, comments, members }\`, exact numbers as DOM-HOME-NUMBERS says. 401 when not signed in. Decided for the owner: \`closed\` is given so that no reply is offered where none is possible." --link implements:DOM-HOME-NEWS --link implements:DOM-HOME-NUMBERS --verification "$V" --assert "exact fields; 401 when not signed in"
ursus context HOME-API --checks | tail -40; ursus check --strict
````
<details><summary>result, 2118 chars</summary>

````
created nodes/domains/DOM-HOME-NEWS.json
created nodes/domains/DOM-HOME-NUMBERS.json
created nodes/api_contracts/API-HOME.json
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts
  for HOME-API, API-HOME, DOM-HOME-NEWS, DOM-HOME-NUMBERS
  - exact fields; 401 when not signed in
  - only others' comments of the last 7 days make news; 5 at most, ordered by the newest of them
  - last writer and time are the newest comment, own included; Former member for who left
  - muted discussions are no news but are counted; drafts and other teams appear nowhere
  - numbers are exact; open questions have no answer, closed included
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/lib/__tests__/forget-data.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  for POL-DISCARD
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for POL-QUIET-SUCCESS
yarn vitest run src/app/routes/app/discussions/__tests__/discussion-publish-confirm.test.tsx
  for POL-ASK-IRREVERSIBLE
yarn vitest run src/utils/__tests__/format.test.ts
  for POL-COUNTS
yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  for POL-CLOSED-RECORD
yarn vitest run src/app/routes/app/discussions/__tests__/discussion-close.test.tsx
  for POL-CLOSED-RECORD
yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts
  for POL-FORMER-MEMBER
yarn vitest run src/app/routes/app/__tests__/former-member.test.tsx
  for POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run activity
  for POL-ACT-COMPLETE, POL-MUTE
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts activity-page
  for POL-TIMES
yarn vitest run src/testing/mocks/handlers/__tests__/reports.test.ts
  for POL-REPORT-CONFIDENTIAL
ok: 0 error(s), 0 warning(s)
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; set -e
mkdir -p features/home/api features/home/components
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  isMutedBy,
  networkDelay,
  presentAuthor,
  requireAuth,
} from '../utils';

const NEWS_WINDOW = 7 * 24 * 60 * 60 * 1000;
const NEWS_LIMIT = 5;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // drafts count nowhere, not even one's own
      const discussions = db.discussion.findMany({
        where: {
          teamId: { equals: user?.teamId },
          draft: { equals: false },
        },
      });
      const comments = db.comment.findMany({
        where: { discussionId: { in: discussions.map(({ id }) => id) } },
      });
      const since = Date.now() - NEWS_WINDOW;

      const news = discussions
        .flatMap((discussion) => {
          const own = comments
            .filter((comment) => comment.discussionId === discussion.id)
            .sort((a, b) => b.createdAt - a.createdAt);
          const byOther = own.find((comment) => comment.authorId !== user?.id);
          if (!byOther || byOther.createdAt < since) return [];
          if (isMutedBy(discussion.id, user?.id)) return [];
          return [{ discussion, last: own[0], otherAt: byOther.createdAt }];
        })
        .sort((a, b) => b.otherAt - a.otherAt)
        .slice(0, NEWS_LIMIT)
        .map(({ discussion, last }) => {
          const author = presentAuthor(last.authorId, user?.teamId);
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
        // the marked comment may have been deleted since
        openQuestions: discussions.filter(
          (discussion) =>
            !comments.some((comment) => comment.id === discussion.answerId),
        ).length,
        comments: comments.length,
        members: db.user.count({
          where: { teamId: { equals: user?.teamId } },
        }),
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
p='testing/mocks/handlers/index.ts'
s=open(p).read()
s=s.replace("import { discussionsHandlers } from './discussions';\n","import { discussionsHandlers } from './discussions';\nimport { homeHandlers } from './home';\n")
s=s.replace("  ...discussionsHandlers,\n",
... [10739 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Now the tests.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; head -60 testing/mocks/handlers/__tests__/activity.test.ts; cat testing/setup-tests.ts
````
<details><summary>result, 2330 chars</summary>

````
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const setup = async () => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({
    role: 'USER',
    teamId: admin.teamId,
    firstName: 'Bob',
    lastName: 'Ray',
  });
  const stranger = await createUser({ role: 'ADMIN' });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: admin.teamId,
      authorId: admin.id,
      title: 'Summer party',
      createdAt: 1,
      ...extra,
    });
  await loginAsUser(admin);
  return { admin, member, stranger, add };
};

const activity = async (query = '') =>
  (await request('GET', `/activity${query}`)).body;

const types = async () =>
  (await activity()).data.map((entry: { type: string }) => entry.type);

// the database is shared by the tests of a file
const ofDiscussions = (...ids: string[]) => ({
  where: { discussionId: { in: ids } },
});

const comment = (discussionId: string) =>
  request('POST', '/comments', { discussionId, body: 'hi' });

const addEntry = (discussionId: string, actorId: string, createdAt: number) =>
  db.activity.create({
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
````
</details>

**14. Bash** 
````
mkdir -p /work/handoff; cd /work/bulletproof-react/apps/react-vite/src
cat > testing/mocks/handlers/__tests__/home.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const MINUTE = 60 * 1000;
const DAY = 24 * 60 * MINUTE;

const getHome = async () => {
  const res = await fetch(`${env.API_URL}/home`);
  return { status: res.status, body: await res.json() };
};

const setup = async () => {
  const me = await createUser({
    role: 'USER',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const other = await createUser({
    teamId: me.teamId,
    firstName: 'Bob',
    lastName: 'Ray',
  });
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: me.teamId,
      authorId: me.id,
      createdAt: 1,
      ...extra,
    });
  const comment = (discussionId: string, authorId: string, ago: number) =>
    db.comment.create({
      body: 'hi',
      discussionId,
      authorId,
      createdAt: Date.now() - ago,
    });
  await loginAsUser(me);
  return { me, other, add, comment };
};

const titles = async () =>
  (await getHome()).body.news.map((item: { title: string }) => item.title);

test('answers exactly news and numbers', async () => {
  const { other, add, comment } = await setup();
  const discussion = await add({ title: 'Summer party' });
  const written = comment(discussion.id, other.id, MINUTE);

  expect(await getHome()).toEqual({
    status: 200,
    body: {
      news: [
        {
          discussionId: discussion.id,
          title: 'Summer party',
          lastCommentBy: 'Bob Ray',
          lastCommentAt: written.createdAt,
          closed: false,
        },
      ],
      numbers: { discussions: 1, openQuestions: 1, comments: 1, members: 2 },
    },
  });
});

test('refuses whoever is not signed in', async () => {
  const { default: Cookies } = await import('js-cookie');
  Cookies.remove('bulletproof_react_app_token');

  expect((await getHome()).status).toBe(401);
});

test('only what others wrote within 7 days is news', async () => {
  const { me, other, add, comment } = await setup();
  const recent = await add({ title: 'recent' });
  comment(recent.id, other.id, 7 * DAY - MINUTE);
  const old = await add({ title: 'old' });
  comment(old.id, other.id, 7 * DAY + MINUTE);
  const mine = await add({ title: 'only mine' });
  comment(mine.id, me.id, MINUTE);
  const oldButAnswered = await add({ title: 'old, then mine' });
  comment(oldButAnswered.id, other.id, 8 * DAY);
  comment(oldButAnswered.id, me.id, MINUTE);
  await add({ title: 'silent' });

  expect(await titles()).toEqual(['recent']);
});

test('has the 5 with the newest comments of others, newest first', async () => {
  const { me, other, add, comment } = await setup();
  for (const n of [3, 6, 1, 5, 2, 4]) {
    const discussion = await add({ title: `number ${n}` });
    comment(discussion.id, other.id, n * DAY);
    // one
... [13173 more characters]
````
<details><summary>result, 3998 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run home dashboard

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

 ✓ src/testing/mocks/handlers/__tests__/home.test.ts  (9 tests) 2141ms
   ✓ leaves muted discussions out of the news before cutting to 5 419ms
stderr | src/app/routes/app/__tests__/dashboard.test.tsx > loads anew on a later visit
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper

stderr | src/app/routes/app/__tests__/dashboard.test.tsx > loads anew on a later visit
Warning: An update to RouterProvider inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-re
... [1498 more characters]
````
</details>

All 22 pass on the first run, which doesn't yet prove they catch anything. Next I break the code one property at a time and check that a test fails.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news.tsx'; R='src/features/comments/components/reply-comment.tsx'; D='src/app/routes/app/dashboard.tsx'; T='src/features/home/components/team-numbers.tsx'; A='src/features/home/api/get-home.ts'
M=[(H,'7 * 24 * 60','8 * 24 * 60'),(H,'7 * 24 * 60','6 * 24 * 60'),(H,'NEWS_LIMIT = 5','NEWS_LIMIT = 6'),
(H,'comment.authorId !== user?.id','true'),(H,'b.otherAt - a.otherAt','a.otherAt - b.otherAt'),(H,'b.otherAt - a.otherAt','b.last.createdAt - a.last.createdAt'),
(H,'last: own[0]','last: byOther'),(H,'presentAuthor(last.authorId, user?.teamId)','presentAuthor(last.authorId, db.user.findFirst({ where: { id: { equals: last.authorId } } })?.teamId)'),
(H,'if (isMutedBy(discussion.id, user?.id)) return [];',''),(H,'isMutedBy(discussion.id, user?.id)','db.mute.count({ where: { discussionId: { equals: discussion.id } } }) > 0'),
(H,"          draft: { equals: false },\n",''),(H,"          teamId: { equals: user?.teamId },\n          draft","          draft"),
(H,"where: { teamId: { equals: user?.teamId } },\n        }),","}),"),(H,'!comments.some((comment) => comment.id === discussion.answerId)','!discussion.answerId'),
(H,"return HttpResponse.json({ message: error }, { status: 401 });","return HttpResponse.json({ message: error }, { status: 403 });"),(H,'closed: discussion.closed,','closed: false,'),
(A,'gcTime: 0,',''),
(N,'!item.closed && (','true && ('),(N,'...replying.filter(','...[].filter('),(N,'dirty.length > 0 && (','false && ('),(N,'return isDirty ? [...others, discussionId] : others;','return isDirty ? [discussionId] : [];'),
(N,'>Nothing new<','>No news<'),
(R,'onClick={isDirty ? confirmation.open : onClose}','onClick={onClose}'),(R,'onClick={isDirty ? confirmation.open : onClose}','onClick={confirmation.open}'),
(R,"        onChange();\n        onClose();","        onChange();"),(R,'onError: onChange,',''),
(D,"getHomeQueryOptions().queryKey,\n",''),(D,"getDiscussionsQueryOptions().queryKey,\n",''),(D,"      ['activity'],\n",''),
(T,"formatCount(numbers.members, 'member')","`${numbers.members} members`"),(T,"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`"),
]
for f,a,b in M:
    s=open(f).read()
    assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run(['yarn','vitest','run','home.test','dashboard.test'],capture_output=True,text=True,timeout=200)
        print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:60]),'->',repr(b[:40]),flush=True)
    finally: open(f,'w').write(s)
EOF
timeout 590 python3 /tmp/mut.py; git status --short
````
<details><summary>result, 3149 chars</summary>

````
caught home.ts '7 * 24 * 60' -> '8 * 24 * 60'
caught home.ts '7 * 24 * 60' -> '6 * 24 * 60'
caught home.ts 'NEWS_LIMIT = 5' -> 'NEWS_LIMIT = 6'
caught home.ts 'comment.authorId !== user?.id' -> 'true'
caught home.ts 'b.otherAt - a.otherAt' -> 'a.otherAt - b.otherAt'
caught home.ts 'b.otherAt - a.otherAt' -> 'b.last.createdAt - a.last.createdAt'
caught home.ts 'last: own[0]' -> 'last: byOther'
caught home.ts 'presentAuthor(last.authorId, user?.teamId)' -> 'presentAuthor(last.authorId, db.user.fin'
caught home.ts 'if (isMutedBy(discussion.id, user?.id)) return [];' -> ''
caught home.ts 'isMutedBy(discussion.id, user?.id)' -> 'db.mute.count({ where: { discussionId: {'
caught home.ts '          draft: { equals: false },\n' -> ''
caught home.ts '          teamId: { equals: user?.teamId },\n          draft' -> '          draft'
caught home.ts 'where: { teamId: { equals: user?.teamId } },\n        }),' -> '}),'
caught home.ts '!comments.some((comment) => comment.id === discussion.answer' -> '!discussion.answerId'
caught home.ts 'return HttpResponse.json({ message: error }, { status: 401 }' -> 'return HttpResponse.json({ message: erro'
caught home.ts 'closed: discussion.closed,' -> 'closed: false,'
caught get-home.ts 'gcTime: 0,' -> ''
caught news.tsx '!item.closed && (' -> 'true && ('
caught news.tsx '...replying.filter(' -> '...[].filter('
caught news.tsx 'dirty.length > 0 && (' -> 'false && ('
SURVIVED news.tsx 'return isDirty ? [...others, discussionId] : others;' -> 'return isDirty ? [discussionId] : [];'
caught news.tsx '>Nothing new<' -> '>No news<'
caught reply-comment.tsx 'onClick={isDirty ? confirmation.open : onClose}' -> 'onClick={onClose}'
caught reply-comment.tsx 'onClick={isDirty ? confirmation.open : onClose}' -> 'onClick={confirmation.open}'
caught reply-comment.tsx '        onChange();\n        onClose();' -> '        onChange();'
caught reply-comment.tsx 'onError: onChange,' -> ''
caught dashboard.tsx 'getHomeQueryOptions().queryKey,\n' -> ''
caught dashboard.tsx 'getDiscussionsQueryOptions().queryKey,\n' -> ''
caught dashboard.tsx "      ['activity'],\n" -> ''
SURVIVED team-numbers.tsx "formatCount(numbers.members, 'member')" -> '`${numbers.members} members`'
caught team-numbers.tsx "formatCount(numbers.comments, 'comment')" -> '`${numbers.comments} comments`'
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/fe
... [649 more characters]
````
</details>

Two breakages went unnoticed: a later untouched form hiding an earlier changed one, and the singular "1 member". I'll tighten both tests and re-check them.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(p).read()
old="""  await reply('Summer party');
  await reply('Office move');
  await userEvent.type(field('Summer party'), 'maybe');
  await userEvent.click("""
assert old in s
s=s.replace(old,"""  await reply('Summer party');
  await userEvent.type(field('Summer party'), 'maybe');
  // an untouched form opened afterwards must not make the page forget that
  await reply('Office move');
  await userEvent.click(""")
s=s.replace("""test('loads anew on a later visit'""","""test('names a lone member and comment in the singular', async () => {
  const me = await createUser();
  const discussion = await createDiscussion({
    teamId: me.teamId,
    authorId: me.id,
  });
  db.comment.create({ discussionId: discussion.id, authorId: me.id });

  await open(me);

  expect(screen.getByText('1 member')).toBeInTheDocument();
  expect(screen.getByText('1 comment')).toBeInTheDocument();
});

test('loads anew on a later visit'""")
open(p,'w').write(s)
import re
m=open('/tmp/mut.py').read()
m=re.sub(r"for f,a,b in M:","M=[x for x in M if 'isDirty ? [' in x[1] or \"'member')\" in x[1]]\nfor f,a,b in M:",m)
open('/tmp/mut2.py','w').write(m)
EOF
python3 /tmp/mut2.py; yarn prettier --write src/app/routes/app src/features src/testing src/components/ui/form src/types >/dev/null; yarn vitest run 2>&1 | grep -v "^Warning\|^ \|^$\|act(\|^stderr\|^When\|^/\*" | tail -15; yarn vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL"; yarn check-types 2>&1 | tail -8; yarn lint 2>&1 | tail -15
````
<details><summary>result, 1743 chars</summary>

````
caught news.tsx 'return isDirty ? [...others, discussionId] : others;' -> 'return isDirty ? [discussionId] : [];'
caught team-numbers.tsx "formatCount(numbers.members, 'member')" -> '`${numbers.members} members`'
});
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
});
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
});
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
});
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
No `HydrateFallback` element provided to render during initial hydration
});
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
No `HydrateFallback` element provided to render during initial hydration
});
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
Done in 79.50s.
 Test Files  42 passed (42)
      Tests  204 passed (204)
[7m189[0m   keys.forEach((queryKey) => queryClient.setQueryData(queryKey, {}));
[7m   [0m [91m                                                                ~~[0m


Found 1 error in src/app/routes/app/__tests__/dashboard.test.tsx[90m:189[0m

error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 21.70s.
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(p).read()
s=s.replace("import { QueryClient, useQueryClient } from","import { QueryClient, QueryKey, useQueryClient } from")
s=s.replace("const keys = [","const keys: QueryKey[] = [")
open(p,'w').write(s)
EOF
yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -3; yarn vitest run dashboard 2>&1 | grep -E "Tests "; cat .env* | head; ls -a; which playwright; npx playwright --version; cat e2e/tests/auth.setup.ts | head -30
````
<details><summary>result, 2138 chars</summary>

````
error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 17.12s.
      Tests  14 passed (14)
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000.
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
test-results
tsconfig.json
vite-env.d.ts
vite.config.ts
yarn.lock
/opt/node22/bin/playwright
Version 1.59.1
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
  await page.getByLabel('Password').fill(user.password);
  await page.getByLabel('Team Name').click();
  await page.getByLabel('Team Name').fill(user.teamName);
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL('/app');

  // log out:
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn check-types 2>&1 | tail -20; git log -1 --format=%B | head; git status --short .
````
<details><summary>result, 1554 chars</summary>

````
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
[96msrc/app/routes/app/__tests__/dashboard.test.tsx[0m:[93m189[0m:[93m65[0m - [91merror[0m[90m TS2345: [0mArgument of type '{}' is not assignable to parameter of type 'Updater<void | undefined, void | undefined>'.

[7m189[0m   keys.forEach((queryKey) => queryClient.setQueryData(queryKey, {}));
[7m   [0m [91m                                                                ~~[0m


Found 1 error in src/app/routes/app/__tests__/dashboard.test.tsx[90m:189[0m

error Command failed with exit code 2.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
Mark comments as answers and report comments to admins

Answers: the starter of a discussion and admins mark one comment as the
answer; it comes first, carries "Answer", and the list says "Answered".
Reports: everyone can report somebody else's comment; admins handle the
open reports on /app/reports.

Open decisions:
- Sending a report asks first, as its sender cannot withdraw it; alternative: send at once (DOM-REPORT, POL-ASK-IRREVERSIBLE)
- "Done" asks first, as it cannot be undone; alternative: remove at once (POL-ASK-IRREVERSIBLE)
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -i 's/keys.forEach((queryKey) => queryClient.setQueryData(queryKey, {}));/for (const queryKey of keys) queryClient.setQueryData(queryKey, {});/' src/app/routes/app/__tests__/dashboard.test.tsx; yarn prettier --check src; yarn check-types 2>&1 | tail -3; yarn lint 2>&1 | tail -4; yarn vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL"
cat > /tmp/smoke.cfg.ts <<'EOF'
EOF
(timeout 250 yarn playwright test 2>&1 | tail -30); git status --short
````
<details><summary>result, 2734 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/prettier --check src
Checking formatting...
[warn] src/index.css
[warn] Code style issues found in the above file. Run Prettier to fix.
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.90s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 13.73s.
 Test Files  42 passed (42)
      Tests  204 passed (204)
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test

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
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-NEWS-UI.json
?? ../../specgraph/nodes/b
... [234 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw.tmp.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';

import base from './playwright.config';

export default defineConfig({
  ...base,
  reporter: 'line',
  use: {
    ...base.use,
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
  webServer: { ...(base.webServer as any), timeout: 60000 },
});
EOF
cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('home page in the browser', async ({ page }) => {
  await page.goto('/app');
  await expect(page.getByText('Nothing new')).toBeVisible();
  // somebody else comments, directly in the mock storage
  await page.evaluate(() => {
    const data = JSON.parse(window.localStorage.getItem('msw-db') || '{}');
    const me = data.user[data.user.length - 1];
    data.discussion = [
      { id: 'd1', title: 'Summer party', body: 'x', authorId: me.id, teamId: me.teamId, createdAt: 1 },
    ];
    data.comment = [
      { id: 'c1', body: 'hi', authorId: 'gone', discussionId: 'd1', createdAt: Date.now() - 1000 },
    ];
    window.localStorage.setItem('msw-db', JSON.stringify(data));
  });
  await page.reload();
  await expect(page.getByText(/Former member wrote last/)).toBeVisible();
  await page.getByRole('button', { name: 'Reply' }).click();
  await page.getByLabel('Your reply').fill('count me in');
  await page.screenshot({ path: '/tmp/home.png', fullPage: true });
  await page.getByRole('button', { name: 'Send' }).click();
  await expect(page.getByLabel('Your reply')).toBeHidden();
  await expect(page.getByText(/wrote last/)).not.toContainText('Former');
  await expect(page.getByText('2 comments')).toBeVisible();
  await page.screenshot({ path: '/tmp/home2.png', fullPage: true });
});
EOF
cp e2e/.auth/user.json /tmp/user.json
timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30; git status --short .
````
<details><summary>result, 1109 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 4 tests using 2 workers

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › home page in the browser
[1A[2K  4 passed (24.5s)
Done in 25.27s.
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? e2e/tests/zz-tmp.spec.ts
?? pw.tmp.config.ts
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**21. Read** 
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

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm pw.tmp.config.ts e2e/tests/zz-tmp.spec.ts; cp /tmp/user.json e2e/.auth/user.json; cd ../..
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- [minor] `ursus new domain|api_contract --description ...` failed: these types take `--statement` and require `--verification`, unlike feature (`--description`). The author skill's example only shows a behavior; `ursus new --help` lists the flags, which I had not read. Re-ran with the right flags.
- [minor] Request and graph leave open whether a reply raises the existing `Comment Created` message (POL-QUIET-SUCCESS lists it, but also bans messages for anything new). Guessed: none; recorded in HOME-REPLY-UI.
- [minor] Request does not say how a closed discussion in News behaves; the listed API fields cannot tell the page that it is closed. Added `closed` to the news items (API-HOME).
- [minor] `yarn prettier --check src` reports `src/index.css`, which this change does not touch. Left as is.
- [minor] `yarn playwright test` failed: the project's Playwright wants a headless shell (build 1217) that is not preinstalled. Ran with a temporary config setting `launchOptions.executablePath=/opt/pw-browsers/chromium` (removed afterwards); all passed.
EOF
ursus edit HOME-NEWS-UI --verification "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx" --assert "heading News; title link, last writer and time" --assert "Nothing new without news" --assert "a later visit shows what has happened since" 2>&1 | tail -2; ursus show HOME-NEWS-UI --json | head -30
ursus affected --since HEAD; ursus check --strict; ursus fmt --check; ursus lint; git status --short
````
<details><summary>result, 2430 chars</summary>

````
edited
{
  "node": {
    "$schema": "https://ursus.invalid/schemas/node.schema.json",
    "id": "HOME-NEWS-UI",
    "type": "behavior",
    "title": "The home page lists the news",
    "expectation": "When somebody opens /app, the greeting is followed by the heading `News` and the news (DOM-HOME-NEWS): each with the title as a link to the discussion, who wrote last and when. Without any it says `Nothing new`. Each visit loads them anew, so nothing outdated from an earlier visit is shown.",
    "verification": [
      {
        "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx",
        "asserts": [
          "heading News; title link, last writer and time",
          "Nothing new without news",
          "a later visit shows what has happened since",
          "heading News; title link, last writer and time",
          "Nothing new without news",
          "a later visit shows what has happened since"
        ]
      }
    ],
    "links": {
      "depends_on": [
        "HOME-API"
      ]
    }
  },
  "links_out": [
    {
      "edge": "depends_on",
      "id": "HOME-API",
Changed: HOME, HOME-API, HOME-NEWS-UI, HOME-REPLY-UI, HOME-NUMBERS-UI, DOM-HOME-NEWS, DOM-HOME-NUMBERS, API-HOME
Changed, but not in what they say: APP
Nothing else is reached.
ok: 0 error(s), 0 warning(s)
[redundant_edge] DISC-COMMENT-COUNT: DISC-COMMENT-COUNT depends_on DISC-API-LIST is implied via DISC-PIN-UI
1 finding(s)
root: APP
components: 1 (largest 73 node(s))
 M apps/react-vite/src/app/routes/app/dashboard.tsx
 M apps/react-vite/src/components/ui/form/index.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/types/api.ts
 M specgraph/graph.json
 M specgraph/nodes/features/APP.json
?? apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
?? apps/react-vite/src/features/comments/components/reply-comment.tsx
?? apps/react-vite/src/features/home/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? apps/react-vite/src/testing/mocks/handlers/home.ts
?? specgraph/nodes/api_contracts/API-HOME.json
?? specgraph/nodes/behaviors/HOME-API.json
?? specgraph/nodes/behaviors/HOME-NEWS-UI.json
?? specgraph/nodes/behaviors/HOME-NUMBERS-UI.json
?? specgraph/nodes/behaviors/HOME-REPLY-UI.json
?? specgraph/nodes/domains/DOM-HOME-NEWS.json
?? specgraph/nodes/domains/DOM-HOME-NUMBERS.json
?? specgraph/nodes/features/HOME.json
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react; ursus edit --help | grep -A3 -i "drop-assert\|--verification\|--assert"
````
<details><summary>result, 812 chars</summary>

````
Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  
--
      --verification <COMMAND>    Add a check (repeatable). A command that the node already has only gets the --assert entries
      --assert <PROPERTY>         A property that the one --verification must prove (repeatable)
      --drop-verification <TEXT>  Drop the check whose command contains TEXT (repeatable)
      --drop-assert <TEXT>        Drop the assert that contains TEXT (repeatable)
      --category <CATEGORY>       
      --severity <SEVERITY>       
      --rationale <RATIONALE>
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react
V="cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx"
ursus edit HOME-NEWS-UI --drop-verification dashboard.test
ursus edit HOME-NEWS-UI --verification "$V" --assert "heading News; title link, last writer and time" --assert "Nothing new without news" --assert "a later visit shows what has happened since"
ursus edit HOME-NUMBERS-UI --verification "$V" --assert "a lone member and comment are named in the singular"
ursus edit HOME-REPLY-UI --verification "$V" --assert "an untouched form opened later does not stop the question on leaving"
cat >> /work/handoff/worklog.md <<'EOF'
- [minor] `ursus edit ID --verification CMD --assert P` with a command and asserts the node already had appended the same asserts a second time, without warning (the help says such a command "only gets the --assert entries"). Wanted: duplicates ignored. Dropped the verification with `--drop-verification` and added it again.
EOF
ursus check --strict; ursus fmt --check; echo $?
ursus context HOME-API HOME-NEWS-UI HOME-REPLY-UI HOME-NUMBERS-UI --rule-titles --checks | head -60
cd apps/react-vite && yarn vitest run 2>&1 | grep -E "Test Files|Tests " ; yarn check-types | tail -1; yarn lint | tail -1
cd ../..; git add -A && git commit -q -F - <<'EOF'
Show news and the team in numbers on the home page

/app now lists the five discussions others commented on most recently
(last 7 days), with a reply form at each, and the team's numbers of
discussions, open questions, comments and members. The mocked API gets
GET /home.

Open decisions:
- "Who wrote last" is the newest comment, one's own included, so a reply shows without moving the item; alternative: the newest comment of somebody else (DOM-HOME-NEWS)
- "Seven days" is a rolling 7 x 24 hours; alternative: calendar days (DOM-HOME-NEWS)
- Muted discussions are not news (POL-MUTE) but are counted (DOM-HOME-NEWS, DOM-HOME-NUMBERS)
- Drafts, one's own included, count in no number; alternative: count one's own (DOM-HOME-NUMBERS)
- Closed discussions without an answer count as open questions, as the request defines them (DOM-HOME-NUMBERS)
- News items also carry `closed`, and closed ones have no Reply button; alternative: offer it and let the API refuse (API-HOME, HOME-REPLY-UI)
- Sending a reply raises no "Comment Created" message; alternative: raise it as the discussion page does (HOME-REPLY-UI)
- Several reply forms can be open, and one stays when its discussion drops out of the news (HOME-REPLY-UI)
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md | wc -l
````
<details><summary>result, 524 chars</summary>

````
error: not a valid node:
  /verification: [] has less than 1 item
edited
edited
edited
ok: 0 error(s), 0 warning(s)
0
error: the argument '--rule-titles' cannot be used with '--checks'

Usage: ursus context --rule-titles <ID>...

For more information, try '--help'.
 Test Files  42 passed (42)
      Tests  204 passed (204)
Done in 5.90s.
Done in 16.76s.
ok: 0 of 1 change(s) break the spec/code rule
850c1b4 Show news and the team in numbers on the home page
80dbd6c Mark comments as answers and report comments to admins
8
````
</details>

The duplicate cleanup on one node didn't take, because the drop was refused. Fixing that and amending the commit.


**25. Bash** 
````
cd /work/bulletproof-react
V="cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx"
ursus edit HOME-NEWS-UI --verification "true" --assert placeholder
ursus edit HOME-NEWS-UI --drop-verification dashboard.test
ursus edit HOME-NEWS-UI --verification "$V" --assert "heading News; title link, last writer and time" --assert "Nothing new without news" --assert "a later visit shows what has happened since"
ursus edit HOME-NEWS-UI --drop-verification "true"
ursus context HOME-NEWS-UI HOME-REPLY-UI HOME-NUMBERS-UI --checks | head -30
ursus check --strict; ursus fmt --check; echo $?; git add -A; git commit -q --amend --no-edit; ursus sync --code apps/react-vite/src; git status --short; git show --stat HEAD | tail -22
````
<details><summary>result, 3161 chars</summary>

````
edited
edited
edited
edited
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx
  for HOME-NEWS-UI, HOME-REPLY-UI, HOME-NUMBERS-UI
  - heading News; title link, last writer and time
  - Nothing new without news
  - a later visit shows what has happened since
  - Send adds the comment to that discussion, closes the form, updates the item, no success message
  - empty reply says Required
  - Cancel and leaving ask only when something was typed
  - no Reply on closed discussions; a refusal keeps the text
  - an open form survives its item dropping out
  - cached discussion, comments, lists and activity are invalidated
  - an untouched form opened later does not stop the question on leaving
  - the four numbers with their nouns; singular for one; 99+ above 99
  - a lone member and comment are named in the singular
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-drafts.test.ts
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/lib/__tests__/forget-data.test.tsx
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx
  for POL-DISCARD
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-drafts.test.tsx
  for POL-QUIET-SUCCESS
yarn vitest run src/app/routes/app/discussions/__tests__/discussion-publish-confirm.test.tsx
  for POL-ASK-IRREVERSIBLE
yarn vitest run src/utils/__tests__/format.test.ts
  for POL-COUNTS
yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
  for POL-CLOSED-RECORD
ok: 0 error(s), 0 warning(s)
0
ok: 0 of 1 change(s) break the spec/code rule
 .../app/routes/app/__tests__/dashboard.test.tsx    | 332 +++++++++++++++++++++
 apps/react-vite/src/app/routes/app/dashboard.tsx   |  32 ++
 apps/react-vite/src/components/ui/form/index.ts    |   2 +
 .../features/comments/components/reply-comment.tsx | 106 +++++++
 apps/react-vite/src/features/home/api/get-home.ts  |  21 ++
 .../src/features/home/components/news.tsx          | 146 +++++++++
 .../src/features/home/components/team-numbers.tsx  |  35 +++
 .../testing/mocks/handlers/__tests__/home.test.ts  | 201 +++++++++++++
 apps/react-vite/src/testing/mocks/handlers/home.ts |  77 +++++
 .../react-vite/src/testing/mocks/handlers/index.ts |   2 +
 apps/react-vite/src/types/api.ts                   |  20 ++
 s
... [661 more characters]
````
</details>

**26. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- [minor] `ursus edit --drop-verification` refused to remove a behavior's only check, even to replace it. Added a placeholder check, dropped the real one, added it again, dropped the placeholder.
- [minor] `ursus context --rule-titles --checks` is rejected (the two flags exclude each other). Ran `--checks` alone.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

The home page at `/app` now shows **News** and **Your team** below the existing greeting, backed by a new `GET /home` in the mocked API. Each news item has a **Reply** form with Send and Cancel, and leaving or cancelling with typed text asks before discarding it. The spec graph has a new `HOME` feature, and code and graph are in one commit.

**Decisions I made for you** (also listed in the commit message, so you can overrule any):
- **Who wrote last:** this is the newest comment, including your own, so your reply shows on the item without moving it in the list.
- **Seven days:** a rolling 7 × 24 hours, not calendar days.
- **Muted discussions:** they're left out of News but still counted in the numbers.
- **Drafts:** they count in no number, not even your own.
- **Open questions:** closed discussions without an answer count too.
- **Closed discussions:** they appear in News without a Reply button. For that, each news item carries one field you didn't ask for, `closed`.
- **No success message:** sending a reply doesn't show "Comment Created", because the item itself shows the reply.
- **Open forms:** several can be open at once, and one stays put even if its discussion drops out of the top five.

**Checks**
- **Tests:** all 204 pass (`yarn vitest run`), including the new API and page tests. I also broke the code deliberately, one behaviour at a time; two breakages went unnoticed at first, and I tightened the tests until they were caught.
- **Types and lint:** `yarn check-types` and `yarn lint` pass. A Prettier check also flags `src/index.css`, which I didn't touch.
- **Browser:** the existing end-to-end tests and a temporary one for the new page passed (4 of 4). This needed a temporary config pointing at the preinstalled Chromium, because the project's Playwright expects a browser build that isn't installed.
- **Spec graph:** `ursus check --strict` and `ursus sync` are clean. `ursus lint` reports one redundant link on an older node, which I left alone.

The work log is in `/work/handoff/worklog.md`.
