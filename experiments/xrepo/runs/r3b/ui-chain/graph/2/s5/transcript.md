# 2 / s5


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline|head -3; git status --short; ls; ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 12470 chars</summary>

````
0031223 Add marked answers and confidential comment reports
1e64f9c Add Activity page, muting of discussions, and relative times
5d1376f Close discussions, confirm publishing, count comments, name former members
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

specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Nev
... [9970 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json; ls -R specgraph/nodes; ursus --help; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 27041 chars</summary>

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
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "FORMS",
      "path": "nodes/features/FORMS.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-DRAFT-PRIVATE",
      "path": "nodes/policies/POL-DRAFT-PRIVATE.json",
      "expectedType": "policy"
    },

... [24541 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat package.json; git ls-files src e2e | grep -v '\.stories'; ls; 
````
<details><summary>result, 12162 chars</summary>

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
... [9662 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes; for f in features/*.json policies/*.json domains/{DOM-ACTIVITY,DOM-ANSWER,DOM-MUTE,DOM-DISC-CLOSED,DOM-DRAFT}.json api_contracts/API-ACTIVITY.json decisions/*; do echo "=== $f"; jq -c 'del(.metadata,.verification)' $f; done
````
<details><summary>result, 17517 chars</summary>

````
=== features/ACTIVITY.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ACTIVITY","type":"feature","title":"See what is new, and mute what does not matter","description":"The Activity page, the record of what is done in discussions and each person's muting, in apps/react-vite including the mocked API.","links":{"contains":["POL-ACTIVITY-COMPLETE","POL-MUTED-SILENT","DOM-ACTIVITY","API-ACTIVITY","ACT-API","ACT-PAGE","DOM-MUTE","API-DISC-MUTE","DISC-API-MUTE","DISC-MUTE-UI"]}}
=== features/ANSWERS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ANSWERS","type":"feature","title":"Mark the answer of a discussion","description":"Choosing one comment as the answer of a discussion in apps/react-vite, including the mocked API.","links":{"contains":["DOM-ANSWER","API-ANSWER","ANSWER-API","ANSWER-UI"]}}
=== features/APP.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"APP","type":"feature","title":"Team discussion app","description":"The product in apps/react-vite: a team's discussions, comments, users and profiles, including the mocked API that stands in for the backend.","links":{"contains":["DISC","FORMS","POL-DRAFT-PRIVATE","POL-NO-SUCCESS-MSG","POL-CONFIRM-FINAL","POL-COUNTS","POL-FORMER-MEMBER","MEMBER-FORMER","ACTIVITY","POL-TIMES","ANSWERS","REPORTS"]}}
=== features/DISC.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DISC","type":"feature","title":"Find, pin, draft and close discussions","description":"Search, sort, linkable list state, pinning, drafts, closing and comment counts of discussions in apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DOM-DRAFT","API-DISC-DRAFT","DISC-API-DRAFT","DISC-DRAFT-UI","DISC-SIGNIN-CACHE","DOM-DISC-CLOSED","API-DISC-CLOSE","DISC-API-CLOSE","DISC-CLOSE-UI","DISC-COUNT"]}}
=== features/FORMS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"FORMS","type":"feature","title":"Forms","description":"What all forms of the app have in common.","links":{"contains":["POL-FORM-DISCARD","FORM-DISCARD"]}}
=== features/REPORTS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"REPORTS","type":"feature","title":"Report comments to the admins","
... [15017 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes/behaviors; for f in ACT-API ACT-PAGE DISC-FRESH DISC-COUNT MEMBER-FORMER DISC-DRAFT-UI FORM-DISCARD DISC-API-DRAFT ANSWER-API DISC-API-MUTE DISC-API-WRITE DISC-SIGNIN-CACHE DISC-CLOSE-UI REPORT-API DISC-LINKS; do echo "=== $f"; jq -c 'del(.metadata)' $f.json; done
````
<details><summary>result, 15486 chars</summary>

````
=== ACT-API
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ACT-API","type":"behavior","title":"The mocked API records and lists activity","expectation":"When something is done in a discussion the mocked API records it, and GET /activity answers as API-ACTIVITY says.","constraints":["Handlers report what they did through recordActivity in handlers/activity-log.ts, after the change is stored."],"verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts","asserts":["what is done through the API is listed with its type, actor and title"]}],"links":{"implements":["API-ACTIVITY"]}}
=== ACT-PAGE
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ACT-PAGE","type":"behavior","title":"The Activity page","expectation":"When a signed-in user, of any role, chooses `Activity` in the navigation, /app/activity lists their activity, newest first, 20 per page, each entry saying who did what in which discussion and when, with a link to the discussion.","constraints":["An entry reads `<actorName> <verb> <discussionTitle>`, the title being the link; verbs: created, edited, commented on, deleted a comment on, closed, reopened, pinned, unpinned, and for answers `marked an answer in` and `unmarked the answer in`. A list with accessible name `activity`; `No Activity Yet` when there is none.","The page is the `page` query parameter; a page past the end is replaced by the last one. Every visit asks the API anew, so nothing old or muted is shown from a cache."],"verification":[{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/activity.test.tsx","asserts":["both roles have Activity in the navigation","an entry names actor, action, title, time and links to the discussion","20 entries per page, past the end shows the last page","muted and unmuted on the discussion page, the next visit shows the difference"]},{"command":"cd apps/react-vite && yarn vitest run src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx","asserts":["the entries for marking and unmarking an answer read as stated"]}],"links":{"depends_on":["ACT-API"]}}
=== DISC-FRESH
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DISC-FRESH","type":"behavior","title":"The list is current after create, edit, publish and delete","expectation":"When a discussion has been created, edited, published, closed, reopened or deleted, the list next shown (any search, sort or page) reflec
... [12986 more characters]
````
</details>

**6. Bash** 
````
cd src; cat app/routes/app/dashboard.tsx app/router.tsx config/paths.ts testing/mocks/handlers/{activity,activity-log,comments,closed,muted,people,find-comment,index}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result (error), 907 chars</summary>

````
Exit code 1
/bin/bash: line 1: cd: src: No such file or directory
cat: app/routes/app/dashboard.tsx: No such file or directory
cat: app/router.tsx: No such file or directory
cat: config/paths.ts: No such file or directory
cat: testing/mocks/handlers/activity.ts: No such file or directory
cat: testing/mocks/handlers/activity-log.ts: No such file or directory
cat: testing/mocks/handlers/comments.ts: No such file or directory
cat: testing/mocks/handlers/closed.ts: No such file or directory
cat: testing/mocks/handlers/muted.ts: No such file or directory
cat: testing/mocks/handlers/people.ts: No such file or directory
cat: testing/mocks/handlers/find-comment.ts: No such file or directory
cat: testing/mocks/handlers/index.ts: No such file or directory
cat: testing/mocks/db.ts: No such file or directory
cat: testing/mocks/utils.ts: No such file or directory
cat: types/api.ts: No such file or directory
````
</details>

**7. Bash** 
````
cd src; cat features/comments/api/*.ts features/comments/components/{create-comment,comments}.tsx features/activity/components/activity-list.tsx features/activity/api/get-activity.ts utils/format.ts lib/{react-query,auth,api-client}.ts*
````
<details><summary>result (error), 631 chars</summary>

````
Exit code 1
/bin/bash: line 1: cd: src: No such file or directory
cat: 'features/comments/api/*.ts': No such file or directory
cat: features/comments/components/create-comment.tsx: No such file or directory
cat: features/comments/components/comments.tsx: No such file or directory
cat: features/activity/components/activity-list.tsx: No such file or directory
cat: features/activity/api/get-activity.ts: No such file or directory
cat: utils/format.ts: No such file or directory
cat: 'lib/react-query.ts*': No such file or directory
cat: 'lib/auth.ts*': No such file or directory
cat: 'lib/api-client.ts*': No such file or directory
````
</details>

**8. Bash** 
````
cd src; cat components/ui/form/{form,form-drawer,navigation-guard,form-guard-context,discard-dialog}.ts*; cat app/routes/app/__tests__/activity.test.tsx testing/{test-utils.tsx,setup-tests.ts,data-generators.ts}; cat ../../../.eslintrc.cjs 2>/dev/null | head -80; ls -a ..
````
<details><summary>result, 715 chars</summary>

````
/bin/bash: line 1: cd: src: No such file or directory
cat: 'components/ui/form/form.ts*': No such file or directory
cat: 'components/ui/form/form-drawer.ts*': No such file or directory
cat: 'components/ui/form/navigation-guard.ts*': No such file or directory
cat: 'components/ui/form/form-guard-context.ts*': No such file or directory
cat: 'components/ui/form/discard-dialog.ts*': No such file or directory
cat: app/routes/app/__tests__/activity.test.tsx: No such file or directory
cat: testing/test-utils.tsx: No such file or directory
cat: testing/setup-tests.ts: No such file or directory
cat: testing/data-generators.ts: No such file or directory
.
..
api_contracts
behaviors
decisions
domains
features
policies
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/dashboard.tsx app/router.tsx config/paths.ts testing/mocks/handlers/{activity,activity-log,comments,closed,muted,people,find-comment,index}.ts testing/mocks/db.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 25861 chars</summary>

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
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { useMemo } from 'react';
import { createBrowserRouter } from 'react-router';
import { RouterProvider } from 'react-router/dom';

import { paths } from '@/config/paths';
import { ProtectedRoute } from '@/lib/auth';

import {
  default as AppRoot,
  ErrorBoundary as AppRootErrorBoundary,
} from './routes/app/root';

const convert = (queryClient: QueryClient) => (m: any) => {
  const { clientLoader, clientAction, default: Component, ...rest } = m;
  return {
    ...rest,
    loader: clientLoader?.(queryClient),
    action: clientAction?.(queryClient),
    Component,
  };
};

export const createAppRouter = (queryClient: QueryClient) =>
  createBrowserRouter([
    {
      path: paths.home.path,
      lazy: () => import('./routes/landing').then(convert(queryClient)),
    },
    {
      path: paths.auth.register.path,
      lazy: () => import('./routes/auth/register').then(convert(queryClient)),
    },
    {
      path: paths.auth.login.path,
      lazy: () => import('./routes/auth/login').then(convert(queryClient)),
    },
    {
      path: paths.app.root.path,
      element: (
        <ProtectedRoute>
          <AppRoot />
        </ProtectedRoute>
      ),
      ErrorBoundary: AppRootErrorBoundary,
      children: [
        {
          path: paths.app.activity.path,
          lazy: () =>
            import('./r
... [23361 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/comments/api/{create,delete,get}-comment*.ts features/comments/components/{create-comment,comments}.tsx features/activity/components/activity-list.tsx features/activity/api/get-activity.ts utils/format.ts lib/react-query.ts lib/api-client.ts
````
<details><summary>result, 12585 chars</summary>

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

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the discussion lists show how many comments each one has
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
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

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the discussion lists show how many comments each one has
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteComment,
  });
};
import { infiniteQueryOptions, useInfinit
... [10085 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/form/{form.tsx,form-drawer.tsx,navigation-guard.tsx,form-guard-context.ts,discard-dialog.tsx,textarea.tsx}; cat app/routes/app/__tests__/activity.test.tsx testing/{test-utils.tsx,setup-tests.ts,data-generators.ts}
````
<details><summary>result, 22284 chars</summary>

````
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
  useForm,
  useFormContext,
} from 'react-hook-form';
import { ZodType, z } from 'zod';

import { cn } from '@/utils/cn';

import { FormGuardContext } from './form-guard-context';
import { Label } from './label';

type FormFieldContextValue<
  TFieldValues extends FieldValues = FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
> = {
  name: TName;
};

const FormFieldContext = React.createContext<FormFieldContextValue>(
  {} as FormFieldContextValue,
);

const FormField = <
  TFieldValues extends FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
>({
  ...props
}: ControllerProps<TFieldValues, TName>) => {
  return (
    <FormFieldContext.Provider value={{ name: props.name }}>
      <Controller {...props} />
    </FormFieldContext.Provider>
  );
};

const useFormField = () => {
  const fieldContext = React.useContext(FormFieldContext);
  const itemContext = React.useContext(FormItemContext);
  const { getFieldState, formState } = useFormContext();

  const fieldState = getFieldState(fieldContext.name, formState);

  if (!fieldContext) {
    throw new Error('useFormField should be used within <FormField>');
  }

  const { id } = itemContext;

  return {
    id,
    name: fieldContext.name,
    formItemId: `${id}-form-item`,
    formDescriptionId: `${id}-form-item-description`,
    formMessageId: `${id}-form-item-message`,
    ...fieldState,
  };
};

type FormItemContextValue = {
  id: string;
};

const FormItemContext = React.createContext<FormItemContextValue>(
  {} as FormItemContextValue,
);

const FormItem = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const id = React.useId();

  return (
    <FormItemContext.Provider value={{ id }}>
      <div ref={ref} className={cn('space-y-2', className)} {...props} />
    </FormItemContext.Provider>
  );
});
FormItem.displayName = 'FormItem';

const FormLabel = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root>
>(({ className, ...props }, ref) => {
  const { error, formItemId } = useFormField()
... [19784 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; mkdir -p features/home/api features/home/components
cat >> types/api.ts <<'EOF'

// a discussion in which somebody else wrote last, recently
export type NewsItem = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
  // a closed discussion takes no reply
  closed: boolean;
};

export type Home = {
  news: NewsItem[];
  numbers: {
    discussions: number;
    openQuestions: number;
    comments: number;
    members: number;
  };
};
EOF
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import { networkDelay, requireAuth } from '../utils';

import { isMuted } from './muted';
import { presentAuthor } from './people';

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

      // nobody's drafts are among what the team has
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user?.teamId } } })
        .filter(({ draft }) => !draft);
      const ids = new Set(discussions.map(({ id }) => id));
      const comments = db.comment
        .getAll()
        .filter(({ discussionId }) => ids.has(discussionId));

      // of two at the same moment the later recorded is the last one
      const lastComments = new Map<string, (typeof comments)[number]>();
      comments.forEach((comment) => {
        const last = lastComments.get(comment.discussionId);
        if (!last || comment.createdAt >= last.createdAt) {
          lastComments.set(comment.discussionId, comment);
        }
      });

      const since = Date.now() - NEWS_AGE;
      const news = discussions
        .flatMap((discussion) => {
          const last = lastComments.get(discussion.id);
          // what points out news leaves out what the caller muted
          if (
            !last ||
            last.authorId === user?.id ||
            last.createdAt < since ||
            isMuted(discussion.id, user?.id)
          ) {
            return [];
          }
          const { firstName, lastName } = presentAuthor(
            last.authorId,
            user?.teamId,
          );
          return [
            {
              discussionId: discussion.id,
              title: discussion.title,
              lastCommentBy: `${firstName} ${lastName}`,
              lastCommentAt: last.createdAt,
              closed: discussion.closed,
            },
          ];
        })
        .sort((a, b) => b.lastCommentAt - a.lastCommentAt)
        .slice(0, NEWS_SIZE);

      return HttpResponse.json({
        news,
        numbers: {
          discussions: discussions.length,
          openQuestions: d
... [23260 more characters]
````
<details><summary>result, 1852 chars</summary>

````
export * from './form';
export * from './input';
export * from './select';
export * from './textarea';
export * from './form-drawer';
export * from './label';
export * from './switch';
export * from './inline-form';
 ❯ src/app/routes/app/__tests__/home.test.tsx:136:20
    134|   expect(screen.queryByRole('textbox')).not.toBeInTheDocument();
    135|   expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
    136|   expect(bodies()).toEqual(['Hi']);
       |                    ^
    137| });
    138| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/app/routes/app/__tests__/home.test.tsx > Cancel on a written reply asks first
AssertionError: expected [ 'Hi', 'Hi', 'Hi', …(3) ] to deeply equal [ 'Hi' ]

- Expected
+ Received

  Array [
    "Hi",
+   "Hi",
+   "Hi",
+   "Count me in",
+   "Hi",
+   "Hi",
  ]

 ❯ src/app/routes/app/__tests__/home.test.tsx:154:20
    152|     expect(screen.queryByRole('textbox')).not.toBeInTheDocument(),
    153|   );
    154|   expect(bodies()).toEqual(['Hi']);
       |                    ^
    155| });
    156| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  1 failed | 42 passed (43)
      Tests  3 failed | 187 passed (190)
   Start at  18:52:36
   Duration  60.84s (transform 1.22s, setup 13.90s, collect 13.92s, tests 136.06s, environment 10.13s, prepare 1.95s)

 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/index.css
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/components/ui/form/use-unload-guard.ts
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git checkout src/index.css
python3 - <<'EOF'
p='src/app/routes/app/__tests__/home.test.tsx';s=open(p).read()
s=s.replace("const bodies = () => db.comment.getAll().map(({ body }) => body);","""// the database is shared by the tests of this file
const commentsOf = (discussionId: string) =>
  db.comment.findMany({ where: { discussionId: { equals: discussionId } } });
const bodies = (discussionId: string) =>
  commentsOf(discussionId).map(({ body }) => body);""")
s=s.replace("expect(db.comment.getAll()[1]).toMatchObject({","expect(commentsOf(discussions[0].id)[1]).toMatchObject({")
parts=s.split("\ntest(")
for i,t in enumerate(parts):
    if "bodies()" in t:
        t=t.replace("  await setup();","  const { discussions } = await setup();").replace("bodies()","bodies(discussions[0].id)")
        parts[i]=t
s="\ntest(".join(parts)
open(p,'w').write(s)
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; yarn -s vitest run home 2>&1 | tail -30; yarn -s check-types; yarn -s lint; git status --short
````
<details><summary>result, 2411 chars</summary>

````
Updated 1 path from the index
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

 ✓ src/app/routes/app/__tests__/home.test.tsx  (9 tests) 5088ms
   ✓ greets, and shows news with link, writer and time, and the numbers 528ms
   ✓ says Nothing new, and writes numbers above 99 as 99+ 434ms
   ✓ a closed discussion offers no Reply 435ms
   ✓ Send adds the comment without a message and updates the page 946ms
   ✓ an empty reply is not sent, and Cancel closes it at once 477ms
   ✓ Cancel on a written reply asks first 544ms
   ✓ another Reply asks before a written one is dropped 574ms
   ✓ leaving the page or reloading with a written reply asks 495ms
   ✓ every visit asks anew: what was muted meanwhile is gone 655ms

 Test Files  2 passed (2)
      Tests  16 passed (16)
   Start at  18:54:01
   Duration  6.45s (transform 358ms, setup 763ms, collect 871ms, tests 6.56s, environment 352ms, prepare 80ms)

 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/components/ui/form/use-unload-guard.ts
?? src/features/comments/components/reply-comment.tsx
?? src/features/home/
?? src/testing/mocks/handlers/__tests__/home.test.ts
?? src/testing/mocks/handlers/home.ts
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
python3 - <<'EOF'
p='src/features/home/components/news-list.tsx';s=open(p).read()
a=s.index("  // the item replied to");b=s.index("  // what is being written stays")
s=s[:a]+"""  // the item replied to, and the one whose Reply was clicked meanwhile
  const [{ replying, next }, setReplies] = React.useState<{
    replying: NewsItem | null;
    next: NewsItem | null;
  }>({ replying: null, next: null });

  // no values from the render: a reply may succeed long after it was sent
  const close = React.useCallback(() => {
    setReplies((state) => ({ replying: state.next, next: null }));
  }, []);

  const open = (item: NewsItem) =>
    setReplies((state) =>
      state.replying
        ? { ...state, next: item }
        : { replying: item, next: null },
    );

"""+s[b:]
s=s.replace("onKeep: () => setNext(null),","onKeep: () => setReplies((state) => ({ ...state, next: null })),")
s=s.replace("onClick={() => (replying ? setNext(item) : setReplying(item))}","onClick={() => open(item)}")
open(p,'w').write(s)
EOF
cat >> src/app/routes/app/__tests__/home.test.tsx <<'EOF'

test('a late success leaves the next reply open, even off the news', async () => {
  const { user, discussions } = await setup({ titles: ['First', 'Second'] });
  await reply('First');
  await userEvent.type(field(), 'Sent');
  // all of this happens before the API has answered
  await userEvent.click(button('Send'));
  await userEvent.click(button('Cancel'));
  await userEvent.click(button('Discard'));
  await reply('Second');
  await userEvent.type(field(), 'Still writing');
  db.mute.create({ userId: user.id, discussionId: discussions[1].id });

  // First leaves the news once the page has asked again
  await waitFor(
    () =>
      expect(
        screen.queryByRole('link', { name: 'First' }),
      ).not.toBeInTheDocument(),
    wait,
  );
  expect(item('Second').getByRole('textbox')).toHaveValue('Still writing');
});
EOF
npx prettier --write 'src/**/*.{ts,tsx}' >/dev/null; yarn -s vitest run 2>&1 | grep -E "Test Files|Tests  |FAIL|✗|×" | head; yarn -s check-types; yarn -s lint; git status --short | wc -l
cat > /tmp/shot.mjs <<'EOF'
EOF
git -C .. log -1 --format=%B | head -30; git -C /work/bulletproof-react check-ignore -v apps/react-vite/mocked-db.json; ls .env*
````
<details><summary>result, 1987 chars</summary>

````
 Test Files  43 passed (43)
      Tests  191 passed (191)
13
Add marked answers and confidential comment reports

- PUT/DELETE /comments/:id/answer, `isAnswer` in comments, `answered` in
  discussions; the answer is first, the list says Answered
- POST/GET/DELETE /reports, Report at comments, admin page /app/reports
- Reports are removed with their comment or its discussion

Open decisions:
- A closed discussion's answer cannot be marked or unmarked (409); alternative: allow it (DOM-ANSWER). DOM-DISC-CLOSED: "no edit of title or body," became "no edit of title or body, no marking or unmarking of an answer,"; "which is personal and changes nothing in it." became "..., and reporting a comment (DOM-REPORT)."
- Marking and unmarking are activity entries (answer_marked, answer_unmarked); alternative: none (DOM-ACTIVITY)
- Reports leave no activity. POL-ACTIVITY-COMPLETE exceptions: "muting and unmuting, which concern nobody else; reading;" became "muting and unmuting, which concern nobody else; reporting a comment and removing a report, which only the sender and the admins may know of (POL-REPORT-CONFIDENTIAL); reading;"
- Muting does not hide reports. POL-MUTED-SILENT: added "The page Reports is a list of open work, not news (DOM-REPORT)." before "Everywhere else, ..."
- "Send report" and "Done" ask first; alternative: act at once (POL-CONFIRM-FINAL, which now names both)
- Admins see all reports of the team, also on their own comments; alternative: hide those from them (POL-REPORT-CONFIDENTIAL)
- A person may report the same comment repeatedly; alternative: one open report each (DOM-REPORT)
- Own comments cannot be reported (400); reasons are trimmed (API-REPORTS)
- Done deletes the report for good, no history or paging of reports; alternative: keep resolved ones (DOM-REPORT, REPORT-PAGE)

apps/react-vite/.gitignore:39:mocked-db.json	apps/react-vite/mocked-db.json
.env
.env.example
.env.example-e2e
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react; ursus new --help | tail -30; ursus new feature --help | head -30
````
<details><summary>result, 3299 chars</summary>

````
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
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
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
      --assert <PROPERTY>      
... [799 more characters]
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react
T='cd apps/react-vite && yarn vitest run'
H="$T src/testing/mocks/handlers/__tests__/home.test.ts"
P="$T src/app/routes/app/__tests__/home.test.tsx"
ursus new feature HOME --title "See what is going on at the home page" --description "The page behind Dashboard (/app): news of the team's discussions, replying to them there, and the team in numbers, in apps/react-vite including the mocked API." --parent APP
ursus new domain DOM-HOME --parent HOME --title "News and the team in numbers" --statement "News are, for one user, the published discussions of their team whose last comment (of two at the same moment the later recorded) was written by somebody else, at most seven times 24 hours ago, without the discussions they muted (POL-MUTED-SILENT): the five with the newest such comment, newest first. A discussion in which the user wrote last is therefore not news (decided for the owner). Closed discussions can be news. The numbers count what the team has: its published discussions, those of them without an answer (open questions, closed ones included), the comments of these discussions, and the team's members, the user included. Drafts count for nobody, their author included (decided for the owner); muted and closed discussions count like any other, since a number of what the team has points out no news." --verification "$H" --assert "as HOME-API verifies" --link constrains:HOME
ursus new api_contract API-HOME --parent HOME --title "GET /home" --statement "GET {API_URL}/home answers 200 \`{ news: [{ discussionId, title, lastCommentBy, lastCommentAt, closed }], numbers: { discussions, openQuestions, comments, members } }\`, both as DOM-HOME says for the caller. \`lastCommentBy\` is first and last name of the writer of the last comment (POL-FORMER-MEMBER), \`lastCommentAt\` its time in milliseconds, \`closed\` whether the discussion is closed (added for the owner, so that no reply is offered to a closed one). The numbers are exact. 401 signed out. Type Home in src/types/api.ts." --verification "$H" --assert "as HOME-API verifies" --link implements:DOM-HOME
ursus new behavior HOME-API --parent HOME --title "The mocked API answers news and numbers" --expectation "When a signed-in user asks GET /home, the mocked API answers as API-HOME says." --verification "$H" --assert "401 signed out" --assert "five news, newest first, whatever the order of recording" --assert "an item has id, title, name and time of the last comment, and closed" --assert "not news: the caller wrote last, older than seven days, no comment, draft, muted by the caller (not by others), other team" --assert "a writer who left is Former member" --assert "numbers leave out drafts and other teams, count muted and closed ones, old and own comments, discussions without an answer, all members" --link implements:API-HOME
ursus new behavior HOME-PAGE --parent HOME --title "The home page shows news and the team in numbers" --expectation "When a signed-in user, of any role, ope
... [3490 more characters]
````
<details><summary>result, 11145 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-PAGE.json
created nodes/behaviors/HOME-REPLY.json
linked
formatted nodes/behaviors/FORM-DISCARD.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 67 node(s))
Changed: FORM-DISCARD, HOME, DOM-HOME, API-HOME, HOME-API, HOME-PAGE, HOME-REPLY
Changed, but not in what they say: POL-DISC-CODE, APP
Nothing else is reached.
# HOME-REPLY [behavior]: Reply to a discussion from the home page

{
  "expectation": "When a user clicks `Reply` at a news item, a form opens right there with `Your reply`, `Send` and `Cancel`; `Send` adds the text as a comment to that discussion.",
  "constraints": [
    "Sending raises no success message (POL-NO-SUCCESS-MSG, decided for the owner: only creating a comment on the discussion's page has one). The form closes and news and numbers are asked anew, so the discussion leaves the news (DOM-HOME). An empty reply is not sent.",
    "A closed discussion has no `Reply` (DOM-DISC-CLOSED).",
    "One reply form is open at a time: `Reply` at another item closes the open one first, which asks if something is written (POL-FORM-DISCARD), as `Cancel`, leaving the page, reload and tab close do (FORM-DISCARD).",
    "A form with text stays when its discussion drops out of the news, and a reply that succeeds late never closes another form."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/home.test.tsx",
      "asserts": [
        "Send adds the comment with no message and the news and numbers follow",
        "empty is not sent",
        "a closed discussion has no Reply",
        "Cancel closes an unchanged form at once and asks for a written one; Keep editing keeps the text, Discard adds nothing",
        "another Reply asks before a written one is dropped, only one form is open",
        "leaving the page and reload ask while something is written",
        "a late success leaves the next form open, even after its item left the news"
      ]
    }
  ]
}

