# 1 / s5


**1. Bash** 
````
git log --oneline|head -5 && git status --short && ls -a . specgraph .claude/skills apps/react-vite /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 14858 chars</summary>

````
c874ae2 feat(react-vite): answers and reports for comments
5684dfa feat(react-vite): activity page, muting discussions, relative times
db89b59 feat(react-vite): closed discussions, publish confirmation, comment counts, former members
64a4885 feat(react-vite): discussion drafts, discard-changes dialog
99af1c6 Initial commit
.:
.
..
.claude
.git
.github
.gitignore
.husky
AGENTS.md
LICENSE
README.md
apps
docs
package.json
specgraph

.claude/skills:
.
..
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

apps/react-vite:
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

specgraph:
.
..
graph.json
nodes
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
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices
... [12358 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json; ls specgraph/nodes; ursus stats; ursus check --strict; cd /opt/ursus/docs; ls; cat workflow.md
````
<details><summary>result, 18693 chars</summary>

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
      "id": "DOM-DISC-DRAFT",
      "path": "nodes/domains/DOM-DISC-DRAFT.json",
      "expectedType": "domain"
    },
    {
      "id": "POL-DRAFT-PRIVATE",
      "path": "nodes/policies/POL-DRAFT-PRIVATE.json",
      "expectedType": 
... [16193 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes && for f in features/* policies/* ; do echo "== $f"; jq -c 'del(.metadata,.schemaVersion)' $f; done
````
<details><summary>result, 15170 chars</summary>

````
== features/ACTIVITY.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ACTIVITY","type":"feature","title":"Activity and muting","description":"The Activity page, which shows what happened in the team's discussions, and muting a discussion, including the mocked API.","links":{"contains":["DOM-ACTIVITY","DOM-DISC-MUTE","API-DISC-MUTE","API-ACTIVITY","ACT-API","DISC-API-MUTE","ACT-UI","DISC-MUTE-UI"]}}
== features/ANSWERS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ANSWERS","type":"feature","title":"Answers","description":"Marking a comment as the answer to a discussion, including the mocked API.","links":{"contains":["DOM-ANSWER","API-ANSWER","ANSWER-API","ANSWER-UI"]}}
== features/APP.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"APP","type":"feature","title":"Team discussion app","description":"The team collaboration app in apps/react-vite, with the mocked API that stands in for its backend. Rules that constrain this feature hold for the whole product.","links":{"contains":["DISC","FORM-DRAWER-DISCARD","MEMBER-FORMER","ACTIVITY","ANSWERS","REPORTS","POL-REPORT-PRIVATE"]}}
== features/DISC.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DISC","type":"feature","title":"Find and pin discussions","description":"Search, sort, linkable list state, pinning, drafts, closing and comment counts on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend.","links":{"contains":["DISC-API-LIST","DISC-API-PIN","DISC-API-WRITE","DISC-SEARCH","DISC-EMPTY","DISC-SORT","DISC-LINKS","DISC-LINK-LOGIN","DISC-PIN-UI","DISC-FRESH","DOM-DISC-LIST","DOM-DISC-PIN","API-DISC-LIST","API-DISC-PIN","DEC-DISC-URL","DOM-DISC-DRAFT","API-DISC-DRAFT","DISC-API-DRAFT","DISC-DRAFT-UI","DISC-DRAFT-SESSION","DOM-DISC-CLOSE","API-DISC-CLOSE","DISC-API-CLOSE","DISC-CLOSE-UI","DISC-COMMENT-COUNT"]}}
== features/REPORTS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"REPORTS","type":"feature","title":"Reports","description":"Reporting comments to the admins and the Reports page, including the mocked API.","links":{"contains":["DOM-REPORT","API-REPORT","REPORT-API","REPORT-UI","REPORTS-PAGE"]}}
== policies/POL-ACTIVITY.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"POL-ACTIVITY","type":"policy","title":"Whatever anybody does in a discussion is in the activity","statement":"Whatever anybody does in a discussion shows up
... [12670 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && git ls-files src e2e | grep -v '\.stories' ; cat package.json | head -30; cat src/app/routes/app/dashboard.tsx src/app/router.tsx src/config/paths.ts
````
<details><summary>result, 14043 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/__tests__/activity.test.tsx
src/app/routes/app/__tests__/former-member.test.tsx
src/app/routes/app/__tests__/reports.test.tsx
src/app/routes/app/__tests__/times.test.tsx
src/app/routes/app/activity.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-answer.test.tsx
src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
src/app/routes/app/discussions/__tests__/discussions-confirm.test.tsx
src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-mute.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/reports.tsx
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
src/co
... [11543 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/specgraph/nodes && for f in domains/* api_contracts/* decisions/* behaviors/ACT* behaviors/DISC-FRESH* behaviors/MEMBER* behaviors/DISC-COMMENT* behaviors/DISC-API-WRITE* behaviors/ANSWER* behaviors/DISC-DRAFT-SESSION* behaviors/FORM*; do echo "== $f"; jq -c 'del(.metadata,.schemaVersion,."$schema")' $f; done
````
<details><summary>result, 27798 chars</summary>

````
== domains/DOM-ACTIVITY.json
{"id":"DOM-ACTIVITY","type":"domain","title":"Activity entry","statement":"The activity is the record of what was done in a team's discussions. An entry has a type, the person who did it, the discussion and the time. The types: `discussion_created` (created published, or a draft published), `discussion_edited` (title or body changed), `discussion_closed`, `discussion_reopened`, `discussion_pinned`, `discussion_unpinned`, `comment_added`, `comment_deleted`, `answer_marked` (also when it replaces another), `answer_unmarked`, `comment_reported`, `report_done`. The two about reports are confidential (POL-REPORT-PRIVATE): only the person who reported and the admins of the team see them. A request that is refused or changes nothing makes no entry. Nothing done to a draft makes one: a draft is not yet the team's, and publishing is its creation. When a discussion is deleted its entries go too. Actions from before the activity existed have none. Decided for the owner: pinning and unpinning are entries, with types of their own.","verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/activity.test.ts src/testing/mocks/handlers/__tests__/answers.test.ts src/testing/mocks/handlers/__tests__/reports.test.ts","asserts":["each action makes one entry of its type with its actor","refused requests and requests that change nothing make none","a draft makes none until published","deleting a discussion removes its entries and no others","answer entries (answers.test.ts) and report entries (reports.test.ts)"]}]}
== domains/DOM-ANSWER.json
{"id":"DOM-ANSWER","type":"domain","title":"Answer of a discussion","statement":"A comment of a discussion can be marked as its answer. A discussion has one answer at most: marking another comment replaces it. It is `answered` while it has one. The person who started the discussion and the ADMINs of its team mark and unmark; nobody else. A deleted comment is no answer any more. A closed discussion's answer stays as it is (POL-CLOSED-FROZEN).","verification":[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/answers.test.ts","asserts":["one answer per discussion, replaced by the next, others keep theirs","starter and admins only","deleting the answer leaves the discussion unanswered"]}]}
== domains/DOM-DISC-CLOSE.json
{"id":"DOM-DISC-CLOSE","type":"domain","title":"Closed discussion","statement":"A discussion is open or closed (`clos
... [25298 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cd testing && cat mocks/handlers/activity.ts mocks/activity.ts mocks/handlers/comments.ts mocks/handlers/index.ts mocks/utils.ts mocks/db.ts test-utils.tsx setup-tests.ts data-generators.ts
````
<details><summary>result, 24396 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';
import { ActivityType } from '@/types/api';

import { isMuted } from '../activity';
import { db } from '../db';
import { findAuthor, networkDelay, parsePage, requireAuth } from '../utils';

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

      const titles = new Map(
        db.discussion
          .findMany({ where: { teamId: { equals: user?.teamId } } })
          .filter((discussion) => !isMuted(discussion.id, user?.id))
          .map((discussion) => [discussion.id, discussion.title]),
      );

      const matches = db.activity
        .getAll()
        .filter((entry) => titles.has(entry.discussionId))
        // before counting: `total` must not betray a report
        .filter(
          (entry) =>
            !entry.confidentialTo ||
            entry.confidentialTo === user?.id ||
            user?.role === 'ADMIN',
        )
        // reversed first, so that of two in the same millisecond the later leads
        .reverse()
        .sort((a, b) => b.createdAt - a.createdAt);

      const data = matches
        .slice(PAGE_SIZE * (page - 1), PAGE_SIZE * page)
        .map(({ id, type, actorId, discussionId, createdAt }) => {
          const actor = findAuthor(actorId, user?.teamId);
          return {
            id,
            type: type as ActivityType,
            actorName: `${actor.firstName} ${actor.lastName}`,
            discussionId,
            discussionTitle: titles.get(discussionId),
            createdAt,
          };
        });

      return HttpResponse.json({
        data,
        meta: {
          page,
          total: matches.length,
          totalPages: Math.ceil(matches.length / PAGE_SIZE),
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
import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

// whatever anybody does in a discussion goes through here
export const recordActivity = async (
  type: ActivityType,
  actorId: string | undefined,
  dis
... [21896 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat features/comments/components/create-comment.tsx features/comments/api/*comment*.ts features/comments/api/mark-answer.ts features/activity/api/get-activity.ts features/activity/components/activity-list.tsx app/routes/app/activity.tsx utils/format.ts
````
<details><summary>result, 11591 chars</summary>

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
  isOffered: boolean;
};

export const CreateComment = ({
  discussionId,
  isOffered,
}: CreateCommentProps) => {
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
      isOffered={isOffered}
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
}): Promise<Commen
... [9091 more characters]
````
</details>

**8. Bash** 
````
cat components/ui/form/form.tsx components/ui/form/form-drawer.tsx components/ui/form/form-guard.ts components/ui/form/textarea.tsx components/ui/form/field-wrapper.tsx components/ui/form/discard-changes-dialog.tsx components/layouts/dashboard-layout.tsx app/routes/app/root.tsx
````
<details><summary>result, 20126 chars</summary>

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

import { useReportToFormGuard } from './form-guard';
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
  const { error, formItemId } = useFormField();

 
... [17626 more characters]
````
</details>

**9. Bash** 
````
cat testing/mocks/handlers/users.ts testing/mocks/handlers/discussions.ts; cat testing/mocks/handlers/__tests__/activity.test.ts; cat app/routes/app/__tests__/activity.test.tsx
````
<details><summary>result, 27196 chars</summary>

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
      // whoever was just removed is not in the team any more
      return HttpResponse.json(result && formerMember());
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.message || 'S
... [24696 more characters]
````
</details>

**10. Bash** 
````
cat lib/auth.tsx lib/react-query.ts lib/api-client.ts types/api.ts features/discussions/api/{delete,create,publish,close}-discussion.ts features/users/api/delete-user.ts features/discussions/api/mute-discussion.ts features/discussions/api/update-discussion.ts; cat testing/mocks/handlers/reports.ts | sed -n 1,200p | grep -n "http\." 
````
<details><summary>result, 15282 chars</summary>

````
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { configureAuth } from 'react-query-auth';
import { Navigate, useLocation } from 'react-router';
import { z } from 'zod';

import { paths } from '@/config/paths';
import { AuthResponse, User } from '@/types/api';

import { api } from './api-client';

// api call definitions for auth (types, schemas, requests):
// these are not part of features as this is a module shared across features

const getUser = async (): Promise<User> => {
  const response = await api.get('/auth/me');

  return response.data;
};

const logout = (): Promise<void> => {
  return api.post('/auth/logout');
};

export const loginInputSchema = z.object({
  email: z.string().min(1, 'Required').email('Invalid email'),
  password: z.string().min(5, 'Required'),
});

export type LoginInput = z.infer<typeof loginInputSchema>;
const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
  return api.post('/auth/login', data);
};

export const registerInputSchema = z
  .object({
    email: z.string().min(1, 'Required'),
    firstName: z.string().min(1, 'Required'),
    lastName: z.string().min(1, 'Required'),
    password: z.string().min(5, 'Required'),
  })
  .and(
    z
      .object({
        teamId: z.string().min(1, 'Required'),
        teamName: z.null().default(null),
      })
      .or(
        z.object({
          teamName: z.string().min(1, 'Required'),
          teamId: z.null().default(null),
        }),
      ),
  );

export type RegisterInput = z.infer<typeof registerInputSchema>;

const registerWithEmailAndPassword = (
  data: RegisterInput,
): Promise<AuthResponse> => {
  return api.post('/auth/register', data);
};

const authConfig = {
  userFn: getUser,
  loginFn: async (data: LoginInput) => {
    const response = await loginWithEmailAndPassword(data);
    return response.user;
  },
  registerFn: async (data: RegisterInput) => {
    const response = await registerWithEmailAndPassword(data);
    return response.user;
  },
  logoutFn: logout,
};

const userKey = ['authenticated-user'];

const auth = configureAuth({ ...authConfig, userKey });

export const { useUser, AuthLoader } = auth;

// what one user was shown (their drafts, say) must not be shown to the next one
const useForgetData = () => {
  const queryClient = useQueryClient();
  return React.useCallback(
    () =>
      queryClient.removeQueries({
        predicate: (query) => query.queryKey[0] !== userKey[0
... [12782 more characters]
````
</details>

I've read the graph rules and the code. Next I'll build `GET /home` and the two new sections of the home page, then the tests and graph nodes.


**11. Bash** 
````
mkdir -p features/home/api features/home/components && python3 - <<'EOF'
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f, 'w').write(s.replace(a, b, 1))

sub('types/api.ts', "export type Comment = Entity<{", """export type News = {
  discussionId: string;
  title: string;
  lastCommentBy: string;
  lastCommentAt: number;
};

export type TeamNumbers = {
  discussions: number;
  openQuestions: number;
  comments: number;
  members: number;
};

export type Home = {
  news: News[];
  numbers: TeamNumbers;
};

export type Comment = Entity<{""")

sub('testing/mocks/handlers/index.ts', "import { discussionsHandlers } from './discussions';\n", "import { discussionsHandlers } from './discussions';\nimport { homeHandlers } from './home';\n")
sub('testing/mocks/handlers/index.ts', "  ...discussionsHandlers,\n", "  ...discussionsHandlers,\n  ...homeHandlers,\n")

sub('features/comments/api/create-comment.ts', "      queryClient.invalidateQueries({ queryKey: ['discussions'] });\n", "      queryClient.invalidateQueries({ queryKey: ['discussions'] });\n      // the home page shows the number of comments\n      queryClient.invalidateQueries({ queryKey: ['home'] });\n")
sub('components/ui/form/index.ts', "", "") 
EOF
cat > testing/mocks/handlers/home.ts <<'EOF'
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { isMuted } from '../activity';
import { db } from '../db';
import { findAuthor, isAnswered, networkDelay, requireAuth } from '../utils';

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

      // published only: a draft is not yet the team's, and nobody else may
      // learn about it from a number
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user?.teamId } } })
        .filter((discussion) => !discussion.draft);
      const commentsOf = new Map(
        discussions.map((discussion) => [
          discussion.id,
          db.comment.findMany({
            where: { discussionId: { equals: discussion.id } },
          }),
        ]),
      );
      const since = Date.now() - NEWS_AGE;

      const news = discussions
        .filter((discussion) => !isMuted(discussion.id, user?.id))
        .flatMap((discussion) => {
          const [last] = commentsOf
            .get(discussion.id)!
            .filter((comment) => comment.authorId !== user?.id)
            // reversed first, so that of two in the same millisecond the later leads
            .reverse()
            .sort((a, b) => b.createdAt - a.createdAt);
          return last && last.createdAt >= since ? [{ discussion, last }] : [];
        })
        .sort((a, b) => b.last.createdAt - a.last.createdAt)
        .sli
... [11211 more characters]
````
<details><summary>result, 3084 chars</summary>

````
1:export * from './form';
2:export * from './input';
3:export * from './select';
4:export * from './textarea';
5:export * from './form-drawer';
6:export * from './label';
7:export * from './switch';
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
    queryKey: ['discussions', discussionId],
    queryFn: () => getDiscussion({ discussionId }),
  });
};

type UseDiscussionOptions = {
  discussionId: string;
  queryConfig?: QueryConfig<typeof getDiscussionQueryOptions>;
};

export const useDiscussion = ({
  discussionId,
  queryConfig,
}: UseDiscussionOptions) => {
  return useQuery({
    ...getDiscussionQueryOptions(discussionId),
    ...queryConfig,
  });
};
import { test as setup, expect } from '@playwright/test';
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
  await page.getB
... [584 more characters]
````
</details>

**12. Bash** 
````
mkdir -p src/testing/mocks/handlers/__tests__ && cat > src/testing/mocks/handlers/__tests__/home.test.ts <<'EOF'
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const HOUR = 60 * 60 * 1000;
const WEEK = 7 * 24 * HOUR;

const setup = async () => {
  const me = await createUser({ role: 'ADMIN' });
  const bo = await createUser({
    role: 'USER',
    teamId: me.teamId,
    firstName: 'Bo',
    lastName: 'Kim',
  });
  await loginAsUser(me);
  const now = Date.now();

  const add = (title: string, extra: object = {}) =>
    createDiscussion({
      teamId: me.teamId,
      authorId: me.id,
      title,
      createdAt: 1,
      ...extra,
    });
  const comment = (discussionId: string, ago: number, authorId = bo.id) =>
    db.comment.create({
      discussionId,
      authorId,
      body: 'x',
      createdAt: now - ago,
    });

  return { me, bo, now, add, comment };
};

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};
const home = async () => (await request('GET', '/home')).body;
const titles = async () => (await home()).news.map((n: any) => n.title);

test('news: the five where somebody else commented most recently', async () => {
  const { me, now, add, comment } = await setup();
  for (let i = 1; i <= 6; i++) {
    const { id } = await add(`D${i}`);
    comment(id, i * HOUR);
  }
  // an own comment neither lifts a discussion nor is named as the last one
  const d6 = db.discussion.findFirst({ where: { title: { equals: 'D6' } } })!;
  comment(d6.id, 0, me.id);
  const d2 = db.discussion.findFirst({ where: { title: { equals: 'D2' } } })!;
  comment(d2.id, HOUR / 2, me.id);
  // of several comments by others the latest counts
  comment(d2.id, 30 * HOUR);
  const mine = await add('Only mine');
  comment(mine.id, 0, me.id);
  await add('Silent');

  const { news } = await home();

  expect(news.map((n: any) => n.title)).toEqual([
    'D1',
    'D2',
    'D3',
    'D4',
    'D5',
  ]);
  expect(news[1]).toEqual({
    discussionId: d2.id,
    title: 'D2',
    lastCommentBy: 'Bo Kim',
    lastCommentAt: now - 2 * HOUR,
  });
});

test('news: only of the last seven days', async () => {
  const { add, comment } = await setup();
  comment((await add('Just in')).id, WEEK - 60_000);
  comment((await add('Too old')).id, WEEK + 60_000);

  expect(await titles()).toEqual(['Just in']);
});

test('news: not from another team, not what the caller muted', async () => {
  const { me, bo, add, comment } = await setup();
  comment((await add('Foreign', { teamId: 'other' })).id, HOUR);
  const { id } = await add('Muted');
  comment(id, HOUR);
  await request('PUT', `/discussions/${id}/mute`);

  expect(await titles()).toEqual([]);
  // muting is no matter of the numbers, and no matter of anybody else
  expect((await ho
... [9558 more characters]
````
<details><summary>result, 2267 chars</summary>

````
                  [36m</span>[39m
                [36m</button>[39m
              [36m</div>[39m
            [36m</form>[39m
          [36m</li>[39m
        [36m</ul>[39m
        [36m<h2[39m
          [33mclass[39m=[32m"mb-3 mt-8 text-lg font-semibold"[39m
        [36m>[39m
          [0mYour team[0m
        [36m</h2>[39m
        [36m<ul[39m
          [33maria-label[39m=[32m"Your team"[39m
          [33mclass[39m=[32m"flex flex-wrap gap-4"[39m
        [36m>[39m
          [36m<li[39m
            [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
          [36m>[39m
            [0m2 discussions[0m
          [36m</li>[39m
          [36m<li[39m
            [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
          [36m>[39m
            [0m2 open questions[0m
          [36m</li>[39m
          [36m<li[39m
            [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
          [36m>[39m
            [0m2 comments[0m
          [36m</li>[39m
          [36m<li[39m
            [33mclass[39m=[32m"rounded-lg bg-white px-4 py-3 shadow"[39m
          [36m>[39m
            [0m2 members[0m
          [36m</li>[39m
        [36m</ul>[39m
      [36m</div>[39m
    [36m</div>[39m
  [36m</div>[39m
[36m</body>[39m
 ❯ Object.getElementError node_modules/@testing-library/dom/dist/config.js:37:19
 ❯ getElementError node_modules/@testing-library/dom/dist/query-helpers.js:20:35
 ❯ getMultipleElementsFoundError node_modules/@testing-library/dom/dist/query-helpers.js:23:10
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:55:13
 ❯ node_modules/@testing-library/dom/dist/query-helpers.js:95:19
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:237:17
    235|   await screen.findByText('2 comments');
    236| 
    237|   expect(screen.getByLabelText('Your reply')).toHaveValue('Draft');
       |                 ^
    238|   await click('Cancel');
    239|   await click('Discard', question()!);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯

 Test Files  1 failed | 1 passed (2)
      Tests  3 failed | 11 passed (14)
   Start at  15:27:22
   Duration  9.14s (transform 614ms, setup 1.30s, collect 1.51s, tests 9.08s, environment 584ms, prepare 143ms)
````
</details>

**13. Bash** 
````
yarn -s vitest run dashboard 2>&1 | grep -E "✓|×|✕|Error:|❯ src.*test|^\s+[0-9]+\|.*\^|FAIL|Expected|Received" | head -40
````
<details><summary>result, 1367 chars</summary>

````
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx  (8 tests | 3 failed) 6646ms
   ✓ shows the news with link, writer and time, and the numbers 596ms
   ✓ says Nothing new, and stops numbers at 99+ 446ms
   × a reply is added to the discussion, without a success message 1270ms
   × Cancel closes an unchanged form at once and asks about a changed one 912ms
   ✓ leaving the page with a written reply asks first 787ms
   ✓ a closed discussion is news without a Reply 963ms
   ✓ a refused reply stays in the form 922ms
   × what is typed stays when its discussion is no news any more 747ms
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > a reply is added to the discussion, without a success message
AssertionError: expected 103 to be 2 // Object.is equality
- Expected
+ Received
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:130:30
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > Cancel closes an unchanged form at once and asks about a changed one
AssertionError: expected 105 to be 2 // Object.is equality
- Expected
+ Received
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:158:30
 FAIL  src/app/routes/app/__tests__/dashboard.test.tsx > what is typed stays when its discussion is no news any more
TestingLibraryElementError: Found multiple elements with the text of: Your reply
 ❯ src/app/routes/app/__tests__/dashboard.test.tsx:237:17
````
</details>

The three failures are in my tests, not the app. The mock DB isn't reset between tests in a file, and one wait matched text that was already on screen. Fixing both.


**14. Bash** 
````
python3 - <<'EOF'
f='src/app/routes/app/__tests__/dashboard.test.tsx'
s=open(f).read()
s=s.replace("""const reply = async""","""const commentsOf = (discussionId: string) =>
  db.comment.count({ where: { discussionId: { equals: discussionId } } });

const reply = async""")
s=s.replace("""  expect(db.comment.count()).toBe(2);
  expect(useNotifications""","""  expect(commentsOf(discussions[0].id)).toBe(2);
  expect(useNotifications""")
s=s.replace("""  const { user } = await setup(['First', 'Second']);
  await open(user);""","""  const { user, discussions } = await setup(['First', 'Second']);
  await open(user);""",1)
s=s.replace("""  expect(field(first)).toHaveValue('');
  expect(db.comment.count()).toBe(2);""","""  expect(field(first)).toHaveValue('');
  expect(commentsOf(discussions[0].id)).toBe(1);""")
s=s.replace("""  await screen.findByText('2 comments');

  expect(screen.getByLabelText""","""  // the news has loaded anew once the form of the sent reply is gone and the
  // number of comments follows
  await waitFor(() =>
    expect(screen.getAllByLabelText('Your reply')).toHaveLength(1),
  );
  await waitFor(() => expect(items()[0]).toHaveTextContent('Second'));

  expect(screen.getByLabelText""")
open(f,'w').write(s)
EOF
yarn -s vitest run dashboard 2>&1 | grep -E "✓|×|✕|Error:|❯ src.*test|FAIL|Expected|Received|Tests" | head -30
````
<details><summary>result, 604 chars</summary>

````
 ✓ src/app/routes/app/__tests__/dashboard.test.tsx  (8 tests) 7252ms
   ✓ shows the news with link, writer and time, and the numbers 598ms
   ✓ says Nothing new, and stops numbers at 99+ 453ms
   ✓ a reply is added to the discussion, without a success message 1301ms
   ✓ Cancel closes an unchanged form at once and asks about a changed one 943ms
   ✓ leaving the page with a written reply asks first 787ms
   ✓ a closed discussion is news without a Reply 958ms
   ✓ a refused reply stays in the form 955ms
   ✓ what is typed stays when its discussion is no news any more 1255ms
      Tests  8 passed (8)
````
</details>

Tests pass. Now the graph.


**15. Bash** 
````
cd /work/bulletproof-react && ursus new --help | tail -30; cat specgraph/nodes/behaviors/ACT-UI.json
````
<details><summary>result, 3092 chars</summary>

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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ACT-UI",
  "type": "behavior",
  "title": "The Activity page",
  "expectation": "When anyone opens `Activity` in the navigation (/app/activity), they see the entries newest first, 20 per page, each saying who did what in which discussion and when, with a link to the discussion.",
  "constraints": [
    "The words between name and title: `created`, `edited`, `closed`, `reopened`, `pinned`, `unpinned`, `commented on`, `deleted a comment on`, `marked an answer in`, `unmarked the answer in`, `reported a comment on`, `closed a report on a comment on`.",
    "With nothing to show the page says `No activity yet`. A page past the end is replaced in the address by the last page, as the discussion list does.",
    "Others act at any time,
... [592 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/g.py <<'EOF'
import json, subprocess
def u(*a): subprocess.run(['ursus', *a], check=True)
API='cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/home.test.ts'
UI='cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx'
def new(ty, id, title, *a, parent='HOME', verification=None, asserts=()):
    args=['new', ty, id, '--title', title, '--parent', parent, *a, '--verification', verification]
    for x in asserts: args += ['--assert', x]
    u(*args)

u('new','feature','HOME','--title','Home page','--description','The page behind `Dashboard` (/app): the news of the team and the team in numbers, including the mocked API.','--parent','APP')

new('domain','DOM-HOME','News and team numbers','--statement',
 "News and numbers are about the signed-in person's team and about published discussions only: a draft, one's own included, is neither news nor counted (DOM-DISC-DRAFT, POL-DRAFT-PRIVATE). News are the discussions with a comment by somebody else than that person written within the last seven days (7 times 24 hours), except muted ones (POL-MUTED-SILENT); they are ordered by the latest such comment, newest first, and only the first five are news. What the news says about who wrote last and when is that comment's: the person's own comments neither add a discussion, nor move it, nor are named. Closed discussions can be news. The numbers are: discussions; open questions, which are discussions without an answer (DOM-ANSWER), closed ones included; comments of those discussions; and members, the users of the team, the person included. Muted discussions are counted like any other.",
 verification=API, asserts=['only others\' comments make and order the news','seven days','five at most','muted ones are no news but are counted','drafts and other teams are neither news nor counted','a closed discussion without answer is an open question'])

new('api_contract','API-HOME','GET /home','--statement',
 "GET {API_URL}/home answers 200 `{ news: News[], numbers: { discussions, openQuestions, comments, members } }` as DOM-HOME says. Each News is exactly `discussionId`, `title`, `lastCommentBy` (first and last name, `Former member` for someone not in the team) and `lastCommentAt` (milliseconds). The numbers are exact. 401 when signed out.",
 '--link','implements:DOM-HOME', verification=API, asserts=['the fields of an entry','exact numbers above 99','`Former member`','401'])

new('behavior','HOME-API','Mocked API answers the home page','--expectation','When a client requests GET /home, the mocked API answers as DOM-HOME and API-HOME say.',
 '--link','implements:API-HOME','--link','implements:DOM-HOME', verification=API, asserts=['GET /home answers as the contract says'])

new('behavior','HOME-UI','The home page shows news and numbers, with replies','--expectation',
 'When anyone opens `Dashboard` (/app), below the greeting they see under `News` the news of DOM-HOME, each with the title as a link to the discuss
... [3258 more characters]
````
<details><summary>result, 8153 chars</summary>

````
created nodes/features/HOME.json
created nodes/domains/DOM-HOME.json
created nodes/api_contracts/API-HOME.json
created nodes/behaviors/HOME-API.json
created nodes/behaviors/HOME-UI.json
formatted nodes/policies/POL-DRAFT-PRIVATE.json
formatted nodes/policies/POL-FORM-DISCARD.json
formatted nodes/behaviors/FORM-DRAWER-DISCARD.json
formatted nodes/policies/POL-CLOSED-FROZEN.json
formatted nodes/policies/POL-FORMER-MEMBER.json
formatted nodes/policies/POL-MUTED-SILENT.json
formatted nodes/policies/POL-TIMES.json
7 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 66 node(s))
Changed: FORM-DRAWER-DISCARD, HOME, DOM-HOME, API-HOME, HOME-API, HOME-UI
Changed, but not in what they say: APP, POL-DRAFT-PRIVATE, POL-FORM-DISCARD, POL-CLOSED-FROZEN, POL-FORMER-MEMBER, POL-MUTED-SILENT, POL-TIMES
Nothing else is reached.
# HOME-UI [behavior]: The home page shows news and numbers, with replies

{
  "expectation": "When anyone opens `Dashboard` (/app), below the greeting they see under `News` the news of DOM-HOME, each with the title as a link to the discussion, who wrote last and when, and und
  "constraints": [
    "Without news the page says `Nothing new`. The numbers read like `12 discussions`, `3 open questions`, `48 comments` and `5 members` (POL-COUNTS).",
    "A closed discussion has no `Reply` (POL-CLOSED-FROZEN). Whether it is closed the app asks GET /discussions/:id for each entry, on every visit; `Reply` appears once that has answered.",
    "A sent reply closes its form, raises no success message and updates the page. A refused one leaves the form open with what was typed. An empty reply is not sent.",
    "Several reply forms can be open. `Cancel` on a changed one, and leaving the page while any is changed, asks as POL-FORM-DISCARD says.",
    "An entry with an open form stays on the page, after the others, when it is no news any more, so that nothing typed is lost.",
    "Others act at any time, so every visit asks GET /home anew and no earlier answer is shown (gcTime 0)."
  ],
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/app/routes/app/__tests__/dashboard.test.tsx",
      "asserts": [
        "title link, writer and time (POL-TIMES), the four numbers and `Nothing new`",
        "numbers above 99 are `99+` (POL-COUNTS)",
        "a reply is added as the person's comment, without success message, and the numbers follow",
        "an empty reply is not sent and a refused one stays",
   
... [5653 more characters]
````
</details>

Graph checks are clean. Next: the full suite, types and lint, then breaking each stated property on purpose to confirm a test notices.


**17. Bash** 
````
cd apps/react-vite && yarn -s vitest run 2>&1 | grep -E "FAIL|Test Files|Tests |Error:" | head -20; yarn -s check-types && echo TYPES OK; yarn -s lint && echo LINT OK
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
H='src/testing/mocks/handlers/home.ts'; N='src/features/home/components/news-list.tsx'; F='src/components/ui/form/inline-forms.tsx'
muts=[
 ('api',H,".filter((discussion) => !discussion.draft)",".filter(() => true)"),
 ('api',H,"findMany({ where: { teamId: { equals: user?.teamId } } })","getAll()"),
 ('api',H,"!isMuted(discussion.id, user?.id)","true"),
 ('api',H,"comment.authorId !== user?.id","true"),
 ('api',H,"b.createdAt - a.createdAt","a.createdAt - b.createdAt"),
 ('api',H,"b.last.createdAt - a.last.createdAt","0"),
 ('api',H,"const NEWS_SIZE = 5","const NEWS_SIZE = 6"),
 ('api',H,"7 * 24","8 * 24"),
 ('api',H,"7 * 24","6 * 24"),
 ('api',H,"discussions.filter(({ id }) => !isAnswered(id)).length","discussions.length"),
 ('api',H,"where: { teamId: { equals: user?.teamId } },\n          }),","}),"),
 ('api',H,"if (error) {","if (error && !error) {"),
 ('ui',H,"const since","const unused = 0; const since") if False else None,
 ('ui','src/features/discussions/components/reply-button.tsx',"closed !== false","closed === undefined"),
 ('ui','src/features/comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['home'] });",""),
 ('ui',N,"...replying.filter(","...[].filter("),
 ('ui',F,"if (dirty.includes(id)) setClosing(id);\n      else","if (false) setClosing(id);\n      else"),
 ('ui',F,"if (dirty.includes(id)) setClosing(id);\n      else","if (true) setClosing(id);\n      else"),
 ('ui',F,"dialog: dirty.length > 0 &&","dialog: closing !== null &&"),
 ('ui','src/features/comments/components/reply-form.tsx',"{ onSuccess: onSent }","{ onSettled: onSent }"),
 ('ui','src/features/home/components/team-numbers.tsx',"formatCount(numbers.comments, 'comment')","`${numbers.comments} comments`"),
 ('ui','src/features/home/components/news-list.tsx',"formatDate(entry.lastCommentAt)","entry.lastCommentAt"),
]
tests={'api':'home.test','ui':'dashboard'}
for m in filter(None,muts):
    k,f,a,b=m
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','-s','vitest','run',tests[k]],capture_output=True)
    open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED', f.split('/')[-1], a[:50].replace('\n',' '),'->',b[:30].replace('\n',' '))
EOF
python3 /tmp/mut.py; git status --short
````
<details><summary>result, 4315 chars</summary>

````
 Test Files  43 passed (43)
      Tests  191 passed (191)
TYPES OK

/work/bulletproof-react/apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
  78:21  error  Replace `⏎····'href',⏎····paths.app.discussion.getHref(discussions[0].id),⏎··` with `'href',·paths.app.discussion.getHref(discussions[0].id)`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/features/comments/components/reply-form.tsx
  37:13  error  The autoFocus prop should not be used, as it can reduce usability and accessibility for users                                                                                                                      jsx-a11y/no-autofocus
  50:20  error  Replace `·type="button"·size="sm"·variant="outline"·onClick={onCancel}` with `⏎··············type="button"⏎··············size="sm"⏎··············variant="outline"⏎··············onClick={onCancel}⏎············`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/features/home/components/news-list.tsx
  12:23  error  Replace `discussionId:·string,·open:·()·=>·void` with `⏎····discussionId:·string,⏎····open:·()·=>·void,⏎··`          prettier/prettier
  53:44  error  Replace `(other)·=>·other.discussionId·===·id` with `⏎············(other)·=>·other.discussionId·===·id,⏎··········`  prettier/prettier

/work/bulletproof-react/apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
  68:50  error  Replace `⏎····'D1',⏎····'D2',⏎····'D3',⏎····'D4',⏎····'D5',⏎··` with `'D1',·'D2',·'D3',·'D4',·'D5'`  prettier/prettier

✖ 6 problems (6 errors, 0 warnings)
  5 errors and 0 warnings potentially fixable with the `--fix` option.

caught home.ts .filter((discussion) => !discussion.draft) -> .filter(() => true)
caught home.ts findMany({ where: { teamId: { equals: user?.teamId -> getAll()
caught home.ts !isMuted(discussion.id, user?.id) -> true
caught home.ts comment.authorId !== user?.id -> true
caught home.ts b.createdAt - a.createdAt -> a.createdAt - b.createdAt
SURVIVED home.ts b.last.createdAt - a.last.createdAt -> 0
caught home.ts const NEWS_SIZE = 5 -> const NEWS_SIZE = 6
caught home.ts 7 * 24 -> 8 * 24
caught home.ts 7 * 24 -> 6 * 24
caught home.ts discussions.filter(({ id }) => !isAnswered(id)).le -> discussions.length
caught home.ts where: { teamId: { equals: user?.teamId } },       -> }),
caught home.ts if (error) { -> if (error && !error) {
caught reply-button.tsx closed !== false -> closed === undefined
caught create-comment.ts queryClient.invalidateQueries({ queryKe
... [1815 more characters]
````
</details>

One property survived: newest-first ordering across discussions, because my test created them already in order. I'll fix that test, add one for "every visit asks anew", and clear the lint errors.


**18. Bash** 
````
python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
sub('src/features/comments/components/reply-form.tsx',"            autoFocus\n","")
T='src/testing/mocks/handlers/__tests__/home.test.ts'
# created out of order, so that only sorting puts them right
sub(T,"  for (let i = 1; i <= 6; i++) {","  for (const i of [4, 1, 6, 3, 5, 2]) {")
U='src/app/routes/app/__tests__/dashboard.test.tsx'
open(U,'a').write("""
test('every visit asks anew, also about closing', async () => {
  const { user, discussions } = await setup();
  const { router } = await open(user);
  await screen.findByRole('button', { name: 'Reply' });
  await router.navigate(paths.app.discussion.getHref(discussions[0].id));
  await screen.findByText('The discussion');
  // done by somebody else meanwhile
  db.discussion.update({
    where: { id: { equals: discussions[0].id } },
    data: { closed: true, title: 'Winter party' },
  });

  await router.navigate(paths.app.dashboard.getHref());

  expect(
    await screen.findByRole('link', { name: 'Winter party' }),
  ).toBeInTheDocument();
  await waitFor(() =>
    expect(
      screen.queryByRole('button', { name: 'Reply' }),
    ).not.toBeInTheDocument(),
  );
});
""")
p='../../specgraph/nodes/behaviors/HOME-UI.json'
sub(p,'"an entry with an open form stays"','"an entry with an open form stays",\n        "every visit shows the news and whether to offer `Reply` anew"')
EOF
npx eslint --fix src >/dev/null; yarn -s lint && echo LINT OK; yarn -s check-types && echo TYPES OK
python3 /tmp/mut.py 2>&1 | grep -v ^caught
cat > /tmp/mut2.py <<'EOF'
exec(open('/tmp/mut.py').read().split('muts=[')[0])
H='src/testing/mocks/handlers/home.ts'
for f,a,b,t in [('src/features/home/api/get-home.ts','gcTime: 0,','gcTime: 60000,','dashboard'),
 ('src/features/discussions/components/reply-button.tsx',"refetchOnMount: 'always'","refetchOnMount: false",'dashboard')]:
    s=open(f).read(); open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run(['yarn','-s','vitest','run',t],capture_output=True); open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED', a)
EOF
python3 /tmp/mut2.py; yarn -s vitest run 2>&1 | grep -E "FAIL|Test Files|Tests " | head; cd ../..; ursus fmt; ursus check --strict; git status --short
````
<details><summary>result, 1476 chars</summary>

````
LINT OK
TYPES OK
caught gcTime: 0,
caught refetchOnMount: 'always'
 Test Files  43 passed (43)
      Tests  192 passed (192)
0 file(s) changed
ok: 0 error(s), 0 warning(s)
 M apps/react-vite/src/app/routes/app/dashboard.tsx
 M apps/react-vite/src/components/ui/form/index.ts
 M apps/react-vite/src/features/comments/api/create-comment.ts
 M apps/react-vite/src/testing/mocks/handlers/index.ts
 M apps/react-vite/src/types/api.ts
 M specgraph/graph.json
 M specgraph/nodes/behaviors/FORM-DRAWER-DISCARD.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-CLOSED-FROZEN.json
 M specgraph/nodes/policies/POL-DRAFT-PRIVATE.json
 M specgraph/nodes/policies/POL-FORM-DISCARD.json
 M specgraph/nodes/policies/POL-FORMER-MEMBER.json
 M specgraph/nodes/policies/POL-MUTED-SILENT.json
 M specgraph/nodes/policies/POL-TIMES.json
?? apps/react-vite/src/app/routes/app/__tests__/dashboard.test.tsx
?? apps/react-vite/src/components/ui/form/inline-forms.tsx
?? apps/react-vite/src/features/comments/components/reply-form.tsx
?? apps/react-vite/src/features/discussions/components/reply-button.tsx
?? apps/react-vite/src/features/home/
?? apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? apps/react-vite/src/testing/mocks/handlers/home.ts
?? specgraph/nodes/api_contracts/API-HOME.json
?? specgraph/nodes/behaviors/HOME-API.json
?? specgraph/nodes/behaviors/HOME-UI.json
?? specgraph/nodes/domains/DOM-HOME.json
?? specgraph/nodes/features/HOME.json
````
</details>

All green, and every property I broke is now caught. Last, a look at the page in a real browser.


**19. Bash** 
````
cd apps/react-vite && cat .env; (yarn -s vite --port 3999 >/tmp/vite.log 2>&1 &); sleep 6; cat > /tmp/shot.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.EXE });
  const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; p.on('pageerror', (e) => errors.push(e.message));
  const base = 'http://localhost:3999';
  await p.goto(base + '/auth/register');
  await p.getByLabel('First Name').fill('Ann'); await p.getByLabel('Last Name').fill('Lee');
  await p.getByLabel('Email Address').fill('ann@example.com'); await p.getByLabel('Password').fill('secret123');
  await p.getByLabel('Team Name').fill('Crew');
  await p.getByRole('button', { name: 'Register' }).click();
  await p.waitForURL('**/app'); await p.getByText('Nothing new').waitFor();
  await p.evaluate(() => {
    const db = JSON.parse(localStorage.getItem('msw-db'));
    const me = db.user[0];
    db.discussion = [{ id: 'd1', title: 'Summer party', body: 'b', teamId: me.teamId, authorId: me.id, pinned: false, draft: false, closed: false, createdAt: 1 }];
    db.comment = [{ id: 'c1', body: 'x', authorId: 'gone', discussionId: 'd1', isAnswer: false, createdAt: Date.now() - 60000 }];
    localStorage.setItem('msw-db', JSON.stringify(db));
  });
  await p.reload(); await p.getByRole('button', { name: 'Reply' }).click();
  await p.getByLabel('Your reply').fill('See you there');
  await p.screenshot({ path: '/tmp/home.png' });
  await p.getByRole('button', { name: 'Send' }).click();
  await p.getByText('2 comments').waitFor();
  console.log('reply sent; page errors:', errors);
  await b.close();
})();
EOF
EXE=$(ls /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1); EXE=${EXE:-/opt/pw-browsers/chromium} timeout 90 node /tmp/shot.cjs; pkill -f "vite --port 3999"; git -C /work/bulletproof-react status --short | grep -v specgraph | grep -i mock
````
<details><summary>result, 285 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=truereply sent; page errors: []
 M apps/react-vite/src/testing/mocks/handlers/index.ts
