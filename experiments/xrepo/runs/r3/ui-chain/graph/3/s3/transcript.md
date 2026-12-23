# 3 / s3


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -5; git status --short; ls . specgraph .claude/skills /opt/ursus/docs; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; mkdir -p /work/handoff; ursus --help
````
<details><summary>result, 12115 chars</summary>

````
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

specgraph:
graph.json
nodes
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule i
... [9615 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ls specgraph/nodes; ursus stats; ursus check --strict; cd /opt/ursus/docs; cat workflow.md minimalism.md node-types.md edge-types.md
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (33.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/febe6b99-e130-41ad-965a-89c78660f47a/tool-results/bzl0ufzm3.txt

Preview (start and end):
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
[… 31.5KB omitted …]
## Choosing between them

- A feature **contains** its behaviors; a layer **contains** the decisions and policies it groups.
- Behavior B **depends_on** behavior A when B cannot work or be built without A.
- A policy **constrains** the smallest grouping that covers everything it applies to.
- A behavior **implements** the domain or API contract it realises; for example `RECIPES-01` implements `DOM-RECIPE-01` and `API-RECIPES-01` in the layered example graph.
- A behavior may be **verified_by** a policy or pipeline node that checks it (`RECIPES-02` is `verified_by` `POL-PERF-01` in the same graph).
- A new decision **supersedes** the one it replaces, which keeps both in history while only the new one still [propagates](layers.md#several-decisions).

## Checks on `depends_on`

`depends_on` is the one edge type with extra checks:

- **Acyclic.** The first cycle found by depth-first search is reported as `A -> B -> A`, once per graph.
- **Layer rule.** A `layer` must not depend on a `feature`: shared infrastructure may not depend on product features.
- **Foundation rule.** A `foundation` may depend only on `decision`, `policy` or `foundation` nodes (`foundation_depends_invalid`). Upstream `node-types/foundation.md`: "`depends_on` targets must be `decision`, `policy`, or `foundation` only." Upstream's checker only rejects `layer`, `feature` and `behavior`; ursus enforces the documented allowlist.
</persisted-output>
Shell cwd was reset to /work/bulletproof-react
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json | python3 -c 'import json,sys
for n in json.load(sys.stdin)["nodes"]:
    d=json.load(open(n["path"]))
    print("=====",n["id"]); print(json.dumps({k:v for k,v in d.items() if k not in("$schema","id")},separators=(",",":")))'
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (39.5KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/febe6b99-e130-41ad-965a-89c78660f47a/tool-results/b7rnkhahn.txt

Preview (start and end):
===== DISC
{"type":"feature","title":"Find and pin discussions","description":"Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DISC-COUNT"]}}
[… 37.6KB omitted …]
 who is not in the caller's team, its `author` is exactly the former member of DOM-FORMER.","constraints":["Discussions and comments are answered with `author` and never with `authorId`, in reads and writes (decided for the owner: the id is something about the person).","DELETE /users/:userId answers the removed person in the same two fields."],"verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/former-member.test.ts","asserts":["list, discussion, comments and every write answer name the removed person so and do not contain their id","the removal answer has the two fields only","an author in another team is former","a team member is still named, without password"]}],"links":{"implements":["DOM-FORMER"],"depends_on":["DISC-API-LIST"]}}
===== FORMER-UI
{"type":"behavior","title":"The app says Former member after a removal","expectation":"When an author has been removed from the team, the page of their discussion and their comments say `by Former member`.","constraints":["Removing a user drops every cached discussion and comment, so that no loaded answer keeps naming them."],"verification":[{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx","asserts":["discussion and comment say by Former member","removing a user drops cached discussions and comments"]}],"links":{"depends_on":["FORMER-API"]}}
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/febe6b99-e130-41ad-965a-89c78660f47a/tool-results/b7rnkhahn.txt",
 "limit": 40
}
````
<details><summary>result, 23078 chars</summary>

````
1	===== DISC
2	{"type":"feature","title":"Find and pin discussions","description":"Search, sort, linkable list state and pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DISC-COUNT"]}}
3	===== POL-DISC-CODE
4	{"type":"policy","title":"Codebase conventions for apps/react-vite","statement":"All work of this graph is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.","severity":"hard","verification":["cd apps/react-vite && yarn vitest run && yarn check-types && yarn lint"],"links":{"constrains":["DISC","DRAFT","FORM","CLOSE","MEMBER"]}}
5	===== DOM-DISC-LIST
6	{"type":"domain","title":"Discussion list: matching, ordering and paging","statement":"A team's discussion list is defined by a search term q, a sort and a page. It holds what the caller may see: published discussions of the team and the caller's own drafts (DOM-DRAFT); counts include nothing else. Matching: q with leading and trailing whitespace removed; empty means no search; otherwi
... [20578 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/febe6b99-e130-41ad-965a-89c78660f47a/tool-results/b7rnkhahn.txt",
 "offset": 40
}
````
<details><summary>result, 18503 chars</summary>

````
40	{"type":"domain","title":"Draft discussion","statement":"A discussion is a draft or published (`draft: boolean`). Only its creation can make it a draft; publishing is one-way and sets `createdAt` to the moment of publishing. A draft can be edited and deleted like other discussions, and can be neither pinned nor commented on. Until it is published nobody but its author may learn that it exists, admins included: not through its title, not through a number that includes it, not in any other way. To everybody else every request that names it is answered exactly like one that names a discussion which does not exist.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts"],"links":{"constrains":["DRAFT-UI","DRAFT-SIGNOUT","API-DISC-LIST","DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-PIN-UI","DISC-FRESH"]}}
41	===== API-DRAFT
42	{"type":"api_contract","title":"Draft fields and publish endpoint","statement":"POST {API_URL}/discussions takes optional `draft` (boolean, default false; only `true` makes a draft; any other non-boolean is 400 `draft must be a boolean` and creates nothing). PATCH ignores `draft`. PUT {API_URL}/discussions/:discussionId/publish takes no body and returns 200 with the discussion, `draft: false` and `createdAt` set to now; on a published one it succeeds and changes nothing. It answers 401 signed out, 403 for a non-admin, 404 `Discussion not found` for an id the caller cannot see. Every Discussion in every answer has `draft`. GET, PATCH, DELETE, publish, pin, unpin and POST /comments answer 404 `Discussion not found` to an admin for an id the caller cannot see (nonexistent, another team's, or another author's draft); older non-admin refusals (500 on PATCH and DELETE, 403 on pin and publish) come before the lookup, so they do not differ either. For the author, pin answers 400 `You cannot pin a draft`, unpin succeeds and changes nothing, and POST /comments answers 400 `You cannot comment on a draft`. GET /comments for a draft returns an empty page, as for an unknown id.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-draft.test.ts"],"links":{"implements":["DOM-DRAFT"],"constrains":["DRAFT-UI"]}}
43	===== DRAFT-API
44	{"type":"behavior","title":"The mocked API keeps drafts private to their author","expectation":"When a client reads or writes discussions, lists or comments, the mocked API treats drafts as DOM-DRAFT a
... [16003 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git ls-files src e2e | grep -v '^src/components/ui/.*stories' ; cat package.json | head -30
````
<details><summary>result, 7635 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-closed.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-forms.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/former-member-fresh.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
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
src/components/ui/dialog/__tests__/dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx
src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
src/components/ui/dialog/confirmation-dialog/index.ts
src/components/ui/dialog/dialog.tsx
src/components/ui/dialog/index.ts
src/components/ui/drawer/__tests__/drawer.test.tsx
src/components/ui/drawer/drawer.tsx
src/components/ui/drawer/index.ts
src/components/ui/dropdown/dropdown.tsx
src/components/ui/dropdown/index.ts
src/components/ui/form/__tests__/form-drawer.test.tsx
src/components/ui/form/__tests__/form.test.tsx
src/components/ui/form/discard-changes-guard.tsx
src/components/ui/form/error.tsx
src/components/ui/form/field-wrapper.tsx
src/components/ui/form/fo
... [5135 more characters]
````
</details>

I've read the graph and the skills. Now I'm reading the app code: the mocked API, the discussion page and every place that shows a time.


**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/{discussions,comments,users,index}.ts testing/mocks/utils.ts types/api.ts utils/format.ts
````
<details><summary>result, 27601 chars</summary>

````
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
    pinned: Boolean,
    draft: Boolean,
    closed: Boolean,
    createdAt: Date.now,
  },
  comment: {
    id: primaryKey(nanoid),
    body: String,
    authorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
};

export const db = factory(models);

export type Model = keyof typeof models;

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
  // If we are running in a Node.js environment
  if (typeof window === 'undefined') {
    const { writeFile } = await import('fs/promises');
    await writeFile(dbFilePath, data);
  } else {
    // If we are running in a browser environment
    window.localStorage.setItem('msw-db', data);
  }
};

export const persistDb = async (model: Model) => {
  if (process.env.NODE_ENV === 'test') return;
  const data = await loadDb();
  data[model] = db[model].getAll();
  await storeDb(JSON.stringify(data));
};

export const initializeDb = async () => {
  const database = await loadDb();
  Object.entries(db).forEach(([key, model]) => {
    const dataEntres = database[key];
    if (dataEntres) {
      dataEntres?.forEach((entry: Record<string, any>) => {
        model.create(entry);
      });
    }
  });
};

export const resetDb 
... [25101 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; grep -rnE "formatDate|createdAt|toLocale|dayjs|commentCount|draft-|Draft" --include=*.ts* app features components lib utils config | grep -v __tests__; cat components/layouts/dashboard-layout.tsx app/router.tsx config/paths.ts app/routes/app/discussions/{discussion,discussions}.tsx app/routes/app/dashboard.tsx
````
<details><summary>result, 18207 chars</summary>

````
features/comments/components/comments-list.tsx:9:import { formatDate } from '@/utils/format';
features/comments/components/comments-list.tsx:67:                    {formatDate(comment.createdAt)}
features/discussions/api/get-discussions.ts:9:export type ListedDiscussion = Discussion & { commentCount: number };
features/discussions/components/create-discussion.tsx:100:  const isSavingDraft =
features/discussions/components/create-discussion.tsx:123:              isLoading={isSavingDraft}
features/discussions/components/create-discussion.tsx:134:              isLoading={createDiscussionMutation.isPending && !isSavingDraft}
features/discussions/components/discussion-view.tsx:3:import { formatDate } from '@/utils/format';
features/discussions/components/discussion-view.tsx:30:        {formatDate(discussion.createdAt)}
features/discussions/components/discussions-list.tsx:10:import { formatCount, formatDate } from '@/utils/format';
features/discussions/components/discussions-list.tsx:100:                    Draft
features/discussions/components/discussions-list.tsx:119:          field: 'createdAt',
features/discussions/components/discussions-list.tsx:120:          Cell({ entry: { createdAt } }) {
features/discussions/components/discussions-list.tsx:121:            return <span>{formatDate(createdAt)}</span>;
features/discussions/components/discussions-list.tsx:126:          field: 'commentCount',
features/discussions/components/discussions-list.tsx:127:          Cell({ entry: { commentCount } }) {
features/discussions/components/discussions-list.tsx:128:            return <span>{formatCount(commentCount, 'comment')}</span>;
features/users/components/users-list.tsx:3:import { formatDate } from '@/utils/format';
features/users/components/users-list.tsx:46:          field: 'createdAt',
features/users/components/users-list.tsx:47:          Cell({ entry: { createdAt } }) {
features/users/components/users-list.tsx:48:            return <span>{formatDate(createdAt)}</span>;
components/ui/table/table.stories.tsx:13:  createdAt: number;
components/ui/table/table.stories.tsx:25:    createdAt: Date.now(),
components/ui/table/table.stories.tsx:33:    createdAt: Date.now(),
utils/format.ts:1:import { default as dayjs } from 'dayjs';
utils/format.ts:3:export const formatDate = (date: number) =>
utils/format.ts:4:  dayjs(date).format('MMMM D, YYYY h:mm A');
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import
... [15707 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/table/{table,pagination}.tsx features/discussions/api/{get-discussion,get-discussions,delete-discussion,update-discussion}.ts features/discussions/components/{discussion-view,discussions-list,pin-discussion}.tsx features/comments/api/create-comment.ts
````
<details><summary>result, 24365 chars</summary>

````
import { ArchiveX } from 'lucide-react';
import * as React from 'react';

import { BaseEntity } from '@/types/api';
import { cn } from '@/utils/cn';

import { TablePagination, TablePaginationProps } from './pagination';

const TableElement = React.forwardRef<
  HTMLTableElement,
  React.HTMLAttributes<HTMLTableElement>
>(({ className, ...props }, ref) => (
  <div className="relative w-full overflow-auto">
    <table
      ref={ref}
      className={cn('w-full caption-bottom text-sm', className)}
      {...props}
    />
  </div>
));
TableElement.displayName = 'Table';

const TableHeader = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <thead ref={ref} className={cn('[&_tr]:border-b', className)} {...props} />
));
TableHeader.displayName = 'TableHeader';

const TableBody = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tbody
    ref={ref}
    className={cn('[&_tr:last-child]:border-0', className)}
    {...props}
  />
));
TableBody.displayName = 'TableBody';

const TableFooter = React.forwardRef<
  HTMLTableSectionElement,
  React.HTMLAttributes<HTMLTableSectionElement>
>(({ className, ...props }, ref) => (
  <tfoot
    ref={ref}
    className={cn(
      'border-t bg-muted/50 font-medium [&>tr]:last:border-b-0',
      className,
    )}
    {...props}
  />
));
TableFooter.displayName = 'TableFooter';

const TableRow = React.forwardRef<
  HTMLTableRowElement,
  React.HTMLAttributes<HTMLTableRowElement>
>(({ className, ...props }, ref) => (
  <tr
    ref={ref}
    className={cn(
      'border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted',
      className,
    )}
    {...props}
  />
));
TableRow.displayName = 'TableRow';

const TableHead = React.forwardRef<
  HTMLTableCellElement,
  React.ThHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <th
    ref={ref}
    className={cn(
      'h-10 px-2 text-left align-middle font-medium text-muted-foreground [&:has([role=checkbox])]:pr-0 [&>[role=checkbox]]:translate-y-[2px]',
      className,
    )}
    {...props}
  />
));
TableHead.displayName = 'TableHead';