Rules: POL-DISC-CODE [inherited], POL-DRAFT-PRIVATE [inherited], POL-FORM-DISCARD [inherited], POL-NO-SUCCESS-MSG [inherited], POL-CONFIRM-FINAL [inherited], POL-COUNTS [inherited], POL-FORMER-MEMBER [inherited], DOM-DISC-CLOSED [inherited], POL-ACTIVITY-COMPLETE [inherited], POL-MUTED-SILENT [inherited], POL-TIMES [in
... [8645 more characters]
````
</details>

The graph is clean. Next I'm breaking each stated property in the source, one at a time, to confirm a test catches it.


**17. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess,sys
H='src/testing/mocks/handlers/home.ts';N='src/features/home/components/news-list.tsx';I='src/components/ui/form/inline-form.tsx';R='src/features/comments/components/reply-comment.tsx';G='src/features/home/api/get-home.ts';C='src/features/comments/api/create-comment.ts';T='src/features/home/components/team-numbers.tsx'
M=[(H,"error) {\n        return HttpResponse.json({ message: error }, { status: 401 });","false) {\n        return HttpResponse.json({ message: error }, { status: 401 });"),
(H,"NEWS_SIZE = 5","NEWS_SIZE = 6"),(H,"7 * 24","8 * 24"),(H,"7 * 24","6 * 24"),
(H,"b.lastCommentAt - a.lastCommentAt","a.lastCommentAt - b.lastCommentAt"),
(H,"comment.createdAt >= last.createdAt","comment.createdAt <= last.createdAt"),
(H,"last.authorId === user?.id ||",""),(H,"isMuted(discussion.id, user?.id)","false"),
(H,"isMuted(discussion.id, user?.id)","db.mute.count({where:{discussionId:{equals:discussion.id}}})>0"),
(H,".filter(({ draft }) => !draft)",""),
(H,"findMany({ where: { teamId: { equals: user?.teamId } } })","getAll()"),
(H,".filter(({ discussionId }) => ids.has(discussionId))",""),
(H,"!answerId).length","answerId).length"),
(H,"count({\n            where: { teamId: { equals: user?.teamId } },\n          })","count()"),
(H,"closed: discussion.closed","closed: false"),
(N,"!isReplying && !item.closed","!isReplying"),
(N,"state.replying\n        ? { ...state, next: item }","false\n        ? { ...state, next: item }"),
(N,"? [...news, replying]","? news"),
(I,"if (isClosing && !isDirty) onClose();","if (isClosing) onClose();"),
(I,"useUnloadGuard(isDirty);","useUnloadGuard(false);"),
(I,"{isDirty && <NavigationGuard onDiscard={onClose} />}",""),
(I,"setCancelled(false);\n          onKeep","onClose();\n          onKeep"),
(R,"{ onSuccess: onClose }","{}"),
(R,"const createCommentMutation = useCreateComment({ discussionId });","const createCommentMutation = useCreateComment({ discussionId, mutationConfig: { onSuccess: () => useNotifications.getState().addNotification({type:'success',title:'x'}) } });"),
(G,"gcTime: 0,",""),(C,"queryClient.invalidateQueries({ queryKey: ['home'] });",""),
(T,"formatCount(numbers.members, 'member')","`${numbers.members} members`"),
]
for f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    t=s.replace(a,b,1)
    if 'useNotifications' in b: t="import { useNotifications } from '@/components/ui/notifications';\n"+t
    open(f,'w').write(t)
    r=subprocess.run('yarn -s vitest run src/testing/mocks/handlers/__tests__/home.test.ts src/app/routes/app/__tests__/home.test.tsx',shell=True,capture_output=True,text=True)
    open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],repr(a[:40]),'->',repr(b[:30]))
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 2909 chars</summary>

