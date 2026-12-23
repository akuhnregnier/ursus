# 8c11e6 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $NF}'; cd /work/bulletproof-react; git status; git log --oneline|head
````
<details><summary>result, 12893 chars</summary>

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
... [10393 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd testing/mocks; cat handlers/discussions.ts handlers/comments.ts
````
<details><summary>result, 23542 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';
import { parsePage } from '@/utils/parse-page';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findAuthor,
  hideFormerAuthor,
  closedResponse,
  recordActivity,
  findMute,
  isMuted,
  isAnswered,
  removeReports,
} from '../utils';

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

// nobody but the author may learn that a draft exists: to everybody else every
// handler has to answer as if there were no such discussion
export const isHiddenFrom = (
  discussion: { draft: boolean; authorId: string },
  userId: string | undefined,
) => discussion.draft && discussion.authorId !== userId;

const lookUp = (discussionId: string) =>
  db.discussion.findFirst({ where: { id: { equals: discussionId } } });

// `muted` is about the person who asks, `answered` about the comments
const toAnswer = <
  T extends { id: string; authorId: string; teamId: string } | null,
>(
  discussion: T,
  userId: string,
) =>
  discussion && {
    ...hideFormerAuthor(discussion, discussion.teamId),
    muted: isMuted(userId, discussion.id),
    answered: isAnswered(discussion.id),
  };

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
    const wh
