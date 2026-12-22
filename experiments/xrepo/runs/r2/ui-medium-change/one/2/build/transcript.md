# 2 / build


**1. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head; git status; ls; ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs; ursus --help; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; cat /work/handoff/worklog.md
````
<details><summary>result (error), 10641 chars</summary>

````
Exit code 1
5b3d7ac Initial commit
On branch main
nothing to commit, working tree clean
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

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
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
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec
... [8141 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 27265 chars</summary>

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
=== nodes/api_contracts/API-DISC-LIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-LIST",
  "type": "api_contract",
  "title": "GET /discussions with search, sort and page",
  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC
... [24765 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat workflow.md minimalism.md constraints.md node-types.md edge-types.md cli.md
````
<details><summary>result, 2265 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c832ffa2-ed2e-4aa3-9a00-07f627383ee0/tool-results/bqe7mf13u.txt

Preview (start and end):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

[… 42.2KB omitted …]
Orphans are not a lint finding: [`check`](#check) reports them as errors.

After the findings, `lint` prints the weakly connected components (edge direction ignored; dangling links connect nothing):

```text
components: 3 (largest 180 node(s))
island (2 node(s)): ZED ZED-01
island (1 node(s)): LONE
```

`components: N (largest M node(s))` gives the count and the size of the largest component. Every other component is listed as an `island`, biggest first, with its node ids in graph order. Informational only: a graph with several components is not an error, but islands are worth a look.

## Decisions

!!! info "Schema ids"
    ursus uses its own ids, `https://ursus.invalid/schemas/{graph,node,graph-index,manifest-lock}.schema.json`, which are never fetched. `$schema` is optional; when present it must be exactly the id of the document's kind, any other value is a schema error.

!!! info "Golden data"
    The golden data was recorded against upstream specgraph, with paths made relative. The suite covers check cases (70 after the U5 rules),  in both modes, 20 query graphs, and 410 schema verdicts.

!!! info "Constraint semantics"
    Constraint and propagation rules use the fixed specgraph defaults: `contains`, `constrains`, `depends_on`, `supersedes`, layer type `layer`, grouping types `feature` and `layer`, and decision type `decision`. There is no mapping layer.

Not in this release: `--json` for `check` and `lint`, a configurable mapping, and MCP support.
</persisted-output>
Shell cwd was reset to /work/bulletproof-react
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; cat package.json; ls apps apps/react-vite apps/react-vite/src apps/react-vite/e2e* 2>/dev/null; grep -rniI "pinn\|/pin\b\|\bpin\b" apps --exclude-dir=node_modules --exclude-dir=dist --exclude-dir=.next -l
````
<details><summary>result, 3453 chars</summary>

````
{
  "name": "bulletproof-react",
  "private": true,
  "version": "1.0.0",
  "description": "A simple, scalable, and powerful architecture for building production ready React applications.",
  "scripts": {
    "prepare": "cd ./apps/nextjs-app && yarn && cd ../nextjs-pages && yarn && cd ../react-vite && yarn"
  },
  "author": "alan2207",
  "license": "MIT"
}
apps:
nextjs-app
nextjs-pages
react-vite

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
apps/nextjs-app/src/app/auth/layout.tsx
apps/nextjs-app/src/app/app/users/_components/admin-guard.tsx
apps/nextjs-app/src/components/ui/spinner/spinner.tsx
apps/nextjs-app/src/components/ui/spinner/index.ts
apps/nextjs-app/src/components/ui/spinner/spinner.stories.tsx
apps/nextjs-app/src/components/ui/button/button.tsx
apps/nextjs-app/src/features/comments/components/comments-list.tsx
apps/nextjs-app/src/features/discussions/components/discussion-view.tsx
apps/nextjs-app/src/features/discussions/components/discussions-list.tsx
apps/nextjs-app/src/features/users/components/users-list.tsx
apps/nextjs-app/yarn.lock
apps/nextjs-pages/src/app/provider.tsx
apps/nextjs-pages/src/app/pages/app/discussions/discussion.tsx
apps/nextjs-pages/src/components/layouts/dashboard-layout.tsx
apps/nextjs-pages/src/components/ui/spinner/spinner.tsx
apps/nextjs-pages/src/components/ui/spinner/index.ts
apps/nextjs-pages/src/components/ui/spinner/spinner.stories.tsx
apps/nextjs-pages/src/components/ui/button/button.tsx
apps/nextjs-pages/src/features/comments/components/comments-list.tsx
apps/nextjs-pages/src/features/discussions/components/discussion-view.tsx
apps/nextjs-pages/src/features/discussions/components/discussions-list.tsx
apps/nextjs-pages/src/features/users/components/users-list.tsx
apps/nextjs-pages/yarn.lock
apps/react-vite/src/app/routes/app/discussions/discussion.tsx
apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx
apps/react-vite/src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
apps/react-vite/src/app/provider.tsx
apps/react-vite/src/testing/mocks/db.ts
apps/react-vite/src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
apps/react-
... [953 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/opt/ursus/docs/workflow.md"
}
````
<details><summary>result, 9364 chars</summary>

````
1	# Workflow with agents
2	
3	The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.
4	
5	!!! note
6	    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).
7	
8	## Implement a behavior
9	
10	1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
11	2. **Gather context.** What the agent must know:
12	    - the node itself: `expectation`, own `constraints`, `verification`;
13	    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
14	    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
15	    - the foundations the work relies on (scaffolding).
16	
17	    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
18	3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
19	4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
20	5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
21	6. **Check the graph** with `--strict` if the work touched it.
22	
23	## Change the graph
24	
25	1. State the change as a node or an edge edit, never as prose in the code.
26	2. Prefer editing an existing n
... [6864 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/opt/ursus/docs/node-types.md"
}
````
<details><summary>result, 7253 chars</summary>

````
1	# Node types
2	
3	There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.
4	
5	All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.
6	
7	## Fields common to every node
8	
9	| Field | Rule |
10	|---|---|
11	| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
12	| `id` | required, see [identifiers](concepts.md#identifiers) |
13	| `type` | required, one of the 14 types |
14	| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
15	| `links` | optional object of [edge lists](edge-types.md) |
16	| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |
17	
18	## Summary matrix
19	
20	Required fields per kind (`R` required, `o` optional, `-` forbidden).
21	
22	| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
23	|---|---|---|---|---|---|---|
24	| grouping (`feature`, `layer`) | R | - | - | - | - | - |
25	| `behavior` | - | R | - | R (string) | o | - |
26	| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |
27	
28	Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.
29	
30	## Grouping nodes
31	
32	Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).
33	
34	=== "feature"
35	
36	    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).
37	
38	    - requires `description`; id at most 20 characters
39	    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`
40	
41	=== "layer"
42	
43	    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).
44	
45	    - same field rules as `feature`
46	    - a layer must not `depends_on` a feature (`layer_depends_feature`)
47	
48	## behavior
49	
50	One trigger, one behavior, one outcome.
51	
52	- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plai
... [4753 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/opt/ursus/docs/minimalism.md"
}
````
<details><summary>result, 5571 chars</summary>

````
1	# Minimalism properties
2	
3	A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.
4	
5	!!! warning "Status of this page"
6	    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).
7	
8	## 1. Atomic
9	
10	One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".
11	
12	## 2. Executable verification
13	
14	Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).
15	
16	**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:
17	
18	- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
19	- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
20	- it has `asserts` that no test it runs covers;
21	- it exercises something nearby (a build, a different case) instead of the stated outcome;
22	- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
23	- it does not pin a pr
... [3071 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/db.ts testing/mocks/handlers/discussions.ts testing/mocks/handlers/users.ts testing/mocks/handlers/auth.ts testing/mocks/utils.ts types/api.ts
````
<details><summary>result, 20649 chars</summary>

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

export const resetDb = () => {
  window.localStorage.clear();

... [18149 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/features/discussions/api/{pin,unpin,get-discussion,get-discussions,delete}*.ts src/features/discussions/components/{discussions-list,pin-discussion,discussion-view}.tsx src/lib/auth.tsx src/lib/authorization.tsx src/testing/test-utils.tsx src/testing/setup-tests.ts; cat package.json mock-server.ts playwright.config.ts; ls e2e/tests src/testing/mocks src/testing/mocks/handlers src/testing
````
<details><summary>result, 27796 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const pinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/pin`);
};

type UsePinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: pinDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const unpinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.delete(`/discussions/${discussionId}/pin`);
};

type UseUnpinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof unpinDiscussion>;
};

export const useUnpinDiscussion = ({
  mutationConfig,
}: UseUnpinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: unpinDiscussion,
  });
};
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
    queryFn: () => getDiscussion
... [25296 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/__tests__/discussions-pin.test.tsx testing/mocks/handlers/__tests__/discussions-{pin,write,list}.test.ts app/provider.tsx; cat app/routes/app/discussions/discussion.tsx | head -80; cat app/routes/app/discussions/discussions.tsx; grep -rn "discussion" testing/mocks/handlers/comments.ts | head; ls components/ui components/ui/*
````
<details><summary>result, 21517 chars</summary>

````
import { delay, http } from 'msw';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import {
  createDiscussion,
  createUser,
  renderApp,
  screen,
  userEvent,
  waitFor,
  within,
} from '@/testing/test-utils';

import DiscussionsRoute from '../discussions';

import { renderDiscussions, rowTitles } from './discussions-page';

const titles = ['First', 'Second', 'Third', 'Fourth'];

const row = (title: string) =>
  screen.getByText(title, { selector: 'td span' }).closest('tr')!;

const pinButton = (title: string, name: 'Pin' | 'Unpin') =>
  within(row(title)).getByRole('button', { name });

const isPinned = (title: string) =>
  within(row(title)).queryByText('Pinned', { exact: true }) !== null;

const waitForRows = () =>
  waitFor(() => expect(rowTitles()).toHaveLength(titles.length));

test('an admin pins and unpins a discussion', async () => {
  await renderDiscussions({ titles });
  await waitForRows();
  expect(screen.queryByText('Pinned')).not.toBeInTheDocument();
  server.use(
    http.put(`${env.API_URL}/discussions/:id/pin`, async () => {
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

  expect(await screen.findByText('Discussion Unpinned')).toBeInTheDocument();
  await waitFor(() =>
    expect(rowTitles()).toEqual(['Fourth', 'Third', 'Second', 'First']),
  );
  expect(pinButton('First', 'Pin')).toBeInTheDocument();
});

test('a fourth pin is refused with one message', async () => {
  await renderDiscussions({ titles });
  await waitForRows();
  for (const title of ['First', 'Second', 'Third']) {
    await userEvent.click(pinButton(title, 'Pin'));
    await waitFor(() => expect(isPinned(title)).toBe(true));
  }

  await userEvent.click(pinButton('Fourth', 'Pin'));

  const message = 'You can pin at most 3 discussions';
  expect(await screen.findByText(message)).toBeInTheDocument();
  await waitFor(() =>
    expect(
      within(pinButton('Fourth', 'Pin')
... [19017 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/mocks/index.ts src/components/ui/table/table.tsx src/components/layouts/dashboard-layout.tsx src/app/routes/app/discussions/__tests__/discussions-page.tsx src/app/routes/auth/{login,register}.tsx src/lib/react-query.ts src/lib/api-client.ts src/testing/data-generators.ts e2e/tests/smoke.spec.ts e2e/tests/auth.setup.ts; cat src/app/router.tsx; grep -rn "useLogout\|useLogin\|useRegister\|queryClient" src --include=*.tsx --include=*.ts | grep -v __tests__ | grep -v "features/discussions"; ls .env* node_modules/@mswjs/data/lib
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c832ffa2-ed2e-4aa3-9a00-07f627383ee0/tool-results/bn7fh42bx.txt

Preview (first 2KB):
import { env } from '@/config/env';

export const enableMocking = async () => {
  if (env.ENABLE_API_MOCKING) {
    const { worker } = await import('./browser');
    const { initializeDb } = await import('./db');
    await initializeDb();
    return worker.start();
  }
};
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
...
</persisted-output>
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/c832ffa2-ed2e-4aa3-9a00-07f627383ee0/tool-results/bn7fh42bx.txt"
}
````
<details><summary>result, 34648 chars</summary>

````
1	import { env } from '@/config/env';
2	
3	export const enableMocking = async () => {
4	  if (env.ENABLE_API_MOCKING) {
5	    const { worker } = await import('./browser');
6	    const { initializeDb } = await import('./db');
7	    await initializeDb();
8	    return worker.start();
9	  }
10	};
11	import { ArchiveX } from 'lucide-react';
12	import * as React from 'react';
13	
14	import { BaseEntity } from '@/types/api';
15	import { cn } from '@/utils/cn';
16	
17	import { TablePagination, TablePaginationProps } from './pagination';
18	
19	const TableElement = React.forwardRef<
20	  HTMLTableElement,
21	  React.HTMLAttributes<HTMLTableElement>
22	>(({ className, ...props }, ref) => (
23	  <div className="relative w-full overflow-auto">
24	    <table
25	      ref={ref}
26	      className={cn('w-full caption-bottom text-sm', className)}
27	      {...props}
28	    />
29	  </div>
30	));
31	TableElement.displayName = 'Table';
32	
33	const TableHeader = React.forwardRef<
34	  HTMLTableSectionElement,
35	  React.HTMLAttributes<HTMLTableSectionElement>
36	>(({ className, ...props }, ref) => (
37	  <thead ref={ref} className={cn('[&_tr]:border-b', className)} {...props} />
38	));
39	TableHeader.displayName = 'TableHeader';
40	
41	const TableBody = React.forwardRef<
42	  HTMLTableSectionElement,
43	  React.HTMLAttributes<HTMLTableSectionElement>
44	>(({ className, ...props }, ref) => (
45	  <tbody
46	    ref={ref}
47	    className={cn('[&_tr:last-child]:border-0', className)}
48	    {...props}
49	  />
50	));
51	TableBody.displayName = 'TableBody';
52	
53	const TableFooter = React.forwardRef<
54	  HTMLTableSectionElement,
55	  React.HTMLAttributes<HTMLTableSectionElement>
56	>(({ className, ...props }, ref) => (
57	  <tfoot
58	    ref={ref}
59	    className={cn(
60	      'border-t bg-muted/50 font-medium [&>tr]:last:border-b-0',
61	      className,
62	    )}
63	    {...props}
64	  />
65	));
66	TableFooter.displayName = 'TableFooter';
67	
68	const TableRow = React.forwardRef<
69	  HTMLTableRowElement,
70	  React.HTMLAttributes<HTMLTableRowElement>
71	>(({ className, ...props }, ref) => (
72	  <tr
73	    ref={ref}
74	    className={cn(
75	      'border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted',
76	      className,
77	    )}
78	    {...props}
79	  />
80	));
81	TableRow.displayName = 'TableRow';
82	
83	const TableHead = React.forwardRef<
84	  HTMLTableCellElement,
85	  React.ThHTMLAttributes<HTMLTableCellElement>
86	>(({ className, ...props }, ref
... [32148 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    s = s.replace(old, new, count)
    open(f, 'w').write(s)

f='src/testing/mocks/db.ts'
sub(f,"import { nanoid } from 'nanoid';\n","import { nanoid } from 'nanoid';\n\nimport { migrateStoredDb } from './migrate-db';\n")
sub(f,"    pinned: Boolean,\n","")
sub(f,"  comment: {\n","""  // one person's pin of one discussion, the id keeps the pair unique
  pin: {
    id: primaryKey(String),
    userId: String,
    discussionId: String,
  },
  comment: {
""")
sub(f,"""  const database = await loadDb();
  Object""","""  const database = await loadDb();
  // stored at once: the next `persistDb` of discussions would drop the old pins
  if (migrateStoredDb(database)) await storeDb(JSON.stringify(database));
  Object""")

open('src/testing/mocks/pin-id.ts','w').write("""export const toPinId = (userId: string, discussionId: string) =>
  `${userId}:${discussionId}`;
""")
open('src/testing/mocks/migrate-db.ts','w').write("""import { toPinId } from './pin-id';

type StoredDb = {
  user?: { id: string; teamId: string; role: string }[];
  discussion?: { id: string; teamId: string; pinned?: boolean }[];
  pin?: { id: string; userId: string; discussionId: string }[];
};

// Data saved before pins became personal holds `pinned` on the discussion.
// Such a pin becomes a pin of every admin of the discussion's team.
// Changes `data` in place and tells whether there was anything to change.
export const migrateStoredDb = (data: StoredDb) => {
  const discussions = data.discussion ?? [];
  if (!discussions.some((discussion) => 'pinned' in discussion)) return false;

  const pins = new Map((data.pin ?? []).map((pin) => [pin.id, pin]));

  data.discussion = discussions.map(({ pinned, ...discussion }) => {
    if (pinned) {
      for (const user of data.user ?? []) {
        if (user.role !== 'ADMIN' || user.teamId !== discussion.teamId) {
          continue;
        }
        const id = toPinId(user.id, discussion.id);
        pins.set(id, { id, userId: user.id, discussionId: discussion.id });
      }
    }
    return discussion;
  });
  data.pin = [...pins.values()];

  return true;
};
""")

f='src/testing/mocks/handlers/discussions.ts'
sub(f,"import { db, persistDb } from '../db';\n","import { db, persistDb } from '../db';\nimport { toPinId } from '../pin-id';\n")
sub(f,"const MAX_PINNED = 3;\n","")
sub(f,"// only these fields may be set by clients, anything else (e.g. pinned) is ignored","// only these fields may be set by clients, anything else is ignored")
sub(f,"""const setPinned = async (""","""const findPinnedIds = (userId: string) =>
  new Set(
    db.pin
      .findMany({ where: { userId: { equals: userId } } })
      .map((pin) => pin.discussionId),
  );

// `pinned` in an answer is always about the person asking
const withPinned = <T extends { id: string }>(
  discussion: T,
  pinnedIds: S
... [6871 more characters]
````
<details><summary>result, 11648 chars</summary>

````
src/features/discussions/components/discussions-list.tsx 204ms (unchanged)
src/features/discussions/components/pin-discussion.tsx 15ms (unchanged)
src/lib/auth.tsx 36ms (unchanged)
src/testing/mocks/db.ts 27ms (unchanged)
src/testing/mocks/handlers/discussions.ts 70ms (unchanged)
src/testing/mocks/migrate-db.ts 19ms (unchanged)
src/testing/mocks/pin-id.ts 2ms (unchanged)
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/discussions.ts
?? src/testing/mocks/migrate-db.ts
?? src/testing/mocks/pin-id.ts
[96msrc/app/routes/app/discussions/__tests__/discussions-pin.test.tsx[0m:[93m98[0m:[93m15[0m - [91merror[0m[90m TS2353: [0mObject literal may only specify known properties, and 'pinned' does not exist in type 'Partial<UpdateManyValue<{ id: PrimaryKey<string>; title: StringConstructor; body: StringConstructor; authorId: StringConstructor; teamId: StringConstructor; createdAt: () => number; }, { ...; }, { ...; }>>'.

[7m98[0m       data: { pinned: title === 'Important' },
[7m  [0m [91m              ~~~~~~[0m

  [96mnode_modules/@mswjs/data/lib/glossary.d.ts[0m:[93m72[0m:[93m9[0m
    [7m72[0m         data: Partial<UpdateManyValue<Dictionary[ModelName], Dictionary>>;
    [7m  [0m [96m        ~~~~[0m
    The expected type comes from property 'data' which is declared here on type 'QueryOptions & QuerySelector<Partial<Value<{ id: PrimaryKey<string>; title: StringConstructor; body: StringConstructor; authorId: StringConstructor; teamId: StringConstructor; createdAt: () => number; }, { ...; }>>> & { ...; }'

[96msrc/lib/auth.tsx[0m:[93m119[0m:[93m46[0m - [91merror[0m[90m TS2345: [0mArgument of type '(options?: Omit<UseMutationOptions<User, unknown, { email: string; password: string; }, unknown>, "mutationFn"> | undefined) => UseMutationResult<User, unknown, { email: string; password: string; }, unknown>' is not assignable to parameter of type '(options?: Omit<UseMutationOptions<User, Error, { email: string; password: string; }, unknown>, "mutationFn"> | undefined) => UseMutationResult<User, Error, { ...; }, unknown>'.
  Types of parameters 'options' and 'options' are incompatible.
    Type 'Omit<UseMutationOptions<User, Error, { email: string; password: string; }, unknown>, "mutationFn"> | undefined' is not assignable to type 'Omit<UseMutationOptions<User, unknown, { email: string; password
... [9148 more characters]
````
</details>

The three auth hooks can be much simpler than that generic wrapper, since every caller only passes `onSuccess`.


**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/edit2.py <<'EOF'
f='src/lib/auth.tsx'
s=open(f).read()
s=s.replace("""import {
  QueryClient,
  UseMutationOptions,
  UseMutationResult,
  useQueryClient,
}""","""import { useQueryClient }""")
a=s.index("// Cached answers are")
b=s.index("export const ProtectedRoute")
s=s[:a]+"""type AuthHookOptions = { onSuccess?: () => void };

// Cached answers are about the person who asked for them (e.g. their pins),
// so they must not be shown to whoever signs in or out next.
const useForgetCachedData = ({ onSuccess }: AuthHookOptions) => {
  const queryClient = useQueryClient();
  return {
    onSuccess: () => {
      queryClient.removeQueries({
        predicate: ({ queryKey }) => queryKey[0] !== USER_KEY[0],
      });
      onSuccess?.();
    },
  };
};

export const useLogin = (options: AuthHookOptions = {}) =>
  auth.useLogin(useForgetCachedData(options));
export const useRegister = (options: AuthHookOptions = {}) =>
  auth.useRegister(useForgetCachedData(options));
export const useLogout = (options: AuthHookOptions = {}) =>
  auth.useLogout(useForgetCachedData(options));

"""+s[b:]
open(f,'w').write(s)
f='src/testing/mocks/handlers/discussions.ts'
s=open(f).read()
a=s.index("const setPinned = async")
h,t=s[:a],s[a:]
t=t.replace("if (error) {","if (error || !user) {",1)
open(f,'w').write(h+t)
EOF
python3 -I /tmp/edit2.py
cat > src/testing/mocks/handlers/__tests__/discussions-pin.test.ts <<'EOF'
import Cookies from 'js-cookie';

import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { AUTH_COOKIE } from '@/testing/mocks/utils';
import {
  createDiscussion,
  createUser,
  loginAsUser,
} from '@/testing/test-utils';

const setup = async ({ role = 'USER' } = {}) => {
  const user = await createUser({ role });
  await loginAsUser(user);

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

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);
const get = (id: string) => request('GET', `/discussions/${id}`);

const pinsOf = (discussionId: string) =>
  db.pin
    .findMany({ where: { discussionId: { equals: discussionId } } })
    .map((p) => p.userId);

test.each(['USER', 'ADMIN'])(
  'a member with role %s pins and unpins, and GET reflects it',
  async (role) => {
    const { user, add } = await setup({ role });
    const { id } = await add();

    expect(await pin(id)).toMatchObject({
      status: 200,
      body: { id, pinned: true },
    });
    expe
... [15445 more characters]
````
<details><summary>result, 4269 chars</summary>

````
 M src/app/routes/app/discussions/__tests__/discussions-page.tsx
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/index.css
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
?? src/lib/__tests__/account-switch.test.tsx
?? src/testing/mocks/__tests__/
?? src/testing/mocks/migrate-db.ts
?? src/testing/mocks/pin-id.ts
[96msrc/lib/__tests__/account-switch.test.tsx[0m:[93m25[0m:[93m66[0m - [91merror[0m[90m TS2345: [0mArgument of type '"theirs"' is not assignable to parameter of type 'Updater<void | undefined, void | undefined>'.

[7m25[0m       <button onClick={() => queryClient.setQueryData(['probe'], 'theirs')}>
[7m  [0m [91m                                                                 ~~~~~~~~[0m


Found 1 error in src/lib/__tests__/account-switch.test.tsx[90m:25[0m

 ✓ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test) 2485ms
   ✓ should create, render and delete discussions 2483ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 1007ms
 ✓ src/testing/mocks/__tests__/migrate-db.test.ts  (3 tests) 9ms
 ✓ src/lib/__tests__/account-switch.test.tsx  (3 tests) 1676ms
   ✓ logout forgets what was cached for the previous person 681ms
   ✓ login forgets what was cached for the previous person 515ms
   ✓ register forgets what was cached for the previous person 478ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 1979ms
   ✓ a created discussion is unpinned even if the request says otherwise 695ms
   ✓ an edit cannot pin a discussion 631ms
   ✓ editing the title of a pinned discussion keeps it pinned 643ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 234ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2849ms
   ✓ offers to clear a search without matches and keeps the sort 903ms
   ✓ does not show the message while the results load 724ms
   ✓ shows the plain empty state without a search 457ms
   ✓ does not show the message on a page past the end of the matches 763ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 209ms
 ✓ src/components/ui/drawer/__t
... [1769 more characters]
````
</details>

The in-memory mock DB carries over between tests in one file, so I'll count only the pins each test made. I'll also revert the `index.css` reformat that prettier introduced.


**15. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
git checkout src/index.css
python3 -I - <<'EOF'
f='src/testing/mocks/handlers/__tests__/discussions-pin.test.ts'
s=open(f).read()
s=s.replace("""  const { add } = await setup();
  for (let i = 0; i < 12; i++) {
    const { id } = await add();
    expect((await pin(id)).status).toBe(200);
  }
  expect(db.pin.count()).toBe(12);""","""  const { user, add } = await setup();
  for (let i = 0; i < 12; i++) {
    const { id } = await add();
    expect((await pin(id)).status).toBe(200);
    expect(pinsOf(id)).toEqual([user.id]);
  }""")
s=s.replace("""    expect(await unpin(id)).toEqual(notFound);
  }
  expect(db.pin.count()).toBe(0);""","""    expect(await unpin(id)).toEqual(notFound);
    expect(pinsOf(id)).toEqual([]);
  }""")
open(f,'w').write(s)
f='src/lib/__tests__/account-switch.test.tsx'
s=open(f).read()
s=s.replace("queryClient.setQueryData(['probe'], 'theirs')","queryClient.setQueryData<string>(['probe'], 'theirs')")
open(f,'w').write(s)
EOF
npx prettier --write src/lib/__tests__ src/testing >/dev/null; yarn -s check-types && yarn -s lint && yarn -s vitest run 2>&1 | tail -8; git status --short
````
<details><summary>result, 1082 chars</summary>

````
Updated 1 path from the index
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 659ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 657ms

 Test Files  24 passed (24)
      Tests  81 passed (81)
   Start at  17:14:49
   Duration  36.01s (transform 1.26s, setup 12.43s, collect 12.39s, tests 66.07s, environment 8.23s, prepare 1.72s)

 M src/app/routes/app/discussions/__tests__/discussions-page.tsx
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
?? src/lib/__tests__/account-switch.test.tsx
?? src/testing/mocks/__tests__/
?? src/testing/mocks/migrate-db.ts
?? src/testing/mocks/pin-id.ts
````
</details>

All checks pass. Now I'll bring the graph in line with the code.


**16. Bash** 
````
cd /work/bulletproof-react
cat > /tmp/graph.py <<'EOF'
import json
def edit(path, fn):
    d=json.load(open(path)); fn(d); open(path,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
N='specgraph/nodes/'
V='cd apps/react-vite && yarn vitest run '
def u(d,**kw): d.update(kw)
def ver(cmd,asserts): return [{'command':V+cmd,'asserts':asserts}]

edit(N+'domains/DOM-DISC-PIN.json', lambda d: u(d, title='Pin: one person\'s mark on a discussion',
 statement="A pin belongs to one user and one discussion of that user's team. Every signed-in user can pin and unpin any discussion of their team, whatever their role. A pin counts only for the person who set it: `pinned: boolean` in an answer says whether the person asking has pinned that discussion, and nobody else's pins change it or their list order. There is no limit on the number of pins. A discussion has at most one pin per user. Deleting a discussion deletes all pins of it. The API keeps pins per person; what the UI shows is not enforcement.",
 verification=[V+'src/testing/mocks/handlers/__tests__/discussions-pin.test.ts']))

edit(N+'api_contracts/API-DISC-PIN.json', lambda d: u(d,
 statement="PUT {API_URL}/discussions/:discussionId/pin pins the discussion for the caller and DELETE on the same URL removes the caller's pin; neither takes a body; success is 200 with the discussion, `pinned` being the caller's new state, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 404 `Discussion not found` when the id is not a discussion of the caller's team. Pinning a pinned discussion and unpinning an unpinned one succeed and change nothing. Decided for the owner: dedicated endpoints and these status codes."))

edit(N+'api_contracts/API-DISC-LIST.json', lambda d: u(d,
 statement=d['statement'].split(' Each Discussion carries')[0]+" Every answer that carries a Discussion (this list, GET /discussions/:id, create, edit, delete, pin, unpin) has `pinned: boolean`, true exactly when the caller has pinned it (DOM-DISC-PIN). It is computed per request and is not a field of the `discussion` model in src/testing/mocks/db.ts."))

def dom_list(d):
    s=d['statement']
    s=s.replace("Order: matching pinned discussions first, then matching unpinned ones","Order: matching discussions that the person asking has pinned (DOM-DISC-PIN) first, then the other matching ones")
    d['statement']=s
edit(N+'domains/DOM-DISC-LIST.json', dom_list)

def api_list(d):
    a=d['verification'][0]['asserts']
    a.append("the order and `pinned` follow the caller's own pins, not a teammate's, with more pinned discussions than one page holds")
edit(N+'behaviors/DISC-API-LIST.json', api_list)

edit(N+'behaviors/DISC-API-PIN.json', lambda d: u(d, title="Pin API keeps each person's own pins",
 expectation="When a client calls PUT or DELETE /discussions/:id/pin, the mocked API adds or removes the caller's own pin, or refuses exactly as API-DISC-PIN says.",
 verific
... [3415 more characters]
````
<details><summary>result, 1314 chars</summary>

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
      --category <CATEGORY>          
      --severity <SEVERITY>          
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
Add a link: `ursus link FROM depends_on TO`

Usage: ursus link [OPTIONS] <FROM> <EDGE> <TO>

Arguments:
  <FROM>  
  <EDGE>  
  <TO>    

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
````
</details>

**17. Bash** 
````
cd /work/bulletproof-react
V='cd apps/react-vite && yarn vitest run'
ursus new behavior DISC-PIN-DELETE --parent DISC --title "Deleting a discussion deletes its pins" \
 --expectation "When a discussion is deleted through the API, the pins everyone had on it are removed, and pins of other discussions stay." \
 --verification "$V src/testing/mocks/handlers/__tests__/discussions-pin.test.ts" \
 --assert "pins of two people on the deleted discussion are gone and a pin on another discussion stays"
ursus new behavior DISC-PIN-CARRY --parent DISC --title "Pins saved by the old version become the admins' pins" \
 --expectation "When the mocked API loads data in which discussions still carry \`pinned\`, every admin of a pinned discussion's team gets their own pin of it, nobody else does, and the converted data is stored." \
 --verification "$V src/testing/mocks/__tests__/migrate-db.test.ts" \
 --assert "each admin of the team gets a pin, a USER of the team, another team's admin and unpinned discussions get none" \
 --assert "the converted data is stored at once without \`pinned\`, so the pins survive a later write of discussions and a reload" \
 --assert "a carried pin that was removed does not come back on reload"
ursus new behavior DISC-PIN-ACCOUNT --parent DISC --title "The next person in the same tab sees nothing cached for the previous one" \
 --expectation "When someone logs in, registers or logs out in the running app, the cached answers of the previous person are dropped, so that their pins and pinned-first order are not shown to the next one." \
 --verification "$V src/lib/__tests__/account-switch.test.tsx" \
 --assert "cached data other than the signed-in user is gone after logout, after login and after register"
python3 -I - <<'EOF'
import json
def edit(i,c):
    p=f'specgraph/nodes/behaviors/{i}.json'; d=json.load(open(p)); d['constraints']=c
    open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
edit('DISC-PIN-CARRY',[
 "Pins are stored as the `pin` model of src/testing/mocks/db.ts (`userId`, `discussionId`, id `<userId>:<discussionId>`); the conversion runs in initializeDb, for the browser data and for mocked-db.json alike.",
 "Data counts as old when a stored discussion has a `pinned` key, whether true or false.",
 "Decided for the owner: \"the admins of that team\" are those who are admins when the data is first loaded by this version; someone who becomes an admin later gets none."])
edit('DISC-PIN-ACCOUNT',[
 "The queries for lists are not keyed by user, and the list's clientLoader returns cached data however old it is. So `useLogin`, `useRegister` and `useLogout` of src/lib/auth.tsx remove every cached query except the signed-in user. The 401 redirect reloads the page and needs nothing."])
EOF
for n in DISC-PIN-DELETE DISC-PIN-CARRY DISC-PIN-ACCOUNT; do ursus link DOM-DISC-PIN constrains $n; done
ursus link DISC-PIN-DELETE depends_on DISC-API-PIN
ursus link DISC-PIN-CARRY depends_on DISC-API-PIN
ursus link DISC-PIN-ACCOUN
... [225 more characters]
````
<details><summary>result, 5822 chars</summary>

````
created nodes/behaviors/DISC-PIN-DELETE.json
created nodes/behaviors/DISC-PIN-CARRY.json
created nodes/behaviors/DISC-PIN-ACCOUNT.json
linked
linked
linked
linked
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 20 node(s))
error: unexpected argument 'API-DISC-PIN' found

Usage: ursus affected [OPTIONS] <ID>

For more information, try '--help'.
specgraph/nodes/domains/DOM-DISC-PIN.json:6:  "statement": "A pin belongs to one user and one discussion of that user's team. Every signed-in user can pin and unpin any discussion of their team, whatever their role. A pin counts only for the person who set it: `pinned: boolean` in an answer says whether the person asking has pinned that discussion, and nobody else's pins change it or their list order. There is no limit on the number of pins. A discussion has at most one pin per user. Deleting a discussion deletes all pins of it. The API keeps pins per person; what the UI shows is not enforcement.",
specgraph/nodes/policies/POL-DISC-CODE.json:6:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
specgraph/nodes/decisions/DEC-DISC-URL.json:6:  "statement": "On /app/discussions the search term, sort and page are 
... [3322 more characters]
````
</details>

**18. Bash** 
````
cd /work/bulletproof-react
for n in DOM-DISC-PIN API-DISC-PIN API-DISC-LIST DOM-DISC-LIST DISC-API-PIN; do echo "== $n"; ursus affected $n; done
mkdir -p /work/handoff
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- `ursus affected A B C` — tried to check several edited nodes at once, as `ursus context` allows; it takes one id ("unexpected argument"). Looped over the ids instead. Minor.
- Mock DB in tests — `resetDb` only clears localStorage, the in-memory records stay for the whole test file. A `db.pin.count()` assertion failed because of it; assert per discussion instead. Minor.
- `npx prettier --write src` also reformats `src/index.css`, which this work did not touch; reverted it. Minor.
EOF
````
<details><summary>result, 2788 chars</summary>

````
== DOM-DISC-PIN
constrained	API-DISC-PIN	0	Pin and unpin endpoints
constrained	DISC-API-PIN	0	Pin API keeps each person's own pins
constrained	DISC-API-WRITE	0	Create and edit requests cannot set the pinned state
constrained	DISC-PIN-UI	0	Everyone pins from the list and sees only their own pins
constrained	DISC-PIN-DELETE	0	Deleting a discussion deletes its pins
constrained	DISC-PIN-CARRY	0	Pins saved by the old version become the admins' pins
constrained	DISC-PIN-ACCOUNT	0	The next person in the same tab sees nothing cached for the previous one
implementers	API-DISC-PIN	1	Pin and unpin endpoints
implementers	DISC-API-PIN	1	Pin API keeps each person's own pins
implementers	DISC-API-WRITE	1	Create and edit requests cannot set the pinned state
== API-DISC-PIN
constrained	DISC-API-PIN	0	Pin API keeps each person's own pins
constrained	DISC-PIN-UI	0	Everyone pins from the list and sees only their own pins
implementers	DISC-API-PIN	1	Pin API keeps each person's own pins
== API-DISC-LIST
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API keeps each person's own pins
constrained	DISC-API-WRITE	0	Create and edit requests cannot set the pinned state
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-PIN-UI	0	Everyone pins from the list and sees only their own pins
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
== DOM-DISC-LIST
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	API-DISC-LIST	1	GET /discussions with search, sort and page
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
== DISC-API-PIN
dependents	DISC-PIN-ACCOUNT	1	The next person 
... [288 more characters]
````
</details>

Next, the mutation check the skill asks for: break each stated property in turn and confirm a test fails.


**19. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
cat > /tmp/mut.py <<'EOF'
import subprocess
H='src/testing/mocks/handlers/discussions.ts'; M='src/testing/mocks/migrate-db.ts'; A='src/lib/auth.tsx'; DB='src/testing/mocks/db.ts'
L='src/features/discussions/components/discussions-list.tsx'; P='src/features/discussions/components/pin-discussion.tsx'
T='src/testing/mocks/handlers/__tests__/discussions-'
ui='src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx'
mig='src/testing/mocks/__tests__/migrate-db.test.ts'
acc='src/lib/__tests__/account-switch.test.tsx'
muts=[
 ('role check back',H,"if (error || !user) {","if (error || !user || user.role !== 'ADMIN') {",T+'pin.test.ts'),
 ('pins not per user',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",T+'pin.test.ts'),
 ('list ignores asker',H,".findMany({ where: { userId: { equals: userId } } })",".getAll()",T+'list.test.ts'),
 ('limit back',H,"      if (pinned) {\n","      if (pinned && db.pin.count({ where: { userId: { equals: user.id } } }) >= 3) {\n        return HttpResponse.json({}, { status: 400 });\n      }\n      if (pinned) {\n",T+'pin.test.ts'),
 ('no team check',H,"        teamId: {\n          equals: user.teamId,\n        },\n      },\n    });\n    if (!discussion)","      },\n    });\n    if (!discussion)",T+'pin.test.ts'),
 ('pins kept on delete',H,"db.pin.deleteMany({","db.pin.findMany({",T+'pin.test.ts'),
 ('edit answer no pin',H,"result && withPinned(result, findPinnedIds(user!.id))","result",T+'pin.test.ts'),
 ('writes take pinned',H,"...(body !== undefined && { body }),","...(body !== undefined && { body }),",None),
 ('not pinned first',H,"Number(b.pinned) - Number(a.pinned) || ","",T+'list.test.ts'),
 ('carry to all members',M,"user.role !== 'ADMIN' || ","",mig),
 ('carry to all teams',M," || user.teamId !== discussion.teamId","",mig),
 ('carry unpinned',M,"if (pinned) {","if (true) {",mig),
 ('not stored',DB,"if (migrateStoredDb(database)) await storeDb(JSON.stringify(database));","migrateStoredDb(database);",mig),
 ('pinned not stripped',M,"return discussion;","return { ...discussion, pinned };",mig),
 ('cache kept',A,"      queryClient.removeQueries({","      void ({",acc),
 ('admin only button',P,"    <Button\n","    <Button\n      hidden\n",ui),
 ('no hint',L,"Pins are personal","Pins",ui),
 ('no loading',P,"isLoading={mutation.isPending}","isLoading={false}",ui),
]
for name,f,old,new,test in muts:
    if not test: continue
    s=open(f).read(); assert old in s,name
    open(f,'w').write(s.replace(old,new,1))
    try:
        r=subprocess.run(['yarn','-s','vitest','run',test],capture_output=True,text=True,timeout=200)
        fails=[l.strip() for l in r.stdout.splitlines() if 'Tests ' in l]
        print(name,'CAUGHT' if r.returncode else 'SURVIVED',fails[-1:] )
    finally: open(f,'w').write(s)
EOF
python3 -I /tmp/mut.py; git diff --stat
````
<details><summary>result, 2259 chars</summary>

````
role check back CAUGHT ['Tests  5 failed | 3 passed (8)']
pins not per user CAUGHT ['Tests  1 failed | 7 passed (8)']
list ignores asker CAUGHT ['Tests  1 failed | 7 passed (8)']
limit back CAUGHT ['Tests  1 failed | 7 passed (8)']
no team check CAUGHT ['Tests  1 failed | 7 passed (8)']
pins kept on delete CAUGHT ['Tests  1 failed | 7 passed (8)']
edit answer no pin CAUGHT ['Tests  1 failed | 7 passed (8)']
not pinned first CAUGHT ['Tests  2 failed | 6 passed (8)']
carry to all members CAUGHT ['Tests  3 failed (3)']
carry to all teams CAUGHT ['Tests  3 failed (3)']
carry unpinned CAUGHT ['Tests  3 failed (3)']
not stored CAUGHT ['Tests  2 failed | 1 passed (3)']
pinned not stripped CAUGHT ['Tests  2 failed | 1 passed (3)']
cache kept CAUGHT ['Tests  3 failed (3)']
admin only button CAUGHT ['Tests  5 failed (5)']
no hint CAUGHT ['Tests  2 failed | 3 passed (5)']
no loading CAUGHT ['Tests  2 failed | 3 passed (5)']
 .../app/discussions/__tests__/discussions-page.tsx |   4 +-
 .../discussions/__tests__/discussions-pin.test.tsx | 114 +++++++-----
 .../discussions/components/discussions-list.tsx    | 129 +++++++-------
 .../discussions/components/pin-discussion.tsx      |  23 ++-
 apps/react-vite/src/lib/auth.tsx                   |  31 +++-
 apps/react-vite/src/testing/mocks/db.ts            |  11 +-
 .../handlers/__tests__/discussions-list.test.ts    |  41 ++++-
 .../handlers/__tests__/discussions-pin.test.ts     | 193 ++++++++++++---------
 .../handlers/__tests__/discussions-write.test.ts   |  26 +--
 .../src/testing/mocks/handlers/discussions.ts      |  98 ++++++-----
 specgraph/graph.json                               |  15 ++
 specgraph/nodes/api_contracts/API-DISC-LIST.json   |   2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json    |   2 +-
 specgraph/nodes/behaviors/DISC-API-LIST.json       |   3 +-
 specgraph/nodes/behaviors/DISC-API-PIN.json        |  18 +-
 specgraph/nodes/behaviors/DISC-API-WRITE.json      |   8 +-
 specgraph/nodes/behaviors/DISC-PIN-UI.json         |  23 +--
 specgraph/nodes/domains/DOM-DISC-LIST.json         |   2 +-
 specgraph/nodes/domains/DOM-DISC-PIN.json          |   9 +-
 specgraph/nodes/features/DISC.json                 |   5 +-
 20 files changed, 457 insertions(+), 300 deletions(-)
````
</details>

All 17 mutations were caught. Last, the real app in Chromium: the repo's e2e suite, then old-format data carried over, two accounts in one tab.


**20. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat .env
cat > pw-tmp.config.ts <<'EOF'
import base from './playwright.config';
export default {
  ...base,
  reporter: 'list',
  outputDir: '/tmp/pw-out',
  use: { ...base.use, launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
};
EOF
yarn dev --port 3000 > /tmp/dev.log 2>&1 &
sleep 6
timeout 200 yarn -s playwright test -c pw-tmp.config.ts 2>&1 | tail -30
cat > /tmp/browser.cjs <<'EOF'
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage();
  const errors = []; p.on('pageerror', (e) => errors.push(e.message));
  const hash = (s) => { let h = 5381, i = s.length; while (i) h = (h * 33) ^ s.charCodeAt(--i); return String(h >>> 0); };
  const u = (id, role) => ({ id, firstName: id, lastName: 'x', email: id + '@example.com', password: hash('password'), teamId: 't', role, bio: '', createdAt: 1 });
  const d = (id, createdAt, pinned) => ({ id, title: id, body: 'b', authorId: 'boss', teamId: 't', pinned, createdAt });
  await p.goto('http://localhost:3000/');
  await p.evaluate((data) => localStorage.setItem('msw-db', data), JSON.stringify({ user: [u('boss', 'ADMIN'), u('member', 'USER')], team: [{ id: 't', name: 't', description: '', createdAt: 1 }], discussion: [d('OldPinned', 1, true), d('Newer', 2, false)] }));
  await p.goto('http://localhost:3000/auth/login');
  const login = async (who) => {
    await p.getByLabel('Email Address').fill(who + '@example.com');
    await p.getByLabel('Password').fill('password');
    await p.getByRole('button', { name: 'Log in' }).click();
    await p.waitForURL('**/app');
    await p.getByRole('link', { name: 'Discussions' }).click();
    await p.locator('tbody tr').first().waitFor();
  };
  const rows = async () => (await p.locator('tbody tr td:first-child').allInnerTexts()).map((t) => t.replace(/\s+/g, ' '));
  const logout = async () => {
    await p.getByRole('button', { name: 'Open user menu' }).click();
    await p.getByRole('menuitem', { name: 'Sign Out' }).click();
    await p.waitForURL('**/auth/login**');
  };
  await login('boss'); console.log('admin', await rows());
  await logout(); await login('member'); console.log('member, same tab', await rows());
  await p.locator('tr', { hasText: 'Newer' }).getByRole('button', { name: 'Pin' }).click();
  await p.locator('tr', { hasText: 'Newer' }).getByRole('button', { name: 'Unpin' }).waitFor();
  console.log('member pinned', await rows());
  await p.screenshot({ path: '/tmp/list.png' });
  await p.reload(); await p.locator('tbody tr').first().waitFor(); console.log('member after reload', await rows());
  await logout(); await login('boss'); console.log('admin again', await rows());
  console.log('stored pins', await p.evaluate(() => JSON.parse(localStorage.getItem('msw-db')).pin.map((x) => x.id)), 'errors', errors);
  