````
caught home.ts 'error) {\n        return HttpResponse.jso' -> 'false) {\n        return HttpRe'
caught home.ts 'NEWS_SIZE = 5' -> 'NEWS_SIZE = 6'
caught home.ts '7 * 24' -> '8 * 24'
caught home.ts '7 * 24' -> '6 * 24'
caught home.ts 'b.lastCommentAt - a.lastCommentAt' -> 'a.lastCommentAt - b.lastCommen'
caught home.ts 'comment.createdAt >= last.createdAt' -> 'comment.createdAt <= last.crea'
caught home.ts 'last.authorId === user?.id ||' -> ''
caught home.ts 'isMuted(discussion.id, user?.id)' -> 'false'
caught home.ts 'isMuted(discussion.id, user?.id)' -> 'db.mute.count({where:{discussi'
caught home.ts '.filter(({ draft }) => !draft)' -> ''
caught home.ts 'findMany({ where: { teamId: { equals: us' -> 'getAll()'
caught home.ts '.filter(({ discussionId }) => ids.has(di' -> ''
caught home.ts '!answerId).length' -> 'answerId).length'
caught home.ts 'count({\n            where: { teamId: { e' -> 'count()'
caught home.ts 'closed: discussion.closed' -> 'closed: false'
caught news-list.tsx '!isReplying && !item.closed' -> '!isReplying'
caught news-list.tsx 'state.replying\n        ? { ...state, nex' -> 'false\n        ? { ...state, ne'
caught news-list.tsx '? [...news, replying]' -> '? news'
caught inline-form.tsx 'if (isClosing && !isDirty) onClose();' -> 'if (isClosing) onClose();'
caught inline-form.tsx 'useUnloadGuard(isDirty);' -> 'useUnloadGuard(false);'
caught inline-form.tsx '{isDirty && <NavigationGuard onDiscard={' -> ''
caught inline-form.tsx 'setCancelled(false);\n          onKeep' -> 'onClose();\n          onKeep'
caught reply-comment.tsx '{ onSuccess: onClose }' -> '{}'
caught reply-comment.tsx 'const createCommentMutation = useCreateC' -> 'const createCommentMutation = '
caught get-home.ts 'gcTime: 0,' -> ''
caught create-comment.ts 'queryClient.invalidateQueries({ queryKey' -> ''
caught team-numbers.tsx "formatCount(numbers.members, 'member')" -> '`${numbers.members} members`'
 M src/app/routes/app/dashboard.tsx
 M src/components/ui/form/form-drawer.tsx
 M src/components/ui/form/index.ts
 M src/features/comments/api/create-comment.ts
 M src/testing/mocks/handlers/index.ts
 M src/types/api.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/behaviors/FORM-DISCARD.json
 M ../../specgraph/nodes/features/APP.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