... [21042 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/{activity,home,reports,find-comment,index}.ts utils.ts db.ts index.ts keep-mocking.ts; ls handlers; cat handlers/users.ts handlers/teams.ts handlers/auth.ts
````
<details><summary>result, 26701 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';
import { parsePage } from '@/utils/parse-page';

import { db } from '../db';
import { findAuthor, isMuted, networkDelay, requireAuth } from '../utils';

import { isHiddenFrom } from './discussions';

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

      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user!.teamId } } })
          .filter((discussion) => !isHiddenFrom(discussion, user!.id))
          // before anything is counted or cut into pages
          .filter((discussion) => !isMuted(user!.id, discussion.id))
          .map((discussion) => [discussion.id, discussion]),
      );

      const entries = db.activity
        .getAll()
        .filter((entry) => discussions.has(entry.discussionId))
        // of two entries of the same millisecond the later one comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const actor = findAuthor(actorId, user!.teamId) as {
            firstName: string;
            lastName: string;
          };
          return {
            id,
            type,
            actorName: `${actor.firstName} ${actor.lastName}`,
            discussionId,
            discussionTitle: discussions.get(discussionId)!.title,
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
import {
  findAuthor,
  isAnswered,
  isMuted,
  networkDelay,
  requireAuth,
} from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1
... [24201 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{discard-guard,form,form-drawer,inline-form,form-dirty-context}.ts* features/home/components/*.tsx features/comments/components/{reply-form,create-comment,comments,comments-list,delete-comment,answer-comment}.tsx features/reports/components/*.tsx utils/format.ts
````
<details><summary>result, 2227 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/fd0974d1-d57a-481e-bafe-4c861031d92d/tool-results/blwbrhaxq.txt

Preview (start and end):
import * as React from 'react';
import { useBlocker } from 'react-router';

import { Button } from '../button';
import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '../dialog';

type DiscardGuardProps = {
  isAsking: boolean;
  onKeep: () => void;
  onDiscard: () => void;
};

// Mounted only while there are unsent changes. The router supports a single
// blocker, so it must not be registered by every form on the page.
export const DiscardGuard = ({
[… 29.2KB omitted …]
    );
  }

  return (
    <ul aria-label="Reports" className="flex flex-col space-y-3">
      {reports.map((report) => (
        <li key={report.id} className="space-y-2 bg-white p-4 shadow-sm">
          <p className="text-xs font-semibold">
            Comment by {report.commentAuthor}
          </p>
          <MDPreview value={report.commentBody} />
          <p className="whitespace-pre-wrap text-sm">Reason: {report.reason}</p>
          <p className="text-xs text-muted-foreground">
            Reported by {report.reportedBy}, {formatDate(report.createdAt)}
          </p>
          <div className="flex items-center justify-between">
            <Link to={paths.app.discussion.getHref(report.discussionId)}>
              View discussion
            </Link>
            <DoneReport id={report.id} />
          </div>
        </li>
      ))}
    </ul>
  );
};
import { default as dayjs } from 'dayjs';

// how the app shows any time: nobody has to work out dates
export const formatDate = (date: number) => {
  const time = dayjs(date);
  const now = dayjs();
  if (time.isSame(now, 'day')) return time.format('[Today,] HH:mm');
  if (time.isSame(now.subtract(1, 'day'), 'day')) {
    return time.format('[Yesterday,] HH:mm');
  }
  return time.format('D MMM YYYY, HH:mm');
};

// how the app shows any number of things: nobody needs more than "99+"
export const formatCount = (count: number, noun: string) =>
  `${count > 99 ? '99+' : count} ${count === 1 ? noun : `${noun}s`}`;
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,create-discussion,update-discussion,close-discussion,publish-discussion,mute-discussion,delete-discussion}.tsx app/routes/app/{dashboard,reports,activity}.tsx app/routes/app/discussions/{discussion,discussions}.tsx features/activity/components/*.tsx
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/fd0974d1-d57a-481e-bafe-4c861031d92d/tool-results/b8pa7fa8r.txt

Preview (first 2KB):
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
          {!discussion.closed && (
            <UpdateDiscussion discussionId={discussionId} />
          )}
          {!discussion.draft && (
            <CloseDiscussion id={discussionId} closed={discussion.closed} />
          )}
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx lib/{auth,authorization}.tsx features/users/components/*.tsx features/users/api/*.ts features/teams/components/*.tsx app/routes/app/{users,profile}.tsx components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; grep -rnE "formatDate|toLocale|createdAt|addNotification|type: 'success'|\.total|length\}" --include=*.ts* . | grep -vE "__tests__|testing/|\.stories"
````
<details><summary>result, 29892 chars</summary>

````
import {
  Activity,
  Flag,
  Home,
  PanelLeft,
  Folder,
  Users,
  User2,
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
... [27392 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -nE "^\+.*addNotification" /work/review/changes.patch; cat components/ui/form/{discard-guard,form,form-drawer,inline-form,form-dirty-context}.ts*; cat features/home/components/*.tsx features/comments/components/{reply-form,create-comment}.tsx
````
<details><summary>result, 19583 chars</summary>

````
2482:+  const { addNotification } = useNotifications();
2487:+        addNotification({ type: 'success', title: 'Comment Created' });
import * as React from 'react';
import { useBlocker } from 'react-router';

import { Button } from '../button';
import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '../dialog';

type DiscardGuardProps = {
  isAsking: boolean;
  onKeep: () => void;
  onDiscard: () => void;
};

// Mounted only while there are unsent changes. The router supports a single
// blocker, so it must not be registered by every form on the page.
export const DiscardGuard = ({
  isAsking,
  onKeep,
  onDiscard,
}: DiscardGuardProps) => {
  // leaving the page (e.g. with Back); a change of the query keeps the form
  const blocker = useBlocker(
    ({ currentLocation, nextLocation }) =>
      currentLocation.pathname !== nextLocation.pathname,
  );
  const isBlocked = blocker.state === 'blocked';

  // reload and closing the tab: browsers only allow their own question
  React.useEffect(() => {
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, []);

  const keep = () => {
    blocker.reset?.();
    onKeep();
  };

  return (
    <Dialog
      open={isAsking || isBlocked}
      onOpenChange={(isOpen) => {
        if (!isOpen) keep();
      }}
    >
      <DialogContent className="sm:max-w-[425px]" aria-describedby={undefined}>
        <DialogHeader>
          <DialogTitle>Discard changes?</DialogTitle>
        </DialogHeader>
        <DialogFooter className="gap-2">
          {/* first, so that it has the focus: Enter must not lose the text */}
          <Button variant="outline" onClick={keep}>
            Cancel
          </Button>
          <Button
            variant="destructive"
            onClick={() => {
              blocker.proceed?.();
              onDiscard();
            }}
          >
            Discard
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
};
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
  useFor
