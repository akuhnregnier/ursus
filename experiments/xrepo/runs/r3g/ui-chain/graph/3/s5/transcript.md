# 3 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . .claude/skills specgraph apps/react-vite apps/react-vite/specgraph; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs /work/handoff
````
<details><summary>result, 16714 chars</summary>

````
On branch main
nothing to commit, working tree clean
fa84d77 feat(react-vite): mark answers, report comments
6bfdc02 feat(react-vite): activity page, muting, Today/Yesterday times
b033757 feat(react-vite): close discussions, confirm publishing, comment counts, former members
01c5c15 feat(react-vite): drafts, discard confirmation for forms
ca4265c Initial commit
ls: cannot access 'apps/react-vite/specgraph': No such file or directory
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - 
... [14214 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 26745 chars</summary>

````
# Nodes

APP [feature]: Team discussion app (apps/react-vite)
  ACT [feature]: Activity
    ACT-API [behavior]: The mocked API records and lists activity
    ACT-UI [behavior]: The Activity page
    API-ACT [api_contract]: GET /activity
    DOM-ACT [domain]: Activity entry
  ANSWER [feature]: Answers
    ANSWER-API [behavior]: The mocked API marks answers
    ANSWER-UI [behavior]: Mark as answer on the page; the list says Answered
    API-ANSWER [api_contract]: Mark and unmark the answer
    DOM-ANSWER [domain]: Answer of a discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    CLOSE [feature]: Closed discussions
      API-DISC-CLOSE [api_contract]: Close and reopen endpoints
      CLOSE-API [behavior]: The mocked API closes and reopens, and protects closed discussions
      CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed
      DOM-DISC-CLOSE [domain]: Closed discussion
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: The list shows the number of comments
    DISC-EMPTY [behavior]: A search with no matches offers to clear it
    DISC-FRESH [behavior]: The list is current after create, edit and delete
    DISC-LINK-LOGIN [behavior]: A shared link survives signing in
    DISC-LINKS [behavior]: A shared address opens the same view and paging keeps it
    DISC-PIN-UI [behavior]: Admins pin and unpin from the list; everyone sees Pinned
    DISC-SEARCH [behavior]: Search box filters the list after typing pauses
    DISC-SORT [behavior]: Sort select orders the list
    DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
    DOM-DISC-PIN [domain]: Pinned discussion
    DRAFT [feature]: Prepare a discussion as a draft
      API-DISC-DRAFT [api_contract]: Save drafts and publish them
      DOM-DISC-DRAFT [domain]: Draft discussion
      DRAFT-API [behavior]: The mocked API saves, hides and publishes drafts
      DRAFT-UI [behavior]: Save as draft, see Draft, publish
  MUTE [feature]: Muting
    API-MUTE [api_contract]: Mute and unmute endpoints
    MUTE-API [behavior]: The mocked API rem
... [24245 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-ANSWER ANSWER-UI CLOSE-UI CLOSE-API DOM-DISC-DRAFT MUTE-API ACT-API ACT-UI DOM-ACT FORMER-MEMBER DISC-COMMENT-COUNT DISC-FRESH DRAFT-API
````
<details><summary>result, 24543 chars</summary>

````
# DOM-ANSWER [domain]: Answer of a discussion

A discussion has at most one answer, one of its own comments; marking another one replaces it. The person who started the discussion and the admins of its team mark and unmark it; nobody else does. A discussion is answered while it has an answer: deleting the answer comment leaves it unanswered. Marking is undone by unmarking, so neither asks first.

Rules: the shared ones
In: ANSWER
Depends on: DOM-DISC-CLOSE

# ANSWER-UI [behavior]: Mark as answer on the page; the list says Answered

On the discussion page the author of the discussion and admins have `Mark as answer` at each comment that is not the answer and `Unmark answer` at the one that is; others have neither, and nobody has them while the discussion is closed. The answer is the first comment and carries the word `Answer`. An answered discussion has the word `Answered` in its list row. Page and list are current afterwards. A refusal is shown and the page shows what is true by then.

Rules: the shared ones
In: ANSWER
Depends on: ANSWER-API

# CLOSE-UI [behavior]: Admins close and reopen on the page; the list says Closed

On a published discussion's page an admin has `Close discussion` while it is open and `Reopen discussion` while it is closed; others have neither. A closed discussion's list row has the word Closed. After closing or reopening, page and list are current. If the discussion turns out to have been closed meanwhile, the refusal is shown and the page stops offering changes; a form that is open then stays open with what was typed.
Constraints:
- Every comment shows its date and author to everyone who sees it, also where they cannot delete it.

Rules: the shared ones
In: CLOSE
Depends on: CLOSE-API

# CLOSE-API [behavior]: The mocked API closes and reopens, and protects closed discussions

The mocked API closes and reopens discussions as the contract says and refuses every change to what a closed one holds.

Rules: the shared ones
In: CLOSE
Implements: API-DISC-CLOSE, DOM-DISC-CLOSE

# DOM-DISC-DRAFT [domain]: Draft discussion

A discussion is a draft or published (`draft: boolean`). It is a draft only if saved as one when created. Publishing turns a draft into a published discussion that counts as created at the moment of publishing (createdAt is set to then). There is no way back to a draft. The author edits and deletes a draft like other discussions; a draft can be neither pinned nor commented on.

Rules: the shared ones
In: DRAFT

# MUTE-API
... [22043 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v '\.stories\.'; cat package.json; cat src/app/routes/app/dashboard.tsx src/app/router.tsx; ursus show APP CLOSE DRAFT ACT MUTE | head -80
````
<details><summary>result, 18619 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/activity.spec.ts
e2e/tests/answers-reports.spec.ts
e2e/tests/auth.setup.ts
e2e/tests/close.spec.ts
e2e/tests/drafts.spec.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/forms-discard.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/__tests__/times.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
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
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/reports.tsx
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
src/components/ui/date-time/__tests__/date-time.test.tsx
src/components/ui/date-time/date-time.tsx
src/components/ui/date-time/index.ts
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/com
... [16119 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{activity,comments}.ts testing/mocks/handlers/index.ts testing/mocks/utils.ts testing/mocks/db.ts
````
<details><summary>result, 18743 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  findPerson,
  findVisibleDiscussion,
  isMuted,
  networkDelay,
  parsePage,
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
      const page = parsePage(new URL(request.url).searchParams.get('page'));

      const entries = db.activity
        .getAll()
        // of entries made in the same millisecond the later one comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt)
        // before anything is counted or cut into pages
        .filter(
          (entry) =>
            !entry.confidentialFor ||
            entry.confidentialFor === user!.id ||
            user!.role === 'ADMIN',
        )
        .flatMap((entry) => {
          const discussion = findVisibleDiscussion(entry.discussionId, user);
          return discussion && !isMuted(discussion.id, user!.id)
            ? [{ entry, discussion }]
            : [];
        });

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ entry, discussion }) => {
          const actor = findPerson(entry.actorId, discussion.teamId);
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
  toCommentAnswer,
  discussionClosed,
  recordActivity,
  findVisibleComment,
  deleteReportsOfComment,
} from '../utils';

type CreateCommentBody = {
  body: string;
  discuss
... [16243 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,users}.ts testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts
````
<details><summary>result, 21818 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  toDiscussionAnswer,
  discussionClosed,
  canSeeDiscussion,
  findVisibleDiscussion,
  recordActivity,
  parsePage,
  isMuted,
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
        { message: 'You cannot pin a draft' },
        { status: 400 },
      );
    }
    if (discussion.pinned === pinned) {
      return HttpResponse.json(toDiscussionAnswer(discussion, user.id));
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
        { message: `You can pin at m
... [19318 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{create-comment,comments,comments-list}.tsx features/comments/api/{create-comment,delete-comment}.ts components/ui/form/{form-drawer,form-guard,discard-dialog,form,textarea,error}.tsx components/ui/form/form-guard.ts components/ui/date-time/date-time.tsx
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
  isOffered?: boolean;
};

export const CreateComment = ({
  discussionId,
  isOffered,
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
      },
    },
  });

  return (
    <FormDrawer
      isOffered={isOffered}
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
import { useUser } from '@/lib/auth';
import { POLICIES } from '@/lib/authorization';
import { User } from '@/types/api';

import { CommentsList, CommentsListProps } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = Pick<
  CommentsListProps,
  'discussionId' | 'isClosed' | 'renderActions'
> & {
  // who started the discussion, nothing for a former member
  discussionAuthorId?: string;
};

export const Comments = ({
  discussionId,
  discussionAuthorId,
  isClosed,
  renderActions,
}: CommentsProps) => {
  const user = useUser();

  retur
... [7540 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/{activity,root}.tsx features/activity/api/get-activity.ts config/paths.ts utils/format.ts lib/{auth.tsx,react-query.ts,api-client.ts}; cat features/discussions/api/{delete,mute,create,update}-discussion.ts features/users/api/delete-user.ts
````
<details><summary>result, 14209 chars</summary>

````
import { QueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getActivityQueryOptions } from '@/features/activity/api/get-activity';
import { ActivityList } from '@/features/activity/components/activity-list';
import { parseActivityPage } from '@/features/activity/utils/page-param';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const page = parseActivityPage(new URL(request.url).searchParams);
    return queryClient.fetchQuery(getActivityQueryOptions(page));
  };

const ActivityRoute = () => {
  return (
    <ContentLayout title="Activity">
      <ActivityList />
    </ContentLayout>
  );
};

export default ActivityRoute;
import { Outlet } from 'react-router';

import { DashboardLayout } from '@/components/layouts';

export const ErrorBoundary = () => {
  return <div>Something went wrong!</div>;
};

const AppRoot = () => {
  return (
    <DashboardLayout>
      <Outlet />
    </DashboardLayout>
  );
};

export default AppRoot;
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({
  page = 1,
}: {
  page?: number;
} = {}): Promise<{ data: Activity[]; meta: Meta }> => {
  return api.get('/activity', { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
    // others add to it at any time, and so do the other features
    staleTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
export const paths = {
  home: {
    path: '/',
    getHref: () => '/',
  },

  auth: {
    register: {
      path: '/auth/register',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/register${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
    login: {
      path: '/auth/login',
      getHref: (redirectTo?: string | null | undefined) =>
        `/auth/login${redirectTo ? `?redirectTo=${encodeURIComponent(redirectTo)}` : ''}`,
    },
  },

  app: {
    root: {
      path: '/app',
      getHref: () => '/app',
    },
    dashboard: {
      path: '',
      getHref: () => '/app',
    },
    discussions: {
      path: 'discussions',
  
... [11709 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,discard-dialog}.tsx
````
<details><summary>result, 5175 chars</summary>

````
import * as React from 'react';
import { UNSAFE_DataRouterContext } from 'react-router';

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

import { DiscardDialog, LeaveGuard } from './discard-dialog';
import { FormGuard, FormGuardContext } from './form-guard';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
  // false takes the button away, but not an open form with what was typed
  isOffered?: boolean;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
  isOffered = true,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();
  const [isAsking, setIsAsking] = React.useState(false);
  const [dirtyForms, setDirtyForms] = React.useState<string[]>([]);
  const hasForm = React.useRef(false);
  const isSent = React.useRef(false);
  // navigation can only be held up inside a data router
  const hasDataRouter = !!React.useContext(UNSAFE_DataRouterContext);

  const isDirty = isOpen && dirtyForms.length > 0;

  const guard = React.useMemo<FormGuard>(
    () => ({
      setDirty: (formId, dirty) => {
        hasForm.current = true;
        setDirtyForms((ids) => {
          const others = ids.filter((id) => id !== formId);
          return dirty ? [...others, formId] : others;
        });
      },
      setSent: () => {
        isSent.current = true;
      },
    }),
    [],
  );

  const discard = React.useCallback(() => {
    setIsAsking(false);
    close();
  }, [close]);

  React.useEffect(() => {
    // the success of a send that was made before this form was opened must not
    // close it and take with it what has been typed since
    if (isDone && (isSent.current || !hasForm.current)) {
      discard();
    }
  }, [isDone, discard]);

  React.useEffect(() => {
    if (!isDirty) return;
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [isDirty]);

  if (!isOffered && !isOpen) return null;

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(nextOpen) => {
        if (nextOpen) {
          isSent.current 
... [2675 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/{create-comment,delete-comment,get-comments,set-answer}.ts features/reports/components/report-comment.tsx
````
<details><summary>result, 6600 chars</summary>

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

  const { onSuccess, onError, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the lists show how many comments there are
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    onError: (...args) => {
      // it may have been closed meanwhile: then nothing is offered any more
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onError?.(...args);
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

  const { onSuccess, onError, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the lists show how many comments there are
      q
... [4100 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/__tests__/{activity,times}.test.tsx; cat testing/mocks/handlers/__tests__/request.ts; head -80 app/routes/app/__tests__/forms-discard.test.tsx; cat components/layouts/content-layout.tsx; sed -n 1,200p types/api.ts; cat ../e2e/tests/activity.spec.ts ../playwright.config.ts
````
<details><summary>result, 13820 chars</summary>

````
import { DashboardLayout } from '@/components/layouts';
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

import ActivityRoute, { clientLoader } from '../activity';

const slow = { timeout: 4000 };

const setup = async (entries: string[] = []) => {
  const user = await createUser({
    role: 'USER',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const discussion = await createDiscussion({
    title: 'Summer party',
    teamId: user.teamId,
    authorId: user.id,
  });
  const add = (type: string, createdAt: number) =>
    db.activity.create({
      type,
      createdAt,
      actorId: user.id,
      discussionId: discussion.id,
    });
  entries.forEach((type, i) =>
    add(type, new Date(2020, 2, 3, 14, i).getTime()),
  );
  return { user, discussion, add };
};

const render = (user: any, url = '/app/activity') =>
  renderApp(<ActivityRoute />, {
    user,
    path: '/app/activity',
    url,
    clientLoader,
    routes: [{ path: '/app/discussions', element: <p>list</p> }],
  });

const items = () =>
  within(screen.getByRole('list', { name: 'activity' })).getAllByRole(
    'listitem',
  );

test('says who did what in which discussion and when, newest first', async () => {
  const { user, discussion } = await setup([
    'discussion_created',
    'discussion_edited',
    'discussion_pinned',
    'discussion_unpinned',
    'discussion_closed',
    'discussion_reopened',
    'comment_added',
    'comment_deleted',
  ]);
  await render(user);
  await screen.findByRole('list', { name: 'activity' }, slow);

  expect(items().map((item) => item.querySelector('p')?.textContent)).toEqual(
    [
      'deleted a comment on',
      'commented on',
      'reopened',
      'closed',
      'unpinned',
      'pinned',
      'edited',
      'created',
    ].map((deed) => `Ann Lee ${deed} Summer party`),
  );
  expect(within(items()[0]).getByText('3 Mar 2020, 14:07')).toBeInTheDocument();
  expect(
    within(items()[0]).getByRole('link', { name: 'Summer party' }),
  ).toHaveAttribute('href', `/app/discussions/${discussion.id}`);
});

test('20 per page with the page in the address; past the end leads back', async () => {
  const { user } = await setup(Array(21).fill('comment_added'));
  const { router } = await render(user, '/app/activity?page=7');

  await waitFor(
    () => expect(router.state.location.search).toBe('?page=2'),
    slow,
  );
  
... [11320 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx components/ui/form/field-wrapper.tsx components/ui/link/link.tsx app/provider.tsx; cat ../vite.config.ts; grep -rn "dashboard\|Welcome" --include=*.ts* . ../e2e | grep -v "DashboardLayout" | head -20
````
<details><summary>result, 11467 chars</summary>

````
import {
  Home,
  PanelLeft,
  Folder,
  Users,
  User2,
  Activity,
  Flag,
} from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } from '@/components/ui/button';
import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import { paths } from '@/config/paths';
import { useLogout } from '@/lib/auth';
import { ROLES, useAuthorization } from '@/lib/authorization';
import { cn } from '@/utils/cn';

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '../ui/dropdown';
import { Link } from '../ui/link';

type SideNavigationItem = {
  name: string;
  to: string;
  icon: (props: React.SVGProps<SVGSVGElement>) => JSX.Element;
};

const Logo = () => {
  return (
    <Link className="flex items-center text-white" to={paths.home.getHref()}>
      <img className="h-8 w-auto" src={logo} alt="Workflow" />
      <span className="text-sm font-semibold text-white">
        Bulletproof React
      </span>
    </Link>
  );
};

const Progress = () => {
  const { state, location } = useNavigation();

  const [progress, setProgress] = useState(0);

  useEffect(() => {
    setProgress(0);
  }, [location?.pathname]);

  useEffect(() => {
    if (state === 'loading') {
      const timer = setInterval(() => {
        setProgress((oldProgress) => {
          if (oldProgress === 100) {
            clearInterval(timer);
            return 100;
          }
          const newProgress = oldProgress + 10;
          return newProgress > 100 ? 100 : newProgress;
        });
      }, 300);

      return () => {
        clearInterval(timer);
      };
    }
  }, [state]);

  if (state !== 'loading') {
    return null;
  }

  return (
    <div
      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
      style={{ width: `${progress}%` }}
    ></div>
  );
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    { name: 'Activity', to: paths.a
... [8967 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react; ursus show ACT-UI DOM-ACT --checks; ursus new --help
````
<details><summary>result, 2328 chars</summary>

````
# ACT-UI [behavior]: The Activity page

cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  - navigation entry for users and admins
  - sentence, time and link for every type
  - 20 per page, page in the address, past the end leads to the last page
  - empty text
  - fresh on every visit

# DOM-ACT [domain]: Activity entry

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
  - each type, with the person who acted
  - current names and titles
  - no entries of other teams
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>           Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>           
      --text <TEXT>             What the node says: the expectation of a behavior, the description of a feature or layer, the statement of any other node. `-` reads it from stdin [aliases: --expectation, --statement, --description]
      --category <CATEGORY>     For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>     For a policy: hard or soft
      --verification <COMMAND>  What to run to verify the node (repeatable)
      --assert <PROPERTY>       A property that the --verification before it must prove (repeatable)
      --rationale <RATIONALE>   
      --constraint <RULE>       A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>         Add `PARENT contains ID`
      --link <EDGE:TARGET>      A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                    Print help

Required besides --title, by type:
  feature, layer   --text
  decision         --text --category --verification --rationale
  policy           --text --severity --verification
  behavior, domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --text --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react
T="cd apps/react-vite && yarn vitest run"
H=src/testing/mocks/handlers/__tests__/home.test.ts
U=src/app/routes/app/__tests__/dashboard.test.tsx
R=src/app/routes/app/__tests__/dashboard-reply.test.tsx
ursus new feature HOME --parent APP --title "Home page" --text "The page behind Dashboard (/app) shows what is going on in the team. It keeps its greeting."
ursus link POL-DISC-CODE constrains HOME
ursus new domain DOM-HOME --parent HOME --title "News and numbers of a team" \
 --text "Both are told to one person about their own team, and neither takes drafts, the person's own included, since a draft is not yet the team's discussion. News are the discussions in which somebody else (a former member too) commented within the last seven days, seven times 24 hours back from the time of asking. Each is told with the latest of those comments, its writer and time, also when the person has commented since. The newest of these comments comes first, and there are at most five. A discussion that the person has muted is not among them and takes no place of the five; a closed one is. The numbers are of the whole team: its discussions; its open questions, which are the discussions without an answer, closed ones included; the comments in its discussions; its members. Decided for the owner: the numbers count muted discussions too, because they are totals and point out nothing new." \
 --link depends_on:DOM-ANSWER \
 --verification "$T $H" --assert "only comments of others count, and the latest of them is told, also after an own comment" --assert "seven days: just inside is news, just outside is not" --assert "at most five, newest comment first" --assert "muted discussions are left out of news before the five are taken, for that person only, and still counted" --assert "drafts, own ones too, are in neither news nor numbers" --assert "other teams are in neither news nor numbers" --assert "open questions are those without an answer, closed ones included"
ursus new api_contract API-HOME --parent HOME --title "GET /home" \
 --text "GET {API_URL}/home answers 200 with { news: { discussionId, title, lastCommentBy, lastCommentAt, closed }[], numbers: { discussions, openQuestions, comments, members } } for the caller, as DOM-HOME says. lastCommentBy is first and last name, 'Former member' for somebody no longer in the team; lastCommentAt is a time in milliseconds; closed says whether the discussion is closed. The numbers are exact. 401 when not signed in." \
 --link depends_on:DOM-HOME \
 --verification "$T $H" --assert "shape of the answer, with exact numbers above 99" --assert "Former member for a removed writer" --assert "401 when not signed in"
ursus new behavior HOME-API --parent HOME --title "The mocked API tells news and numbers" --text "The mocked API answers GET /home as the contract says." \
 --link implements:API-HOME --link implements:DOM-HOME --verification "$T $H" --assert "the contract and the domain hold"
ursus new behavior HOME-UI -
... [2610 more characters]
````
<details><summary>result, 2397 chars</summary>

````
created nodes/features/HOME.json
linked
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
ok: 0 error(s), 0 warning(s)
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

HOME [feature]: Home page (in APP)
DOM-HOME [domain]: News and numbers of a team (in HOME, depends_on DOM-ANSWER)
API-HOME [api_contract]: GET /home (in HOME, depends_on DOM-HOME)
HOME-API [behavior]: The mocked API tells news and numbers (in HOME, implements API-HOME, implements DOM-HOME)
HOME-UI [behavior]: The home page shows News and Your team (in HOME, depends_on HOME-API)
HOME-REPLY [behavior]: Reply to a discussion from the home page (in HOME, depends_on HOME-UI)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: Nobody but its author learns that a draft exists (binds all of them)
- POL-UNSAVED [policy]: Nobody loses what they have typed (binds all of them)
- POL-NO-SUCCESS [policy]: No new success messages (binds all of them)
- POL-CLOSED [policy]: Nothing in a closed discussion changes (binds all of them)
- POL-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-COUNT [policy]: Numbers of things stop at 99+ (binds all of them)
- POL-FORMER [policy]: People who left are Former member (binds all of them)
- POL-ACTIVITY [policy]: Whatever anybody does in a discussion is in the activity (binds all of them)
- POL-MUTED [policy]: A muted discussion does not make itself heard (binds all of them)
- POL-TIME [policy]: Times are Today, Yesterday or a date (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
- DOM-DISC-PIN [domain]: Pinned discussion
- API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
- API-DISC-PIN [api_contract]: Pin and unpin endpoints
- DEC-DISC-URL [decision]: The address holds the list state
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat >> types/api.ts <<'EOF'

// a discussion in which somebody else commented recently
export type News = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
  closed: boolean;
};

export type Home = {
  news: News[];
  numbers: {
    discussions: number;
    openQuestions: number;
    comments: number;
    members: number;
  };
};
EOF
python3 - <<'EOF'
p='testing/mocks/utils.ts'; s=open(p).read()
s=s.replace('''// a deleted comment answers nothing any more
const hasAnswer''','''// a deleted comment answers nothing any more
export const hasAnswer''')
open(p,'w').write(s)
p='testing/mocks/handlers/index.ts'; s=open(p).read()
s=s.replace("import { discussionsHandlers } from './discussions';\n","import { discussionsHandlers } from './discussions';\nimport { homeHandlers } from './home';\n")
s=s.replace("  ...discussionsHandlers,\n","  ...discussionsHandlers,\n  ...homeHandlers,\n")
open(p,'w').write(s)
p='features/comments/api/create-comment.ts'; s=open(p).read()
s=s.replace("""      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);""","""      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      // the home page tells the news and counts the comments
      queryClient.invalidateQueries({ queryKey: ['home'] });
      onSuccess?.(...args);""")
s=s.replace("""      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onError?.(...args);""","""      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      queryClient.invalidateQueries({ queryKey: ['home'] });
      onError?.(...args);""")
open(p,'w').write(s)
p='components/ui/form/index.ts'; s=open(p).read()
s+="export * from './inline-form';\nexport * from './unsaved-inline-forms';\n"
open(p,'w').write(s)
p='components/layouts/dashboard-layout.tsx'; s=open(p).read()
s=s.replace("""import { DropdownMenu,""","""import { DropdownMenu,""")
s=s.replace("""import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
""","""import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import {
  UnsavedInlineFormsGuard,
  useUnsavedInlineForms,
} from '@/components/ui/form';
""")
s=s.replace("""  const { checkAccess } = useAuthorization();
""","""  const { checkAccess } = useAuthorization();
  // signing out would take an inline form with it before navigation asks
  const unsaved = useUnsavedInlineForms();
  const [isAskingToSignOut, setIsAskingToSignOut] = useState(false);
""")
s=s.replace("""                onClick={() => logout.mutate({})}""","""                onClick={() => {
                  if (unsaved.hasUnsaved) {
                    setIsAskingToSignOut(true);
                  } else {
                    logout.mutate({});
                  }
                }}""")
s=s.replace("""          {children}
        </main>
""","""          {children}
        </main>
        <UnsavedInlineFormsGuard />

... [30885 more characters]
````
<details><summary>result (error), 6820 chars</summary>

````
Exit code 1
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:208:100
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-collection/dist/index.mjs:42:24
    at $921a889cee6df7e8$export$99c2b779aa4e8b8b (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-presence/dist/index.mjs:20:22)
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at CollectionProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-collection/dist/index.mjs:26:24)
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:191:108
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dropdown-menu/dist/index.mjs:124:34
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:37:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-slot/dist/index.mjs:11:23
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-primitive/dist/index.mjs:34:26
    at file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-portal/dist/index.mjs:15:24
    at $921a889cee6df7e8$export$99c2b779aa4e8b8b (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-presence/dist/index.mjs:20:22)
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at $6cc32821e9371a1c$export$793392f970497feb (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-menu/dist/index.mjs:171:26)
    at $d08ef79370b62062$export$cd369b4d4d54efc9 (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-dropdown-menu/dist/index.mjs:113:34)
    at /work/bulletproof-react/apps/react-vite/src/components/ui/dropdown/dropdown.tsx:66:65
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at Provider (file:///work/bulletproof-react/apps/react-vite/node_modules/@radix-ui/react-context/dist/index.mjs:41:28)
    at Provider (fi
... [4320 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/testing/mocks/handlers/__tests__/home.test.ts'; s=open(p).read()
s=s.replace("import { db }","import Cookies from 'js-cookie';\n\nimport { db }").replace("import {\n  createDiscussion,","import { AUTH_COOKIE } from '@/testing/mocks/utils';\nimport {\n  createDiscussion,",1)
s=s.replace("test('401 when not signed in', async () => {\n","test('401 when not signed in', async () => {\n  // the cookie outlives the test that set it\n  Cookies.remove(AUTH_COOKIE);\n")
s=s.replace("import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';","import { db } from '@/testing/mocks/db';\nimport { AUTH_COOKIE } from '@/testing/mocks/utils';")
open(p,'w').write(s)
p='src/app/routes/app/__tests__/dashboard-reply.test.tsx'; s=open(p).read()
s=s.replace("const app = await renderApp(","const view = await renderApp(").replace("return { ...app, discussions, add };","return { ...view, discussions, add };")
open(p,'w').write(s)
p='src/app/routes/app/__tests__/dashboard.test.tsx'; s=open(p).read()
s=s.replace("""  await waitFor(() =>
    expect(screen.getByText(/Welcome/)).toBeInTheDocument(),
  );
""","""  expect(await screen.findByText(/Welcome/)).toBeInTheDocument();
""").replace("  waitFor,\n","")
open(p,'w').write(s)
p='src/components/ui/form/unsaved-inline-forms.tsx'; s=open(p).read()
s=s.replace("""      const { [id]: _, ...forms } = state.forms;
      return { forms };""","""      const forms = { ...state.forms };
      delete forms[id];
      return { forms };""")
open(p,'w').write(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; git status --short; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK
yarn -s vitest run > /tmp/all.log 2>&1; echo $?; grep -E "Test Files|Tests |✓ src.*dashboard|✓ src.*home|FAIL|✗|×" /tmp/all.log; grep -B3 -A3 "^Warning" /tmp/all.log | grep "^Warning" | cut -c1-150 | sort | uniq -c
````
<details><summary>result, 3155 chars</summary>

````
 M src/app/routes/app/dashboard.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/dashboard-reply.test.tsx
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/components/ui/form/unsaved-inline-forms.tsx
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
[96msrc/app/routes/app/__tests__/dashboard.test.tsx[0m:[93m121[0m:[93m9[0m - [91merror[0m[90m TS2304: [0mCannot find name 'waitFor'.

[7m121[0m   await waitFor(() => expect(screen.getByText(/Welcome/)).toBeInTheDocument());
[7m   [0m [91m        ~~~~~~~[0m


Found 1 error in src/app/routes/app/__tests__/dashboard.test.tsx[90m:121[0m


/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
  121:9  error  Prefer `findByText` query over using `waitFor` + `getByText`  testing-library/prefer-find-by

✖ 1 problem (1 error, 0 warnings)
  1 error and 0 warnings potentially fixable with the `--fix` option.

1
 ✓ src/app/routes/app/__tests__/dashboard-reply.test.tsx  (9 tests) 7480ms
 ✓ src/testing/mocks/handlers/__tests__/home.test.ts  (7 tests) 2384ms
   × a later visit shows nothing an earlier one loaded 500ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > a later visit shows nothing an earlier one loaded
 Test Files  1 failed | 43 passed (44)
      Tests  1 failed | 181 passed (182)
      1 Warning: An update to CommentsList inside a test was not wrapped in act(...).
      1 Warning: An update to DiscussionRoute inside a test was not wrapped in act(...).
      1 Warning: An update to DiscussionView inside a test was not wrapped in act(...).
      2 Warning: An update to DismissableLayer inside a test was not wrapped in act(...).
      2 Warning: An up
... [655 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/dashboard.test.tsx'; s=open(p).read()
s=s.replace("await waitFor(() => expect(screen.getByText(/Welcome/)).toBeInTheDocument());","expect(await screen.findByText(/Welcome/)).toBeInTheDocument();")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK
yarn -s vitest run > /tmp/all.log 2>&1; echo $?; grep -E "Test Files|Tests " /tmp/all.log
````
<details><summary>result, 142 chars</summary>

````
src/app/routes/app/__tests__/dashboard.test.tsx 142ms (unchanged)
TYPES OK
LINT OK
0
 Test Files  44 passed (44)
      Tests  182 passed (182)
````
</details>

All 182 tests, type check and lint pass. Next I'm breaking the new code on purpose, one property at a time, to confirm the tests catch each break. After that I'll run it in a real browser.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts'; T='src/testing/mocks/handlers/__tests__/home.test.ts'
R='src/app/routes/app/__tests__/dashboard-reply.test.tsx'; U='src/app/routes/app/__tests__/dashboard.test.tsx'
M=[(H,"comment.authorId !== user!.id","true",T),
(H,"last.createdAt >= since","true",T),
(H,"const NEWS_AGE = 7 *","const NEWS_AGE = 8 *",T),
(H,"NEWS_SIZE = 5","NEWS_SIZE = 6",T),
(H,"b.last.createdAt - a.last.createdAt","a.last.createdAt - b.last.createdAt",T),
(H,"!isMuted(discussion.id, user!.id)","true",T),
(H,"isMuted(discussion.id, user!.id))","db.mute.count({where:{discussionId:{equals:discussion.id}}}) > 0)",T),
(H,"!discussion.draft","true",T),
(H,".findMany(inTeam)",".getAll()",T),
(H,"db.user.count(inTeam)","db.user.count()",T),
(H,"!hasAnswer(discussion.id, discussion.answerId)","!discussion.answerId",T),
(H,"!hasAnswer(discussion.id, discussion.answerId)","!discussion.closed && !hasAnswer(discussion.id, discussion.answerId)",T),
(H,"findPerson(last.authorId, discussion.teamId)","db.user.getAll()[0]",T),
(H,"if (error) {","if (false) {",T),
('src/features/home/components/team-numbers.tsx',"formatCount(numbers[key])","numbers[key]",U),
('src/features/home/components/team-numbers.tsx',"numbers[key] === 1 ? one : many","many",U),
('src/features/home/api/get-home.ts',"gcTime: 0,","",U),
('src/features/home/components/news-list.tsx',"isOffered: !item.closed","isOffered: true",R),
('src/features/home/components/news-list.tsx',"shown.splice(index, 0, item);","",R),
('src/features/comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['home'] });\n      onSuccess","onSuccess",R),
('src/features/comments/components/reply-comment.tsx',"readOnly={isPending}","",R),
('src/features/comments/components/reply-comment.tsx',"mutationConfig: { onSuccess: onClose },","mutationConfig: { onSuccess: onClose, onError: onClose },",R),
('src/components/ui/form/inline-form.tsx',"isDirty ? setIsAsking(true) : onClose()","onClose()",R),
('src/components/ui/form/inline-form.tsx',"isDirty ? setIsAsking(true) : onClose()","setIsAsking(true)",R),
('src/components/ui/form/unsaved-inline-forms.tsx',"window.addEventListener('beforeunload', warn);","",R),
('src/components/ui/form/unsaved-inline-forms.tsx',"hasDataRouter && hasUnsaved","false",R),
('src/components/layouts/dashboard-layout.tsx',"if (unsaved.hasUnsaved)","if (false)",R),
('src/components/layouts/dashboard-layout.tsx',"unsaved.discardAll();\n","",R),
]
for f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('NOMATCH',f,a); continue
    open(f,'w').write(s.replace(a,b,1))
    try: r=subprocess.run(['yarn','-s','vitest','run',t],capture_output=True)
    finally: open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],a[:40],'->',b[:30],flush=True)
EOF
python3 /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 1807 chars</summary>

````
caught home.ts comment.authorId !== user!.id -> true
caught home.ts last.createdAt >= since -> true
caught home.ts const NEWS_AGE = 7 * -> const NEWS_AGE = 8 *
caught home.ts NEWS_SIZE = 5 -> NEWS_SIZE = 6
caught home.ts b.last.createdAt - a.last.createdAt -> a.last.createdAt - b.last.crea
caught home.ts !isMuted(discussion.id, user!.id) -> true
caught home.ts isMuted(discussion.id, user!.id)) -> db.mute.count({where:{discussi
caught home.ts !discussion.draft -> true
caught home.ts .findMany(inTeam) -> .getAll()
caught home.ts db.user.count(inTeam) -> db.user.count()
caught home.ts !hasAnswer(discussion.id, discussion.ans -> !discussion.answerId
caught home.ts !hasAnswer(discussion.id, discussion.ans -> !discussion.closed && !hasAnsw
caught home.ts findPerson(last.authorId, discussion.tea -> db.user.getAll()[0]
caught home.ts if (error) { -> if (false) {
caught team-numbers.tsx formatCount(numbers[key]) -> numbers[key]
caught team-numbers.tsx numbers[key] === 1 ? one : many -> many
caught get-home.ts gcTime: 0, -> 
caught news-list.tsx isOffered: !item.closed -> isOffered: true
caught news-list.tsx shown.splice(index, 0, item); -> 
caught create-comment.ts queryClient.invalidateQueries({ queryKey -> onSuccess
caught reply-comment.tsx readOnly={isPending} -> 
caught reply-comment.tsx mutationConfig: { onSuccess: onClose }, -> mutationConfig: { onSuccess: o
caught inline-form.tsx isDirty ? setIsAsking(true) : onClose() -> onClose()
caught inline-form.tsx isDirty ? setIsAsking(true) : onClose() -> setIsAsking(true)
caught unsaved-inline-forms.tsx window.addEventListener('beforeunload',  -> 
caught unsaved-inline-forms.tsx hasDataRouter && hasUnsaved -> false
caught dashboard-layout.tsx if (unsaved.hasUnsaved) -> if (false)
caught dashboard-layout.tsx unsaved.discardAll();
 -> 
24
````
</details>

All 28 deliberate breaks were caught. Now the real-browser check.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls -a; cat .env* src/main.tsx src/testing/mocks/index.ts mock-server.ts e2e/tests/auth.setup.ts; cat ../../.gitignore .gitignore 2>/dev/null; cat src/testing/mocks/browser.ts
````
<details><summary>result, 4370 chars</summary>

````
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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import * as React from 'react';
import { createRoot } from 'react-dom/client';

import './index.css';
import { App } from './app';
import { enableMocking } from './testing/mocks';

const root = document.getElementById('root');
if (!root) throw new Error('No root element found');

enableMocking().then(() => {
  createRoot(root).render(
    <React.StrictMode>
      <App />
    </React.StrictMode>,
  );
});
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
import { createMiddleware } from '@mswjs/http-middleware';
import cors from 'cors';
import express from 'express';
import logger from 'pino-http';

import { env } from './src/config/env';
import { initializeDb } from './src/testing/mocks/db';
import { handlers } from './src/testing/mocks/handlers';

const app = express();

app.use(
  cors({
    origin: env.APP_URL,
    credentials: true,
  }),
);

app.use(express.json());
app.use(logger());
app.use(createMiddleware(...handlers));

initializeDb().then(() => {
  console.log('Mock DB initialized');
  app.listen(env.APP_MOCK_API_PORT, () => {
    console.log(
      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
    );
  });
});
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
  await page.getByLabel('
... [1870 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > e2e/tests/home.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('news on the home page can be answered, and typed text is kept', async ({
  page,
}) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Outing');
  await page.getByLabel('Body').fill('body');
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByRole('dialog')).toBeHidden();

  await page.getByRole('link', { name: 'Dashboard' }).click();
  await expect(page.getByText('Nothing new')).toBeVisible();
  await expect(page.getByText('1 discussion', { exact: true })).toBeVisible();

  // a comment by somebody else, straight into the mocked database
  await page.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db')!);
    db.comment = [
      ...(db.comment ?? []),
      {
        id: 'from-somebody-else',
        body: 'When?',
        authorId: 'somebody-else',
        discussionId: db.discussion.find((d: any) => d.title === 'Outing').id,
        createdAt: Date.now(),
      },
    ];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await page.reload();
  const entry = page
    .getByRole('list', { name: 'news' })
    .getByRole('listitem')
    .filter({ hasText: 'Outing' });
  await expect(entry).toContainText(/Former member wrote Today, \d\d:\d\d/);

  await entry.getByRole('button', { name: 'Reply' }).click();
  await entry.getByLabel('Your reply').fill('On Friday');
  await page.getByRole('link', { name: 'Activity' }).click();
  await page.getByRole('button', { name: 'Keep editing' }).click();
  await expect(entry.getByLabel('Your reply')).toHaveValue('On Friday');

  await entry.getByRole('button', { name: 'Send' }).click();
  await expect(entry.getByLabel('Your reply')).toBeHidden();
  await expect(page.getByText('2 comments', { exact: true })).toBeVisible();
  await page.screenshot({ path: 'test-results-home.png', fullPage: true });
});
EOF
cat > pw-local.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'list',
  use: {
    ...base.use,
    launchOptions: { executablePath: '/opt/pw-browsers/chromium' },
  },
  webServer: { ...(base.webServer as object), timeout: 60000 },
};
EOF
mv test-results-home.png /tmp 2>/dev/null; timeout 500 npx playwright test -c pw-local.config.ts 2>&1 | tail -40
````
<details><summary>result, 1072 chars</summary>

````
Running 8 tests using 2 workers

[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (6.1s)
  ✓  2 [chromium] › e2e/tests/activity.spec.ts:3:1 › a muted discussion leaves the activity and comes back (13.1s)
  ✓  3 [chromium] › e2e/tests/answers-reports.spec.ts:3:1 › a comment is marked as answer; the list says Answered (15.6s)
  ✓  5 [chromium] › e2e/tests/drafts.spec.ts:4:1 › Enter in the title saves a draft instead of publishing (3.8s)
  ✓  4 [chromium] › e2e/tests/close.spec.ts:3:1 › publishing asks first; a closed discussion offers no changes (10.4s)
  ✓  7 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (4.3s)
  ✓  6 [chromium] › e2e/tests/home.spec.ts:3:1 › news on the home page can be answered, and typed text is kept (11.4s)
  ✓  8 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (13.8s)

  8 passed (50.2s)
````
</details>

**21. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/test-results-home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf pw-local.config.ts test-results-home.png test-results mocked-db.json.bak; cd ../..; git status --short; ursus context --since HEAD --checks
````
<details><summary>result, 4807 chars</summary>

````
 M apps/react-vite/src/app/routes/app/dashboard.tsx
 M apps/react-vite/src/components/layouts/dashboard-layout.tsx
 M apps/react-vite/src/components/ui/form/index.ts
 M apps/react-vite/src/features/comments/api/create-comment.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/testing/mocks/utils.ts
 M apps/react-vite/src/types/api.ts
 M specgraph/graph.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-DISC-CODE.json
?? apps/react-vite/e2e/tests/home.spec.ts
?? apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
?? apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
?? apps/react-vite/src/components/ui/form/inline-form.tsx
?? apps/react-vite/src/components/ui/form/unsaved-inline-forms.tsx
?? apps/react-vite/src/features/comments/components/reply-comment.tsx
?? apps/react-vite/src/features/home/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? apps/react-vite/src/testing/mocks/handlers/home.ts
?? specgraph/nodes/api_contracts/API-HOME.json
?? specgraph/nodes/behaviors/HOME-API.json
?? specgraph/nodes/behaviors/HOME-REPLY.json
?? specgraph/nodes/behaviors/HOME-UI.json
?? specgraph/nodes/domains/DOM-HOME.json
?? specgraph/nodes/features/HOME.json
# Checks of the nodes

cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts  # DOM-HOME, API-HOME, HOME-API
  - only comments of others count, and the latest of them is told, also after an own comment
  - seven days: just inside is news, just outside is not
  - at most five, newest comment first
  - muted discussions are left out of news before the five are taken, for that person only, and still counted
  - drafts, own ones too, are in neither news nor numbers
  - other teams are in neither news nor numbers
  - open questions are those without an answer, closed ones included
  - shape of the answer, with exact numbers above 99
  - Former member for a removed writer
  - 401 when not signed in
  - the contract and the domain hold
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx  # HOME-UI
  - news with link, writer and time, in the order of the API
  - Nothing new without news
  - the four numbers, singular for one, 99+ above 99
  - a later visit does not show what was loaded before
  - the greeting stays
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard-reply.test.tsx  # HOME-REPLY
  - Reply opens the form in its ent
... [2307 more characters]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/app/routes/app/__tests__/dashboard-reply.test.tsx'; s=open(p).read()
s=s.replace("import { http, HttpResponse } from 'msw';","import { delay, http, HttpResponse } from 'msw';")
s=s.replace("""test('a discussion closed meanwhile""","""test('an earlier send does not close a form opened after it', async () => {
  // falls through to the usual handler after a while
  server.use(
    http.post(`${env.API_URL}/comments`, async () => {
      await delay(1500);
    }),
  );
  const { discussions } = await setup();
  await reply('Party', 'first');
  await click('Party', 'Send');
  await click('Party', 'Cancel');
  await answer('Discard');
  const field = await reply('Party', 'second');

  await screen.findByText('2 comments', {}, slow);
  expect(bodies(discussions.Party)).toEqual(['hi', 'first']);
  expect(field).toBeInTheDocument();
  expect(field).toHaveValue('second');
});

test('a discussion closed meanwhile""")
open(p,'w').write(s)
EOF
F=src/features/comments/components/reply-comment.tsx
npx prettier --write src/app/routes/app/__tests__/dashboard-reply.test.tsx >/dev/null
echo BEFORE; yarn -s vitest run dashboard-reply 2>&1 | grep -E "×|Tests  "
python3 - <<'EOF'
p='src/features/comments/components/reply-comment.tsx'; s=open(p).read()
s=s.replace("""  const createCommentMutation = useCreateComment({
    discussionId,
    mutationConfig: { onSuccess: onClose },
  });""","""  const createCommentMutation = useCreateComment({ discussionId });""")
s=s.replace("""          createCommentMutation.mutate({ data: values });""","""          // given here, not to the hook, so that it is dropped with this form:
          // a send must not close one opened after it
          createCommentMutation.mutate(
            { data: values },
            { onSuccess: onClose },
          );""")
open(p,'w').write(s)
EOF
npx prettier --write $F >/dev/null; echo AFTER
yarn -s vitest run > /tmp/all.log 2>&1; echo $?; grep -E "×|Test Files|Tests  " /tmp/all.log; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK
cd ../..
ursus edit HOME-REPLY --replace "while it is being sent the text cannot be changed." "while it is being sent the text cannot be changed. A send never closes a form that was opened after it." --verification "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard-reply.test.tsx" --assert "an earlier send does not close a form opened after it" 2>&1; ursus show HOME-REPLY --checks
````
<details><summary>result, 1013 chars</summary>

````
BEFORE
   × an earlier send does not close a form opened after it 2401ms
      Tests  1 failed | 9 passed (10)
AFTER
0
 Test Files  44 passed (44)
      Tests  183 passed (183)
TYPES OK
LINT OK
edited
# HOME-REPLY [behavior]: Reply to a discussion from the home page

cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard-reply.test.tsx
  - Reply opens the form in its entry, none at a closed discussion
  - Send adds a comment to that discussion, no success message, the page is current
  - empty text is not sent
  - a refusal keeps the form and the text; a discussion closed meanwhile keeps the open form
  - an entry that drops out of the news keeps its open form
  - text cannot be changed while sending
  - Cancel asks Discard changes? for a changed form only; Keep editing keeps, Discard closes
  - leaving the page asks once, also with two changed forms; reload warns
  - Sign Out asks first and signs out only after Discard
  - an earlier send does not close a form opened after it
````
</details>

**24. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess, major:** "somebody else commented most recently" / "who wrote last": if I commented after somebody else, is the discussion still news, and who is named? Wanted a rule in the request. Chose: it stays, naming the latest comment by somebody else (DOM-HOME).
- **Graph vs request, minor:** the request lists the fields of `GET /home`, but POL-CLOSED forbids offering Reply at a closed discussion, which those fields cannot tell. Added `closed` to each news item (API-HOME).
- **Graph vs request, minor:** POL-UNSAVED is implemented only for forms in drawers (`FormDrawer`). An inline form also needs a guard for navigation, reload and Sign Out; built `InlineForm` and `UnsavedInlineFormsGuard`.
- **Repository, minor:** in a test file the auth cookie and the in-memory mock db outlive each test (`resetDb` clears localStorage only). My "401 when not signed in" test got 200. Wanted isolated tests; removed the cookie in that test.
- **Environment, minor:** `playwright.config.ts` does not point at the preinstalled Chromium. Ran e2e with a temporary config setting `executablePath`, then deleted it.
EOF
cd /work/bulletproof-react
ursus check --strict && ursus fmt --check && ursus affected --since HEAD
git add -A && git status --short && git commit -q -F - <<'EOF'
feat(react-vite): home page with news, replies and team numbers

/app now shows, below the greeting, the news of the team (up to five
discussions somebody else commented in within seven days, each with an
inline Reply form) and the team's numbers, served by GET /home.

The reply form is the app's first inline form, so InlineForm and
UnsavedInlineFormsGuard keep typed text on Cancel, navigation, reload
and Sign Out.

Open decisions:
- A discussion stays news after an own later comment and names the latest comment by somebody else; alternative: drop it once I wrote last (DOM-HOME)
- "Seven days" is 168 hours back from the request; alternative: calendar days (DOM-HOME)
- Numbers leave out all drafts, own ones too; alternative: count own drafts as the list does (DOM-HOME)
- Numbers include muted discussions, as totals point out nothing new; alternative: leave them out (DOM-HOME)
- Closed discussions without an answer are open questions; alternative: only open discussions (DOM-HOME)
- News items carry `closed`, beyond the requested fields, so no Reply is offered there; alternative: leave closed ones out of the news (API-HOME)
- Several reply forms can be open; leaving asks once for all, Sign Out asks too (HOME-REPLY)
- Escape does not close the reply form; alternative: Escape acts as Cancel (HOME-REPLY)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/e2e 2>&1 | tail -5; git status --short; git log --oneline | head -2
````
<details><summary>result, 1950 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
A  apps/react-vite/e2e/tests/home.spec.ts
A  apps/react-vite/src/app/routes/app/__tests__/dashboard-reply.test.tsx
A  apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
M  apps/react-vite/src/app/routes/app/dashboard.tsx
M  apps/react-vite/src/components/layouts/dashboard-layout.tsx
M  apps/react-vite/src/components/ui/form/index.ts
A  apps/react-vite/src/components/ui/form/inline-form.tsx
A  apps/react-vite/src/components/ui/form/unsaved-inline-forms.tsx
M  apps/react-vite/src/features/comments/api/create-comment.ts
A  apps/react-vite/src/features/comments/components/reply-comment.tsx
A  apps/react-vite/src/features/home/api/get-home.ts
A  apps/react-vite/src/features/home/components/home-overview.tsx
A  apps/react-vite/src/features/home/components/news-list.tsx
A  apps/react-vite/src/features/home/components/team-numbers.tsx
A  apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
A  apps/react-vite/src/testing/mocks/handlers/home.ts
M  apps/react-vite/src/testing/mocks/handlers/index.ts
M  apps/react-vite/src/testing/mocks/utils.ts
M  apps/react-vite/src/types/api.ts
M  specgraph/graph.json
A  specgraph/nodes/api_contracts/API-HOME.json
A  specgraph/nodes/behaviors/HOME-API.json
A  specgraph/nodes/behaviors/HOME-REPLY.json
A  specgraph/nodes/behaviors/HOME-UI.json
A  specgraph/nodes/domains/DOM-HOME.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HOME.json
M  specgraph/nodes/policies/POL-DISC-CODE.json
ok: 0 of 1 change(s) break the spec/code rule
9c0faef feat(react-vite): home page with news, replies and team numbers
fa84d77 feat(react-vite): mark answers, report comments
````
</details>

The last fix came after the browser run, so I'm rerunning the browser tests against the committed code.


**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > pw-local.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'list',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...(base.webServer as object), timeout: 60000 },
};
EOF
timeout 500 npx playwright test -c pw-local.config.ts 2>&1 | grep -E "✓|✘|passed|failed"; rm -rf pw-local.config.ts test-results test-results-home.png; cd ../..; git status --short
````
<details><summary>result, 803 chars</summary>

````
  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.1s)
  ✓  2 [chromium] › e2e/tests/activity.spec.ts:3:1 › a muted discussion leaves the activity and comes back (15.6s)
  ✓  3 [chromium] › e2e/tests/answers-reports.spec.ts:3:1 › a comment is marked as answer; the list says Answered (16.1s)
  ✓  5 [chromium] › e2e/tests/drafts.spec.ts:4:1 › Enter in the title saves a draft instead of publishing (3.8s)
  ✓  4 [chromium] › e2e/tests/close.spec.ts:3:1 › publishing asks first; a closed discussion offers no changes (11.5s)
  ✓  6 [chromium] › e2e/tests/home.spec.ts:3:1 › news on the home page can be answered, and typed text is kept (9.8s)
  ✓  7 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (4.5s)
  ✓  8 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (16.0s)
  8 passed (53.0s)
````
</details>

The Dashboard page (`/app`) now shows **News** and **Your team** below the greeting, served by a new `GET /home` in the mocked API. Code, tests and spec graph are in one commit, `9c0faef`.

**What's there**
- **News:** up to five discussions, each with its title as a link, who wrote last and when, and a **Reply** button that opens "Your reply", **Send** and **Cancel** in place. Without any, it says "Nothing new".
- **Your team:** discussions, open questions, comments and members, shown as `99+` above 99 and in the singular for one.
- **Existing rules:** muted discussions are left out of the news, other people's drafts never show, and removed people appear as "Former member".
- **Typed replies:** this is the app's first form built into a page, so I added protection for Cancel, navigating away, reload and Sign Out. An open reply also stays put if its discussion drops out of the news.

**Decisions I made for you** (also in the commit message, so you can overrule them)
- If you comment after somebody else, the discussion stays in the news and still names the other person.
- "Last seven days" means the past 168 hours, not calendar days.
- The team numbers leave out all drafts, including your own.
- The team numbers include muted discussions, since they are totals rather than news.
- Closed discussions without an answer still count as open questions.
- Each news item in the API has an extra `closed` field, so closed discussions get no Reply button.
- You can have several reply forms open; leaving the page asks once for all of them.
- Escape doesn't close a reply form.

**Checks**
- **Unit and integration tests:** 183 of 183 pass.
- **Type check and lint:** both clean.
- **Browser tests:** 8 of 8 pass, including a new one for the home page. I ran them with a temporary config pointing at the preinstalled Chromium.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` are all fine.
- **Do the tests catch breakage?** I broke the code on purpose in 28 places and a test failed every time. A final fix came afterwards: an earlier send could close a newly opened reply form. Its test failed before the fix and passes now.

The work log is in `/work/handoff/worklog.md`.