... [154 more characters]
````
<details><summary>result, 2294 chars</summary>

````
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=true
Running 3 tests using 2 workers

  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (5.3s)
  ✓  2 [chromium] › e2e/tests/profile.spec.ts:3:1 › profile (4.6s)
  ✓  3 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (17.1s)

  3 passed (23.8s)
admin [ 'OldPinnedPinned', 'Newer' ]
node:internal/process/promises:394
    triggerUncaughtException(err, true /* fromPromise */);
    ^

page.waitForURL: Timeout 30000ms exceeded.
=========================== logs ===========================
waiting for navigation to "**/app" until "load"
  navigated to "http://localhost:3000/app/discussions"
============================================================
    at login (/tmp/browser.cjs:16:13)
    at async /tmp/browser.cjs:27:19 {
  log: [],
  name: 'TimeoutError'
}

Node.js v22.23.5
 M src/app/routes/app/discussions/__tests__/discussions-page.tsx
 M src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
 M src/features/discussions/components/discussions-list.tsx
 M src/features/discussions/components/pin-discussion.tsx
 M src/lib/auth.tsx
 M src/testing/mocks/db.ts
 M src/testing/mocks/handlers/__tests__/discussions-list.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-pin.test.ts
 M src/testing/mocks/handlers/__tests__/discussions-write.test.ts
 M src/testing/mocks/handlers/discussions.ts
 M ../../specgraph/graph.json
 M ../../specgraph/nodes/api_contracts/API-DISC-LIST.json
 M ../../specgraph/nodes/api_contracts/API-DISC-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-LIST.json
 M ../../specgraph/nodes/behaviors/DISC-API-PIN.json
 M ../../specgraph/nodes/behaviors/DISC-API-WRITE.json
 M ../../specgraph/nodes/behaviors/DISC-PIN-UI.json
 M ../../specgraph/nodes/domains/DOM-DISC-LIST.json
 M ../../specgraph/nodes/domains/DOM-DISC-PIN.json
 M ../../specgraph/nodes/features/DISC.json
