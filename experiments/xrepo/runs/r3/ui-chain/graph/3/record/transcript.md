# 3 / record


**1. Bash** 
````
cd /work/bulletproof-react; git status --short; git log --oneline | head -30; ls . specgraph | head -80; ursus --help 2>&1 | head -30; cat specgraph/*.json | wc -wc
````
<details><summary>result, 2489 chars</summary>

````
91417bd feat(react-vite): news and team numbers on the home page
d57087b feat(react-vite): answers and reports for comments
8ae0002 feat(react-vite): activity page, muting discussions, friendlier times
bec6980 feat(react-vite): closed discussions, confirmations, comment counts, former members
17db282 feat(react-vite): discussion drafts and a guard against losing typed text
e048bf0 Initial commit
.:
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph

specgraph:
graph.json
nodes
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Nodes that contain every TERM (case-insensitive substring) in id, title, text, constraints, verification or metadata. Prints `ID<TAB>title`. Quote a phrase
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to one or more nodes: nodes they constrain (direct, inherited, layer), decisions they propagate, what implements them, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
    551    8184
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json | head -c 1500; echo; for f in specgraph/nodes/*.json; do echo "=== $f"; python3 -I -c '
import json,sys
d=json.load(open(sys.argv[1]))
def p(k,v):
  if k in("$schema","derived_from","sha256"):return
  print(k+":",v if isinstance(v,str) else json.dumps(v,ensure_ascii=False))
for k,v in d.items():p(k,v)
' $f; done
````
<details><summary>result (error), 1763 chars</summary>

````
Exit code 1
{
  "specgraphVersion": "1.0.0",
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
      "id": "DISC-API-LIST",
      "path": "nodes/behaviors/DISC-API-LIST.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-PIN",
      "path": "nodes/behaviors/DISC-API-PIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-API-WRITE",
      "path": "nodes/behaviors/DISC-API-WRITE.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SEARCH",
      "path": "nodes/behaviors/DISC-SEARCH.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-EMPTY",
      "path": "nodes/behaviors/DISC-EMPTY.json",
 
=== specgraph/nodes/*.json
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    d=json.load(open(sys.argv[1]))
                ~~~~^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'specgraph/nodes/*.json'
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph; cat > /tmp/dump.py <<'E'
import json,glob
for f in sorted(glob.glob('nodes/**/*.json',recursive=True)):
  d=json.load(open(f))
  print("=== "+d['id'])
  for k,v in d.items():
    if k in("$schema","derived_from","sha256","id","specgraphVersion"):continue
    print(k+": "+(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,separators=(',',':'))))
E
python3 -I /tmp/dump.py > /tmp/dump.txt; wc -c /tmp/dump.txt; head -c 16000 /tmp/dump.txt
````
<details><summary>result, 16019 chars</summary>

