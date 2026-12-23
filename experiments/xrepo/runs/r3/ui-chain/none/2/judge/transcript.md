# a26d3a / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; ls . start; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/bulletproof-react; git status --short; git log --oneline|head
````
<details><summary>result, 12299 chars</summary>

````
# Drafts

People want to prepare a discussion before the team sees it (`apps/react-vite`). There is no real backend in this repository, so the mocked API has to learn the same things.

**Saving.** The "Create Discussion" form gets a second button "Save as draft" next to "Submit". In the list, a draft has the word "Draft" in its row; on its page there is a "Publish" button. A published discussion counts as created at the moment of publishing. There is no way back to a draft. Drafts can be edited and deleted like other discussions, but neither pinned nor commented on.

In the API: `POST /discussions` takes `draft: true`, `PUT /discussions/:id/publish` publishes, and discussions have a field `draft` in all answers. Pinning a draft or commenting on it gives 400.

**Private.** People write drafts about delicate matters. Until it is published, nobody but its author may learn that a draft exists, admins included: not through its title, not through a number that includes it, not in any other way. Whoever tries its address gets the same answer as for a discussion that doesn't exist.

**Lost text.** We had complaints about text that was gone after a wrong click. From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first, in a dialog "Discard changes?" with the buttons "Discard" and "Keep editing". A form without changes closes at once, and so does one that was sent. This goes for every form in the app that can be closed.

**Messages.** The messages in the corner that something has worked ("Discussion Created") annoy people, because they can see it anyway. Leave the ones that are there, but whatever we add from now on goes without. Messages about errors are fine.
# Closed discussions, and people who left

All of this concerns `apps/react-vite` including its mocked API.

**Closing.** Admins can close a discussion on its page with "Close discussion", and open it again with "Reopen discussion". In the list, a closed one has the word "Closed" in its row. In the API: `PUT` and `DELETE /discussions/:id/close`, and `closed` in all answers.

A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. The API refuses that with 409 and the message `Discussion is closed`, and the app doesn't offer it in the first place. Deleting the whole discussion and pinning it are still pos
... [9799 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments}.ts testing/mocks/utils.ts
````
<details><summary>result, 27140 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findVisibleDiscussion,
  isVisibleTo,
  findAuthor,
  presentDiscussion,
  mutedDiscussionIds,
  recordActivity,
  closedRefusal,
  answeredDiscussionIds,
  deleteReportsOfComment,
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

const discussionNotFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return discussionNotFound();
    }
    if (pinned && discussion.draft) {
      return HttpResponse.json(
        { message: 'Drafts cannot be pinned' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(presentDiscussion(discussion, user));
    }
    if (
      pinned &&
      db.discussion.count({
        where: {
          teamId: {
            equals: user.teamId,
          },
          pinned: {
      
... [24640 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{activity,home,reports,users,index}.ts testing/mocks/db.ts testing/mocks/index.ts types/api.ts; ls testing/mocks/handlers
````
<details><summary>result, 18652 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findAuthor,
  isVisibleTo,
  mutedDiscussionIds,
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

      const value = Number(new URL(request.url).searchParams.get('page'));
      const page = Number.isInteger(value) && value > 0 ? value : 1;

      const muted = mutedDiscussionIds(user!.id);
      // the team's discussions this user wants to hear from, by id
      const titles = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user!.teamId } } })
          .filter((d) => isVisibleTo(d, user) && !muted.has(d.id))
          .map((d) => [d.id, d.title]),
      );

      // filtered before counting, so that pages stay full
      const matches = db.activity
        .getAll()
        .filter((entry) => titles.has(entry.discussionId))
        // of two entries of the same millisecond the later one comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = matches
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const actor = findAuthor(actorId, user!.teamId);
          return {
            id,
            type,
            actorName: `${actor.firstName} ${actor.lastName}`,
            discussionId,
            discussionTitle: titles.get(discussionId)!,
            createdAt,
          };
        });

      return HttpResponse.json({
        data,
        meta: {
          page,
          total: matches.length,
          totalPages: Math.ceil(matches.length / PAGE_SIZE),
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

import { db } from '../db';
import {
  answeredDiscussionIds,
  findAuthor,
  mutedDiscussionIds,
  networkDelay,
  requireAuth,
} from '../utils';

const NEWS_SIZE = 5;
const NEWS_PERIOD = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  htt
... [16152 more characters]
````
</details>

**4. Bash** 
````
cat utils/format.ts features/comments/components/*.tsx features/home/components/*.tsx features/home/api/*.ts features/reports/components/*.tsx features/reports/api/*.ts
````
<details><summary>result, 26493 chars</summary>

````
import { default as dayjs } from 'dayjs';

export const formatDate = (date: number) => {
  const value = dayjs(date);
  const time = value.format('HH:mm');
  if (value.isSame(dayjs(), 'day')) return `Today, ${time}`;
  if (value.isSame(dayjs().subtract(1, 'day'), 'day')) {
    return `Yesterday, ${time}`;
  }
  return value.format('D MMM YYYY, HH:mm');
};

// every number of things the app shows goes through here: above 99 it is "99+"
export const formatCount = (count: number, noun: string) =>
  `${count > 99 ? '99+' : count} ${noun}${count === 1 ? '' : 's'}`;
import { Check, X } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { useNotifications } from '@/components/ui/notifications';

import { useMarkAnswer } from '../api/mark-answer';
import { useUnmarkAnswer } from '../api/unmark-answer';

type AnswerCommentProps = {
  id: string;
  discussionId: string;
  isAnswer: boolean;
  onChanged?: () => void;
};

export const AnswerComment = ({
  id,
  discussionId,
  isAnswer,
  onChanged,
}: AnswerCommentProps) => {
  const { addNotification } = useNotifications();
  const notify = (title: string) => () => {
    addNotification({ type: 'success', title });
    onChanged?.();
  };
  const markMutation = useMarkAnswer({
    discussionId,
    mutationConfig: { onSuccess: notify('Answer Marked') },
  });
  const unmarkMutation = useUnmarkAnswer({
    discussionId,
    mutationConfig: { onSuccess: notify('Answer Unmarked') },
  });

  const mutation = isAnswer ? unmarkMutation : markMutation;
  const label = isAnswer ? 'Unmark answer' : 'Mark as answer';
  const Icon = isAnswer ? X : Check;

  return (
    <Button
      type="button"
      size="sm"
      variant="outline"
      icon={<Icon className="size-4" />}
      // keeps the name while the spinner adds its own text
      aria-label={label}
      isLoading={mutation.isPending}
      disabled={mutation.isPending}
      onClick={() => mutation.mutate({ commentId: id })}
    >
      {label}
    </Button>
  );
};
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { AnswerComment } from './answe
... [23993 more characters]
````
</details>

**5. Bash** 
````
cat components/ui/form/{form,form-drawer,form-session,leave-guard,discard-dialog}.ts* components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx app/routes/app/{dashboard,users,reports,activity}.tsx app/routes/app/discussions/discussion.tsx; cat lib/{auth.tsx,authorization.tsx,react-query.ts}
````
<details><summary>result, 29174 chars</summary>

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

import { FormSessionContext } from './form-session';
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

 
... [26674 more characters]
````
</details>

**6. Bash** 
````
cat features/discussions/components/*.tsx features/activity/components/*.tsx features/users/components/*.tsx features/discussions/api/{get-discussions,mute-discussion,create-discussion,publish-discussion,close-discussion,update-discussion,delete-discussion}.ts features/comments/api/{create-comment,delete-comment,get-comments,mark-answer}.ts features/users/api/delete-user.ts features/activity/api/*.ts
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (44.2KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/50fdbdf0-7236-4a20-8527-87c5ea3a1b46/tool-results/bxv8jeik5.txt

Preview (start and end):
import { Lock, LockOpen } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { useCloseDiscussion } from '../api/close-discussion';
import { useReopenDiscussion } from '../api/reopen-discussion';

type CloseDiscussionProps = {
  id: string;
  closed: boolean;
};

export const CloseDiscussion = ({ id, closed }: CloseDiscussionProps) => {
[… 42.3KB omitted …]
};

export const deleteUser = ({ userId }: DeleteUserDTO) => {
  return api.delete(`/users/${userId}`);
};

type UseDeleteUserOptions = {
  mutationConfig?: MutationConfig<typeof deleteUser>;
};

export const useDeleteUser = ({
  mutationConfig,
}: UseDeleteUserOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getUsersQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteUser,
  });
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({ page = 1 }: { page?: number } = {}): Promise<{
  data: Activity[];
  meta: Meta;
}> => {
  return api.get(`/activity`, { params: { page } });
};

export const getActivityQueryOptions = ({
  page = 1,
}: { page?: number } = {}) => {
  return queryOptions({
    queryKey: ['activity', { page }],
    queryFn: () => getActivity({ page }),
  });
};

type UseActivityOptions = {
  page?: number;
  queryConfig?: QueryConfig<typeof getActivityQueryOptions>;
};

export const useActivity = ({ page, queryConfig }: UseActivityOptions = {}) => {
  return useQuery({
    ...getActivityQueryOptions({ page }),
    ...queryConfig,
  });
};
</persisted-output>
````
</details>

**7. Bash** 
````
grep -rnE "addNotification|formatDate|formatCount|toLocale|createdAt\b.*<|\.total\b|type: 'success'|<Form\b|<FormDrawer|<Drawer\b|<Dialog\b" --include=*.tsx --include=*.ts app components features lib | grep -v __tests__; cat app/routes/app/discussions/discussions.tsx components/ui/table/table.tsx components/layouts/dashboard-layout.tsx; grep -rn "" app/router.tsx | head -80
````
<details><summary>result, 23503 chars</summary>

````
components/layouts/dashboard-layout.tsx:144:          <Drawer>
components/ui/form/form-drawer.tsx:80:    <Drawer
components/ui/form/form.stories.tsx:14:    <Form
components/ui/form/form.stories.tsx:74:    <FormDrawer
components/ui/form/discard-dialog.tsx:28:    <Dialog open={isOpen} onOpenChange={(open) => !open && onKeepEditing()}>
components/ui/drawer/drawer.stories.tsx:29:    <Drawer
components/ui/dialog/dialog.stories.tsx:22:    <Dialog
components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx:46:    <Dialog
components/ui/notifications/notification.stories.tsx:33:      type: 'success',
components/ui/notifications/notifications-store.ts:13:  addNotification: (notification: Omit<Notification, 'id'>) => void;
components/ui/notifications/notifications-store.ts:19:  addNotification: (notification) =>
features/auth/components/register-form.tsx:29:      <Form
features/auth/components/login-form.tsx:21:      <Form
features/comments/components/comments-list.tsx:9:import { formatDate } from '@/utils/format';
features/comments/components/comments-list.tsx:81:                      {formatDate(comment.createdAt)}
features/comments/components/reply-comment.tsx:24:  const { addNotification } = useNotifications();
features/comments/components/reply-comment.tsx:29:        addNotification({
features/comments/components/reply-comment.tsx:30:          type: 'success',
features/comments/components/reply-comment.tsx:46:      <Form
features/comments/components/report-comment.tsx:13:  const { addNotification } = useNotifications();
features/comments/components/report-comment.tsx:17:        addNotification({ type: 'success', title: 'Report Sent' });
features/comments/components/report-comment.tsx:25:    <FormDrawer
features/comments/components/report-comment.tsx:45:      <Form
features/comments/components/delete-comment.tsx:20:  const { addNotification } = useNotifications();
features/comments/components/delete-comment.tsx:25:        addNotification({
features/comments/components/delete-comment.tsx:26:          type: 'success',
features/comments/components/create-comment.tsx:21:  const { addNotification } = useNotifications();
features/comments/components/create-comment.tsx:26:        addNotification({
features/comments/components/create-comment.tsx:27:          type: 'success',
features/comments/components/create-comment.tsx:36:    <FormDrawer
features/comments/components/create-comment.tsx:56:      <Form
features/comments/components/answer-comment.tsx:22:  const { add
... [21003 more characters]
````
</details>

**8. Bash** 
````
cat features/discussions/components/{discussion-view,discussions-list,create-discussion,update-discussion,mute-discussion,publish-discussion,close-discussion,pin-discussion,delete-discussion}.tsx
````
<details><summary>result, 20323 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { CloseDiscussion } from '../components/close-discussion';
import { MuteDiscussion } from '../components/mute-discussion';
import { PublishDiscussion } from '../components/publish-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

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
        <span className="ml-2 rounded-md bg-secondary px-2 py-0.5 text-xs font-medium text-secondary-foreground">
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
import { Spinner } from '@/compo
... [17823 more characters]
````
</details>

**9. Bash** 
````
cat features/discussions/api/{mute-discussion,create-discussion,publish-discussion,update-discussion,delete-discussion}.ts features/comments/api/{create-comment,delete-comment,get-comments,mark-answer,report-comment}.ts features/activity/components/*.tsx features/users/components/{delete-user,users-list,update-profile}.tsx app/routes/app/{profile,root}.tsx; grep -n "" lib/api-client.ts | head -50
````
<details><summary>result, 21783 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const muteDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/mute`);
};

type UseMuteDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof muteDiscussion>;
};

export const useMuteDiscussion = ({
  mutationConfig,
}: UseMuteDiscussionOptions = {}) => {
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
    mutationFn: muteDiscussion,
  });
};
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
  data: CreateDiscussionInput & { draft?: boolean };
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
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

expo
... [19283 more characters]
````
</details>

**10. Bash** 
````
cd /work/review/start/apps/react-vite/src; grep -rn "title: '\(Discussion\|Comment\|User\|Profile\)\|notify('" features; grep -n "author:\|authorId" testing/mocks/handlers/discussions.ts; ls /work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__; cat /work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx | head -60; cat /work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx
````
<details><summary>result, 6232 chars</summary>

````
features/comments/components/delete-comment.tsx:22:          title: 'Comment Deleted',
features/comments/components/create-comment.tsx:24:          title: 'Comment Created',
features/discussions/components/update-discussion.tsx:26:          title: 'Discussion Updated',
features/discussions/components/delete-discussion.tsx:21:          title: 'Discussion Deleted',
features/discussions/components/create-discussion.tsx:20:          title: 'Discussion Created',
features/discussions/components/pin-discussion.tsx:19:    mutationConfig: { onSuccess: notify('Discussion Pinned') },
features/discussions/components/pin-discussion.tsx:22:    mutationConfig: { onSuccess: notify('Discussion Unpinned') },
features/users/components/delete-user.tsx:20:          title: 'User Deleted',
features/users/components/update-profile.tsx:21:          title: 'Profile Updated',
52:const findAuthor = (authorId: string) => {
56:        equals: authorId,
158:        .map(({ authorId, ...discussion }) => ({
160:          author: findAuthor(authorId),
209:          author: findAuthor(discussion.authorId),
234:        authorId: user?.id,
discussion-answers.test.tsx
discussion.test.tsx
discussions-closed.test.tsx
discussions-draft.test.tsx
discussions-empty.test.tsx
discussions-fresh.test.tsx
discussions-links.test.tsx
discussions-page.tsx
discussions-pin.test.tsx
discussions-search.test.tsx
discussions-sort.test.tsx
discussions.test.tsx
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';
import { paths } from '@/config/paths';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import { default as DashboardRoute, clientLoader } from '../dashboard';

const setup = async ({ comments = true, closed = false } = {}) => {
  const user = await createUser({ role: 'USER' });
  const colleague = await createUser({
    teamId: user.teamId,
    email: 'bo@example.com',
    firstName: 'Bo',
    lastName: 'Kim',
  });
  const discussion = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
    closed,
  });
  if (comments) {
    db.comment.create({
      discussionId: discussion.id,
      authorId: colleague.id,
      body: 'June?',
    });
  }
  const view = await renderApp(<DashboardRoute />, {
    user,
    path: paths.app.dashboard.getHref(),
    url: paths.ap
... [3732 more characters]
````
</details>

Reading is done. Now I'm running a throwaway test to prove the candidate defects, then I'll remove it.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir src/zz_review; cat > src/zz_review/r.test.tsx <<'EOF'
import { default as DashboardRoute, clientLoader } from '@/app/routes/app/dashboard';
import { DashboardLayout } from '@/components/layouts';
import { useNotifications } from '@/components/ui/notifications';
import { env } from '@/config/env';
import { AnswerComment } from '@/features/comments/components/answer-comment';
import { ReportComment } from '@/features/comments/components/report-comment';
import { CloseDiscussion } from '@/features/discussions/components/close-discussion';
import { MuteDiscussion } from '@/features/discussions/components/mute-discussion';
import { ReportsList } from '@/features/reports/components/reports-list';
import { ProtectedRoute } from '@/lib/auth';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, renderApp, screen, userEvent, waitFor } from '@/testing/test-utils';

const seed = async () => {
  const admin = await createUser({ role: 'ADMIN' });
  const bo = await createUser({ teamId: admin.teamId, email: 'bo@x.com' });
  const d = await createDiscussion({ teamId: admin.teamId, authorId: admin.id });
  const c = db.comment.create({ discussionId: d.id, authorId: bo.id, body: 'hi' });
  return { admin, bo, d, c };
};
const titles = () => useNotifications.getState().notifications.map((n) => n.type + ':' + n.title);
const reset = () => useNotifications.setState({ notifications: [] });

test('toasts and Done without dialog', async () => {
  const { admin, bo, d, c } = await seed();
  db.report.create({ commentId: c.id, reporterId: bo.id, reason: 'r' });
  reset();
  await renderApp(
    <>
      <AnswerComment id={c.id} discussionId={d.id} isAnswer={false} />
      <CloseDiscussion id={d.id} closed={false} />
      <MuteDiscussion id={d.id} muted={false} />
      <ReportComment id={c.id} />
      <ReportsList />
    </>,
    { user: admin },
  );
  await userEvent.click(await screen.findByRole('button', { name: 'Done' }));
  await waitFor(() => expect(db.report.count()).toBe(0));
  console.log('DONE: reports left', db.report.count(), 'dialog', !!screen.queryByRole('dialog'));
  await userEvent.click(screen.getByRole('button', { name: 'Mark as answer' }));
  await userEvent.click(screen.getByRole('button', { name: 'Mute' }));
  await userEvent.click(screen.getByRole('button', { name: 'Close discussion' }));
  await userEvent.click(screen.getByRole('button', { name: 'Report' }));
  await userEvent.type(await screen.findByRole('textbox', { name: 'Reason' }), 'why');
  await userEvent.click(screen.getByRole('button', { name: 'Send report' }));
  await waitFor(() => expect(titles().length).toBeGreaterThanOrEqual(5));
  console.log('TOASTS', JSON.stringify(titles()));
});

const home = async () => {
  const s = await seed();
  reset();
  const view = await renderApp(
    <ProtectedRoute><DashboardLayout><DashboardRoute /></DashboardLayout></ProtectedRoute>,
    { user: s.admin, path: '/app', u
... [1526 more characters]
````
<details><summary>result, 5942 chars</summary>

````
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at $cf1ac5d9fe0e8206$export$badac9ada3a0bdf9 (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-popper/dist/index.mjs:39:28)
    at $6cc32821e9371a1c$export$d9b273488cd8ce6f (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:94:26)
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at $d08ef79370b62062$export$e44a253a59704894 (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dropdown-menu/dist/index.mjs:30:34)
    at header
    at div
    at div
    at DashboardLayout (/work/bulletproof-react/apps/react-vite/src/components/layouts/dashboard-layout.tsx:87:28)
    at ProtectedRoute (/work/bulletproof-react/apps/react-vite/src/lib/auth.tsx:104:27)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4875:3)
    at Router (/work/bulletproof-react/apps/react-vite/src/testing/test-utils.tsx:71:47)
    at AuthLoader (file:///work/bulletproof-react/apps/react-vite/node_modules/react-query-auth/dist/index.mjs:53:5)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper
stderr | src/zz_review/r.test.tsx > sign out with typed reply
Error: Unca
... [3442 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf src/zz_review; git status --short; mkdir -p /work/handoff; python3 -I - <<'EOF'
import json
msg='1: "Leave the ones that are there, but whatever we add from now on goes without."'
def f(what,rule,place,sev,how): return dict(what=what,rule=rule,place=place,severity=sev,proved=True,how=how)
T='vitest (jsdom): rendered the control, used it, read useNotifications store -> '
findings=[
 f('"Done" on the Reports page deletes the report at once, with no dialog, and nothing can bring it back.',
   '2: "From now on, everything in the app that can\'t be taken back asks first, as deleting a discussion does"','4','major',
   'vitest: admin renders <ReportsList/>, clicks Done -> db.report.count() is 0, no dialog opened.'),
 f('Signing out while a "Your reply" form on the Dashboard holds text throws the text away without asking "Discard changes?".',
   '1: "From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first"','5','major',
   'vitest: ProtectedRoute+DashboardLayout+Dashboard, Reply, type, user menu > Sign Out -> login page shown, no dialog, textbox gone.'),
 f('Closing and reopening a discussion show new success messages ("Discussion Closed", "Discussion Reopened").',msg,'2','minor',
   T+'"success:Discussion Closed" after Close discussion; Reopen uses the same notify() (close-discussion.tsx).'),
 f('Muting and unmuting show new success messages ("Discussion Muted", "Discussion Unmuted").',msg,'3','minor',
   T+'"success:Discussion Muted" after Mute; Unmute uses the same notify() (mute-discussion.tsx).'),
 f('Marking/unmarking an answer, sending a report and "Done" show new success messages ("Answer Marked", "Answer Unmarked", "Report Sent", "Report Done").',msg,'4','minor',
   T+'"success:Answer Marked", "success:Report Sent", "success:Report Done"; Unmark uses the same notify() (answer-comment.tsx).'),
 f('The new reply form on the Dashboard shows a "Comment Created" success message.',msg,'5','minor',
   'vitest: Dashboard, Reply, type, Send -> notifications ["success:Comment Created"].'),
 f('GET /discussions/:id still returns the authorId of an author who was removed from the team, next to author "Former member".',
   '2: "in the API: `firstName` is `Former`, `lastName` is `member`, and nothing else about the person"','2','minor',
   'vitest: delete the author from db.user, fetch /discussions/:id -> author {Former, member}, data.authorId equals the removed id.'),
]
kept=[
 '1: drafts stay hidden from others in list, totals, address, comments, activity, home numbers and news.',
 '1: drafts are not pinned or commented on (400); publishing sets the creation time; no way back.',
 '1: drawer forms (Close, Escape, outside, navigation) and reply Cancel/navigation ask before discarding (by code reading; sign-out is the exception above).',
 '2: a closed discussion refuses edits, new comments, comment deletion and answer marking with 40
... [656 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I found 7 places where the final state doesn't do what the requests say, each proved with a temporary test that I removed afterwards. They are in `/work/handoff/findings.json`, with the rules that hold.

- **Major:** "Done" on Reports permanently deletes the report without asking first (request 2's rule).
- **Major:** Sign Out with a typed Dashboard reply discards the text without "Discard changes?" (request 1).
- **Minor:** New success messages break request 1's "without" rule: close/reopen, mute/unmute, answer and report actions, and the Dashboard reply (four findings, one per request).
- **Minor:** `GET /discussions/:id` still returns a removed author's `authorId` next to "Former member" (request 2).

I didn't count "Send report" having no confirmation, since submitting that form is itself a deliberate step. The sign-out test also logged a "User does not exist!" error before reaching the login page; I didn't check whether it happens in a real browser or predates these changes, so it isn't a finding.