?? apps/react-vite/src/testing/mocks/handlers/__tests__/home.test.ts
?? apps/react-vite/src/testing/mocks/handlers/home.ts
````
</details>

**20. Read** 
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

**21. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs. rule (POL-CLOSED-FROZEN), minor.** "Each has a button Reply" and the listed `news` fields (no `closed`) do not fit a closed discussion, which must not offer a comment. Wanted: the request or graph to say which gives way. Did: no Reply for closed ones; kept the API fields as listed and the app asks GET /discussions/:id per entry.
- **Graph (FORM-DRAWER-DISCARD), minor.** Its constraint said every closable form lives in `FormDrawer`; an inline reply form makes that false, and no inline guard existed. Did: added `useInlineForms` and reworded the constraint.
- **Guessed, minor.** The request is silent on drafts and muted discussions; graph policies decide muted news and others' drafts. Whether own drafts count, and whether "who wrote last" can be oneself, I chose (see commit).
- **Repository (tests), minor.** The mock DB is not reset between tests of one file (`resetDb` only clears localStorage), so my first counts were off (103 instead of 2). Did: scoped assertions to the test's own discussion.
EOF
git add -A && git commit -q -F - <<'EOF'
feat(react-vite): news and team numbers on the home page

GET /home answers the five discussions in which somebody else commented
most recently (last seven days) and the team's numbers. The Dashboard page
shows both, with a reply form at each news entry. Inline forms get the same
discard guard as form drawers (useInlineForms).