````
66136 /tmp/dump.txt
=== API-ACT
type: api_contract
title: GET /activity
statement: GET {API_URL}/activity takes an optional page (positive integer, anything else means 1). 200 body: `{ data: { id, type, actorName, discussionId, discussionTitle, createdAt }[], meta: { page, total, totalPages } }`. It holds the entries (DOM-ACT) of the discussions of the caller's team that the caller has not muted, newest first (of two with the same createdAt the later made leads), 20 per page; total and totalPages count only these, and a page past the end has empty data. actorName is first and last name as they are now (`Former member`, DOM-FORMER) and discussionTitle is the current title. 401 when signed out.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts","asserts":["the fields, order, 20 per page and meta","own team only, 401 signed out, former member"]}]
links: {"implements":["DOM-ACT"]}
=== API-ANSWER
type: api_contract
title: Mark and unmark endpoints, isAnswer and answered
statement: PUT {API_URL}/comments/:commentId/answer marks and DELETE on the same URL unmarks; no body; 200 with the comment; marking the answer and unmarking another comment change nothing. In this order: 401 signed out, 404 `Comment not found` for a comment that does not exist or whose discussion the caller cannot see, 403 `Forbidden` for anybody but the discussion's starter and admins, 409 `Discussion is closed`. Every comment in every answer has `isAnswer`, every discussion has `answered`; no request body sets either (POST /comments takes only `body` and `discussionId`). GET /comments lists the answer first and the other comments oldest first, ordered before the list is cut into pages of 10.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts","asserts":["the statuses and messages","isAnswer in comments and answered in discussions, both ignored in requests","the answer is first on page 1"]}]
links: {"implements":["DOM-ANSWER"]}
=== API-CLOSE
type: api_contract
title: Close and reopen endpoints, and what a closed discussion refuses
statement: PUT {API_URL}/discussions/:discussionId/close closes and DELETE on the same URL reopens; no body; 200 with the discussion, persisted like other writes; closing a closed and reopening an open one change nothing. 401 signed out, 403 for a non-admin, 404 `Discussion not found` for an id the caller cannot see, 400 `You cannot 
... [13519 more characters]
````
</details>

**4. Bash** 
````
head -c 29000 /tmp/dump.txt | tail -c 13000
````
<details><summary>result, 12999 chars</summary>

````
Comment`, `Delete Comment`, `Mark as answer` or `Unmark answer`, for anybody. `Report` stays.","A closed discussion shows the text `Closed` in its list row and on its page (the page mark is decided for the owner, so that the missing buttons are explained).","When a change is refused because somebody else closed it, the app reloads the discussion. A form already open stays open with what was typed, and cannot be opened again once closed.","`Mute` and `Unmute` stay on a closed discussion: they change nothing in it."]
verification: [{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx","asserts":["close hides the three change buttons and shows Closed, reopen brings them back","a member gets none of them on a closed one","a draft has no Close button","a refused comment keeps the typed text and the button is gone after closing the form","only the closed row shows Closed"]}]
links: {"depends_on":["CLOSE-API"]}
=== DISC-API-LIST
type: behavior
title: List API searches, sorts and pages the team's discussions
expectation: When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the matching discussions the user may see in the order of DOM-DISC-LIST, with meta describing all matches.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts","asserts":["call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1","a term like `.*` matches only literally","a term found only in a body does not match","surrounding spaces in q are ignored","newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders","a pinned discussion that is last in the sort comes first on page 1 and is absent when it does not match","total and totalPages count matches","another team's discussions never appear","equal titles are ordered newest first","two pinned discussions follow the chosen sort among themselves","a page past the end returns empty data with the true meta"]}]
links: {"implements":["API-DISC-LIST","DOM-DISC-LIST"]}
=== DISC-API-PIN
type: behavior
title: Pin API enforces the admin rule and the limit of 3
expectation: When a client calls PUT or DELETE /discussions/:id/pin, the mocked API changes the pinned state or refuses exactly as API-DISC-PIN says.
verific
... [10499 more characters]
````
</details>

**5. Bash** 
````
head -c 49000 /tmp/dump.txt | tail -c 20000
````
<details><summary>result, 19993 chars</summary>

````
address changes otherwise (Back, a link, opening a shared link, the Discussions nav link) the box shows that q.","A pause still pending when the user leaves the page is dropped: it must not navigate back.","A search still pending when the sort changes must not undo the sort, and vice versa: the address ends up with both.","In the app the route clientLoader fetches before the address changes (up to 1 s with the mock), and until then `useSearchParams` still returns the old values. Typing and sorting must survive that window: build each new address from the latest requested one, not only from the committed one."]
links: {"depends_on":["DISC-API-LIST"]}
=== DISC-SORT
type: behavior
title: Sort select orders the list
expectation: When the user picks an option in the `Sort by` select, the address gets that sort and page 1, and the list shows the API's order for it.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx","asserts":["from ?page=2&q=<term>: choose Oldest first and assert row order, the address has q and sort=oldest without page","choose Title A–Z","choose Newest first and assert sort is gone","assert label[for] points at the select and the label does not contain it"]}]
constraints: ["A native <select> whose accessible name is exactly `Sort by`, with options in this order: `Newest first` (value newest, default), `Oldest first` (oldest), `Title A–Z` (title; the dash is U+2013 en dash). It shows the sort of the address.","Associate the label with `<label htmlFor>` beside the select; do not wrap the select in the label and do not use the form `Select` component in src/components/ui/form (it wraps, and needs react-hook-form). A wrapping label would include the option text `Title A–Z`, so the e2e getByLabel('Title') would match twice.","Changing sort keeps q; choosing `Newest first` removes `sort`."]
links: {"depends_on":["DISC-API-LIST"]}
=== DRAFT-API
type: behavior
title: The mocked API keeps drafts private to their author
expectation: When a client reads or writes discussions, lists or comments, the mocked API treats drafts as DOM-DRAFT and API-DRAFT say.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts","asserts":["for another admin, a member and an admin of another team, every request naming a draft has the same status and body as for an unknown id and changes nothing","list, search, page 2, tot
... [17493 more characters]
````
</details>

**6. Bash** 
````
tail -c +49001 /tmp/dump.txt
````
<details><summary>result, 17135 chars</summary>

````
the admins of its team may mark a comment and unmark the marked one; nobody else. Marking another comment replaces the answer. It can be taken back, so it asks nothing. Deleting the answer comment leaves the discussion without an answer. While the discussion is closed the answer cannot be marked, replaced or unmarked (DOM-CLOSED). Decided for the owner: any comment can be the answer, the starter's own included.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts","asserts":["one answer at most, also across replacing","only the starter and admins of the team mark and unmark","a closed discussion keeps its answer"]}]
=== DOM-CLOSED
type: domain
title: Closed discussion
statement: A discussion is open or closed (`closed: boolean`, false when created). Only an ADMIN of its team closes it or reopens it. A closed discussion is the record of what was agreed: as long as it is closed nothing in it changes, for nobody, admins included (no new comments, none deleted, no edit of title or body, no change of the answer). Deleting the whole discussion, pinning and unpinning stay possible. A draft cannot be closed: it has no comments and nothing agreed yet (decided for the owner). Closing can be taken back by reopening.
verification: [{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-close.test.ts","asserts":["every change to the content of a closed discussion is refused and changes nothing","delete, pin and unpin still work","a draft cannot be closed"]}]
links: {"constrains":["API-CLOSE","CLOSE-API","CLOSE-UI","MUTE-API","HOME-API","HOME-NEWS","HOME-REPLY"]}
=== DOM-DISC-LIST
type: domain
title: Discussion list: matching, ordering and paging
statement: A team's discussion list is defined by a search term q, a sort and a page. It holds what the caller may see: published discussions of the team and the caller's own drafts (DOM-DRAFT); counts include nothing else. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and o
... [14635 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git diff --stat e048bf0 HEAD -- src | tail -90; ls src/testing/mocks/handlers
````
<details><summary>result, 5688 chars</summary>

````
 apps/react-vite/src/app/router.tsx                 |   9 +
 .../src/app/routes/app/__tests__/activity.test.tsx | 150 ++++++++++++
 .../src/app/routes/app/__tests__/home.test.tsx     | 260 ++++++++++++++++++++
 .../src/app/routes/app/__tests__/reports.test.tsx  | 168 +++++++++++++
 .../src/app/routes/app/__tests__/times.test.tsx    |  58 +++++
 apps/react-vite/src/app/routes/app/activity.tsx    |  12 +
 apps/react-vite/src/app/routes/app/dashboard.tsx   |  15 ++
 .../__tests__/discussion-answers.test.tsx          | 131 ++++++++++
 .../__tests__/discussions-closed.test.tsx          | 258 +++++++++++++++++++
 .../__tests__/discussions-draft.test.tsx           | 229 +++++++++++++++++
 .../__tests__/discussions-forms.test.tsx           |  74 ++++++
 .../__tests__/discussions-fresh.test.tsx           |   1 +
 .../__tests__/discussions-mute.test.tsx            |  39 +++
 .../app/discussions/__tests__/discussions.test.tsx |   5 +-
 .../__tests__/former-member-fresh.test.tsx         |  27 ++
 .../src/app/routes/app/discussions/discussion.tsx  |  34 ++-
 apps/react-vite/src/app/routes/app/reports.tsx     |  18 ++
 .../src/components/layouts/auth-layout.tsx         |   8 +
 .../src/components/layouts/dashboard-layout.tsx    |  16 +-
 .../confirmation-dialog/confirmation-dialog.tsx    |  17 +-
 .../ui/form/__tests__/form-drawer.test.tsx         | 206 ++++++++++++++++
 .../components/ui/form/discard-changes-guard.tsx   |  80 ++++++
 .../src/components/ui/form/form-dirty-context.ts   |   6 +
 .../src/components/ui/form/form-drawer.tsx         |  42 +++-
 apps/react-vite/src/components/ui/form/form.tsx    |   9 +
 .../src/components/ui/time/__tests__/time.test.tsx |  24 ++
 apps/react-vite/src/components/ui/time/index.ts    |   1 +
 apps/react-vite/src/components/ui/time/time.tsx    |  26 ++
 apps/react-vite/src/config/paths.ts                |   8 +
 .../src/features/activity/api/get-activity.ts      |  23 ++
 .../features/activity/components/activity-list.tsx |  93 +++++++
 .../src/features/comments/api/create-comment.ts    |   9 +
 .../src/features/comments/api/delete-comment.ts    |   6 +
 .../src/features/comments/api/mark-answer.ts       |  43 ++++
 .../features/comments/components/comments-list.tsx |  73 ++++--
 .../src/features/comments/components/comments.tsx  |  21 +-
 .../comments/components/create-comment.tsx         |   8 +-
 .../features/comments/components/mark-answer.tsx   |  27 ++
 .../features/comments/components/reply-form.tsx    |  73 ++++++
 .../fea
... [3188 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/discussions.ts handlers/comments.ts
````
<details><summary>result, 21636 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  findVisibleDiscussion,
  toDiscussionAnswer,
  recordActivity,
  parsePage,
  DISCUSSION_CLOSED,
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
    const where = {
      id: {
        equals: discussionId,
      },
      teamId: {
        equals: user.teamId,
      },
    };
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
      return HttpResponse.json(toDiscussionAnswer(discussion, user));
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
   
... [19136 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/testing/mocks; cat handlers/users.ts handlers/home.ts handlers/reports.ts handlers/activity.ts; cat handlers/auth.ts | head -80; cat utils.ts db.ts
````
<details><summary>result, 22065 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
  formerMember,
} from '../utils';

type ProfileBody = {
  email: string;
  firstName: string;
  lastName: string;
  bio: string;
};

export const usersHandlers = [
  http.get(`${env.API_URL}/users`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const result = db.user
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
        })
        .map(sanitizeUser);

      return HttpResponse.json({ data: result });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.patch(`${env.API_URL}/users/profile`, async ({ request, cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const data = (await request.json()) as ProfileBody;
      const result = db.user.update({
        where: {
          id: {
            equals: user?.id,
          },
        },
        data,
      });
      await persistDb('user');
      return HttpResponse.json(result);
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'Server Error' },
        { status: 500 },
      );
    }
  }),

  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }
      const userId = params.userId as string;
      requireAdmin(user);
      const result = db.user.delete({
        where: {
          id: {
            equals: userId,
          },
          teamId: {
            equals: user?.teamId,
          },
        },
      });
      await persistDb('user');
      // they are not in the team any more, so only as much is said about them
      return HttpResponse.json(result && formerMember());
    } catch (error: any) {
      return HttpResponse.json(
        { message: err
... [19565 more characters]
````
</details>

Graph and mock API read; now checking the client code and running the checks.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -rnE "<Form\b|<FormDrawer|<form\b|<Dialog\b|<ConfirmationDialog|<Drawer\b" --include=*.tsx . | grep -v __tests__; echo ---; grep -rnE "addNotification|type: 'success'" --include=*.ts* -A2 . | grep -E "title|type:" ; echo ---; grep -rnE "formatDate|formatCount|toLocale|new Date|dayjs|<Time\b|\.length\}|total\b" --include=*.ts* features components app utils lib | grep -v __tests__
````
<details><summary>result, 6252 chars</summary>

````
./components/layouts/dashboard-layout.tsx:144:          <Drawer>
./components/ui/form/form.tsx:205:      <form
./components/ui/form/form-drawer.tsx:60:    <Drawer
./components/ui/form/form.stories.tsx:14:    <Form
./components/ui/form/form.stories.tsx:74:    <FormDrawer
./components/ui/form/discard-changes-guard.tsx:49:    <Dialog
./components/ui/drawer/drawer.stories.tsx:29:    <Drawer
./components/ui/dialog/dialog.stories.tsx:22:    <Dialog
./components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx:57:    <Dialog
./features/auth/components/register-form.tsx:29:      <Form
./features/auth/components/login-form.tsx:21:      <Form
./features/comments/components/delete-comment.tsx:29:    <ConfirmationDialog
./features/comments/components/create-comment.tsx:35:    <FormDrawer
./features/comments/components/create-comment.tsx:57:      <Form
./features/comments/components/reply-form.tsx:33:    <Form
./features/discussions/components/update-discussion.tsx:36:      <FormDrawer
./features/discussions/components/update-discussion.tsx:57:        <Form
./features/discussions/components/delete-discussion.tsx:29:      <ConfirmationDialog
./features/discussions/components/publish-discussion.tsx:20:      <ConfirmationDialog
./features/discussions/components/create-discussion.tsx:31:      <Form
./features/discussions/components/create-discussion.tsx:61:      <ConfirmationDialog
./features/discussions/components/create-discussion.tsx:106:      <FormDrawer
./features/reports/components/report-comment.tsx:13:    <FormDrawer
./features/reports/components/report-comment.tsx:34:      <Form
./features/reports/components/reports-list.tsx:18:    <ConfirmationDialog
./features/users/components/delete-user.tsx:29:    <ConfirmationDialog
./features/users/components/update-profile.tsx:28:    <FormDrawer
./features/users/components/update-profile.tsx:48:      <Form
---
./lib/api-client.ts-28-      type: 'error',
./lib/api-client.ts-29-      title: 'Error',
./components/ui/notifications/notification.stories.tsx:33:      type: 'success',
./components/ui/notifications/notification.stories.tsx-34-      title: 'Hello Success',
./features/comments/components/delete-comment.tsx:21:          type: 'success',
./features/comments/components/delete-comment.tsx-22-          title: 'Comment Deleted',
./features/comments/components/create-comment.tsx:27:          type: 'success',
./features/comments/components/create-comment.tsx-28-          title: 'Comment Created',
./features/comments/comp
... [3752 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx components/ui/form/form-drawer.tsx components/ui/form/discard-changes-guard.tsx features/comments/components/comments-list.tsx features/comments/components/comments.tsx
````
<details><summary>result, 12043 chars</summary>

````
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  // without a trigger, the caller opens it with `isOpen` and `onOpenChange`
  triggerButton?: React.ReactElement;
  isOpen?: boolean;
  onOpenChange?: (isOpen: boolean) => void;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
  cancelButtonText?: string;
  icon?: 'danger' | 'info';
  isDone?: boolean;
};

export const ConfirmationDialog = ({
  triggerButton,
  confirmButton,
  title,
  body = '',
  cancelButtonText = 'Cancel',
  icon = 'danger',
  isDone = false,
  isOpen: controlledIsOpen,
  onOpenChange,
}: ConfirmationDialogProps) => {
  const disclosure = useDisclosure();
  const isOpen = controlledIsOpen ?? disclosure.isOpen;
  const { open, close: closeOwn } = disclosure;
  const close = React.useCallback(() => {
    closeOwn();
    onOpenChange?.(false);
  }, [closeOwn, onOpenChange]);
  const cancelButtonRef = React.useRef(null);

  useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Dialog
      open={isOpen}
      onOpenChange={(isOpen) => {
        if (!isOpen) {
          close();
        } else {
          open();
        }
      }}
    >
      {triggerButton && <DialogTrigger asChild>{triggerButton}</DialogTrigger>}
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader className="flex">
          <DialogTitle className="flex items-center gap-2">
            {' '}
            {icon === 'danger' && (
              <CircleAlert className="size-6 text-red-600" aria-hidden="true" />
            )}
            {icon === 'info' && (
              <Info className="size-6 text-blue-600" aria-hidden="true" />
            )}
            {title}
          </DialogTitle>
        </DialogHeader>

        <div className="mt-3 text-center sm:ml-4 sm:mt-0 sm:text-left">
          {body && (
            <div className="mt-2">
              <p>{body}</p>
            </div>
          )}
        </div>

        <DialogFooter>
          {confirmButton}
          <Button ref={cancelButtonRef} variant="outline" onClick={close}>
            {cancelButtonText}
          </Button>
        </DialogFooter>

... [9543 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussions-list,discussion-view,create-discussion,mute-discussion}.tsx app/routes/app/discussions/discussion.tsx features/users/api/delete-user.ts
````
<details><summary>result, 16878 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { Time } from '@/components/ui/time';
import { paths } from '@/config/paths';
import { formatCount } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { ListedDiscussion, useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';

import { DeleteDiscussion } from './delete-discussion';
import { PinDiscussion } from './pin-discussion';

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
  const { navigateList } = useDiscussionListNavigation();
  const queryClient = useQueryClient();
  const isNavigating = Boolean(useNavigation().location);

  const meta = discussionsQuery.data?.meta;
  // e.g. after deleting the only discussion of the last page
  const isPastEnd = !!meta && meta.total > 0 && params.page > meta.totalPages;
  // only a settled answer counts, a cached one may be about to change
  const redirectPage =
    isPastEnd && !discussionsQuery.isFetching && !isNavigating
      ? meta.totalPages
      : undefined;

  React.useEffect(() => {
    if (redirectPage) {
      navigateList({ page: redirectPage }, { replace: true });
    }
  }, [redirectPage, navigateList]);

  if (discussionsQuery.isLoading || isPastEnd) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussions = discussionsQuery.data?.data;

  if (!discussio
... [14378 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/activity/api/get-activity.ts features/home/api/get-home.ts features/reports/api/get-reports.ts features/home/components/news-list.tsx components/layouts/auth-layout.tsx lib/react-query.ts features/comments/api/{create-comment,delete-comment}.ts features/discussions/api/{create-discussion,delete-discussion,update-discussion}.ts; grep -rn "DiscussionsQueryOptions\|invalidateQueries\|removeQueries" features lib components app | grep -v __tests__
````
<details><summary>result, 19912 chars</summary>

````
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Activity, Meta } from '@/types/api';

export const getActivity = (
  page = 1,
): Promise<{ data: Activity[]; meta: Meta }> => {
  return api.get('/activity', { params: { page } });
};

export const getActivityQueryOptions = (page: number) => {
  return queryOptions({
    queryKey: ['activity', page],
    queryFn: () => getActivity(page),
    // others act at any time, so nothing is kept: every visit asks anew
    gcTime: 0,
  });
};

export const useActivity = ({ page }: { page: number }) => {
  return useQuery(getActivityQueryOptions(page));
};
import { queryOptions, useQuery } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { Home } from '@/types/api';

export const getHome = (): Promise<Home> => {
  return api.get('/home');
};

export const getHomeQueryOptions = () => {
  return queryOptions({
    queryKey: ['home'],
    queryFn: getHome,
    // others act at any time, so nothing is kept: every visit asks anew
    gcTime: 0,
  });
};

export const useHome = () => {
  return useQuery(getHomeQueryOptions());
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
    // confidential, and others report and delete at any time: nothing is kept
    gcTime: 0,
  });
};

export const useReports = () => {
  return useQuery(getReportsQueryOptions());
};
import * as React from 'react';

import { Button } from '@/components/ui/button';
import { DiscardChangesGuard } from '@/components/ui/form/discard-changes-guard';
import { FormDirtyContext } from '@/components/ui/form/form-dirty-context';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Time } from '@/components/ui/time';
import { paths } from '@/config/paths';
import { NewsItem } from '@/types/api';

import { useHome } from '../api/get-home';

export type ReplyControls = {
  onCancel: () => void;
  onSent: () => void;
};

type NewsListProps = {
  renderReply: (
    discussionId: string,
    controls: ReplyControls,
  ) => React.ReactNode;
};

export const NewsList = ({ renderReply }: NewsListProps) => {
  const
... [17412 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; ls e2e e2e/tests; cat e2e/tests/smoke.spec.ts; cat playwright.config.ts; git log --oneline -- e2e | head; cat src/features/comments/components/{reply-form,create-comment,mark-answer}.tsx src/features/reports/components/report-comment.tsx src/features/discussions/components/{update-discussion,close-discussion}.tsx
````
<details><summary>result, 14818 chars</summary>

````
e2e:
tests

e2e/tests:
auth.setup.ts
profile.spec.ts
smoke.spec.ts
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
  const discussion = createDiscussion();
  const comment = createComment();

  await page.goto('/');
  await page.getByRole('button', { name: 'Get started' }).click();
  await page.waitForURL('/app');

  // create discussion:
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');

  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(discussion.title);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(discussion.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`${discussion.body} - updated`)).toBeVisible();

  // create comment:
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(comment.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText(comment.body)).toBeVisible();
  await page
    .getByLabel('Comment Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // delete comment:
  await page.getByRole('button', { name: 'Delete Comment
... [12318 more characters]
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; (timeout 500 yarn vitest run 2>&1 | tail -25); (yarn check-types 2>&1 | tail -5); (yarn lint 2>&1 | tail -15); git status --short
````
<details><summary>result, 1670 chars</summary>

````
   ✓ the users list shows the time so 452ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 502ms
 ✓ src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx  (1 test) 355ms
   ✓ removing a member drops what was loaded with their name 354ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 43ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 197ms
 ✓ src/utils/__tests__/format.test.ts  (8 tests) 5ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 12ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 854ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 852ms
 ✓ src/components/ui/time/__tests__/time.test.tsx  (1 test) 31ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 30ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 649ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 648ms
 ✓ src/testing/mocks/__tests__/enable-mocking.test.ts  (1 test) 3ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx  (2 tests) 3334ms
   ✓ a USER mutes and unmutes (closed: false) 1806ms
   ✓ a ADMIN mutes and unmutes (closed: true) 1527ms

 Test Files  44 passed (44)
      Tests  197 passed (197)
   Start at  13:00:04
   Duration  67.46s (transform 1.21s, setup 12.81s, collect 13.80s, tests 157.68s, environment 9.94s, prepare 2.07s)

Done in 67.73s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.90s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.48s.
````
</details>

**16. Bash** 
````
rm -rf /tmp/e2ecopy && mkdir /tmp/e2ecopy && cd /work/bulletproof-react/apps/react-vite && tar --exclude=node_modules -cf - . | tar -xf - -C /tmp/e2ecopy && ln -s $PWD/node_modules /tmp/e2ecopy/node_modules && cd /tmp/e2ecopy && ls -a; ls .env || cp .env.example .env; cat > pw.tmp.config.ts <<'E'
import base from './playwright.config';
export default { ...base, reporter: 'line', timeout: 60000, webServer: { ...(base as any).webServer, timeout: 60000, reuseExistingServer: false }, projects: (base as any).projects.map((p: any) => ({ ...p, use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } } })) };
E
timeout 300 node_modules/.bin/playwright test -c pw.tmp.config.ts 2>&1 | tail -40
````

**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/table/pagination.tsx | head -90; grep -n "redirectTo\|location" lib/auth.tsx lib/api-client.ts; cat features/activity/components/activity-list.tsx | sed -n 1,35p; cat app/routes/app/reports.tsx app/routes/app/dashboard.tsx; grep -n "renderApp" -A30 testing/test-utils.tsx | tail -30; grep -n "isDirty\|setDirty\|FormDirty" -B1 -A3 components/ui/form/form.tsx
````
<details><summary>result, 888 chars</summary>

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
.env

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (23.8s)
Shell cwd was reset to /work/bulletproof-react
````
</details>
<details><summary>result, 7452 chars</summary>

````
import {
  ChevronLeftIcon,
  ChevronRightIcon,
  DotsHorizontalIcon,
} from '@radix-ui/react-icons';
import * as React from 'react';
import { useSearchParams } from 'react-router';

import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/utils/cn';

import { Link } from '../link';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    className={cn('mx-auto flex w-full justify-center', className)}
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    className={cn('flex flex-row items-center gap-1', className)}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
  <li ref={ref} className={cn('', className)} {...props} />
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  children,
  href,
  ...props
}: PaginationLinkProps) => (
  <Link
    to={href as string}
    aria-current={isActive ? 'page' : undefined}
    className={cn(
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  >
    {children}
  </Link>
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    className={cn('gap-1 pl-2.5', className)}
    {...props}
  >
    <ChevronLeftIcon className="size-4" />
    <span>Previous</span>
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
lib/auth.tsx:80:  const location = useLocation();
lib/auth.tsx:85:        to={paths.auth.login.getHref(location.pathname + location.search)}
lib/api-client.ts:35:      const redirectTo =
lib/api-client.ts:36:        searchParams.get('redirectTo') ||
lib/api-client.ts:37:        window.location.pathname + window.location.search;
lib/api-client.ts:38:      window.location.href = paths.auth.login.getHref(
... [4952 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; sed -n 100,200p components/ui/table/pagination.tsx; rm -rf /tmp/e2ecopy; cd /work/bulletproof-react; git status --short --ignored | grep -v node_modules
````
<details><summary>result, 2757 chars</summary>

````
    <span>Next</span>
    <ChevronRightIcon className="size-4" />
  </PaginationLink>
);
PaginationNext.displayName = 'PaginationNext';

const PaginationEllipsis = ({
  className,
  ...props
}: React.ComponentProps<'span'>) => (
  <span
    aria-hidden
    className={cn('flex h-9 w-9 items-center justify-center', className)}
    {...props}
  >
    <DotsHorizontalIcon className="size-4" />
    <span className="sr-only">More pages</span>
  </span>
);
PaginationEllipsis.displayName = 'PaginationEllipsis';

export {
  Pagination,
  PaginationContent,
  PaginationLink,
  PaginationItem,
  PaginationPrevious,
  PaginationNext,
  PaginationEllipsis,
};

export type TablePaginationProps = {
  totalPages: number;
  currentPage: number;
  rootUrl: string;
  // parameters the page links keep, those of the current address by default
  searchParams?: URLSearchParams;
};

export const TablePagination = ({
  totalPages,
  currentPage,
  rootUrl,
  searchParams,
}: TablePaginationProps) => {
  const [currentSearchParams] = useSearchParams();

  const createHref = (page: number) => {
    const params = new URLSearchParams(searchParams ?? currentSearchParams);
    if (page === 1) {
      params.delete('page');
    } else {
      params.set('page', String(page));
    }
    const query = params.toString();
    return query ? `${rootUrl}?${query}` : rootUrl;
  };

  return (
    <Pagination className="justify-end py-8">
      <PaginationContent>
        {currentPage > 1 && (
          <PaginationItem>
            <PaginationPrevious href={createHref(currentPage - 1)} />
          </PaginationItem>
        )}
        {currentPage > 2 && (
          <PaginationItem>
            <PaginationEllipsis />
          </PaginationItem>
        )}
        {currentPage > 1 && (
          <PaginationItem>
            <PaginationLink href={createHref(currentPage - 1)}>
              {currentPage - 1}
            </PaginationLink>
          </PaginationItem>
        )}
        <PaginationItem className="rounded-sm bg-gray-200">
          <PaginationLink href={createHref(currentPage)}>
            {currentPage}
          </PaginationLink>
        </PaginationItem>
        {totalPages > currentPage && (
          <PaginationItem>
            <PaginationLink href={createHref(currentPage + 1)}>
              {currentPage + 1}
            </PaginationLink>
          </PaginationItem>
        )}
        {totalPages > currentPage + 1 && (
          <PaginationItem>
            <PaginationEllipsis /
... [257 more characters]
````
</details>

**19. Bash** 
````
mkdir -p /work/handoff; cd /work/bulletproof-react; cat > /tmp/rec.py <<'E'
import json,glob
words=sum(len(open(f).read().split()) for f in glob.glob('specgraph/**/*.json',recursive=True))
A=[("A1","DOM-DRAFT, API-DRAFT"),("A2","FORM-DISCARD (behavior; says 'every form that can be closed')"),("A3","DOM-CLOSED, CLOSE-UI, API-CLOSE"),("A4","DOM-FORMER"),("A5","POL-ACTIVITY"),("A6","POL-MUTE"),("A7","POL-TIME"),("A8","DOM-REPORT"),("A9","POL-NOTIFY"),("A10","POL-CONFIRM"),("A11","POL-COUNT")]
F=[
("DISC-LINK-LOGIN constraints","Both redirects drop the query today and both must keep it: ProtectedRoute ... (location.pathname) and the 401 branch ... (window.location.pathname)","Both now keep the query: lib/auth.tsx passes location.pathname + location.search, lib/api-client.ts pathname + search.","stale"),
("DISC-LINKS constraints","Today TablePagination builds `?page=N` and drops other parameters. Its links must keep ... Its targets are otherwise unchanged (`Next` still goes to the last page).","TablePagination now keeps the other parameters and omits page=1; 'otherwise unchanged/still' describes the one change.","stale"),
("DOM-DISC-LIST statement","`newest` as default replaces today's order, which is the mock database insertion order (oldest first).","The list is sorted newest first now; insertion order is a past state.","stale"),
("API-DISC-LIST statement","add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (... previously stored mock data loads as unpinned)","A work instruction for adding `pinned`, already carried out.","instruction"),
("API-DISC-PIN statement","The older discussion handlers answer a non-admin with 500; they are left as they are.","'Left as they are' is an instruction for one change (the 500 itself is still true).","instruction"),
("DRAFT-API constraints","(before, they accepted it)","Describes the handlers before the draft change.","stale"),
("POL-DISC-CODE statement","Existing tests keep passing; one that asserts something this graph changes ... is updated ... Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router...)","Directions for implementing the changes; the tests are written and renderApp already has the extensions.","instruction"),
("HOME-NEWS constraints","The greeting and role text of the page stay.","Instruction for the change that added news (the text is still there).","instruction"),
("HOME-NEWS constraints","nothing updates while the page stays open","Sending a reply invalidates the ['home'] query (create-comment.ts), so news and numbers are refetched on the open page, including others' new comments; a refused reply does too.","wrong"),
("DISC-PIN-UI constraints","For an admin the row name of a published discussion is `<title> <date> <count> View Pin Delete Discussion`.","Only for an unpinned, open, unanswered one: Closed, Answered and Pinned marks a
... [1252 more characters]
````
<details><summary>result, 58 chars</summary>

````
11039 13
/opt/ursus/bin/ursus
ok: 0 error(s), 0 warning(s)
````
</details>

I wrote `/work/handoff/record.json`: all 11 agreements are recorded in full and worded as product-wide rules, and 13 statements are false, stale, incomplete or one-off instructions.
The main real mismatches: news does refresh on an open home page after a reply, and (from reading the code, not run) `DRAFT-SIGNOUT` overstates the clearing, since cached comments survive sign-out.
Caveat on A2: "every form" is stated only in a behaviour node (`FORM-DISCARD`), not a policy, so work on other features may not be given it.
Checks: 197 unit tests, type check and lint pass, and all 3 e2e tests passed in a temporary copy; `git status` shows the project unchanged.