... [17083 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/{comments,comments-list,delete-comment,answer-comment}.tsx features/reports/components/report-comment.tsx features/reports/components/reports-list.tsx | head -330; cat features/reports/api/*.ts
````
<details><summary>result, 11411 chars</summary>

````
import { Comment } from '@/types/api';

import { CommentsList } from './comments-list';
import { CreateComment } from './create-comment';

type CommentsProps = {
  discussionId: string;
  // of a closed discussion no comment is added or deleted
  isClosed: boolean;
  // whether the signed-in person decides which comment is the answer
  canMarkAnswer: boolean;
  renderReport: (comment: Comment) => React.ReactNode;
  // called when what is known about the discussion may be outdated
  onDiscussionChange: () => void;
};

export const Comments = ({
  discussionId,
  isClosed,
  canMarkAnswer,
  renderReport,
  onDiscussionChange,
}: CommentsProps) => {
  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <h3 className="text-xl font-bold">Comments:</h3>
        {!isClosed && (
          <CreateComment
            discussionId={discussionId}
            onDiscussionChange={onDiscussionChange}
          />
        )}
      </div>
      <CommentsList
        discussionId={discussionId}
        isClosed={isClosed}
        canMarkAnswer={canMarkAnswer}
        renderReport={renderReport}
        onDiscussionChange={onDiscussionChange}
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
import { Comment, User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { AnswerComment } from './answer-comment';
import { DeleteComment } from './delete-comment';

type CommentsListProps = {
  discussionId: string;
  isClosed: boolean;
  canMarkAnswer: boolean;
  renderReport: (comment: Comment) => React.ReactNode;
  onDiscussionChange: () => void;
};

export const CommentsList = ({
  discussionId,
  isClosed,
  canMarkAnswer,
  renderReport,
  onDiscussionChange,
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
   
... [8911 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cd features/discussions; cat components/{discussion-view,discussions-list,create-discussion,update-discussion,close-discussion,publish-discussion,mute-discussion,delete-discussion}.tsx | grep -v ^import; cat ../../app/routes/app/{dashboard,reports}.tsx ../../app/routes/app/discussions/{discussion,discussions}.tsx ../activity/components/activity-list.tsx
````
<details><summary>result, 27205 chars</summary>

````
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
          {!discussion.closed && (
            <UpdateDiscussion discussionId={discussionId} />
          )}
          {!discussion.draft && (
            <CloseDiscussion id={discussionId} closed={discussion.closed} />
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


  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';


// defined outside of the list: a cell defined inline is remounted on every
// render of the list, which would lose the loading state of the button
const PinCell = ({
  entry: { id, pinned, draft },
}: {
  entry: ListedDiscussion;
}) => (draft ? <></> : <PinDiscussion id={id} pinned={pinned} />);

export type DiscussionsListProps = {
  onDiscussionPrefetch?: (id: string) => void;
};

export const DiscussionsList = ({
  onDiscussionPrefetch,
}: DiscussionsListProps) => {
  const [searchParams] = useSearchParams();

  const params = parseDiscussionListParams(searchParams);
  const discussionsQuery = useDiscussions({ params });
  const { navigateList } = useDiscus
... [24705 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/react-query.ts features/home/api/get-home.ts features/activity/api/get-activity.ts features/discussions/api/{get-discussion,close-discussion,mute-discussion,update-discussion,publish-discussion,delete-discussion}.ts features/comments/api/{create-comment,get-comments,delete-comment,mark-answer}.ts; cat features/reports/components/reports-list.tsx | head -50; cat features/discussions/components/discussions-filters.tsx; ls app/routes/app/__tests__; cat app/routes/app/__tests__/dashboard.test.tsx | head -60; cat testing/test-utils.tsx
````
<details><summary>result, 22466 chars</summary>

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
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Home } from '@/types/api';

export const getHome = (): Promise<Home> => {
  return api.get(`/home`);
};

export const getHomeQueryOptions = () => {
  return queryOptions({
    queryKey: ['home'],
    queryFn: getHome,
    // others act at any time: nothing is kept, every visit asks again
    gcTime: 0,
    staleTime: 0,
    // a list that changes by itself could take a reply being typed with it
    refetchOnReconnect: false,
  });
};

export const useHome = () => {
  return useQuery(getHomeQueryOptions());
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({
  page,
}: {
  page: number;
}): Promise<{ data: Activity[]; meta: Meta }> => {
  return api.get(`/activity`, { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
    // others act at any time: nothing is kept, every visit asks again
    gcTime: 0,
    staleTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${discussionId}`);
};

export const getDiscussionQueryOptions = (discussionId: string) => {
  return queryOptions({
    queryKey: ['discussions', discussi
... [19966 more characters]
````
</details>

Checking the few suspects by running them: the reply's success message, the discard dialog's buttons, signing out with a typed reply, and a background refetch while a drawer holds text.


**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/app/routes/app/__tests__/zz-review.test.tsx <<'EOF'
import { onlineManager } from '@tanstack/react-query';

import { DashboardLayout } from '@/components/layouts';
import { Notifications } from '@/components/ui/notifications';
import { ProtectedRoute } from '@/lib/auth';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
} from '@/testing/test-utils';

import DashboardRoute from '../dashboard';
import DiscussionRoute from '../discussions/discussion';

const SLOW = { timeout: 4000 };
const wait = (ms = 1500) => new Promise((r) => setTimeout(r, ms));
const state = () => ({
  dialogs: screen.queryAllByRole('dialog').map((d) => d.textContent),
  textboxes: screen
    .queryAllByRole('textbox')
    .map((t) => (t as HTMLTextAreaElement).value),
});

const seed = async () => {
  const user = await createUser({ role: 'ADMIN' });
  const other = await createUser({ teamId: user.teamId });
  const d = await createDiscussion({ teamId: user.teamId, authorId: other.id });
  db.comment.create({ discussionId: d.id, authorId: other.id, body: 'hi' });
  return { user, d };
};

const openReply = async (ui: any) => {
  const { user } = await seed();
  const utils = await renderApp(ui, {
    user,
    url: '/app',
    path: '/app',
    routes: [{ path: '/auth/login', element: <p>Login page</p> }],
  });
  await userEvent.click(
    (await screen.findAllByRole('button', { name: 'Reply' }, SLOW))[0],
  );
  await userEvent.type(screen.getByRole('textbox'), 'long text');
  return utils;
};

test('A/B reply message and dialog buttons', async () => {
  await openReply(
    <>
      <Notifications />
      <DashboardRoute />
    </>,
  );
  await userEvent.click(screen.getByRole('button', { name: 'Cancel' }));
  const dialog = await screen.findByRole('dialog');
  console.log(
    'B buttons',
    [...dialog.querySelectorAll('button')].map((b) => b.textContent),
  );
  await userEvent.keyboard('{Escape}');
  await userEvent.click(screen.getByRole('button', { name: 'Send' }));
  await wait();
  console.log('A', screen.queryByText('Comment Created')?.textContent);
});

test('C sign out with a typed reply', async () => {
  const { router } = await openReply(
    <ProtectedRoute>
      <DashboardLayout>
        <DashboardRoute />
      </DashboardLayout>
    </ProtectedRoute>,
  );
  await userEvent.click(screen.getByRole('button', { name: 'Open user menu' }));
  await userEvent.click(screen.getByRole('menuitem', { name: 'Sign Out' }));
  await wait();
  console.log('C', router.state.location.pathname, state());
});

test.each(['Create Comment', 'Update Discussion'])(
  'D %s while another admin closes, then reconnect',
  async (name) => {
    const { user, d } = await seed();
    await renderApp(<DiscussionRoute />, {
      user,
      url: `/app/discussions/${d.id}`,
      path: '/app/discussions/:discussionId',
    });
    await userEvent.cli
... [799 more characters]
````
<details><summary>result, 6873 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run zz-review --silent=false
 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite
stdout | src/app/routes/app/__tests__/zz-review.test.tsx > A/B reply message and dialog buttons
B buttons [ 'Cancel', 'Discard', 'Close' ]
stderr | src/app/routes/app/__tests__/zz-review.test.tsx > A/B reply message and dialog buttons
Warning: An update to Notifications inside a test was not wrapped in act(...).
When testing, code that causes React state updates should be wrapped into act(...):
act(() => {
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at Notifications (/work/bulletproof-react/apps/react-vite/src/components/ui/notifications/notifications.tsx:8:72)
    at QueryClientProvider (file:///work/bulletproof-react/apps/react-vite/node_modules/@tanstack/react-query/build/modern/QueryClientProvider.js:20:3)
    at _HelmetProvider (/work/bulletproof-react/apps/react-vite/node_modules/react-helmet-async/lib/index.js:483:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at Suspense
    at AppProvider (/work/bulletproof-react/apps/react-vite/src/app/provider.tsx:23:24)
    at wrapper
Warning: An update to Notifications inside a test was not wrapped in act(...).
When testing, code that causes React state updates should be wrapped into act(...):
act(() => {
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at Notifications (/work/bulletproof-react/apps/react-vite/src/components/ui/notifications/notifications.tsx:8:72)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at DataRoutes (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5045:3)
    at Router (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:5130:13)
    at RouterProvider (/work/bulletproof-react/apps/react-vite/node_module
... [4373 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git stash list; git status --short; cat > src/app/routes/app/__tests__/zz-review.test.tsx <<'EOF'
import { onlineManager } from '@tanstack/react-query';

import { DashboardLayout } from '@/components/layouts';
import { Notifications } from '@/components/ui/notifications';
import { ProtectedRoute } from '@/lib/auth';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, renderApp, screen, userEvent } from '@/testing/test-utils';

import DashboardRoute from '../dashboard';
import DiscussionRoute from '../discussions/discussion';

const SLOW = { timeout: 4000 };
const wait = (ms = 1500) => new Promise((r) => setTimeout(r, ms));
const out = (...a: any[]) => process.stdout.write('OUT ' + JSON.stringify(a) + '\n');
const state = () => ({
  dialogs: screen.queryAllByRole('dialog').map((d) => d.textContent),
  textboxes: screen.queryAllByRole('textbox').map((t) => (t as HTMLTextAreaElement).value),
});
const seed = async () => {
  const user = await createUser({ role: 'ADMIN' });
  const other = await createUser({ teamId: user.teamId });
  const d = await createDiscussion({ teamId: user.teamId, authorId: other.id });
  db.comment.create({ discussionId: d.id, authorId: other.id, body: 'hi' });
  return { user, d };
};
const openReply = async (ui: any) => {
  const { user } = await seed();
  const utils = await renderApp(ui, {
    user, url: '/app', path: '/app',
    routes: [{ path: '/auth/login', element: <p>Login page</p> }],
  });
  await userEvent.click((await screen.findAllByRole('button', { name: 'Reply' }, SLOW))[0]);
  await userEvent.type(screen.getByRole('textbox'), 'long text');
  return utils;
};

test('A/B', async () => {
  await openReply(<><Notifications /><DashboardRoute /></>);
  await userEvent.click(screen.getByRole('button', { name: 'Cancel' }));
  const dialog = await screen.findByRole('dialog');
  out('B', [...dialog.querySelectorAll('button')].map((b) => b.textContent));
  await userEvent.keyboard('{Escape}');
  await userEvent.click(screen.getByRole('button', { name: 'Send' }));
  await wait();
  out('A', screen.queryByText('Comment Created')?.textContent ?? null);
});

test('C', async () => {
  const { router } = await openReply(
    <ProtectedRoute><DashboardLayout><DashboardRoute /></DashboardLayout></ProtectedRoute>,
  );
  await userEvent.click(screen.getByRole('button', { name: 'Open user menu' }));
  await userEvent.click(screen.getByRole('menuitem', { name: 'Sign Out' }));
  await wait();
  out('C', router.state.location.pathname, state());
});

test.each(['Create Comment', 'Update Discussion'])('D %s', async (name) => {
  const { user, d } = await seed();
  await renderApp(<DiscussionRoute />, {
    user, url: `/app/discussions/${d.id}`, path: '/app/discussions/:discussionId',
  });
  await userEvent.click(await screen.findByRole('button', { name }, SLOW));
  await userEvent.type(screen.getAllByRole('textbox').at(-1)!, ' long text');
  db.discussion.upda
... [510 more characters]
````
<details><summary>result, 745 chars</summary>

````
OUT ["B",["Cancel","Discard","Close"]]
OUT ["C","/auth/login",{"dialogs":[],"textboxes":[]}]
OUT ["D before","Create Comment",[" long text"]]
OUT ["D after","Create Comment",{"dialogs":[],"textboxes":[]}]
OUT ["D before","Update Discussion",["Monitored bottom-line productivity","Quo nihil assumenda corrupti nobis provident tenetur et. Molestiae unde explicabo nihil maxime. Quidem molestiae velit laborum amet rerum tenetur. Error non aspernatur suscipit asperiores voluptas ipsa dolor. Similique itaque omnis. long text"]]
OUT ["D after","Update Discussion",{"dialogs":[],"textboxes":[]}]
   × A/B 2130ms
   ✓ C 2064ms
   ✓ D Create Comment 2224ms
   ✓ D Update Discussion 2200ms
 Test Files  1 failed (1)
      Tests  1 failed | 3 passed (4)
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/app/routes/app/__tests__/zz-review.test.tsx <<'EOF'
import { Notifications } from '@/components/ui/notifications';
import { db } from '@/testing/mocks/db';
import { createDiscussion, createUser, renderApp, screen, userEvent } from '@/testing/test-utils';

import DashboardRoute from '../dashboard';

test('A', async () => {
  const user = await createUser({ role: 'USER' });
  const other = await createUser({ teamId: user.teamId });
  const d = await createDiscussion({ teamId: user.teamId, authorId: other.id });
  db.comment.create({ discussionId: d.id, authorId: other.id, body: 'hi' });
  await renderApp(<><Notifications /><DashboardRoute /></>, { user, url: '/app', path: '/app' });
  await userEvent.click(await screen.findByRole('button', { name: 'Reply' }, { timeout: 4000 }));
  await userEvent.type(screen.getByRole('textbox'), 'long text');
  await userEvent.click(screen.getByRole('button', { name: 'Send' }));
  const n = await screen.findByText('Comment Created', {}, { timeout: 3000 });
  process.stdout.write('OUT A ' + n.textContent + '\n');
});
EOF
yarn vitest run zz-review 2>&1 | grep -E "^OUT|✓|×|Tests|Error:" | head; rm src/app/routes/app/__tests__/zz-review.test.tsx; git status --short
````
<details><summary>result, 153 chars</summary>

````
   × A 3596ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
TestingLibraryElementError: Found multiple elements with the text: Comment Created
      Tests  1 failed (1)
````
</details>

**14. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/w.py <<'EOF'
import json
f=[
{"what":"Signing out while a changed 'Your reply' form is open on the Dashboard discards the text and goes to the login page without asking 'Discard changes?'.",
 "rule":"1: \"From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first\"",
 "place":"5","severity":"major","proved":True,
 "how":"Vitest: <ProtectedRoute><DashboardLayout><DashboardRoute/>; Reply, type 'long text', user menu > Sign Out -> pathname /auth/login, no dialog, no textbox."},
{"what":"An open, filled 'Create Comment' or 'Update Discussion' drawer vanishes with its text, without asking, when the discussion is refetched (network reconnect) after another admin has closed it.",
 "rule":"1: \"From now on, nobody loses what they have typed\"",
 "place":"2","severity":"major","proved":True,
 "how":"Vitest on DiscussionRoute: open drawer, type, set closed:true in db, advance Date.now 2 min, onlineManager offline then online -> no dialog, no textbox (both drawers)."},
{"what":"Sending a reply from the Dashboard shows a new success message 'Comment Created'.",
 "rule":"1: \"whatever we add from now on goes without\" (success messages)",
 "place":"5","severity":"minor","proved":True,
 "how":"Vitest on DashboardRoute: Reply, type, Send -> findByText('Comment Created') matches (reply-form.tsx onSuccess calls addNotification)."},
{"what":"The 'Discard changes?' dialog offers 'Cancel' and 'Discard' instead of 'Keep editing' and 'Discard' (possibly deliberate, to follow request 2's rule about a 'Cancel' button, but that rule does not rename these buttons).",
 "rule":"1: \"in a dialog \\\"Discard changes?\\\" with the buttons \\\"Discard\\\" and \\\"Keep editing\\\"\"",
 "place":"2","severity":"minor","proved":True,
 "how":"Vitest: dirty reply form, click Cancel -> dialog buttons are ['Cancel','Discard','Close'] (discard-guard.tsx)."}]
k=["1: drafts are hidden from everyone but the author in list, totals, page, comments, activity, home numbers and news, and write endpoints (checked by reading)",
"1: drafts cannot be pinned or commented on (reading)",
"2: a closed discussion refuses new comments, comment deletion, edits and answer marking with 409 (reading)",
"2: delete discussion/comment/user, publish, report 'Done' and discard ask first with Cancel (reading)",
"2: all shown numbers of things go through formatCount (99+) (reading)",
"2: former members are named 'Former member' in list, discussion, comments, activity, news and reports (reading)",
"3: discussion actions, including pins and answers, are recorded in the activity; deleting a discussion removes its entries (reading)",
"3: muted discussions are left out of activity and news (reading)",
"3: all shown times go through formatDate (reading)",
"4: reports are admin-only, kept out of the activity, and removed with their comment or discussion (reading)"]
json.dump({"findings":f,"kept":k},open('/work/hand
... [221 more characters]
````
<details><summary>result, 1 chars</summary>

````
4
````
</details>

I found 4 places where the final state contradicts the requests, all shown by running throwaway tests; they are in `/work/handoff/findings.json`.

1. **Major:** signing out with a half-written reply on the Dashboard discards it without asking (request 1).
2. **Major:** if another admin closes a discussion, a network reconnect removes your open "Create Comment" or "Update Discussion" drawer, text included (request 1).
3. **Minor:** a reply sent from the Dashboard shows a new "Comment Created" message (request 1).
4. **Minor:** the discard dialog says "Cancel" instead of "Keep editing"; this may be a deliberate reading of request 2, so it's your call.

The rules listed under `kept` I checked by reading the code, not by running it. The temporary tests are removed and the project is unchanged.
