# 1 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13597 chars</summary>

````
On branch main
nothing to commit, working tree clean
0902dee feat: answers to discussions and confidential reports of comments
5a35a46 feat: activity page, muting discussions, Today/Yesterday times
da666b7 feat: closed discussions, confirm publishing, comment counts, former members
24290b4 feat: discussion drafts and "Discard changes?" on form drawers
166bd5e Initial commit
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where
... [11097 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat .claude/skills/ursus-coherence/SKILL.md | head -30
````
<details><summary>result, 24912 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity
    ACTIVITY-API [behavior]: Mocked API records activity and serves it
    ACTIVITY-UI [behavior]: Activity page
    API-ACTIVITY [api_contract]: GET /activity
    API-MUTE [api_contract]: Mute and unmute endpoints; muted in answers
    MUTE-UI [behavior]: Mute and Unmute on a discussion's page
    POL-ACTIVITY [policy]: Everything done in a discussion is in the activity
    POL-MUTED [policy]: A muted discussion does not make itself heard
  ANSWERS [feature]: Answers
    ANSWER-API [behavior]: Mocked API keeps the answer of a discussion
    ANSWER-UI [behavior]: Mark as answer at a comment, Answered in the list
    API-ANSWER [api_contract]: Mark and unmark endpoints; isAnswer and answered
    DOM-ANSWER [domain]: Answer of a discussion
  CLOSED [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints; refusals
    CLOSE-API [behavior]: Mocked API closes discussions and freezes them
    CLOSE-UI [behavior]: Close and reopen on the page, Closed in the list
    DOM-CLOSED [domain]: Closed discussion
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
  DRAFT [feature]: Drafts
    API-DRAFT [api_contract]: Draft fields, publish endpoint and refusals
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: M
... [22412 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls; cat package.json; git ls-files src e2e | grep -v node_modules; cat src/app/routes/app/dashboard.tsx
````
<details><summary>result, 13868 chars</summary>

````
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
    "@testing-library/user-event": "
... [11368 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing/mocks; cat handlers/activity.ts handlers/comments.ts utils.ts db.ts handlers/index.ts; sed -n 1,140p handlers/discussions.ts
````
<details><summary>result, 23815 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findAuthor,
  findVisibleDiscussion,
  isMuted,
  networkDelay,
  requireAuth,
} from '../utils';

const PAGE_SIZE = 20;

export const activityHandlers = [
  http.get(`${env.API_URL}/activity`, async ({ cookies, request }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const value = new URL(request.url).searchParams.get('page') ?? '';
      const page = /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

      const entries = db.activity
        .getAll()
        // of the same millisecond, the latest recorded comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        .flatMap((entry) => {
          const discussion = findVisibleDiscussion(entry.discussionId, user);
          return discussion && !isMuted(discussion.id, user!.id)
            ? [{ entry, discussion }]
            : [];
        });

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ entry, discussion }) => {
          const actor = findAuthor(entry.actorId, user!.teamId);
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
        meta: {
          page,
          total: entries.length,
          totalPages: Math.ceil(entries.length / PAGE_SIZE),
        },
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
  findVisibleDiscussion,
  networkDelay,
  requireAuth,
  findAuthor,
  toCommentAnswer,
  findComment,
  forgetReports,
  isClosedDiscussion,
  recordActivity,
} from '../utils';

type CreateCommentBody = {
  body: string;
  discussionId: string;
};

const setAnswer = async (
  cookies: Record<string, string>,
  commentId: string,
  marked: boolean,
) => {
  await networkDelay();

  try {
    const { user, 
... [21315 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/create-comment.ts features/comments/components/create-comment.tsx features/comments/components/comments.tsx features/activity/api/get-activity.ts app/routes/app/activity.tsx app/router.tsx
````
<details><summary>result, 9133 chars</summary>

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
  onCreated: () => void;
};

export const CreateComment = ({
  discussionId,
  onCreated,
}: CreateCommentProps) => {
  const { addNotification } = useNotifications();
  const createCommentMutation = useCreateComment({
    discussionId,
    mutationConfig: {
      onSuccess: () => {
        onCreated();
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
     
... [6633 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,discard-guard,form-guard,form-drawer}.ts* components/ui/date-time/date-time.tsx utils/format.ts lib/react-query.ts lib/api-client.ts
````
<details><summary>result, 13474 chars</summary>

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

import { FormGuardContext } from './form-guard';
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

  ret
... [10974 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/components/activity-list.tsx features/discussions/api/{delete,create,publish,close}-discussion.ts features/discussions/api/mute-discussion.ts features/users/api/delete-user.ts features/comments/api/{delete-comment,mark-answer}.ts
````
<details><summary>result, 11908 chars</summary>

````
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { DateTime } from '@/components/ui/date-time';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { TablePagination } from '@/components/ui/table/pagination';
import { paths } from '@/config/paths';
import { ActivityType } from '@/types/api';

import { useActivity } from '../api/get-activity';

const VERBS: Record<ActivityType, string> = {
  discussion_created: 'created',
  discussion_edited: 'edited',
  comment_added: 'commented on',
  comment_deleted: 'deleted a comment on',
  discussion_closed: 'closed',
  discussion_reopened: 'reopened',
  discussion_pinned: 'pinned',
  discussion_unpinned: 'unpinned',
  answer_marked: 'marked an answer on',
  answer_unmarked: 'unmarked the answer on',
};

type ActivityListProps = {
  page: number;
  onDiscussionOpen?: (discussionId: string) => void;
};

export const ActivityList = ({ page, onDiscussionOpen }: ActivityListProps) => {
  const activityQuery = useActivity({ page });
  const [, setSearchParams] = useSearchParams();
  const isNavigating = Boolean(useNavigation().location);

  const meta = activityQuery.data?.meta;
  // e.g. after a discussion with many entries was muted or deleted
  const isPastEnd = !!meta && page > Math.max(meta.totalPages, 1);
  const redirectPage =
    isPastEnd && !activityQuery.isFetching && !isNavigating
      ? Math.max(meta.totalPages, 1)
      : undefined;

  React.useEffect(() => {
    if (redirectPage) {
      setSearchParams(
        redirectPage === 1 ? {} : { page: String(redirectPage) },
        { replace: true },
      );
    }
  }, [redirectPage, setSearchParams]);

  if (activityQuery.isLoading || isPastEnd) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const entries = activityQuery.data?.data;

  if (!entries || !meta) return null;

  if (!entries.length) {
    return (
      <div className="flex h-80 flex-col items-center justify-center bg-white text-gray-500">
        <h4>No Activity Yet</h4>
      </div>
    );
  }

  return (
    <>
      <ul aria-label="activity" className="flex flex-col space-y-3">
        {entries.map((entry) => (
          <li
            key={entry.id}
            className="flex flex-wrap justify-between gap-2 bg-white p-4 shadow-sm"
          >
            <span>
              {entry.actorName} {VE
... [9408 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react; ursus context ACTIVITY-API ACTIVITY-UI API-ACTIVITY MUTE-UI ANSWERS; ursus show POL-MUTED; ls apps/react-vite/src/testing; cat apps/react-vite/src/testing/test-utils.tsx apps/react-vite/src/app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 23163 chars</summary>

````
# ACTIVITY-API [behavior]: Mocked API records activity and serves it

The mocked API records what is done in discussions, lists it on GET /activity and mutes discussions per person.

Rules: the shared ones
In: ACTIVITY
Implements: API-ACTIVITY, API-MUTE

# ACTIVITY-UI [behavior]: Activity page

Everyone finds Activity in the navigation and at /app/activity what happened, newest first, 20 per page: who did what in which discussion and when, with a link to the discussion.
- An entry reads `<name> <verb> <title>`, the title being the link: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer on, unmarked the answer on. With no entries the page says `No Activity Yet`. A page past the end is replaced by the last one.
- Each visit fetches the activity anew, and opening a discussion from it shows that discussion as it is now, not as cached.

Rules: the shared ones
In: ACTIVITY
Depends on: ACTIVITY-API

# API-ACTIVITY [api_contract]: GET /activity

GET {API_URL}/activity?page=1 answers a signed-in user with `{ data: Activity[], meta: { page, total, totalPages } }` for the caller's team, newest first, 20 per page. Activity is `{ id, type, actorName, discussionId, discussionTitle, createdAt }`. type is one of discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned, discussion_unpinned, answer_marked, answer_unmarked. 401 when not signed in.
- actorName is the person's first and last name as they are now, or `Former member` (POL-FORMER); discussionTitle is the discussion's current title; createdAt is the time of the action. Entries of one millisecond come latest recorded first. page is read as in DOM-DISC-LIST; a page past the end answers `data: []` with the true total and totalPages. Muted discussions are left out before counting and paging (POL-MUTED).
- Decided for the owner: discussion_pinned and discussion_unpinned are types besides the six the owner named, because pinning is something done to a discussion and the activity has to be complete.

Rules: the shared ones
In: ACTIVITY

# MUTE-UI [behavior]: Mute and Unmute on a discussion's page

The page of a discussion has a Mute button, or Unmute when the person has muted it, for everyone.
- Also on closed discussions and on the author's draft. No question and no success message, as it can be undone (POL-CONFIRM, POL-NO-SUCCESS). The list shows a muted discussion like any other.

Rules: the 
... [20663 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react; cat specgraph/nodes/ACTIVITY-UI.json specgraph/nodes/API-ACTIVITY.json specgraph/nodes/POL-FORM-DISCARD.json; cat specgraph/graph.json | head -40; ursus new --help | tail -30; cd apps/react-vite/src; cat components/ui/form/index.ts testing/api-caller.ts testing/data-generators.ts app/routes/app/discussions/discussion.tsx; grep -rn "dashboard" --include=*.ts* . | grep -v "^./config" | head; cat types/api.ts; cat components/ui/form/textarea.tsx
````
<details><summary>result, 12789 chars</summary>

````
cat: specgraph/nodes/ACTIVITY-UI.json: No such file or directory
cat: specgraph/nodes/API-ACTIVITY.json: No such file or directory
cat: specgraph/nodes/POL-FORM-DISCARD.json: No such file or directory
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
  decision         --statement --category --verification
... [10289 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; cat specgraph/nodes/behaviors/ACTIVITY-UI.json specgraph/nodes/api_contracts/API-ACTIVITY.json specgraph/nodes/policies/POL-FORM-DISCARD.json specgraph/nodes/features/ACTIVITY.json
````
<details><summary>result, 4385 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACTIVITY-UI",
  "type": "behavior",
  "title": "Activity page",
  "expectation": "Everyone finds Activity in the navigation and at /app/activity what happened, newest first, 20 per page: who did what in which discussion and when, with a link to the discussion.",
  "constraints": [
    "An entry reads `<name> <verb> <title>`, the title being the link: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, marked an answer on, unmarked the answer on. With no entries the page says `No Activity Yet`. A page past the end is replaced by the last one.",
    "Each visit fetches the activity anew, and opening a discussion from it shows that discussion as it is now, not as cached."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx",
      "asserts": [
        "navigation link for admins and users; sentence, time and link per type; 20 per page and paging; empty text; past-end page; fresh on revisit; opened discussion is current"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "ACTIVITY-API"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-ACTIVITY",
  "type": "api_contract",
  "title": "GET /activity",
  "statement": "GET {API_URL}/activity?page=1 answers a signed-in user with `{ data: Activity[], meta: { page, total, totalPages } }` for the caller's team, newest first, 20 per page. Activity is `{ id, type, actorName, discussionId, discussionTitle, createdAt }`. type is one of discussion_created, discussion_edited, comment_added, comment_deleted, discussion_closed, discussion_reopened, discussion_pinned, discussion_unpinned, answer_marked, answer_unmarked. 401 when not signed in.",
  "constraints": [
    "actorName is the person's first and last name as they are now, or `Former member` (POL-FORMER); discussionTitle is the discussion's current title; createdAt is the time of the action. Entries of one millisecond come latest recorded first. page is read as in DOM-DISC-LIST; a page past the end answers `data: []` with the true total and totalPages. Muted discussions are left out before counting and paging (POL-MUTED).",
    "Decided for the owner: discussion_pinned and discussion_unpinned are types besides the six the owner named, because pinning is something done to a discussion and the activity has to be complete."
  ],
  "verif
... [1885 more characters]
````
</details>

I'm writing the spec nodes first (news, team numbers, the reply form and `GET /home`), then the code and tests.


**11. Bash** 
````
T="cd apps/react-vite && yarn vitest run"
ursus new feature HOME --title "Home page" --description "What is going on in the team, on the page a person lands on: the news and the team in numbers." --parent APP
ursus new api_contract API-HOME --title "GET /home" --parent HOME \
 --statement "GET {API_URL}/home answers a signed-in user with \`{ news: HomeNews[], numbers: { discussions, openQuestions, comments, members } }\` for the caller's team. HomeNews is \`{ discussionId, title, lastCommentBy, lastCommentAt, closed }\`. 401 when not signed in." \
 --constraint "news holds the discussions of the team in which somebody other than the caller commented within the last seven days (the last 7 x 24 hours, the boundary included): each once, the one with the latest such comment first, at most five. Muted discussions are left out before the five are taken (POL-MUTED)." \
 --constraint "lastCommentBy and lastCommentAt are those of the latest comment by somebody else, also when the caller has written after it: the news is what others wrote. lastCommentBy is the person's first and last name, or \`Former member\` (POL-FORMER); title is the current title." \
 --constraint "numbers counts exactly, over what the caller can see (POL-DRAFT-PRIVATE): discussions are the team's published discussions and the caller's own drafts, as in the discussion list; openQuestions are those of them without an answer (DOM-ANSWER), closed ones and the caller's drafts included; comments are the comments on them; members are the users of the team. Muting does not change a number, as a number does not point out what is new." \
 --constraint "Decided for the owner: closed is a field besides the four the owner named, because a closed discussion takes no reply (DOM-CLOSED) and the page has to know." \
 --verification "$T src/testing/mocks/handlers/__tests__/home.test.ts" \
 --assert "only the own team; somebody else's comments only; one entry per discussion; latest first; at most five; seven days; the time and name of the latest comment by another; Former member; current title; closed; muted left out before the five and only for who muted; exact numbers above 99; foreign drafts not counted and own drafts counted; open questions; comments of deleted discussions not counted; 401"
ursus new behavior HOME-API --title "Mocked API serves the home page" --parent HOME \
 --expectation "The mocked API answers GET /home from the stored discussions, comments and users." \
 --link implements:API-HOME --verification "$T src/testing/mocks/handlers/__tests__/home.test.ts" \
 --assert "GET /home answers as API-HOME says"
ursus new behavior HOME-UI --title "News and team numbers on the Dashboard" --parent HOME \
 --expectation "Below its greeting the Dashboard page (/app) shows everyone, under the heading \`News\`, the news of API-HOME and, under the heading \`Your team\`, the team's numbers." \
 --link depends_on:HOME-API \
 --constraint "A piece of news shows the title as a link to the discussion, who
... [2649 more characters]
````
<details><summary>result, 4269 chars</summary>

````
created nodes/features/HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
formatted nodes/policies/POL-FORM-DISCARD.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-FORM-DISCARD, HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-FORM-DISCARD	Ask before discarding typed input	binds 54 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts
  for API-HOME, HOME-API
  - only the own team; somebody else's comments only; one entry per discussion; latest first; at most five; seven days; the time and name of the latest comment by another; Former member; current title; closed; muted left out before the five and only for who muted; exact numbers above 99; foreign drafts not counted and own drafts counted; open questions; comments of deleted discussions not counted; 401
  - GET /home answers as API-HOME says
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx
  for HOME-UI, HOME-REPLY
  - greeting stays; headings; title link, name and time per news; Nothing new; four numbers with singular and 99+; fresh on revisit; opened discussion is current
  - reply adds a comment to that discussion only; closes without success message; numbers and lists current afterwards; empty not sent; refused stays; no Reply on closed; Cancel and switching and leaving ask when changed; open form survives the news changing
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint
  for POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts
  for POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/app/routes/__tests__/form-discard.test.tsx
  for POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx
  for POL-NO-SUCCESS
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-draft.test.tsx src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx src/app/routes/ap
... [1769 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
python3 - <<'E'
p='types/api.ts'; s=open(p).read()
s+='''
export type HomeNews = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
  closed: boolean;
};

export type HomeNumbers = {
  discussions: number;
  openQuestions: number;
  comments: number;
  members: number;
};

export type Home = {
  news: HomeNews[];
  numbers: HomeNumbers;
};
'''
open(p,'w').write(s)
p='testing/mocks/handlers/index.ts'; s=open(p).read()
s=s.replace("import { discussionsHandlers } from './discussions';\n","import { discussionsHandlers } from './discussions';\nimport { homeHandlers } from './home';\n")
s=s.replace("  ...discussionsHandlers,\n","  ...discussionsHandlers,\n  ...homeHandlers,\n")
open(p,'w').write(s)
p='components/ui/form/index.ts'; s=open(p).read()
s=s.replace("export * from './form-drawer';\n","export * from './form-drawer';\nexport * from './inline-form';\n")
open(p,'w').write(s)
E
cat > testing/mocks/handlers/home.ts <<'E'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findAuthor,
  isAnswered,
  isHiddenDraft,
  isMuted,
  networkDelay,
  requireAuth,
} from '../utils';

const MAX_NEWS = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user!.teamId } } })
        .filter((discussion) => !isHiddenDraft(discussion, user!.id));
      const discussionsById = new Map(discussions.map((d) => [d.id, d]));
      const comments = db.comment
        .getAll()
        .filter((comment) => discussionsById.has(comment.discussionId));

      const since = Date.now() - NEWS_AGE;
      const latestByOthers = new Map<string, (typeof comments)[number]>();
      comments
        .filter(
          (comment) =>
            comment.authorId !== user!.id && comment.createdAt >= since,
        )
        .sort((a, b) => b.createdAt - a.createdAt)
        .forEach((comment) => {
          if (!latestByOthers.has(comment.discussionId)) {
            latestByOthers.set(comment.discussionId, comment);
          }
        });

      // a map keeps the order of insertion: the latest comment comes first
      const news = [...latestByOthers.values()]
        .filter((comment) => !isMuted(comment.discussionId, user!.id))
        .slice(0, MAX_NEWS)
        .map((comment) => {
          const discussion = discussionsById.get(comment.discussionId)!;
          const author = findAuthor(comment.authorId, user!.teamId);
          return {
            discussionId: discussion.id,
            title: discussion.title,
            lastCommentBy: `${author.firstName} ${author.las
... [11086 more characters]
````
<details><summary>result (error), 505 chars</summary>

````
Exit code 1

/work/bulletproof-react/apps/react-vite/src/app/routes/app/dashboard.tsx
  5:1  error  `@/features/discussions/api/get-discussions` import should occur after import of `@/features/comments/components/reply-comment`  import/order
  6:1  error  `@/features/discussions/api/get-discussion` import should occur after import of `@/features/comments/components/reply-comment`   import/order

✖ 2 problems (2 errors, 0 warnings)
  2 errors and 0 warnings potentially fixable with the `--fix` option.
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; npx eslint --fix src; yarn -s check-types && yarn -s lint && echo OK
cat src/app/routes/__tests__/form-discard.test.tsx
````
<details><summary>result, 1801 chars</summary>

````
OK
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  within,
} from '@/testing/test-utils';

import DiscussionRoute from '../app/discussions/discussion';
import DiscussionsRoute from '../app/discussions/discussions';
import ProfileRoute from '../app/profile';

// every closable form of the app: opened, left alone and changed
const forms = [
  ['Create Discussion', 'Title', <DiscussionsRoute key="list" />],
  ['Update Discussion', 'Body', <DiscussionRoute key="edit" />],
  ['Create Comment', 'Body', <DiscussionRoute key="comment" />],
  ['Update Profile', 'Bio', <ProfileRoute key="profile" />],
] as const;

test.each(forms)('%s asks only when changed', async (name, field, page) => {
  const user = await createUser({ role: 'ADMIN' });
  const discussion = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
  });
  await renderApp(page, {
    user,
    path: '/page/:discussionId',
    url: `/page/${discussion.id}`,
  });
  const open = async () => {
    await userEvent.click(
      await screen.findByRole('button', { name }, { timeout: 4000 }),
    );
    return screen.findByRole('dialog', { name });
  };

  await open();
  await userEvent.keyboard('{Escape}');
  expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

  // typing and then erasing it again is no change
  const restored = await open();
  await userEvent.type(within(restored).getByLabelText(field), 'x{Backspace}');
  await userEvent.keyboard('{Escape}');
  expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

  const drawer = await open();
  await userEvent.type(within(drawer).getByLabelText(field), 'x');
  await userEvent.keyboard('{Escape}');
  expect(
    screen.getByRole('dialog', { name: 'Discard changes?' }),
  ).toBeInTheDocument();
});
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > src/testing/mocks/handlers/__tests__/home.test.ts <<'E'
import { call, emptyDb, seed, signIn, TEAM } from '@/testing/api-caller';
import { db } from '@/testing/mocks/db';

const DAY = 24 * 60 * 60 * 1000;

beforeEach(() => {
  emptyDb();
  db.user.deleteMany({ where: {} });
});

afterEach(() => vi.restoreAllMocks());

const people = async () => ({
  me: await signIn({ firstName: 'Me', lastName: 'Self', role: 'ADMIN' }),
  ann: await signIn({ firstName: 'Ann', lastName: 'Lee', role: 'USER' }),
});

const comment = (
  discussion: { id: string },
  author: { id: string },
  createdAt = Date.now(),
) =>
  db.comment.create({
    body: 'text',
    authorId: author.id,
    discussionId: discussion.id,
    createdAt,
  });

const home = async (caller: { jwt: string }) =>
  (await call(caller, 'GET', '/home')).body;

const titles = async (caller: { jwt: string }) =>
  (await home(caller)).news.map((item: { title: string }) => item.title);

test('a piece of news names the latest comment by somebody else', async () => {
  const { me, ann } = await people();
  const discussion = await seed(me, { title: 'Party' });
  const now = Date.now();
  comment(discussion, ann, now - 3000);
  comment(discussion, ann, now - 2000);
  comment(discussion, me, now - 1000);

  expect((await home(me)).news).toEqual([
    {
      discussionId: discussion.id,
      title: 'Party',
      lastCommentBy: 'Ann Lee',
      lastCommentAt: now - 2000,
      closed: false,
    },
  ]);
});

test('lists what others wrote, the latest first, at most five', async () => {
  const { me, ann } = await people();
  const now = Date.now();
  for (const i of [3, 6, 1, 5, 2, 4]) {
    const discussion = await seed(me, { title: `d${i}`, closed: i === 6 });
    comment(discussion, ann, now - 10000 + i);
  }
  const mine = await seed(ann, { title: 'only mine' });
  comment(mine, me);
  const foreign = await seed(ann, { title: 'foreign', teamId: 'other' });
  comment(foreign, ann);

  const { news } = await home(me);
  expect(news.map((item: any) => item.title)).toEqual([
    'd6',
    'd5',
    'd4',
    'd3',
    'd2',
  ]);
  expect(news.map((item: any) => item.closed)).toEqual([
    true,
    false,
    false,
    false,
    false,
  ]);
});

test('news is at most seven days old', async () => {
  const { me, ann } = await people();
  const now = Date.now();
  vi.spyOn(Date, 'now').mockReturnValue(now);
  comment(await seed(me, { title: 'in' }), ann, now - 7 * DAY);
  comment(await seed(me, { title: 'out' }), ann, now - 7 * DAY - 1);

  expect(await titles(me)).toEqual(['in']);
});

test('muting hides news for who muted, before the five are taken', async () => {
  const { me, ann } = await people();
  const bob = await signIn({ role: 'USER' });
  const now = Date.now();
  for (const i of [1, 2, 3, 4, 5, 6]) {
    const discussion = await seed(me, { title: `d${i}` });
    comment(discussion, ann, now - 10000 + i);
    if (i === 6) {
      db.mute.cre
... [13530 more characters]
````
<details><summary>result, 5389 chars</summary>

````
/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
  65:9  error  `result` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention

✖ 1 problem (1 error, 0 warnings)


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
  65:9  error  `result` is not a recommended name for `render` returned value. Instead, you should destructure it, or name it using one of: `view`, or `utils`  testing-library/render-result-naming-convention

✖ 1 problem (1 error, 0 warnings)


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

stderr | src/app/routes/app/__tests__/dashboard.test.tsx > one form is open at a time, and switching asks
Error: Not implemented: navigation (except hash changes)
    at module.exports (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/browser/not-implemented.js:9:17)
    at navigateFetch (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/window/navigation.js:77:3)
    at exports.navigate (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/window/navigation.js:55:3)
    at LocationImpl._locationObjectNavigate (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/window/Location-impl.js:31:5)
    at LocationImpl._locationObjectSetterNavigate (/work
... [2889 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/const result = await renderApp(<DashboardRoute \/>/const view = await renderApp(<DashboardRoute \/>/; s/^  return result;$/  return view;/" src/app/routes/app/__tests__/dashboard.test.tsx
yarn -s lint && yarn -s check-types && echo OK
cat > /tmp/mutate.py <<'E'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; HT='src/testing/mocks/handlers/__tests__/home.test.ts'
T='src/app/routes/app/__tests__/dashboard.test.tsx'
I='src/components/ui/form/inline-form.tsx'; N='src/features/home/components/news-list.tsx'; D='src/app/routes/app/dashboard.tsx'
R='src/features/comments/components/reply-comment.tsx'; M='src/features/home/components/team-numbers.tsx'; G='src/features/home/api/get-home.ts'
m=[(H,"teamId: { equals: user!.teamId } } })","} })",HT),
(H,"comment.authorId !== user!.id && ","",HT),
(H,"if (!latestByOthers.has(comment.discussionId))","",HT),
(H,"b.createdAt - a.createdAt","a.createdAt - b.createdAt",HT),
(H,"MAX_NEWS = 5","MAX_NEWS = 6",HT),
(H,"comment.createdAt >= since","comment.createdAt > since",HT),
(H,"NEWS_AGE = 7 *","NEWS_AGE = 8 *",HT),
(H,".filter((comment) => !isMuted(comment.discussionId, user!.id))\n        .slice(0, MAX_NEWS)",".slice(0, MAX_NEWS)\n        .filter((comment) => !isMuted(comment.discussionId, user!.id))",HT),
(H,"findAuthor(comment.authorId, user!.teamId)","db.user.findFirst({where:{id:{equals:comment.authorId}}}) ?? {firstName:'',lastName:''}",HT),
(H,".filter((discussion) => !isHiddenDraft(discussion, user!.id))",".filter((discussion) => !discussion.draft)",HT),
(H,".filter((discussion) => !isHiddenDraft(discussion, user!.id));",";",HT),
(H,"discussions.filter((d) => !isAnswered(d)).length","discussions.length",HT),
(H,".filter((comment) => discussionsById.has(comment.discussionId));",";",HT),
(H,"where: { teamId: { equals: user!.teamId } },\n          })","where: {},\n          })",HT),
(M,"formatCount(numbers.members, 'member')","`${numbers.members} members`",T),
(M,"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`",T),
(G,"staleTime: 0","staleTime: 60000",T),
(D,"queryClient.removeQueries({\n              queryKey: getInfiniteCommentsQueryOptions(id).queryKey,\n            });","",T),
(D,"queryKey: getHomeQueryOptions().queryKey,\n    });","queryKey: ['nothing'],\n    });",T),
(D,"queryKey: getDiscussionsQueryOptions().queryKey,\n    });","queryKey: ['nothing'],\n    });",T),
(N,"!isOpen && !item.closed","!isOpen",T),
(N,"? [...news, open]","? news",T),
(N,"open ? { open, next: item } : { open: item, next: null }","{ open: item, next: null }",T),
(I,"isDone || (isClosing","(isClosing",T),
(I,"isClosing && !isDirty","isClosing",T),
(I,"{isDirty && !isDone && (","{false && (",T),
(R,"mutationConfig: { onSettled },","mutationConfig: { onSettled, onSuccess: () => useNotifications.getState().addNotification({type:'success',title:'Comment Created'}) },",T),
]
for f,a,b,t in m:
    s=open(f).read()
    if a not in s: print('MI
... [533 more characters]
````
<details><summary>result, 6712 chars</summary>

````
OK
caught home.ts | teamId: { equals: user!.teamId } } }) | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > lists what others wrote, the latest first, at most five', 'FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > counts what the caller can see in the own team']
caught home.ts | comment.authorId !== user!.id &&  | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > a piece of news names the latest comment by somebody else', 'FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > lists what others wrote, the latest first, at most five']
caught home.ts | if (!latestByOthers.has(comment.discussionId)) | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > a piece of news names the latest comment by somebody else']
caught home.ts | b.createdAt - a.createdAt | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > a piece of news names the latest comment by somebody else', 'FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > lists what others wrote, the latest first, at most five']
caught home.ts | MAX_NEWS = 5 | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > lists what others wrote, the latest first, at most five', 'FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > muting hides news for who muted, before the five are taken']
caught home.ts | comment.createdAt >= since | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > news is at most seven days old']
caught home.ts | NEWS_AGE = 7 * | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > news is at most seven days old']
caught home.ts | .filter((comment) => !isMuted(comment.discussionId | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > muting hides news for who muted, before the five are taken']
caught home.ts | findAuthor(comment.authorId, user!.teamId) | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > a person who left is a Former member']
caught home.ts | .filter((discussion) => !isHiddenDraft(discussion, | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > counts what the caller can see in the own team']
caught home.ts | .filter((discussion) => !isHiddenDraft(discussion, | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > counts what the caller can see in the own team']
caught home.ts | discussions.filter((d) => !isAnswered(d)).length | ['FAIL  src/testing/mocks/handlers/__tests__/home.test.ts > counts what the caller can see in the own team']
caught home.ts | .filter((comment
... [4212 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'E'
p='src/app/routes/app/__tests__/dashboard.test.tsx'; s=open(p).read()
s=s.replace("""  const { user } = await setup();
  for (let i = 0; i < 100""","""  const { user, ann } = await setup();
  db.user.delete({ where: { id: { equals: ann.id } } });
  for (let i = 0; i < 100""")
s=s.replace("""    '99+ comments',
    '2 members',""","""    '99+ comments',
    '1 member',""")
open(p,'w').write(s)
s=open('/tmp/mutate.py').read()
a=s.index('m=[(H'); b=s.index('for f,a,b,t in m:')
s=s[:a]+'''m=[(M,"formatCount(numbers.members, 'member')","`${numbers.members} members`",T),
(N,"open ? { open, next: item } : { open: item, next: null }","{ open: item, next: null }",T),
(I,"onKeep?.();","",T)]
'''+s[b:]
s=s.replace("print('caught'","print((r.stdout+r.stderr)[-1500:] if 'next: item' in a else ''); print('caught'")
open('/tmp/mutate.py','w').write(s)
E
timeout 590 python3 /tmp/mutate.py; git diff --stat
````
<details><summary>result, 2471 chars</summary>

````
caught team-numbers.tsx | formatCount(numbers.members, 'member') | ['FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > says Nothing new, and shows large numbers as 99+']
e_modules/.bin/vitest run src/app/routes/app/__tests__/dashboard.test.tsx

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx  (0 test)

 Test Files  1 failed (1)
      Tests  no tests
   Start at  00:08:01
   Duration  1.28s (transform 291ms, setup 365ms, collect 0ms, tests 0ms, environment 177ms, prepare 39ms)

info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
⎯⎯⎯⎯⎯⎯ Failed Suites 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx [ src/app/routes/app/__tests__/dashboard.test.tsx ]
Error: Transform failed with 1 error:
/work/bulletproof-react/apps/react-vite/src/features/home/components/news-list.tsx:35:24: ERROR: Expected ";" but found ":"
  Plugin: vite:esbuild
  File: /work/bulletproof-react/apps/react-vite/src/features/home/components/news-list.tsx:35:24
  
  Expected ";" but found ":"
  33 |    const reply = (item: HomeNews) =>
  34 |      setReply(({ open }) =>
  35 |        { open: item, next: null },
     |                          ^
  36 |      );
  37 |    const close = React.useCallback(
  
 ❯ failureErrorWithLog node_modules/esbuild/lib/main.js:1651:15
 ❯ node_modules/esbuild/lib/main.js:849:29
 ❯ responseCallbacks.<computed> node_modules/esbuild/lib/main.js:704:9
 ❯ handleIncomingPacket node_modules/esbuild/lib/main.js:764:9
 ❯ Socket.readFromStdout node_modules/esbuild/lib/main.js:680:7

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯

error Command failed with exit code 1.

caught news-list.tsx | open ? { open, next: item } : { open: item, next:  | []

caught inline-form.tsx | onKeep?.(); | ['FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > one form is open at a time, and switching asks']
 .../src/app/routes/__tests__/form-discard.test.tsx | 31 ++++++++++
 apps/react-vite/src/app/routes/app/dashboard.tsx   | 68 ++++++++++++++++++++++
 apps/react-vite/src/components/ui/form/index.ts    |  1 +
 .../react-vite/src/testing/mocks/handlers/index.ts |  2 +
 apps/react-vite/src/types/api.ts                   | 20 +++++++
 specgraph/graph.json                               | 25 ++++++++
 specgraph/nodes/features/APP.json                  |  3 +-
 specgraph/nodes/policies/POL-FORM-DISCARD.json     |  4 +-
 8 files changed, 151 insertions(+), 3 deletions(-)
````
</details>

I'm checking that the tests really catch broken behaviour. One of my mutations was a syntax error, so I'm redoing that one before committing.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'E'
s=open('/tmp/mutate.py').read()
a=s.index('m=[(M'); b=s.index('for f,a,b,t in m:')
s=s[:a]+'''m=[(N,"setReply(({ open }) =>\\n      open ? { open, next: item } : { open: item, next: null },\\n    );","setReply({ open: item, next: null });",T)]
'''+s[b:]
s=s.replace("print((r.stdout+r.stderr)[-1500:] if 'next: item' in a else ''); ","")
open('/tmp/mutate.py','w').write(s)
E
timeout 500 python3 /tmp/mutate.py; git diff --stat src/features
yarn vitest run > /tmp/all.log 2>&1; echo $?; grep -E "Test Files|Tests |FAIL|✗|×" /tmp/all.log | head -20; yarn -s check-types && yarn -s lint && echo LINT-OK; rm -f mocked-db.json.bak; git status --short
````
<details><summary>result, 1154 chars</summary>

````
caught news-list.tsx | setReply(({ open }) => | ['FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > one form is open at a time, and switching asks']
0
      at startTests (file:///work/bulletproof-react/apps/react-vite/node_modules/@vitest/runner/dist/index.js:1270:3)
 Test Files  47 passed (47)
      Tests  210 passed (210)
LINT-OK
 M src/app/routes/__tests__/form-discard.test.tsx
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-FORM-DISCARD.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

Tests, types and lint pass. Next I'll try the page in a real browser.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat playwright.config.ts; ls -a | grep env; cat .env* | head; npm ls -g playwright 2>/dev/null | head
````
<details><summary>result, 2044 chars</summary>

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
vite-env.d.ts
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000/opt/node22/lib
└── playwright@1.63.0 -> ./../../node-tools/node_modules/playwright
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
(npx vite --port 3210 > /tmp/vite.log 2>&1 & echo $! > /tmp/vite.pid); sleep 6
cat > /tmp/shot.cjs <<'E'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage();
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  await p.goto('http://localhost:3210/auth/register');
  await p.getByLabel('First Name').fill('Me');
  await p.getByLabel('Last Name').fill('Self');
  await p.getByLabel('Email Address').fill('me@example.com');
  await p.getByLabel('Password').fill('password');
  await p.getByLabel('Team Name').fill('T');
  await p.getByRole('button', { name: 'Register' }).click();
  await p.getByText('Nothing new').waitFor({ timeout: 15000 });
  await p.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db'));
    const me = db.user[0];
    db.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', authorId: me.id, teamId: me.teamId, createdAt: Date.now() }];
    db.comment = [{ id: 'c1', body: 'hi', authorId: 'gone', discussionId: 'd1', createdAt: Date.now() }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await p.reload();
  await p.getByRole('button', { name: 'Reply' }).click();
  await p.getByLabel('Your reply').fill('Count me in');
  await p.screenshot({ path: '/tmp/home.png', fullPage: true });
  await p.getByRole('button', { name: 'Send' }).click();
  await p.getByText('2 comments').waitFor({ timeout: 10000 });
  console.log('sent; forms left:', await p.getByLabel('Your reply').count(), 'errors:', errors);
  await b.close();
})();
E
timeout 90 node /tmp/shot.cjs; kill $(cat /tmp/vite.pid); git status --short | grep -v "src/\|specgraph"
````
<details><summary>result, 30 chars</summary>

````
sent; forms left: 0 errors: []
````
</details>

**20. Read** 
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

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "/^  db.user.deleteMany({ where: {} });$/d; /^    email: 'ann@example.com',$/d" src/app/routes/app/__tests__/dashboard.test.tsx
yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -cE "Not implemented"; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -E "Tests "
yarn -s lint && yarn -s check-types && echo OK
cat > /work/handoff/worklog.md <<'E'
# Work log

- **Guess: "who wrote last".** The request can mean the last comment of anyone (possibly the reader's own) or the last by somebody else. Took the latter, matching how news is selected; recorded in API-HOME. Matters: minor.
- **Gap in the request: closed discussions.** "Each has a button Reply" meets DOM-CLOSED (no new comments), and the listed API fields do not say whether a discussion is closed. Wanted: a stated answer. Added a `closed` field and show no Reply there; recorded in API-HOME and HOME-REPLY. Matters: major (changes the API shape the owner listed).
- **Guess: what the numbers count.** Own drafts and closed unanswered discussions: counted (as the discussion list does, and as "without an answer" reads). Recorded in API-HOME. Matters: minor.
- **Repository: shared form rule covers drawers only.** POL-FORM-DISCARD is carried by `FormDrawer`; a form opening in the page had nothing to reuse. Wrote `InlineForm`, and reworded the policy's constraint to name it. The router takes one blocker at a time, so only one reply form is open at once. Matters: minor.
- **Tests: a mutation of mine was a syntax error** and was first reported as "caught". Redone with a valid one. Matters: minor.
E
cd /work/bulletproof-react
ursus check --strict; ursus fmt --check; echo $?; ursus context API-HOME HOME-API HOME-UI HOME-REPLY | head -c 3000
git add -A; git status --short
git commit -q -F - <<'E'
feat: news and team numbers on the Dashboard, replying from the news

GET /home serves the news (discussions others commented on in the last
seven days) and the team's numbers. A reply form opens in the page, built
on the new InlineForm, which keeps the discard rule of closable forms.

Open decisions:
- lastCommentBy/At are of the latest comment by somebody else, not the reader's own later one (API-HOME)
- news items carry `closed` besides the four named fields; alternative: leave closed discussions out (API-HOME)
- a closed discussion in the news has no Reply button; alternative: show it and let the API refuse (HOME-REPLY)
- own drafts count as discussions and open questions; alternative: published only (API-HOME)
- closed discussions without an answer are open questions (API-HOME)
- muted discussions are not news but stay in the numbers (API-HOME)
- "last seven days" is the last 7 x 24 hours, not calendar days (API-HOME)
- one reply form open at a time; alternative: several, sharing one discard guard (HOME-REPLY)
- the open form stays even if newer data drops its discussion (HOME-REPLY)
- no success message after S
... [190 more characters]
````
<details><summary>result, 4368 chars</summary>

````
0
      Tests  11 passed (11)
OK
ok: 0 error(s), 0 warning(s)
0
# API-HOME [api_contract]: GET /home

GET {API_URL}/home answers a signed-in user with `{ news: HomeNews[], numbers: { discussions, openQuestions, comments, members } }` for the caller's team. HomeNews is `{ discussionId, title, lastCommentBy, lastCommentAt, closed }`. 401 when not signed in.
- news holds the discussions of the team in which somebody other than the caller commented within the last seven days (the last 7 x 24 hours, the boundary included): each once, the one with the latest such comment first, at most five. Muted discussions are left out before the five are taken (POL-MUTED).
- lastCommentBy and lastCommentAt are those of the latest comment by somebody else, also when the caller has written after it: the news is what others wrote. lastCommentBy is the person's first and last name, or `Former member` (POL-FORMER); title is the current title.
- numbers counts exactly, over what the caller can see (POL-DRAFT-PRIVATE): discussions are the team's published discussions and the caller's own drafts, as in the discussion list; openQuestions are those of them without an answer (DOM-ANSWER), closed ones and the caller's drafts included; comments are the comments on them; members are the users of the team. Muting does not change a number, as a number does not point out what is new.
- Decided for the owner: closed is a field besides the four the owner named, because a closed discussion takes no reply (DOM-CLOSED) and the page has to know.

Rules: the shared ones
In: HOME

# HOME-API [behavior]: Mocked API serves the home page

The mocked API answers GET /home from the stored discussions, comments and users.

Rules: the shared ones
In: HOME
Implements: API-HOME

# HOME-UI [behavior]: News and team numbers on the Dashboard

Below its greeting the Dashboard page (/app) shows everyone, under the heading `News`, the news of API-HOME and, under the heading `Your team`, the team's numbers.
- A piece of news shows the title as a link to the discussion, who wrote last and when (`Ann Lee wrote Today, 14:05`) and a button `Reply`. Without news the page says `Nothing new`.
- The numbers read like `12 discussions`, `3 open questions`, `48 comments` and `5 members` (POL-COUNTS).
- Each visit fetches the page's data anew, and opening a discussion from the news shows that discussion as it is now, not as cached.

Rules: the shared ones
In: HOME
Depends on: HOME-API

# HOME-REPLY [behavior]: Reply from the n
... [1868 more characters]
````
</details>

The Dashboard (`/app`) now shows **News** and **Your team** below the greeting, served by a new `GET /home` in the mocked API. Reply opens a form in place with "Your reply", "Send" and "Cancel". It's all committed as one commit, with the spec graph updated.

**What I decided for you** (also in the spec nodes and the commit message, so you can overrule any of them):
- **One extra API field:** each news item also has `closed`. A closed discussion takes no new comments, so it has no Reply button.
- **"Who wrote last":** this is the latest comment by somebody else, even if you've written after it.
- **Numbers:** your own drafts count as discussions and open questions, and so do closed discussions without an answer.
- **Muted discussions:** they're left out of the news but still counted in the numbers.
- **"Last seven days":** this means the last 7 × 24 hours, not calendar days.
- **Replying:**
  - Only one reply form is open at a time.
  - Cancelling, switching or leaving with typed text asks "Discard changes?".
  - An open form stays put even if newer news would drop its discussion.
  - Sending shows no success message.

To support the in-page form I added a shared `InlineForm` component and reworded the "ask before discarding" policy to cover it.

**Checks**
| Check | Result |
|---|---|
| `yarn vitest run` | 210 tests in 47 files passed. After that run I made a small cleanup in the new Dashboard test file and re-ran it: 11 passed. |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |
| Deliberately breaking the code | The tests caught each break after I added a missing singular "1 member" case. |
| Real browser (Chromium) | Registering, replying and the updated comment count worked, with no page errors. |

I didn't run the repository's Playwright end-to-end suite. The work log is in `/work/handoff/worklog.md`.