const TableCell = React.forwardRef<
  HTMLTableCellElement,
  React.TdHTMLAttributes<HTMLTableCellElement>
>(({ className, ...props }, ref) => (
  <td
    ref={ref}
    className={cn(
      'p-2 align-middle [&:has([role=checkbox])]:pr-0 [&>[role
... [21865 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/test-utils.tsx testing/data-generators.ts testing/setup-tests.ts testing/mocks/handlers/__tests__/discussions-close.test.ts app/routes/app/discussions/__tests__/discussions-closed.test.tsx lib/api-client.ts lib/auth.tsx lib/react-query.ts; cat ../vite.config.ts
````
<details><summary>result, 23860 chars</summary>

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
... [21360 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .eslintrc.cjs | sed -n 25,110p; grep -rnE "formatDate|[0-9]{4} [0-9]|AM|PM|Activity|Mute" e2e src --include=*.ts* -w | head
````
<details><summary>result, 4476 chars</summary>

````
      env: {
        browser: true,
        node: true,
        es6: true,
      },
      extends: [
        'eslint:recommended',
        'plugin:import/errors',
        'plugin:import/warnings',
        'plugin:import/typescript',
        'plugin:@typescript-eslint/recommended',
        'plugin:react/recommended',
        'plugin:react-hooks/recommended',
        'plugin:jsx-a11y/recommended',
        'plugin:prettier/recommended',
        'plugin:testing-library/react',
        'plugin:jest-dom/recommended',
        'plugin:tailwindcss/recommended',
        'plugin:vitest/legacy-recommended',
      ],
      rules: {
        'import/no-restricted-paths': [
          'error',
          {
            zones: [
              // disables cross-feature imports:
              // eg. src/features/discussions should not import from src/features/comments, etc.
              {
                target: './src/features/auth',
                from: './src/features',
                except: ['./auth'],
              },
              {
                target: './src/features/comments',
                from: './src/features',
                except: ['./comments'],
              },
              {
                target: './src/features/discussions',
                from: './src/features',
                except: ['./discussions'],
              },
              {
                target: './src/features/teams',
                from: './src/features',
                except: ['./teams'],
              },
              {
                target: './src/features/users',
                from: './src/features',
                except: ['./users'],
              },
              // enforce unidirectional codebase:

              // e.g. src/app can import from src/features but not the other way around
              {
                target: './src/features',
                from: './src/app',
              },

              // e.g src/features and src/app can import from these shared modules but not the other way around
              {
                target: [
                  './src/components',
                  './src/hooks',
                  './src/lib',
                  './src/types',
                  './src/utils',
                ],
                from: ['./src/features', './src/app'],
              },
            ],
          },
        ],
        'import/no-cycle': 'error',
        'linebreak-style': ['error', 'unix'],
        'react/prop-types': 'off',
        'i
... [1976 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/impl.py <<'EOF'
import re
def sub(f,a,b,c=1):
    s=open(f).read()
    n=s.count(a)
    assert n==c or (c==0 and n>0), (f,a,n)
    open(f,'w').write(s.replace(a,b))

f='testing/mocks/db.ts'
sub(f,"""    discussionId: String,
    createdAt: Date.now,
  },
};""","""    discussionId: String,
    createdAt: Date.now,
  },
  activity: {
    id: primaryKey(nanoid),
    type: String,
    actorId: String,
    discussionId: String,
    createdAt: Date.now,
  },
  // one per person and discussion they have muted
  mute: {
    id: primaryKey(nanoid),
    userId: String,
    discussionId: String,
  },
};""")

f='testing/mocks/utils.ts'
sub(f,"import { db } from './db';","""import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';""")
open(f,'a').write("""
// which discussions the user does not want to hear of. Everything that points
// out what is new leaves these out
export function findMutedIds(userId: string | undefined) {
  return new Set(
    db.mute
      .findMany({ where: { userId: { equals: userId } } })
      .map((mute) => mute.discussionId),
  );
}

// how every answer sends a discussion: `muted` is the caller's own
export function toDiscussionAnswer<
  T extends { id: string; authorId: string },
>(discussion: T, user: { id?: string; teamId?: string } | null | undefined) {
  return {
    ...withAuthor(discussion, user?.teamId),
    muted: findMutedIds(user?.id).has(discussion.id),
  };
}

// to be called by everything that somebody does in a discussion. A draft is its
// author's secret, so nothing is noted before it is published
export async function recordActivity(
  type: ActivityType,
  discussion: { id: string; draft: boolean },
  actorId: string | undefined,
) {
  if (discussion.draft) return;
  db.activity.create({ type, actorId, discussionId: discussion.id });
  await persistDb('activity');
}

export const parsePage = (value: string | null) =>
  value && /^\\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
""")

f='testing/mocks/handlers/discussions.ts'
sub(f,"""const parsePage = (value: string | null) =>
  value && /^\\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;

""","")
sub(f,"""  withAuthor,
  DISCUSSION_CLOSED,
} from '../utils';""","""  toDiscussionAnswer,
  recordActivity,
  parsePage,
  DISCUSSION_CLOSED,
} from '../utils';""")
s=open(f).read()
s=s.replace("withAuthor(discussion, user.teamId)","toDiscussionAnswer(discussion, user)")
s=s.replace("withAuthor(discussion, user?.teamId)","toDiscussionAnswer(discussion, user)")
s=s.replace("withAuthor(result!, user.teamId)","toDiscussionAnswer(result!, user)")
s=s.replace("withAuthor(result!, user?.teamId)","toDiscussionAnswer(result!, user)")
s=s.replace("withAuthor(result, user?.teamId)","toDiscussionAnswer(result, user)")
assert 'withAuthor(' not in s
open(f,'w').write(s)

# pin
sub(f,"""    const result = db.discussion.update({ where, data: { pinned } });
    await persistDb('
... [18116 more characters]
````
<details><summary>result, 283 chars</summary>

````
51:              // eg. src/features/discussions should not import from src/features/comments, etc.
63:                target: './src/features/discussions',
65:                except: ['./discussions'],
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.58s.
````
</details>

Types check. Next, the ESLint zone for the new feature, then the tests.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='.eslintrc.cjs'
s=open(f).read()
a="""            zones: [
              // disables cross-feature imports:
              // eg. src/features/discussions should not import from src/features/comments, etc.
              {
"""
assert a in s
s=s.replace(a,a+"""                target: './src/features/activity',
                from: './src/features',
                except: ['./activity'],
              },
              {
""")
open(f,'w').write(s)
EOF
mkdir -p src/utils/__tests__ src/components/ui/time/__tests__ src/app/routes/app/__tests__
cat > src/utils/__tests__/format.test.ts <<'EOF'
import { formatDate } from '../format';

const at = (...parts: [number, number, number, number?, number?]) =>
  new Date(...parts).getTime();

const now = at(2026, 2, 5, 9, 30);

test.each([
  ['earlier today', at(2026, 2, 5, 0, 0), 'Today, 00:00'],
  ['later today', at(2026, 2, 5, 14, 5), 'Today, 14:05'],
  ['the last minute of yesterday', at(2026, 2, 4, 23, 59), 'Yesterday, 23:59'],
  ['the first minute of yesterday', at(2026, 2, 4, 0, 0), 'Yesterday, 00:00'],
  ['the day before', at(2026, 2, 3, 14, 5), '3 Mar 2026, 14:05'],
  ['the same day a year ago', at(2025, 2, 5, 9, 5), '5 Mar 2025, 09:05'],
  ['a later day', at(2026, 2, 6, 14, 5), '6 Mar 2026, 14:05'],
])('%s', (_, date, text) => {
  expect(formatDate(date, now)).toBe(text);
});

test('yesterday reaches over a month and a year', () => {
  expect(formatDate(at(2025, 11, 31, 14, 5), at(2026, 0, 1, 0, 1))).toBe(
    'Yesterday, 14:05',
  );
});
EOF
cat > src/components/ui/time/__tests__/time.test.tsx <<'EOF'
import { act, render, screen } from '@testing-library/react';

import { Time } from '../time';

afterEach(() => {
  vi.useRealTimers();
});

test('a page left open moves on at each midnight', () => {
  vi.useFakeTimers();
  vi.setSystemTime(new Date(2026, 2, 3, 23, 0));
  render(<Time value={new Date(2026, 2, 3, 14, 5).getTime()} />);
  expect(screen.getByText('Today, 14:05')).toBeInTheDocument();

  act(() => {
    vi.advanceTimersByTime(60 * 60 * 1000);
  });
  expect(screen.getByText('Yesterday, 14:05')).toBeInTheDocument();

  act(() => {
    vi.advanceTimersByTime(24 * 60 * 60 * 1000);
  });
  expect(screen.getByText('3 Mar 2026, 14:05')).toBeInTheDocument();
});
EOF
cat > src/testing/mocks/handlers/__tests__/activity.test.ts <<'EOF'
import { env } from '@/config/env';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

import { db } from '../../db';

const send = async (method: string, path: string, body?: object) => {
  const response = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: response.status, body: await response.json() };
};

const activity = async (query = '') =>
  (await send('GET', `/activity${query}`)).body;

const types = async () =>
  (await activity()).data.map((entry: any) => entry.type);

const setUp = async () => 
... [16296 more characters]
````
<details><summary>result, 5362 chars</summary>

````
        [36m</h1>[39m
      [36m</div>[39m
      [36m<div[39m
        [33mclass[39m=[32m"mx-auto max-w-7xl px-4 py-6 sm:px-6 md:px-8"[39m
      [36m>[39m
        [36m<div[39m
          [33mclass[39m=[32m"flex flex-wrap items-end justify-between gap-4"[39m
        [36m>[39m
          [36m<div[39m
            [33mclass[39m=[32m"flex flex-wrap items-end gap-4"[39m
          [36m>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[39m
                [33mfor[39m=[32m"discussions-search"[39m
              [36m>[39m
                [0mSearch discussions[0m
              [36m</label>[39m
              [36m<input[39m
                [33mclass[39m=[32m"h-9 rounded-md border border-input bg-white px-3 py-1 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"[39m
                [33mid[39m=[32m"discussions-search"[39m
                [33mtype[39m=[32m"search"[39m
                [33mvalue[39m=[32m""[39m
              [36m/>[39m
            [36m</div>[39m
            [36m<div[39m
              [33mclass[39m=[32m"flex flex-col gap-1"[39m
            [36m>[39m
              [36m<label[39m
                [33mclass[39m=[32m"text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"[39m
                [33mfor[39m=[32m"discussions-sort"[39m
              [36m>[39m
                [0mSort by[0m
              [36m</label>[39m
              [36m<select[39m
                [33mclass[39m=[32m"h-9 rounded-md border border-input bg-white px-3 py-1 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"[39m
                [33mid[39m=[32m"discussions-sort"[39m
              [36m>[39m
      ...
 ❯ waitForWrapper node_modules/@testing-library/dom/dist/wait-for.js:163:27
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:86:33
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx:58:30
     56|     await waitFor(() => expect(drawer).not.toBeInTheDocument());
     57| 
     58|     const row = await screen.findByRole(
       |                              ^
     59|       'row',
     60|       {

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[6/7]⎯

 Test Files  4 
... [2862 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; npx eslint src --fix --ignore-path .gitignore; yarn vitest run 2>&1 | grep -E "✓|✗|×|FAIL|Error:|Unable|Expected|Received|Tests |Test Files" | grep -v "✓" | head -60
````
<details><summary>result, 3037 chars</summary>

````
   × the entries of a deleted discussion go, others stay 893ms
   × signed out is 401 207ms
   × a closed one can be muted; unseen ones cannot; signed out is 401 1305ms
   × signed out cannot mute 217ms
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useLocation() may be used only in the context of a <Router> component.
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useLocation() may be used only in the context of a <Router> component.
React Router caught the following error during render Error: useLocation() may be used only in the context of a <Router> component.
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useLocation() may be used only in the context of a <Router> component.
Error: Uncaught [Error: useLocation() may be used only in the context of a <Router> component.]
    at performUnitOfWork (/work/bulletproof-react/apps/react-vite/node_modules/react-dom/cjs/react-dom.development.js:26599:12) Error: useLocation() may be used only in the context of a <Router> component.
React Router caught the following error during render Error: useLocation() may be used only in the context of a <Router> component.
   × the navigation leads a USER to /app/activity 4011ms
     → Unable to find role="link" and name "Activity"
   × the navigation leads a ADMIN to /app/activity 4012ms
     → Unable to find role="link" and name "Activity"
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 6 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > the navigation leads a USER to /app/activity
 FAIL  src/app/routes/app/__tests__/activity.test.tsx > the navigation leads a ADMIN to /app/activity
TestingLibraryElementError: Unable to find role="link" and name "Activity"
 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > the entries of a deleted discussion go, others stay
AssertionError: expected 14 to be 1 // Object.is equality
- Expected
+ Received
 FAIL  src/testing/mocks/handlers/__tests__/activity.test.ts > signed out is 401
AssertionError: e
... [537 more characters]
````
</details>

Two causes, both in my tests: the mock DB and cookies carry over between tests in one file, and `react-router/dom` loads a second router copy under Vitest.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
T='src/testing/mocks/handlers/__tests__/'
f=T+'activity.test.ts'
sub(f,"expect(db.activity.count()).toBe(1);","""const left = (discussionId: string) =>
    db.activity.count({ where: { discussionId: { equals: discussionId } } });
  expect([left(gone), left(stays)]).toEqual([0, 1]);""")
sub(f,"test('signed out is 401', async () => {\n","test('signed out is 401', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
f2=T+'discussions-mute.test.ts'
sub(f2,"test('signed out cannot mute', async () => {\n","test('signed out cannot mute', async () => {\n  Cookies.remove(AUTH_COOKIE);\n")
sub(f2,"expect(db.mute.count()).toBe(0);","expect(mutes(loud)).toBe(0);")
sub(f2,"expect(db.mute.count()).toBe(1);","expect(mutes(loud)).toBe(1);")
sub(f2,"const heard = async","const mutes = (discussionId: string) =>\n  db.mute.count({ where: { discussionId: { equals: discussionId } } });\n\nconst heard = async")
for g in (f,f2):
    sub(g,"import { env } from '@/config/env';","import Cookies from 'js-cookie';\n\nimport { env } from '@/config/env';")
    sub(g,"import { db } from '../../db';","import { db } from '../../db';\nimport { AUTH_COOKIE } from '../../utils';")
sub('src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx',"expect(db.mute.count()).toBe(0);","expect(db.mute.count({ where: { userId: { equals: user.id } } })).toBe(0);")
f='src/app/routes/app/__tests__/activity.test.tsx'
sub(f,"const setUp = async","""// under Vitest `react-router/dom` would load a second copy of the router
vi.mock('react-router/dom', () => import('react-router'));

const setUp = async""")
EOF
npx eslint src --fix --ignore-path .gitignore; yarn vitest run 2>&1 | grep -E "✗|×|FAIL|Error:|Unable|Expected|Received|Tests |Test Files" | head -30; yarn check-types | tail -3; yarn lint | tail -8
````
<details><summary>result, 210 chars</summary>

````
 Test Files  37 passed (37)
      Tests  159 passed (159)
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 9.36s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 23.35s.
````
</details>

All 159 tests, the type check and lint pass. The time format still needs a test at each place that shows a time, so I'm adding that.


**16. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > src/app/routes/app/__tests__/times.test.tsx <<'EOF'
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
} from '@/testing/test-utils';

import { default as DiscussionRoute } from '../discussions/discussion';
import { default as DiscussionsRoute } from '../discussions/discussions';
import { default as UsersRoute } from '../users';

// written out, not made with formatDate
const old = new Date(2026, 2, 3, 14, 5).getTime();
const text = '3 Mar 2026, 14:05';

const setUp = async () => {
  const user = await createUser({ role: 'ADMIN', createdAt: old });
  const { id } = await createDiscussion({
    teamId: user.teamId,
    authorId: user.id,
    createdAt: old,
  });
  return { user, id };
};

test('the discussion list shows the time so', async () => {
  const { user } = await setUp();
  await renderApp(<DiscussionsRoute />, { user });
  expect(await screen.findByText(text)).toBeInTheDocument();
});

test('a discussion and its comments show their times so', async () => {
  const { user, id } = await setUp();
  const yesterday = new Date();
  yesterday.setDate(yesterday.getDate() - 1);
  yesterday.setHours(14, 5, 0, 0);
  db.comment.create({
    body: 'Yes',
    authorId: user.id,
    discussionId: id,
    createdAt: yesterday.getTime(),
  });
  await renderApp(<DiscussionRoute />, {
    user,
    path: '/app/discussions/:discussionId',
    url: `/app/discussions/${id}`,
  });

  expect(await screen.findByText(text)).toBeInTheDocument();
  expect(await screen.findByText('Yesterday, 14:05')).toBeInTheDocument();
});

test('the users list shows the time so', async () => {
  const { user } = await setUp();
  await renderApp(<UsersRoute />, { user });
  expect(await screen.findByText(text)).toBeInTheDocument();
});
EOF
npx eslint src --fix --ignore-path .gitignore; yarn vitest run src/app/routes/app/__tests__ 2>&1 | grep -E "×|Error:|Unable|Tests |Test Files" | head; cat playwright.config.ts e2e/tests/smoke.spec.ts | head -90; ls .env* ; cat .env; cat .gitignore
````
<details><summary>result, 3387 chars</summary>

````
 Test Files  2 passed (2)
      Tests  9 passed (9)
import { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 * See https://playwright.dev/docs/test-configuration.
 */
export default defineConfig({
  testDir: './e2e',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: 'html',
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    /* Base URL to use in actions like `await page.goto('/')`. */
    // baseURL: 'http://127.0.0.1:3000',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    trace: 'on-first-retry',
  },

  /* Configure projects for major browsers */
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    {
      name: 'chromium',
      testMatch: /.*\.spec\.ts/,
      use: {
        ...devices['Desktop Chrome'],
        storageState: 'e2e/.auth/user.json',
      },
      dependencies: ['setup'],
    },
  ],

  /* Run your local dev server before starting the tests */
  webServer: {
    command: `yarn dev --port ${PORT}`,
    timeout: 10 * 1000,
    port: PORT,
    reuseExistingServer: !process.env.CI,
  },
});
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
  await page.getByRole('button', { name: 'Submit' }).c
... [887 more characters]
````
</details>

Unit and integration tests pass. I'll also run the repo's e2e smoke test in real Chromium, plus a throwaway check of Mute and Activity.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > e2e/tests/zz-tmp.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';

test('tmp', async ({ page }) => {
  await page.goto('/app/discussions');
  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').fill('Summer party');
  await page.getByLabel('Body').fill('b');
  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
  await page.getByRole('link', { name: 'Activity' }).first().click();
  await expect(page.getByRole('list', { name: 'Activity' })).toContainText(
    'created Summer party',
  );
  await page.screenshot({ path: '/tmp/activity.png' });
  await page.getByRole('link', { name: 'Summer party' }).first().click();
  await page.getByRole('button', { name: 'Mute', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: 'Unmute' })).toBeVisible();
  await page.getByRole('link', { name: 'Activity' }).first().click();
  await expect(page.getByText('No Entries Found')).toBeVisible();
});
EOF
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  workers: 1,
  use: { ...base.use, baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...base.webServer, timeout: 60000 },
};
EOF
timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -40
````
<details><summary>result, 691 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 4 tests using 1 worker

[1A[2K[1/4] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/4] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/4] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[4/4] [chromium] › e2e/tests/zz-tmp.spec.ts:3:1 › tmp
[1A[2K  4 passed (45.4s)
Done in 46.03s.
````
</details>

All four e2e tests pass, including the existing smoke test. I'll look at the screenshot, then remove the temporary files.


**18. Read** 
````
{
 "file_path": "/tmp/activity.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; rm -rf e2e/tests/zz-tmp.spec.ts pw.tmp.config.ts e2e/.auth test-results playwright-report; git status --short; ursus new --help
````
<details><summary>result, 2096 chars</summary>

````
 M .eslintrc.cjs
 M src/app/router.tsx
 M src/components/layouts/dashboard-layout.tsx
 M src/config/paths.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/users/components/users-list.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/index.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
?? src/app/routes/app/__tests__/
?? src/app/routes/app/activity.tsx
?? src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
?? src/components/ui/time/
?? src/features/activity/
?? src/features/discussions/api/mute-discussion.ts
?? src/features/discussions/components/mute-discussion.tsx
?? src/testing/mocks/handlers/__tests__/activity.test.ts
?? src/testing/mocks/handlers/__tests__/discussions-mute.test.ts
?? src/testing/mocks/handlers/activity.ts
?? src/utils/__tests__/
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
````
</details>

The app works in the browser. Now the graph: a new feature for activity and muting, three app-wide policies (completeness, muting, times), and updates to the existing nodes this changes.


**20. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/graph.sh <<'EOF'
set -e
V='cd apps/react-vite && yarn vitest run'
H=src/testing/mocks/handlers/__tests__
R=src/app/routes/app
ursus new feature ACT --title "Activity and muting" --description "What happened in the team's discussions on one page of apps/react-vite, and muting a discussion, including the mocked API."

ursus new domain DOM-ACT --parent ACT --title "Activity entry" \
 --statement "An activity entry says who did what in which discussion and when. Its types are discussion_created, discussion_edited, discussion_closed, discussion_reopened, discussion_pinned, discussion_unpinned, comment_added and comment_deleted. The actor is the person who made the request, also when a comment somebody else wrote is deleted. A draft has no entries: publishing it, like creating a published discussion, is discussion_created by its author, and what was done to it before is never listed. A request that is refused or changes nothing (closing a closed one, saving title and body as they were, a member deleting somebody else's comment) makes no entry. Deleting a discussion removes all its entries. Changes made before entries were recorded are not listed. Muting is a personal setting and not an entry. Decided for the owner: pin and unpin are entries; drafts and requests without effect are not." \
 --verification "$V $H/activity.test.ts" --assert "each type is recorded with its actor" --assert "nothing for drafts and for requests without effect" --assert "deleting a discussion removes its entries only"

ursus new api_contract API-ACT --parent ACT --title "GET /activity" \
 --statement "GET {API_URL}/activity takes an optional page (positive integer, anything else means 1). 200 body: \`{ data: { id, type, actorName, discussionId, discussionTitle, createdAt }[], meta: { page, total, totalPages } }\`. It holds the entries (DOM-ACT) of the discussions of the caller's team that the caller has not muted, newest first (of two with the same createdAt the later made leads), 20 per page; total and totalPages count only these, and a page past the end has empty data. actorName is first and last name as they are now (\`Former member\`, DOM-FORMER) and discussionTitle is the current title. 401 when signed out." \
 --verification "$V $H/activity.test.ts" --assert "the fields, order, 20 per page and meta" --assert "own team only, 401 signed out, former member"

ursus new behavior ACT-API --parent ACT --title "The mocked API records and lists what is done in discussions" \
 --expectation "When a signed-in user changes something in a discussion, the mocked API records the entry of DOM-ACT, and GET /activity lists it as API-ACT says." \
 --verification "$V $H/activity.test.ts" --assert "every type appears, newest first, with actorName and current title" --assert "no entry for a draft, a refusal or a request without effect" --assert "a published draft appears as discussion_created" --assert "a deleted discussion's entries are removed, others s
... [7651 more characters]
````
<details><summary>result, 437 chars</summary>

````
formatted nodes/api_contracts/API-DISC-LIST.json
formatted nodes/behaviors/CLOSE-UI.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
[redundant_edge] DRAFT-API: DRAFT-API depends_on DISC-API-LIST is implied via DISC-API-PIN
[redundant_edge] ACT-API: ACT-API depends_on DRAFT-API is implied via CLOSE-API
[redundant_edge] ACT-API: ACT-API depends_on DISC-API-PIN is implied via CLOSE-API
3 finding(s)
components: 1 (largest 51 node(s))
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react; ursus unlink ACT-API depends_on DRAFT-API; ursus unlink ACT-API depends_on DISC-API-PIN; ursus fmt; ursus check --strict; ursus lint; git add -N . ; ursus affected --since HEAD; ursus context ACT-API MUTE-API ACT-UI | head -80
````
<details><summary>result, 9938 chars</summary>

````
unlinked
unlinked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
[redundant_edge] DRAFT-API: DRAFT-API depends_on DISC-API-LIST is implied via DISC-API-PIN
1 finding(s)
components: 1 (largest 51 node(s))
Changed: POL-DISC-CODE, API-DISC-LIST, DOM-DRAFT, POL-NOTIFY, DOM-CLOSED, CLOSE-UI, POL-CONFIRM, POL-COUNT, DOM-FORMER, ACT, DOM-ACT, API-ACT, ACT-API, ACT-UI, DOM-MUTE, API-MUTE, MUTE-API, MUTE-UI, POL-ACTIVITY, POL-MUTE, POL-TIME

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST
API-DRAFT	Draft fields and publish endpoint	via DOM-DRAFT
DRAFT-API	The mocked API keeps drafts private to their author	via DOM-DRAFT
API-CLOSE	Close and reopen endpoints, and what a closed discussion refuses	via DOM-CLOSED
CLOSE-API	The mocked API keeps a closed discussion unchanged	via DOM-CLOSED
FORMER-API	Answers name former members without anything else	via DOM-FORMER

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions for apps/react-vite	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DRAFT, FORM, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY, CLOSE, API-CLOSE, CLOSE-API, DISC-COUNT, MEMBER, FORMER-API, FORMER-UI
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-PIN-UI, DISC-FRESH
DOM-DRAFT	Draft discussion	binds DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-PIN-UI, DISC-FRESH, DRAFT-UI, DRAFT-SIGNOUT
POL-NOTIFY	No new success notifications	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, DISC-FRESH, DRAFT, FORM, API-DRAFT, DRAFT-API, DRAFT-UI, DRAFT-SIGNOUT, FORM-DISCARD, FORM-MOCK-STAY, CLOSE, API-CLOSE, CLOSE-API, DISC-COUNT, MEMBER, FORMER-API, FORMER-UI
DOM-CLOSED	Closed discussion	binds API-CLOSE, CLOSE-API
POL-CONFIRM	What cannot be taken back asks first	binds DISC, DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-API-WRITE, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-PIN-UI, D
... [7438 more characters]
````
</details>

Two follow-ups. POL-MUTE says "today", which the authoring skill forbids. The implement skill also asks me to break each stated property and see a test fail.


**22. Bash** 
````
cd /work/bulletproof-react; sed -i 's/(today the activity; likewise any/(the activity, and likewise any/' specgraph/nodes/policies/POL-MUTE.json; ursus fmt >/dev/null; ursus check --strict; cd apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/'
A=H+'activity.ts'; D=H+'discussions.ts'; C=H+'comments.ts'; U='src/testing/mocks/utils.ts'
T='activity discussions-mute'
M=[
(A,'PAGE_SIZE = 20','PAGE_SIZE = 19',T),
(A,' && !muted.has(discussion.id)','',T),
(A,'where: { teamId: { equals: user?.teamId } } })','where: {} })',T),
(A,'.sort((a, b) => b.createdAt - a.createdAt)','',T),
(U,'.findMany({ where: { userId: { equals: userId } } })','.getAll()',T),
(U,'if (discussion.draft) return;','',T),
(C,'if (result) {','if (true) {',T),
(D,'result!.title !== discussion.title ||','true ||',T),
(D,'db.activity.deleteMany(ofDiscussion);','',T),
(D,'db.mute.deleteMany(ofDiscussion);','',T),
(D,'        userId: { equals: user!.id },\n','',T),
(D,'if (muted && !db.mute.findFirst(own))','if (muted)',T),
('src/features/activity/api/get-activity.ts','gcTime: 0,','',"routes/app/__tests__/activity"),
('src/features/activity/components/activity-list.tsx','if (lastPage) {','if (false) {',"routes/app/__tests__/activity"),
('src/components/ui/time/time.tsx','() => setNow(Date.now()),','() => {},','time'),
('src/utils/format.ts',"subtract(1, 'day')","subtract(2, 'day')",'format times'),
]
for f,a,b,t in M:
    s=open(f).read()
    if a not in s: print('MISSING',f,a); continue
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run(['yarn','vitest','run',*t.split()],capture_output=True,timeout=200)
        print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:50]),flush=True)
    finally:
        open(f,'w').write(s)
EOF
python3 -I /tmp/mut.py; git diff --stat | tail -3
````
<details><summary>result, 1048 chars</summary>

````
ok: 0 error(s), 0 warning(s)
caught activity.ts 'PAGE_SIZE = 20'
caught activity.ts ' && !muted.has(discussion.id)'
caught activity.ts 'where: { teamId: { equals: user?.teamId } } })'
caught activity.ts '.sort((a, b) => b.createdAt - a.createdAt)'
caught utils.ts '.findMany({ where: { userId: { equals: userId } } '
caught utils.ts 'if (discussion.draft) return;'
caught comments.ts 'if (result) {'
caught discussions.ts 'result!.title !== discussion.title ||'
caught discussions.ts 'db.activity.deleteMany(ofDiscussion);'
caught discussions.ts 'db.mute.deleteMany(ofDiscussion);'
caught discussions.ts '        userId: { equals: user!.id },\n'
SURVIVED discussions.ts 'if (muted && !db.mute.findFirst(own))'
caught get-activity.ts 'gcTime: 0,'
caught activity-list.tsx 'if (lastPage) {'
caught time.tsx '() => setNow(Date.now()),'
caught format.ts "subtract(1, 'day')"
 specgraph/nodes/policies/POL-NOTIFY.json           |   3 +-
 specgraph/nodes/policies/POL-TIME.json             |  28 +++
 52 files changed, 1525 insertions(+), 36 deletions(-)
````
</details>

The one surviving change (`muted &&` creating duplicate mute rows) has no visible effect, but I'll pin it with an assertion. Then the work log, the final checks and the commit.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
f='src/testing/mocks/handlers/__tests__/discussions-mute.test.ts'
s=open(f).read(); a="  expect(await heard()).toEqual({ titles: ['Other'], total: 1 });\n"
assert a in s; open(f,'w').write(s.replace(a,"  expect(mutes(loud)).toBe(1);\n"+a,1))
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Vitest: rendering the real `AppRouter` failed with "useLocation() may be used only in the context of a <Router>": `react-router/dom` loads a second copy of the router. Wanted to render the app router as is. Mocked `react-router/dom` with `react-router` in that one test file.
- (minor) Test setup: the mock DB models and the auth cookie carry over between tests of one file (`resetDb` clears localStorage only), so global counts and "signed out" tests failed at first. Filtered counts by id and removed the cookie in those tests; left the setup alone.
- (minor) Request vs. graph, guessed: the listed activity types leave out pin and unpin, though the request says "whatever anybody does". Added `discussion_pinned` / `discussion_unpinned`.
- (minor) Request vs. graph, guessed: "complete" conflicts with draft secrecy (DOM-DRAFT). Drafts record nothing; publishing records `discussion_created`.
- (minor) "Anywhere else where the app points out what is new": the app has no such other place. Wrote it as a binding policy (POL-MUTE) rather than inventing one.
- (minor) `ursus affected --since HEAD` after linking three new policies lists nearly every node under "bound by a changed rule", which says little about what to reread. Read the "built on a change" list and checked the rest by the test suite.
- (minor) `ursus lint` reports one redundant_edge on DRAFT-API that predates this change. Left it.
EOF
cd /work/bulletproof-react/apps/react-vite && yarn vitest run 2>&1 | grep -E "×|Tests |Test Files"; yarn check-types | tail -2; yarn lint | tail -4; cd ../..; ursus check --strict; ursus fmt --check; git add -A; git status --short | grep -v -E "src/|specgraph/"
git commit -q -F - <<'EOF'
feat(react-vite): activity page, muting discussions, friendlier times

- Activity at /app/activity and GET /activity: what was done in the team's
  discussions, newest first, 20 per page.
- Mute and Unmute per person (PUT/DELETE /discussions/:id/mute); every
  discussion answer has `muted`.
- Every shown time reads Today, Yesterday or `3 Mar 2026, 14:05`.

Open decisions:
- pin and unpin are activity (discussion_pinned/unpinned); alternative: only the six listed types (DOM-ACT)
- drafts record nothing, publishing is discussion_created; alternative: show authors their draft edits (DOM-ACT)
- requests that change nothing make no entry; alternative: list every save (DOM-ACT)
- entries show the current title and actor name; alternative: keep them as they were (API-ACT)
- unmuting brings back the entries made while muted; alternative: keep them hidden (DOM-MUTE)
- drafts and closed discussions can be muted; alternative: publish
... [258 more characters]
````
<details><summary>result, 478 chars</summary>

````
 Test Files  38 passed (38)
      Tests  162 passed (162)
$ tsc --project tsconfig.json --pretty --noEmit
Done in 4.33s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 10.55s.
ok: 0 error(s), 0 warning(s)
M  apps/react-vite/.eslintrc.cjs
 specgraph/nodes/policies/POL-NOTIFY.json           |   3 +-
 specgraph/nodes/policies/POL-TIME.json             |  28 +++
 52 files changed, 1526 insertions(+), 36 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

The Activity page, Mute/Unmute and the new time format are built in `apps/react-vite`, including the mocked API, and the spec graph describes them. It's all in one commit.

**What you get**
- **Activity:** it's in the navigation for everyone at `/app/activity`, newest first, 20 per page. Entries of deleted discussions are removed.
- **Muting:** each person mutes for themselves on the discussion page. A muted discussion stays in the list but disappears from that person's activity. The app has nowhere else that points out what's new, so I made it a rule in the graph for anything added later.
- **Times:** every shown time now reads `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`, and updates at midnight on a page left open.

**What I decided for you**
- **Pin and unpin** show up in the activity, as two types you didn't list, because you asked for whatever anybody does.
- **Drafts** record nothing, so nobody else learns they exist. Publishing shows as "created".
- **Actions that change nothing**, such as saving an unedited discussion or closing a closed one, make no entry.
- **Titles and names** in entries are the current ones. Someone removed from the team shows as "Former member".
- **Unmuting** brings back the entries made while muted. Drafts and closed discussions can be muted too.
- **No live updating:** the Activity page loads fresh on each visit, but doesn't change while you're looking at it.

**Checks**
- **Tests:** all 162 pass, and the type check and lint are clean.
- **Graph:** `ursus check --strict`, `fmt --check` and `sync` pass. `ursus lint` still reports one redundant link that was there before.
- **Browser:** the existing end-to-end tests and a temporary Activity/Mute test passed in Chromium (4 of 4). I ran these before adding the last few unit tests and assertions, which don't touch app code.
- **Tests catch breakage:** I broke 16 behaviours on purpose and the tests caught 15. The other had no visible effect (a duplicate stored mute), and I added an assertion for it without re-running that break.

**Something I noticed but didn't change:** `POST /comments` in the mocked API copies the whole request body into the new comment. A client could therefore set another person's `authorId` or a false `createdAt`. The activity still names the real caller, but the comment itself wouldn't, so it's worth a small follow-up fix.

The work log is in `/work/handoff/worklog.md`.
