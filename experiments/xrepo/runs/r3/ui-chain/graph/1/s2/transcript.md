# 1 / s2


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls -a . .claude/skills specgraph apps/react-vite; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs /work/handoff
````
<details><summary>result, 10446 chars</summary>

````
cfdbbeb Add private drafts and ask before discarding form input
151e12d Initial commit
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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missi
... [7946 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; cat specgraph/graph.json | head -c 3000; echo; ls specgraph/nodes; ursus --help | head -40; cd apps/react-vite; cat package.json | head -30; find src -type f | grep -v node_modules | sort | tr '\n' ' '; echo; ls e2e e2e/*
````
<details><summary>result, 12819 chars</summary>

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
... [10319 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; ursus context --subtree DISC
````
<details><summary>result, 1787 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/445f69cf-5bc7-4760-b9f7-db35ee2a7f5b/tool-results/b8nb9y7o0.txt

Preview (first 2KB):
# DISC [feature]: Find, pin and draft discussions

{
  "description": "Search, sort, linkable list state, pinning and private drafts on the discussion pages of apps/react-vite, including the mocked API that stands in for the backend."
}

Rules: POL-DISC-CODE [direct], POL-SUCCESS-MSG [direct]
Contains: API-DISC-DRAFT (Drafts in the discussion and comment endpoints), API-DISC-LIST (GET /discussions with search, sort and page), API-DISC-PIN (Pin and unpin endpoints), DEC-DISC-URL (The address holds the list state), DISC-API-DRAFT (The API keeps drafts private and publishes them), DISC-API-LIST (List API searches, sorts and pages the team's discussions), DISC-API-PIN (Pin API enforces the admin rule and the limit of 3), DISC-API-WRITE (Create and edit requests cannot set the pinned state), DISC-DRAFT-SIGNIN (Signing in forgets what the person before had loaded), DISC-DRAFT-UI (Save as draft, see it as Draft, publish it), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-UI (Admins pin and unpin from the list; everyone sees Pinned), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list), DOM-DISC-DRAFT (Draft discussion), DOM-DISC-LIST (Discussion list: matching, ordering and paging), DOM-DISC-PIN (Pinned discussion)

# DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging

{
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; python3 -c "
import json;g=json.load(open('specgraph/graph.json'))
ids=[n['id'] for n in g['nodes']];print(ids[22:])"; ursus stats
````
<details><summary>result, 240 chars</summary>

````
['FORMS', 'FORMS-DISCARD', 'POL-SUCCESS-MSG']
nodes 25  edges 75  dangling 0
node types:
  api_contract	3
  behavior	14
  decision	1
  domain	3
  feature	2
  policy	2
edge types:
  constrains	32
  contains	21
  depends_on	10
  implements	12
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/445f69cf-5bc7-4760-b9f7-db35ee2a7f5b/tool-results/b8nb9y7o0.txt"
}
````
<details><summary>result, 33118 chars</summary>

````
1	# DISC [feature]: Find, pin and draft discussions
2	
3	{
4	  "description": "Search, sort, linkable list state, pinning and private drafts on the discussion pages of apps/react-vite, including the mocked API that stands in for the backend."
5	}
6	
7	Rules: POL-DISC-CODE [direct], POL-SUCCESS-MSG [direct]
8	Contains: API-DISC-DRAFT (Drafts in the discussion and comment endpoints), API-DISC-LIST (GET /discussions with search, sort and page), API-DISC-PIN (Pin and unpin endpoints), DEC-DISC-URL (The address holds the list state), DISC-API-DRAFT (The API keeps drafts private and publishes them), DISC-API-LIST (List API searches, sorts and pages the team's discussions), DISC-API-PIN (Pin API enforces the admin rule and the limit of 3), DISC-API-WRITE (Create and edit requests cannot set the pinned state), DISC-DRAFT-SIGNIN (Signing in forgets what the person before had loaded), DISC-DRAFT-UI (Save as draft, see it as Draft, publish it), DISC-EMPTY (A search with no matches offers to clear it), DISC-FRESH (The list is current after create, edit and delete), DISC-LINK-LOGIN (A shared link survives signing in), DISC-LINKS (A shared address opens the same view and paging keeps it), DISC-PIN-UI (Admins pin and unpin from the list; everyone sees Pinned), DISC-SEARCH (Search box filters the list after typing pauses), DISC-SORT (Sort select orders the list), DOM-DISC-DRAFT (Draft discussion), DOM-DISC-LIST (Discussion list: matching, ordering and paging), DOM-DISC-PIN (Pinned discussion)
9	
10	# DOM-DISC-LIST [domain]: Discussion list: matching, ordering and paging
11	
12	{
13	  "statement": "A team's discussion list is defined by a search term q, a sort and a page. Matching: q with leading and trailing whitespace removed; empty means no search; otherwise a discussion matches when its title contains q as a literal substring (not a pattern), ignoring case. Only the title is searched. Sort is one of `newest` (createdAt descending, the default), `oldest` (createdAt ascending) or `title` (title ascending, ignoring case). Any other value means `newest`. Order: matching pinned discussions first, then matching unpinned ones, each group in the chosen sort. Matching and ordering apply to all of the team's discussions that the caller may see (another author's draft is not one of them, DOM-DISC-DRAFT) before the list is cut into pages of 10. Page is a positive integer; anything else means 1. Decided for the owner: inside the pinned group the chosen sort applies too (not pin tim
... [30618 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; ursus context FORMS --subtree; cd apps/react-vite/src; cat testing/mocks/handlers/{discussions,comments,users}.ts testing/mocks/utils.ts testing/mocks/db.ts types/api.ts
````
<details><summary>result, 27349 chars</summary>

````
# FORMS [feature]: Forms of the app

{
  "description": "What holds for the forms of apps/react-vite."
}

Rules: POL-DISC-CODE [direct], POL-SUCCESS-MSG [direct]
Contains: FORMS-DISCARD (Closing a changed form asks before discarding)

# FORMS-DISCARD [behavior]: Closing a changed form asks before discarding

{
  "expectation": "When someone closes a form in which they have written or changed something, a dialog `Discard changes?` with the buttons `Discard` and `Keep editing` asks first; a form without changes, or one that was sent, closes at once.",
  "verification": [
    {
      "command": "cd apps/react-vite && yarn vitest run src/components/ui/form/__tests__/form-drawer.test.tsx src/testing/mocks/__tests__/keep-mocking.test.ts",
      "asserts": [
        "Close button, X, Escape and click outside close an untouched form at once",
        "each of them asks when something was written; Keep editing keeps form and text; Discard closes",
        "a changed prefilled field asks and a restored one does not",
        "text typed and removed again is no change",
        "a discarded text is gone on reopening",
        "a sent form closes without asking, also while the question is open",
        "Back asks and leaves only after Discard",
        "reload and tab close are objected to only while there are changes",
        "MSW hears of an unload only when there is nothing to lose"
      ]
    }
  ],
  "constraints": [
    "Every form that can be closed is shown in `FormDrawer` (src/components/ui/form), which holds this behavior for all of them: create and update discussion, create comment, update profile. Login and registration are pages, which cannot be closed.",
    "Changed means different from the values the form opened with. A send that is still running or has failed counts as not sent.",
    "Leaving the page with Back asks with the same dialog. Reload and tab close can only raise the browser's own prompt. Decided for the owner: both count as closing.",
    "In mocked mode, staying after that prompt must leave the mocked API working: MSW stops mocking on `beforeunload`, so it must not hear of an unload while there are changes.",
    "`FormDrawer` needs a data router (it blocks navigation), also in Storybook."
  ]
}

Rules: POL-DISC-CODE [inherited], POL-SUCCESS-MSG [inherited]
Within: FORMS

# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)


... [24849 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/components/{discussion-view,discussions-list,publish-discussion,pin-discussion,delete-discussion,update-discussion}.tsx features/comments/components/*.tsx features/users/components/{delete-user,users-list}.tsx app/routes/app/discussions/discussion.tsx
````
<details><summary>result, 23966 chars</summary>

````
import { MDPreview } from '@/components/ui/md-preview';
import { Spinner } from '@/components/ui/spinner';
import { formatDate } from '@/utils/format';

import { useDiscussion } from '../api/get-discussion';
import { UpdateDiscussion } from '../components/update-discussion';

import { DraftBadge } from './draft-badge';
import { PublishDiscussion } from './publish-discussion';

export const DiscussionView = ({ discussionId }: { discussionId: string }) => {
  const discussionQuery = useDiscussion({
    discussionId,
  });

  if (discussionQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussion = discussionQuery?.data?.data;

  if (!discussion) return null;

  return (
    <div>
      <span className="text-xs font-bold">
        {formatDate(discussion.createdAt)}
      </span>
      {discussion.author && (
        <span className="ml-2 text-sm font-bold">
          by {discussion.author.firstName} {discussion.author.lastName}
        </span>
      )}
      {discussion.draft && (
        <span className="ml-2">
          <DraftBadge />
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          {discussion.draft && <PublishDiscussion id={discussionId} />}
          <UpdateDiscussion discussionId={discussionId} />
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
              <div className="mt-1 max-w-2xl text-sm text-gray-500">
                <MDPreview value={discussion.body} />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
import { useQueryClient } from '@tanstack/react-query';
import * as React from 'react';
import { useNavigation, useSearchParams } from 'react-router';

import { Button } from '@/components/ui/button';
import { Link } from '@/components/ui/link';
import { Spinner } from '@/components/ui/spinner';
import { Table } from '@/components/ui/table';
import { paths } from '@/config/paths';
import { Discussion } from '@/types/api';
import { formatDate } from '@/utils/format';

import { getDiscussionQueryOptions } from '../api/get-discussion';
import { useDiscussions } from '../api/get-discussions';
import { useDiscussionListNavigation } from '../hooks/use-discussion-list-navigation';
import {
  pa
... [21466 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx features/discussions/api/{publish-discussion,pin-discussion,get-discussion}.ts features/comments/api/*.ts lib/authorization.tsx utils/format.ts components/ui/table/pagination.tsx; cat testing/test-utils.tsx testing/data-generators.ts; cat app/routes/app/discussions/__tests__/discussions-pin.test.tsx; head -60 testing/mocks/handlers/__tests__/discussions-pin.test.ts
````
<details><summary>result, 25077 chars</summary>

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
  triggerButton: React.ReactElement;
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
}: ConfirmationDialogProps) => {
  const { close, open, isOpen } = useDisclosure();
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
      <DialogTrigger asChild>{triggerButton}</DialogTrigger>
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
      </DialogContent>
    </Dialog>
  );
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const publishDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discu
... [22577 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cd src; cat features/discussions/components/create-discussion.tsx components/ui/form/{form,discard-dialog,form-drawer}.tsx features/users/api/delete-user.ts lib/react-query.ts testing/mocks/handlers/teams.ts; cat app/routes/app/discussions/__tests__/discussions-page.tsx; grep -rnE "\.length|total\b" --include=*.tsx app features components | grep -v __tests__ | head -20; grep -rn "Keep editing\|'Publish'\|/publish/i\|Publish' \|'Submit'\|/submit/i" --include=*.ts* . ../e2e | cut -c1-150; cat ../e2e/tests/smoke.spec.ts; cat app/routes/app/discussions/__tests__/discussion.test.tsx
````
<details><summary>result, 25924 chars</summary>

````
import { Plus } from 'lucide-react';

import { Button } from '@/components/ui/button';
import { Form, FormDrawer, Input, Textarea } from '@/components/ui/form';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import {
  createDiscussionInputSchema,
  useCreateDiscussion,
} from '../api/create-discussion';

export const CreateDiscussion = () => {
  const { addNotification } = useNotifications();
  const createDiscussionMutation = useCreateDiscussion({
    mutationConfig: {
      onSuccess: (_discussion, { data }) => {
        if (data.draft) return;
        addNotification({
          type: 'success',
          title: 'Discussion Created',
        });
      },
    },
  });

  const { isPending, variables } = createDiscussionMutation;
  const isSavingDraft = isPending && !!variables?.data.draft;

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <FormDrawer
        isDone={createDiscussionMutation.isSuccess}
        triggerButton={
          <Button size="sm" icon={<Plus className="size-4" />}>
            Create Discussion
          </Button>
        }
        title="Create Discussion"
        submitButton={
          <>
            {/* first of the two, so that pressing Enter in a field saves
                privately instead of publishing */}
            <Button
              form="create-discussion"
              type="submit"
              size="sm"
              variant="secondary"
              isLoading={isSavingDraft}
              disabled={isPending}
            >
              Save as draft
            </Button>
            <Button
              form="create-discussion"
              type="submit"
              name="publish"
              size="sm"
              isLoading={isPending && !isSavingDraft}
              disabled={isPending}
            >
              Submit
            </Button>
          </>
        }
      >
        <Form
          id="create-discussion"
          onSubmit={(values, event) => {
            const { submitter } = event?.nativeEvent as SubmitEvent;
            // publishing cannot be undone: only the Submit button does it
            const draft = submitter?.getAttribute('name') !== 'publish';
            createDiscussionMutation.mutate({
              data: draft ? { ...values, draft } : values,
            });
          }}
          schema={createDiscussionInputSchema}
        >
          {({ register, formState }) => (
 
... [23424 more characters]
````
</details>

I've read the spec graph and the app code. Next I'm implementing: the mock API first, then the UI, the tests and the graph.


**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat > /tmp/edit.py <<'EOF'
import sys,re
def sub(f,old,new,count=1):
    s=open(f).read()
    assert s.count(old)>=1,(f,old)
    s=s.replace(old,new) if count==0 else s.replace(old,new,count)
    open(f,'w').write(s)

f='testing/mocks/db.ts'
sub(f,"    draft: Boolean,\n","    draft: Boolean,\n    closed: Boolean,\n")

f='testing/mocks/utils.ts'
s=open(f).read()
s+='''
export const discussionClosed = () =>
  HttpResponse.json({ message: 'Discussion is closed' }, { status: 409 });

// how a person is named to others: whoever is no longer in the team is only
// ever a "Former member"
export const toPerson = (userId: string, teamId: string | undefined) => {
  const user = db.user.findFirst({ where: { id: { equals: userId } } });
  return user && user.teamId === teamId
    ? sanitizeUser(user)
    : { firstName: 'Former', lastName: 'member' };
};
'''
s=s.replace("import { delay } from 'msw';","import { HttpResponse, delay } from 'msw';")
open(f,'w').write(s)

f='testing/mocks/handlers/discussions.ts'
s=open(f).read()
a=s.index('const findAuthor'); b=s.index('const setPinned')
s=s[:a]+s[b:]
a=s.index('export const discussionsHandlers')
s=s[:a]+'''const setClosed = async (
  cookies: Record<string, string>,
  discussionId: string,
  closed: boolean,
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
    const discussion = findVisibleDiscussion(discussionId, user);
    if (!discussion) {
      return notFound();
    }
    if (closed && discussion.draft) {
      return HttpResponse.json(
        { message: 'You cannot close a draft' },
        { status: 400 },
      );
    }
    if (discussion.closed === closed) {
      return HttpResponse.json(discussion);
    }
    const result = db.discussion.update({
      where: { id: { equals: discussionId } },
      data: { closed },
    });
    await persistDb('discussion');
    return HttpResponse.json(result);
  } catch (error: any) {
    return HttpResponse.json(
      { message: error?.message || 'Server Error' },
      { status: 500 },
    );
  }
};

'''+s[a:]
s=s.replace('''        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: findAuthor(authorId),
        }));''','''        .map(({ authorId, ...discussion }) => ({
          ...discussion,
          author: toPerson(authorId, discussion.teamId),
          commentCount: db.comment.count({
            where: { discussionId: { equals: discussion.id } },
          }),
        }));''')
old='''        const result = {
          ...discussion,
          author: findAuthor(discussion.authorId),
        };
'''
assert old in s
s=s.replace(old,'''        const { authorId, ...fields } = discussion;
        const result = {
          ...fields,

... [15544 more characters]
````
<details><summary>result, 689 chars</summary>

````
export const DraftBadge = () => (
  <span className="rounded-md border border-dashed border-input px-2 py-0.5 text-xs font-medium text-muted-foreground">
    Draft
  </span>
);

99:const DialogDescription = React.forwardRef<
100:  React.ElementRef<typeof DialogPrimitive.Description>,
101:  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Description>
103:  <DialogPrimitive.Description
109:DialogDescription.displayName = DialogPrimitive.Description.displayName;
121:  DialogDescription,
15:export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;
20:  data: CreateDiscussionInput & { draft?: boolean };
src/features/comments/components/comments-list.tsx 5ms
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; yarn -s vitest run 2>&1 | grep -E "✓|✗|×|FAIL|Tests|Test Files|Error:" | grep -vE "✓" | head -30; sed -n 40,130p src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; sed -n 95,130p src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx; sed -n 30,60p src/app/routes/app/discussions/__tests__/discussions.test.tsx; cat src/app/routes/app/users.tsx
````
<details><summary>result, 6253 chars</summary>

````
   × shows a created discussion in its place 1807ms
   × Submit publishes as before 1726ms
   × a draft page has Publish and no comments until it is published 1556ms
   × should create, render and delete discussions 2695ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 4 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit publishes as before
TestingLibraryElementError: Unable to find an element with the text: Discussion Created. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > a draft page has Publish and no comments until it is published
TestingLibraryElementError: Unable to find an element with the text: Comments:. This could be because the text is broken up by multiple elements. In this case, you can provide a function for your text matcher to make your matcher more flexible.
 FAIL  src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx > shows a created discussion in its place
AssertionError: expected [] to deeply equal [ 'Apple', 'Banana', 'Cherry' ]
 FAIL  src/app/routes/app/discussions/__tests__/discussions.test.tsx > should create, render and delete discussions
Error: expect(element).not.toBeInTheDocument()
 Test Files  3 failed | 24 passed (27)
      Tests  4 failed | 101 passed (105)
      await userEvent.click(
        within(drawer).getByRole('button', { name: 'Save as draft' }),
      );
    } else {
      await userEvent.type(within(drawer).getByLabelText('Title'), '{Enter}');
    }

    await waitFor(() => expect(rowTitles()).toEqual(['DelicateDraft', 'Old']));
    expect(drawer).not.toBeInTheDocument();
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
    expect(screen.queryByText('Discussion Created')).not.toBeInTheDocument();
    expect(stored()?.draft).toBe(true);
    const row = screen.getByText('Delicate').closest('tr')!;
    expect(within(row).getByText('Draft', { exact: true })).toBeInTheDocument();
    expect(
      within(row).queryByRole('button', { name: 'Pin' }),
    ).not.toBeInTheDocument();
    expect(screen.getAllByRole('button', { name: 'Pin' })).toHaveLength(1);
  },
);

test('Submit publishes as before', async () => {
  await renderDiscussions({ titles: [] });
  const drawer = await openForm();

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  expect(awai
... [3753 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > /tmp/t.py <<'EOF'
exec(open('/tmp/edit.py').read().split("f='testing/mocks/db.ts'")[0])
d='src/app/routes/app/discussions/__tests__/'
confirm='''
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(question).getByRole('button', { name: 'Publish' }),
  );
'''
f=d+'discussions-draft.test.tsx'
sub(f,'''test('Submit publishes as before', async () => {''','''test('Submit publishes after asking', async () => {''')
sub(f,'''  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
''','''  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  expect(stored()).toBeFalsy();
  await userEvent.click(
    within(question).getByRole('button', { name: 'Cancel' }),
  );
  // the form is as it was, and nothing has been stored in any form
  expect(within(drawer).getByLabelText('Title')).toHaveValue('Delicate');
  expect(stored()).toBeFalsy();

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
'''+confirm)
sub(f,'''  await userEvent.click(publish);
''','''  await userEvent.click(publish);
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(question).getByRole('button', { name: 'Cancel' }),
  );
  await waitFor(() => expect(question).not.toBeInTheDocument());
  const stored = () =>
    db.discussion.findFirst({ where: { id: { equals: id } } });
  expect(stored()?.draft).toBe(true);

  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));
'''+confirm)
f=d+'discussions-fresh.test.tsx'
sub(f,'''  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
''','''  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
'''+confirm)
f=d+'discussions.test.tsx'
sub(f,'''    await userEvent.click(submitButton);
''','''    await userEvent.click(submitButton);
'''+confirm)
sub(f,'} View Pin Delete Discussion`','} 0 comments View Pin Delete Discussion`')
f='e2e/tests/smoke.spec.ts'
sub(f,'''  await page.getByRole('button', { name: 'Submit' }).click();
''','''  await page.getByRole('button', { name: 'Submit' }).click();
  await page.getByRole('button', { name: 'Publish' }).click();
''')

H='src/testing/mocks/handlers/__tests__/'
common='''import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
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
'''
open(H+'discussions-close.test.ts','w').write(common+'''
const setup = async ({ role = 'ADMIN' } = {})
... [13533 more characters]
````
<details><summary>result, 5480 chars</summary>

````
src/app/routes/app/discussions/__tests__/discussions.test.tsx 6ms
src/utils/__tests__/format.test.ts 2ms
[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m66[0m:[93m9[0m - [91merror[0m[90m TS2451: [0mCannot redeclare block-scoped variable 'question'.

[7m66[0m   const question = await screen.findByRole('dialog', {
[7m  [0m [91m        ~~~~~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m79[0m:[93m9[0m - [91merror[0m[90m TS2451: [0mCannot redeclare block-scoped variable 'question'.

[7m79[0m   const question = await screen.findByRole('dialog', {
[7m  [0m [91m        ~~~~~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m109[0m:[93m9[0m - [91merror[0m[90m TS2451: [0mCannot redeclare block-scoped variable 'question'.

[7m109[0m   const question = await screen.findByRole('dialog', {
[7m   [0m [91m        ~~~~~~~~[0m

[96msrc/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[0m:[93m122[0m:[93m9[0m - [91merror[0m[90m TS2451: [0mCannot redeclare block-scoped variable 'question'.

[7m122[0m   const question = await screen.findByRole('dialog', {
[7m   [0m [91m        ~~~~~~~~[0m


Found 4 errors in the same file, starting at: src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx[90m:66[0m


/work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-close.test.tsx
  88:15  error  Avoid destructuring queries from `render` result, use `screen.getByText` instead    testing-library/prefer-screen-queries
  89:15  error  Avoid destructuring queries from `render` result, use `screen.getByText` instead    testing-library/prefer-screen-queries
  91:15  error  Avoid destructuring queries from `render` result, use `screen.queryByText` instead  testing-library/prefer-screen-queries
  92:15  error  Avoid destructuring queries from `render` result, use `screen.getByText` instead    testing-library/prefer-screen-queries

✖ 4 problems (4 errors, 0 warnings)

    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderErrorBoundary (/work/bulletproof-react/apps/react-vite/node_modules/react-router/dist/development/index.js:4459:5)
    at RenderError
... [2980 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
d='src/app/routes/app/discussions/__tests__/'
f=d+'discussions-close.test.tsx'; s=open(f).read()
s=s.replace("expect(screen.getByText(/^by /)).toBeInTheDocument();","// who wrote what stays visible\n  expect(screen.getAllByText(/^by /)).toHaveLength(2);")
s=s.replace("""    within((await screen.findByText(title)).closest('tr')!);""","""    (await screen.findByText(title)).closest('tr')!;""")
s=s.replace("await row('Shut')","within(await row('Shut'))").replace("await row('Busy')","within(await row('Busy'))")
open(f,'w').write(s)
f=d+'discussions-draft.test.tsx'; s=open(f).read()
parts=s.split("\ntest")
for i,p in enumerate(parts):
    if p.count("const question =")==2:
        a=p.rindex("const question =")
        tail=p[a:].replace("question","confirmation")
        p=p[:a]+tail
        parts[i]=p
open(f,'w').write("\ntest".join(parts))
EOF
npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Tests |Test Files|Error:" | head -30
````
<details><summary>result, 323 chars</summary>

````
   × Submit publishes after asking 527ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx > Submit publishes after asking
AssertionError: expected { Object (id, title, ...) } to be falsy
 Test Files  1 failed | 32 passed (33)
      Tests  1 failed | 120 passed (121)
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx; sed -n '/const openForm/,+22p;/const stored/,+5p' $f;  sed -n '/Submit publishes after/,+35p' $f
````
<details><summary>result, 2405 chars</summary>

````
const openForm = async () => {
  await userEvent.click(
    screen.getByRole('button', { name: 'Create Discussion' }),
  );
  const drawer = await screen.findByRole('dialog', {
    name: 'Create Discussion',
  });
  await userEvent.type(within(drawer).getByLabelText('Title'), 'Delicate');
  await userEvent.type(within(drawer).getByLabelText('Body'), 'Text');
  return drawer;
};

const stored = () =>
const stored = () =>
  db.discussion
  db.discussion
    .findMany({ where: { title: { equals: 'Delicate' } } })
    .findMany({ where: { title: { equals: 'Delicate' } } })
    .sort((a, b) => b.createdAt - a.createdAt)[0];
    .sort((a, b) => b.createdAt - a.createdAt)[0];


test.each(['button', 'Enter key'])(
test.each(['button', 'Enter key'])(
  'saving as draft with the %s lists it as Draft, without a message or Pin',
  async (how) => {
    await renderDiscussions({ titles: ['Old'] });
    const drawer = await openForm();

  const stored = () =>
    db.discussion.findFirst({ where: { id: { equals: id } } });
  expect(stored()?.draft).toBe(true);

  await userEvent.click(screen.getByRole('button', { name: 'Publish' }));

test('Submit publishes after asking', async () => {
  await renderDiscussions({ titles: [] });
  const drawer = await openForm();

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));
  const question = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  expect(stored()).toBeFalsy();
  await userEvent.click(
    within(question).getByRole('button', { name: 'Cancel' }),
  );
  // the form is as it was, and nothing has been stored in any form
  expect(within(drawer).getByLabelText('Title')).toHaveValue('Delicate');
  expect(stored()).toBeFalsy();

  await userEvent.click(within(drawer).getByRole('button', { name: 'Submit' }));

  const confirmation = await screen.findByRole('dialog', {
    name: 'Publish Discussion',
  });
  await userEvent.click(
    within(confirmation).getByRole('button', { name: 'Publish' }),
  );

  expect(await screen.findByText('Discussion Created')).toBeInTheDocument();
  expect(stored()?.draft).toBe(false);
});

test('a draft page has Publish and no comments until it is published', async () => {
  const user = await createUser({ role: 'ADMIN' });
  const { id } = await createDiscussion({
    title: 'Delicate',
    teamId: user.teamId,
    authorId: user.id,
    draft: true,
````
</details>

**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; python3 - <<'EOF'
f='src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx'; s=open(f).read()
a=s.index("test('Submit publishes after asking'"); b=s.index("test('a draft page")
p=s[a:b].replace("  const drawer = await openForm();\n","  const drawer = await openForm();\n  // the tests of this file share the mocked database\n  const before = db.discussion.count();\n",1).replace("expect(stored()).toBeFalsy();","expect(db.discussion.count()).toBe(before);")
s=s[:a]+p+s[b:]
open(f,'w').write(s)
EOF
npx prettier --write "src/**/*.{ts,tsx}" | grep -v unchanged; yarn -s check-types; yarn -s lint; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Tests |Test Files|Error:" | head -30
````
<details><summary>result, 57 chars</summary>

````
 Test Files  33 passed (33)
      Tests  121 passed (121)
````
</details>

Code is done; type check, lint and all 121 tests pass. Now I'm updating the spec graph.


**16. Bash** 
````
cd /work/bulletproof-react; ursus new --help; sed -n 1,60p /opt/ursus/docs/edge-types.md
````
<details><summary>result, 5997 chars</summary>

````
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
# Edge types

There are exactly seven edge types. An edge is stored in the **source** node under `links.<type>` as an array of target ids. Only forward edges are stored; inverses ("contained by", "dependents") are computed by tooling.

```json
{ "links": { "contains": ["A-01"], "depends_on": ["B"], "constrains": ["C"] } }
```

Any other key under `links` is rejected by the node schema. A `links` list may be empty, but a node with no edges at all, in either direction, is an `orphan` error (see [Validation](validation.md#orphans)).

## Rules for all edges

The integrity checker applies these to every edge type (codes in [Validation](validation.md)):

- `links` must be an object, each list an array (`links_not_object`, `links_not_array`);
- each entry must be a non-empty string (`invalid_target`);
- no node may link to itself (`self_link`);
- every target must be a node in the graph (`missing_target`).

## The seven types

| Edge | Reads as | Direction | Semantics enforced or used by tooling |
|---|---|---|---|
| `contains` | "A contains B" | grouping or any node to child | Builds the hierarchy. Downward carrier of [constraint propagation](constraints.md). Used by the layer rule to climb to grouping parents. Must be acyclic (`contains_cycle`). |
| `depends_on` | "A needs B first" | dependent to prerequisite | Must be acyclic (`depends_on_cycle`). Two type rules (`layer_depends_feature`, `foundation_depends_invalid`). Walked by 
... [3497 more characters]
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react; cat > /tmp/g.py <<'EOF'
import subprocess,json,glob
def run(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: print(a[:3],r.stdout,r.stderr)
V='cd apps/react-vite && yarn vitest run '
H='src/testing/mocks/handlers/__tests__/'
R='src/app/routes/app/discussions/__tests__/'
def path(i): return glob.glob(f'specgraph/nodes/*/{i}.json')[0]
def edit(i,fn):
    p=path(i); d=json.load(open(p)); fn(d); open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def cons(i,*c):
    edit(i,lambda d:d.__setitem__('constraints',list(c)))
def new(t,i,title,key,text,cmd,asserts=(),parent=None,extra=()):
    a=['new',t,i,'--title',title,f'--{key}',text,'--verification',V+cmd]
    for x in asserts: a+=['--assert',x]
    if parent: a+=['--parent',parent]
    run(*a,*extra)

run('new','feature','TEAM','--title','People in the team','--description','How apps/react-vite treats the people of a team, also those who have been removed from it.')

new('domain','DOM-DISC-CLOSED','Closed discussion','statement',"A discussion is open or closed (`closed: boolean`, open when created, shared by everyone in the team). Only an ADMIN of the discussion's team can close it and reopen it. A closed discussion is the record of what was agreed: while it is closed nothing in it changes, for nobody, admins included: no new comments, none deleted, no edit of title or body, and no other change of its content. Deleting the whole discussion and pinning or unpinning it remain possible, and so does reopening it. A draft cannot be closed. The API enforces this; the app does not offer what the API would refuse. Changes to a person (profile, removal from the team) are not changes of a discussion.",H+'discussions-close.test.ts',parent='DISC')
new('api_contract','API-DISC-CLOSE','Close and reopen endpoints','statement',"`PUT {API_URL}/discussions/:discussionId/close` closes and `DELETE` on the same URL reopens; no body; 200 with the discussion. Closing a closed one and reopening an open one succeed and change nothing. Refusals: 401 signed out; 403 non-admin; 404 `Discussion not found` when not visible to the caller (API-DISC-DRAFT); 400 `You cannot close a draft`. Every answer that holds a discussion has `closed` (false by default, so stored mock data loads as open); no request body can set it. While a discussion is closed, PATCH of it, POST /comments on it and DELETE /comments/:id of one of its comments answer 409 `{ message: 'Discussion is closed' }` and change nothing. Non-admins still get the older refusals of PATCH first. The 409 for deleting a comment goes to every signed-in caller. PUT and DELETE pin, and DELETE of the discussion, work as for an open one.",H+'discussions-close.test.ts',parent='DISC')
new('behavior','DISC-API-CLOSE','The API closes discussions and keeps closed ones unchanged','expectation',"When a client closes, reopens or tries to change a discussion, the mocked API answers as DOM-DISC-CLOSED and API-DI
... [8225 more characters]
````
<details><summary>result, 4167 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DISC, POL-DISC-CODE, API-DISC-LIST, DISC-API-WRITE, DISC-PIN-UI, DISC-DRAFT-UI, FORMS-DISCARD, POL-SUCCESS-MSG, TEAM, DOM-DISC-CLOSED, API-DISC-CLOSE, DISC-API-CLOSE, DISC-CLOSE-UI, POL-COUNTS, DISC-COMMENT-COUNT, POL-CONFIRM, POL-FORMER-MEMBER, TEAM-FORMER-MEMBER

Not edited, but built on a change. Read each one:
DISC-API-LIST	List API searches, sorts and pages the team's discussions	via API-DISC-LIST

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-DISC-CODE	Codebase conventions	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-SIGNIN, FORMS
API-DISC-LIST	GET /discussions with search, sort and page	binds DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-FRESH
POL-SUCCESS-MSG	No new success messages	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-SIGNIN, FORMS
DOM-DISC-CLOSED	Closed discussion	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-SIGNIN
POL-COUNTS	Numbers of things are shown up to 99	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-SIGNIN, FORMS
POL-CONFIRM	What cannot be taken back asks first	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-SIGNIN, FORMS
POL-FORMER-MEMBER	People who left are Former member	binds DOM-DISC-LIST, DOM-DISC-PIN, API-DISC-PIN, DEC-DISC-URL, DISC-API-LIST, DISC-API-PIN, DISC-SEARCH, DISC-EMPTY, DISC-SORT, DISC-LINKS, DISC-LINK-LOGIN, DISC-FRESH, DOM-DISC-DRAFT, API-DISC-DRAFT, DISC-API-DRAFT, DISC-DRAFT-SIGNIN
# DISC-CLOSE-UI [behavior]: Admins close and reopen on the discussion page
... [1667 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react; sed -i 's/The API enforces this; the app does not offer what the API would refuse\./The API enforces this; the app offers nothing the API would refuse, as far as the state it has loaded goes./' specgraph/nodes/domains/DOM-DISC-CLOSED.json; ursus fmt >/dev/null; ursus check --strict
cd apps/react-vite
cat > /tmp/m.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/'; T=H+'__tests__/'; R='src/app/routes/app/discussions/__tests__/'
D=H+'discussions.ts'; C=H+'comments.ts'; U='src/testing/mocks/utils.ts'
close=T+'discussions-close.test.ts'; ui=R+'discussions-close.test.tsx'; cache=R+'discussions-cache.test.tsx'; fm=T+'former-member.test.ts'
M=[
 (D,"if (discussion.closed) {","if (false) {",close),
 (C,"if (discussion.closed) {","if (false) {",close),
 (C,"if (discussion?.closed) {","if (false) {",close),
 (D,"if (user?.role !== 'ADMIN') {\n      return HttpResponse.json({ message: 'Forbidden' }, { status: 403 });\n    }\n    const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return notFound();\n    }\n    if (closed","const discussion = findVisibleDiscussion(discussionId, user);\n    if (!discussion) {\n      return notFound();\n    }\n    if (closed",close),
 (D,"if (closed && discussion.draft) {","if (false) {",close),
 (D,"where: { discussionId: { equals: discussion.id } },","where: {},",close),
 (U,"&& user.teamId === teamId","",fm),
 (U,": { firstName: 'Former', lastName: 'member' };",": {};",fm),
 ('src/utils/format.ts',"count > 99","count > 100",'src/utils/__tests__/format.test.ts'),
 ('src/features/discussions/components/discussion-view.tsx',"{!discussion.closed && (","{(",ui),
 ('src/features/comments/components/comments.tsx',"{!isClosed && <","{<",ui),
 ('src/features/comments/components/comments-list.tsx',"!isClosed &&","",ui),
 ('src/features/comments/api/create-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });","",cache),
 ('src/features/comments/api/delete-comment.ts',"queryClient.invalidateQueries({ queryKey: ['discussions'] });","",cache),
 ('src/features/users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['discussions'] });","",cache),
 ('src/features/users/api/delete-user.ts',"queryClient.removeQueries({ queryKey: ['comments'] });","",cache),
]
for f,a,b,t in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    try: r=subprocess.run(['yarn','-s','vitest','run',t],capture_output=True)
    finally: open(f,'w').write(s)
    print('caught' if r.returncode else 'SURVIVED',f.split('/')[-1],a[:40].replace('\n',' '))
EOF
python3 /tmp/m.py; git status --short
ls playwright.config.ts; cat playwright.config.ts; cat .env; which playwright; ls /opt/pw-browsers
````
<details><summary>result, 5417 chars</summary>

````
ok: 0 error(s), 0 warning(s)
caught discussions.ts if (discussion.closed) {
caught comments.ts if (discussion.closed) {
caught comments.ts if (discussion?.closed) {
caught discussions.ts if (user?.role !== 'ADMIN') {       retu
caught discussions.ts if (closed && discussion.draft) {
caught discussions.ts where: { discussionId: { equals: discuss
caught utils.ts && user.teamId === teamId
caught utils.ts : { firstName: 'Former', lastName: 'memb
caught format.ts count > 99
caught discussion-view.tsx {!discussion.closed && (
caught comments.tsx {!isClosed && <
caught comments-list.tsx !isClosed &&
caught create-comment.ts queryClient.invalidateQueries({ queryKey
caught delete-comment.ts queryClient.invalidateQueries({ queryKey
caught delete-user.ts queryClient.removeQueries({ queryKey: ['
caught delete-user.ts queryClient.removeQueries({ queryKey: ['
 M e2e/tests/smoke.spec.ts
 M src/app/routes/app/discussions/__tests__/discussions-draft.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussion.tsx
 M src/components/ui/form/__tests__/form-drawer.test.tsx
 M src/components/ui/form/discard-dialog.tsx
 M src/features/comments/api/create-comment.ts
 M src/features/comments/api/delete-comment.ts
 M src/features/comments/components/comments-list.tsx
 M src/features/comments/components/comments.tsx
 M src/features/discussions/api/get-discussions.ts
 M src/features/discussions/components/create-discussion.tsx
 M src/features/discussions/components/discussion-view.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/publish-discussion.tsx
 M src/features/users/api/delete-user.ts
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/comments.ts
 M src/testing/mocks/handlers/discussions.ts
 M src/testing/mocks/handlers/users.ts
 M src/testing/mocks/utils.ts
 M src/types/api.ts
 M src/utils/format.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-DRAFT-UI.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/behaviors/FORMS-DISCARD.json
 M ../../specgraph/nodes/features/DISC.json
 M ../../specgraph/nodes/policies/POL-DISC-CODE.json
 M ../../specgraph/nodes/policies/POL-SUCCESS-MSG.json
?? src/app/routes/app/discussions/__tests__/d
... [2917 more characters]
````
</details>

Every targeted mutation of the new rules was caught by a test. Next, the end-to-end suite in a real browser.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat > tmp-pw.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'line',
  outputDir: '/tmp/pw-results',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...(base.webServer as object), timeout: 60000 },
};
EOF
ls e2e/.auth 2>/dev/null; CI= timeout 300 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | tail -40; git status --short | grep -vE "^ M|src/|specgraph"
````
<details><summary>result, 1442 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[2/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K[3/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K  1) [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke ──────────────────────────────────────────────

    [31mTest timeout of 30000ms exceeded.[39m

    Error: locator.click: Test timeout of 30000ms exceeded.
    Call log:
    [2m  - waiting for getByRole('button', { name: 'Publish' })[22m
    [2m    - waiting for" http://localhost:3000/app/discussions" navigation to finish...[22m
    [2m    - navigated to "http://localhost:3000/app/discussions"[22m


      23 |   await page.getByLabel('Body').fill(discussion.body);
      24 |   await page.getByRole('button', { name: 'Submit' }).click();
    > 25 |   await page.getByRole('button', { name: 'Publish' }).click();
         |                                                       ^
      26 |   await page
      27 |     .getByLabel('Discussion Created')
      28 |     .getByRole('button', { name: 'Close' })
        at /work/bulletproof-react/apps/react-vite/e2e/tests/smoke.spec.ts:25:55

    Error Context: ../../../../tmp/pw-results/tests-smoke-smoke-chromium/error-context.md


[1A[2K  1 failed
    [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke ───────────────────────────────────────────────
  2 passed (40.9s)
?? tmp-pw.config.ts
````
</details>

**20. Bash** 
````
head -80 /tmp/pw-results/tests-smoke-smoke-chromium/error-context.md
````
<details><summary>result, 2526 chars</summary>

````
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: tests/smoke.spec.ts >> smoke
- Location: e2e/tests/smoke.spec.ts:7:1

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.click: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByRole('button', { name: 'Publish' })
    - waiting for" http://localhost:3000/app/discussions" navigation to finish...
    - navigated to "http://localhost:3000/app/discussions"

```

# Page snapshot

```yaml
- generic [ref=e2]:
  - generic [ref=e3]:
    - img [ref=e5]
    - button "Open Tanstack query devtools" [ref=e53] [cursor=pointer]:
      - img [ref=e54]
  - generic [ref=e102]:
    - complementary [ref=e103]:
      - navigation [ref=e104]:
        - link "Workflow Bulletproof React" [ref=e106] [cursor=pointer]:
          - /url: /
          - img "Workflow" [ref=e107]
          - generic [ref=e108]: Bulletproof React
        - link "Dashboard" [ref=e109] [cursor=pointer]:
          - /url: /app
          - img [ref=e110]
          - text: Dashboard
        - link "Activity" [ref=e113] [cursor=pointer]:
          - /url: /app/activity
          - img [ref=e114]
          - text: Activity
        - link "Discussions" [ref=e116] [cursor=pointer]:
          - /url: /app/discussions
          - img [ref=e117]
          - text: Discussions
        - link "Users" [ref=e119] [cursor=pointer]:
          - /url: /app/users
          - img [ref=e120]
          - text: Users
        - link "Reports" [ref=e125] [cursor=pointer]:
          - /url: /app/reports
          - img [ref=e126]
          - text: Reports
    - generic [ref=e128]:
      - banner [ref=e129]:
        - button "Open user menu" [ref=e130] [cursor=pointer]:
          - generic [ref=e131]:
            - generic [ref=e132]: Open user menu
            - img [ref=e133]
      - main [ref=e136]:
        - generic [ref=e137]:
          - heading "Discussions" [level=1] [ref=e139]
          - generic [ref=e140]:
            - generic [ref=e141]:
              - generic [ref=e142]:
                - generic [ref=e143]:
                  - generic [ref=e144]: Search discussions
                  - searchbox "Search discussions" [ref=e145]
                - generic [ref=e146]:
                  - generic [ref=e147]: Sort by
                  - combobox "Sort by" [ref=e148]:
                    - option
... [26 more characters]
````
</details>

**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rn "Activity\|Reports" src --include=*.tsx | head; (ss -ltnp 2>/dev/null | grep -E ":300[0-9]|:5173") ; for p in $(pgrep -f vite); do echo $p $(readlink /proc/$p/cwd); tr '\0' ' ' </proc/$p/cmdline; echo; done; sed -n 80,200p /tmp/pw-results/tests-smoke-smoke-chromium/error-context.md
````
<details><summary>result, 5473 chars</summary>

````
                    - option "Newest first" [selected]
                    - option "Oldest first"
                    - option "Title A–Z"
              - button "Create Discussion" [ref=e150] [cursor=pointer]:
                - img [ref=e152]
                - generic [ref=e153]: Create Discussion
            - generic [ref=e154]:
              - table [ref=e156]:
                - rowgroup [ref=e157]:
                  - row "Title Created At Comments" [ref=e158]:
                    - columnheader "Title" [ref=e159]
                    - columnheader "Created At" [ref=e160]
                    - columnheader "Comments" [ref=e161]
                    - columnheader [ref=e162]
                    - columnheader [ref=e163]
                    - columnheader [ref=e164]
                - rowgroup [ref=e165]:
                  - row "De-engineered eco-centric installation Today, 07:31 0 comments View Pin Delete Discussion" [ref=e166]:
                    - cell "De-engineered eco-centric installation" [ref=e167]
                    - cell "Today, 07:31" [ref=e168]
                    - cell "0 comments" [ref=e169]
                    - cell "View" [ref=e170]:
                      - link "View" [ref=e171] [cursor=pointer]:
                        - /url: /app/discussions/5EE2fEC7qkHIFjnMY4LED
                    - cell "Pin" [ref=e172]:
                      - button "Pin" [ref=e173] [cursor=pointer]:
                        - generic [ref=e174]: Pin
                    - cell "Delete Discussion" [ref=e175]:
                      - button "Delete Discussion" [ref=e176] [cursor=pointer]:
                        - img [ref=e178]
                        - generic [ref=e181]: Delete Discussion
              - navigation "pagination" [ref=e182]:
                - list [ref=e183]:
                  - listitem [ref=e184]:
                    - link "1" [ref=e185] [cursor=pointer]:
                      - /url: /app/discussions
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | 
  3  | import {
  4  |   createDiscussion,
  5  |   createComment,
  6  | } from '../../src/testing/data-generators';
  7  | test('smoke', async ({ page }) => {
  8  |   const discussion = createDiscussion();
  9  |   const comment = createComment();
  10 | 
  11 |   await page.goto('/');
  12 |   await page.getByRole('button', { name: 'Get started' }).click();
  13 |   await page.waitForURL('/app');
  14 | 
  15 |   // create discussion:
  16 |   await 
... [2973 more characters]
````
</details>

**22. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **e2e tested the wrong app (major).** Ran `playwright test` with the repo config (port 3000, `reuseExistingServer`). Something else was already listening on 3000 and Playwright silently used it: the page snapshot had "Activity"/"Reports" links that this repo does not have, and the smoke test failed there. Wanted: a failure saying the port is taken. Did: reran on another port with `reuseExistingServer: false` through a temporary config (deleted afterwards); left the other server alone and took nothing from what it showed.
EOF
sed -i "s/reporter: 'line',/reporter: 'line',\n  projects: base.projects,/; s/timeout: 60000 }/timeout: 60000, command: 'yarn dev --port 3417 --strictPort', port: 3417, reuseExistingServer: false }/" tmp-pw.config.ts
CI= timeout 300 yarn -s playwright test -c tmp-pw.config.ts 2>&1 | tail -30
````
<details><summary>result, 472 chars</summary>

````
Running 3 tests using 2 workers

[1A[2K[1/3] [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate
[1A[2K[WebServer] Browserslist: caniuse-lite is outdated. Please run:
[WebServer]   npx update-browserslist-db@latest
[WebServer]   Why you should do it regularly: https://github.com/browserslist/update-db#readme

[1A[2K[2/3] [chromium] › e2e/tests/profile.spec.ts:3:1 › profile
[1A[2K[3/3] [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke
[1A[2K  3 passed (32.0s)
````
</details>

All 3 e2e tests pass against this code. Now cleaning up and committing.


**23. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat >> /work/handoff/worklog.md <<'EOF'
- **Comment list hid names (minor).** `comments-list.tsx` wrapped date, author and delete button in the delete permission, so a USER saw no name on other people's comments, and hiding the button for closed discussions the same way would have hidden names from everyone. Did: the permission now wraps only the button.
- **Mock database is shared between tests of one file (minor).** A new assertion "nothing stored yet" found the discussion of an earlier test. Did: compare counts.
- **Request against existing spec (minor, guessed).** "Asks first ... with Cancel" conflicts with FORMS-DISCARD (`Keep editing`) and with publishing through `Submit` in the create form. Did: renamed to `Cancel`; `Submit` now asks too.
EOF
rm -rf tmp-pw.config.ts e2e/.auth playwright-report test-results
cd ../..; git add -A; git status --short | grep -vE "^M  (apps/react-vite/src|specgraph)|^A  (apps/react-vite/src|specgraph)"
git commit -q -F - <<'EOF'
Close discussions, ask before irreversible actions, name former members

- Admins close and reopen a discussion; while closed, edits, new comments
  and comment deletion are refused with 409 and not offered.
- Publishing (a draft or a new discussion) asks first.
- The list shows the number of comments, written as "99+" above 99.
- People who are no longer in the team are named "Former member".

Open decisions:
- `Submit` of a new discussion counts as publishing and asks; alternative: only drafts ask (POL-CONFIRM)
- The discard question's `Keep editing` is now `Cancel`; alternative: keep the label (POL-CONFIRM, FORMS-DISCARD)
- Editing a discussion or profile does not ask; alternative: treat overwriting as irreversible (POL-CONFIRM)
- Close and reopen act without asking and without a success message; drafts cannot be closed (DOM-DISC-CLOSED, API-DISC-CLOSE, DISC-CLOSE-UI)
- A closed discussion shows `Closed` on its page too; alternative: list only (DISC-CLOSE-UI)
- A page loaded before someone else closed it is not reloaded on refusal, to keep written text (DISC-CLOSE-UI)
- Date and author of comments are shown to everyone, not only to who may delete them (DISC-CLOSE-UI)
- Single-discussion answers no longer carry `authorId`; write answers keep it (TEAM-FORMER-MEMBER)
- The answer to removing a user is only the former-member name (TEAM-FORMER-MEMBER)
EOF
ursus sync --code apps/react-vite/src apps/react-vite/e2e; ursus check --strict; ursus fmt --check && echo fmt-ok
cd apps/react-vite; yarn -s check-types && yarn -s lint && echo types-lint-ok; yarn -s vitest run 2>&1 | grep -E "×|FAIL|Tests |Test Files"; git status --short; git show --stat HEAD | tail -3
````
<details><summary>result, 374 chars</summary>

````
M  apps/react-vite/e2e/tests/smoke.spec.ts
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
fmt-ok
types-lint-ok
 Test Files  33 passed (33)
      Tests  121 passed (121)
 specgraph/nodes/policies/POL-FORMER-MEMBER.json    |  17 +++
 specgraph/nodes/policies/POL-SUCCESS-MSG.json      |   3 +-
 52 files changed, 1137 insertions(+), 99 deletions(-)
````
</details>

All four changes are built in `apps/react-vite`, including the mocked API, with the spec graph updated in the same single commit.

**What you get**
- **Closing:** admins can close and reopen a discussion on its page. While it is closed, edits, new comments and comment deletion are refused with 409 `Discussion is closed` and aren't offered. Pinning and deleting the discussion still work.
- **Asking first:** publishing a draft now asks in a dialog with "Publish" and "Cancel". Deleting already did.
- **Comment numbers:** each list row shows the count, up to "99+ comments". The rule is written down for any later counts.
- **People who left:** they appear as "Former member", and the API sends nothing else about them.

**Decisions I made for you (please overrule any you dislike)**
- **New discussions:** "Submit" also publishes, so it now asks too.
- **Discard question:** "Keep editing" is now "Cancel", to match your rule.
- **Edits:** saving over a discussion or profile does not ask. Close and reopen don't either, since each undoes the other.
- **Drafts:** they can't be closed.
- **Stale pages:** a page opened before someone else closed the discussion still shows the buttons until reloaded. The API refuses the change, and the page isn't reloaded, so typed text isn't lost.
- **Comment headers:** regular users now see the date and author on everyone's comments. Before, they saw them only on their own, so "Former member" would never have reached them.

The commit message lists these and a few smaller ones.

**Checks**
- **Unit and integration tests:** 121 of 121 pass.
- **Type check and lint:** clean.
- **Spec graph:** `ursus check --strict`, `fmt --check` and `sync` pass.
- **Test strength:** I broke 16 of the new rules one at a time in the code, and a test failed each time.
- **End-to-end:** all 3 Playwright tests pass. I updated the smoke test to confirm "Publish".

**Watch out for**
- **Port 3000:** another app was already running there, and the Playwright config silently tested that instead of this code. I reran on a different port and left that app running.
- **Existing gaps in the mocked API, not fixed:**
  - An admin from another team can delete comments on open discussions.
  - Comments can be read across teams.
  - A new comment can claim any `authorId`.

  Check that your real backend doesn't do the same.

The work log is in `/work/handoff/worklog.md`.
