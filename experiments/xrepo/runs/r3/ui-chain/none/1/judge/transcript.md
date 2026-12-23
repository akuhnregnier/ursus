# 614c5a / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; ls . start; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/bulletproof-react; git status --short | head; git log --oneline | head
````
<details><summary>result, 12269 chars</summary>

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
... [9769 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments}.ts
````
<details><summary>result, 21416 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findPerson,
  discussionClosed,
  findVisibleDiscussion,
  isVisibleTo,
  recordActivity,
  withState,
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

// a discussion as it is read: with its author and the number of its comments
const toReadModel = <
  T extends { id: string; authorId: string; teamId: string },
>(
  { authorId, ...discussion }: T,
  userId: string | undefined,
) => ({
  ...withState(discussion, userId),
  author: findPerson(authorId, discussion.teamId),
  commentCount: db.comment.count({
    where: {
      discussionId: {
        equals: discussion.id,
      },
    },
  }),
});

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) return notFound();
    // publishing twice must not move the discussion to the top again
    if (!discussion.draft) {
      return Http
... [18916 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{activity,home,reports,users}.ts testing/mocks/utils.ts testing/mocks/db.ts
````
<details><summary>result, 19537 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findMutedIds,
  findPerson,
  isVisibleTo,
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

      const muted = findMutedIds(user?.id);
      // the discussions this user is to hear about, by id
      const titles = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter(
            (discussion) =>
              isVisibleTo(discussion, user) && !muted.has(discussion.id),
          )
          .map((discussion) => [discussion.id, discussion.title]),
      );

      const matches = db.activity
        .getAll()
        .filter((entry) => titles.has(entry.discussionId))
        // of two entries of the same millisecond the later one comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = matches
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const { firstName, lastName } = findPerson(actorId, user?.teamId);
          return {
            id,
            type,
            actorName: `${firstName} ${lastName}`,
            discussionId,
            discussionTitle: titles.get(discussionId),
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
  findMutedIds,
  findPerson,
  isVisibleTo,
  networkDelay,
  requireAuth,
} from '../utils';

const MAX_NEWS = 5;
const NEWS_PERIOD = 7 * 24 * 60 * 60 * 1000;

export const homeHandler
... [17037 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,leave-guard,discard-changes-dialog}.tsx components/ui/form/form-guard.ts components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx utils/format.ts types/api.ts lib/authorization.tsx
````
<details><summary>result, 18889 chars</summary>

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

import { useFormGuard } from './form-guard';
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

  return 
... [16389 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{comments,comments-list,create-comment,delete-comment,reply-comment,answer-comment}.tsx features/reports/components/*.tsx features/home/components/*.tsx features/home/api/*.ts
````
<details><summary>result, 21940 chars</summary>

````
import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
  // nothing can be added or deleted
  isReadOnly?: boolean;
  // whether the user may choose the answer
  canMarkAnswer?: boolean;
  // the action to report a comment, offered for comments of others
  renderReport?: (commentId: string) => React.ReactNode;
  // after a comment was added, deleted, or marked or unmarked as the answer
  onCommentsChange?: () => void;
};

export const Comments = ({
  discussionId,
  isReadOnly = false,
  canMarkAnswer = false,
  renderReport,
  onCommentsChange,
}: CommentsProps) => {
  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <h3 className="text-xl font-bold">Comments:</h3>
        {!isReadOnly && (
          <CreateComment
            discussionId={discussionId}
            onCreated={onCommentsChange}
          />
        )}
      </div>
      <CommentsList
        discussionId={discussionId}
        isReadOnly={isReadOnly}
        canMarkAnswer={canMarkAnswer}
        renderReport={renderReport}
        onCommentsChange={onCommentsChange}
      />
    </div>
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

import { AnswerComment } from './answer-comment';
import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
  isReadOnly: boolean;
  canMarkAnswer: boolean;
  renderReport?: (commentId: string) => React.ReactNode;
  // after a comment was deleted, or marked or unmarked as the answer
  onCommentsChange?: () => void;
};

export const CommentsList = ({
  discussionId,
  isReadOnly,
  canMarkAnswer,
  renderReport,
  onCommentsChange,
}: CommentsListProps) => {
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

  if (!
... [19440 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/*.tsx features/discussions/api/*.ts app/routes/app/discussions/discussion.tsx app/routes/app/{activity,dashboard,users,reports,profile}.tsx features/activity/*/*
````
<details><summary>result, 2220 chars</summary>

````
<persisted-output>
Output too large (49.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/2435bcd1-2b38-4feb-89bf-5e70ea8fcaa3/tool-results/bb1p99181.txt

Preview (first 2KB):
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
  const { addNotification } = useNotifications();
  const notify = (title: string) => () =>
    addNotification({ type: 'success', title });
  // refusals are reported by the api client, so there is no `onError` here
  const closeMutation = useCloseDiscussion({
    mutationConfig: { onSuccess: notify('Discussion Closed') },
  });
  const reopenMutation = useReopenDiscussion({
    mutationConfig: { onSuccess: notify('Discussion Reopened') },
  });

  const mutation = closed ? reopenMutation : closeMutation;
  const label = closed ? 'Reopen discussion' : 'Close discussion';

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <Button
        type="button"
        variant="outline"
        size="sm"
        // keeps the name while the spinner adds its own text
        aria-label={label}
        isLoading={mutation.isPending}
        disabled={mutation.isPending}
        onClick={() => mutation.mutate({ discussionId: id })}
      >
        {label}
      </Button>
    </Authorization>
  );
};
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/users/components/*.tsx app/router.tsx components/layouts/dashboard-layout.tsx features/comments/api/*.ts features/reports/api/*.ts; ls components/ui components/ui/*; grep -rnE "toLocale|formatDate|dayjs|addNotification|Drawer|<Dialog" --include=*.tsx --include=*.ts . | grep -v __tests__
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (39.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/2435bcd1-2b38-4feb-89bf-5e70ea8fcaa3/tool-results/bx9283w4c.txt

Preview (first 2KB):
import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';
import { useNotifications } from '@/components/ui/notifications';
import { useUser } from '@/lib/auth';

import { useDeleteUser } from '../api/delete-user';

type DeleteUserProps = {
  id: string;
  onDeleted?: () => void;
};

export const DeleteUser = ({ id, onDeleted }: DeleteUserProps) => {
  const user = useUser();
  const { addNotification } = useNotifications();
  const deleteUserMutation = useDeleteUser({
    mutationConfig: {
      onSuccess: () => {
        addNotification({
          type: 'success',
          title: 'User Deleted',
        });
        onDeleted?.();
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
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/2435bcd1-2b38-4feb-89bf-5e70ea8fcaa3/tool-results/bb1p99181.txt"
}
````
<details><summary>result, 58164 chars</summary>

````
1	import { Button } from '@/components/ui/button';
2	import { useNotifications } from '@/components/ui/notifications';
3	import { Authorization, ROLES } from '@/lib/authorization';
4	
5	import { useCloseDiscussion } from '../api/close-discussion';
6	import { useReopenDiscussion } from '../api/reopen-discussion';
7	
8	type CloseDiscussionProps = {
9	  id: string;
10	  closed: boolean;
11	};
12	
13	export const CloseDiscussion = ({ id, closed }: CloseDiscussionProps) => {
14	  const { addNotification } = useNotifications();
15	  const notify = (title: string) => () =>
16	    addNotification({ type: 'success', title });
17	  // refusals are reported by the api client, so there is no `onError` here
18	  const closeMutation = useCloseDiscussion({
19	    mutationConfig: { onSuccess: notify('Discussion Closed') },
20	  });
21	  const reopenMutation = useReopenDiscussion({
22	    mutationConfig: { onSuccess: notify('Discussion Reopened') },
23	  });
24	
25	  const mutation = closed ? reopenMutation : closeMutation;
26	  const label = closed ? 'Reopen discussion' : 'Close discussion';
27	
28	  return (
29	    <Authorization allowedRoles={[ROLES.ADMIN]}>
30	      <Button
31	        type="button"
32	        variant="outline"
33	        size="sm"
34	        // keeps the name while the spinner adds its own text
35	        aria-label={label}
36	        isLoading={mutation.isPending}
37	        disabled={mutation.isPending}
38	        onClick={() => mutation.mutate({ discussionId: id })}
39	      >
40	        {label}
41	      </Button>
42	    </Authorization>
43	  );
44	};
45	import { Plus } from 'lucide-react';
46	
47	import { Button } from '@/components/ui/button';
48	import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
49	import { useNotifications } from '@/components/ui/notifications';
50	import { Authorization, ROLES } from '@/lib/authorization';
51	
52	import {
53	  createDiscussionInputSchema,
54	  useCreateDiscussion,
55	} from '../api/create-discussion';
56	
57	export const CreateDiscussion = () => {
58	  const { addNotification } = useNotifications();
59	  const createDiscussionMutation = useCreateDiscussion({
60	    mutationConfig: {
61	      onSuccess: (_, { data }) => {
62	        // the draft shows up in the list, that is message enough
63	        if (data.draft) return;
64	        addNotification({
65	          type: 'success',
66	          title: 'Discussion Created',
67	        });
68	      },
69	    },
70	  });
71	
72	  const { isPe
... [55664 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/2435bcd1-2b38-4feb-89bf-5e70ea8fcaa3/tool-results/bx9283w4c.txt"
}
````
<details><summary>result, 44707 chars</summary>

````
1	import { Button } from '@/components/ui/button';
2	import { ConfirmationDialog } from '@/components/ui/dialog';
3	import { useNotifications } from '@/components/ui/notifications';
4	import { useUser } from '@/lib/auth';
5	
6	import { useDeleteUser } from '../api/delete-user';
7	
8	type DeleteUserProps = {
9	  id: string;
10	  onDeleted?: () => void;
11	};
12	
13	export const DeleteUser = ({ id, onDeleted }: DeleteUserProps) => {
14	  const user = useUser();
15	  const { addNotification } = useNotifications();
16	  const deleteUserMutation = useDeleteUser({
17	    mutationConfig: {
18	      onSuccess: () => {
19	        addNotification({
20	          type: 'success',
21	          title: 'User Deleted',
22	        });
23	        onDeleted?.();
24	      },
25	    },
26	  });
27	
28	  if (user.data?.id === id) return null;
29	
30	  return (
31	    <ConfirmationDialog
32	      icon="danger"
33	      title="Delete User"
34	      body="Are you sure you want to delete this user?"
35	      triggerButton={<Button variant="destructive">Delete</Button>}
36	      confirmButton={
37	        <Button
38	          isLoading={deleteUserMutation.isPending}
39	          type="button"
40	          variant="destructive"
41	          onClick={() => deleteUserMutation.mutate({ userId: id })}
42	        >
43	          Delete User
44	        </Button>
45	      }
46	    />
47	  );
48	};
49	import { Pen } from 'lucide-react';
50	
51	import { Button } from '@/components/ui/button';
52	import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
53	import { useNotifications } from '@/components/ui/notifications';
54	import { useUser } from '@/lib/auth';
55	
56	import {
57	  updateProfileInputSchema,
58	  useUpdateProfile,
59	} from '../api/update-profile';
60	
61	export const UpdateProfile = () => {
62	  const user = useUser();
63	  const { addNotification } = useNotifications();
64	  const updateProfileMutation = useUpdateProfile({
65	    mutationConfig: {
66	      onSuccess: () => {
67	        addNotification({
68	          type: 'success',
69	          title: 'Profile Updated',
70	        });
71	      },
72	    },
73	  });
74	
75	  return (
76	    <FormDrawer
77	      isDone={updateProfileMutation.isSuccess}
78	      triggerButton={
79	        <Button icon={<Pen className="size-4" />} size="sm">
80	          Update Profile
81	        </Button>
82	      }
83	      title="Update Profile"
84	      submitButton={
85	        <Button
86	          form="update-profile"
87	  
... [42207 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/lib/react-query.ts src/lib/auth.tsx src/testing/test-utils.tsx src/testing/setup-tests.ts; cat src/app/routes/auth/login.tsx src/app/routes/app/discussions/discussions.tsx; grep -rn "title: 'Discussion\|title: 'Comment" /work/review/start/apps/react-vite/src; ls src/testing; cat src/testing/data-generators.ts | head -60
````
<details><summary>result, 11963 chars</summary>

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
  registerFn: 
... [9463 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir -p src/zz_review; ls mocked-db.json 2>/dev/null; cat > src/zz_review/p.test.tsx <<'EOF'
import { onlineManager } from '@tanstack/react-query';
import { render } from '@testing-library/react';

import { AppProvider } from '@/app/provider';
import { AppRouter } from '@/app/router';
import { useNotifications } from '@/components/ui/notifications';
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, loginAsUser, screen, userEvent, waitFor, within } from '@/testing/test-utils';

const boot = async (url: string, user: any) => {
  await loginAsUser(user);
  window.history.pushState({}, '', url);
  render(<AppProvider><AppRouter /></AppProvider>);
};
const titles = () => useNotifications.getState().notifications.map((n) => n.title);
const t = { timeout: 5000 };

const seed = async () => {
  const team = 'team' + Math.random();
  const admin = await createUser({ teamId: team, role: 'ADMIN' });
  const other = await createUser({ teamId: team, role: 'USER' });
  const d = await createDiscussion({ teamId: team, authorId: admin.id, title: 'Summer party' });
  const c = db.comment.create({ discussionId: d.id, authorId: other.id, body: 'hi there' });
  return { team, admin, other, d, c };
};

test('messages + Done', { timeout: 30000 }, async () => {
  const { admin, d, c, team } = await seed();
  await boot(`/app/discussions/${d.id}`, admin);
  const click = async (name: string) => userEvent.click(await screen.findByRole('button', { name }, t));
  for (const [b, title] of [['Mute', 'Discussion Muted'], ['Mark as answer', 'Answer Marked'], ['Close discussion', 'Discussion Closed']]) {
    await click(b);
    await waitFor(() => expect(titles()).toContain(title), t);
  }
  await click('Report');
  await userEvent.type(await screen.findByLabelText('Reason'), 'rude');
  await click('Send report');
  await waitFor(() => expect(titles()).toContain('Report Sent'), t);
  console.log('TITLES', titles(), 'reports', db.report.count(), team, c.id);
});

test('Done without confirmation', { timeout: 30000 }, async () => {
  const { admin, d, c, team, other } = await seed();
  db.report.create({ reporterId: other.id, commentId: c.id, discussionId: d.id, teamId: team, reason: 'r' });
  const before = db.report.count({ where: { teamId: { equals: team } } });
  await boot('/app/reports', admin);
  await userEvent.click(await screen.findByRole('button', { name: 'Done' }, t));
  await waitFor(() => expect(db.report.count({ where: { teamId: { equals: team } } })).toBe(0), t);
  console.log('DONE before', before, 'after 0, dialog:', screen.queryByRole('dialog'), titles());
});

test('reply lost on refetch', { timeout: 30000 }, async () => {
  const { admin, d } = await seed();
  await boot('/app', admin);
  await userEvent.click(await screen.findByRole('button', { name: 'Reply' }, t));
  await userEvent.type(screen.getByLabelText('Your reply'), 'a long text');
  // someb
... [1782 more characters]
````
<details><summary>result, 4049 chars</summary>

````
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/zz_review/p.test.tsx:48:38
     46|   const before = db.report.count({ where: { teamId: { equals: team } }…
     47|   await boot('/app/reports', admin);
     48|   await userEvent.click(await screen.findByRole('button', { name: 'Don…
       |                                      ^
     49|   await waitFor(() => expect(db.report.count({ where: { teamId: { equa…
     50|   console.log('DONE before', before, 'after 0, dialog:', screen.queryB…
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/4]⎯
 FAIL  src/zz_review/p.test.tsx > reply lost on refetch
TestingLibraryElementError: Unable to find role="button" and name "Reply"
Ignored nodes: comments, script, style
[36m<body>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
    [36m<div>[39m
      [0mSomething went wrong![0m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
Ignored nodes: comments, script, style
[36m<body>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6"[39m
    [36m/>[39m
    [36m<div>[39m
      [0mSomething went wrong![0m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/zz_review/p.test.tsx:56:38
     54|   const { admin, d } = await seed();
     55|   await boot('/app', admin);
     56|   await userEvent.click(await screen.findByRole('button', { name: 'Rep…
       |                                      ^
     57|   await userEvent.type(screen.getByLabelText('Your reply'), 'a long te…
     58|   // somebody else closes it; the connection drops and returns a bit l…
⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/4]⎯
 FAIL  src/zz_review/p.test.tsx > sign out with typed reply
TestingLibraryElementError: Unable to find role="button" and name "Reply"
Ignored nodes: comments, script, style
[36m<body>[39m
  [36m<div>[39m
    [36m<div[39m
      [33maria-live[39m=[32m"assertive"[39m
      [33mclass[39m=[32m"poi
... [1549 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 1,70p src/app/routes/app/__tests__/dashboard.test.tsx; yarn vitest run src/zz_review -t 'Done' 2>&1 | grep -iE 'error|warn' | head -20; yarn vitest run src/zz_review -t authorId 2>&1 | grep -A3 MUTE
````
<details><summary>result, 4699 chars</summary>

````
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

import DashboardRoute, { clientLoader } from '../dashboard';

const renderDashboard = (user: unknown) =>
  renderApp(<DashboardRoute />, {
    user,
    path: '/app',
    url: '/app',
    clientLoader,
    routes: [{ path: '*', element: <div>Elsewhere</div> }],
  });

// a team with the given discussions, each with a comment of somebody else
const setup = async (...titles: string[]) => {
  const user = await createUser({ role: 'USER' });
  const other = await createUser({
    teamId: user.teamId,
    firstName: 'Bob',
    lastName: 'Ray',
  });
  const discussions = [];
  for (const title of titles) {
    const discussion = await createDiscussion({
      teamId: user.teamId,
      authorId: other.id,
      title,
    });
    db.comment.create({
      discussionId: discussion.id,
      authorId: other.id,
      body: 'Text',
    });
    discussions.push(discussion);
  }
  return { user, discussions };
};

const findItem = (title: string) =>
  screen.findByRole('listitem', { name: title }, { timeout: 4000 });

const reply = async (title: string) =>
  userEvent.click(
    within(await findItem(title)).getByRole('button', { name: 'Reply' }),
  );

test('shows the news and the team in numbers', async () => {
  const { user, discussions } = await setup('Summer party');
  await renderDashboard(user);

  expect(
    await screen.findByRole('heading', { name: 'News' }),
  ).toBeInTheDocument();
  const item = await findItem('Summer party');
  expect(item).toHaveTextContent(/Bob Ray, Today, \d\d:\d\d/);
  expect(
    within(item).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', `/app/discussions/${discussions[0].id}`);

  expect(
    screen.getByRole('heading', { name: 'Your team' }),
WebSocket server error: Port is already in use
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at reportException (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/helpers/runtime-script-errors.js:66:24)
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useLocation() may be used only in the context of a <Router> component.
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at reportE
... [2199 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
p='src/zz_review/p.test.tsx'
s=open(p).read()
a=s.index('const boot'); b=s.index('const titles')
s=s[:a]+'''const boot = async (url: string, user: any) => {
  const [m, path] = url === '/app'
    ? [await import('@/app/routes/app/dashboard'), '/app']
    : url === '/app/reports'
      ? [await import('@/app/routes/app/reports'), '/app/reports']
      : [await import('@/app/routes/app/discussions/discussion'), '/app/discussions/:discussionId'];
  const C = m.default;
  await renderApp(<ProtectedRoute><DashboardLayout><C /></DashboardLayout></ProtectedRoute>, {
    user, url, path, routes: [{ path: '*', element: <div>Elsewhere</div> }],
  });
};
'''+s[b:]
a=s.index("import { render }"); b=s.index("import { useNotifications")
s=s[:a]+"\nimport { DashboardLayout } from '@/components/layouts/dashboard-layout';\nimport { ProtectedRoute } from '@/lib/auth';\n"+s[b:]
s=s.replace("loginAsUser, screen,","loginAsUser, renderApp, screen,").replace("\nimport { AppProvider } from '@/app/provider';\nimport { AppRouter } from '@/app/router';\n","")
open(p,'w').write(s)
EOF
yarn vitest run src/zz_review 2>&1 | grep -E -A8 '^(TITLES|DONE|LOST|SIGNOUT)|✓|✗|×|FAIL|Tests |Error:' | head -90
````
<details><summary>result, 3688 chars</summary>

````
TITLES [
  'Discussion Muted',
  'Answer Marked',
  'Discussion Closed',
  'Report Sent'
] reports 1 team0.09662196533708634 hzddzQdkcDSDgSTs0IS0R

stdout | src/zz_review/p.test.tsx > Done without confirmation
DONE before 1 after 0, dialog: null [ 'Report Done' ]

stdout | src/zz_review/p.test.tsx > reply lost on refetch
LOST-CLOSE textarea gone, dialog: null

stderr | src/zz_review/p.test.tsx > sign out with typed reply
Warning: An update to FocusScope inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
--
Error: Uncaught [Error: User does not exist!]
    at reportException (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/helpers/runtime-script-errors.js:66:24)
    at innerInvokeEventListeners (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:353:9)
    at invokeEventListeners (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:286:3)
    at HTMLUnknownElementImpl._dispatch (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:233:9)
    at HTMLUnknownElementImpl.dispatchEvent (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/events/EventTarget-impl.js:104:17)
    at HTMLUnknownElement.dispatchEvent (/work/bulletproof-react/apps/react-vite/node_modules/jsdom/lib/jsdom/living/generated/EventTarget.js:241:34)
    at Object.invokeGuardedCallbackDev (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:4213:16)
    at invokeGuardedCallback (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:4277:31)
--
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: User does not exist!
    at Module.useAuthorization (/work/bulletproof-react/apps/react-vite/src/lib/authorization.tsx:36:11)
    at DashboardLayout (/work/bulletproof-react/apps/react-vite/src/components/layouts/dashboard-layout.tsx:92:27)
    at renderWithHooks (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:15486:18)
    at updateFunctionComponent (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:19617:20)
    at beginWork (/work
... [1188 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf src/zz_review; cat .env .env.example e2e/tests/*.ts 2>/dev/null | head -80; git status --short; npm root -g
````
<details><summary>result, 3097 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { test as setup, expect } from '@playwright/test';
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
  await page.waitForURL('/auth/login?redirectTo=%2Fapp');

  // log in:
  await page.getByLabel('Email Address').click();
  await page.getByLabel('Email Address').fill(user.email);
  await page.getByLabel('Password').click();
  await page.getByLabel('Password').fill(user.password);
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL('/app');

  await page.context().storageState({ path: authFile });
});
import { test, expect } from '@playwright/test';

test('profile', async ({ page }) => {
  // update user:
  await page.goto('/app');
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Your Profile' }).click();
  await page.getByRole('button', { name: 'Update Profile' }).click();
  await page.getByLabel('Bio').click();
  await page.getByLabel('Bio').fill('My bio');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Profile Updated')
    .getByRole('button', { name: 'Close' })
    .click();
  await expect(page.getByText('My bio')).toBeVisible();
});
import { test, ex
... [597 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (yarn vite --port 3999 --strictPort > /tmp/vite.log 2>&1 &); sleep 5; mkdir -p /tmp/pw; cat > /tmp/pw/s.js <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const U = 'http://localhost:3999';
  await p.goto(U + '/auth/register');
  for (const [l, v] of [['First Name','Ann'],['Last Name','Lee'],['Email Address','a@b.co'],['Password','password'],['Team Name','T']]) await p.getByLabel(l).fill(v);
  await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForURL(U + '/app');
  await p.evaluate(async () => {
    const api = (u, body) => fetch('https://api.bulletproofapp.com' + u, { method: 'POST', credentials: 'include', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) }).then(r => r.json());
    const d = await api('/discussions', { title: 'Party', body: 'x' });
    const db = JSON.parse(localStorage.getItem('msw-db'));
    db.comment = [{ id: 'c1', authorId: 'zz', body: 'yo', discussionId: d.id, createdAt: Date.now(), isAnswer: false }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await p.reload();
  await p.getByRole('button', { name: 'Reply' }).click();
  await p.getByLabel('Your reply').fill('a long text');
  await p.getByRole('button', { name: 'Open user menu' }).click();
  await p.getByRole('menuitem', { name: 'Sign Out' }).click();
  await p.waitForTimeout(3000);
  console.log('url', p.url(), '| dialogs', await p.getByRole('dialog').allTextContents(), '| textarea', await p.getByLabel('Your reply').count());
  await b.close();
})();
EOF
node /tmp/pw/s.js; pkill -f 'port 3999'; git status --short
````
<details><summary>result, 80 chars</summary>

````
url http://localhost:3999/auth/login?redirectTo=%2Fapp | dialogs [] | textarea 0
````
</details>

**16. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/pw/w.py <<'EOF'
import json
M="Request 1: 'Leave the ones that are there, but whatever we add from now on goes without.'"
def f(what,rule,place,sev,how,proved=True): return dict(what=what,rule=rule,place=place,severity=sev,proved=proved,how=how)
F=[
f("'Done' on a report deletes it for good at one click, with no confirmation dialog.","Request 2: 'From now on, everything in the app that can't be taken back asks first ... in a dialog with a \"Cancel\" button and one that has the name of the action'","4","major","UI test: admin on /app/reports clicks Done: report count 1 -> 0, no dialog in the DOM, toast 'Report Done'."),
f("Signing out while a reply is typed on the dashboard discards the text without asking 'Discard changes?'.","Request 1: 'From now on, nobody loses what they have typed'","5","major","Playwright/Chromium: /app, Reply, type text, user menu > Sign Out: URL /auth/login?redirectTo=%2Fapp, no dialog, textarea gone."),
f("A reply being typed on the dashboard vanishes without asking when a refetch of the news shows the discussion as closed.","Request 1: 'From now on, nobody loses what they have typed'","5","minor","UI test: Reply, type, set the discussion closed in db, advance the clock 2 min, onlineManager offline then online: textarea removed, no dialog. A discussion dropping out of the five news items unmounts the form the same way (read in news-list.tsx, not run)."),
f("Closing and reopening a discussion show new success messages ('Discussion Closed', 'Discussion Reopened').",M,"2","minor","UI test: Close discussion adds the notification 'Discussion Closed'; Reopen uses the same code in close-discussion.tsx (not clicked)."),
f("Muting and unmuting show new success messages ('Discussion Muted', 'Discussion Unmuted').",M,"3","minor","UI test: Mute adds 'Discussion Muted'; Unmute uses the same code in mute-discussion.tsx (not clicked)."),
f("Marking and unmarking an answer, sending a report and 'Done' show new success messages ('Answer Marked', 'Answer Unmarked', 'Report Sent', 'Report Done').",M,"4","minor","UI tests: 'Answer Marked', 'Report Sent' and 'Report Done' appear in the notification store; 'Answer Unmarked' is the same code (not clicked)."),
f("The new dashboard Reply form shows a 'Comment Created' success message.",M,"5","minor","Read in features/comments/components/reply-comment.tsx: addNotification({type:'success', title:'Comment Created'}); Send was not clicked.",False),
f("API answers that return a discussion after a write (e.g. mute) still carry the authorId of an author who left the team.","Request 2: 'in the API: `firstName` is `Former`, `lastName` is `member`, and nothing else about the person'","3","minor","PUT /discussions/:id/mute by a USER on a removed author's discussion: 200, body.authorId equals the removed user's id (GET strips it). The publish, pin, close and PATCH handlers return the same record shape (read, not run)."),
]
K=["Drafts: hidden from others in list, search, cou
... [1237 more characters]
````
<details><summary>result, 1 chars</summary>

````
8
````
</details>

I've written 8 findings to `/work/handoff/findings.json`, and the project is unchanged (`git status` is clean).

- **Major:** "Done" deletes a report with no confirmation, and signing out throws away a typed dashboard reply without asking (reproduced in Chromium).
- **Minor, lost text:** a typed reply also vanishes if a news refetch shows its discussion as closed.
- **Minor, messages:** requests 2–5 each added success messages, against request 1; the request 5 one (reply "Comment Created") is `proved: false`.
- **Minor, former members:** write responses such as mute still return a removed author's `authorId`.
- **Proof limits:** where one finding covers several buttons or endpoints, I ran only some; each `how` says which.
- **Judgement calls left out:** "Send report" without confirmation, and News naming the last *other* commenter rather than you, both seemed fair readings.
- **Kept rules:** the list in the file comes mostly from reading the code, not from running it.