Open decisions:
- A closed discussion is news but has no Reply; alternative: leave it out of the news (HOME-UI).
- `news` has only the four requested fields, the app asks GET /discussions/:id whether to offer Reply; alternative: a `closed` field in `news` (HOME-UI).
- "Who wrote last" and the order count only others' comments, own ones are ignored; alternative: name the latest comment, own included (DOM-HOME).
- Muted discussions are no news but are counted; alternative: also leave them out of the numbers (DOM-HOME).
- Drafts, own ones too, are not counted; alternative: count one's own as the discussion list does (DOM-HOME).
- Closed discussions without an answer are open questions; alternative: only open ones (DOM-HOME).
- Seven days means 7 x 24 hours; alternative: calendar days (DOM-HOME).
- Numbers above 99 show as 99+, per POL-COUNTS (HOME-UI).
- A reply raises no `Comment Created` message, per POL-SUCCESS-MSG (HOME-UI).
- Several reply forms can be open; alternative: one at a time (HOME-UI).
- An entry with an open form stays although it is no news any more (HOME-UI).
- FORM-DRAWER-DISCARD, old: "Every form that can be closed lives in `FormDrawer` and uses `Form`; a form in another closable container needs the same guard." New: "... uses `Form` and lives in `FormDrawer`, or, where it opens within the page, is guarded with `useInlineForms`; a form in any other closable container needs the same guard." Reason: the reply form opens within the page.
EOF
git log --on
... [96 more characters]
````
<details><summary>result, 139 chars</summary>