?? src/lib/__tests__/account-switch.test.tsx
?? src/testing/mocks/__tests__/
?? src/testing/mocks/migrate-db.ts
?? src/testing/mocks/pin-id.ts
?? ../../specgraph/nodes/behaviors/DISC-PIN-ACCOUNT.json
?? ../../specgraph/nodes/behaviors/DISC-PIN-CARRY.json
?? ../../specgraph/nodes/behaviors/DISC-PIN-DELETE.json
[1]+  Exit 1                  yarn dev --port 3000 > /tmp/dev.log 2>&1
````
</details>

That timeout is a bug in my script: after signing out, the app sends you back to the page you came from, not to `/app`. I'll fix the script and rerun it.


**21. Bash** 
````
cd /work/bulletproof-react/apps/react-vite
sed -i "s#await p.waitForURL('\*\*/app');#await p.waitForURL(/\\\\/app(\\\\/discussions)?\$/);#" /tmp/browser.cjs; grep -n waitForURL /tmp/browser.cjs
yarn dev --port 3000 > /tmp/dev.log 2>&1 &
sleep 6; timeout 150 node /tmp/browser.cjs; kill %1; git status --short | grep -v "specgraph\|src/"
````
<details><summary>result, 375 chars</summary>

````
16:    await p.waitForURL(/\/app(\/discussions)?$/);
24:    await p.waitForURL('**/auth/login**');
admin [ 'OldPinnedPinned', 'Newer' ]
member, same tab [ 'Newer', 'OldPinned' ]
member pinned [ 'NewerPinned', 'OldPinned' ]
member after reload [ 'NewerPinned', 'OldPinned' ]
admin again [ 'OldPinnedPinned', 'Newer' ]
stored pins [ 'boss:OldPinned', 'member:Newer' ] errors []
````
</details>

