# 1 / s4


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . specgraph .claude/skills /work/handoff apps/react-vite apps/react-vite/src apps/react-vite/src/features/*/* apps/react-vite/src/testing apps/react-vite/src/testing/mocks apps/react-vite/src/testing/mocks/handlers apps/react-vite/e2e /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 17344 chars</summary>

````
On branch main
nothing to commit, working tree clean
ae6da85 Add the Activity page, muting of discussions, and relative times
82c8720 Add closed discussions, comment counts, publish confirmation, Former member
e2b9305 Add drafts, a discard-changes question on forms, and draft privacy
5eba2c2 Initial commit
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

/work/handoff:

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

apps/react-vite/e2e:
tests

apps/react-vite/src:
app
assets
components
config
features
hooks
index.css
lib
main.tsx
testing
types
utils
vite-env.d.ts

apps/react-vite/src/features/activity/api:
get-activity.ts

apps/react-vite/src/features/activity/components:
activity-list.tsx

apps/react-vite/src/features/auth/components:
__tests__
login-form.tsx
register-form.tsx

apps/react-vite/src/features/comments/api:
create-comment.ts
delete-comment.ts
get-comments.ts

apps/react-vite/src/features/comments/components:
comments-list.tsx
comments.tsx
create-comment.tsx
delete-comment.tsx

apps/react-vite/src/features/discussions/api:
close-discussion.ts
create-discussion.ts
delete-discussion.ts
get-discussion.ts
get-discussions.ts
mute-discussion.ts
pin-discussion.ts
publish-discussion.ts
reopen-discussion.ts
unmute-discussion.ts
unpin-discussion.ts
update-discussion.ts

apps/react-vite/src/features/discussions/components:
close-discussion.tsx
create-discussion.tsx
delete-discussion.tsx
discussion-view.tsx
discussions-filters.tsx
discussions-list.tsx
mute-discussion.tsx
pin-discussion.tsx
publish-discussion.tsx
update-discussion.tsx

apps/react-vite/src/features/discussions/hooks:
use-discussion-list-navigation.ts

apps/react-vite/src/features/discussions/utils:
list-params.ts

apps/react-vite/src/features/teams/api:
get-teams.ts

apps/react-vite/src/features/users/api:
delete-user.ts
get-users.ts
update-profile.ts

apps/react-vite/src/features/users/components:
delete-user.tsx
update-profile.tsx
users-list.tsx

apps/react-vite/src/testing:
data-generators.ts
mocks
setup-tests.ts
test-
... [14844 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; ursus context --outline
````
<details><summary>result, 15605 chars</summary>

````
# Nodes

APP [feature]: Team discussion app
  ACTIVITY [feature]: Activity
    ACTIVITY-API [behavior]: The mocked API records and lists activity
    ACTIVITY-UI [behavior]: The Activity page
    API-ACTIVITY [api_contract]: GET /activity
    DOM-ACTIVITY [domain]: Activity entry
  CLOSE [feature]: Closed discussions
    API-CLOSE [api_contract]: Close and reopen endpoints
    CLOSE-API [behavior]: The mocked API closes, reopens and freezes
    CLOSE-UI [behavior]: Close, reopen and see Closed
    DOM-CLOSE [domain]: Closed discussion
  DISC [feature]: Find and pin discussions
    API-DISC-LIST [api_contract]: GET /discussions with search, sort and page
    API-DISC-PIN [api_contract]: Pin and unpin endpoints
    DEC-DISC-URL [decision]: The address holds the list state
    DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions
    DISC-API-PIN [behavior]: Pin API enforces the admin rule and the limit of 3
    DISC-API-WRITE [behavior]: Create and edit requests cannot set the pinned state
    DISC-COMMENT-COUNT [behavior]: Each list row shows the number of comments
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
    API-DRAFT [api_contract]: Draft field and publish endpoint
    DOM-DRAFT [domain]: Draft discussion
    DRAFT-API [behavior]: The mocked API saves and publishes drafts
    DRAFT-PRIVATE [behavior]: Other people's drafts are invisible
    DRAFT-UI [behavior]: Save as draft, see Draft, publish
    POL-DRAFT-PRIVATE [policy]: Nobody but the author learns that a draft exists
  FORM [feature]: Forms and messages
    FORM-DISCARD [behavior]: Closing a changed form asks first
    POL-FORM-DISCARD [policy]: Nobody loses what they have typed
    POL-NO-SUCCESS-MSG [policy]: No new success messages
  MEMBERS [feature]: People who left
    MEMBER-REMOVED [behavior]: Removing a member leaves their writing
  MUTE [feature]: Muted
... [13105 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{comments,discussions,index,activity}.ts testing/mocks/{db,utils}.ts
````
<details><summary>result, 29656 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  discussionClosed,
  findVisibleDiscussion,
  networkDelay,
  presentAuthor,
  recordActivity,
  requireAuth,
  withoutFormerAuthor,
} from '../utils';

type CreateCommentBody = {
  body: string;
  discussionId: string;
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

      const total = db.comment.count({
        where: {
          discussionId: {
            equals: discussionId,
          },
        },
      });

      const totalPages = Math.ceil(total / 10);

      const discussion = db.discussion.findFirst({
        where: { id: { equals: discussionId } },
      });
      const teamId = discussion?.teamId ?? user?.teamId;

      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map(({ authorId, ...comment }) => ({
          ...comment,
          author: presentAuthor(authorId, teamId),
        }));
      return HttpResponse.json({
        data: comments,
        meta: {
          page,
          total,
          totalPages,
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.post(`${env.API_URL}/comments`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as CreateCommentBody;
      const discussion = findVisibleDiscussion(user, data.discussionId);
      if (!discussion) {
        return HttpResponse.json(
          { message: 'Discussion not found' },
          { status: 404 },
        );
      }
      if (discussion.draft) {
        return HttpResponse.json(
          { message: 'You ca
... [27156 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/*/*.tsx features/comments/api/*; cat features/discussions/components/{discussions-list,discussion-view,close-discussion}.tsx types/api.ts; cat app/router.tsx app/routes/app/{discussions/discussion,root}.tsx; ls -R app config components/ui lib testing/mocks/handlers/__tests__; cat config/paths.ts lib/authorization.tsx
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ba23bde9-2358-4345-a3b6-23777f321e3e/tool-results/bsbxuj2mi.txt

Preview (start and end):
import { ArchiveX } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { useUser } from '@/lib/auth';
import { POLICIES, Authorization } from '@/lib/authorization';
import { User } from '@/types/api';
import { formatDate } from '@/utils/format';

import { useInfiniteComments } from '../api/get-comments';

import { DeleteComment } from './delete-comment';

[… 29.4KB omitted …]
export enum ROLES {
  ADMIN = 'ADMIN',
  USER = 'USER',
}

type RoleTypes = keyof typeof ROLES;

export const POLICIES = {
  'comment:delete': (user: User, comment: Comment) => {
    if (user.role === 'ADMIN') {
      return true;
    }

    if (user.role === 'USER' && comment.author?.id === user.id) {
      return true;
    }

    return false;
  },
};

export const useAuthorization = () => {
  const user = useUser();

  if (!user.data) {
    throw Error('User does not exist!');
  }

  const checkAccess = React.useCallback(
    ({ allowedRoles }: { allowedRoles: RoleTypes[] }) => {
      if (allowedRoles && allowedRoles.length > 0 && user.data) {
        return allowedRoles?.includes(user.data.role);
      }

      return true;
    },
    [user.data],
  );

  return { checkAccess, role: user.data.role };
};

type AuthorizationProps = {
  forbiddenFallback?: React.ReactNode;
  children: React.ReactNode;
} & (
  | {
      allowedRoles: RoleTypes[];
      policyCheck?: never;
    }
  | {
      allowedRoles?: never;
      policyCheck: boolean;
    }
);

export const Authorization = ({
  policyCheck,
  allowedRoles,
  forbiddenFallback = null,
  children,
}: AuthorizationProps) => {
  const { checkAccess } = useAuthorization();

  let canAccess = false;

  if (allowedRoles) {
    canAccess = checkAccess({ allowedRoles });
  }

  if (typeof policyCheck !== 'undefined') {
    canAccess = policyCheck;
  }

  return <>{canAccess ? children : forbiddenFallback}</>;
};
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/ba23bde9-2358-4345-a3b6-23777f321e3e/tool-results/bsbxuj2mi.txt"
}
````
<details><summary>result, 37262 chars</summary>

````
1	import { ArchiveX } from 'lucide-react';
2	
3	import { Button } from '@/components/ui/button';
4	import { MDPreview } from '@/components/ui/md-preview';
5	import { Spinner } from '@/components/ui/spinner';
6	import { useUser } from '@/lib/auth';
7	import { POLICIES, Authorization } from '@/lib/authorization';
8	import { User } from '@/types/api';
9	import { formatDate } from '@/utils/format';
10	
11	import { useInfiniteComments } from '../api/get-comments';
12	
13	import { DeleteComment } from './delete-comment';
14	
15	type CommentsListProps = {
16	  discussionId: string;
17	  closed: boolean;
18	};
19	
20	export const CommentsList = ({ discussionId, closed }: CommentsListProps) => {
21	  const user = useUser();
22	  const commentsQuery = useInfiniteComments({ discussionId });
23	
24	  if (commentsQuery.isLoading) {
25	    return (
26	      <div className="flex h-48 w-full items-center justify-center">
27	        <Spinner size="lg" />
28	      </div>
29	    );
30	  }
31	
32	  const comments = commentsQuery.data?.pages.flatMap((page) => page.data);
33	
34	  if (!comments?.length)
35	    return (
36	      <div
37	        role="list"
38	        aria-label="comments"
39	        className="flex h-40 flex-col items-center justify-center bg-white text-gray-500"
40	      >
41	        <ArchiveX className="size-10" />
42	        <h4>No Comments Found</h4>
43	      </div>
44	    );
45	
46	  return (
47	    <>
48	      <ul aria-label="comments" className="flex flex-col space-y-3">
49	        {comments.map((comment, index) => (
50	          <li
51	            aria-label={`comment-${comment.body}-${index}`}
52	            key={comment.id || index}
53	            className="w-full bg-white p-4 shadow-sm"
54	          >
55	            <Authorization
56	              policyCheck={POLICIES['comment:delete'](
57	                user.data as User,
58	                comment,
59	              )}
60	            >
61	              <div className="flex justify-between">
62	                <div>
63	                  <span className="text-xs font-semibold">
64	                    {formatDate(comment.createdAt)}
65	                  </span>
66	                  {comment.author && (
67	                    <span className="text-xs font-bold">
68	                      {' '}
69	                      by {comment.author.firstName} {comment.author.lastName}
70	                    </span>
71	                  )}
72	                </div>
73	                {!closed && (
74	              
... [34762 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; ursus context DRAFT-API MUTE-UI CLOSE-UI CLOSE-API DOM-CLOSE DISC-COMMENT-COUNT ACTIVITY-API API-ACTIVITY DOM-ACTIVITY ACTIVITY-UI MEMBER-REMOVED; ursus show API-DRAFT --checks; ursus show CLOSE-UI --checks
````
<details><summary>result, 22628 chars</summary>

````
# DRAFT-API [behavior]: The mocked API saves and publishes drafts

When a client saves, publishes, edits, deletes, pins or comments on a draft, the mocked API acts or refuses as API-DRAFT says.

Rules: the shared ones
In: DRAFT
Implements: API-DRAFT, DOM-DRAFT

# MUTE-UI [behavior]: Mute and unmute on the discussion page

The page of a discussion has the button `Mute`, or `Unmute` when the person has muted it; pressing it switches at once, without a question and without a success message.

Rules: the shared ones, POL-DISC-CODE
In: MUTE
Depends on: MUTE-API

# CLOSE-UI [behavior]: Close, reopen and see Closed

On the page of a published discussion admins have the button `Close discussion`, or `Reopen discussion` when it is closed; others have neither. A closed discussion shows `Closed` in its list row (a separate element of the title cell) and on its page. While it is closed the page offers no Update Discussion, no Create Comment and no Delete Comment; Delete Discussion and Pin stay. No success message for closing or reopening. When the API refuses a change because the discussion has meanwhile been closed, the page takes the offer away; a form that is open at that moment stays open with what was typed, without its Submit button.

Rules: the shared ones
In: CLOSE
Implements: DOM-CLOSE
Depends on: CLOSE-API, DRAFT-UI

# CLOSE-API [behavior]: The mocked API closes, reopens and freezes

The mocked API closes and reopens discussions as API-CLOSE says, and refuses changes to a closed one.

Rules: the shared ones
In: CLOSE
Implements: API-CLOSE, DOM-CLOSE

# DOM-CLOSE [domain]: Closed discussion

A discussion is open or closed (`closed: boolean`, open when created). Only an ADMIN of the discussion's team can close it or reopen it. Closing and reopening can each be undone by the other, so neither asks first. Decided for the owner: a draft cannot be closed, since nothing has been agreed in what only its author sees.

Rules: the shared ones
In: CLOSE

# DISC-COMMENT-COUNT [behavior]: Each list row shows the number of comments

Each row of the discussion list shows how many comments the discussion has, such as `0 comments`, `1 comment`, `12 comments` or `99+ comments`. The list answer of the API carries the exact number as `commentCount` on each discussion. The list next shown after a comment was created or deleted has the new number.

Rules: the shared ones, POL-DISC-CODE
In: DISC
Depends on: DISC-FRESH

# ACTIVITY-API [behavior]: The mocked API records and lists act
... [20128 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/layouts/dashboard-layout.tsx app/routes/app/{users,activity}.tsx features/discussions/components/create-discussion.tsx components/ui/form/form-drawer.tsx lib/{auth.tsx,react-query.ts,api-client.ts}; cat features/activity/*/*; cat features/discussions/api/{get-discussion,close-discussion}.ts; cat testing/{test-utils.tsx,data-generators.ts}; cat app/routes/app/discussions/__tests__/discussion-closed.test.tsx | head -90
````
<details><summary>result, 2228 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/ba23bde9-2358-4345-a3b6-23777f321e3e/tool-results/busleudqy.txt

