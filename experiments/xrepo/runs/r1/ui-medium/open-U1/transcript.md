# ui-medium / open-U1


**1. Bash** 
````
git log --oneline | head -5 && git status && cat .claude/skills/ursus-implement/SKILL.md && ls /opt/ursus/docs specgraph specgraph/nodes /work/handoff; cat /work/handoff/worklog.md
````
<details><summary>result (error), 3112 chars</summary>

````
Exit code 1
5bb0b76 Spec: find and pin discussions
16dece4 Initial commit
On branch main
nothing to commit, working tree clean
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
3. **Implement** only what the node and its constraints say. A need the graph does not cover (an edge case, a dependency versus own code, an error behaviour) is a decision for a person: stop and ask, or propose a node via `ursus-author`. Re-read reuse and dependency policies before writing your own code.
4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`), or a check that passes without your change is weak (docs `minimalism.md`); strengthen it and say so. Before committing, run the before/after check on every verification you wrote or extended: put the source files back to the base revision (keep the new tests), run it, see it fail, restore. A node you edit whose existing `verification` is weak (a grep on literals, a filter selecting someone else's test) gets a real one in the same change; never extend a weak verification.
5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: none`; if a person was asked, record their answer in a node instead. The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it
... [612 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && ls src/testing src/testing/mocks src/testing/mocks/handlers && cat src/testing/mocks/handlers/discussions.ts src/testing/mocks/db.ts src/testing/mocks/utils.ts src/types/api.ts src/testing/test-utils.tsx src/testing/data-generators.ts src/testing/setup-tests.ts
````
<details><summary>result, 16295 chars</summary>

````
src/testing:
data-generators.ts
mocks
setup-tests.ts
test-utils.tsx

src/testing/mocks:
browser.ts
db.ts
handlers
index.ts
server.ts
utils.ts

src/testing/mocks/handlers:
auth.ts
comments.ts
discussions.ts
index.ts
teams.ts
users.ts
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  sanitizeUser,
  networkDelay,
} from '../utils';

type DiscussionBody = {
  title: string;
  body: string;
};

