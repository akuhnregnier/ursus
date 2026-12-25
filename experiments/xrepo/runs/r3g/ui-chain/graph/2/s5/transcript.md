# 2 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -3; ls . specgraph apps/react-vite .claude/skills /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16568 chars</summary>

````
On branch main
nothing to commit, working tree clean
ca6ff4b Add answers to discussions and confidential reports of comments
b08e95d Add activity page, muting discussions and relative times
488adc8 Add closing of discussions, confirmation for publishing, comment counts and Former member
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
dist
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and doe
... [14068 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 23806 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity and muting
    ACTIVITY-API [behavior]: The mocked API records and lists the activity
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    API-MUTE [api_contract]: Mute and unmute endpoints
    DOM-ACTIVITY [domain]: Activity entry
    DOM-MUTE [domain]: Muted discussion
    MUTE-API [behavior]: The mocked API keeps mutes
    MUTE-UI [behavior]: Mute and Unmute on the discussion page
  ANSWERS [feature]: Answers
    ANSWER-API [behavior]: The mocked API keeps the answer
    ANSWER-UI [behavior]: Mark and see the answer
    API-ANSWER [api_contract]: Answer endpoints
    DOM-ANSWER [domain]: Answer of a discussion
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes and reopens discussions
    CLOSE-UI [behavior]: Admins close and reopen on the discussion page
    DOM-CLOSED [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COUNT [behavior]: The list shows how many comments each discussion has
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
    API-DRAFT [api_contract]: Draft requests of the discussions API
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API keeps drafts
    DRAFT-SESSION [behavior]: Signing in or out forgets loaded data
    DRAFT-UI [be
... [21306 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context DOM-DRAFT DOM-CLOSED DOM-MUTE DOM-ANSWER DRAFT-SESSION TEAM-LEFT DISC-COUNT ACTIVITY-UI FORM-GUARD --rule-titles; cd apps/react-vite; cat package.json | head -30; find src -type f | grep -v node_modules
````
<details><summary>result, 21575 chars</summary>

````
# DOM-DRAFT [domain]: Draft discussion

A discussion is a draft or published (draft: boolean, false unless asked for at creation). A draft is seen only by its author. Publishing makes it a discussion like any other, and it counts as created at the moment of publishing (createdAt is set then). There is no way back to a draft. The author can edit and delete a draft like any discussion, but it can neither be pinned nor commented on. Decided for the owner: publishing a published discussion succeeds and changes nothing. Decided for the owner: editing a draft does not publish it or move its date.

Rules: the shared ones
In: DRAFT

# DOM-CLOSED [domain]: Closed discussion

A discussion is open or closed (closed: boolean, false when created, the same for everyone in the team). Only an ADMIN of its team can close or reopen it. A closed discussion can still be deleted, pinned and unpinned. Decided for the owner: a draft cannot be closed, because nothing has been agreed on in a text nobody else has seen. Decided for the owner: closing and reopening ask no confirmation, since each undoes the other.

Rules: the shared ones
In: CLOSE

# DOM-MUTE [domain]: Muted discussion

Each person mutes and unmutes discussions for themselves (muted: boolean, false until they mute). Muting changes nothing in the discussion and nothing for anybody else. Anybody who can see a discussion can mute it, whatever their role, a closed one and their own draft too. A muted discussion is in the list like any other. Muting is no activity entry. Unmuting brings the entries back, those from while it was muted too.

Rules: the shared ones
In: ACTIVITY

# DOM-ANSWER [domain]: Answer of a discussion

A comment is the answer or not (isAnswer), false when created. A discussion has at most one answer; marking another comment replaces it, and a discussion with an answer is answered. Only the person who started the discussion and the admins of its team mark and unmark. Deleting the answer comment leaves the discussion without an answer. Marking and unmarking change the discussion, so a closed one refuses them; its answer stays shown. Decided for the owner: the person who started the discussion may mark their own comment. Decided for the owner: neither marking, replacing nor unmarking asks for confirmation, since each can be set back.

Rules: the shared ones
In: ANSWERS

# DRAFT-SESSION [behavior]: Signing in or out forgets loaded data

After signing out, signing in or registering, nothing that was loaded 
... [19075 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx testing/mocks/handlers/{comments,activity,index}.ts testing/mocks/{discussion-access,closed,authors,mutes}.ts testing/mocks/db.ts
````
<details><summary>result, 16904 chars</summary>

````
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

import { recordActivity } from '../activity';
import { hideFormerAuthorId, nameAuthor } from '../authors';
import { discussionIsClosed } from '../closed';
import { db, persistDb } from '../db';
import { findVisibleDiscussion } from '../discussion-access';
import { networkDelay, requireAuth } from '../utils';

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
    const where = { id: { equals: commentId } };
    const comment = db.comment.findFirst({ where });
    const discussion =
      comment && findVisibleDiscussion(comment.discussionId, user);
    if (!comment || !discussion) {
      return HttpResponse.json(
        { message: 'Comment not found' },
        { status: 404 },
      );
    }
    if (user!.role !== 'ADMIN' && user!.id !== discussion.authorId) {
      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
    }
    if (discussion.closed) {
      return discussionIsClosed();
    }
    let result = comment;
    if (comment.isAnswer !== isAnswer) {
      if (isAnswer) {
      
... [14404 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/{create-comment,delete-comment,refresh-answer}.ts features/comments/components/create-comment.tsx features/discussions/api/{delete-discussion,get-discussions,publish-discussion,mute-discussion}.ts features/users/api/delete-user.ts
````
<details><summary>result, 10505 chars</summary>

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
      // the list of discussions shows the number of comments
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    // e.g. closed by somebody else meanwhile: show what is there now
    onError: (...args) => {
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
      // the list of discussions shows the number of com
... [8005 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form-drawer,form,leave-guard,discard-dialog}.tsx components/ui/form/form-guard.ts components/ui/form/index.ts utils/format.ts components/ui/date-time/date-time.tsx
````
<details><summary>result, 13259 chars</summary>

````
import * as React from 'react';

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

import { DiscardDialog } from './discard-dialog';
import { FormGuardContext } from './form-guard';
import { LeaveGuard } from './leave-guard';

type FormDrawerProps = {
  isDone: boolean;
  // locks the fields, what is typed during sending would be lost
  isSending: boolean;
  triggerButton: React.ReactElement;
  // false takes the trigger away; a drawer that is open stays, with its text
  isOffered?: boolean;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  isSending,
  triggerButton,
  submitButton,
  isOffered = true,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  const [isChanged, setChanged] = React.useState(false);
  const [isAsking, setAsking] = React.useState(false);
  // only the answer to what was sent from the open form may close it
  const wasSent = React.useRef(false);
  // the same for rendering: the ref is for the effect, which must not run
  // while `isDone` still holds the answer to an earlier sending
  const [hasSent, setSent] = React.useState(false);

  const guard = React.useMemo(
    () => ({
      setChanged,
      markSent: () => {
        wasSent.current = true;
        setSent(true);
      },
    }),
    [],
  );

  const discard = React.useCallback(() => {
    setAsking(false);
    close();
  }, [close]);

  React.useEffect(() => {
    if (isDone && wasSent.current) {
      discard();
    }
  }, [isDone, discard]);

  if (!isOffered && !isOpen) return null;

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(nextOpen) => {
        if (nextOpen) {
          wasSent.current = false;
          setSent(false);
          open();
        } else if (isChanged) {
          setAsking(true);
        } else {
          close();
        }
      }}
    >
      {isOffered && <DrawerTrigger asChild>{triggerButton}</DrawerTrigger>}
      <DrawerContent
        className="flex max-w-[800px] flex-col justify-between sm:max-w-[540px]"
        // or the click would take the focus away from the question it raises
        onPointerDownOutside={(event) =>
          event.detail.originalEvent.preventDefault()
        }
      >
        <div className="flex
... [10759 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/api/get-activity.ts features/activity/components/activity-list.tsx app/routes/app/activity.tsx app/router.tsx lib/react-query.ts testing/test-utils.tsx types/api.ts testing/data-generators.ts testing/mocks/utils.ts; sed -n 1,80p app/routes/app/__tests__/activity.test.tsx; grep -n "removeQueries\|queryClient\.\(clear\|removeQueries\)" -r . 
````
<details><summary>result, 18797 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = ({ page = 1 }: { page?: number } = {}): Promise<{
  data: Activity[];
  meta: Meta;
}> => {
  return api.get('/activity', { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity({ page }),
    // it says what is new: nothing loaded earlier is shown again, whatever
    // changed it (the reader, muting included, or somebody else)
    staleTime: 0,
    gcTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { ArchiveX } from 'lucide-react';
import * as React from 'react';
import { useSearchParams } from 'react-router';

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

export const ActivityList = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const page = Math.max(1, Math.floor(Number(searchParams.get('page'))) || 1);
  const activityQuery = useActivity({ page });

  const meta = activityQuery.data?.meta;
  // e.g. discussions were deleted since the link to this page was made
  const isPastEnd = !!meta && meta.total > 0 && page > meta.totalPages;
  const lastPage = meta?.totalPages;

  React.useEffect(() => {
    if (isPastEnd) {
      setSearchParams({ page: String(lastPage) }, { replace: true });
    }
  }, [isPastEnd, lastPage, setSearchParams]);

  if (activityQuery.isLoading || isPastEnd) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const entries = activityQuer
... [16297 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat ../../specgraph/graph.json | head -40; ls ../../specgraph/nodes | head; ursus show ACTIVITY-UI --checks; grep -n "Dashboard\|getByRole\|goto" e2e/tests/*.ts | head -30; grep -rn "handlers/discussions\|db.comment" src/testing/mocks/handlers/discussions.ts | head
````
<details><summary>result, 3981 chars</summary>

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
api_contracts
behaviors
decisions
domains
features
policies
# ACTIVITY-UI [behavior]: The Activity page

cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
  - navigation entry for members, sentences for every type, link to the discussion, time
  - 20 per page, paging, a page past the end shows the last one
  - opening it again shows what happened meanwhile
  - empty text
e2e/tests/auth.setup.ts:9:  await page.goto('/');
e2e/tests/auth.setup.ts:10:  await page.getByRole('button', { name: 'Get started' }).click();
e2e/tests/auth.setup.ts:12:  await page.getByRole('link', { name: 'Register' }).click();
e2e/tests/auth.setup.ts:25:  await page.getByRole('button', { name: 'Register' }).click();
e2e/tests/auth.setup.ts:29:  await page.getByRole('button', { name: 'Open user menu' }).click();
e2e/tests/auth.setup.ts:30:  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
e2e/tests/auth.setup.ts:38:  await page.getByRole('button', { name: 'Log in' }).click();
e2e/tests/profile.spec.ts:5:  await page.goto('/app');
e2e/tests/profile.spec.ts:6:  await page.getByRole('button', { name: 'Open user menu' }).click();
e2e/tests/profile.spec.ts:7:  await page.getByRole('menuitem', { name: 'Your Profile' }).click();
e2e/tests/profile.spec.ts:8:  await page.getByRole('button', { name: 'Update Profile' }).click();
e2e/tests/profile.spec.ts:11:  await page.getByRole('button', { name: 'Submit' }).click();
e2e/tests/profile.spec.ts:14:    .getByRole('button', { name: 'Close' })
e2e/tests/smoke.spec.ts:11:  await pag
... [1481 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react
T='cd apps/react-vite && yarn vitest run'
A=src/testing/mocks/handlers/__tests__/home.test.ts
U=src/app/routes/app/__tests__/dashboard.test.tsx
ursus new feature HOME --parent APP --title "Home page" --text "The page behind 'Dashboard' shows what is going on in the team." &&
ursus new domain DOM-HOME --parent HOME --title "News and team numbers" --text "News are up to five published discussions of the reader's team in which somebody other than the reader commented within the last seven days (7 times 24 hours), ordered by the newest such comment, newest first. Each names the writer and time of that comment; the reader's own later comments change neither. Muted discussions are not news; closed ones are. The team numbers are its published discussions, the open questions among them (discussions without an answer, closed ones included), the comments on them and the members of the team. They are the same for every member: nobody's draft counts, the reader's own neither, and muted discussions count. Decided for the owner: all of this paragraph beyond five, seven days, somebody else and 'without an answer'." \
  --verification "$T $A" --assert "five, newest first by the newest comment of somebody else" --assert "older than seven days and own comments do not count" --assert "muted discussions are not news and still count in the numbers" --assert "drafts count in no number" --assert "other teams are left out" &&
ursus new api_contract API-HOME --parent HOME --title "GET /home" --text "GET {API_URL}/home answers 200 with { news, numbers }, read as in DOM-HOME. Each of news has discussionId, title, lastCommentBy (first and last name, or 'Former member'), lastCommentAt and closed, and nothing else about the person. numbers has discussions, openQuestions, comments and members, exact. 401 when not signed in." \
  --verification "$T $A" --assert "exactly these fields, Former member for somebody who left" --assert "401 when not signed in" &&
ursus new behavior HOME-API --parent HOME --title "The mocked API serves the home page" --text "The mocked API answers GET /home from its data." --link implements:API-HOME --link implements:DOM-HOME \
  --verification "$T $A" --assert "news and numbers as in DOM-HOME and API-HOME" &&
ursus new behavior HOME-UI --parent HOME --title "The home page shows news and team numbers" --text "Below the greeting, /app has the heading 'News' with each news entry: the title as a link to the discussion, who wrote last and when; without entries 'Nothing new'. Under the heading 'Your team' are the four numbers: discussions, open questions, comments, members. The page is loaded anew each time it is opened." --link depends_on:HOME-API --link implements:DOM-HOME \
  --verification "$T $U" --assert "entry with link, writer and time" --assert "'Nothing new' without news" --assert "numbers with singular, plural and 99+" --assert "opening it again shows what happened meanwhile" &&
ursus new behavior HOME-REPLY --parent HO
... [987 more characters]
````
<details><summary>result, 2126 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
created nodes/behaviors/HOME-REPLY.json
ok: 0 error(s), 0 warning(s)
# Nodes

HOME [feature]: Home page (in APP)
DOM-HOME [domain]: News and team numbers (in HOME)
API-HOME [api_contract]: GET /home (in HOME)
HOME-API [behavior]: The mocked API serves the home page (in HOME, implements API-HOME, implements DOM-HOME)
HOME-UI [behavior]: The home page shows news and team numbers (in HOME, depends_on HOME-API, implements DOM-HOME)
HOME-REPLY [behavior]: Reply from the home page (in HOME, depends_on HOME-UI)

# Rules that bind them (`ursus show ID` has the text)

- POL-DISC-CODE [policy]: Codebase conventions for the discussions work (binds all of them)
- POL-DRAFT-PRIVATE [policy]: A draft is private to its author (binds all of them)
- POL-FORM-DISCARD [policy]: Typed text is not lost without asking (binds all of them)
- POL-NO-SUCCESS-MSG [policy]: No new messages that something has worked (binds all of them)
- POL-CLOSED-FROZEN [policy]: Nothing in a closed discussion changes (binds all of them)
- POL-CONFIRM [policy]: What cannot be taken back asks first (binds all of them)
- POL-COUNT-FORMAT [policy]: How the app shows numbers of things (binds all of them)
- POL-FORMER-MEMBER [policy]: People who left are Former member (binds all of them)
- POL-ACTIVITY-COMPLETE [policy]: Whatever is done in a discussion shows up in the activity (binds all of them)
- POL-MUTE-QUIET [policy]: A muted discussion does not make itself heard (binds all of them)
- POL-DATE-FORMAT [policy]: How the app shows times (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
- DOM-DISC-PIN [domain]: Pinned discussion
- API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
- API-DISC-PIN [api_contract]: Pin and unpin endpoints
- DEC-DISC-URL [decision]: The address holds the list state
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
mkdir -p features/home/{api,components}
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { nameAuthor } from '../authors';
import { db } from '../db';
import { mutedDiscussionIds } from '../mutes';
import { networkDelay, requireAuth } from '../utils';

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
      const muted = mutedDiscussionIds(user!.id);
      const since = Date.now() - NEWS_AGE;

      // drafts are left out for their authors too: the numbers are the team's
      const discussions = db.discussion.findMany({
        where: {
          teamId: { equals: user!.teamId },
          draft: { equals: false },
        },
      });

      let comments = 0;
      let openQuestions = 0;
      const news = [];

      for (const discussion of discussions) {
        const own = db.comment.findMany({
          where: { discussionId: { equals: discussion.id } },
        });
        comments += own.length;
        if (!own.some((comment) => comment.isAnswer)) openQuestions += 1;

        if (muted.has(discussion.id)) continue;
        // reversed first, so that of two at the same moment the later one leads
        const [last] = own
          .filter((comment) => comment.authorId !== user!.id)
          .reverse()
          .sort((a, b) => b.createdAt - a.createdAt);
        if (!last || last.createdAt < since) continue;

        const author = nameAuthor(last.authorId, discussion.teamId);
        news.push({
          discussionId: discussion.id,
          title: discussion.title,
          lastCommentBy: `${author.firstName} ${author.lastName}`,
          lastCommentAt: last.createdAt,
          closed: discussion.closed,
        });
      }

      return HttpResponse.json({
        news: news
          .sort((a, b) => b.lastCommentAt - a.lastCommentAt)
          .slice(0, NEWS_SIZE),
        numbers: {
          discussions: discussions.length,
          openQuestions,
          comments,
          members: db.user.count({
            where: { teamId: { equals: user!.teamId } },
          }),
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
EOF
python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
f='testing/mocks/handlers/index.ts'
sub(f,"import { reportsHandlers","import { homeHandlers } from './home';\nimport { reportsHandlers")
sub(f,"  ...discussionsHandlers,\n","  ...discussionsHandlers,\n  ...homeHandlers,\n")
f='types/api.ts'
open(f,'a'
... [22965 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
s=s[:s.index("test('an open form stays when")]+"""test('an open form stays when its discussion drops out of the news', async () => {
  const { me, other, comment } = await setup();
  const discuss = (title: string) =>
    createDiscussion({ title, teamId: me.teamId, authorId: other.id });
  const second = await discuss('Second');
  comment(undefined, Date.now() - 60_000);
  comment(second.id, Date.now() - 30_000);
  await renderPage(me);
  await findNews();
  const reply = (title: string) =>
    within(screen.getByText(title).closest('li')!);
  for (const title of ['Summer party', 'Second']) {
    await userEvent.click(reply(title).getByRole('button', { name: 'Reply' }));
    await userEvent.type(reply(title).getByRole('textbox'), `to ${title}`);
  }

  // four newer ones push the first out; sending loads the news anew
  for (let i = 0; i < 4; i++) comment((await discuss(`newer ${i}`)).id);
  await userEvent.click(
    reply('Second').getByRole('button', { name: 'Send' }),
  );
  await screen.findByRole('link', { name: 'newer 0' }, WAIT);

  expect(screen.getByRole('textbox')).toHaveValue('to Summer party');
});
"""
open(f,'w').write(s)
EOF
npx prettier --write src/{app,features,components,testing,types} >/dev/null
yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | tail -80
````
<details><summary>result, 1786 chars</summary>

````
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "who comes?",
+   "I do",
+   "who comes?",
+   "who comes?",
+   "who comes?",
  ]

 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:194:22
    192|   await userEvent.click(screen.getByRole('button', { name: 'Discard' }…
    193|   expect(screen.queryByRole('textbox')).not.toBeInTheDocument();
    194|   expect(comments()).toEqual(['who comes?']);
       |                      ^
    195| });
    196| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯

 Test Files  1 failed | 1 passed (2)
      Tests  2 failed | 12 passed (14)
   Start at  08:19:28
   Duration  7.07s (transform 448ms, setup 937ms, collect 968ms, tests 6.56s, environment 448ms, prepare 85ms)

error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/setup-tests.ts
python3 - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
s=s.replace("const comments = () => db.comment.getAll().map((c) => c.body);","""const comments = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((c) => c.body);""")
s=s.replace("expect(comments()).toContain('I do');","expect(comments(discussion.id)).toEqual(['who comes?', 'I do']);")
s=s.replace("expect(comments()).toEqual(['who comes?']);","expect(comments(discussion.id)).toEqual(['who comes?']);")
s=s.replace("const { me, comment } = await setup();\n  comment();\n  await renderApp(","const { me, discussion, comment } = await setup();\n  comment();\n  await renderApp(")
s=s.replace("""  const { me, comment } = await setup();
  comment();
  await renderPage(me);

  await openReply();""","""  const { me, discussion, comment } = await setup();
  comment();
  await renderPage(me);

  await openReply();""")
open(f,'w').write(s)
EOF
npx prettier --write src/app >/dev/null; yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx 2>&1 | grep -v '^\s*$' | tail -50
````
<details><summary>result, 4207 chars</summary>

````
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
    at wrapper
stderr | src/app/routes/app/__tests__/dashboard.test.tsx > leaving the page with typed text asks first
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
stderr | src/app/routes/app/__tests__/dashboard.test.tsx > leaving the page with typed text asks first
Warning: An update to RouterProvider inside a test was not wrapped in act(...).
When testing, code that causes React state updates should be wrapped into act(...):
act(() => {
  /* fire events that update state */
});
/* assert on the output */
This ensures that you're testing the behavior the user would see in the 
... [1707 more characters]
````
</details>

Everything passes. Next I'll break each stated property in the source on purpose, to check that a test notices.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/home.ts';N='src/features/home/components/news.tsx';I='src/components/ui/form/inline-form.tsx'
R='src/features/comments/components/reply-to-discussion.tsx';G='src/features/home/api/get-home.ts';O='src/features/home/components/home-overview.tsx'
M=[(H,'NEWS_SIZE = 5','NEWS_SIZE = 6'),(H,'7 * 24','8 * 24'),(H,'7 * 24','6 * 24'),
(H,'.filter((comment) => comment.authorId !== user!.id)','.filter(() => true)'),
(H,'if (muted.has(discussion.id)) continue;',''),(H,'mutedDiscussionIds(user!.id)',"mutedDiscussionIds('somebody')"),
(H,'          draft: { equals: false },\n',''),(H,'          teamId: { equals: user!.teamId },\n          draft','          draft'),
(H,'where: { teamId: { equals: user!.teamId } },',''),(H,'comment.isAnswer)','false)'),
(H,'.sort((a, b) => b.lastCommentAt - a.lastCommentAt)',''),
(H,'nameAuthor(last.authorId, discussion.teamId)',"{firstName:'x',lastName:'y'}"),
(H,"if (error) {","if (false) {"),
(N,'!entry.closed && (','true && ('),(N,'isOffered: !entry.closed','isOffered: true'),
(N,'...replying.filter(','...[].filter('),(N,'changed.length > 0','false'),
(I,'isChanged ? setAsking(true) : onClose()','onClose()'),(I,'isChanged ? setAsking(true) : onClose()','setAsking(true)'),
(I,'disabled={isSending} className','className'),
(R,'{ onSuccess: formProps.onClose },','{},'),
(G,'    staleTime: 0,\n    gcTime: 0,','    staleTime: 60000,'),
('src/features/comments/api/create-comment.ts',"      queryClient.invalidateQueries({ queryKey: ['home'] });\n      onSuccess","      onSuccess"),
(O,"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`"),
]
for f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run('yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts src/app/routes/app/__tests__/dashboard.test.tsx',shell=True,capture_output=True)
    open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a),'->',repr(b),flush=True)
EOF
python3 -I /tmp/mut.py; git status --short
````
<details><summary>result, 2509 chars</summary>

````
caught home.ts 'NEWS_SIZE = 5' -> 'NEWS_SIZE = 6'
caught home.ts '7 * 24' -> '8 * 24'
caught home.ts '7 * 24' -> '6 * 24'
caught home.ts '.filter((comment) => comment.authorId !== user!.id)' -> '.filter(() => true)'
caught home.ts 'if (muted.has(discussion.id)) continue;' -> ''
caught home.ts 'mutedDiscussionIds(user!.id)' -> "mutedDiscussionIds('somebody')"
caught home.ts '          draft: { equals: false },\n' -> ''
caught home.ts '          teamId: { equals: user!.teamId },\n          draft' -> '          draft'
caught home.ts 'where: { teamId: { equals: user!.teamId } },' -> ''
caught home.ts 'comment.isAnswer)' -> 'false)'
caught home.ts '.sort((a, b) => b.lastCommentAt - a.lastCommentAt)' -> ''
caught home.ts 'nameAuthor(last.authorId, discussion.teamId)' -> "{firstName:'x',lastName:'y'}"
caught home.ts 'if (error) {' -> 'if (false) {'
caught news.tsx '!entry.closed && (' -> 'true && ('
SURVIVED news.tsx 'isOffered: !entry.closed' -> 'isOffered: true'
caught news.tsx '...replying.filter(' -> '...[].filter('
caught news.tsx 'changed.length > 0' -> 'false'
caught inline-form.tsx 'isChanged ? setAsking(true) : onClose()' -> 'onClose()'
caught inline-form.tsx 'isChanged ? setAsking(true) : onClose()' -> 'setAsking(true)'
caught inline-form.tsx 'disabled={isSending} className' -> 'className'
caught reply-to-discussion.tsx '{ onSuccess: formProps.onClose },' -> '{},'
caught get-home.ts '    staleTime: 0,\n    gcTime: 0,' -> '    staleTime: 60000,'
caught create-comment.ts "      queryClient.invalidateQueries({ queryKey: ['home'] });\n      onSuccess" -> '      onSuccess'
caught home-overview.tsx "formatCount(numbers.comments, 'comment')" -> '`${numbers.comments} comments`'
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-to-discussion.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/
... [9 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 -I - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
a="  await waitFor(\n    () =>\n      expect(\n        screen.queryByRole('button', { name: 'Send' }),"
assert a in s
s=s.replace(a,"""  await screen.findByText('Discussion is closed', {}, WAIT);
  await waitFor(() => expect(field).toBeEnabled(), WAIT);
  await waitFor(
    () =>
      expect(
        screen.queryByRole('button', { name: /Send/ }),""")
open(f,'w').write(s)
f='src/features/comments/components/reply-to-discussion.tsx'
s=open(f).read()
a="""          // `isOffered` is false: the discussion has been closed meanwhile
          if (!formProps.isOffered) return;
"""
assert a in s
open(f,'w').write(s.replace(a,''))
EOF
npx prettier --write src/app src/features >/dev/null
python3 -I - <<'EOF'
import re
s=open('/tmp/mut.py').read()
s=re.sub(r"M=\[.*?\n\]\n","M=[(N,'isOffered: !entry.closed','isOffered: true'),(R,'{ onSuccess: formProps.onClose },','{},')]\n",s,flags=re.S)
open('/tmp/mut2.py','w').write(s)
EOF
python3 -I /tmp/mut2.py
yarn -s vitest run 2>&1 | grep -E "Test Files|Tests |✗|×|FAIL" | tail -20; yarn -s check-types 2>&1 | tail; yarn -s lint 2>&1 | tail -20
````
<details><summary>result, 197 chars</summary>

````
caught news.tsx 'isOffered: !entry.closed' -> 'isOffered: true'
caught reply-to-discussion.tsx '{ onSuccess: formProps.onClose },' -> '{},'
 Test Files  46 passed (46)
      Tests  197 passed (197)
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react; ursus check --strict; ursus affected --since HEAD; ursus fmt --check; echo fmt=$?; ursus context --since HEAD --checks | grep -v '^\s*-' | sort -u | head -60
cd apps/react-vite; cat playwright.config.ts; cat .env; which pm2
````
<details><summary>result (error), 3952 chars</summary>

````
Exit code 1
ok: 0 error(s), 0 warning(s)
Changed: HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI, HOME-REPLY
Changed, but not in what they say: APP
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
fmt=0

# Checks of the nodes
# Checks of the rules and contracts that bind them
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx  # HOME-UI, HOME-REPLY
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # POL-NO-SUCCESS-MSG
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-publish-confirm.test.tsx  # POL-CONFIRM
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/forms-discard.test.tsx  # POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx  # POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run src/lib/__tests__/auth-cache.test.tsx  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts  # POL-ACTIVITY-COMPLETE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts src/app/routes/app/discussions/__tests__/discussions-close.test.tsx  # POL-CLOSED-FROZEN
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts src/app/routes/app/discussions/__tests__/former-member.test.tsx  # POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts  # DOM-HOME, API-HOME, HOME-API
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/mute.test.ts  # POL-MUTE-QUIET
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts  # POL-COUNT-FORMAT
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts src/components/ui/date-time src/app/routes/app/__tests__/times.test.tsx  # POL-DATE-FORMAT
import { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 * See https://playwright.dev/docs/test
... [1452 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react && ursus edit HOME-REPLY --assert "the field is locked while sending" && ursus check --strict
cd apps/react-vite; ls e2e/.auth 2>/dev/null; PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers timeout 200 yarn -s playwright test --reporter=line 2>&1 | tail -30; git status --short
````
<details><summary>result, 1984 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
user.json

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
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/features/APP.json
?? src/app/routes/app/__tests__/dashboard.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/features/comments/components/reply-to-discussion.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
?? ../../specgraph/nodes/api_contracts/API-HOME.json
?? ../../specgraph/nodes/behaviors/HOME-API.json
?? ../../specgraph/nodes/behaviors/HOME-REPLY.json
?? ../../specgraph/nodes/behaviors/HOME-UI.json
?? ../../specgraph/nodes/domains/DOM-HOME.json
?? ../../specgraph/nodes/features/HOME.json
````
</details>

The repo's Playwright version wants a browser build that isn't installed. I'll drive the preinstalled Chromium with my own script against the dev server.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
(yarn -s dev --port 3000 >/tmp/dev.log 2>&1 &) ; sleep 6
cat > /tmp/ui.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  await p.goto('http://localhost:3000/auth/register');
  await p.getByLabel('First Name').fill('Ann');
  await p.getByLabel('Last Name').fill('Lee');
  await p.getByLabel('Email Address').fill('ann@example.com');
  await p.getByLabel('Password').fill('password12345');
  await p.getByLabel('Team Name').fill('Crew');
  await p.getByRole('button', { name: 'Register' }).click();
  await p.getByText('Nothing new').waitFor();
  await p.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db'));
    const me = db.user[0];
    db.user.push({ ...me, id: 'bo', firstName: 'Bo', lastName: 'Berg', email: 'bo@example.com' });
    db.discussion = [{ id: 'd1', title: 'Summer party', body: 'x', authorId: 'bo', teamId: me.teamId, pinned: false, draft: false, closed: false, createdAt: Date.now() }];
    db.comment = [{ id: 'c1', body: 'Who comes?', authorId: 'bo', discussionId: 'd1', isAnswer: false, createdAt: Date.now() }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await p.reload();
  await p.getByRole('button', { name: 'Reply' }).click();
  await p.getByLabel('Your reply').fill('I do');
  await p.screenshot({ path: '/tmp/home.png' });
  await p.getByRole('link', { name: 'Discussions' }).click();
  await p.getByRole('dialog').getByRole('button', { name: 'Keep editing' }).click();
  await p.getByRole('button', { name: 'Send' }).click();
  await p.getByText('2 comments').waitFor();
  console.log(await p.locator('main').innerText(), errors);
  await b.close();
})();
EOF
timeout 100 node /tmp/ui.cjs; pkill -f "vite.*--port 3000"; git status --short | grep -v specgraph | grep -v src/
````
<details><summary>result, 297 chars</summary>

````
Dashboard
Welcome Ann Lee
News
Summer party

Bo Berg wrote last, Today, 08:25

Reply
Your team
1 discussion
1 open question
2 comments
2 members
Your role is : ADMIN

In this application you can:

Create discussions
Edit discussions
Delete discussions
Comment on discussions
Delete all comments []
````
</details>

**18. Read** 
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

**19. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Test database is not reset between tests** (minor). Tried: asserting on all comments of `db`. Happened: comments of earlier tests in the same file were there; `resetDb` in `setup-tests.ts` only clears localStorage. Wanted: an empty db per test. Did: filtered by discussion id.
- **A loading button changes its accessible name** (minor). Tried: waiting until the button 'Send' is gone. Happened: it passed while the request was still running, because the spinner adds to the name; a mutation run exposed the weak test. Did: match `/Send/` and wait for the refusal message first.
- **e2e tests cannot run here** (minor). Tried: `yarn playwright test`. Happened: the repo's Playwright wants chromium_headless_shell-1217, which is not installed; `pm2`, used by `yarn test-e2e`, is not on PATH either. Wanted: the smoke test. Did: drove the preinstalled Chromium against `yarn dev` with a throwaway script (register, seed, reply, leave guard).
EOF
cd /work/bulletproof-react/apps/react-vite
yarn -s vitest run 2>&1 | grep -E "Test Files|Tests |FAIL"; yarn -s check-types; echo types=$?; yarn -s lint; echo lint=$?
cd ../..; git add -A && git commit -qm "Add news with replies and team numbers to the home page

/app now shows the latest comments of others (with Reply in place) and
the team's numbers, served by GET /home in the mocked API.

Open decisions:
- 'who wrote last' is the newest comment of somebody else; alternative: the newest comment, own ones included (DOM-HOME)
- seven days are 7 x 24 hours; alternative: calendar days (DOM-HOME)
- muted discussions are no news but count in the numbers (DOM-HOME)
- closed discussions are news, without Reply; alternative: leave them out (DOM-HOME, HOME-REPLY)
- numbers count published discussions only, the reader's own drafts neither; closed ones without answer are open questions (DOM-HOME)
- GET /home news entries also carry closed (API-HOME)
- several reply forms can be open; an open one stays when its entry drops out (HOME-REPLY)
- no message after a reply (HOME-REPLY, POL-NO-SUCCESS-MSG)
````
<details><summary>result, 211 chars</summary>

````
 Test Files  46 passed (46)
      Tests  197 passed (197)
types=0
lint=0
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
8e65376 Add news with replies and team numbers to the home page
````
</details>

The home page at `/app` now has the **News** and **Your team** sections below the greeting, served by a new `GET /home` in the mocked API. Reply opens the form in place, and typed text isn't dropped by Cancel or by leaving the page without asking. It's committed as one commit (`8e65376`), with the spec graph updated under a new `HOME` feature.

**Decisions for you to overrule if you like**
- **"Who wrote last":** this is the latest comment by somebody else, so replying yourself doesn't change the line or the order.
- **Seven days:** counted as 7 × 24 hours, not calendar days.
- **Muted discussions:** they don't appear in News but still count in the team numbers.
- **Closed discussions:** they can appear in News, but without Reply. To support that, each news entry in `GET /home` also has a `closed` field you didn't ask for.
- **Drafts:** they aren't counted, not even your own. A closed discussion without an answer still counts as an open question.
- **Reply forms:** several can be open at once. An open one stays on screen even if its discussion drops out of the five.
- **After sending:** there's no success message, because an existing project rule forbids new ones.
- **Old content:** I kept the role text and permissions list, below the new sections.

**Checks**
- **Tests:** all 197 pass, including the new ones for the API and the page.
- **Type check and lint:** both clean.
- **Spec checks:** `ursus check --strict` and `ursus sync` are ok.
- **Do the tests catch breakage:** I broke the new behaviour on purpose, one change at a time. One change went unnoticed because a test was weak; I fixed the test, and it now catches it.
- **Real browser:** with my own script in Chromium, I registered, added test data, replied and tried leaving with typed text. It worked, with no page errors.
- **Not run:** the repo's Playwright end-to-end tests. They need a browser build that isn't installed, and `yarn test-e2e` also needs `pm2`, which is missing.

The work log is at `/work/handoff/worklog.md`, outside the repository.