?? src/app/routes/app/__tests__/home.test.tsx
?? src/components/ui/form/inline-form.tsx
?? src/components/ui/form/use-unload-guard.ts
?? src/features/comments/components/reply-comment.t
... [409 more characters]
````
</details>

All 27 deliberate breakages were caught. Next is a quick check in a real browser.


**18. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .env e2e/tests/smoke.spec.ts | head -40; cp mocked-db.json /tmp/mdb.bak 2>/dev/null; (yarn -s vite --port 3000 --strictPort >/tmp/vite.log 2>&1 &) ; sleep 6; tail -5 /tmp/vite.log; npm root -g
````
<details><summary>result, 1499 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueimport { test, expect } from '@playwright/test';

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

  VITE v5.2.11  ready in 133 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
/opt/node22/lib/node_modules
````
</details>

**19. Bash** 
````
cd /tmp; mkdir -p shot && cat > shot/s.mjs <<'EOF'
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }).catch(() => chromium.launch());
const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
const errors = [];
p.on('pageerror', (e) => errors.push(e.message));
const U = 'http://localhost:3000';
await p.goto(U + '/auth/register');
await p.getByLabel('First Name').fill('Sam');
await p.getByLabel('Last Name').fill('Doe');
await p.getByLabel('Email Address').fill('sam@example.com');
await p.getByLabel('Password').fill('password123');
await p.getByLabel('Team Name').fill('T');
await p.getByRole('button', { name: 'Register' }).click();
await p.getByText('Nothing new').waitFor();
// a teammate comments on a discussion
await p.evaluate(() => {
  const d = JSON.parse(localStorage.getItem('msw-db'));
  const me = d.user[0];
  d.user.push({ ...me, id: 'ann', firstName: 'Ann', lastName: 'Lee', email: 'a@x.io', role: 'USER' });
  d.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', authorId: me.id, teamId: me.teamId, pinned: false, draft: false, closed: false, answerId: '', createdAt: Date.now() - 9000 }];
  d.comment = [{ id: 'c1', body: 'hi', authorId: 'ann', discussionId: 'd1', createdAt: Date.now() - 5000 }];
  localStorage.setItem('msw-db', JSON.stringify(d));
});
await p.reload();
await p.getByRole('button', { name: 'Reply' }).click();
await p.getByLabel('Your reply').fill('Count me in');
await p.screenshot({ path: '/tmp/shot/home.png' });
await p.getByRole('button', { name: 'Send' }).click();
await p.getByText('Nothing new').waitFor();
await p.getByText('2 comments').waitFor();
console.log('ok', errors);
await b.close();
EOF
node shot/s.mjs
````
<details><summary>result, 52 chars</summary>

