# 1ed0b8 / judge


**1. Bash** 
````
cd /work/review; cat 1.md 2.md 3.md 4.md 5.md; ls; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/bulletproof-react; git status --short; git log --oneline | head -8
````
<details><summary>result, 12741 chars</summary>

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
... [10241 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/{discussion-access,activity,presenters,db,index}.ts testing/mocks/handlers/{discussions,comments}.ts
````
<details><summary>result, 27816 chars</summary>

````
import { HttpResponse } from 'msw';

import { db } from './db';

type Viewer = { id: string; teamId: string } | null | undefined;

// a draft exists for its author only
export const isVisibleTo = (
  discussion: { draft: boolean; authorId: string },
  user: Viewer,
) => !discussion.draft || discussion.authorId === user?.id;

// every access by id goes through here, so that a hidden draft gets the same
// answer as a discussion that does not exist
export const findVisibleDiscussion = (discussionId: string, user: Viewer) => {
  const discussion = db.discussion.findFirst({
    where: {
      id: { equals: discussionId },
      teamId: { equals: user?.teamId },
    },
  });
  return discussion && isVisibleTo(discussion, user) ? discussion : null;
};

// a comment is visible with its discussion
export const findVisibleComment = (commentId: string, user: Viewer) => {
  const comment = db.comment.findFirst({
    where: { id: { equals: commentId } },
  });
  const discussion =
    comment && findVisibleDiscussion(comment.discussionId, user);
  return comment && discussion ? { comment, discussion } : null;
};

export const commentNotFound = () =>
  HttpResponse.json({ message: 'Comment not found' }, { status: 404 });
import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

// every handler that changes a discussion or its comments records it here
export const recordActivity = async (
  type: ActivityType,
  discussionId: string,
  actorId: string,
) => {
  db.activity.create({ type, discussionId, actorId });
  await persistDb('activity');
};

// what a deleted discussion leaves behind
export const removeActivity = async (discussionId: string) => {
  const where = { discussionId: { equals: discussionId } };
  db.activity.deleteMany({ where });
  db.mute.deleteMany({ where });
  // the comments are unreachable from here on, so their reports are gone
  db.report.deleteMany({ where });
  await persistDb('activity');
  await persistDb('mute');
  await persistDb('report');
};
import { HttpResponse } from 'msw';

import { db } from './db';
import { sanitizeUser } from './utils';

// all that is said about somebody who is not in the team any more
export const formerMember = () => ({ firstName: 'Former', lastName: 'member' });

export const findPerson = (userId: string, teamId: string | undefined) => {
  const person = db.user.findFirst({
    where: { id: { equals: userId }, teamId: { equals: teamId } },
  });
  return person ? sanitizeUser(person
... [25316 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{activity,home,reports,users,index}.ts testing/mocks/utils.ts; cat testing/mocks/handlers/{auth,teams}.ts
````
<details><summary>result, 19308 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { isVisibleTo } from '../discussion-access';
import { findPerson, isMuted } from '../presenters';
import { networkDelay, requireAuth } from '../utils';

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

      // what the caller may see and wants to hear of, before anything is counted
      const titles = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter((discussion) => isVisibleTo(discussion, user))
          .filter((discussion) => !isMuted(discussion.id, user?.id))
          .map((discussion) => [discussion.id, discussion.title]),
      );
      const entries = db.activity
        .getAll()
        .filter((entry) => titles.has(entry.discussionId))
        // of entries of the same millisecond, the later one comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const actor = findPerson(actorId, user?.teamId);
          return {
            id,
            type,
            actorName: `${actor.firstName} ${actor.lastName}`,
            discussionId,
            discussionTitle: titles.get(discussionId),
            createdAt,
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

import { db } from '../db';
import { isVisibleTo } from '../discussion-access';
import { findPerson, isAnswered, isMuted } from '../presenters';
import { networkDelay, requireAuth } from '../utils';

const NEW
... [16808 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form,form-drawer,inline-form,leave-guard,discard-changes-dialog,form-drawer-context}.ts* utils/format.ts components/ui/date-time/date-time.tsx
````
<details><summary>result, 14581 chars</summary>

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

import { FormDrawerContext } from './form-drawer-context';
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
  const { error, formItemId } = useFormField
... [12081 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features; cat comments/components/{comments,comments-list,create-comment,reply-form,report-comment,mark-answer,delete-comment}.tsx comments/api/{create-comment,delete-comment,get-comments}.ts* home/components/*.tsx home/api/*; 
````
<details><summary>result, 20489 chars</summary>

````
import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
  // no comment can be added or deleted
  isClosed: boolean;
  // the viewer may choose the answer
  canMarkAnswer: boolean;
  // after every attempt to add, delete or mark a comment, also a refused one
  onChange: () => void;
};

export const Comments = ({
  discussionId,
  isClosed,
  canMarkAnswer,
  onChange,
}: CommentsProps) => {
  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <h3 className="text-xl font-bold">Comments:</h3>
        <CreateComment
          discussionId={discussionId}
          hideTrigger={isClosed}
          onChange={onChange}
        />
      </div>
      <CommentsList
        discussionId={discussionId}
        isClosed={isClosed}
        canMarkAnswer={canMarkAnswer}
        onChange={onChange}
      />
    </div>
  );
};
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { DateTime } from '@/components/ui/date-time';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';
import { MarkAnswer } from './mark-answer';
import { ReportComment } from './report-comment';

type CommentsListProps = {
  discussionId: string;
  isClosed: boolean;
  canMarkAnswer: boolean;
  onChange: () => void;
};

export const CommentsList = ({
  discussionId,
  isClosed,
  canMarkAnswer,
  onChange,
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
      <ul aria-label="comments" className="flex flex-col space-y-
... [17989 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{create-discussion,update-discussion,discussion-view,discussions-list,publish-discussion,close-discussion,mute-discussion,delete-discussion}.tsx features/discussions/api/*.ts
````
<details><summary>result, 28898 chars</summary>

````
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
    mutationConfig: {
      onSuccess: (_discussion, { data }) => {
        // saving a draft shows no success message
        if (data.draft) return;
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  const { isPending, variables } = createDiscussionMutation;
  const isSavingDraft = isPending && Boolean(variables?.data.draft);

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <FormDrawer
        isDone={createDiscussionMutation.isSuccess}
        isPending={isPending}
        triggerButton={
          <Button size="sm" icon={<Plus className="size-4" />}>
            Create Discussion
          </Button>
        }
        title="Create Discussion"
        submitButton={
          <>
            {/* first, so that pressing Enter never publishes by accident */}
            <Button
              form="create-discussion"
              type="submit"
              name="intent"
              value="draft"
              variant="secondary"
              size="sm"
              isLoading={isSavingDraft}
              disabled={isPending}
            >
              Save as draft
            </Button>
            <Button
              form="create-discussion"
              type="submit"
              size="sm"
              isLoading={isPending && !isSavingDraft}
              disabled={isPending}
            >
              Submit
            </Button>
          </>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values, event) => {
            const { submitter } = event?.nativeEvent as SubmitEvent;
            const draft = submitter?.getAttribute('value') === 'draft';
            createDiscussionMutation.mutate({
              data: draft ? { ...values, draft } : values,
            });
          }}
          // without them, a field that is emptied again would count as changed
          options={{ defaultV
... [26398 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/{reports,users,activity,teams,auth}/components/*.tsx features/users/api/*.ts features/reports/api/*.ts lib/auth.tsx lib/react-query.ts app/router.tsx app/routes/app/{discussions/discussion,discussions/discussions,dashboard,users,profile,reports,activity,root}.tsx components/layouts/dashboard-layout.tsx; grep -rnE "formatDate|toLocale|dayjs|createdAt|\.length\}|total" --include=*.tsx . ../.storybook | grep -v __tests__
````
<details><summary>result, 2163 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/3d8b2f19-5227-4b95-8a52-e85f04da3fc0/tool-results/b4dzzmqqo.txt

Preview (first 2KB):
import { Button } from '@/components/ui/button';
import { ConfirmationDialog } from '@/components/ui/dialog';

import { useDeleteReport } from '../api/delete-report';

export const ReportDone = ({ id }: { id: string }) => {
  const mutation = useDeleteReport();

  return (
    <ConfirmationDialog
      isDone={mutation.isSuccess}
      icon="info"
      title="Close report"
      body="The report is removed and cannot be brought back."
      triggerButton={
        <Button variant="outline" size="sm">
          Done
        </Button>
      }
      confirmButton={
        <Button
          isLoading={mutation.isPending}
          type="button"
          onClick={() => mutation.mutate({ reportId: id })}
        >
          Done
        </Button>
      }
    />
  );
};
import { ArchiveX } from 'lucide-react';

import { DateTime } from '@/components/ui/date-time';
import { Link } from '@/components/ui/link';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { paths } from '@/config/paths';

import { useReports } from '../api/get-reports';

import { ReportDone } from './report-done';

type ReportsListProps = {
  onDiscussionOpen?: (discussionId: string) => void;
};

export const ReportsList = ({ onDiscussionOpen }: ReportsListProps) => {
  const reportsQuery = useReports();

  if (reportsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const reports = reportsQuery.data?.data;

  if (!reports) return null;

  if (!reports.length) {
    return (
      <div className="flex h-80 flex-col items-center justify-center bg-white text-gray-500">
        <ArchiveX className="size-16" />
        <h4>No Open Reports</h4>
      </div>
    );
  }

  return (
    <ul aria-label="reports" className="flex flex-col space-y-3">
      {reports.map((report) => (
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/3d8b2f19-5227-4b95-8a52-e85f04da3fc0/tool-results/b4dzzmqqo.txt"
}
````
<details><summary>result, 57686 chars</summary>

````
1	import { Button } from '@/components/ui/button';
2	import { ConfirmationDialog } from '@/components/ui/dialog';
3	
4	import { useDeleteReport } from '../api/delete-report';
5	
6	export const ReportDone = ({ id }: { id: string }) => {
7	  const mutation = useDeleteReport();
8	
9	  return (
10	    <ConfirmationDialog
11	      isDone={mutation.isSuccess}
12	      icon="info"
13	      title="Close report"
14	      body="The report is removed and cannot be brought back."
15	      triggerButton={
16	        <Button variant="outline" size="sm">
17	          Done
18	        </Button>
19	      }
20	      confirmButton={
21	        <Button
22	          isLoading={mutation.isPending}
23	          type="button"
24	          onClick={() => mutation.mutate({ reportId: id })}
25	        >
26	          Done
27	        </Button>
28	      }
29	    />
30	  );
31	};
32	import { ArchiveX } from 'lucide-react';
33	
34	import { DateTime } from '@/components/ui/date-time';
35	import { Link } from '@/components/ui/link';
36	import { MDPreview } from '@/components/ui/md-preview';
37	import { Spinner } from '@/components/ui/spinner';
38	import { paths } from '@/config/paths';
39	
40	import { useReports } from '../api/get-reports';
41	
42	import { ReportDone } from './report-done';
43	
44	type ReportsListProps = {
45	  onDiscussionOpen?: (discussionId: string) => void;
46	};
47	
48	export const ReportsList = ({ onDiscussionOpen }: ReportsListProps) => {
49	  const reportsQuery = useReports();
50	
51	  if (reportsQuery.isLoading) {
52	    return (
53	      <div className="flex h-48 w-full items-center justify-center">
54	        <Spinner size="lg" />
55	      </div>
56	    );
57	  }
58	
59	  const reports = reportsQuery.data?.data;
60	
61	  if (!reports) return null;
62	
63	  if (!reports.length) {
64	    return (
65	      <div className="flex h-80 flex-col items-center justify-center bg-white text-gray-500">
66	        <ArchiveX className="size-16" />
67	        <h4>No Open Reports</h4>
68	      </div>
69	    );
70	  }
71	
72	  return (
73	    <ul aria-label="reports" className="flex flex-col space-y-3">
74	      {reports.map((report) => (
75	        <li key={report.id} className="w-full bg-white p-4 shadow-sm">
76	          <div className="flex justify-between gap-2">
77	            <p className="text-sm">
78	              Comment by{' '}
79	              <span className="font-semibold">{report.commentAuthor}</span>
80	            </p>
81	            <ReportDone id={report.id} />

... [55186 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/test-utils.tsx src/testing/setup-tests.ts; sed -n 1,60p src/components/ui/form/__tests__/form-drawer.test.tsx; cat vite.config.ts; sed -n 1,30p src/testing/mocks/handlers/__tests__/activity.test.ts; cat .env* | head; ls e2e
````
<details><summary>result, 7533 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import {
  render as rtlRender,
  screen,
  waitForElementToBeRemoved,
} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Cookies from 'js-cookie';
import { useState } from 'react';
import { RouterProvider, createMemoryRouter } from 'react-router';

import { AppProvider } from '@/app/provider';

import {
  createDiscussion as generateDiscussion,
  createUser as generateUser,
} from './data-generators';
import { db } from './mocks/db';
import { AUTH_COOKIE, authenticate, hash } from './mocks/utils';

export const createUser = async (userProperties?: any) => {
  const user = generateUser(userProperties) as any;
  await db.user.create({ ...user, password: hash(user.password) });
  return user;
};

export const createDiscussion = async (discussionProperties?: any) => {
  const discussion = generateDiscussion(discussionProperties);
  const res = await db.discussion.create(discussion);
  return res;
};

export const loginAsUser = async (user: any) => {
  const authUser = await authenticate(user);
  Cookies.set(AUTH_COOKIE, authUser.jwt);
  return authUser;
};

export const waitForLoadingToFinish = () =>
  waitForElementToBeRemoved(
    () => [
      ...screen.queryAllByTestId(/loading/i),
      ...screen.queryAllByText(/loading/i),
    ],
    { timeout: 4000 },
  );

const initializeUser = async (user: any) => {
  if (typeof user === 'undefined') {
    const newUser = await createUser();
    return loginAsUser(newUser);
  } else if (user) {
    return loginAsUser(user);
  } else {
    return null;
  }
};

export const renderApp = async (
  ui: any,
  {
    user,
    url = '/',
    path = '/',
    // a route loader factory, such as the `clientLoader` of a route module
    clientLoader,
    routes = [],
    ...renderOptions
  }: Record<string, any> = {},
) => {
  // if you want to render the app unauthenticated then pass "null" as the user
  const initializedUser = await initializeUser(user);

  let router!: ReturnType<typeof createMemoryRouter>;

  // the loader needs the query client of the app, so the router is created inside
  const Router = () => {
    const queryClient = useQueryClient();
    const [memoryRouter] = useState(() =>
      createMemoryRouter(
        [
          {
            path: path,
            element: ui,
            loader: clientLoader?.(queryClient),
          },
          ...routes,
        ],
        {
          initialEntries: url ? ['/
... [5033 more characters]
````
</details>

I've read the mocked API and the UI. Now I'm proving the suspected gaps with temporary tests, which I'll delete afterwards.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir src/__rev; cat > src/__rev/a.test.tsx <<'EOF'
import { CreateDiscussion } from '@/features/discussions/components/create-discussion';
import { UpdateProfile } from '@/features/users/components/update-profile';
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import { http, HttpResponse } from 'msw';
import {
  createDiscussion,
  createUser,
  loginAsUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

const click = (name: string) =>
  userEvent.click(screen.getByRole('button', { name }));
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
const dlg = () => screen.queryAllByRole('dialog').map((d) => d.textContent?.slice(0, 40));

const first = async () => {
  await click('Create Discussion');
  await userEvent.type(screen.getByLabelText('Title'), 'one');
  await userEvent.type(screen.getByLabelText('Body'), 'b');
  await click('Submit');
  await waitFor(() => expect(screen.queryByRole('dialog')).toBeNull());
};

test('second use: invalid submit', async () => {
  const admin = await createUser({ role: 'ADMIN' });
  await renderApp(<CreateDiscussion />, { user: admin });
  await first();
  await click('Create Discussion');
  await userEvent.type(screen.getByLabelText('Body'), 'a long delicate text');
  await click('Submit');
  await sleep(500);
  console.log('A after invalid submit, dialogs:', JSON.stringify(dlg()));
});

test('second use: server error', async () => {
  const admin = await createUser({ role: 'ADMIN' });
  await renderApp(<CreateDiscussion />, { user: admin });
  await first();
  server.use(
    http.post(`${env.API_URL}/discussions`, () =>
      HttpResponse.json({ message: 'boom' }, { status: 500 }),
    ),
  );
  await click('Create Discussion');
  await userEvent.type(screen.getByLabelText('Title'), 'two');
  await userEvent.type(screen.getByLabelText('Body'), 'a long delicate text');
  await click('Submit');
  await sleep(600);
  console.log('B after failed submit, dialogs:', JSON.stringify(dlg()));
});

test('profile second use', async () => {
  const admin = await createUser({ role: 'ADMIN' });
  await renderApp(<UpdateProfile />, { user: admin });
  await click('Update Profile');
  await userEvent.type(screen.getByLabelText('Bio'), 'x');
  await click('Submit');
  await waitFor(() => expect(screen.queryByRole('dialog')).toBeNull());
  await click('Update Profile');
  await userEvent.type(screen.getByLabelText('Bio'), ' long new bio');
  await userEvent.clear(screen.getByLabelText('First Name'));
  await click('Submit');
  await sleep(500);
  console.log('C profile after invalid submit, dialogs:', JSON.stringify(dlg()));
});

test('pin not in activity', async () => {
  const admin = await createUser({ role: 'ADMIN' });
  await loginAsUser(admin);
  const d = await createDiscussion({ teamId: admin.teamId, authorId: admin.id });
  const call = async (m: 
... [2187 more characters]
````
<details><summary>result, 614 chars</summary>

````
Error: Uncaught [Error: User does not exist!]
A after invalid submit, dialogs: []
E path /auth/login reply field false question false login true
 ✓ src/__rev/b.test.tsx  (1 test) 1568ms
   ✓ sign out with reply open 1563ms
B after failed submit, dialogs: ["Create DiscussionTitleBodyCloseSave as d"]
C profile after invalid submit, dialogs: []
 ✓ src/__rev/a.test.tsx  (4 tests) 4319ms
   ✓ second use: invalid submit 1311ms
   ✓ second use: server error 1293ms
   ✓ profile second use 1090ms
   ✓ pin not in activity 623ms
D 200 200 {"data":[],"meta":{"page":1,"total":0,"totalPages":0}}
      Tests  5 passed (5)
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react; rm -rf apps/react-vite/src/__rev; git status --short; mkdir -p /work/handoff; cat > /work/handoff/findings.json <<'EOF'
{"findings":[
{"what":"Once a form drawer has been sent successfully, reopening it and pressing Submit with an invalid field closes it and throws away everything typed, with no question and no error (reproduced with Create Discussion and Update Profile; Update Discussion uses the same FormDrawer logic but was not run).",
"rule":"1: \"From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first\"","place":"1","severity":"major","proved":true,
"how":"Vitest: create a discussion via Submit; reopen, type only Body, click Submit -> no dialog left, text gone. Same for Update Profile: save once, reopen, edit Bio, clear First Name, Submit -> drawer closed. Cause: components/ui/form/form-drawer.tsx `isSent = isDone && formState.isSubmitted`; isDone (mutation.isSuccess) is still true from the earlier send."},
{"what":"Signing out while a reply form on the Dashboard holds typed text discards it and goes to the login page without asking \"Discard changes?\".",
"rule":"1: \"From now on, nobody loses what they have typed\" / \"This goes for every form in the app that can be closed.\"","place":"5","severity":"major","proved":true,
"how":"Vitest with ProtectedRoute + DashboardLayout + dashboard route: Reply, type, Open user menu > Sign Out -> path /auth/login, reply field gone, no dialog. ProtectedRoute renders <Navigate> and unmounts InlineForm together with its LeaveGuard."},
{"what":"Pinning and unpinning a discussion never appear in the activity.",
"rule":"3: \"it has to be complete: whatever anybody does in a discussion shows up there.\"","place":"before the requests (pinning already existed; the activity of request 3 does not record it)","severity":"minor","proved":true,
"how":"As admin: PUT then DELETE /discussions/:id/pin (both 200), GET /activity?page=1 -> data [], total 0. setPinned in testing/mocks/handlers/discussions.ts never calls recordActivity."}
],
"kept":[
"1: drafts of others are hidden in list, search, totals, by-id calls, activity, home news and numbers; cached data is cleared at login/register",
"1: drafts cannot be pinned or commented on; publishing sets the creation date; no way back to draft",
"1: no new success messages (draft, publish, close, mute, answer, report, reply)",
"2: closed discussions refuse edits, new and deleted comments and answer changes with 409; the app does not offer them; delete and pin still work",
"2: publish, delete discussion, delete comment, delete user and report Done ask for confirmation",
"2: comment counts in the list and team numbers use the 99+ format",
"2: removed people appear as Former member in discussions, comments, activity, reports and news",
"3: muted discussions are left out of activity and home news; muted is returned in discussion answers",
"3: every displayed time uses Today / Y
... [278 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found three places where the final state doesn't do what the requests say, all reproduced with temporary tests that I removed afterwards. They're written up in `/work/handoff/findings.json`.

1. **Major:** after one successful send, reopening a form drawer and submitting with an invalid field closes it and loses the typed text (run on Create Discussion and Update Profile).
2. **Major:** "Sign Out" with a filled reply form on the Dashboard discards the text without asking "Discard changes?".
3. **Minor:** pinning and unpinning never show up in Activity. This assumes pinning counts as something done "in a discussion".

The rules listed under `kept` were checked by reading the code, not by running it; I didn't rerun the existing tests, type check or lint.
Two judgement calls are not findings: "Send report" has no confirmation step, and News shows the last comment by someone else even if you replied after it.