Preview (start and end):
import { useQueryClient } from '@tanstack/react-query';
import { Activity, Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } from '@/components/ui/button';
import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import { paths } from '@/config/paths';
import { useLogout } from '@/lib/auth';
[… 29.2KB omitted …]
  });
  await screen.findByRole('heading', { name: 'Agreed' });
};

const button = (name: string) => screen.queryByRole('button', { name });

const close = (id: string) =>
  db.discussion.update({
    where: { id: { equals: id } },
    data: { closed: true },
  });

const changeButtons = ['Update Discussion', 'Create Comment', 'Delete Comment'];

test(
  'an admin closes and reopens a discussion on its page',
  { timeout: 20000 },
  async () => {
    useNotifications.setState({ notifications: [] });
    const { user, id } = await setup('ADMIN');
    await openPage(user, id);
    await screen.findByText('My comment');
    expect(
      screen.queryByText('Closed', { exact: true }),
    ).not.toBeInTheDocument();

    await userEvent.click(
      screen.getByRole('button', { name: 'Close discussion' }),
    );

    await screen.findByRole(
      'button',
      { name: 'Reopen discussion' },
      { timeout: 4000 },
    );
    expect(button('Close discussion')).toBeNull();
    expect(screen.getByText('Closed', { exact: true })).toBeInTheDocument();
    for (const name of changeButtons) expect(button(name)).toBeNull();
    expect(screen.getByText('My comment')).toBeInTheDocument();

    await userEvent.click(
      screen.getByRole('button', { name: 'Reopen discussion' }),
    );

    await screen.findByRole(
      'button',
      { name: 'Close discussion' },
      { timeout: 4000 },
    );
    for (const name of changeButtons) expect(button(name)).not.toBeNull();
</persisted-output>
````
</details>

I've read the graph rules and the comment code, and I'm now checking the UI patterns before writing the new spec nodes.


**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/ba23bde9-2358-4345-a3b6-23777f321e3e/tool-results/busleudqy.txt"
}
````
<details><summary>result, 36412 chars</summary>

````
1	import { useQueryClient } from '@tanstack/react-query';
2	import { Activity, Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
3	import { useEffect, useState } from 'react';
4	import { NavLink, useNavigate, useNavigation } from 'react-router';
5	
6	import logo from '@/assets/logo.svg';
7	import { Button } from '@/components/ui/button';
8	import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
9	import { paths } from '@/config/paths';
10	import { useLogout } from '@/lib/auth';
11	import { ROLES, useAuthorization } from '@/lib/authorization';
12	import { cn } from '@/utils/cn';
13	
14	import {
15	  DropdownMenu,
16	  DropdownMenuContent,
17	  DropdownMenuItem,
18	  DropdownMenuSeparator,
19	  DropdownMenuTrigger,
20	} from '../ui/dropdown';
21	import { Link } from '../ui/link';
22	
23	type SideNavigationItem = {
24	  name: string;
25	  to: string;
26	  icon: (props: React.SVGProps<SVGSVGElement>) => JSX.Element;
27	};
28	
29	const Logo = () => {
30	  return (
31	    <Link className="flex items-center text-white" to={paths.home.getHref()}>
32	      <img className="h-8 w-auto" src={logo} alt="Workflow" />
33	      <span className="text-sm font-semibold text-white">
34	        Bulletproof React
35	      </span>
36	    </Link>
37	  );
38	};
39	
40	const Progress = () => {
41	  const { state, location } = useNavigation();
42	
43	  const [progress, setProgress] = useState(0);
44	
45	  useEffect(() => {
46	    setProgress(0);
47	  }, [location?.pathname]);
48	
49	  useEffect(() => {
50	    if (state === 'loading') {
51	      const timer = setInterval(() => {
52	        setProgress((oldProgress) => {
53	          if (oldProgress === 100) {
54	            clearInterval(timer);
55	            return 100;
56	          }
57	          const newProgress = oldProgress + 10;
58	          return newProgress > 100 ? 100 : newProgress;
59	        });
60	      }, 300);
61	
62	      return () => {
63	        clearInterval(timer);
64	      };
65	    }
66	  }, [state]);
67	
68	  if (state !== 'loading') {
69	    return null;
70	  }
71	
72	  return (
73	    <div
74	      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
75	      style={{ width: `${progress}%` }}
76	    ></div>
77	  );
78	};
79	
80	export function DashboardLayout({ children }: { children: React.ReactNode }) {
81	  const navigate = useNavigate();
82	  const queryClient = useQueryClient();
83	  const logout = useLogout({
84	    onSuccess: () => {
... [33912 more characters]
````
</details>

**9. MarkChapter** 
````
{
 "title": "Specification in the graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react; ursus show POL-DISC-CODE | tail -40; ursus show POL-ACTIVITY-COMPLETE | sed -n '/links/,$p'; ursus show DISC-FRESH ACTIVITY-UI DOM-ACTIVITY --checks; ursus new --help
````
<details><summary>result, 7290 chars</summary>

````
# POL-DISC-CODE [policy, hard]: Codebase conventions for the discussions work

All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion', 'Publish' in the dialog after Submit, and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.
--- links out:
constrains	ACTIVITY	Activity
constrains	DISC	Find and pin discussions
constrains	MUTE	Muted discussions
--- linked from:
--- links out:
constrains	APP	Team discussion app
--- linked from:
# DISC-FRESH [behavior]: The list is current after create, edit and delete

When a discussion has been created, edited, published, closed, reopened or deleted, or a comment on it created or deleted, the list next shown (any search, sort or page) reflects it.
- Editing and publishing invalidate all discussion lists and the discussion itself.
- When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to a hand-typed or outdated link.
- A created or edited discussion that does not match the active search is not shown; the search is not cleared.
--- checks:
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__
... [4790 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react
set -e
T=apps/react-vite
H="cd $T && yarn vitest run src/testing/mocks/handlers/__tests__"
P="cd $T && yarn vitest run src/app/routes/app"
ursus new feature ANSWER --parent APP --title "Answers" --text "A comment can be marked as the answer to the question a discussion asks."
ursus new domain DOM-ANSWER --parent ANSWER --title "Answer" \
 --text "A comment is the answer of its discussion or not (\`isAnswer\`, false when written); a discussion is answered (\`answered\`) when one of its comments is the answer. There is at most one answer per discussion: marking another replaces it. Who may mark and unmark: the person who started the discussion, and the admins of its team; any comment can be marked, their own too. Both can be undone, so neither asks first. When the answer is deleted the discussion is unanswered." \
 --verification "$H/comments-answer.test.ts" --assert "one answer at most, marking another replaces it" --assert "author of the discussion and admins of the team only" --assert "deleting the answer leaves the discussion unanswered"
ursus new api_contract API-ANSWER --parent ANSWER --title "Answer endpoints, isAnswer and answered" --link implements:DOM-ANSWER \
 --text "PUT {API_URL}/comments/:commentId/answer marks the comment as the answer and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment, persisted. Marking the answer again and unmarking a comment that is not the answer succeed and change nothing. Refusals leave the data unchanged and answer \`{ message }\`: 401 signed out; 404 \`Comment not found\` when the comment is missing or the caller cannot see its discussion (another team's, another person's draft); 403 for someone who neither started the discussion nor is an admin; 409 \`Discussion is closed\`. Every comment in every API answer carries \`isAnswer\` and every discussion \`answered\` (both false for stored data without them); no create or edit request can set them. GET /comments puts the answer first, before the comments are cut into pages; the others keep their order." \
 --verification "$H/comments-answer.test.ts" --assert "200 with the comment; repeating changes nothing" --assert "401, 404, 403 and 409 leave the data unchanged" --assert "isAnswer in comment answers, answered in every discussion answer" --assert "the answer is first even when it was on a later page" --assert "a comment create request cannot set isAnswer"
ursus new behavior ANSWER-API --parent ANSWER --title "The mocked API keeps the answer" --link implements:API-ANSWER --link implements:DOM-ANSWER \
 --text "The mocked API marks and unmarks answers as API-ANSWER says." \
 --verification "$H/comments-answer.test.ts" --assert "as API-ANSWER says" --assert "marking and unmarking make one activity entry each, repeats and refusals none"
ursus new behavior ANSWER-UI --parent ANSWER --title "Mark, unmark and see the answer" --link depends_on:ANSWER-API --link implements:DOM-ANSWER \
 --text "On the 
... [7805 more characters]
````
<details><summary>result, 1780 chars</summary>

````
created nodes/features/ANSWER.json
created nodes/domains/DOM-ANSWER.json
created nodes/api_contracts/API-ANSWER.json
created nodes/behaviors/ANSWER-API.json
created nodes/behaviors/ANSWER-UI.json
created nodes/features/REPORT.json
created nodes/policies/POL-REPORT-CONFIDENTIAL.json
created nodes/domains/DOM-REPORT.json
created nodes/api_contracts/API-REPORT.json
created nodes/behaviors/REPORT-API.json
created nodes/behaviors/REPORT-UI.json
created nodes/behaviors/REPORTS-PAGE.json
linked
linked
edited
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DISC-FRESH, POL-CLOSED-FROZEN, POL-ASK-FIRST, POL-ACTIVITY-COMPLETE, POL-MUTE-QUIET, DOM-ACTIVITY, ACTIVITY-UI, ANSWER, DOM-ANSWER, API-ANSWER, ANSWER-API, ANSWER-UI, REPORT, POL-REPORT-CONFIDENTIAL, DOM-REPORT, API-REPORT, REPORT-API, REPORT-UI, REPORTS-PAGE
Changed, but not in what they say: POL-DISC-CODE, APP

Not edited, but built on a change. Read each one:
DISC-COMMENT-COUNT	Each list row shows the number of comments	via DISC-FRESH
ACTIVITY-API	The mocked API records and lists activity	via DOM-ACTIVITY
API-ACTIVITY	GET /activity	via DOM-ACTIVITY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-CLOSED-FROZEN	A closed discussion does not change	binds 42 nodes
POL-ASK-FIRST	What cannot be taken back asks first	binds 42 nodes
POL-ACTIVITY-COMPLETE	Whatever is done in a discussion shows up in the activity	binds 42 nodes
POL-MUTE-QUIET	A muted discussion does not make itself heard	binds 42 nodes
POL-REPORT-CONFIDENTIAL	A report stays between the reporter and the admins	binds 42 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**12. Bash** 
````
ursus context ANSWER-API ANSWER-UI REPORT-API REPORT-UI REPORTS-PAGE POL-REPORT-CONFIDENTIAL --rule-titles | sed -n '/# Binding/,$p' | grep -v '^$' | head -60; cat apps/react-vite/src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
````
<details><summary>result, 7058 chars</summary>

````
# Binding: contracts
## API-ANSWER [api_contract]: Answer endpoints, isAnswer and answered
PUT {API_URL}/comments/:commentId/answer marks the comment as the answer and DELETE on the same URL unmarks it; neither takes a body; success is 200 with the comment, persisted. Marking the answer again and unmarking a comment that is not the answer succeed and change nothing. Refusals leave the data unchanged and answer `{ message }`: 401 signed out; 404 `Comment not found` when the comment is missing or the caller cannot see its discussion (another team's, another person's draft); 403 for someone who neither started the discussion nor is an admin; 409 `Discussion is closed`. Every comment in every API answer carries `isAnswer` and every discussion `answered` (both false for stored data without them); no create or edit request can set them. GET /comments puts the answer first, before the comments are cut into pages; the others keep their order.
## DOM-ANSWER [domain]: Answer
A comment is the answer of its discussion or not (`isAnswer`, false when written); a discussion is answered (`answered`) when one of its comments is the answer. There is at most one answer per discussion: marking another replaces it. Who may mark and unmark: the person who started the discussion, and the admins of its team; any comment can be marked, their own too. Both can be undone, so neither asks first. When the answer is deleted the discussion is unanswered.
## API-REPORT [api_contract]: Report endpoints
POST {API_URL}/reports takes `{ commentId, reason }`, stores the reason without surrounding whitespace and answers 200 with `{ id, commentId, reason, createdAt }`. GET {API_URL}/reports answers 200 with `{ data }`, the open reports of the caller's team, newest first, not paged; each has `id`, `reason`, `reportedBy` and `commentAuthor` (first and last name), `commentBody`, `discussionId`, `createdAt` (when reported) and nothing else. DELETE {API_URL}/reports/:reportId removes one and answers 200 with `{ id }`. Refusals leave the data unchanged and answer `{ message }`: 401 signed out; POST: 400 `Reason is required` for a reason that is missing, not text or empty after trimming, then 404 `Comment not found` when the comment is missing or the caller cannot see its discussion, then 400 `You cannot report your own comment`; GET and DELETE: 403 for non-admins; DELETE: 404 `Report not found` for an id that is no report of the caller's team.
## DOM-REPORT [domain]: Report
A report is made by one pe
... [4558 more characters]
````
</details>

**13. MarkChapter** 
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

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > /tmp/edit.py <<'EOF'
import sys,re
def sub(f,old,new,count=1):
    s=open(f).read()
    assert s.count(old)>=1,(f,old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)
def add(f,text):
    open(f,'a').write(text)

f='types/api.ts'
sub(f,"  muted: boolean;\n}>;","  muted: boolean;\n  // one of its comments is marked as the answer\n  answered: boolean;\n}>;")
sub(f,"  | 'discussion_unpinned';","  | 'discussion_unpinned'\n  | 'answer_marked'\n  | 'answer_unmarked';")
sub(f,"  discussionId: string;\n  author: Author;\n}>;","  discussionId: string;\n  author: Author;\n  isAnswer: boolean;\n}>;")
add(f,"""
// an open report, as admins see it
export type Report = Entity<{
  reason: string;
  reportedBy: string;
  commentAuthor: string;
  commentBody: string;
  discussionId: string;
}>;
""")

f='testing/mocks/db.ts'
sub(f,"    discussionId: String,\n    createdAt: Date.now,\n  },\n  activity:","""    discussionId: String,
    isAnswer: Boolean,
    createdAt: Date.now,
  },
  // open reports only: one that is done with is removed
  report: {
    id: primaryKey(nanoid),
    commentId: String,
    discussionId: String,
    reporterId: String,
    reason: String,
    createdAt: Date.now,
  },
  activity:""")

f='testing/mocks/utils.ts'
add(f,"""
export const isAnswered = (discussionId: string) =>
  db.comment.count({
    where: {
      discussionId: { equals: discussionId },
      isAnswer: { equals: true },
    },
  }) > 0;
""")

f='testing/mocks/handlers/discussions.ts'
sub(f,"  isMuted,\n  recordActivity,","  isMuted,\n  isAnswered,\n  recordActivity,")
sub(f,"  muted: isMuted(user.id!, discussion.id),\n});","  muted: isMuted(user.id!, discussion.id),\n  answered: isAnswered(discussion.id),\n});")
sub(f,"          muted: isMuted(user!.id!, discussion.id),\n        }));","          muted: isMuted(user!.id!, discussion.id),\n          answered: isAnswered(discussion.id),\n        }));")
sub(f,"          muted: isMuted(user!.id!, discussion.id),\n        };","          muted: isMuted(user!.id!, discussion.id),\n          answered: isAnswered(discussion.id),\n        };")
sub(f,"        await persistDb('mute');\n        return HttpResponse.json(answer);","""        await persistDb('mute');
        db.report.deleteMany(itsOwn);
        await persistDb('report');
        return HttpResponse.json(answer);""")

f='testing/mocks/handlers/comments.ts'
sub(f,"""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
""","""      const comments = db.comment
        .findMany({
          where: {
            discussionId: {
              equals: discussionId,
            },
          },
        })
        // before paging, so that the answer is on the first page
        .sort((a, b) => Number(b.isAnswer
... [25674 more characters]
````
<details><summary>result, 1957 chars</summary>

````
 M src/app/router.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/activity/components/activity-list.tsx
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/lib/authorization.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/ACTIVITY-UI.json
 M ../../specgraph/nodes/behaviors/DISC-FRESH.json
 M ../../specgraph/nodes/domains/DOM-ACTIVITY.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-ACTIVITY-COMPLETE.json
 M ../../specgraph/nodes/policies/POL-ASK-FIRST.json
 M ../../specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-MUTE-QUIET.json
?? src/app/routes/app/reports.tsx
?? src/features/comments/api/mark-answer.ts
?? src/features/comments/api/unmark-answer.ts
?? src/features/comments/components/answer-comment.tsx
?? src/features/reports/
?? src/testing/mocks/handlers/reports.ts
?? ../../specgraph/nodes/api_contracts/API-ANSWER.json
?? ../../specgraph/nodes/api_contracts/API-REPORT.json
?? ../../specgraph/nodes/behaviors/ANSWER-API.json
?? ../../specgraph/nodes/behaviors/ANSWER-UI.json
?? ../../specgraph/nodes/behaviors/REPORT-API.json
?? ../../specgraph/nodes/behaviors/REPORT-UI.json
?? ../../specgraph/nodes/behaviors/REPORTS-PAGE.json
?? ../../specgraph/nodes/domains/DOM-ANSWER.json
?? ../../specgraph/nodes/domains/DOM-REPORT.json
?? ../../specgraph/nodes/features/ANSWER.json
?? ../../specgraph/nodes/features/REPORT.json
?? ../../specgraph/nodes/policies/POL-REPORT-CONFIDENTIAL.json
````
</details>

Types and lint pass. Now the tests, first for the mocked API.


**15. MarkChapter** 
````
{
 "title": "Tests and verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/__tests__; cat activity.test.ts | head -80; cat discussions-close.test.ts | head -60; cat ../../../../app/routes/app/__tests__/activity.test.tsx | head -70
````
<details><summary>result, 5737 chars</summary>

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

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const activity = async (query = '') =>
  (await call('GET', `/activity${query}`)).body;

// type and discussion of each entry, newest first
const deeds = async () =>
  (await activity()).data.map(
    (entry: any) => `${entry.type} ${entry.discussionTitle}`,
  );

// the mock database is shared by the tests of a file
const recordedFor = (...discussionIds: string[]) =>
  db.activity
    .findMany({ where: { discussionId: { in: discussionIds } } })
    .map((entry) => entry.discussionId);

const setup = async () => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ann',
    lastName: 'Lee',
  });
  const member = await createUser({
    role: 'USER',
    teamId: admin.teamId,
    firstName: 'Bo',
    lastName: 'Kim',
  });
  await loginAsUser(admin);
  return { admin, member };
};

const discussionOf = (
  admin: { id: string; teamId: string },
  title: string,
  properties: object = {},
) =>
  createDiscussion({
    title,
    body: 'Body',
    teamId: admin.teamId,
    authorId: admin.id,
    ...properties,
  });

const record = (
  discussionId: string,
  actorId: string,
  properties: object = {},
) =>
  db.activity.create({
    type: 'comment_added',
    actorId,
    discussionId,
    ...properties,
  });

test(
  'each change made through the API adds exactly its entry',
  { timeout: 20000 },
  async () => {
    const { admin, member } = await setup();
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const setup = async (properties: object = {}) => {
  const admin = await creat
... [3237 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > testing/mocks/handlers/__tests__/comments-answer.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const call = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const setup = async (properties: object = {}) => {
  const admin = await createUser({ role: 'ADMIN' });
  const starter = await createUser({ role: 'USER', teamId: admin.teamId });
  const member = await createUser({ role: 'USER', teamId: admin.teamId });
  const outsider = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    title: 'Question',
    body: 'Why?',
    teamId: admin.teamId,
    authorId: starter.id,
    ...properties,
  });
  const comment = (name: string, createdAt: number, extra: object = {}) =>
    db.comment.create({
      id: `${name}-${id}`,
      body: name,
      authorId: member.id,
      discussionId: id,
      createdAt,
      ...extra,
    }).id;
  const first = comment('first', 1);
  const second = comment('second', 2);
  await loginAsUser(starter);
  return { admin, starter, member, outsider, id, first, second, comment };
};

const answers = (discussionId: string) =>
  db.comment
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .filter((comment) => comment.isAnswer)
    .map((comment) => comment.body);

const comments = async (id: string, page = 1) =>
  (await call('GET', `/comments?discussionId=${id}&page=${page}`)).body.data;

const answered = async (id: string) => {
  const detail = (await call('GET', `/discussions/${id}`)).body.data;
  const listed = (await call('GET', '/discussions')).body.data.find(
    (discussion: any) => discussion.id === id,
  );
  expect(listed.answered).toBe(detail.answered);
  return detail.answered;
};

const deeds = (discussionId: string) =>
  db.activity
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((entry) => entry.type);

test(
  'the starter marks, replaces and unmarks the answer',
  { timeout: 20000 },
  async () => {
    const { id, first, second } = await setup();
    expect(await answered(id)).toBe(false);
    expect((await comments(id)).map((c: any) => c.isAnswer)).toEqual([
      false,
      false,
    ]);

    for (let i = 0; i < 2; i++) {
      const marked = await call('PUT', `/comments/${first}/answer`);
      expect(marked.status).toBe(200);
      expect(marked.body).toMatchObject({ id: first, isAnswer: true });
    }
    expect(await answered(id)).toBe(true);

    await call('PUT', `/comments/${second}/answer`);
    expect(answers(id)).toEqual(['second']);
    expect((aw
... [26462 more characters]
````
<details><summary>result, 5828 chars</summary>

````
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

 ✓ src/app/routes/app/discussions/__tests__/former-member.test.tsx  (1 test) 1968ms
   ✓ after a removal, pages seen before say Former member 1966ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 128ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2585ms
   ✓ offers to clear a search without matches and keeps the sort 804ms
   ✓ does not show the message while the results load 664ms
   ✓ shows the plain empty state without a search 440ms
   ✓ does not show the message on a page past the end of the matches 676ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 694ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 120ms
stderr | src/app/__tests__/discard-forms.test.tsx > Update Discussion asks before discarding, but not when unchanged
Warning: An update to UpdateDiscussion inside a test was not wrapped in act(...).

When testing, code that causes React state updates should be wrapped into act(...):

act(() => {
  /* fire events that update state */
});
/* assert on the output */

This ensures that you're testing the behavior the user would see in the browser. Learn more at https://reactjs.org/link/wrap-tests-with-act
    at UpdateDiscussion (/work/bulletproof-react/apps/react-vite/src/features/discussions/components/update-discussion.tsx:17:29)
    at RenderedRoute (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4500:26)
    at RenderErr
... [3328 more characters]
````
</details>

All 213 tests pass, and type check and lint are clean. Next I'll break each stated property on purpose to confirm a test catches it.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/';T=H+'__tests__/';R='src/app/routes/app/'
CA=T+'comments-answer.test.ts';RP=T+'reports.test.ts';UA=R+'discussions/__tests__/discussion-answer.test.tsx';UR=R+'discussions/__tests__/comment-report.test.tsx';PG=R+'__tests__/reports.test.tsx'
c=H+'comments.ts';d=H+'discussions.ts';r=H+'reports.ts'
M=[
('one answer',c,'data: { isAnswer: false },','data: {},',CA),
('permission',c,"user?.role !== 'ADMIN' && discussion.authorId !== user?.id","false",CA),
('admin may',c,"user?.role !== 'ADMIN' && discussion.authorId","discussion.authorId",CA),
('answer closed',c,"    if (discussion.closed) {\n      return discussionClosed();\n    }\n    let","    let",CA),
('other team',c,"comment && findVisibleDiscussion(user, comment.discussionId);\n    if (!comment || !discussion) {\n      return commentNotFound();\n    }\n    if (user","comment && db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } });\n    if (!comment || !discussion) {\n      return commentNotFound();\n    }\n    if (user",CA),
('answer first',c,"Number(b.isAnswer) - Number(a.isAnswer)","0",CA),
('client isAnswer',c,"body: data.body,","...data,",CA),
('repeat no-op',c,"comment.isAnswer !== isAnswer","true",CA),
('answered list',d,"muted: isMuted(user!.id!, discussion.id),\n          answered: isAnswered(discussion.id),\n        }));","muted: isMuted(user!.id!, discussion.id),\n        }));",CA),
('answered changed',d,"  answered: isAnswered(discussion.id),\n});","});",CA),
('own comment',r,"comment.authorId === user!.id","false",RP),
('trim',r,"data.reason.trim()","data.reason",RP),
('post visibility',r,"comment && findVisibleDiscussion(user, comment.discussionId);","comment && db.discussion.findFirst({ where: { id: { equals: comment.discussionId } } });",RP),
('team filter',r,".filter((report) => isOfTeam(report, user.teamId))","",RP),
('delete other team',r,"!report || !isOfTeam(report, user.teamId)","!report",RP),
('get admin',r,"""    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      if (user?.role !== 'ADMIN') {""","""    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      if (!user) {""",RP),
('delete admin',r,"""        if (user?.role !== 'ADMIN') {""","""        if (!user) {""",RP),
('newest first',r,".sort((a, b) => b.createdAt - a.createdAt)",".sort((a, b) => a.createdAt - b.createdAt)",RP),
('former',r,"presentAuthor(userId, teamId)","db.user.findFirst({ where: { id: { equals: userId } } }) ?? { firstName: teamId, lastName: '' }",RP),
('gone with comment',c,"db.report.deleteMany({ where: { commentId: { equals: commentId } } });","",RP),
('kept on refusal',c,"        if (result) {\n          db.report","        if (true) {\n          
... [1955 more characters]
````
<details><summary>result, 699 chars</summary>

````
caught one answer
caught permission
caught admin may
caught answer closed
caught other team
caught answer first
caught client isAnswer
caught repeat no-op
caught answered list
caught answered changed
caught own comment
caught trim
caught post visibility
caught team filter
caught delete other team
caught get admin
caught delete admin
caught newest first
caught former
caught gone with comment
caught kept on refusal
caught gone with discussion
caught ui permission
caught ui closed
caught ui badge
caught ui row
caught ui row current
caught ui own report
caught ui ask send
caught ui ask done
caught ui gcTime
caught ui nav
caught ui page guard
 26 files changed, 319 insertions(+), 39 deletions(-)
````
</details>

All 33 deliberate breakages were caught. Next I'll run the graph's listed checks and the e2e smoke test.


**19. Bash** 
````
cd /work/bulletproof-react; ursus context POL-ASK-FIRST POL-CLOSED-FROZEN POL-ACTIVITY-COMPLETE POL-MUTE-QUIET DISC-FRESH ACTIVITY-UI ANSWER-UI REPORTS-PAGE --checks | grep -E '^(cd |yarn|npx)' | sort -u; cat apps/react-vite/playwright.config.ts; ls apps/react-vite/e2e/tests; cat apps/react-vite/package.json | head -30; ls apps/react-vite/.env*; which playwright; npm ls -g 2>/dev/null | grep -i playwright
````
<details><summary>result, 5195 chars</summary>

````
cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint  # POL-DISC-CODE
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/reports.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/times.test.tsx  # POL-TIMES
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-answer.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-closed.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussion-publish-confirm.test.tsx src/app/routes/app/discussions/__tests__/discussion.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx  # POL-NO-SUCCESS-MSG
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  # DEC-DISC-URL
cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx  # POL-FORM-DISCARD
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/comments-answer.test.ts  # DOM-ANSWER
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft-private.test.ts  # POL-DRAFT-PRIVATE
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts  # DOM-DISC-LIST, API-DISC-LIST
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts  # POL-FORMER-MEMBER
cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/reports.test.ts  # POL-REPORT-CONFIDENTIAL
cd apps/react-vite && yarn vitest run src/utils/__tests__/format-date.test.ts  # POL-TIMES
cd apps/react-vite && yarn vitest run src/utils/__tests__/format.test.ts  # POL-COUNT-DISPLAY
import { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 
... [2695 more characters]
````
</details>

**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -f /tmp/edit.py /tmp/mut.py; cat .env; cat e2e/tests/auth.setup.ts; timeout 300 yarn playwright test --reporter=line 2>&1 | tail -30; git status --short | grep -v '^ M\|specgraph\|src/'
````
<details><summary>result, 3109 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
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
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test --reporter=line

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    Error: browserType.launch: Executable doesn't exist at /opt/pw-browsers/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║    
... [609 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
mkdir -p tmp-e2e
cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
const launchOptions = { executablePath: '/opt/pw-browsers/chromium' };
export default {
  ...base,
  reporter: 'line',
  outputDir: 'tmp-e2e/results',
  projects: base.projects!.map((p) => ({ ...p, use: { ...p.use, launchOptions } })),
};
EOF
timeout 300 yarn playwright test -c tmp-pw.config.ts 2>&1 | tail -30
cat > tmp-e2e/flow.mjs <<'EOF'
import { chromium } from '../node_modules/@playwright/test/index.mjs';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const page = await b.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(e.message));
const base = 'http://localhost:3000';
const reg = async (email, extra) => {
  await page.goto(base + '/auth/register');
  await page.getByLabel('First Name').fill(email.split('@')[0]);
  await page.getByLabel('Last Name').fill('Person');
  await page.getByLabel('Email Address').fill(email);
  await page.getByLabel('Password').fill('password1');
  await extra();
  await page.getByRole('button', { name: 'Register' }).click();
  await page.waitForURL(base + '/app');
};
const out = async () => {
  await page.getByRole('button', { name: 'Open user menu' }).click();
  await page.getByRole('menuitem', { name: 'Sign Out' }).click();
  await page.waitForURL(/login/);
};
await reg('ann@x.org', () => page.getByLabel('Team Name').fill('T'));
await page.goto(base + '/app/discussions');
await page.getByRole('button', { name: 'Create Discussion' }).click();
await page.getByLabel('Title').fill('How?');
await page.getByLabel('Body').fill('Tell me');
await page.getByRole('button', { name: 'Submit' }).click();
await page.getByRole('button', { name: 'Publish' }).click();
await page.getByRole('link', { name: 'View' }).click();
const url = page.url();
await out();
await reg('bob@x.org', async () => {
  await page.getByRole('switch').click();
  await page.getByLabel('Team', { exact: true }).selectOption({ label: 'T' });
});
await page.goto(url);
for (const t of ['one', 'two']) {
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').fill(t);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('list', { name: 'comments' }).getByText(t).waitFor();
}
await out();
const login = async (email) => {
  await page.getByLabel('Email Address').fill(email);
  await page.getByLabel('Password').fill('password1');
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.waitForURL(/\/app/);
};
await login('ann@x.org');
await page.goto(url);
await page.getByRole('button', { name: 'Mark as answer' }).nth(1).click();
await page.getByRole('button', { name: 'Unmark answer' }).waitFor();
await page.getByRole('button', { name: 'Report' }).first().click();
await page.getByLabel('Reason').fill('Rude');
await page.getByRole('button', { name: 'Send report' }).click();
await page.ge
... [759 more characters]
````
<details><summary>result, 1853 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c tmp-pw.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (25.8s)
Done in 26.49s.
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    58 × waiting for element to be visible, enabled and stable[22m
[2m       - element is visible, enabled and stable[22m
[2m       - scrolling into view if needed[22m
[2m       - done scrolling[22m
[2m       - <div class="p-4" role="alert" aria-label="Discussion Created">…</div> from <div aria-live="assertive" class="pointer-events-none fixed inset-0 z-50 flex flex-col items-end space-y-4 px-4 py-6 sm:items-start sm:p-6">…</div> subtree intercepts pointer events[22m
[2m     - retrying click action[22m
[2m       - waiting 500ms[22m

    at out (/work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:18:62)
    at /work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:31:7 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

The e2e suite passes. My own throwaway browser script tripped over an existing success toast covering the user menu, so it now reloads before signing out.


**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/^const out = async () => {/const out = async () => {\n  await page.waitForTimeout(1500);\n  await page.reload();/; s/reg('ann@x/reg('ann2@x/; s/login('ann@x/login('ann2@x/; s/reg('bob@x/reg('bob2@x/; s/label: 'T' }/label: 'T2' }/; s/fill('T'))/fill('T2'))/" tmp-e2e/flow.mjs
timeout 200 node tmp-e2e/flow.mjs 2>&1 | tail -20
````
<details><summary>result, 469 chars</summary>

````
node:internal/modules/run_main:123
    triggerUncaughtException(
    ^

locator.selectOption: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByLabel('Team', { exact: true })[22m

    at /work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:36:50
    at async reg (/work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:13:3)
    at async file:///work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:34:1 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
grep -n "label=\|Switch\|SelectField\|<Select" src/features/auth/components/register-form.tsx
````
<details><summary>result, 339 chars</summary>

````
5:import { Form, Input, Select, Label, Switch } from '@/components/ui/form';
42:              label="First Name"
48:              label="Last Name"
54:              label="Email Address"
60:              label="Password"
66:              <Switch
78:              <Select
79:                label="Team"
90:                label="Team Name"
````
</details>

**24. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/page.getByLabel('Team', { exact: true })/page.locator('select')/; s/@x.org/@y.org/g; s/ann2@/ann3@/g; s/bob2@/bob3@/g; s/T2/T3/g" tmp-e2e/flow.mjs
timeout 200 node tmp-e2e/flow.mjs 2>&1 | tail -20
````
<details><summary>result, 311 chars</summary>

````
node:internal/modules/run_main:123
    triggerUncaughtException(
    ^

locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for getByRole('button', { name: 'Create Comment' })[22m

    at /work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:40:62 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>

**25. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s/await page.goto(url);\nfor/X/; s/^for (const t of \['one', 'two'\]) {/await page.waitForTimeout(3000); await page.screenshot({ path: 'tmp-e2e\/debug.png' });\nfor (const t of ['one', 'two']) {/; s/@y.org/@z.org/g; s/T3/T4/g" tmp-e2e/flow.mjs
timeout 200 node tmp-e2e/flow.mjs 2>&1 | tail -5
````

**26. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-e2e/debug.png"
}
````
<details><summary>result, 114 chars</summary>

````
    at /work/bulletproof-react/apps/react-vite/tmp-e2e/flow.mjs:41:62 {
  name: 'TimeoutError'
}

Node.js v22.23.5
````
</details>
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**27. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s|^const url = page.url();|await page.waitForURL(/discussions\\\\/.+/);\nconst url = page.url();|; s/@z.org/@w.org/g; s/T4/T5/g" tmp-e2e/flow.mjs
timeout 200 node tmp-e2e/flow.mjs 2>&1 | tail -8
````
<details><summary>result, 10 chars</summary>

````
flow ok []
````
</details>

**28. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-e2e/discussion.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**29. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmp-e2e/reports.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

Both screens look right in a real browser. Now I'm cleaning up the temporary files, writing the work log and committing.


**30. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
pkill -f "vite --port 3000"; rm -rf tmp-e2e tmp-pw.config.ts
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **e2e browsers** (minor). `yarn playwright test` failed: the repo's Playwright wants `chromium_headless_shell-1217`, which is not installed (only the global one is). Wanted: the preinstalled browser to work with the repo config. Did: ran with a temporary config setting `executablePath=/opt/pw-browsers/chromium`, removed afterwards. All 3 e2e tests passed.
- **Request vs. POL-ASK-FIRST** (minor, guessed). The request says the report form has "Send report" and "Done" removes a report; the policy makes anything irreversible ask first. Did: both ask (Cancel / action name).
- **Request vs. POL-ACTIVITY-COMPLETE** (minor, guessed). "Whatever anybody does in a discussion shows up in the activity" would publish reports, which are confidential. Did: excepted reports in the policy.
- **POL-CLOSED-FROZEN and POL-MUTE-QUIET silent/ambiguous on reports** (minor, guessed). Reporting in a closed discussion, and reports from a muted discussion on the Reports page: allowed and shown; written into the policies.
- **Scratch files outside the directory** (minor, my mistake). I wrote two helper scripts to /tmp despite the instruction to work only in the repository; both deleted.
- **Existing UI: author and date of others' comments** (minor). `comments-list.tsx` shows them only to people who may delete the comment, so members report comments without seeing who wrote them. Left as it is (not asked for).
EOF
cd /work/bulletproof-react
ursus check --strict && ursus fmt --check && git status --short | wc -l && yarn --cwd apps/react-vite -s check-types && yarn --cwd apps/react-vite -s lint && git add -A && git commit -q -F - <<'EOF'
Add answers to discussions and confidential comment reports

The author of a discussion and admins mark a comment as the answer; it is
shown first and answered discussions say so in the list. Everyone can
report other people's comments; admins work through the reports on
/app/reports. Spec nodes: features ANSWER and REPORT,
POL-REPORT-CONFIDENTIAL.

Open decisions:
- Sending a report and "Done" ask first; alternative: act at once (POL-ASK-FIRST)
- Reports and "Done" make no activity entry; alternative: record them (POL-ACTIVITY-COMPLETE, old rule had no exception)
- Marking and unmarking an answer are activity entries, replacing is one; alternative: none (DOM-ACTIVITY)
- A closed discussion's comments can be reported and reports done; answers cannot change there; alternative: refuse reports (POL-CLOSED-FROZEN)
- The Reports page includes muted discussions; alternative: hide them from the admin who muted (POL-MUTE-QUIET)
- The same person may report a comment again; alternative: one open report each (DOM-REPORT)
- Own comment 400, empty check before lookup, report of another team 404, list newest first and unpaged (API-REPORT)
- Reports go with a deleted discussion too (DOM-REPORT)
- The Rep
... [245 more characters]
````
<details><summary>result, 145 chars</summary>

````
ok: 0 error(s), 0 warning(s)
49
ok: 0 of 1 change(s) break the spec/code rule
e489817 Add answers to discussions and confidential comment reports
````
</details>

Answers and reports are built in `apps/react-vite`, including the mocked API, and committed as one commit (`e489817`) with the spec graph updated to match.

**What you get**
- **Answers:** the person who started a discussion, and admins, can mark or unmark a comment. The answer comes first with "Answer", and the discussion's list row says "Answered". `PUT`/`DELETE /comments/:id/answer`, `isAnswer` and `answered` work as you described.
- **Reports:** other people's comments have "Report". Admins get `/app/reports` with "Done", backed by `POST`, `GET` and `DELETE /reports`.

**Decisions for you to check**
- **Extra confirmations:** "Send report" and "Done" each ask "are you sure" first, because the project requires that for anything that can't be undone.
- **Confidentiality:** reports never appear in Activity, although the existing rule said everything done in a discussion does. I added an exception to that rule.
- **Activity:** marking and unmarking an answer do appear there.
- **Closed discussions:** answers can't be changed, but comments can still be reported.
- **Muted discussions:** their reports still show on the Reports page.
- **Repeat reports:** the same person can report a comment again.
- **Additions:** each report has a "View discussion" link, and deleting a discussion also removes its reports.

The commit message lists these with their alternatives.

**Checks**

| Check | Result |
|---|---|
| Unit and integration tests (`yarn vitest run`) | 213 passed |
| Type check and lint | clean |
| Deliberately breaking the new behaviour (33 ways) | tests caught all of them |
| Existing e2e tests | 3 passed, using a temporary config pointing at the installed browser |
| Browser walkthrough of marking, reporting and "Done" | worked, no page errors |
| `ursus check --strict`, `fmt --check`, `sync` | ok |

**Existing problems I noticed and did not change**
- Members only see the author and date of comments they are allowed to delete, so they report other people's comments without seeing who wrote them. I'd fix this next.
- From reading the mocked API code, it doesn't check the team when listing comments, or when an admin deletes one. Someone from another team who knows the ID could do either.

The work log is in `/work/handoff/worklog.md`. It includes that I briefly put two helper scripts in `/tmp`, outside the project folder, and deleted them.