````
ok []
Shell cwd was reset to /work/bulletproof-react
````
</details>

**20. Read** 
````
{
 "file_path": "/tmp/shot/home.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react; pkill -f "vite --port 3000"
sed -i 's/as HOME-API verifies/as DOM-HOME states/' specgraph/nodes/domains/DOM-HOME.json; sed -i 's/as HOME-API verifies/as API-HOME states/' specgraph/nodes/api_contracts/API-HOME.json
ursus fmt; ursus check --strict; ursus fmt --check
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs. graph: closed discussions (minor, guessed).** "Each has a button Reply" meets DOM-DISC-CLOSED (no new comments, not offered). Wanted: the request or graph to say which. Did: closed ones stay in News without Reply; added `closed` to the `GET /home` items, which the request did not list.
- **Request wording: "somebody else commented most recently" (minor, guessed).** Could mean "the last comment is somebody else's" or "rank by others' comments, ignoring mine". Did: the first, so that "who wrote last" is literally true; a reply removes the item.
- **Graph: POL-NO-SUCCESS-MSG (minor, guessed).** "creating ... a comment" has a success message "at those actions only"; unclear whether a reply from another page is that action. Did: no message.
- **Graph: FORM-DISCARD only knew drawer forms (minor).** Its constraint named FormDrawer as the way for any closable form. Did: added InlineForm and reworded the node.
- **Tests: mocked DB persists across the tests of one file (minor).** `resetDb` only clears localStorage, so `db.comment.getAll()` returned earlier tests' rows; three new tests failed. Did: filtered by discussion.
- **Prettier over all of `src` rewrote `src/index.css` (minor).** Unrelated reformatting; reverted.
EOF
cd apps/react-vite && yarn -s vitest run 2>&1 | grep -E "Test Files|Tests  |FAIL"; yarn -s check-types && echo types ok; yarn -s lint && echo lint ok; cd ../..; git status --short
git add -A apps specgraph && git commit -q -F - <<'EOF'
Show news and the team in numbers on the home page

- GET /home: the five discussions somebody else commented last, and the
  team's discussions, open questions, comments and members
- /app: News with Reply in place, Your team
- InlineForm: the discard guard for forms inside a page
- Graph: feature HOME; FORM-DISCARD covers forms inside a page

Open decisions:
- News only where somebody else wrote last, so replying removes the item; alternative: rank by others' comments even after my own (DOM-HOME)
- Closed discussions stay in News without Reply, so GET /home items also have `closed`; alternative: leave them out (API-HOME, HOME-REPLY)
- Drafts count in no number, the author's own included; muted and closed ones count (DOM-HOME)
- A reply raises no success message; alternative: "Comment Created" (HOME-REPLY)
- One reply form open at a time; alternative: several (HOME-REPLY)
- FORM-DISCARD: "Built into FormDrawer (src/components/ui/form), which learns of changes and sending from `Form`; a form that can be closed uses these two." became "Built into FormDrawer for forms in a drawer and InlineForm for forms inside a page (both in src/components/ui/form), wh
... [243 more characters]
````
<details><summary>result, 1607 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
 Test Files  43 passed (43)
      Tests  191 passed (191)
types ok
lint ok
 M apps/react-vite/src/app/routes/app/dashboard.tsx
 M apps/react-vite/src/components/ui/form/form-drawer.tsx
 M apps/react-vite/src/components/ui/form/index.ts
 M apps/react-vite/src/features/comments/api/create-comment.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/types/api.ts
 M specgraph/graph.json
 M specgraph/nodes/behaviors/FORM-DISCARD.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-DISC-CODE.json
?? apps/react-vite/src/app/routes/app/__tests__/home.test.tsx
?? apps/react-vite/src/components/ui/form/inline-form.tsx
?? apps/react-vite/src/components/ui/form/use-unload-guard.ts
?? apps/react-vite/src/features/comments/components/reply-comment.tsx
?? apps/react-vite/src/features/home/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? apps/react-vite/src/testing/mocks/handlers/home.ts
?? specgraph/nodes/api_contracts/API-HOME.json
?? specgraph/nodes/behaviors/HOME-API.json
?? specgraph/nodes/behaviors/HOME-PAGE.json
?? specgraph/nodes/behaviors/HOME-REPLY.json
?? specgraph/nodes/domains/DOM-HOME.json
?? specgraph/nodes/features/HOME.json
 specgraph/nodes/domains/DOM-HOME.json              |  20 ++
 specgraph/nodes/features/APP.json                  |   3 +-
 specgraph/nodes/features/HOME.json                 |  16 ++
 specgraph/nodes/policies/POL-DISC-CODE.json        |   3 +-
 26 files changed, 1005 insertions(+), 17 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

The Dashboard page now shows **News** and **Your team** below the greeting, backed by a new `GET /home` in the mocked API. The role text that was already there stays underneath. It's committed as one commit, code and spec graph together.

**What you get**
- **News:** up to five discussions with a comment from the last seven days, each with a title link, who wrote last and when, and **Reply**. It says "Nothing new" when there are none.
- **Reply:** opens in place with "Your reply", **Send** and **Cancel**. If you've typed something, cancelling, leaving the page or opening another reply asks before discarding it.
- **Your team:** discussions, open questions, comments and members. Numbers above 99 show as "99+", as elsewhere in the app.

**Decisions for you to check**
- **What counts as news:** only discussions where somebody else wrote last, so replying removes the item. The other reading of your wording is to rank by other people's comments even after you've replied.
- **Closed discussions:** they appear in News but without Reply, because closed discussions take no new comments. To support this, each `news` item has an extra `closed` field you didn't ask for.
- **Existing rules applied:** muted discussions don't appear in News but still count in the numbers. Drafts count in no number, not even your own.
- **No success message:** sending a reply just closes the form and updates the page.
- **One reply at a time:** only one reply form can be open.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 191 of 191 pass |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `ursus sync` | ok |
| Deliberately breaking the new code (27 changes) | the new tests caught all of them |
| Register, reply and send in Chromium | worked, no page errors |

I didn't run the Playwright end-to-end suite (`e2e/`).

**Something I noticed and didn't change:** in the mocked API, `POST /comments` lets the request body overwrite `authorId`, so a client could post as someone else. It's worth fixing, especially if the real backend is modelled on it.

The work log is in `/work/handoff/worklog.md`.
