# 1 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git status; git log --oneline|head -5; ls . specgraph apps/react-vite .claude/skills /work/handoff /opt/ursus/docs; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 10522 chars</summary>

````
On branch main
nothing to commit, working tree clean
64497a9 Add comment answers and comment reports
092afa4 Add team activity, muting and Today/Yesterday times
7d15602 Close discussions, ask before irreversible actions, name former members
cfdbbeb Add private drafts and ask before discarding form input
151e12d Initial commit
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
tsconfig.json
vite-env.d.ts
vite.config.ts
yarn.lock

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
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for ever
... [8022 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; ls nodes; ursus --help; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 20495 chars</summary>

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
    },
    {
      "id": "DOM-DISC-DRAFT",
      "path": "nodes/domains/DOM-DISC-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id": "API-DISC-DRAFT",
      "path": "nodes/api_contracts/API-DISC-DRAFT.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DISC-API-DRAFT",
      "path": "nodes/behaviors/DISC-API-DRAFT.js
... [17995 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in */*.json; do echo "== $f"; jq -c 'del(."$schema",.metadata)' $f; done
````
<details><summary>result, 2109 chars</summary>

````
<persisted-output>
Output too large (57.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b36fac70-8e40-433c-a171-68326b041ed0/tool-results/bqu3m82i7.txt

Preview (first 2KB):
== api_contracts/API-ACT-LIST.json
{"id":"API-ACT-LIST","type":"api_contract","title":"GET /activity","statement":"GET {API_URL}/activity?page=1: 200 `{ data: [{ id, type, actorName, discussionId, discussionTitle, createdAt }], meta: { page, total, totalPages } }` for the entries (POL-ACT-RECORD) of the discussions of the caller's team that the caller has not muted, the caller's own deeds included, newest first (equal createdAt: the one recorded later first), 20 per page. page is a positive integer, anything else means 1; past the end `data` is empty with the true totals. `actorName` is first and last name, `Former member` for who is not in the team. `discussionTitle` is the title as it is now. 401 signed out.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts"]}
== api_contracts/API-DISC-ANSWER.json
{"id":"API-DISC-ANSWER","type":"api_contract","title":"Answer endpoints","statement":"`PUT {API_URL}/comments/:id/answer` marks the comment and unmarks any other of its discussion; `DELETE` on the same URL unmarks that comment and no other; no body; 200 with the comment. Repeating changes nothing. Refusals, in this order: 401 signed out; 404 `Comment not found` when there is no such comment in a discussion visible to the caller; 403 for who is neither an admin nor the person who started the discussion; 409 `Discussion is closed`. Every comment in an answer of GET /comments has `isAnswer` (false by default, so stored mock data loads unmarked). GET /comments gives the answer first on page 1 and the other comments in their order after it, across pages. Every answer that holds a discussion has `answered: boolean`.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts"],"links":{"implements":["DOM-DISC-ANSWER"]}}
== api_contracts/API-DISC-CLOSE.json
...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/b36fac70-8e40-433c-a171-68326b041ed0/tool-results/bqu3m82i7.txt",
 "allow_large": true
}
````
<details><summary>result, 58954 chars</summary>

````
1	== api_contracts/API-ACT-LIST.json
2	{"id":"API-ACT-LIST","type":"api_contract","title":"GET /activity","statement":"GET {API_URL}/activity?page=1: 200 `{ data: [{ id, type, actorName, discussionId, discussionTitle, createdAt }], meta: { page, total, totalPages } }` for the entries (POL-ACT-RECORD) of the discussions of the caller's team that the caller has not muted, the caller's own deeds included, newest first (equal createdAt: the one recorded later first), 20 per page. page is a positive integer, anything else means 1; past the end `data` is empty with the true totals. `actorName` is first and last name, `Former member` for who is not in the team. `discussionTitle` is the title as it is now. 401 signed out.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts"]}
3	== api_contracts/API-DISC-ANSWER.json
4	{"id":"API-DISC-ANSWER","type":"api_contract","title":"Answer endpoints","statement":"`PUT {API_URL}/comments/:id/answer` marks the comment and unmarks any other of its discussion; `DELETE` on the same URL unmarks that comment and no other; no body; 200 with the comment. Repeating changes nothing. Refusals, in this order: 401 signed out; 404 `Comment not found` when there is no such comment in a discussion visible to the caller; 403 for who is neither an admin nor the person who started the discussion; 409 `Discussion is closed`. Every comment in an answer of GET /comments has `isAnswer` (false by default, so stored mock data loads unmarked). GET /comments gives the answer first on page 1 and the other comments in their order after it, across pages. Every answer that holds a discussion has `answered: boolean`.","verification":["cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts"],"links":{"implements":["DOM-DISC-ANSWER"]}}
5	== api_contracts/API-DISC-CLOSE.json
6	{"id":"API-DISC-CLOSE","type":"api_contract","title":"Close and reopen endpoints","statement":"`PUT {API_URL}/discussions/:discussionId/close` closes and `DELETE` on the same URL reopens; no body; 200 with the discussion. Closing a closed one and reopening an open one succeed and change nothing. Refusals: 401 signed out; 403 non-admin; 404 `Discussion not found` when not visible to the caller (API-DISC-DRAFT); 400 `You cannot close a draft`. Every answer that holds a discussion has `closed` (false by default, so stored mock data loads as open); no request body can set it. While a discussion is cl
... [56454 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; find src -type f | sort; cat src/app/routes/app/dashboard.tsx src/app/router.tsx src/config/paths.ts
````
<details><summary>result, 17521 chars</summary>

````
{
  "name": "bulletproof-react-vite",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build --base=/",
    "preview": "vite preview",
    "test": "vitest",
    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
    "prepare": "husky",
    "lint": "eslint src --ignore-path .gitignore",
    "check-types": "tsc --project tsconfig.json --pretty --noEmit",
    "generate": "plop",
    "storybook": "storybook dev -p 6006",
    "build-storybook": "storybook build",
    "run-mock-server": "vite-node mock-server.ts | pino-pretty -c"
  },
  "dependencies": {
    "@hookform/resolvers": "^3.3.4",
    "@ngneat/falso": "^7.2.0",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-icons": "^1.3.0",
    "@radix-ui/react-label": "^2.0.2",
    "@radix-ui/react-slot": "^1.0.2",
    "@radix-ui/react-switch": "^1.0.3",
    "@tanstack/react-query": "^5.32.0",
    "@tanstack/react-query-devtools": "^5.32.0",
    "axios": "^1.6.8",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.1",
    "dayjs": "^1.11.11",
    "dompurify": "^3.1.1",
    "eslint-plugin-check-file": "^2.8.0",
    "lucide-react": "^0.378.0",
    "marked": "^12.0.2",
    "nanoid": "^5.0.7",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "react-error-boundary": "^4.0.13",
    "react-helmet-async": "^2.0.4",
    "react-hook-form": "^7.51.3",
    "react-query-auth": "^2.4.3",
    "react-router": "^7.0.2",
    "tailwind-merge": "^2.3.0",
    "tailwindcss-animate": "^1.0.7",
    "zod": "^3.23.4",
    "zustand": "^4.5.2"
  },
  "devDependencies": {
    "@eslint/eslintrc": "^3.0.2",
    "@mswjs/data": "^0.16.1",
    "@mswjs/http-middleware": "^0.10.1",
    "@playwright/test": "^1.49.1",
    "@storybook/addon-a11y": "^8.0.10",
    "@storybook/addon-actions": "^8.0.9",
    "@storybook/addon-essentials": "^8.0.9",
    "@storybook/addon-links": "^8.0.9",
    "@storybook/node-logger": "^8.0.9",
    "@storybook/react": "^8.0.9",
    "@storybook/react-vite": "^8.0.9",
    "@tailwindcss/typography": "^0.5.13",
    "@testing-library/jest-dom": "^6.4.2",
    "@testing-library/react": "^15.0.5",
    "@testing-library/user-event": "^14.5.2",
    "@types/cors": "^2.8.17",
    "@types/dompurify": "^3.0.5",
    "@types/js-cookie": "^3.0.6",
    "@types/marked": "^6.0.0",
    "@types/node": "^20.12.7",
    "@types/react": "^18.3.1",
    "@types/react-dom":
... [15021 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{activity,comments,teams,index}.ts testing/mocks/utils.ts testing/mocks/db.ts; cat testing/test-utils.tsx types/api.ts utils/format.ts lib/api-client.ts lib/react-query.ts
````
<details><summary>result, 25811 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  isVisibleTo,
  mutedDiscussionIds,
  networkDelay,
  parsePage,
  requireAuth,
  toPerson,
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

      const muted = mutedDiscussionIds(user?.id);
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter((d) => isVisibleTo(d, user) && !muted.has(d.id))
          .map((d) => [d.id, d]),
      );

      // reversed first: of two in the same millisecond the later one leads
      const entries = db.activity
        .getAll()
        .filter((entry) => discussions.has(entry.discussionId))
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = entries
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const { firstName, lastName } = toPerson(actorId, user?.teamId);
          return {
            id,
            type,
            actorName: `${firstName} ${lastName}`,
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

import { db, persistDb } from '../db';
import {
  deleteReportsOfComments,
  discussionClosed,
  findVisibleDiscussion,
  networkDelay,
  recordActivity,
  requireAuth,
  toPerson,
} from '../utils';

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
 
... [23311 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/components/create-comment.tsx features/comments/api/create-comment.ts features/comments/api/delete-comment.ts components/ui/form/{form-drawer,form,textarea,field-wrapper,discard-dialog,unsaved-input,dirty-context}.ts* app/routes/app/discussions/discussion.tsx app/routes/app/root.tsx components/layouts/content-layout.tsx
````
<details><summary>result, 20053 chars</summary>

````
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
};

export const CreateComment = ({ discussionId }: CreateCommentProps) => {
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

type UseCreateCo
... [17553 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/{discussions,users,auth}.ts; cat app/routes/app/discussions/__tests__/discussion-report.test.tsx app/routes/app/__tests__/activity.test.tsx features/activity/api/get-activity.ts features/discussions/api/delete-discussion.ts features/discussions/api/publish-discussion.ts; cat ../e2e/tests/smoke.spec.ts ../playwright.config.ts
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/b36fac70-8e40-433c-a171-68326b041ed0/tool-results/bj2eygqa7.txt

Preview (first 2KB):
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db, persistDb } from '../db';
import {
  requireAuth,
  requireAdmin,
  networkDelay,
  discussionClosed,
  toPerson,
  isVisibleTo,
  findVisibleDiscussion,
  deleteReportsOfComments,
  isAnswered,
  mutedDiscussionIds,
  parsePage,
  recordActivity,
  withState,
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

const notFound = () =>
  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });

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
...
</persisted-output>
````
</details>

Reading the existing mock API, forms and tests before I design the home page.


**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/b36fac70-8e40-433c-a171-68326b041ed0/tool-results/bj2eygqa7.txt"
}
````
<details><summary>result, 39799 chars</summary>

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
10	  discussionClosed,
11	  toPerson,
12	  isVisibleTo,
13	  findVisibleDiscussion,
14	  deleteReportsOfComments,
15	  isAnswered,
16	  mutedDiscussionIds,
17	  parsePage,
18	  recordActivity,
19	  withState,
20	} from '../utils';
21	
22	type DiscussionBody = {
23	  title: string;
24	  body: string;
25	  draft?: boolean;
26	};
27	
28	const PAGE_SIZE = 10;
29	const MAX_PINNED = 3;
30	
31	type ListedDiscussion = {
32	  title: string;
33	  createdAt: number;
34	  pinned: boolean;
35	};
36	
37	const newestFirst = (a: ListedDiscussion, b: ListedDiscussion) =>
38	  b.createdAt - a.createdAt;
39	
40	const compareBySort = (sort: string | null) => {
41	  if (sort === 'oldest') {
42	    return (a: ListedDiscussion, b: ListedDiscussion) =>
43	      a.createdAt - b.createdAt;
44	  }
45	  if (sort === 'title') {
46	    return (a: ListedDiscussion, b: ListedDiscussion) =>
47	      a.title.localeCompare(b.title, undefined, { sensitivity: 'accent' }) ||
48	      newestFirst(a, b);
49	  }
50	  return newestFirst;
51	};
52	
53	const notFound = () =>
54	  HttpResponse.json({ message: 'Discussion not found' }, { status: 404 });
55	
56	// only these fields may be set by clients, anything else (e.g. pinned) is ignored
57	const pickWritableFields = ({ title, body }: DiscussionBody) => ({
58	  ...(title !== undefined && { title }),
59	  ...(body !== undefined && { body }),
60	});
61	
62	const setPinned = async (
63	  cookies: Record<string, string>,
64	  discussionId: string,
65	  pinned: boolean,
66	) => {
67	  await networkDelay();
68	
69	  try {
70	    const { user, error } = requireAuth(cookies);
71	    if (error) {
72	      return HttpResponse.json({ message: error }, { status: 401 });
73	    }
74	    if (user?.role !== 'ADMIN') {
75	      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });
76	    }
77	    const where = {
78	      id: {
79	        equals: discussionId,
80	      },
81	      teamId: {
82	        equals: user.teamId,
83	      },
84	    };
85	    const discussion = findVisibleDiscussion(discussionId, user);
86	    if (!discussion) {
87	      return notFound();
88	    }
89	    if (pinned && discussion.draft) {
90	      return HttpResponse.json(
91	        { message: 'You cannot pin a draft' },
92	        { status: 400 },
93	      );
94	    }
95	    if (disc
... [37299 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/data-generators.ts components/ui/notifications/notifications-store.ts features/comments/components/comments.tsx app/provider.tsx; cat ../.eslintrc.cjs | sed -n 20,120p; cat ../vite.config.ts
````
<details><summary>result, 8900 chars</summary>

````
import {
  randCompanyName,
  randUserName,
  randEmail,
  randParagraph,
  randUuid,
  randPassword,
  randCatchPhrase,
} from '@ngneat/falso';

const generateUser = () => ({
  id: randUuid() + Math.random(),
  firstName: randUserName({ withAccents: false }),
  lastName: randUserName({ withAccents: false }),
  email: randEmail(),
  password: randPassword(),
  teamId: randUuid(),
  teamName: randCompanyName(),
  role: 'ADMIN',
  bio: randParagraph(),
  createdAt: Date.now(),
});

export const createUser = <T extends Partial<ReturnType<typeof generateUser>>>(
  overrides?: T,
) => {
  return { ...generateUser(), ...overrides };
};

const generateTeam = () => ({
  id: randUuid(),
  name: randCompanyName(),
  description: randParagraph(),
  createdAt: Date.now(),
});

export const createTeam = <T extends Partial<ReturnType<typeof generateTeam>>>(
  overrides?: T,
) => {
  return { ...generateTeam(), ...overrides };
};

const generateDiscussion = () => ({
  id: randUuid(),
  title: randCatchPhrase(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createDiscussion = <
  T extends Partial<ReturnType<typeof generateDiscussion>>,
>(
  overrides?: T & {
    authorId?: string;
    teamId?: string;
  },
) => {
  return { ...generateDiscussion(), ...overrides };
};

const generateComment = () => ({
  id: randUuid(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createComment = <
  T extends Partial<ReturnType<typeof generateComment>>,
>(
  overrides?: T & {
    authorId?: string;
    discussionId?: string;
  },
) => {
  return { ...generateComment(), ...overrides };
};
import { nanoid } from 'nanoid';
import { create } from 'zustand';

export type Notification = {
  id: string;
  type: 'info' | 'warning' | 'success' | 'error';
  title: string;
  message?: string;
};

type NotificationsStore = {
  notifications: Notification[];
  addNotification: (notification: Omit<Notification, 'id'>) => void;
  dismissNotification: (id: string) => void;
};

export const useNotifications = create<NotificationsStore>((set) => ({
  notifications: [],
  addNotification: (notification) =>
    set((state) => ({
      notifications: [
        ...state.notifications,
        { id: nanoid(), ...notification },
      ],
    })),
  dismissNotification: (id) =>
    set((state) => ({
      notifications: state.notifications.filter(
        (notification) => notification.id !== id,
      ),
    })),
}));
import { Comment } from '@/types/api';

import { C
... [6400 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; sed -n 1,75p src/testing/mocks/handlers/__tests__/reports.test.ts; cat src/testing/setup-tests.ts src/components/ui/form/index.ts; cat .eslintrc.cjs | sed -n 1,20p; ls e2e e2e/*; cat ../../.gitignore .gitignore .prettierrc 2>/dev/null
````
<details><summary>result, 4215 chars</summary>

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

const request = async (method: string, path: string, body?: object) => {
  const res = await fetch(`${env.API_URL}${path}`, {
    method,
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
};

const setup = async () => {
  const admin = await createUser({
    role: 'ADMIN',
    firstName: 'Ada',
    lastName: 'Min',
  });
  const author = await createUser({
    role: 'USER',
    teamId: admin.teamId,
    firstName: 'Cam',
    lastName: 'Writer',
  });
  const reporter = await createUser({
    role: 'USER',
    teamId: admin.teamId,
    firstName: 'Ren',
    lastName: 'Porter',
  });
  const stranger = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    teamId: admin.teamId,
    authorId: admin.id,
  });
  const comment = () =>
    db.comment.create({ discussionId: id, authorId: author.id, body: 'rude' })
      .id;
  return { admin, author, reporter, stranger, id, comment };
};

const report = (commentId: unknown, reason: unknown = 'Insult') =>
  request('POST', '/reports', { commentId, reason } as object);

const reportsOf = (commentId: string) =>
  db.report.count({ where: { commentId: { equals: commentId } } });

const listed = async () => (await request('GET', '/reports')).body.data;

test('an admin of the team reads a report and marks it done', async () => {
  const { admin, author, reporter, id, comment } = await setup();
  const commentId = comment();
  await loginAsUser(reporter);
  expect((await report(commentId, '  Insult  ')).status).toBe(200);

  await loginAsUser(admin);
  const data = await listed();

  expect(data).toEqual([
    {
      id: expect.any(String),
      reason: 'Insult',
      reportedBy: 'Ren Porter',
      commentAuthor: 'Cam Writer',
      commentBody: 'rude',
      discussionId: id,
      createdAt: expect.any(Number),
    },
import '@testing-library/jest-dom/vitest';

import { initializeDb, resetDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';

vi.mock('zustand');

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());
beforeEach(() => {
  const ResizeObserverMock = vi.fn(() => ({
    observe: vi.fn(),
    unobserve: vi.
... [1715 more characters]
````
</details>

**12. Bash** 
````
mkdir -p src/features/home/{api,components} && python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
sub('src/types/api.ts','export type ActivityType =','''// a discussion in which somebody else commented lately
export type HomeNews = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
  closed: boolean;
};

export type Home = {
  news: HomeNews[];
  numbers: {
    discussions: number;
    openQuestions: number;
    comments: number;
    members: number;
  };
};

export type ActivityType =''')
p='src/testing/mocks/handlers/index.ts'
sub(p,"import { discussionsHandlers } from './discussions';\n","import { discussionsHandlers } from './discussions';\nimport { homeHandlers } from './home';\n")
sub(p,"  ...discussionsHandlers,\n","  ...discussionsHandlers,\n  ...homeHandlers,\n")
p='src/features/comments/api/create-comment.ts'
sub(p,"      queryClient.invalidateQueries({ queryKey: ['discussions'] });\n","""      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      // the home page shows news and counts comments
      queryClient.invalidateQueries({ queryKey: ['home'] });
""")
p='src/components/ui/form/index.ts'
sub(p,"export * from './form-drawer';\n","export * from './form-drawer';\nexport * from './dirty-context';\nexport * from './discard-dialog';\n")
p='.eslintrc.cjs'
sub(p,"""              {
                target: './src/features/teams',""","""              {
                target: './src/features/home',
                from: './src/features',
                except: ['./home'],
              },
              {
                target: './src/features/teams',""")
EOF
cat > src/testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  isAnswered,
  mutedDiscussionIds,
  networkDelay,
  requireAuth,
  toPerson,
} from '../utils';

const NEWS_LIMIT = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // drafts are not yet the team's, not even for their author
      const discussions = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter((d) => !d.draft)
          .map((d) => [d.id, d]),
      );
      // comments of deleted discussions stay in the store, they count nowhere
      const comments = db.comment
        .getAll()
        .filter((comment) => discussions.has(comment.discussionId));

      const muted = mutedDiscussionIds(user?.id);
      const since = Date.now() - NEWS_AGE;
      const reported = new Set<string>();
      // reversed first: of two in the same millisecond the later one leads

... [23428 more characters]
````
<details><summary>result, 4798 chars</summary>

````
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

stderr | src/app/routes/app/__tests__/dashboard.test.tsx > every visit loads again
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
    at AppProvide
... [2298 more characters]
````
</details>

All tests pass and types check. Fixing the lint errors, then updating the graph.


**13. Bash** 
````
python3 - <<'EOF'
import re
p='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(p).read()
s=re.sub(r"\.toBeNull\(\);",".not.toBeInTheDocument();",s)
open(p,'w').write(s)
p='src/features/home/components/news-list.tsx'
s=open(p).read()
s=s.replace("""    setReplies(({ [id]: _closed, ...others }) => others);""","""    setReplies((open) => {
      const others = { ...open };
      delete others[id];
      return others;
    });""")
open(p,'w').write(s)
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx src/features/home >/dev/null; yarn lint 2>&1 | tail -20
cat > /tmp/g.py <<'EOF'
import json,subprocess
def u(*a): 
    r=subprocess.run(['ursus',*a],capture_output=True,text=True,cwd='/work/bulletproof-react'); print(a[:3], r.returncode, r.stdout[-400:], r.stderr[-600:])
P='cd apps/react-vite && yarn vitest run '
api=P+'src/testing/mocks/handlers/__tests__/home.test.ts'
ui=P+'src/app/routes/app/__tests__/dashboard.test.tsx'
def asserts(xs): return [y for x in xs for y in ('--assert',x)]
u('new','feature','HOME','--title','Home page','--description','What is going on in the team, on the page behind Dashboard (/app) of apps/react-vite, including the mocked API.')
u('new','api_contract','API-HOME','--parent','HOME','--title','GET /home: news and team numbers','--statement',
 "GET {API_URL}/home: 200 `{ news: [{ discussionId, title, lastCommentBy, lastCommentAt, closed }], numbers: { discussions, openQuestions, comments, members } }` for the caller and the caller's team, counting published discussions only (no drafts, the caller's own included) and only their comments. news: of the discussions the caller has not muted, those with a comment by somebody else than the caller at most 7 times 24 hours old; lastCommentBy (first and last name, `Former member` for who is not in the team) and lastCommentAt belong to the latest comment by somebody else, also if the caller has commented since; newest lastCommentAt first (equal: the comment recorded later first); at most 5, one per discussion. closed is the discussion's (DOM-DISC-CLOSED). numbers: exact counts of discussions, of discussions without an answer (DOM-DISC-ANSWER, closed ones included), of comments and of the people in the team; muted discussions are counted. 401 signed out.",
 '--verification',api)
u('new','behavior','HOME-API','--parent','HOME','--title','The API tells what is new and counts the team','--expectation','When a signed-in person requests GET /home, the mocked API answers with the news and numbers as API-HOME says.','--verification',api,*asserts(["at most five discussions, newest comment by somebody else first, each once, with that comment's writer and time","own comments, comments older than 7 days, muted discussions, drafts, other teams and deleted discussions give no news; somebody else's mute changes nothing","a person not in the team is Former member; a closed discussion says closed","numbers count published discussions, those without answer, their comments a
... [4337 more characters]
````
<details><summary>result, 1802 chars</summary>

````
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 27.27s.
('new', 'feature', 'HOME') 0 created nodes/features/HOME.json
 
('new', 'api_contract', 'API-HOME') 0 created nodes/api_contracts/API-HOME.json
 
('new', 'behavior', 'HOME-API') 0 created nodes/behaviors/HOME-API.json
 
('new', 'behavior', 'HOME-PAGE') 0 created nodes/behaviors/HOME-PAGE.json
 
('new', 'behavior', 'HOME-REPLY') 0 created nodes/behaviors/HOME-REPLY.json
 
('link', 'HOME-API', 'implements') 0 linked
 
('link', 'HOME-PAGE', 'depends_on') 0 linked
 
('link', 'HOME-REPLY', 'depends_on') 0 linked
 
('link', 'POL-DISC-CODE', 'constrains') 0 linked
 
('link', 'POL-CONFIRM', 'constrains') 0 linked
 
('link', 'POL-COUNTS', 'constrains') 0 linked
 
('link', 'POL-TIMES', 'constrains') 0 linked
 
('link', 'POL-FORMER-MEMBER', 'constrains') 0 linked
 
('link', 'POL-MUTE-QUIET', 'constrains') 0 linked
 
('link', 'POL-SUCCESS-MSG', 'constrains') 0 linked
 
('link', 'DOM-DISC-CLOSED', 'constrains') 0 linked
 
('link', 'HOME-API', 'implements') 0 linked
 
('link', 'HOME-API', 'implements') 0 linked
 
('fmt',) 0 formatted nodes/behaviors/FORMS-DISCARD.json
formatted nodes/policies/POL-MUTE-QUIET.json
formatted nodes/behaviors/HOME-PAGE.json
formatted nodes/behaviors/HOME-REPLY.json
4 file(s) changed
 
('check', '--strict') 0 ok: 0 error(s), 0 warning(s)
 
('fmt', '--check') 0  
('affected', '--since', 'HEAD') 0 API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-UI, DISC-DRAFT-SIGNIN, FORMS, TEAM, API-DISC-CLOSE, DISC-API-CLOSE, DISC-CLOSE-UI, DISC-COMMENT-COUNT, TEAM-FORMER-MEMBER, ACT, POL-ACT-RECORD, API-ACT-LIST, API-DISC-MUTE, ACT-API, DISC-API-MUTE, ACT-PAGE, DISC-MUTE-UI, REPORT, DOM-DISC-ANSWER, API-DISC-ANSWER, DISC-API-ANSWER, DISC-ANSWER-UI, DOM-REPORT, API-REPORT, REPORT-API, REPORT-SEND, REPORT-PAGE
````
</details>

Graph checks clean. Next, as the implement skill asks: break each stated property in the source and confirm a test notices.


**14. Bash** 
````
cat > /tmp/m.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'; R='src/features/comments/components/reply-comment.tsx'
T='src/features/home/components/team-numbers.tsx'; A='src/features/home/api/get-home.ts'; C='src/features/comments/api/create-comment.ts'; D='src/app/routes/app/dashboard.tsx'
M=[(H,'comment.authorId !== user?.id &&',''),(H,'comment.createdAt >= since &&',''),(H,'7 * 24','8 * 24'),(H,'7 * 24','6 * 24'),
(H,'!muted.has(comment.discussionId),','true,'),(H,'.filter((d) => !d.draft)',''),(H,'{ teamId: { equals: user?.teamId } } })\n          .filter','{} })\n          .filter'),
(H,'.filter((comment) => discussions.has(comment.discussionId));',';'),(H,'.sort((a, b) => b.createdAt - a.createdAt)',''),(H,'NEWS_LIMIT = 5','NEWS_LIMIT = 6'),
(H,'!reported.has(discussionId) && reported.add(discussionId),','true,'),(H,'            closed,\n','            closed: false,\n'),(H,'!isAnswered(id)','true'),
(H,'count({\n          where: { teamId: { equals: user?.teamId } },\n        })','count()'),(H,"const muted = mutedDiscussionIds(user?.id);","const muted = new Set(db.mute.getAll().map((m) => m.discussionId));"),(H,'if (error) {','if (false) {'),
(N,'!item.closed && ',''),(N,'dirty.includes(id) ? setClosing(id) : close(id)','close(id)'),(N,'...Object.values(replies).filter','...Object.values({} as typeof replies).filter'),
(N,'{dirty.length > 0 && (','{closing !== null && ('),(N,"<p className=\"mt-3\">Nothing new</p>",'null'),(N,'formatDate(item.lastCommentAt)','item.lastCommentAt'),
(R,"title: 'Comment Created',","title: 'x',"),(R,'{ onSuccess: onSent }','{}'),(T,"'open question'","'question'"),(A,'gcTime: 0,',''),(C,"queryClient.invalidateQueries({ queryKey: ['home'] });",''),(D,'Welcome','Hi')]
for f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run('yarn vitest run dashboard.test home.test',shell=True,capture_output=True,timeout=200)
        print('caught ' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:50]),'->',repr(b[:30]),flush=True)
    finally: open(f,'w').write(s)
EOF
timeout 590 python3 /tmp/m.py; git status --short
````
<details><summary>result, 2989 chars</summary>

````
caught  home.ts 'comment.authorId !== user?.id &&' -> ''
caught  home.ts 'comment.createdAt >= since &&' -> ''
caught  home.ts '7 * 24' -> '8 * 24'
caught  home.ts '7 * 24' -> '6 * 24'
caught  home.ts '!muted.has(comment.discussionId),' -> 'true,'
caught  home.ts '.filter((d) => !d.draft)' -> ''
caught  home.ts '{ teamId: { equals: user?.teamId } } })\n          ' -> '{} })\n          .filter'
caught  home.ts '.filter((comment) => discussions.has(comment.discu' -> ';'
caught  home.ts '.sort((a, b) => b.createdAt - a.createdAt)' -> ''
caught  home.ts 'NEWS_LIMIT = 5' -> 'NEWS_LIMIT = 6'
caught  home.ts '!reported.has(discussionId) && reported.add(discus' -> 'true,'
caught  home.ts '            closed,\n' -> '            closed: false,\n'
caught  home.ts '!isAnswered(id)' -> 'true'
caught  home.ts 'count({\n          where: { teamId: { equals: user?' -> 'count()'
caught  home.ts 'const muted = mutedDiscussionIds(user?.id);' -> 'const muted = new Set(db.mute.'
caught  home.ts 'if (error) {' -> 'if (false) {'
caught  news-list.tsx '!item.closed && ' -> ''
caught  news-list.tsx 'dirty.includes(id) ? setClosing(id) : close(id)' -> 'close(id)'
caught  news-list.tsx '...Object.values(replies).filter' -> '...Object.values({} as typeof '
caught  news-list.tsx '{dirty.length > 0 && (' -> '{closing !== null && ('
caught  news-list.tsx '<p className="mt-3">Nothing new</p>' -> 'null'
caught  news-list.tsx 'formatDate(item.lastCommentAt)' -> 'item.lastCommentAt'
caught  reply-comment.tsx "title: 'Comment Created'," -> "title: 'x',"
caught  reply-comment.tsx '{ onSuccess: onSent }' -> '{}'
caught  team-numbers.tsx "'open question'" -> "'question'"
caught  get-home.ts 'gcTime: 0,' -> ''
caught  create-comment.ts "queryClient.invalidateQueries({ queryKey: ['home']" -> ''
caught  dashboard.tsx 'Welcome' -> 'Hi'
 M .eslintrc.cjs
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORMS-DISCARD.json
 M ../../specgraph/nodes/domains/DOM-DISC-CLOSED.json
 M ../../specgraph/nodes/policies/POL-CONFIRM.json
 M ../../specgraph/nodes/policies/POL-COUNTS.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-FORMER-MEMBER.json
 M ../../specgraph/nodes/policies/POL-MUTE-QUIET.json
 M ../../specgraph/nodes/policies/POL-SUCCESS-MSG.json
 M ../../specgraph/nodes
... [489 more characters]
````
</details>

All 28 deliberate breakages were caught. Two stated properties still lack a test (the tie order, and a discussion closed while its reply form is open). Adding both, then running the full checks.


**15. Bash** 
````
cat >> src/testing/mocks/handlers/__tests__/home.test.ts <<'EOF'

test('news: of comments of the same moment the one recorded later leads', async () => {
  const { discussion, comment } = await setup();
  const createdAt = Date.now() - DAY;
  const first = await discussion({ title: 'first' });
  const second = await discussion({ title: 'second' });
  comment(first.id, 0, 'gone', { createdAt });
  comment(second.id, 0, 'gone', { createdAt });

  expect(await newsTitles()).toEqual(['second', 'first']);
});
EOF
cat >> src/app/routes/app/__tests__/dashboard.test.tsx <<'EOF'

test('a reply to a discussion closed meanwhile is refused and kept', async () => {
  const { ids } = await setup();
  await reply(items()[0]);
  await userEvent.type(field(items()[0]), 'too late');
  db.discussion.update({
    where: { id: { equals: ids[0] } },
    data: { closed: true },
  });

  await click(items()[0], 'Send');

  expect(
    await screen.findByText('Discussion is closed', {}, { timeout: 3000 }),
  ).toBeInTheDocument();
  expect(field(items()[0])).toHaveValue('too late');
  expect(commentsOf(ids[0], 'too late')).toHaveLength(0);
});
EOF
npx prettier --write src/app/routes/app/__tests__/dashboard.test.tsx src/testing/mocks/handlers/__tests__/home.test.ts >/dev/null
cd ../.. && python3 - <<'EOF'
import json
for p,a in [('behaviors/HOME-API.json','of comments of the same moment the one recorded later leads'),('behaviors/HOME-REPLY.json','a send refused because the discussion was closed meanwhile keeps the text')]:
    f='specgraph/nodes/'+p; d=json.load(open(f)); d['verification'][0]['asserts'].append(a); json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
EOF
ursus fmt; ursus check --strict; ursus fmt --check && echo fmtok; ursus lint | tail; ursus context HOME-API HOME-PAGE HOME-REPLY | grep -nE '^(#|[A-Z]{3,}-|=)' | head -50
cd apps/react-vite && yarn vitest run 2>&1 | grep -vE '^\s+at |act\(|Warning|^$' | tail -15; yarn check-types | tail -3; yarn lint | tail -5; yarn build 2>&1 | tail -4; git status --short | grep -v specgraph
````
<details><summary>result, 2949 chars</summary>

````
formatted nodes/behaviors/HOME-API.json
formatted nodes/behaviors/HOME-REPLY.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
fmtok
0 finding(s)
components: 1 (largest 60 node(s))
1:# HOME-API [behavior]: The API tells what is new and counts the team
24:# HOME-PAGE [behavior]: The home page shows news and team numbers
51:# HOME-REPLY [behavior]: Reply to news on the home page
80:# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)
82:## POL-DISC-CODE [policy]: Codebase conventions
92:## POL-SUCCESS-MSG [policy]: No new success messages
102:## DOM-DISC-CLOSED [domain]: Closed discussion
111:## POL-COUNTS [policy]: Numbers of things are shown up to 99
121:## POL-CONFIRM [policy]: What cannot be taken back asks first
131:## POL-FORMER-MEMBER [policy]: People who left are Former member
141:## POL-MUTE-QUIET [policy]: A muted discussion does not make itself heard
152:## POL-TIMES [policy]: Times are today, yesterday or a date
162:## API-HOME [api_contract]: GET /home: news and team numbers
171:## DOM-DISC-ANSWER [domain]: Answer of a discussion
180:## DOM-DISC-DRAFT [domain]: Draft discussion
189:# Groups these nodes are in
191:## HOME [feature]: Home page
 ✓ src/utils/__tests__/format-date.test.ts  (1 test) 24ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 23ms
 ✓ src/app/routes/app/discussions/__tests__/discussion-former-member.test.tsx  (2 tests) 1883ms
   ✓ a ADMIN sees people who left as Former member 1123ms
   ✓ a USER sees people who left as Former member 758ms
 ✓ src/testing/mocks/__tests__/keep-mocking.test.ts  (1 test) 14ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 1188ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 1186ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 69ms
 ✓ src/utils/__tests__/format.test.ts  (1 test) 7ms
 Test Files  45 passed (45)
      Tests  188 passed (188)
   Start at  08:26:13
   Duration  75.68s (transform 2.37s, setup 27.18s, collect 27.71s, tests 139.73s, environment 17.07s, prepare 3.80s)
Done in 76.15s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 8.53s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 18.25s.
dist/assets/db-BSI7F8Or.js                   466.55 kB │ gzip: 134.46 kB
dist/assets/index-CFsVOggh.js                496.60 kB │ gzip: 159.3
... [449 more characters]
````
</details>

**16. Bash** 
````
rm /tmp/m.py /tmp/g.py; ls -a | grep env; cat .env.example-e2e .env 2>/dev/null; ls /opt/pw-browsers; rm -rf dist
cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  outputDir: './test-results',
  projects: base.projects!.map((p) => ({
    ...p,
    use: { ...p.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  })),
  webServer: { ...(base.webServer as object), timeout: 60000 },
};
EOF
timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 1582 chars</summary>

````
.env
.env.example
.env.example-e2e
vite-env.d.ts
VITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truechromium
chromium-1243
chromium_headless_shell
chromium_headless_shell-1243
ffmpeg-1011
headless_shell_as_downloaded
network-process-on-tmp.sh

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K  1) [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ──────────────────────────────────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.click: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('button', { name: 'Get started' })[22m


       8 |
       9 |   await page.goto('/');
    > 10 |   await page.getByRole('button', { name: 'Get started' }).click();
         |                                                           ^
      11 |   await page.waitForURL('/auth/login');
      12 |   await page.getByRole('link', { name: 'Register' }).click();
      13 |
        at /work/bulletproof-react/apps/react-vite/e2e/tests/auth.setup.ts:10:59

    Error Context: test-results/tests-auth.setup.ts-authenticate-setup/error-context.md


[1A[2K  1 failed
    [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate ───────────────────────────────────────────
  2 did not run
error Command failed with exit code 1.
info Visit https://yarnpkg.com/en/docs/cli/run for documentation about this command.
````
</details>

**17. Bash** 
````
head -40 test-results/*/error-context.md; timeout 300 yarn playwright test -c pw.tmp.config.ts 2>&1 | tail -30
````
<details><summary>result, 1754 chars</summary>

````
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: tests/auth.setup.ts >> authenticate
- Location: e2e/tests/auth.setup.ts:6:1

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.click: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByRole('button', { name: 'Get started' })

```

# Test source

```ts
  1  | import { test as setup, expect } from '@playwright/test';
  2  | import { createUser } from '../../src/testing/data-generators';
  3  | 
  4  | const authFile = 'e2e/.auth/user.json';
  5  | 
  6  | setup('authenticate', async ({ page }) => {
  7  |   const user = createUser();
  8  | 
  9  |   await page.goto('/');
> 10 |   await page.getByRole('button', { name: 'Get started' }).click();
     |                                                           ^ Error: locator.click: Test timeout of 30000ms exceeded.
  11 |   await page.waitForURL('/auth/login');
  12 |   await page.getByRole('link', { name: 'Register' }).click();
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/playwright test -c pw.tmp.config.ts

Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2m[WebServer] [22mBrowserslist: caniuse-lite is outdated. Please run:
[2m[WebServer] [22m  npx update-browserslist-db@latest
[2m[WebServer] [22m  Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (30.8s)
Done in 31.53s.
````
</details>

All 3 e2e tests pass. The first attempt timed out on the landing page, apparently a cold dev-server start. Now a look at the page itself:


**18. Bash** 
````
rm -rf test-results && mkdir -p tmpshot && cat > tmpshot/s.mjs <<'EOF'
import { chromium } from '@playwright/test';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
const errors = [];
p.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
const u = 'http://localhost:3000';
await p.goto(u + '/auth/register', { timeout: 60000 });
await p.getByLabel('First Name').fill('Sam');
await p.getByLabel('Last Name').fill('Stone');
await p.getByLabel('Email Address').fill('sam@example.com');
await p.getByLabel('Password').fill('password1');
await p.getByLabel('Team Name').fill('T');
await p.getByRole('button', { name: 'Register' }).click();
await p.waitForURL('**/app');
await p.evaluate(() => {
  const db = JSON.parse(localStorage.getItem('msw-db'));
  const me = db.user[0], now = Date.now();
  db.user.push({ ...me, id: 'o', email: 'a@x.io', firstName: 'Ann', lastName: 'Lee' });
  db.discussion = ['Summer party', 'Which date?'].map((title, i) => ({ id: 'd' + i, title, body: 'b', teamId: me.teamId, authorId: me.id, pinned: false, draft: false, closed: i === 1, createdAt: now }));
  db.comment = [0, 1].map((i) => ({ id: 'c' + i, body: 'hi', authorId: 'o', discussionId: 'd' + i, isAnswer: false, createdAt: now - i * 90000000 }));
  localStorage.setItem('msw-db', JSON.stringify(db));
});
await p.reload();
await p.getByRole('button', { name: 'Reply' }).click();
await p.getByLabel('Your reply').fill('I will bring cake');
await p.screenshot({ path: 'tmpshot/home.png' });
await p.getByRole('button', { name: 'Send', exact: true }).click();
await p.getByText('3 comments').waitFor();
console.log('sent ok', errors);
await b.close();
EOF
(yarn dev --port 3000 >tmpshot/dev.log 2>&1 & echo $! >tmpshot/pid); sleep 8; timeout 120 node tmpshot/s.mjs; pkill -f "vite --port 3000"
````
<details><summary>result, 138 chars</summary>

````
sent ok [
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED',
  'Failed to load resource: net::ERR_TUNNEL_CONNECTION_FAILED'
]
````
</details>

**19. Read** 
````
{
 "file_path": "/work/bulletproof-react/apps/react-vite/tmpshot/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**20. Bash** 
````
rm -rf tmpshot pw.tmp.config.ts test-results e2e/.auth
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor, request vs. graph: the requested news fields have no `closed`, but DOM-DISC-CLOSED says the app offers nothing the API refuses, so a Reply button needs to know. Added `closed` to the news items.
- minor, request vs. graph: "what is new" for muted discussions is not mentioned in the request; POL-MUTE-QUIET covers it but named only the activity. Muted ones are left out of the news and the policy text now names GET /home.
- minor, graph: FORMS-DISCARD said every closable form is shown in FormDrawer, which an inline reply form cannot be. Reworded it; the reply forms share one DiscardDialog (a router takes one blocker).
- minor, ursus: `affected --since HEAD` listed 29 nodes after only adding `constrains` links to a new feature (policy texts unchanged), which buries the ones that need reading. Wanted: separate "rule text changed" from "rule got a new target".
- minor, e2e: the first `playwright test` run timed out waiting for "Get started" (most likely a cold Vite start); the second run passed 3 of 3 unchanged.
- minor, own slip: put two throwaway helper scripts in /tmp, outside the work directory; deleted them.
EOF
cd /work/bulletproof-react && git add -A && git commit -q -F - <<'EOF'
Add news and team numbers to the home page

GET /home (mocked) returns the five discussions somebody else commented in
most recently within seven days, and the team's numbers. The Dashboard page
shows both and lets people reply to a news entry in place.

Open decisions:
- Writer and time are of the latest comment by somebody else, also after an own reply; alternative: drop the entry once the caller wrote last (API-HOME)
- Muted discussions are left out of the news but counted in the numbers; alternative: show or hide them in both (API-HOME, POL-MUTE-QUIET)
- Drafts are not counted, the caller's own included; alternative: count own drafts (API-HOME)
- Closed discussions without an answer count as open questions; alternative: only discussions that are not closed (API-HOME)
- News items carry `closed`; closed ones are marked and have no Reply; alternative: leave them out of the news (API-HOME, HOME-REPLY)
- A reply raises the existing `Comment Created` message; alternative: no message (HOME-REPLY)
- Several reply forms can be open; alternative: one at a time (HOME-REPLY)
EOF
ursus sync --code apps/react-vite/src; ursus check --strict; git status --short; git log --oneline | head -1
````
<details><summary>result, 125 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
f471eda Add news and team numbers to the home page
````
</details>

The Dashboard page now shows **News** and **Your team** under the greeting, backed by a mocked `GET /home`. You can reply to a news entry right there. It's all in one commit (`f471eda`), with the spec graph updated to match.

**Built as you described, plus:**
- A typed reply isn't lost silently: Cancel, leaving the page and reloading all ask first, like the other forms.
- Muted discussions don't appear in News, following the project's existing muting rule.
- Closed discussions are marked "Closed" and have no Reply button, since the API would refuse the comment. To support this, news items carry an extra `closed` field.

**Decisions I made for you (change any you disagree with):**

| Question | What I chose |
|---|---|
| Who and when, if you replied after someone else | The latest comment by somebody else; the entry stays |
| Muted discussions in the team numbers | Counted |
| Drafts in the numbers | Not counted, your own included |
| Closed discussions without an answer | Count as open questions |
| Message after sending a reply | The existing "Comment Created" |
| Several reply forms at once | Allowed |

**Checks:**

| Check | Result |
|---|---|
| Unit and integration tests | 188 of 188 pass |
| Type check, lint, build | Pass |
| Playwright end-to-end | 3 of 3 pass on the second run; the first timed out on the landing page, probably a cold dev-server start |
| `ursus check --strict`, `fmt --check`, `sync` | Pass |
| Deliberately breaking the code | All 28 breakages were caught by the new tests; I added two more tests afterwards |

I also opened the page in a real browser and sent a reply successfully. The only console errors were two resources that failed to load through the network tunnel.

The work log is in `/work/handoff/worklog.md`. It includes one slip of mine: I put two temporary helper scripts in `/tmp`, outside the project, and have since deleted them.
