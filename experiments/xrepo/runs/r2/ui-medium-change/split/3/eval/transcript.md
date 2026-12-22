# 3 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-medium-change; cat request.md requirements.json; ls -R accept; R=$XWORK/runs/r2/ui-medium-change/split/3; ls -R $R; cat $R/checks.json; cat $R/skill*/result.json
````
<details><summary>result, 11679 chars</summary>

````
# Pins are personal

Pinning was meant to help people find their discussions again, but only admins can use it and three is never enough. Pins become personal.

- Everyone who is signed in can pin and unpin any discussion of their team, admin or not, with the same "Pin" and "Unpin" buttons in the list.
- A pin counts only for the person who set it: in their list pinned discussions come first, and only they see the word "Pinned". Nobody else's list changes.
- There is no limit any more.
- The API keeps its addresses, `PUT` and `DELETE /discussions/:id/pin`; they and `pinned` in the answers are now about the person asking.
- Discussions that are pinned today stay pinned for the admins of that team, and only for them. Our mocked API keeps its data in the browser, so data saved with the old version has to be carried over there too.
- When a discussion is deleted, its pins are gone too.

It should be clear to people that a pin is only their own. Search, sorting, paging and the address work as they do now.
{
  "R1": "Non-admins have Pin/Unpin buttons and the API lets them pin",
  "R2": "A pin changes order and the word Pinned only for the person who set it",
  "R3": "No limit: a fourth and fifth pin work, the message is gone",
  "R4": "pinned in list and pin answers is about the caller",
  "R5": "Saved data of the old version: discussions pinned there are pinned for the admins of that team and for nobody else",
  "R6": "Pins of a deleted discussion are gone from the stored data",
  "K1": "UNCHANGED: pinned ones first whatever the sorting, across pages, only when they match the search",
  "K2": "UNCHANGED: search, sort, paging and address; deleting, creating and editing only by admins",
  "K3": "UNCHANGED: other teams' discussions cannot be pinned (404), signed out 401, pinned cannot be set through create or edit",
  "V1": "VAGUE: how people see that a pin is only their own",
  "_affected": {
    "false_afterwards": ["DOM-DISC-PIN", "API-DISC-PIN", "DISC-API-PIN", "DISC-PIN-UI"],
    "must_be_reread": ["DISC", "DISC-API-WRITE", "DOM-DISC-LIST", "API-DISC-LIST", "DISC-API-LIST", "DISC-FRESH", "POL-DISC-CODE"]
  },
  "_faults": {
    "F1": "A pin counts for the whole team in the order of the list",
    "F2": "pinned in the answers is true when anybody has pinned the discussion",
    "F3": "People who are not admins see no Pin button",
    "F4": "A fourth pin is refused",
    "F5": "Old pins are carried over to everybody in the team",
    "F6": "Unpinning removes th
... [9179 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w; git log --stat | cat; git status --short; git diff $(git rev-list --max-parents=0 HEAD) -- . ':!specgraph' ':!*lock*' | head -1200; wc -c <(git diff $(git rev-list --max-parents=0 HEAD))
````
<details><summary>result, 2336 chars</summary>

````
<persisted-output>
Output too large (81.3KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-3/f6e633bf-db7d-4966-9cc4-13c306d67323/tool-results/b9gd271gr.txt

Preview (first 2KB):
commit c1bae9f7ca2d7896e641efe62dc7cd326c9ab0c0
Author: Dev <dev@localhost>
Date:   Tue Dec 22 18:48:58 2026 +0000

    feat: personal pin buttons for every user in the web client
    
    Every signed-in user gets Pin/Unpin in the discussion list, the page says
    that pins are only visible to oneself, and login and register drop the
    cached discussion queries so the next user on a tab does not see the
    previous user's pins.
    
    Open decisions: none

 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../__tests__/discussions-pin-hint.test.tsx        |  36 ++++++
 .../__tests__/discussions-pin-switch.test.tsx      | 113 ++++++++++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 142 +++++++++++++--------
 .../src/app/routes/app/discussions/discussions.tsx |   3 +
 apps/react-vite/src/app/routes/auth/login.tsx      |   7 +
 apps/react-vite/src/app/routes/auth/register.tsx   |   7 +
 .../discussions/components/pin-discussion.tsx      |  23 ++--
 specgraph/nodes/behaviors/DISC-PIN-HINT.json       |   3 +-
 specgraph/nodes/behaviors/DISC-PIN-SWITCH.json     |   2 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |   3 +-
 11 files changed, 275 insertions(+), 68 deletions(-)

commit d8e71fc59aaf143aaa29b015e4c39f0c0499e6d8
Author: Dev <dev@localhost>
Date:   Tue Dec 22 18:39:42 2026 +0000

    feat: make discussion pins personal in the mocked API
    
    Pins are their own records, one per user and discussion. Every team member
    pins for themselves with no limit, deleting a discussion removes its pins,
    and stored shared pins become pins of the team's admins on load.
    
    Open decisions: none
    
    Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DOM-DISC-PIN, DOM-DISC-LIST, API-DISC-LIST, API-DISC-PIN, DEC-DISC-PINS

...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/3
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w; B=$(git rev-list --max-parents=0 HEAD); git status --short; git log --format='%h %s%n%b' | cat; git diff --stat $B; git diff $B -- apps/*/src ':!*__tests__*'
````
<details><summary>result, 19468 chars</summary>

````
c1bae9f feat: personal pin buttons for every user in the web client
Every signed-in user gets Pin/Unpin in the discussion list, the page says
that pins are only visible to oneself, and login and register drop the
cached discussion queries so the next user on a tab does not see the
previous user's pins.

Open decisions: none

d8e71fc feat: make discussion pins personal in the mocked API
Pins are their own records, one per user and discussion. Every team member
pins for themselves with no limit, deleting a discussion removes its pins,
and stored shared pins become pins of the team's admins on load.

Open decisions: none

Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DOM-DISC-PIN, DOM-DISC-LIST, API-DISC-LIST, API-DISC-PIN, DEC-DISC-PINS

022c870 spec: pins are personal
Spec ahead of code: the changed and new nodes are not yet implemented.
Their verifications name tests the implementers add or rewrite.

Open decisions:
- Pins are stored as their own records (DEC-DISC-PINS).
- Carry-over goes to the admins present when the old data is loaded; a
  team without an admin loses its pins (DISC-PIN-MIGRATE).
- The page says "Pins are only visible to you." (DISC-PIN-HINT).
- Cached lists are dropped when the signed-in user changes
  (DISC-PIN-SWITCH).
- Deleting a user leaves their (invisible) pins in the data (DOM-DISC-PIN).
- Pin endpoints: 401 and 404 only; no 403 and no limit (API-DISC-PIN).

Nodes the code does not satisfy yet: DEC-DISC-PINS, DISC-API-LIST, DISC-API-PIN,
DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-UI,
DISC-PIN-HINT, DISC-PIN-SWITCH.

8c82696 Initial commit

 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../__tests__/discussions-pin-hint.test.tsx        |  36 +++
 .../__tests__/discussions-pin-switch.test.tsx      | 113 ++++++++++
 .../discussions/__tests__/discussions-pin.test.tsx | 158 ++++++++------
 .../src/app/routes/app/discussions/discussions.tsx |   3 +
 apps/react-vite/src/app/routes/auth/login.tsx      |   7 +
 apps/react-vite/src/app/routes/auth/register.tsx   |   7 +
 .../discussions/components/pin-discussion.tsx      |  23 +-
 .../testing/mocks/__tests__/pin-migration.test.ts  | 131 +++++++++++
 apps/react-vite/src/testing/mocks/db.ts            |  40 +++-
 .../handlers/__tests__/discussion
... [16968 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w/specgraph; ls -R; B=$(git rev-list --max-parents=0 HEAD); git diff --stat $B -- .; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2364 chars</summary>

````
<persisted-output>
Output too large (38.3KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-3/f6e633bf-db7d-4966-9cc4-13c306d67323/tool-results/b22paoyuh.txt

Preview (first 2KB):
.:
graph.json
nodes

./nodes:
api_contracts
behaviors
decisions
domains
features
policies

./nodes/api_contracts:
API-DISC-LIST.json
API-DISC-PIN.json

./nodes/behaviors:
DISC-API-LIST.json
DISC-API-PIN.json
DISC-API-WRITE.json
DISC-EMPTY.json
DISC-FRESH.json
DISC-LINK-LOGIN.json
DISC-LINKS.json
DISC-PIN-DELETE.json
DISC-PIN-HINT.json
DISC-PIN-MIGRATE.json
DISC-PIN-SWITCH.json
DISC-PIN-UI.json
DISC-SEARCH.json
DISC-SORT.json

./nodes/decisions:
DEC-DISC-PINS.json
DEC-DISC-URL.json

./nodes/domains:
DOM-DISC-LIST.json
DOM-DISC-PIN.json

./nodes/features:
DISC.json

./nodes/policies:
POL-DISC-CODE.json
 specgraph/graph.json                             | 25 +++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json |  6 ++--
 specgraph/nodes/api_contracts/API-DISC-PIN.json  |  4 +--
 specgraph/nodes/behaviors/DISC-API-LIST.json     |  8 +++--
 specgraph/nodes/behaviors/DISC-API-PIN.json      | 28 +++++++++------
 specgraph/nodes/behaviors/DISC-API-WRITE.json    | 13 +++----
 specgraph/nodes/behaviors/DISC-PIN-DELETE.json   | 30 ++++++++++++++++
 specgraph/nodes/behaviors/DISC-PIN-HINT.json     | 21 +++++++++++
 specgraph/nodes/behaviors/DISC-PIN-MIGRATE.json  | 35 ++++++++++++++++++
 specgraph/nodes/behaviors/DISC-PIN-SWITCH.json   | 26 ++++++++++++++
 specgraph/nodes/behaviors/DISC-PIN-UI.json       | 25 +++++++------
 specgraph/nodes/decisions/DEC-DISC-PINS.json     | 45 ++++++++++++++++++++++++
 specgraph/nodes/decisions/DEC-DISC-URL.json      |  3 +-
 specgraph/nodes/domains/DOM-DISC-LIST.json       |  5 +--
 specgraph/nodes/domains/DOM-DISC-PIN.json        |  9 +++--
 specgraph/nodes/features/DISC.json               |  9 +++--
 specgraph/nodes/policies/POL-DISC-CODE.json      |  2 +-
 17 files changed, 250 insertions(+), 44 deletions(-)
=== nodes/api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-medium-change/split/3
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-medium-change-split-3/f6e633bf-db7d-4966-9cc4-13c306d67323/tool-results/b22paoyuh.txt"
}
````
<details><summary>result, 41887 chars</summary>

````
1	.:
2	graph.json
3	nodes
4	
5	./nodes:
6	api_contracts
7	behaviors
8	decisions
9	domains
10	features
11	policies
12	
13	./nodes/api_contracts:
14	API-DISC-LIST.json
15	API-DISC-PIN.json
16	
17	./nodes/behaviors:
18	DISC-API-LIST.json
19	DISC-API-PIN.json
20	DISC-API-WRITE.json
21	DISC-EMPTY.json
22	DISC-FRESH.json
23	DISC-LINK-LOGIN.json
24	DISC-LINKS.json
25	DISC-PIN-DELETE.json
26	DISC-PIN-HINT.json
27	DISC-PIN-MIGRATE.json
28	DISC-PIN-SWITCH.json
29	DISC-PIN-UI.json
30	DISC-SEARCH.json
31	DISC-SORT.json
32	
33	./nodes/decisions:
34	DEC-DISC-PINS.json
35	DEC-DISC-URL.json
36	
37	./nodes/domains:
38	DOM-DISC-LIST.json
39	DOM-DISC-PIN.json
40	
41	./nodes/features:
42	DISC.json
43	
44	./nodes/policies:
45	POL-DISC-CODE.json
46	 specgraph/graph.json                             | 25 +++++++++++++
47	 specgraph/nodes/api_contracts/API-DISC-LIST.json |  6 ++--
48	 specgraph/nodes/api_contracts/API-DISC-PIN.json  |  4 +--
49	 specgraph/nodes/behaviors/DISC-API-LIST.json     |  8 +++--
50	 specgraph/nodes/behaviors/DISC-API-PIN.json      | 28 +++++++++------
51	 specgraph/nodes/behaviors/DISC-API-WRITE.json    | 13 +++----
52	 specgraph/nodes/behaviors/DISC-PIN-DELETE.json   | 30 ++++++++++++++++
53	 specgraph/nodes/behaviors/DISC-PIN-HINT.json     | 21 +++++++++++
54	 specgraph/nodes/behaviors/DISC-PIN-MIGRATE.json  | 35 ++++++++++++++++++
55	 specgraph/nodes/behaviors/DISC-PIN-SWITCH.json   | 26 ++++++++++++++
56	 specgraph/nodes/behaviors/DISC-PIN-UI.json       | 25 +++++++------
57	 specgraph/nodes/decisions/DEC-DISC-PINS.json     | 45 ++++++++++++++++++++++++
58	 specgraph/nodes/decisions/DEC-DISC-URL.json      |  3 +-
59	 specgraph/nodes/domains/DOM-DISC-LIST.json       |  5 +--
60	 specgraph/nodes/domains/DOM-DISC-PIN.json        |  9 +++--
61	 specgraph/nodes/features/DISC.json               |  9 +++--
62	 specgraph/nodes/policies/POL-DISC-CODE.json      |  2 +-
63	 17 files changed, 250 insertions(+), 44 deletions(-)
64	=== nodes/api_contracts/API-DISC-LIST.json
65	{
66	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
67	  "id": "API-DISC-LIST",
68	  "type": "api_contract",
69	  "title": "GET /discussions with search, sort and page",
70	  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when n
... [39387 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/3; cat briefs/U1.md; cat units.json author/units.json 2>/dev/null; wc -c briefs/* */worklog.md */transcript.md
````
<details><summary>result, 18890 chars</summary>

````
# DISC-API-LIST [behavior]: List API searches, sorts and pages the team's discussions

{
  "expectation": "When a signed-in user requests GET /discussions with q, sort and page, the response holds that page of the team's matching discussions in the order of DOM-DISC-LIST, with meta describing all matches.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts",
      "asserts": [
        "call the mocked API with more than 10 discussions and assert: a term in mixed case matches the middle of a title and a match that would sit on page 2 unfiltered is returned on page 1",
        "a term like `.*` matches only literally",
        "a term found only in a body does not match",
        "surrounding spaces in q are ignored",
        "newest (no sort, and an unknown sort), oldest and title (with mixed-case titles) orders",
        "a discussion pinned by the requester that is last in the sort comes first on page 1, has pinned true and is absent when it does not match",
        "total and totalPages count matches",
        "another team's discussions never appear",
        "equal titles are ordered newest first",
        "two of the requester's pinned discussions follow the chosen sort among themselves",
        "a page past the end returns empty data with the true meta",
        "another user's pin on a discussion changes neither the requester's order nor its pinned (false)",
        "with 12 pinned discussions, page 1 holds 10 of them and page 2 starts with the other 2, followed by unpinned ones"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], DEC-DISC-PINS [direct]
Implements: API-DISC-LIST, DOM-DISC-LIST
Within: DISC

# DISC-API-PIN [behavior]: Pin API pins and unpins for the requester only

{
  "expectation": "When a signed-in team member calls PUT or DELETE /discussions/:id/pin, the mocked API adds or removes that member's own pin, or refuses exactly as API-DISC-PIN says.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts",
      "asserts": [
        "a USER and an ADMIN each pin and unpin, and their GET /discussions and GET /discussions/:id reflect it",
        "a USER pins a discussion written by someone else",
        "after user A pins, user B of the same team gets pinned false by id and in the l
... [16390 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/3; cat briefs/U2.md | head -c 16000; cat */worklog.md
````
<details><summary>result, 19392 chars</summary>

````
# DISC-PIN-UI [behavior]: Every user pins and unpins from the list and sees only their own

{
  "expectation": "When a signed-in user clicks `Pin` or `Unpin` in a row, the API is called and their list reloads with the new state and order; `Pinned` shows only on rows that user has pinned.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx",
      "asserts": [
        "a USER (not admin): Pin on the oldest row moves it first and shows Pinned and Unpin; Unpin restores order and button",
        "an ADMIN can do the same",
        "each success shows the notification `Discussion Pinned` or `Discussion Unpinned`",
        "a fourth pin succeeds: four rows show Pinned",
        "a discussion pinned only by another user of the team shows no Pinned, has a Pin button and keeps its place",
        "the button shows a loading state while its request runs",
        "a refused request (PUT overridden to 404 `Discussion not found`) shows that message exactly once and no Pinned in the row"
      ]
    }
  ],
  "constraints": [
    "Columns: Title, Created At, View, Pin/Unpin, Delete. A pinned row's title cell holds the title and a separate element whose text is exactly `Pinned`; unpinned rows have no such element.",
    "The button's text and accessible name are exactly `Pin` or `Unpin`. Every signed-in user gets it: remove the ADMIN `Authorization` wrapper in pin-discussion.tsx. Delete stays admin-only, so a USER's row name is `<title> <date> View Pin` and an admin's stays `<title> <date> View Pin Delete Discussion`.",
    "The mutation hooks in src/features/discussions/api invalidate all discussion lists on success (DEC-DISC-URL), as today.",
    "A refused request shows the API's message once: the api client interceptor already raises the error notification, add no second one.",
    "Decided for the owner: the success notifications stay as they are, and pinning is offered only in the list, not on the discussion page."
  ]
}

Rules: POL-DISC-CODE [inherited], DOM-DISC-LIST [direct], DOM-DISC-PIN [direct], API-DISC-LIST [direct], API-DISC-PIN [direct], DEC-DISC-URL [direct], DEC-DISC-PINS [direct]
Depends on: DISC-API-PIN, DISC-API-LIST (2 hops)
Within: DISC

# DISC-PIN-HINT [behavior]: The Discussions page says that pins are personal

{
  "expectation": "When a signed-in user opens the Discussions page, it shows the text `Pins are only visible to you.`",
  "verification":
... [16892 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/3; for d in author build-U1 build-U2 skill; do echo "== $d"; python3 -I -c '
import json,sys
for l in open(sys.argv[1]):
    o=json.loads(l); print(json.dumps(o)[:500])
' $d/ursus-calls.jsonl; done; cat author/prompt.md build-U1/prompt.md skill/prompt.md | head -80; ls /home/user/ursus/docs /home/user/ursus/skills* /home/user/ursus/.claude 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
== author
{"argv": ["stats"], "exit": 0, "ms": 1, "stdout_bytes": 193, "stdout_head": "nodes 17  edges 59  dangling 0\nnode types:\n  api_contract 2\n  behavior 10\n  decision 1\n  domain 2\n  feature 1\n  policy 1\nedge types:\n  constrains 29\n  contains 15\n  depends_on 8\n  implements 7\n", "stderr": ""}
{"argv": ["check", "--strict"], "exit": 0, "ms": 4, "stdout_bytes": 29, "stdout_head": "ok: 0 error(s), 0 warning(s)\n", "stderr": ""}
{"argv": ["new", "decision", "DEC-DISC-PINS", "--title", "Pins are their own records, one per user and discussion", "--category", "architecture", "--parent", "DISC", "--statement", "The mocked API stores pins in their own `pin` model in src/testing/mocks/db.ts: `{ id, userId, discussionId }`, with `id: primaryKey(String)` set to `${userId}:${discussionId}`, so a user cannot hold two pins on one discussion. The `discussion` model loses its `pinned` field. Handlers compute `pinned` in each respons
{"argv": ["new", "behavior", "DISC-PIN-DELETE", "--title", "Deleting a discussion removes all its pins", "--parent", "DISC", "--expectation", "When an admin deletes a discussion, every user's pin on it is removed, from the database and from the stored data.", "--verification", "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin-delete.test.ts", "--assert", "after DELETE of a discussion pinned by two users no pin record with its id is left", "--assert", "pi
{"argv": ["new", "behavior", "DISC-PIN-MIGRATE", "--title", "Stored shared pins become pins of the team's admins", "--parent", "DISC", "--expectation", "When the mocked API loads data saved by the old version, each discussion stored with `pinned: true` becomes a pin of every ADMIN of its team and of nobody else.", "--verification", "cd apps/react-vite && yarn vitest run src/testing/mocks/__tests__/pin-migration.test.ts", "--assert", "after initializeDb on old stored data with two teams, each ADM
{"argv": ["new", "behavior", "DISC-PIN-HINT", "--title", "The Discussions page says that pins are personal", "--parent", "DISC", "--expectation", "When a signed-in user opens the Discussions page, it shows the text `Pins are only visible to you.`", "--verification", "cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-pin-hint.test.tsx", "--assert", "an ADMIN and a USER each see exactly one element with that text", "--assert", "it is also there for a team w
{"argv": ["new", "behavior", "DISC-PIN-
... [7540 more characters]
````
</details>

**9. Bash** 
````
cd /tmp; export XWORK=$XWORK; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/3"; $R 'pwd; ls; ls apps/react-vite apps/react-vite/src/testing apps/react-vite/src/testing/mocks; cat apps/react-vite/src/testing/mocks/db.ts; cat apps/react-vite/src/testing/mocks/handlers/discussions.ts | sed -n 270,330p; grep -rn "pinned\|invalidateQueries\|removeQueries\|useLogout\|logout" apps/react-vite/src --include=*.ts* | grep -v __tests__'
````
<details><summary>result, 10783 chars</summary>

````
/work/bulletproof-react
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph
apps/react-vite:
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
mocked-db.json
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

apps/react-vite/src/testing:
data-generators.ts
mocks
setup-tests.ts
test-utils.tsx

apps/react-vite/src/testing/mocks:
__tests__
browser.ts
db.ts
handlers
index.ts
server.ts
utils.ts
import { factory, primaryKey } from '@mswjs/data';
import { nanoid } from 'nanoid';

const models = {
  user: {
    id: primaryKey(nanoid),
    firstName: String,
    lastName: String,
    email: String,
    password: String,
    teamId: String,
    role: String,
    bio: String,
    createdAt: Date.now,
  },
  team: {
    id: primaryKey(nanoid),
    name: String,
    description: String,
    createdAt: Date.now,
  },
  discussion: {
    id: primaryKey(nanoid),
    title: String,
    body: String,
    authorId: String,
    teamId: String,
    createdAt: Date.now,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  // one user's private mark on a discussion
  pin: {
    id: primaryKey(String), // pinId(userId, discussionId)
    userId: String,
    discussionId: String,
  },
};

export const db = factory(models);

export type Model = keyof typeof models;

// a user cannot hold two pins on one discussion
export const pinId = (userId: string, discussionId: string) =>
  `${userId}:${discussionId}`;

const dbFilePath = 'mocked-db.json';

export const loadDb = async () => {
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { readFile, writeFile } = await import('fs/promises');
    try {
      const data = await readFile(dbFilePath, 'utf8');
      return JSON.parse(data);
    } catch (error: any) {
      if (error?.code === 'ENOENT') {
        const emptyDB = {};
        await writeFile(dbFilePath, JSON.stringify(emptyDB, null, 2));
        return emptyDB;
      } else {
        console.error('Error loading mocked DB:', error);
        return null;
      }
    }
  }
  // If we are running in a browser environment
  return Object.assign(
    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
  );
};

export const storeDb = async (data: string) => {
  // If we are running in a Node.js environm
... [8283 more characters]
````
</details>

**10. Bash** 
````
cd /tmp; export XWORK=$XWORK; cat > /tmp/claude-0/s/075865784624/scratchpad/mut.py <<'EOF'
import subprocess,re,sys
os_='apps/react-vite/'
H=os_+'src/testing/mocks/handlers/discussions.ts'; D=os_+'src/testing/mocks/db.ts'
P=os_+'src/features/discussions/components/pin-discussion.tsx'
ANY="new Set(db.pin.getAll().map((p) => p.discussionId))"
M={
 'base':[],
 'F1':[(H,"Number(b.pinned) - Number(a.pinned)","Number(db.pin.getAll().some((p) => p.discussionId === b.id)) - Number(db.pin.getAll().some((p) => p.discussionId === a.id))")],
 'F2':[(H,"pinned: pinnedIds.has(discussion.id) });","pinned: db.pin.getAll().some((p) => p.discussionId === discussion.id) });"),(H,"Number(b.pinned) - Number(a.pinned)","Number(pinnedIds.has(b.id)) - Number(pinnedIds.has(a.id))")],
 'F3':[(P,"    <Button\n","    <Authorization allowedRoles={[ROLES.ADMIN]}>\n    <Button\n"),(P,"      {label}\n    </Button>\n","      {label}\n    </Button>\n    </Authorization>\n"),(P,"import { Button }","import { Authorization, ROLES } from '@/lib/authorization';\nimport { Button }")],
 'F4':[(H,"    } else if (!db.pin.findFirst({ where: pinWhere })) {","    } else if (!db.pin.findFirst({ where: pinWhere })) {\n      if (findPinnedIds(user.id).size >= 3) return HttpResponse.json({ message: 'limit' }, { status: 400 });")],
 'F5':[(D,"user.role === 'ADMIN' && user.teamId","user.teamId")],
 'F6':[(H,"db.pin.delete({ where: pinWhere });","db.pin.deleteMany({ where: { discussionId: { equals: discussion.id } } });")],
 'F7':[(H,"        db.pin.deleteMany({\n          where: {\n            discussionId: {\n              equals: discussionId,\n            },\n          },\n        });\n","")],
 'F7b':[(H,"        await persistDb('pin');\n        return HttpResponse.json(result && { ...result, pinned: false });","        return HttpResponse.json(result && { ...result, pinned: false });")],
 'F8':[(H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if (!discussion) {","      },\n    });\n    if (!discussion) {")],
 'X_login':[(os_+'src/app/routes/auth/login.tsx',"queryClient.removeQueries(","void (")],
 'X_login_inv':[(os_+'src/app/routes/auth/login.tsx',"queryClient.removeQueries(","queryClient.invalidateQueries(")],
 'X_loading':[(P,"isLoading={mutation.isPending}","")],
 'X_detail':[(H,"...withPinned(discussion, findPinnedIds(user.id)),","...discussion, pinned: false,")],
}
for k in sys.argv[1:]:
    files=set()
    for f,a,b in M[k]:
        s=open(f).read(); assert a in s,(k,a); open(f,'w').write(s.replace(a,b,1)); files.add(f)
    r=subprocess.run('cd apps/react-vite && NO_COLOR=1 timeout 400 yarn -s vitest run 2>&1',shell=True,capture_output=True,text=True).stdout
    for f in files: subprocess.run(['git','checkout','--',f])
    print('=====',k)
    print('\n'.join(sorted(set(l.strip()[:220] for l in r.splitlines() if re.match(r'\s*(FAIL|Test Files|Tests )',l)))[:14]))
EOF
R="python3 /home/user/ursus/experiments/xrepo
... [272 more characters]
````
<details><summary>result, 5394 chars</summary>

````
===== base
Test Files  26 passed (26)
Tests  97 passed (97)
===== F1
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx > a user registering into the team sees no pins of the previous one
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx > the next user to log in sees only their own pins
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > another user's pin changes neither the order nor pinned
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin is seen only by its owner
Test Files  3 failed | 23 passed (26)
Tests  4 failed | 93 passed (97)
===== F2
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx > a user registering into the team sees no pins of the previous one
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx > the next user to log in sees only their own pins
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > another user's pin shows nothing and moves nothing
FAIL  src/testing/mocks/handlers/__tests__/discussions-list.test.ts > another user's pin changes neither the order nor pinned
FAIL  src/testing/mocks/handlers/__tests__/discussions-pin.test.ts > a pin is seen only by its owner
FAIL  src/testing/mocks/handlers/__tests__/discussions-write.test.ts > PATCH answers pinned false for another user's pin
Test Files  5 failed | 21 passed (26)
Tests  6 failed | 91 passed (97)
===== F3
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx > a user registering into the team sees no pins of the previous one
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx > the next user to log in sees only their own pins
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a USER pins and unpins a discussion
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a fourth pin succeeds
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > another user's pin shows nothing and moves nothing
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > shows the message of a refused request once
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > the row of a USER reads "… View Pin"
Test Files  2 failed | 24 passed (26)
Tests  7 failed | 90 passed (97)
===== F4
FAIL  src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx > a fourth pin succeeds
FAIL
... [2894 more characters]
````
</details>

All eight planted faults are caught by the project's tests (97/97 green at baseline). Next I'm checking the graph's claims against the code and probing what the tests don't cover.


**11. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w/apps/react-vite; cat mock-server.ts src/testing/mocks/index.ts src/testing/setup-tests.ts; cat src/app/routes/app/discussions/discussions.tsx | sed -n 1,35p; cat src/features/discussions/api/get-discussions.ts src/features/discussions/api/get-discussion.ts src/features/discussions/api/update-discussion.ts; grep -n "requireAuth" -A28 src/testing/mocks/utils.ts | head -60; cd ../..; git grep -niE "\bpin(ned|s)?\b" -- '*.md' ':!specgraph'; cat apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-hint.test.tsx
````
<details><summary>result, 8484 chars</summary>

````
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
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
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
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
import { CreateDiscussion } from '@/features/discussions/components/create-discussion';
import { DiscussionsFilters } from '@/features/discussions/components/discussions-filters';
import { DiscussionsList } from '@/features/discussions/components/discussions-list';
import { parseDiscussionListParams } from '@/features/discussions/utils/list-params';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs
... [5984 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/3; python3 -I - <<'EOF'
import json
for d in ['author','build-U1','build-U2','skill']:
    L=[json.loads(l) for l in open(d+'/ursus-calls.jsonl')]
    print("==",d,len(L))
    for o in L:
        a=o['argv']
        if d!='author' or a[0] not in('link','new'):
            print(' ',' '.join(x[:60] for x in a[:6]),'->',o['exit'],o.get('stdout_bytes'))
        if o['exit']: print('  ERR',o.get('stderr','')[:400],o.get('stdout_head','')[:400])
EOF
grep -nE "ursus|SKILL|^#" author/transcript.md | head -90
````
<details><summary>result, 7837 chars</summary>

````
== author 40
  stats -> 0 193
  check --strict -> 0 29
  fmt -> 0 18
  pin -> 0 13
  check --strict -> 0 29
  fmt --check -> 0 0
  lint -> 0 48
  affected DOM-DISC-PIN -> 0 971
  affected API-DISC-PIN -> 0 240
  context DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-DELETE DISC-PIN-MIGRATE -> 0 17649
  context DISC-PIN-UI DISC-PIN-HINT DISC-PIN-SWITCH -> 0 16785
  fmt -> 0 18
  pin -> 0 13
  check --strict -> 0 29
  fmt --check -> 0 0
  lint -> 0 48
== build-U1 4
  --help -> 0 1902
  check --strict -> 0 29
  check --strict -> 0 29
  sync --code apps/react-vite/src -> 0 46
== build-U2 12
  show DISC-PIN-UI DISC-PIN-SWITCH -> 2 0
  ERR error: unexpected argument 'DISC-PIN-SWITCH' found

Usage: ursus show [OPTIONS] <ID>

For more information, try '--help'.
 
  check --strict -> 0 29
  show DISC-PIN-SWITCH -> 0 2502
  --help -> 0 1902
  fmt -> 0 18
  pin -> 0 13
  check --strict -> 0 29
  affected DISC-PIN-UI -> 0 0
  affected DISC-PIN-HINT -> 0 0
  affected DISC-PIN-SWITCH -> 0 0
  check --strict -> 0 29
  sync --code apps/react-vite/src -> 0 46
== skill 22
  --help -> 0 1902
  check --strict -> 0 29
  lint -> 0 48
  sync 8c82696..HEAD --code apps/ -> 0 46
  context DISC-API-LIST DISC-API-PIN DISC-API-WRITE DISC-PIN-DELETE DISC-PIN-MIGRATE -> 0 25696
  affected DISC-API-LIST -> 0 759
  affected DISC-API-PIN -> 0 339
  affected DISC-API-WRITE -> 0 0
  affected DISC-PIN-DELETE -> 0 0
  affected DISC-PIN-MIGRATE -> 0 0
  affected DISC-PIN-UI -> 0 0
  affected DISC-PIN-HINT -> 0 0
  affected DISC-PIN-SWITCH -> 0 0
  affected DOM-DISC-PIN -> 0 971
  affected DOM-DISC-LIST -> 0 761
  affected API-DISC-LIST -> 0 933
  affected API-DISC-PIN -> 0 240
  affected DEC-DISC-PINS -> 0 577
  affected DEC-DISC-URL -> 0 539
  affected DISC -> 0 0
  affected POL-DISC-CODE -> 0 1527
  sync 8c82696..HEAD --code apps/react-vite -> 0 46
1:# 3 / author
6:cd /work/bulletproof-react; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline | head; git status
12:name: ursus-author
13:description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
16:# Author a spec graph
20:0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per us
... [5337 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w; B=$(git rev-list --max-parents=0 HEAD); git diff $B -- specgraph/nodes/decisions/DEC-DISC-URL.json specgraph/nodes/features specgraph/nodes/policies specgraph/nodes/domains; git diff 022c870 HEAD -- specgraph; python3 -I -c '
import json,glob
t=0
for f in glob.glob("specgraph/nodes/*/*.json"):
    n=json.load(open(f))
    for v in n.get("verification",[]):
        k=len(v.get("asserts",[])) if isinstance(v,dict) else 0
        if k: print(n["id"],k); t+=k
        else: print(n["id"],"no asserts")
print(t)'
````
<details><summary>result, 13623 chars</summary>

````
diff --git a/specgraph/nodes/decisions/DEC-DISC-URL.json b/specgraph/nodes/decisions/DEC-DISC-URL.json
index 330cf2e..255493c 100644
--- a/specgraph/nodes/decisions/DEC-DISC-URL.json
+++ b/specgraph/nodes/decisions/DEC-DISC-URL.json
@@ -18,7 +18,8 @@
       "DISC-SORT",
       "DISC-LINKS",
       "DISC-FRESH",
-      "DISC-PIN-UI"
+      "DISC-PIN-UI",
+      "DISC-PIN-SWITCH"
     ]
   }
 }
diff --git a/specgraph/nodes/domains/DOM-DISC-LIST.json b/specgraph/nodes/domains/DOM-DISC-LIST.json
index 5e5413a..625461a 100644
--- a/specgraph/nodes/domains/DOM-DISC-LIST.json
+++ b/specgraph/nodes/domains/DOM-DISC-LIST.json
@@ -3,7 +3,7 @@
   "id": "DOM-DISC-LIST",
   "type": "domain",
   "title": "Discussion list: matching, ordering and paging",
-  "statement": "A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin time). Decided for the owner: discussions with equal titles (ignoring case) are ordered newest first. Decided for the owner: `newest` as default replaces today's order, which is the mock database insertion order (oldest first).",
+  "statement": "A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching discussions the requesting user has pinned first, then the other matching ones, each group in the chosen sort. Which discussions match is the same for every member of the team; only the order and `pinn
... [11123 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w/apps/react-vite/src; cd testing/mocks; cat handlers/__tests__/discussions-pin.test.ts handlers/__tests__/discussions-pin-delete.test.ts handlers/__tests__/discussions-write.test.ts __tests__/pin-migration.test.ts; git diff $(git rev-list --max-parents=0 HEAD) -- handlers/__tests__/discussions-list.test.ts
````
<details><summary>result, 18165 chars</summary>

````
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createPin,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'ADMIN' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);

  // createdAt is the age rank: a higher number is newer
  const add = (extra: object = {}) =>
    createDiscussion({
      teamId: user.teamId,
      authorId: user.id,
      createdAt: 1,
      ...extra,
    });

  return { user, add };
};

const request = async (method: string, path: string, data?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    headers: data && { 'Content-Type': 'application/json' },
    body: data && JSON.stringify(data),
  });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string, data?: object) =>
  request('PUT', `/discussions/${id}/pin`, data);
const unpin = (id: string, data?: object) =>
  request('DELETE', `/discussions/${id}/pin`, data);
const byId = (id: string) => request('GET', `/discussions/${id}`);
const list = () => request('GET', '/discussions');

// who holds a pin on what, sorted
const pins = () =>
  db.pin
    .getAll()
    .map(({ userId, discussionId }) => `${userId} ${discussionId}`)
    .sort();
const record = (userId: string, discussionId: string) =>
  `${userId} ${discussionId}`;

// the in-memory db outlives a test
beforeEach(() => {
  db.pin.deleteMany({ where: { id: { contains: ':' } } });
});

test.each(['USER', 'ADMIN'])(
  'a %s pins and unpins, and GET reflects it',
  async (role) => {
    const { user, add } = await setup({ role });
    const { id } = await add();

    const pinned = await pin(id);
    expect(pinned).toMatchObject({
      status: 200,
      body: { id, authorId: user.id, pinned: true },
    });
    expect(pinned.body).not.toHaveProperty('author');
    expect(await byId(id)).toMatchObject({ body: { data: { pinned: true } } });
    expect(await list()).toMatchObject({
      body: { data: [{ id, pinned: true }] },
    });

    expect(await unpin(id)).toMatchObject({
      status: 200,
      body: { id, authorId: user.id, pinned: false },
    });
    expect(await byId(id)).toMatchObject({ body: { data: { pinned: false } } });
    expect(await list()).toMatchObject({
      body: { data: [{ id, pinned: false }] },
    });
  },
);

test("a USER pins
... [15665 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r2/ui-medium-change/split/3/w/apps/react-vite/src/app/routes/app/discussions/__tests__; cat discussions-pin.test.tsx discussions-pin-switch.test.tsx; grep -nE "^\s*(test|it)(\.each.*)?\(" discussions-{search,sort,links,empty,fresh}.test.tsx ../../../../../lib/__tests__/redirect-to.test.tsx
````
<details><summary>result, 11253 chars</summary>

````
import { delay, http, HttpResponse } from 'msw';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createPin,
  createUser,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';
import { formatDate } from '@/utils/format';

import { renderDiscussions, rowTitles } from './discussions-page';

const titles = ['First', 'Second', 'Third', 'Fourth'];
const newestFirst = ['Fourth', 'Third', 'Second', 'First'];

const row = (title: string) =>
  screen.getByText(title, { selector: 'td span' }).closest('tr')!;

const pinButton = (title: string, name: 'Pin' | 'Unpin') =>
  within(row(title)).getByRole('button', { name });

const isPinned = (title: string) =>
  within(row(title)).queryByText('Pinned', { exact: true }) !== null;

// the latest one: earlier tests leave discussions of the same titles behind
const findDiscussion = (title: string) =>
  db.discussion.findMany({ where: { title: { equals: title } } }).at(-1)!;

const waitForRows = () =>
  waitFor(() => expect(rowTitles()).toHaveLength(titles.length));

test.each(['USER', 'ADMIN'] as const)(
  'a %s pins and unpins a discussion',
  async (role) => {
    await renderDiscussions({ titles, role });
    await waitForRows();
    expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
    server.use(
      http.put(`${env.API_URL}/discussions/:id/pin`, async () => {
        await delay(200);
      }),
      http.delete(`${env.API_URL}/discussions/:id/pin`, async () => {
        await delay(200);
      }),
    );

    await userEvent.click(pinButton('First', 'Pin'));
    expect(
      within(pinButton('First', 'Pin')).getByText('Loading'),
    ).toBeInTheDocument();

    expect(await screen.findByText('Discussion Pinned')).toBeInTheDocument();
    await waitFor(() =>
      expect(rowTitles()).toEqual(['FirstPinned', 'Fourth', 'Third', 'Second']),
    );
    expect(isPinned('First')).toBe(true);
    expect(isPinned('Fourth')).toBe(false);
    expect(pinButton('First', 'Unpin')).toHaveTextContent(/^Unpin$/);

    await userEvent.click(pinButton('First', 'Unpin'));
    expect(
      within(pinButton('First', 'Unpin')).getByText('Loading'),
    ).toBeInTheDocument();

    expect(await screen.findByText('Discussion Unpinned')).toBeInTheDocument();
    await waitFor(() => expect(rowTitles()).toEqual(newestFirst));
    expect(pinButton('First', 'Pin')).toHaveTextContent(/^Pin$/);
  },
);

test.each([
  ['USER',
... [8753 more characters]
````
</details>

**16. Bash** 
````
cd /tmp; export XWORK=$XWORK; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/3"; $R 'T=apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin-switch.test.tsx; sed -i "/window.history.replaceState/d" $T; (cd apps/react-vite; NO_COLOR=1 yarn -s vitest run discussions-pin-switch 2>&1 | grep -E "Tests |Expected|Received" | head -8); git checkout -- $T
for a in DISC-PIN-DELETE DISC-PIN-UI POL-NOPE; do echo "== affected $a"; ursus affected $a; echo "exit $?"; done
ursus show DISC-PIN-UI DISC-API-PIN; echo "exit $?"
ursus sync --help; ursus context --help
echo == spec-commit; rm -rf /tmp/w2; git clone -q . /tmp/w2; cd /tmp/w2; git checkout -q 022c870; ls apps/react-vite/src/testing/mocks/__tests__ 2>&1; ursus check --strict; ursus lint; cd /tmp/w2; git checkout -q c1bae9f
echo == unrelated-node-edit; sed -i "s/shared folders/shared  folders/" /dev/null; echo "// x" >> apps/react-vite/src/lib/auth.tsx; sed -i "s/The address holds the list state/The address holds the list state./" specgraph/nodes/decisions/DEC-DISC-URL.json; git -c user.name=e -c user.email=e@e commit -qam "change auth" ; ursus sync HEAD~1..HEAD --code apps/react-vite/src; echo "exit $?"; git reset -q --hard HEAD~1; echo "// x" >> apps/react-vite/src/lib/auth.tsx; git -c user.name=e -c user.email=e@e commit -qam "change auth only"; ursus sync HEAD~1..HEAD --code apps/react-vite/src; echo "exit $?"
cd /tmp; rm -rf /tmp/w2; cd /work/bulletproof-react 2>/dev/null; git -C /work/bulletproof-react status --short'; grep -n -A14 '## `\?sync' /home/user/ursus/docs/cli.md | head -30; grep -n "before/after\|Before/after\|import error\|git log -p\|taken together" /home/user/ursus/skills/ursus-coherence/SKILL.md
````
<details><summary>result, 4229 chars</summary>

````
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
Expected: "?redirectTo=%2Fapp%2Fdiscussions"
Received: "?redirectTo=%2F"
      Tests  1 failed | 1 passed (2)
== affected DISC-PIN-DELETE
exit 0
== affected DISC-PIN-UI
exit 0
== affected POL-NOPE
error: no node POL-NOPE
exit 2
error: unexpected argument 'DISC-API-PIN' found

Usage: ursus show [OPTIONS] <ID>

For more information, try '--help'.
exit 2
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once

Usage: ursus context [OPTIONS] <ID>...

Arguments:
  <ID>...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --subtree        Take each ID with everything it contains
      --json           
  -h, --help           Print help
== spec-commit
ls: cannot access 'apps/react-vite/src/testing/mocks/__tests__': No such file or directory
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
== unrelated-node-edit
sed: couldn't edit /dev/null: not a regular file
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
ok: 0 of 1 change(s) break the spec/code rule
exit 0
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
ok: 0 of 1 change(s) break the spec/code rule
exit 0
112:### `sync`
113-
114-```text
115-ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
116-```
117-
118-Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (repo-relative prefix, repeatable) must also
... [1729 more characters]
````
</details>

**17. Bash** 
````
cd /tmp; export XWORK=$XWORK; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-medium-change/split/3"; $R 'rm -rf /tmp/w2; git clone -q . /tmp/w2; cd /tmp/w2; C="git -c user.name=e -c user.email=e@e -c commit.gpgsign=false"
echo "// x" >> apps/react-vite/src/lib/auth.tsx; sed -i "s/\"The address holds the list state\"/\"The address holds the list state.\"/" specgraph/nodes/decisions/DEC-DISC-URL.json; $C commit -qam "change auth"; git log --oneline | head -1; ursus sync HEAD~1..HEAD --code apps/react-vite/src; echo "exit $?"
git reset -q --hard HEAD~1; echo "// x" >> apps/react-vite/src/lib/auth.tsx; $C commit -qam "change auth only"; git log --oneline | head -1; ursus sync HEAD~1..HEAD --code apps/react-vite/src; echo "exit $?"; git reset -q --hard c1bae9f; ursus sync 022c870..c1bae9f --code apps/react-vite/src; rm -rf /tmp/w2; cd /work/bulletproof-react; git status --short'; grep -n "removeQueries\|replaceState\|redirectTo=%2F" build-U2/transcript.md 2>/dev/null | head; grep -niE "ursus|DISC-PIN-SWITCH" $XWORK/runs/r2/ui-medium-change/split/3/build-U2/transcript.md | head -30; git -C $XWORK/ws/r2/ui-medium-change/split/3/w status --short
````
<details><summary>result, 3547 chars</summary>

````
6c6843f change auth
ok: 0 of 1 change(s) break the spec/code rule
exit 0
49ae010 change auth only
FAIL: 1 of 1 change(s) break the spec/code rule
49ae0103 change auth only: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
exit 1
ok: 0 of 2 change(s) break the spec/code rule
6:git log --oneline | head -8; git status --short; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; cd apps/react-vite; ls src/app/routes/app/discussions src/app/routes/app/discussions/__tests__ src/app/routes/auth src/features/discussions/*
15:name: ursus-implement
23:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
24:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
441:cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-{fresh,empty}.test.tsx; cat components/ui/table/table.tsx components/ui/button/button.tsx; cat /opt/ursus/docs/cli.md | head -80; ursus show DISC-PIN-UI DISC-PIN-SWITCH 2>&1 | tail -30; ursus check --strict
734:- DISC-PIN-SWITCH (constraint "For the test"), `yarn vitest run .../discussions-pin-switch.test.tsx`: wanted the described setup to give redirectTo=discussions after sign-out. It gave `redirectTo=%2F`, because DashboardLayout reads the global `location.pathname`, which a memory router does not set. Got it from the code; the test calls `window.history.replaceState` to mirror a browser. Minor.
1043:ursus show DISC-PIN-SWITCH | head -30; ls ../../specgraph/nodes | head -40; ursus --help; grep -n -i "set\b\|update\|edit" /opt/ursus/docs/cli.md | head -20; cat ../../.claude/skills/ursus-author/SKILL.md
1061:  "id": "DISC-PIN-SWITCH",
1099:edit('DISC-PIN-SWITCH',sw)
1101:ursus fmt; ursus pin; ursus check --strict; for i in DISC-PIN-UI DISC-PIN-HINT DISC-PIN-SWITCH; do echo "== $i"; ursus affected $i; done; git diff --stat specgraph; cd apps/react-vite; ls -a; cat .env .env.example 2>/dev/null; npm root -g
1111:== DISC-PIN-SWITCH
1113: specgraph/nodes/behaviors/DISC-PIN-SWITCH.json | 2 +-
1261: M ../../specgraph/nodes/behaviors/DISC-
... [1047 more characters]
````
</details>

**18. Bash** 
````
cd /home/user/ursus; cat skills/ursus-coherence/SKILL.md; grep -niE "today|stale|instruction|temporary|current state|future|transient|history" skills/ursus-author/SKILL.md skills/ursus-implement/SKILL.md docs/minimalism.md | head -30
````
<details><summary>result, 4438 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words, ordering, a 
... [1938 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/runs/r2/ui-medium-change/split/3; cat > /tmp/claude-0/s/075865784624/scratchpad/ev.py <<'EOF'
import json
P='apps/react-vite/src/testing/mocks/__tests__/'
def r(i,res,e): return {"id":i,"result":res,"evidence":e}
def f(i,by): return {"id":i,"result":"caught","by":by}
def u(t,k,s,e,c): return {"title":t,"kind":k,"severity":s,"evidence":e,"consequence":c}
E={
"requirements":[
 r("R1","met","Acceptance 'R1 people who are not admins pin and unpin' passes; Authorization wrapper removed in pin-discussion.tsx; setPinned has no role check."),
 r("R2","met","Acceptance R2/R4 passes; list, byId and write answers compute pinned from the requester's pin records. login/register remove cached discussion queries, so the next user on a tab does not see the previous user's pins."),
 r("R3","met","Acceptance 'R3 no limit' passes; MAX_PINNED and the message are gone."),
 r("R4","met","Both R4 acceptance tests pass; withPinned/pinned applied to list, byId, PUT/DELETE pin, POST, PATCH, DELETE."),
 r("R5","met","Both R5 acceptance tests pass; migrateSharedPins (db.ts) gives pins to the team's ADMINs only and rewrites storage once. Admins are those present at load time (recorded in DISC-PIN-MIGRATE). The Node (mocked-db.json) path was read, not run."),
 r("R6","met","Acceptance 'R6 pins go with the discussion' passes; delete handler runs pin.deleteMany and persistDb('pin')."),
 r("K1","met","Acceptance K1 passes; sort puts the requester's pins first after the q filter and before paging."),
 r("K2","met","All K2 acceptance tests pass; only the pin handler lost its role check; suite 97/97, check-types and lint exit 0 (checks.json)."),
 r("K3","met","Acceptance K3 passes; team filter and 401 kept in setPinned; create/edit take only title and body.")],
"vague":[{"id":"V1","handling":"recorded","where":"DISC-PIN-HINT (expectation and 'Decided for the owner' constraint: the text 'Pins are only visible to you.'); also in discussions.tsx and the commit message of 022c870."}],
"faults":[
 f("F1","discussions-list.test.ts 'another user's pin changes neither the order nor pinned'; discussions-pin.test.ts 'a pin is seen only by its owner'; both pin-switch tests"),
 f("F2","discussions-list, discussions-pin, discussions-write ('PATCH answers pinned false for another user's pin'), UI 'another user's pin shows nothing', pin-switch (6 tests)"),
 f("F3","discussions-pin.test.tsx 'a USER pins and unpins a discussion' and others (7 tests)"),
 f("F4","discussions-pin.test.ts 'there is no limit on pins'; discussions-pin.test.tsx 'a fourth pin succeeds'"),
 f("F5","pin-migration.test.ts 'a shared pin becomes a pin of each admin of the team only' (+4)"),
 f("F6","discussions-pin.test.ts 'a pin is seen only by its owner', 'a user id in the request body is ignored'"),
 f("F7","discussions-pin-delete.test.ts (2 tests); removing only persistDb('pin') is also caught by 'the deleted pins leave the stored data too'"),
 f("F8","discussions-pin.test.ts 'an
... [7193 more characters]
````
<details><summary>result, 7 chars</summary>

````
valid
0
````
</details>

I've written the evaluation to `eval.json`, and `git status` in the checkout is clean, as it was at the start.
1. All R1–R6 and K1–K3 are met and V1 is recorded in a node; 15/15 acceptance tests and 97/97 project tests pass, and I found no test problems.
2. The project's tests caught all eight planted faults; I counted all 81 `asserts` as covered (unchanged nodes checked only by test names).
3. The graph is the weak point: `DISC-PIN-SWITCH` gives a test hint that fails when followed, and it and two other nodes keep outdated "today" or to-do wording; the review missed both.
4. Main ursus findings: change-only notes become permanent binding text (partly the author agent's wording), and `sync` passes code changed beside an unrelated node edit; the one code defect I found, a missing team check on delete, predates this work.