**22. Read** 
````
{
 "file_path": "/tmp/list.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**23. Bash** 
````
cd /work/bulletproof-react; git diff apps/react-vite/src/testing/mocks/handlers/discussions.ts apps/react-vite/src/lib/auth.tsx | head -150; git config core.hooksPath; ls .git/hooks | grep -v sample; cd apps/react-vite && yarn -s check-types && yarn -s lint && yarn -s vitest run 2>&1 | tail -5; cd ../..; ursus check --strict; ursus fmt --check; git status --short | head -40
````
<details><summary>result, 6498 chars</summary>

````
diff --git a/apps/react-vite/src/lib/auth.tsx b/apps/react-vite/src/lib/auth.tsx
index 16aa4d3..d3c8386 100644
--- a/apps/react-vite/src/lib/auth.tsx
+++ b/apps/react-vite/src/lib/auth.tsx
@@ -1,3 +1,4 @@
+import { useQueryClient } from '@tanstack/react-query';
 import { configureAuth } from 'react-query-auth';
 import { Navigate, useLocation } from 'react-router';
 import { z } from 'zod';
@@ -72,8 +73,34 @@ const authConfig = {
   logoutFn: logout,
 };
 
-export const { useUser, useLogin, useLogout, useRegister, AuthLoader } =
-  configureAuth(authConfig);
+const USER_KEY = ['authenticated-user'];
+
+const auth = configureAuth({ ...authConfig, userKey: USER_KEY });
+
+export const { useUser, AuthLoader } = auth;
+
+type AuthHookOptions = { onSuccess?: () => void };
+
+// Cached answers are about the person who asked for them (e.g. their pins),
+// so they must not be shown to whoever signs in or out next.
+const useForgetCachedData = ({ onSuccess }: AuthHookOptions) => {
+  const queryClient = useQueryClient();
+  return {
+    onSuccess: () => {
+      queryClient.removeQueries({
+        predicate: ({ queryKey }) => queryKey[0] !== USER_KEY[0],
+      });
+      onSuccess?.();
+    },
+  };
+};
+
+export const useLogin = (options: AuthHookOptions = {}) =>
+  auth.useLogin(useForgetCachedData(options));
+export const useRegister = (options: AuthHookOptions = {}) =>
+  auth.useRegister(useForgetCachedData(options));
+export const useLogout = (options: AuthHookOptions = {}) =>
+  auth.useLogout(useForgetCachedData(options));
 
 export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
   const user = useUser();
diff --git a/apps/react-vite/src/testing/mocks/handlers/discussions.ts b/apps/react-vite/src/testing/mocks/handlers/discussions.ts
index f667abc..95b1b23 100644
--- a/apps/react-vite/src/testing/mocks/handlers/discussions.ts
+++ b/apps/react-vite/src/testing/mocks/handlers/discussions.ts
@@ -3,6 +3,7 @@ import { HttpResponse, http } from 'msw';
 import { env } from '@/config/env';
 
 import { db, persistDb } from '../db';
+import { toPinId } from '../pin-id';
 import {
   requireAuth,
   requireAdmin,
@@ -16,7 +17,6 @@ type DiscussionBody = {
 };
 
 const PAGE_SIZE = 10;
-const MAX_PINNED = 3;
 
 type ListedDiscussion = {
   title: string;
@@ -43,7 +43,7 @@ const compareBySort = (sort: string | null) => {
 const parsePage = (value: string | null) =>
   value && /^\d+$/.test(value) && Number(value) > 0 ? Number(value) : 1;
 
-
... [3998 more characters]
````
</details>

**24. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Make discussion pins personal

Every signed-in user can pin any discussion of their team, without a
limit, and a pin counts only for them. Pins are stored as their own
records; `pinned` in API answers is about the person asking. Old mock
data with `pinned` discussions becomes pins of the team's admins.
Cached queries are dropped on login, register and logout, so the next
person in the same tab does not see the previous one's pins.

Open decisions:
- "Admins of that team" are those at the first load of the new version, not later admins (DISC-PIN-CARRY)
- A sentence above the table says pins are personal, instead of new button or notification texts (DISC-PIN-UI)
- Drop all cached data on account change, instead of keying queries by user (DISC-PIN-ACCOUNT)
- Pins are separate records, not a list of users on the discussion (DISC-PIN-CARRY)
EOF
ursus sync --code apps/react-vite/src; git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md
````
<details><summary>result, 604 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
d394b04 Make discussion pins personal
5b3d7ac Initial commit
# Work log

- `ursus affected A B C` — tried to check several edited nodes at once, as `ursus context` allows; it takes one id ("unexpected argument"). Looped over the ids instead. Minor.
- Mock DB in tests — `resetDb` only clears localStorage, the in-memory records stay for the whole test file. A `db.pin.count()` assertion failed because of it; assert per discussion instead. Minor.
- `npx prettier --write src` also reformats `src/index.css`, which this work did not touch; reverted it. Minor.
````
</details>

Pins are now personal, and it's all in one commit (`d394b04`), code and graph together.

**What changed**
- Anyone signed in can pin or unpin any discussion of their team, with no limit.
- Pinned-first order and the "Pinned" label now show only for the person who pinned. `PUT`/`DELETE /discussions/:id/pin` and `pinned` in answers are about the person asking.
- Deleting a discussion removes everyone's pins on it.
- Old browser data (and `mocked-db.json`) is converted on load: each previously pinned discussion becomes a pin for every admin of its team.
- Logging in, registering or logging out now clears cached data. Without this, the next person in the same tab could see the previous person's pins.
- The graph is updated, with three new behaviors for deletion, carrying old pins over, and switching accounts.

**Decided for you**
- "Admins of that team" means those who are admins when the data is first loaded by the new version. Later admins don't get the old pins.
- To make clear that pins are private, this line sits above the table: "Pins are personal: only you see what you have pinned." Button and notification texts are unchanged.
- Cached data is cleared on account change, rather than stored separately per user.

**Checks**

| Check | Result |
|---|---|
| `yarn vitest run` | 81 of 81 passed |
| `yarn check-types`, `yarn lint` | clean |
| `ursus check --strict`, `fmt --check`, `sync` | clean |
| Playwright e2e suite | 3 of 3 passed |
| Chromium run with old-format data and two accounts in one tab | old pin showed for the admin only, the member's pin stayed the member's, no page errors |
| 17 deliberate breakages of the new behaviour | a test failed for each |

**Something I noticed but didn't change:** `DELETE /discussions/:id` doesn't check the team, so an admin who knows the id can delete another team's discussion, which now removes its pins too. It was like this before; it's a small fix if you want it.

The work log is in `/work/handoff/worklog.md`, with three minor entries.
