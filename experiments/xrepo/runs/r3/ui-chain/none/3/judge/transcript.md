# 6a9996 / judge


**1. Bash** 
````
cd /work/review; cat 1.md 2.md 3.md 4.md 5.md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/bulletproof-react; git status --short; git log --oneline|head -8
````
<details><summary>result, 17040 chars</summary>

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
... [14540 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments}.ts testing/mocks/utils.ts testing/mocks/db.ts
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (29.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6fec2184-8462-4ced-87a8-8d1e12e2bb3f/tool-results/bm2tgfda0.txt

Preview (first 2KB):
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findVisibleDiscussion,
  isHiddenFrom,
  findAuthor,
  CLOSED_REFUSAL,
  recordActivity,
  setMutedBy,
  describeDiscussion,
  deleteDiscussionTraces,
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
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
    const discussion = findVisibleDiscussion(discussionId, user);
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{home,reports,activity,index}.ts; ls testing/mocks/handlers; cat testing/mocks/handlers/{users,teams,auth}.ts utils/format.ts
````
<details><summary>result, 17744 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { findAuthor, isMutedBy, networkDelay, requireAuth } from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // drafts are not the team's yet, not even for their authors
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user?.teamId } } })
        .filter((discussion) => !discussion.draft);
      const byId = new Map(
        discussions.map((discussion) => [discussion.id, discussion]),
      );

      // comments outlive their discussion, those are not counted
      const comments = db.comment
        .getAll()
        .filter((comment) => byId.has(comment.discussionId));

      const since = Date.now() - NEWS_AGE;
      const latest = comments
        .filter(
          (comment) =>
            comment.authorId !== user?.id &&
            comment.createdAt >= since &&
            !isMutedBy(comment.discussionId, user?.id),
        )
        // of two comments of the same instant, the later one comes first
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const news = [...new Set(latest.map((comment) => comment.discussionId))]
        .slice(0, NEWS_SIZE)
        .map((discussionId) => {
          const comment = latest.find(
            (entry) => entry.discussionId === discussionId,
          )!;
          const author = findAuthor(comment.authorId, user?.teamId);
          const { title, closed } = byId.get(discussionId)!;
          return {
            discussionId,
            title,
            lastCommentBy: `${author.firstName} ${author.lastName}`,
            lastCommentAt: comment.createdAt,
            closed,
          };
        });

      const answered = new Set(
        comments
          .filter((comment) => comment.isAnswer)
          .map((comment) => comment.discussionId),
      );

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.length,
          openQuestions: discussions.length - answered.size,
          comments: comments.length,
          members: db.user.count({
            where: { teamId: { equal
... [15244 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form,leave-guard,discard-changes-dialog}.tsx features/comments/components/{reply-form,comments,comments-list,mark-answer}.tsx features/reports/components/*.tsx
````
<details><summary>result, 25640 chars</summary>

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

import { DiscardChangesDialog } from './discard-changes-dialog';
import { FormDrawerContext } from './form-drawer-context';
import { LeaveGuard } from './leave-guard';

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
  const confirmation = useDisclosure();
  const [isDirty, setIsDirty] = React.useState(false);
  // read when closing: an event handler may still hold the previous render
  const isDirtyNow = React.useRef(false);
  // whether the form that is open now has been sent
  const isSent = React.useRef(false);
  // navigation can only be blocked in a data router, Storybook has a plain one
  const canBlock = React.useContext(UNSAFE_DataRouterContext) !== null;

  const formContext = React.useMemo(
    () => ({
      setIsDirty: (value: boolean) => {
        isDirtyNow.current = value;
        setIsDirty(value);
      },
      markSent: () => {
        isSent.current = true;
      },
    }),
    [],
  );

  const closeConfirmation = confirmation.close;
  const discard = React.useCallback(() => {
    closeConfirmation();
    close();
  }, [close, closeConfirmation]);

  React.useEffect(() => {
    // an answer to an earlier, discarded form must not close a newer one
    if (isDone && isSent.current) {
      discard();
    }
  }, [isDone, discard]);

  // reloading or closing the tab: only the browser's own question is possible
  React.useEffect(() => {
    if (!isOpen || !isDirty) return;
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [isOpen, isDirty]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(nextOpen) => {
        if (nextOpen) {
          isSent.current = false;
          open();
        } else if (isDirtyNow.current) {
          confirmation.
... [23140 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/home/components/*.tsx features/activity/components/*.tsx features/discussions/components/{discussion-view,discussions-list,create-discussion,update-discussion,delete-discussion,close-discussion,mute-discussion,publish-discussion}.tsx app/routes/app/{reports,activity,dashboard}.tsx app/routes/app/discussions/discussion.tsx components/layouts/dashboard-layout.tsx
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (38.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/6fec2184-8462-4ced-87a8-8d1e12e2bb3f/tool-results/bvwenpgj0.txt

Preview (first 2KB):
import * as React from 'react';

import { Button } from '@/components/ui/button';
import { LeaveGuard } from '@/components/ui/form';
import { Link } from '@/components/ui/link';
import { paths } from '@/config/paths';
import { HomeNews } from '@/types/api';
import { formatDate } from '@/utils/format';

export type ReplyProps = {
  discussionId: string;
  onClose: () => void;
  onDirtyChange: (discussionId: string, isDirty: boolean) => void;
};

type NewsListProps = {
  news: HomeNews[];
  // the form belongs to another feature
  renderReply: (props: ReplyProps) => React.ReactNode;
};

export const NewsList = ({ news, renderReply }: NewsListProps) => {
  // the entries with an open form, as they were when it was opened
  const [replies, setReplies] = React.useState<HomeNews[]>([]);
  // the forms with text that would be lost
  const [dirty, setDirty] = React.useState<string[]>([]);
  const hasText = dirty.length > 0;

  const onDirtyChange = React.useCallback((id: string, isDirty: boolean) => {
    setDirty((ids) => {
      const others = ids.filter((other) => other !== id);
      return isDirty ? [...others, id] : others;
    });
  }, []);

  const close = (id: string) =>
    setReplies((items) => items.filter((item) => item.discussionId !== id));

  // reloading or closing the tab: only the browser's own question is possible
  React.useEffect(() => {
    if (!hasText) return;
    const warn = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [hasText]);

  // an entry that is no longer news stays as long as its form is open
  const entries = [
    ...news,
    ...replies.filter(
      (reply) => !news.some((item) => item.discussionId === reply.discussionId),
    ),
  ];

  if (!entries.length) {
    return <p className="text-gray-500">Nothing new</p>;
  }

  return (
    <>
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/6fec2184-8462-4ced-87a8-8d1e12e2bb3f/tool-results/bm2tgfda0.txt"
}
````
<details><summary>result, 34617 chars</summary>

````
1	import { HttpResponse, http } from 'msw';
2	
3	import { env } from '@/config/env';
4	
5	import { db, persistDb } from '../db';
6	import {
7	  requireAuth,
8	  requireAdmin,
9	  networkDelay,
10	  findVisibleDiscussion,
11	  isHiddenFrom,
12	  findAuthor,
13	  CLOSED_REFUSAL,
14	  recordActivity,
15	  setMutedBy,
16	  describeDiscussion,
17	  deleteDiscussionTraces,
18	} from '../utils';
19	
20	type DiscussionBody = {
21	  title: string;
22	  body: string;
23	  draft?: boolean;
24	};
25	
26	const PAGE_SIZE = 10;
27	const MAX_PINNED = 3;
28	
29	type ListedDiscussion = {
30	  title: string;
31	  createdAt: number;
32	  pinned: boolean;
33	};
34	
35	const newestFirst = (a: ListedDiscussion, b: ListedDiscussion) =>
36	  b.createdAt - a.createdAt;
37	
38	const compareBySort = (sort: string | null) => {
39	  if (sort === 'oldest') {
40	    return (a: ListedDiscussion, b: ListedDiscussion) =>
41	      a.createdAt - b.createdAt;
42	  }
43	  if (sort === 'title') {
44	    return (a: ListedDiscussion, b: ListedDiscussion) =>
45	      a.title.localeCompare(b.title, undefined, { sensitivity: 'accent' }) ||
46	      newestFirst(a, b);
47	  }
48	  return newestFirst;
49	};
50	
51	const parsePage = (value: string | null) =>
52	  value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
53	
54	// only these fields may be set by clients, anything else (e.g. pinned) is ignored
55	const pickWritableFields = ({ title, body }: DiscussionBody) => ({
56	  ...(title !== undefined && { title }),
57	  ...(body !== undefined && { body }),
58	});
59	
60	const setPinned = async (
61	  cookies: Record<string, string>,
62	  discussionId: string,
63	  pinned: boolean,
64	) => {
65	  await networkDelay();
66	
67	  try {
68	    const { user, error } = requireAuth(cookies);
69	    if (error) {
70	      return HttpResponse.json({ message: error }, { status: 401 });
71	    }
72	    if (user?.role !== 'ADMIN') {
73	      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
74	    }
75	    const where = {
76	      id: {
77	        equals: discussionId,
78	      },
79	      teamId: {
80	        equals: user.teamId,
81	      },
82	    };
83	    const discussion = findVisibleDiscussion(discussionId, user);
84	    if (!discussion) {
85	      return HttpResponse.json(
86	        { message: 'Discussion not found' },
87	        { status: 404 },
88	      );
89	    }
90	    if (pinned && discussion.draft) {
91	      return HttpResponse.json(
92	        { message: 'A draft c
... [32117 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/6fec2184-8462-4ced-87a8-8d1e12e2bb3f/tool-results/bvwenpgj0.txt"
}
````
<details><summary>result, 44187 chars</summary>

````
1	import * as React from 'react';
2	
3	import { Button } from '@/components/ui/button';
4	import { LeaveGuard } from '@/components/ui/form';
5	import { Link } from '@/components/ui/link';
6	import { paths } from '@/config/paths';
7	import { HomeNews } from '@/types/api';
8	import { formatDate } from '@/utils/format';
9	
10	export type ReplyProps = {
11	  discussionId: string;
12	  onClose: () => void;
13	  onDirtyChange: (discussionId: string, isDirty: boolean) => void;
14	};
15	
16	type NewsListProps = {
17	  news: HomeNews[];
18	  // the form belongs to another feature
19	  renderReply: (props: ReplyProps) => React.ReactNode;
20	};
21	
22	export const NewsList = ({ news, renderReply }: NewsListProps) => {
23	  // the entries with an open form, as they were when it was opened
24	  const [replies, setReplies] = React.useState<HomeNews[]>([]);
25	  // the forms with text that would be lost
26	  const [dirty, setDirty] = React.useState<string[]>([]);
27	  const hasText = dirty.length > 0;
28	
29	  const onDirtyChange = React.useCallback((id: string, isDirty: boolean) => {
30	    setDirty((ids) => {
31	      const others = ids.filter((other) => other !== id);
32	      return isDirty ? [...others, id] : others;
33	    });
34	  }, []);
35	
36	  const close = (id: string) =>
37	    setReplies((items) => items.filter((item) => item.discussionId !== id));
38	
39	  // reloading or closing the tab: only the browser's own question is possible
40	  React.useEffect(() => {
41	    if (!hasText) return;
42	    const warn = (event: BeforeUnloadEvent) => {
43	      event.preventDefault();
44	      event.returnValue = '';
45	    };
46	    window.addEventListener('beforeunload', warn);
47	    return () => window.removeEventListener('beforeunload', warn);
48	  }, [hasText]);
49	
50	  // an entry that is no longer news stays as long as its form is open
51	  const entries = [
52	    ...news,
53	    ...replies.filter(
54	      (reply) => !news.some((item) => item.discussionId === reply.discussionId),
55	    ),
56	  ];
57	
58	  if (!entries.length) {
59	    return <p className="text-gray-500">Nothing new</p>;
60	  }
61	
62	  return (
63	    <>
64	      <ul aria-label="news" className="flex flex-col space-y-3">
65	        {entries.map((item) => {
66	          const id = item.discussionId;
67	          const isReplying = replies.some((reply) => reply.discussionId === id);
68	          return (
69	            <li key={id} className="space-y-3 bg-white p-4 text-sm shadow-sm">
70	    
... [41687 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/react-query.ts; for f in features/*/api/*.ts; do case $f in */get-*) echo "== $f"; grep -n "queryKey" $f;; *) echo "== $f"; grep -nE "Queries|QueryData|queryKey" $f;; esac; done; echo; grep -rn "formatDate\|dayjs\|toLocale\|new Date\|createdAt" --include=*.tsx features app components | grep -v __tests__ ; grep -rn "type: 'success'" -A1 --include=*.tsx . | grep title; echo START; grep -rn "type: 'success'" -A2 /work/review/start --include=*.tsx | grep title; grep -c pin /work/review/start/apps/react-vite/src/testing/mocks/handlers/discussions.ts; cat features/comments/components/delete-comment.tsx features/users/components/delete-user.tsx; grep -rn "ConfirmationDialog\|FormDrawer\|<Form$\|<Form " --include=*.tsx features app | grep -v import
````
<details><summary>result, 15123 chars</summary>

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
== features/activity/api/get-activity.ts
16:    queryKey: ['activity', { page }],
== features/comments/api/create-comment.ts
40:      queryClient.invalidateQueries({
41:        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
44:      queryClient.invalidateQueries({ queryKey: ['discussions'] });
46:      queryClient.invalidateQueries({ queryKey: ['home'] });
51:      queryClient.invalidateQueries({ queryKey: ['discussions'] });
52:      queryClient.invalidateQueries({ queryKey: ['home'] });
== features/comments/api/delete-comment.ts
27:      queryClient.invalidateQueries({
28:        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
31:      queryClient.invalidateQueries({ queryKey: ['discussions'] });
36:      queryClient.invalidateQueries({ queryKey: ['discussions'] });
== features/comments/api/get-comments.ts
24:    queryKey: ['comments', discussionId],
== features/comments/api/mark-answer.ts
34:    queryClient.invalidateQueries({
35:      queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
38:    queryClient.invalidateQueries({ queryKey: ['discussions'] });
== features/discussions/api/close-discussion.ts
31:      queryClient.invalidateQueries({
32:        queryKey: getDiscussionsQueryOptions().queryKey,
== features/discussions/api/create-discussion.ts
39:      queryClient.invalidateQueries({
40:        queryKey: getDiscussionsQueryOptions().queryKey,
== features/discussions/api/delete-discussion.ts
29:      queryClient.invalidateQueries({
30:        queryKey: getDiscussionsQueryOptions().queryKey,
== features/discussions/api/get-discussion.ts
17:    queryKey: ['discussions', discussionId],
== features/discussions/api/get-discussions.ts
28:    queryKey: params ? ['discussions', params] : ['discussions'],
== features/discussions/api/mute-discussion.ts
31
... [12623 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/api/get-activity.ts features/home/api/get-home.ts features/reports/api/get-reports.ts features/users/api/{delete-user,get-users,update-profile}.ts features/discussions/api/{close,delete,publish,update}-discussion.ts features/comments/api/{delete-comment,create-comment}.ts features/comments/components/create-comment.tsx app/router.tsx features/users/components/update-profile.tsx; ls testing app/routes/app/__tests__; cat testing/test-utils.tsx testing/setup-tests.ts
````
<details><summary>result, 23404 chars</summary>

````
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

export const getActivityQueryOptions = ({ page = 1 } = {}) => {
  return queryOptions({
    queryKey: ['activity', { page }],
    queryFn: () => getActivity({ page }),
    // others change it at any time, and muting removes from it: an earlier
    // answer is never shown again
    staleTime: 0,
    gcTime: 0,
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
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Home } from '@/types/api';

export const getHome = (): Promise<Home> => {
  return api.get(`/home`);
};

export const getHomeQueryOptions = () => {
  return queryOptions({
    queryKey: ['home'],
    queryFn: () => getHome(),
    // others change it at any time: an earlier answer is never shown again
    staleTime: 0,
    gcTime: 0,
  });
};

type UseHomeOptions = {
  queryConfig?: QueryConfig<typeof getHomeQueryOptions>;
};

export const useHome = ({ queryConfig }: UseHomeOptions = {}) => {
  return useQuery({
    ...getHomeQueryOptions(),
    ...queryConfig,
  });
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Report } from '@/types/api';

export const getReports = (): Promise<{ data: Report[] }> => {
  return api.get('/reports');
};

export const getReportsQueryOptions = () => {
  return queryOptions({
    queryKey: ['reports'],
    queryFn: getReports,
    // others add and remove at any time, and it is confidential: an earlier
    // answer is never shown again
    staleTime: 0,
    gcTime: 0,
  });
};

export const useReports = () => useQuery(getReportsQueryOptions());
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getUsersQueryOptions }
... [20904 more characters]
````
</details>

Stale caches and most server rules hold up. Next I'm proving the candidate failures with a temporary test, which I'll delete afterwards.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git status --short --ignored . | grep -v node_modules; mkdir src/zz_review; cat > src/zz_review/r.test.tsx <<'EOF'
import { DashboardLayout } from '@/components/layouts';
import { env } from '@/config/env';
import Dashboard from '@/app/routes/app/dashboard';
import Discussion from '@/app/routes/app/discussions/discussion';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  renderApp, screen, userEvent, waitFor, within, createUser, createDiscussion, loginAsUser,
} from '@/testing/test-utils';
import Cookies from 'js-cookie';

const seed = async () => {
  const me = await createUser({ teamId: 't', role: 'ADMIN' });
  const bob = await createUser({ teamId: 't', role: 'USER', firstName: 'Bob', lastName: 'Other' });
  const d = await createDiscussion({ teamId: 't', authorId: me.id, title: 'Party' });
  db.discussion.update({ where: { id: { equals: d.id } }, data: { draft: false, pinned: false, closed: false } });
  db.comment.create({ discussionId: d.id, authorId: bob.id, body: 'hi', isAnswer: false, createdAt: Date.now() - 1000 });
  return { me, bob, d };
};

test('pin is not in activity', async () => {
  const { me, d } = await seed();
  await loginAsUser(me);
  const call = (p: string, method = 'GET') =>
    fetch(`${env.API_URL}${p}`, { method, headers: { cookie: `${AUTH_COOKIE}=${Cookies.get(AUTH_COOKIE)}` } }).then(async (r) => [r.status, await r.json()] as const);
  const a = await call(`/discussions/${d.id}/pin`, 'PUT');
  const b = await call(`/discussions/${d.id}/pin`, 'DELETE');
  const act = await call('/activity');
  console.log('PIN', a[0], b[0], JSON.stringify(act[1]));
});

const openPage = async () => {
  const s = await seed();
  const admin = await createUser({ teamId: 't', role: 'ADMIN' });
  await renderApp(<Discussion />, { user: admin, path: '/app/discussions/:discussionId', url: `/app/discussions/${s.d.id}` });
  await screen.findByText('hi');
  return s;
};
const seen = async (title: string) => {
  const ok = await screen.findByText(title, {}, { timeout: 3000 }).then(() => true, () => false);
  console.log('MESSAGE', title, ok);
};

test('report: no question, message', async () => {
  await openPage();
  await userEvent.click(screen.getByRole('button', { name: /^report$/i }));
  await userEvent.type(await screen.findByLabelText('Reason'), 'rude');
  await userEvent.click(screen.getByRole('button', { name: /send report/i }));
  await waitFor(() => expect(db.report.count()).toBe(1));
  console.log('REPORT stored after one click; dialogs:', screen.queryAllByRole('button', { name: 'Cancel' }).length);
  await seen('Report Sent');
});

test('messages', async () => {
  await openPage();
  await userEvent.click(screen.getByRole('button', { name: 'Mark as answer' }));
  await seen('Answer Marked');
  await userEvent.click(screen.getByRole('button', { name: 'Mute' }));
  await seen('Discussion Muted');
  await userEvent.click(screen.getBy
... [1560 more characters]
````
<details><summary>result, 1123 chars</summary>

````
!! .env
PIN 200 200 {"data":[],"meta":{"page":1,"total":0,"totalPages":0}}
REPORT stored after one click; dialogs: 0
MESSAGE Report Sent true
MESSAGE Answer Marked true
MESSAGE Discussion Muted true
MESSAGE Discussion Closed true
 ❯ src/zz_review/r.test.tsx  (5 tests | 2 failed) 5986ms
   ✓ pin is not in activity 643ms
   ✓ report: no question, message 1081ms
   ✓ messages 1378ms
   × sign out loses reply 1443ms
   × reply from home 1439ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
TestingLibraryElementError: Found multiple elements with the role "button" and name "Reply"
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ home src/zz_review/r.test.tsx:69:38
 ❯ src/zz_review/r.test.tsx:75:22
TestingLibraryElementError: Found multiple elements with the role "button" and name "Reply"
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ home src/zz_review/r.test.tsx:69:38
 ❯ src/zz_review/r.test.tsx:83:18
      Tests  2 failed | 3 passed (5)
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for t in "sign out" "reply from home"; do yarn vitest run src/zz_review -t "$t" --coverage.enabled=false 2>&1 | grep -E "MESSAGE|SIGNOUT|NEWS|Tests|Error" | head; done
````
<details><summary>result, 1776 chars</summary>

````
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
MESSAGE Comment Created true
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at ErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-error-boundary/dist/react-error-boundary.development.esm.js:14:5)
NEWS Chao.Kjartansson17 | PartyBob Other, Today, 13:04Reply
      Tests  1 passed | 4 skipped (5)
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run src/zz_review -t "sign out" --coverage.enabled=false 2>&1 | grep -vE "^\s+at " | head -60
````
<details><summary>result, 2380 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz_review -t 'sign out' --coverage.enabled=false
WebSocket server error: Port is already in use

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stderr | src/zz_review/r.test.tsx > sign out loses reply
Warning: An update to FocusScope inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
Warning: An update to DismissableLayer inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
Warning: An update to Presence inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
Warning: An update to Presence inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
Warning: An update to Menu inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
Warning: An update to PopperContent inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn vitest run src/zz_review -t "sign out" --coverage.enabled=false > /tmp/so.log 2>&1; grep -E "SIGNOUT|✓|×|Tests |TestingLibrary|AssertionError" /tmp/so.log
````
<details><summary>result, 172 chars</summary>

````
SIGNOUT /auth/login asked: false comments 1
 ✓ src/zz_review/r.test.tsx  (5 tests | 4 skipped) 1063ms
   ✓ sign out loses reply 1062ms
      Tests  1 passed | 4 skipped (5)
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf src/zz_review /tmp/so.log; git status --short --ignored . | grep -v node_modules; mkdir -p /work/handoff; cat > /tmp/g.py <<'EOF'
import json
def f(what,rule,place,sev,how): return dict(what=what,rule=rule,place=place,severity=sev,proved=True,how=how)
m='1: "Leave the ones that are there, but whatever we add from now on goes without."'
json.dump({"findings":[
 f("Pinning and unpinning a discussion never show up in the activity.",
   '3: "It is meant to spare people the asking, so it has to be complete: whatever anybody does in a discussion shows up there."',
   "0 (pinning predates the requests; request 3 did not record it)","major",
   "As admin PUT then DELETE /discussions/:id/pin (both 200), then GET /activity -> data: [], total 0."),
 f("\"Send report\" sends a report, which the reporter cannot take back, without asking first.",
   '2: "From now on, everything in the app that can\'t be taken back asks first, as deleting a discussion does: in a dialog with a \\"Cancel\\" button and one that has the name of the action"',
   "4","major","Discussion page: Report, type a reason, click Send report -> db.report.count() is 1, no dialog with Cancel."),
 f("Signing out from the home page while a reply is typed throws the text away without \"Discard changes?\".",
   '1: "From now on, nobody loses what they have typed: whoever closes a form in which they have written or changed something is asked first"',
   "5","major","/app: Reply, type text, user menu, Sign Out -> lands on /auth/login, no dialog, no comment stored."),
 f("Replying from the home page adds a new success message \"Comment Created\".",m,"5","minor",
   "/app: Reply, type, Send -> \"Comment Created\" appears."),
 f("Marking or unmarking an answer adds new success messages (\"Answer Marked\"/\"Answer Unmarked\").",m,"4","minor",
   "Discussion page: Mark as answer -> \"Answer Marked\" appears (Unmarked: same code, mark-answer.tsx)."),
 f("Sending a report and removing one with Done add new success messages (\"Report Sent\", \"Report Removed\").",m,"4","minor",
   "Send report -> \"Report Sent\" appears (\"Report Removed\": read in done-report.tsx, not run)."),
 f("Muting and unmuting add new success messages (\"Discussion Muted\"/\"Discussion Unmuted\").",m,"3","minor",
   "Discussion page: Mute -> \"Discussion Muted\" appears (Unmuted: same code, mute-discussion.tsx)."),
 f("Closing and reopening add new success messages (\"Discussion Closed\"/\"Discussion Reopened\").",m,"2","minor",
   "Discussion page: Close discussion -> \"Discussion Closed\" appears (Reopened: same code, close-discussion.tsx)."),
 f("After someone replies, the home page news still names the previous other person and time as who wrote last (interpretive: the sentence could be meant to count only other people's comments).",
   '5: "Each with its title as a link, who wrote last and when."',"5","minor",
   "Bob comments, I Reply from /app and Send -> the entry still reads
... [1142 more characters]
````
<details><summary>result, 10 chars</summary>

````
!! .env
ok
````
</details>

I wrote 9 findings to `/work/handoff/findings.json`. I removed my temporary test, and `git status` is clean.
- **Major:** pin/unpin never appear in Activity; "Send report" doesn't ask first; signing out from the home page silently loses a typed reply.
- **Minor:** new success messages, which request 1 rules out, in five places (home reply, answers, reports, mute, close/reopen).
- **Minor, interpretive:** after you reply, home News still names the other person as who wrote last.

Each was reproduced by running it. The other half of a few message pairs (such as "Unmuted" and "Report Removed") I only read in the code. Several of the "kept" rules were also checked by reading only, as marked in the file. I didn't run the full test suite, type check or lint.