export const discussionsHandlers = [
  http.get(`${env.API_URL}/discussions`, async ({ cookies, request }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      const url = new URL(request.url);

      const page = Number(url.searchParams.get('page') || 1);

      const total = db.discussion.count({
        where: {
          teamId: {
            equals: user?.teamId,
          },
        },
      });

      const totalPages = Math.ceil(total / 10);

      const result = db.discussion
        .findMany({
          where: {
            teamId: {
              equals: user?.teamId,
            },
          },
          take: 10,
          skip: 10 * (page - 1),
        })
        .map(({ authorId, ...discussion }) => {
          const author = db.user.findFirst({
            where: {
              id: {
                equals: authorId,
              },
            },
          });
          return {
            ...discussion,
            author: author ? sanitizeUser(author) : {},
          };
        });
      return HttpResponse.json({
        data: result,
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

  http.get(
    `${env.API_URL}/discussions/:discussionId`,
    async ({ params, cookies }) => {
      await networkDelay();

      try {
        const { user, error } = requireAuth(cookies);
        if (error) {
          return HttpResponse.json({ message: error }, { status: 401 });
        }
        const discussionId = params.discussionId as string;
        const discussion = db.discussion.findFirst({
          where: {
            id: {
              equals: discussionId,
            },
            teamId: {
  
... [13795 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react && cat specgraph/graph.json; cat specgraph/nodes/*/*.md; cat /opt/ursus/docs/workflow.md; cat apps/react-vite/package.json apps/react-vite/vite.config.ts apps/react-vite/mock-server.ts; ls apps/react-vite apps/react-vite/src/features/discussions/{api,components}; find apps/react-vite/src -path '*__tests__*'
````
<details><summary>result, 16526 chars</summary>

````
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
      "expectedType": "behavior"
    },
    {
      "id": "DISC-SORT",
      "path": "nodes/behaviors/DISC-SORT.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINKS",
      "path": "nodes/behaviors/DISC-LINKS.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-LINK-LOGIN",
      "path": "nodes/behaviors/DISC-LINK-LOGIN.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-PIN-UI",
      "path": "nodes/behaviors/DISC-PIN-UI.json",
      "expectedType": "behavior"
    },
    {
      "id": "DISC-FRESH",
      "path": "nodes/behaviors/DISC-FRESH.json",
      "expectedType": "behavior"
    }
  ]
}
cat: 'specgraph/nodes/*/*.md': No such file or directory
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents re
... [14026 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat node_modules/@mswjs/data/package.json | grep '"version"'; ls node_modules/@mswjs/data/lib/query node_modules/@mswjs/data/lib/model; cat node_modules/@mswjs/data/lib/model/updateEntity.js node_modules/@mswjs/data/lib/model/createModel.js; grep -rn "Discussion\b" src --include=*.ts* | grep -v "import\|useDiscussion\|getDiscussion" | head -30; ursus check --strict
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
  "version": "0.16.1",
node_modules/@mswjs/data/lib/model:
createModel.d.ts
createModel.js
defineRelationalProperties.d.ts
defineRelationalProperties.js
generateGraphQLHandlers.d.ts
generateGraphQLHandlers.js
generateRestHandlers.d.ts
generateRestHandlers.js
getDefinition.d.ts
getDefinition.js
parseModelDefinition.d.ts
parseModelDefinition.js
updateEntity.d.ts
updateEntity.js

node_modules/@mswjs/data/lib/query:
compileQuery.d.ts
compileQuery.js
executeQuery.d.ts
executeQuery.js
getComparatorsForValue.d.ts
getComparatorsForValue.js
paginateResults.d.ts
paginateResults.js
queryTypes.d.ts
queryTypes.js
sortResults.d.ts
sortResults.js
"use strict";
var __values = (this && this.__values) || function(o) {
    var s = typeof Symbol === "function" && Symbol.iterator, m = s && o[s], i = 0;
    if (m) return m.call(o);
    if (o && typeof o.length === "number") return {
        next: function () {
            if (o && i >= o.length) o = void 0;
            return { value: o && o[i++], done: !o };
        }
    };
    throw new TypeError(s ? "Object is not iterable." : "Symbol.iterator is not defined.");
};
var __read = (this && this.__read) || function (o, n) {
    var m = typeof Symbol === "function" && o[Symbol.iterator];
    if (!m) return o;
    var i = m.call(o), r, ar = [], e;
    try {
        while ((n === void 0 || n-- > 0) && !(r = i.next()).done) ar.push(r.value);
    }
    catch (error) { e = { error: error }; }
    finally {
        try {
            if (r && !r.done && (m = i["return"])) m.call(i);
        }
        finally { if (e) throw e.error; }
    }
    return ar;
};
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
exports.__esModule = true;
exports.updateEntity = void 0;
var debug_1 = require("debug");
var get_1 = __importDefault(require("lodash/get"));
var set_1 = __importDefault(require("lodash/set"));
var outvariant_1 = require("outvariant");
var Relation_1 = require("../relations/Relation");
var glossary_1 = require("../glossary");
var isObject_1 = require("../utils/isObject");
var inheritInternalProperties_1 = require("../utils/inheritInternalProperties");
var nullable_1 = require("../nullable");
var spread_1 = require("../utils/spread");
var getDefinition_1 = require("./getDefinition");
var log = debug_1.debug('updateEntity');
/**
 * Update an entity with the given next data.
 */
function updateEntity(entity, data, definition) {
    log('
... [7539 more characters]
````
</details>

**5. Bash** 
````
for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done; ursus check --strict; cd apps/react-vite; cat node_modules/@mswjs/data/lib/query/executeQuery.js | sed -n '30,200p'; cat node_modules/@mswjs/data/lib/query/paginateResults.js; cat src/features/discussions/api/get-discussions.ts src/features/discussions/components/discussions-list.tsx src/testing/mocks/server.ts src/config/env.ts src/lib/api-client.ts; cat .env* __mocks__/zustand.ts | head -60; cat src/app/routes/app/discussions/__tests__/discussions.test.tsx
````
<details><summary>result, 1797 chars</summary>

````
<persisted-output>
Output too large (36.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/3acd7418-07a0-4b76-9ce8-9de687fab6be/tool-results/bzue12j1k.txt

Preview (first 2KB):
=== specgraph/nodes/api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
  ],
  "links": {
    "constrains": [
      "DISC-API-LIST",
      "DISC-SEARCH",
      "DISC-EMPTY",
      "DISC-SORT",
      "DISC-LINKS",
      "DISC-FRESH",
      "DISC-PIN-UI",
      "DISC-API-PIN",
      "DISC-API-WRITE"
    ],
    "implements": [
      "DOM-DISC-LIST"
    ]
  }
}
=== specgraph/nodes/api_contracts/API-DISC-PIN.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-PIN",
  "type": "api_contract",
  "title": "Pin and unpin endpoints",
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/3acd7418-07a0-4b76-9ce8-9de687fab6be/tool-results/bzue12j1k.txt"
}
````
<details><summary>result, 40488 chars</summary>

````
1	=== specgraph/nodes/api_contracts/API-DISC-LIST.json
2	{
3	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
4	  "id": "API-DISC-LIST",
5	  "type": "api_contract",
6	  "title": "GET /discussions with search, sort and page",
7	  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
8	  "verification": [
9	    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-list.test.ts"
10	  ],
11	  "links": {
12	    "constrains": [
13	      "DISC-API-LIST",
14	      "DISC-SEARCH",
15	      "DISC-EMPTY",
16	      "DISC-SORT",
17	      "DISC-LINKS",
18	      "DISC-FRESH",
19	      "DISC-PIN-UI",
20	      "DISC-API-PIN",
21	      "DISC-API-WRITE"
22	    ],
23	    "implements": [
24	      "DOM-DISC-LIST"
25	    ]
26	  }
27	}
28	=== specgraph/nodes/api_contracts/API-DISC-PIN.json
29	{
30	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
31	  "id": "API-DISC-PIN",
32	  "type": "api_contract",
33	  "title": "Pin and unpin endpoints",
34	  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
35	  "verificatio
... [37988 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# Worklog U1

- [minor, tool] `ursus check --strict` run from apps/react-vite (where POL-DISC-CODE says all work is) failed with "not a specgraph: expected graph.json here or in specgraph/". It does not search parent directories; I wanted it to. Reran from the repo root.
- [API-DISC-PIN] "200 with the updated discussion" does not give the response shape (bare record as PATCH returns, or `{ data }` with `author` as GET returns). Source: code. Returned the bare record, like PATCH.
- [API-DISC-PIN] No `message` text given for 403 (or 401). Source: own assumption for 403 (`Forbidden`); 401 from code (`Unauthorized` from requireAuth). The text is shown to users in the error notification.
- [API-DISC-PIN] Order of 403 and 404 not stated (non-admin + other team's id). Source: own reading of "403 for a signed-in non-admin". Role is checked first, so 403.
- [DOM-DISC-LIST] "title ascending, ignoring case" does not say which collation (code units or locale-aware, accents). Source: own assumption. Used `localeCompare` with `sensitivity: 'accent'`; matching uses `toLowerCase`.
- [DOM-DISC-LIST] No order given for equal createdAt under newest/oldest. Source: nowhere. Left to the database order.
- [DISC-API-WRITE] "take only title and body" does not mention that @mswjs/data writes `undefined` over a field on update, so a title-only PATCH must not pass `body: undefined`. Source: library code. Only keys present in the request are passed.
EOF
cd /work/bulletproof-react/apps/react-vite && python3 - <<'EOF'
p='src/testing/mocks/handlers/discussions.ts'
s=open(p).read()

s=s.replace("""type DiscussionBody = {
  title: string;
  body: string;
};
""", """type DiscussionBody = {
  title: string;
  body: string;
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
  value && /^\\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

// only these fields may be set by clients, anything else (e.g. pinned) is ignored
const pickWritableFields = ({ title, body }: DiscussionBody) => ({
  ...(title !== undefined && { title }),
  ...(body !== undefined && { body }),
});

const findAuthor = (authorId: string) => {
  const author = db.user.findFirst({
    where: {
      id: {
        equals: authorId,
      },
    },
  });
  return author ? sanitizeUser(author) : {};
};

const setPinned = async (
  cookies: Recor
... [15326 more characters]
````
<details><summary>result, 2521 chars</summary>

````
 ✓ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests) 5685ms
   ✓ cuts the newest-first list into pages of 10 with meta 1718ms
   ✓ searches all titles, ignoring case and surrounding spaces 1045ms
   ✓ sorts by newest, oldest and title 1036ms
   ✓ puts matching pinned discussions first, in the chosen sort 1053ms
   ✓ never returns another team's discussions 415ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 1010ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 263ms
 ✓ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test) 2442ms
   ✓ should create, render and delete discussions 2441ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 805ms
   ✓ a created discussion is unpinned even if the request says otherwise 335ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 281ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 547ms
   ✓ should handle basic drawer flow 546ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 78ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 274ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 33ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 1531ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 1530ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 52ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 890ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 888ms

 Test Files  15 passed (15)
      Tests  37 passed (37)
   Start at  12:06:10
   Duration  22.68s (transform 1.30s, setup 14.05s, collect 13.51s, tests 21.91s, environment 8.11s, prepare 1.81s)

Done in 23.16s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 9.78s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 22.44s.
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   src/testing/mocks/db.ts
	modified:   src/testing/mocks/handlers/discussions.ts
	modified:   src/types/api.ts

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	src/testing/mocks/handlers/__tests__/

no changes added to commit (use "git add" an
... [21 more characters]
````
</details>

The code and tests are written; tests, type check and lint pass. Now I'm confirming the new tests fail without the change, then I'll commit.


**8. Bash** 
````
git stash push -q -- src/testing/mocks/db.ts src/testing/mocks/handlers/discussions.ts src/types/api.ts && yarn vitest run src/testing/mocks/handlers 2>&1 | grep -E "✓|✗|×|❯ src|Test Files|Tests " | head -40; git stash pop -q; git status --short; cd ../.. && ursus check --strict && for n in DISC-API-LIST DISC-API-PIN DISC-API-WRITE; do ursus affected $n; done
````
<details><summary>result, 3212 chars</summary>

````
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts  (6 tests | 6 failed) 226ms
   × an admin pins and unpins, and GET reflects it 115ms
   × refuses a fourth pin but allows re-pinning 15ms
   × unpinning or deleting a pinned discussion frees its place 25ms
   × another team's pins do not count and its discussions are 404 31ms
   × a non-admin gets 403 for both methods 26ms
   × a signed-out client gets 401 for both methods 13ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests | 3 failed) 789ms
   × a created discussion is unpinned even if the request says otherwise 292ms
   × an edit cannot pin a discussion 270ms
   × editing the title of a pinned discussion keeps it pinned 224ms
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts  (7 tests | 7 failed) 1884ms
   × cuts the newest-first list into pages of 10 with meta 296ms
   × searches all titles, ignoring case and surrounding spaces 253ms
   × treats the term literally, not as a pattern 247ms
   × sorts by newest, oldest and title 216ms
   × orders equal titles, ignoring case, newest first 227ms
   × puts matching pinned discussions first, in the chosen sort 216ms
   × never returns another team's discussions 428ms
⎯⎯⎯⎯⎯⎯ Failed Tests 16 ⎯⎯⎯⎯⎯⎯⎯
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:49:42
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:69:31
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:91:37
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:101:26
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:122:43
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:132:40
 ❯ src/testing/mocks/handlers/__tests__/discussions-list.test.ts:160:52
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:47:10
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:75:10
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:91:3
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:109:11
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:127:10
 ❯ src/testing/mocks/handlers/__tests__/discussions-pin.test.ts:140:10
 ❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts:50:28
 ❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts:63:20
 ❯ src/testing/mocks/handlers/__tests__/discussions-write.test.ts:74:27
 Test Files  3 failed (3)
      Tests  16 failed (16)
 M src/testing/mocks/db.ts
 M src/tes
... [712 more characters]
````
</details>

**9. Bash** 
````
git add apps/react-vite && git commit -q -F - <<'EOF'
Add search, sort, paging and pinning to the discussions mock API

GET /discussions takes q, sort and page. PUT and DELETE
/discussions/:id/pin change the pinned state (admin only, at most 3 per
team). Create and edit take only title and body from the request.

Open decisions:
- Pin/unpin success returns the bare record like PATCH; alternative `{ data }` with author like GET (API-DISC-PIN).
- A non-admin gets 403 `Forbidden`; alternative `Unauthorized` as requireAdmin says (API-DISC-PIN).
- Role is checked before the lookup, so a non-admin gets 403 for another team's id; alternative 404 (API-DISC-PIN).
- Titles are compared with localeCompare, sensitivity accent; alternative code-unit order of lowercased titles (DOM-DISC-LIST).
- Equal createdAt under newest/oldest keeps database order; alternative a secondary key (DOM-DISC-LIST).

Spec: DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE
EOF
git status --short; git log --stat -1 | tail -10
````
<details><summary>result, 613 chars</summary>

````

 apps/react-vite/src/testing/mocks/db.ts            |   1 +
 .../handlers/__tests__/discussions-list.test.ts    | 161 +++++++++++++++++++
 .../handlers/__tests__/discussions-pin.test.ts     | 144 +++++++++++++++++
 .../handlers/__tests__/discussions-write.test.ts   |  79 +++++++++
 .../src/testing/mocks/handlers/discussions.ts      | 177 ++++++++++++++++-----
 apps/react-vite/src/types/api.ts                   |   1 +
 6 files changed, 525 insertions(+), 38 deletions(-)
````
</details>

The mock API now searches, sorts and pages the discussion list, has pin and unpin endpoints, and ignores `pinned` on create and edit. It's all in one commit.

**What I built** (in `apps/react-vite`)
- **List:** `GET /discussions` takes `q`, `sort` and `page`, with pinned discussions first and `meta` counting all matches.
- **Pinning:** `PUT` and `DELETE /discussions/:id/pin` are admin-only, with a limit of 3 per team.
- **Create and edit:** only `title` and `body` are taken from the request.
- **Data:** `pinned` is added to the database model and the `Discussion` type.
- **Tests:** 16 new tests in three files under `src/testing/mocks/handlers/__tests__/`.

**Checks**
- `yarn vitest run`: 37 of 37 tests passed, including the existing ones.
- `yarn check-types` and `yarn lint`: both passed.
- With the source changes removed, all 16 new tests failed.
- `ursus check --strict`: 0 errors, 0 warnings.
- I did not run the Playwright smoke test. No UI code changed, but the list now shows newest first instead of oldest first.

**Graph nodes changed:** none.

**Spec:** I know of no part I didn't follow. Where it was silent, I made these choices, also listed under `Open decisions:` in the commit message:
- A successful pin or unpin returns the bare discussion record, as edit does.
- A non-admin gets 403 `Forbidden`, even for another team's discussion.
- Titles are compared with `localeCompare`, ignoring case but not accents.
- Discussions with the same creation time keep database order.

**Outside this unit:** the existing `DELETE /discussions/:id` handler doesn't check the team, so an admin can delete another team's discussion if they have its id. I left it unchanged; it's worth a separate fix.

The spec gaps and one minor tool problem are logged in `/work/handoff/worklog.md`.