````
10525dc feat(react-vite): news and team numbers on the home page
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

The Dashboard page now shows **News** and **Your team** below the greeting, backed by a new `GET /home` in the mocked API. It's committed as one commit (`10525dc`), with code and spec graph updated together.

**What you get**
- **News:** up to five discussions with a recent comment from someone else, each with a title link, who wrote last and when, or "Nothing new".
- **Reply:** opens a form in place with "Your reply", "Send" and "Cancel". Cancelling or leaving the page with text in it asks "Discard changes?", like the app's other forms.
- **Your team:** the four counts, worded as you wrote them.

**What I decided for you**
- **Closed discussions** appear in News but have no "Reply", because a closed discussion can't take comments. To keep `news` to your four fields, the page looks up each entry to see whether it's closed.
- **Your own comments** don't count: they neither add a discussion to News, move it up, nor show as "who wrote last".
- **Muted discussions** are left out of News but still counted.
- **Drafts**, your own included, aren't counted.
- **Open questions** include closed discussions that have no answer.
- **Existing app rules:** counts over 99 show as "99+", and sending a reply shows no success message.
- **Several reply forms** can be open at once. One with text in it stays on screen even if its discussion drops out of News.
- **One spec rule reworded:** it said every closable form lives in a side drawer, which the inline reply form doesn't.

The commit message lists these with the alternatives, so you can overrule any of them.

**Checks**
- **Tests:** all 192 pass.
- **Types and lint:** `check-types` and `lint` are clean.
- **Spec graph:** `ursus check --strict` and `ursus sync` are ok.
- **Do the tests catch breakage:** I broke the new behaviour on purpose, one property at a time. One break, in the News ordering, went unnoticed at first; I fixed that test.
- **Browser:** in Chromium I sent a reply from the page and the comment count went up, with no page errors.
- **Not run:** the Playwright end-to-end suite.

The work log is in `/work/handoff/worklog.md`.
