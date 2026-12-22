# 2 / author


**1. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline | head; git status --short
````
<details><summary>result, 7721 chars</summary>

````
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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [5221 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat node-types.md edge-types.md minimalism.md cli.md
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/2310613c-9eb8-4234-a5aa-86ea0c178484/tool-results/bee6f43jo.txt

Preview (first 2KB):
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (string) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

...
</persisted-output>
Shell cwd was reset to /work/bulletproof-react
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; ls specgraph/nodes; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done | head -c 60000; ursus stats
````
<details><summary>result, 2873 chars</summary>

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
api_contracts
behaviors
decisions
domains
features
policies
cat: specgraph/nodes/api_contracts: Is a directory
cat: specgraph/nodes/behaviors: Is a directory
cat: specgraph/nodes/decisions: Is a directory
cat: specgraph/nodes/domains: Is a directory
cat: specgraph/nodes/features: Is a directory
cat: specgraph/nodes/policies: Is a directory
... [373 more characters]
````
</details>

**4. Bash** 
````
cd specgraph/nodes; for f in */*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 25004 chars</summary>

````
=== api_contracts/API-DISC-LIST.json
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
=== api_contracts/API-DISC-PIN.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-DISC-PIN",
  "type": "api_contract",
  "title": "Pin and unpin endpoints",
  "statement": "PUT {API_URL}/discussions/:discussionId/pin pins and DELETE on the same URL unpins; neither takes a body; success is 200 with the updated discussion, persisted like the other writes (persistDb). Refusals leave the data unchanged and answer `{ message }`: 401 when not signed in; 403 for a signed-in non-admin; 404 `Discussion not found` when the id is not a discussion of the caller's team; 400 `You can pin at most 3 discussions` when the discussion is unpinned and the team already has 3 pinned. Pinning a pinned discussion (even with 3 pinned) and unpinning an unpinned one succeed and change nothing. The limit counts only the caller's team. Decided for the owner: dedicated endpoints and these status codes. The older discussion handlers answer a non-admin with 500; they are left as they are.",
  "verification": [
    "cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts"
  ],
  "links": {
... [22504 more characters]
````
</details>

**5. Bash** 
````
cd /opt/ursus/docs; cat node-types.md | sed -n 40,250p
````
<details><summary>result, 4988 chars</summary>

````
=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `statement`, `category`, `severity`, `pins`, `artifact`

```json
{
  "id": "TODO-02",
  "type": "behavior",
  "title": "Complete Todo Item",
  "expectation": "When the user clicks the checkbox of an item, the item is marked as complete.",
  "constraints": ["Completed items remain in the list"],
  "verification": [
    {
      "command": "npm test -- --grep TODO-02",
      "asserts": ["the item is shown as complete", "it is still in the list"]
    }
  ],
  "links": { "depends_on": ["TODO-01"] }
}
```

## Contract-shaped nodes

All require `statement` (at least 1 character) and `verification`, a non-empty array of checks (see [verification entries](#verification-entries)). `description` and `expectation` are forbidden. Optional: `constraints`, `pins`, `links`, `metadata`.

### Core types

| Type | Purpose | Extra rule |
|---|---|---|
| `decision` | A technical choice that two implementers could otherwise make differently. | `category` required: `architecture`, `stack`, `pattern` or `interface`. `metadata.rationale` required, at least 10 characters. |
| `domain` | A domain concept and its invariants. | none |
| `policy` | A cross-cutting rule (security, accessibility, performance). | `severity` required: `hard` or `soft`. |
| `foundation` | Repository scaffolding that must exist before features. | Dependency limits, see [Layers and foundations](layers.md#foundations). |

### Extension types

`design_token`, `ui_contract`, `api_contract`, `data_model`, `equivalence_contract`, `pipeline`, and `artifact`. They have the contract-shaped shape and no extra fields, except:

| Type | Extra rule |
|---|---|
| `artifact` | `artifact` object required: `sha256` (64 hex characters), optional `source` and `format`. Used as a pinnable source, see [Pinned artifacts](examples/pins.md). |

Typical use seen in the example graphs: `api_contract` with an `http` check, `design_token` with an `obs
... [2488 more characters]
````
</details>

**6. Bash** 
````
cd /opt/ursus/docs; cat edge-types.md minimalism.md
````
<details><summary>result, 11979 chars</summary>

````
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
| `depends_on` | "A needs B first" | dependent to prerequisite | Must be acyclic (`depends_on_cycle`). Two type rules (`layer_depends_feature`, `foundation_depends_invalid`). Walked by the layer rule. |
| `constrains` | "A imposes its rules on B" | constrainer to target | Propagates down `contains` from the target. Never flows over `depends_on`. |
| `implements` | "A realises B" | implementer to specification | Source and target types restricted (`implements_invalid`, see below). |
| `derived_from` | "A was generated from B" | derived to source | With `pins`: a missing pin is `pin_missing`, a stale pin is `pin_mismatch`. |
| `verified_by` | "A is verified by B" | specification to verifier | Source and target types restricted (`verified_by_invalid`, see below). |
| `supersedes` | "A replaces B" | newer to older | Prunes superseded constraints and decisions from layer propagation (including transitively). |

!!! note "What is not checked"
    There is no check that `constrains` or `derived_from` link particular node types (any type may derive from any other; only the pins are compared), and no cycle check for the edge types other than `depends_on` and `contains`. A node may have several `contains` parents.

## Checks on
... [9479 more characters]
````
</details>

**7. Bash** 
````
cd /opt/ursus/docs; cat constraints.md workflow.md; grep -n "context\|^##" cli.md | head -60
````
<details><summary>result, 14225 chars</summary>

````
# Constraints and propagation

A node's **effective constraints** are everything a conforming implementation of that node must satisfy. They come from three sources, in this order of listing:

1. the node's own `constraints[]` strings;
2. constraining nodes reached by the **direct rule** (through `contains` ancestors);
3. constraining nodes reached by the **layer rule** (through layers the node depends on).

The rules below are those pinned by the golden data (23 query graphs) recorded from upstream specgraph.

## Own constraints

`constraints` is an array of strings on a behavior or contract-shaped node. It applies to that node **only**. It is never inherited by contained nodes. Result: `origin` direct, not inherited, distance 0.

## Direct rule: down through `contains`

> A constrainer X is effective on node N if and only if X `constrains` M for some M in {N} together with all `contains`-ancestors of N.

- Propagation is **downward only**: a constraint on a behavior never affects its feature.
- It is transitive over any number of `contains` levels.
- It is a **union** over several parents: a node contained by two features inherits constraints from both.
- `constrains` itself **never flows over `depends_on`**: a dependency does not pick up its dependents' constraints, nor the reverse.
- The constraint is borne by the constraining node (its `statement` and its `constraints[]`; `ursus context` prints the whole node), with the path `constrainer -> attach point -> ... -> N` along which it travelled. If several routes exist the shortest is reported.
- The constraint is marked **inherited** when the attach point is not N itself.

```text
POL-PRIV-01 --constrains--> NOTES --contains--> NOTES-02
```

## Layer rule: through dependencies on layers

Layers carry shared guidance. From a node N the tooling does a breadth-first search (hop distance) over:

- the node's `depends_on` targets, and
- the node's `contains` **parents that are grouping nodes** (`feature` or `layer`).

Every reached node of type `layer` (other than N) is a **layer dependency** at distance d, the hop count of the nearest route.

For each such layer L, take L and everything in the `contains` closure of L. Every constrainer that applies to any of those nodes under the direct rule becomes effective on N, with:

- `via_layers` including L (all layers it came through, nearest first),
- `precedence_distance` = the smallest d among them,
- origin `layer`; or `direct+layer` if it is also effective by t
... [11725 more characters]
````
</details>

**8. Bash** 
````
cd apps/react-vite; git ls-files src e2e '*.config.*' package.json mock-server.ts | grep -iv 'components/ui/' ; grep -rniE "pin(ned|s)?\b|Pin" src e2e --include=*.ts* -l
````
<details><summary>result, 5360 chars</summary>

````
e2e/.eslintrc.cjs
e2e/tests/auth.setup.ts
e2e/tests/profile.spec.ts
e2e/tests/smoke.spec.ts
mock-server.ts
package.json
playwright.config.ts
postcss.config.cjs
src/app/index.tsx
src/app/provider.tsx
src/app/router.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
src/app/routes/app/discussions/__tests__/discussions-links.test.tsx
src/app/routes/app/discussions/__tests__/discussions-page.tsx
src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
src/app/routes/app/discussions/__tests__/discussions-search.test.tsx
src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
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
src/config/env.ts
src/config/paths.ts
src/features/auth/components/__tests__/login-form.test.tsx
src/features/auth/components/__tests__/register-form.test.tsx
src/features/auth/components/login-form.tsx
src/features/auth/components/register-form.tsx
src/features/comments/api/create-comment.ts
src/features/comments/api/delete-comment.ts
src/features/comments/api/get-comments.ts
src/features/comments/components/comments-list.tsx
src/features/comments/components/comments.tsx
src/features/comments/components/create-comment.tsx
src/features/comments/components/delete-comment.tsx
src/features/discussions/api/create-discussion.ts
src/features/discussions/api/delete-discussion.ts
src/features/discussions/api/get-discussion.ts
src/features/discussions/api/get-discussions.ts
src/features/discussions/api/pin-discussion.ts
src/features/discussions/api/unpin-discussion.ts
src/features/discussions/api/update-discussion.ts
src/features/discussions/components/create-discussion.tsx
src/features/discussions/components/delete-discussion.tsx
src/features/
... [2860 more characters]
````
</details>

**9. Bash** 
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

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cd src; cat features/discussions/api/{pin,unpin,get,delete}*.ts features/discussions/api/get-discussion.ts features/discussions/components/{pin-discussion,discussions-list,discussion-view}.tsx lib/auth.tsx lib/api-client.ts lib/react-query.ts features/users/components/users-list.tsx; cd ..; cat mock-server.ts e2e/tests/smoke.spec.ts src/testing/setup-tests.ts src/testing/test-utils.tsx src/testing/data-generators.ts
````
<details><summary>result, 28186 chars</summary>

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
... [25686 more characters]
````
</details>

**11. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat testing/mocks/handlers/__tests__/discussions-pin.test.ts testing/mocks/handlers/__tests__/discussions-write.test.ts app/routes/app/discussions/__tests__/{discussions-pin,discussions-page}.tsx; head -80 testing/mocks/handlers/__tests__/discussions-list.test.ts; grep -rn pin app/routes/app/discussions/__tests__/{discussions,discussion,discussions-search,discussions-empty,discussions-fresh}.test.tsx app/provider.tsx; cat testing/mocks/index.ts testing/mocks/handlers/teams.ts testing/mocks/handlers/index.ts
````
<details><summary>result, 13026 chars</summary>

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

const setup = async ({ role = 'ADMIN' } = {}) => {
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

const request = async (method: string, path: string) => {
  const res = await fetch(`${env.API_URL}${path}`, { method });
  return { status: res.status, body: await res.json() };
};

const pin = (id: string) => request('PUT', `/discussions/${id}/pin`);
const unpin = (id: string) => request('DELETE', `/discussions/${id}/pin`);

const isPinned = (id: string) =>
  db.discussion.findFirst({ where: { id: { equals: id } } })?.pinned;

const limitRefusal = {
  status: 400,
  body: { message: 'You can pin at most 3 discussions' },
};

test('an admin pins and unpins, and GET reflects it', async () => {
  const { add } = await setup();
  const { id } = await add();

  expect(await pin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: true },
  });
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { pinned: true } },
  });

  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { id, pinned: false },
  });
  expect(await request('GET', `/discussions/${id}`)).toMatchObject({
    body: { data: { pinned: false } },
  });
  expect(await unpin(id)).toMatchObject({
    status: 200,
    body: { pinned: false },
  });
});

test('refuses a fourth pin but allows re-pinning', async () => {
  const { add } = await setup();
  const first = await add({ pinned: true });
  await add({ pinned: true });
  await add({ pinned: true });
  const fourth = await add();

  expect(await pin(fourth.id)).toEqual(limitRefusal);
  expect(isPinned(fourth.id)).toBe(false);
  expect(await pin(first.id)).toMatchObject({
    status: 200,
    body: { pinned: true },
  });
});

test('unpinning or deleting a pinned discussion frees its place', async () => {
  const { add } = await setup();
  const first = await add({ pinned: true });
  const second = await add({ pinned: true });
  await add({ pinned: true });
  const fourth = await add();
  const fifth = await add();

  await unpin(first.id)
... [10526 more characters]
````
</details>

**12. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/components/layouts/dashboard-layout.tsx src/features/auth/components/login-form.tsx src/app/routes/auth/login.tsx src/app/routes/app/discussions/discussions.tsx src/app/routes/app/discussions/discussion.tsx src/app/provider.tsx src/app/router.tsx; cat node_modules/react-query-auth/dist/index.js; cat src/app/routes/app/discussions/__tests__/discussions.test.tsx src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
````
<details><summary>result, 27566 chars</summary>

````
import { Home, PanelLeft, Folder, Users, User2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { NavLink, useNavigate, useNavigation } from 'react-router';

import logo from '@/assets/logo.svg';
import { Button } from '@/components/ui/button';
import { Drawer, DrawerContent, DrawerTrigger } from '@/components/ui/drawer';
import { paths } from '@/config/paths';
import { useLogout } from '@/lib/auth';
import { ROLES, useAuthorization } from '@/lib/authorization';
import { cn } from '@/utils/cn';

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '../ui/dropdown';
import { Link } from '../ui/link';

type SideNavigationItem = {
  name: string;
  to: string;
  icon: (props: React.SVGProps<SVGSVGElement>) => JSX.Element;
};

const Logo = () => {
  return (
    <Link className="flex items-center text-white" to={paths.home.getHref()}>
      <img className="h-8 w-auto" src={logo} alt="Workflow" />
      <span className="text-sm font-semibold text-white">
        Bulletproof React
      </span>
    </Link>
  );
};

const Progress = () => {
  const { state, location } = useNavigation();

  const [progress, setProgress] = useState(0);

  useEffect(() => {
    setProgress(0);
  }, [location?.pathname]);

  useEffect(() => {
    if (state === 'loading') {
      const timer = setInterval(() => {
        setProgress((oldProgress) => {
          if (oldProgress === 100) {
            clearInterval(timer);
            return 100;
          }
          const newProgress = oldProgress + 10;
          return newProgress > 100 ? 100 : newProgress;
        });
      }, 300);

      return () => {
        clearInterval(timer);
      };
    }
  }, [state]);

  if (state !== 'loading') {
    return null;
  }

  return (
    <div
      className="fixed left-0 top-0 h-1 bg-blue-500 transition-all duration-200 ease-in-out"
      style={{ width: `${progress}%` }}
    ></div>
  );
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate();
  const logout = useLogout({
    onSuccess: () => navigate(paths.auth.login.getHref(location.pathname)),
  });
  const { checkAccess } = useAuthorization();
  const navigation = [
    { name: 'Dashboard', to: paths.app.dashboard.getHref(), icon: Home },
    { name: 'Discussions', to: paths.app.discussions.getHref(), icon: Folder },
    checkAccess({ allowedRoles: [ROLES.ADMIN] }) && {
      name: 
... [25066 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -n '"@mswjs/data"\|"version"' node_modules/@mswjs/data/package.json; ls node_modules/@mswjs/data/lib/model; sed -n 1,80p node_modules/@mswjs/data/lib/model/createModel.js; cat node_modules/@mswjs/data/lib/model/defineRelationalProperties.js | head -0; cat node_modules/@mswjs/data/lib/model/parseModelDefinition.js; ls ../../.husky .husky; git -C /work/bulletproof-react config core.hooksPath
````
<details><summary>result (error), 9614 chars</summary>

````
Exit code 1
2:  "name": "@mswjs/data",
4:  "version": "0.16.1",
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
"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
exports.__esModule = true;
exports.createModel = void 0;
var debug_1 = require("debug");
var outvariant_1 = require("outvariant");
var get_1 = __importDefault(require("lodash/get"));
var set_1 = __importDefault(require("lodash/set"));
var isFunction_1 = __importDefault(require("lodash/isFunction"));
var glossary_1 = require("../glossary");
var defineRelationalProperties_1 = require("./defineRelationalProperties");
var primaryKey_1 = require("../primaryKey");
var Relation_1 = require("../relations/Relation");
var nullable_1 = require("../nullable");
var isModelValueType_1 = require("../utils/isModelValueType");
var getDefinition_1 = require("./getDefinition");
var log = debug_1.debug('createModel');
function createModel(modelName, definition, dictionary, parsedModel, initialValues, db) {
    var _a;
    var primaryKey = parsedModel.primaryKey, properties = parsedModel.properties, relations = parsedModel.relations;
    log("creating a \"" + modelName + "\" entity (primary key: \"" + primaryKey + "\")", definition, parsedModel, relations, initialValues);
    var internalProperties = (_a = {},
        _a[glossary_1.ENTITY_TYPE] = modelName,
        _a[glossary_1.PRIMARY_KEY] = primaryKey,
        _a);
    var publicProperties = properties.reduce(function (properties, propertyName) {
        var initialValue = get_1["default"](initialValues, propertyName);
        var propertyDefinition = getDefinition_1.getDefinition(definition, propertyName);
        // Ignore relational properties at this stage.
        if (propertyDefinition instanceof Relation_1.Relation) {
            return properties;
        }
        if (propertyDefinition instanceof primaryKey_1.PrimaryKey) {
            set_1["default"](properties, propertyName, initialValue || propertyDefinition.getPrimaryKeyValue());
            return properties;
        }
        if (propertyDefinition instanceof nullable_1.NullableProperty) {
            var value = initialValue === n
... [7114 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; mkdir -p src/zz-probe && cat > src/zz-probe/p.test.ts <<'EOF'
import { db, persistDb } from '@/testing/mocks/db';
test('probe', async () => {
  vi.stubEnv('NODE_ENV', 'development');
  db.discussion.create({ id: 'x', pinned: true, bogus: 1 } as any);
  await persistDb('discussion');
  console.log(window.localStorage.getItem('msw-db'), Object.keys(db.discussion.getAll()[0]));
});
EOF
yarn vitest run src/zz-probe 2>&1 | tail -20; rm -rf src/zz-probe; git -C /work/bulletproof-react status --short
````
<details><summary>result, 620 chars</summary>

````
yarn run v1.22.22
$ /work/bulletproof-react/apps/react-vite/node_modules/.bin/vitest run src/zz-probe

 RUN  v2.1.4 /work/bulletproof-react/apps/react-vite

stdout | src/zz-probe/p.test.ts > probe
{"discussion":[{"id":"x","title":"","body":"","authorId":"","teamId":"","pinned":true,"createdAt":1797959888319}]} [ 'id', 'title', 'body', 'authorId', 'teamId', 'pinned', 'createdAt' ]

 ✓ src/zz-probe/p.test.ts  (1 test) 4ms

 Test Files  1 passed (1)
      Tests  1 passed (1)
   Start at  17:18:07
   Duration  773ms (transform 83ms, setup 327ms, collect 3ms, tests 4ms, environment 177ms, prepare 37ms)

Done in 1.07s.
````
</details>

Stubbing the environment does let a test check persistence, and unknown fields are dropped on load. Now the graph edits.


**15. MarkChapter** 
````
{
 "title": "Graph edits"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**16. Bash** 
````
cd /work/bulletproof-react && cat > /tmp/edit.py <<'EOF'
import json, pathlib
G = pathlib.Path('specgraph/nodes')
def edit(p, f):
    path = G / p
    d = json.loads(path.read_text())
    f(d)
    path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def upd(p, **kw):
    edit(p, lambda d: d.update(kw))

T = 'cd apps/react-vite && yarn vitest run '
H = 'src/testing/mocks/handlers/__tests__/'
def check(path, *asserts):
    return [{"command": T + path, "asserts": list(asserts)}]

edit('features/DISC.json', lambda d: d.update(description="Search, sort, linkable list state and personal pinning on the Discussions page of apps/react-vite, including the mocked API that stands in for the backend."))

upd('domains/DOM-DISC-PIN.json',
    title="Pins are personal",
    statement="A pin is a relation between one user and one discussion of that user's team: this user has pinned this discussion. Every signed-in user, ADMIN or USER, can pin and unpin any discussion of their team for themselves. There is at most one pin per user and discussion, and no limit on how many discussions a user has pinned. A pin is seen only by its owner: `pinned` in an API answer means `the user asking has pinned this discussion`, and setting or removing a pin changes nothing for anyone else (their order, their `Pinned` markers, their stored pins). No answer reveals who else pinned a discussion. A new discussion has no pins, its author included. Deleting a discussion deletes all pins on it. Nothing else removes another user's pins. Pins carried over from the old shared state are described in DISC-PIN-MIGRATE. Decided for the owner: pins of a deleted user may stay stored, since nobody can see them.",
    verification=[T + H + 'discussions-pin.test.ts'])
edit('domains/DOM-DISC-PIN.json', lambda d: d['links'].update(constrains=["API-DISC-PIN","DISC-API-PIN","DISC-API-WRITE","DISC-PIN-UI","API-DISC-LIST","DISC-API-LIST"]))

def dom_list(d):
    s = d['statement']
    for a, b in [("Order: matching pinned discussions first, then matching unpinned ones,", "Order: first the matching discussions that the user asking has pinned (DOM-DISC-PIN), then all other matching ones,"),
                 ("Decided for the owner: inside the pinned group", "The order therefore differs between users of one team; which discussions match, `total` and the page count do not. Decided for the owner: inside the pinned group")]:
        assert a in s; s = s.replace(a, b)
    d['statement'] = s
edit('domains/DOM-DISC-LIST.json', dom_list)

def api_list(d):
    s = d['statement']
    i = s.index('Each Discussion carries')
    d['statement'] = s[:i] + "Each Discussion carries `pinned: boolean` next to today's fields: true exactly when the user asking has a pin on it. The same holds for GET /discussions/:id. The `Discussion` type in src/types/api.ts keeps `pinned`; where it is stored is DEC-DISC-PIN-STORE. Nothing else about the answer changes: no list of pins or of pinning users is added."
edit('api_con
... [13761 more characters]
````
<details><summary>result, 1188 chars</summary>

````
created nodes/decisions/DEC-DISC-PIN-STORE.json
created nodes/behaviors/DISC-PIN-DELETE.json
created nodes/behaviors/DISC-PIN-MIGRATE.json
created nodes/behaviors/DISC-PIN-NOTE.json
created nodes/behaviors/DISC-PIN-SESSION.json
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0
0 finding(s)
components: 1 (largest 22 node(s))
 specgraph/graph.json                             | 25 ++++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-DISC-LIST.json |  2 +-
 specgraph/nodes/api_contracts/API-DISC-PIN.json  |  4 ++--
 specgraph/nodes/behaviors/DISC-API-LIST.json     |  7 ++++---
 specgraph/nodes/behaviors/DISC-API-PIN.json      | 20 +++++++++----------
 specgraph/nodes/behaviors/DISC-API-WRITE.json    | 12 ++++++------
 specgraph/nodes/behaviors/DISC-PIN-UI.json       | 23 +++++++++++-----------
 specgraph/nodes/domains/DOM-DISC-LIST.json       |  2 +-
 specgraph/nodes/domains/DOM-DISC-PIN.json        |  8 +++++---
 specgraph/nodes/features/DISC.json               |  9 +++++++--
 specgraph/nodes/policies/POL-DISC-CODE.json      |  2 +-
 11 files changed, 74 insertions(+), 40 deletions(-)
````
</details>

Check passes. Next I'll read the brief exactly as the developer will get it.


**17. Bash** 
````
cd /work/bulletproof-react; for n in DOM-DISC-PIN DOM-DISC-LIST API-DISC-LIST POL-DISC-CODE; do echo "## $n"; ursus affected $n; done; ursus context DISC-API-PIN DISC-API-LIST DISC-API-WRITE DISC-PIN-DELETE DISC-PIN-MIGRATE DISC-PIN-UI DISC-PIN-NOTE DISC-PIN-SESSION
````
<details><summary>result, 26344 chars</summary>

````
## DOM-DISC-PIN
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	API-DISC-PIN	0	Pin and unpin endpoints act for the user asking
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API sets and removes the caller's own pin
constrained	DISC-API-WRITE	0	Create and edit requests cannot set pins
constrained	DISC-PIN-UI	0	Everyone pins and unpins for themselves from the list
implementers	API-DISC-PIN	1	Pin and unpin endpoints act for the user asking
implementers	DISC-API-PIN	1	Pin API sets and removes the caller's own pin
implementers	DISC-API-WRITE	1	Create and edit requests cannot set pins
implementers	DISC-PIN-DELETE	1	Deleting a discussion deletes its pins
implementers	DISC-PIN-MIGRATE	1	Old shared pins become pins of the team's admins
implementers	DISC-PIN-NOTE	1	The discussions page says that pins are personal
implementers	DISC-PIN-SESSION	1	Another user signing in never sees the previous user's pins
## DOM-DISC-LIST
constrained	API-DISC-LIST	0	GET /discussions with search, sort and page
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	API-DISC-LIST	1	GET /discussions with search, sort and page
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
## API-DISC-LIST
constrained	DISC-API-LIST	0	List API searches, sorts and pages the team's discussions
constrained	DISC-API-PIN	0	Pin API sets and removes the caller's own pin
constrained	DISC-API-WRITE	0	Create and edit requests cannot set pins
constrained	DISC-SEARCH	0	Search box filters the list after typing pauses
constrained	DISC-EMPTY	0	A search with no matches offers to clear it
constrained	DISC-SORT	0	Sort select orders the list
constrained	DISC-LINKS	0	A shared address opens the same view and paging keeps it
constrained	DISC-PIN-UI	0	Everyone pins and unpins for themselves from the list
constrained	DISC-FRESH	0	The list is current after create, edit and delete
implementers	DISC-API-LIST	1	List API searches, sorts and pages the team's discussions
## POL-DISC-CODE
constrained	DISC	
... [23844 more characters]
````
</details>

**18. Bash** 
````
python3 -I - <<'EOF'
import json, pathlib
p=pathlib.Path('specgraph/nodes/decisions/DEC-DISC-PIN-STORE.json'); d=json.loads(p.read_text())
d['verification']=[{"command":"cd apps/react-vite && yarn vitest run src/testing/mocks/handlers/__tests__/discussions-pin.test.ts","asserts":["a PUT adds one discussionPin record with the caller's userId and the discussionId, and the stored discussion entity has no `pinned` property"]}]
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
EOF
ursus fmt; ursus check --strict && ursus fmt --check && ursus lint | tail -3
git add specgraph && git commit -q -F - <<'EOF'
spec: make discussion pins personal

Every signed-in user pins for themselves, without a limit; pins are stored
per user, old shared pins move to the team's admins, and pins go when the
discussion is deleted. Spec only: the code and the named tests follow.

Open decisions:
- Not yet implemented: DEC-DISC-PIN-STORE, DISC-API-PIN, DISC-API-LIST,
  DISC-API-WRITE, DISC-PIN-DELETE, DISC-PIN-MIGRATE, DISC-PIN-UI,
  DISC-PIN-NOTE, DISC-PIN-SESSION.
- "Only their own" is said with one sentence on the discussions page.
- Cached discussions are discarded when the signed-in user changes.
- Old pins go to those who are admins at the time of the upgrade.
- Pins of deleted users may stay stored.
EOF
mkdir -p /work/handoff
cat > /work/handoff/units.json <<'EOF'
{"units": [{"id": "U1", "title": "Personal pins: storage, API, migration and UI", "nodes": ["DISC-API-PIN", "DISC-API-LIST", "DISC-API-WRITE", "DISC-PIN-DELETE", "DISC-PIN-MIGRATE", "DISC-PIN-UI", "DISC-PIN-NOTE", "DISC-PIN-SESSION"]}]}
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Rewriting the text of existing nodes (statements, asserts, constraints) has no CLI command; the documented way is editing the JSON. With about a dozen nodes to reword I wrote a throwaway Python script, then ran `ursus fmt` and `check`. A command to set a field or replace an assert would have been easier.
EOF
python3 -I -m json.tool /work/handoff/units.json >/dev/null && git status --short && git log --oneline | head -2
````
<details><summary>result, 161 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 22 node(s))
7d41bab spec: make discussion pins personal
a7dc974 Initial commit
````
</details>

I've updated the spec graph so it describes personal pins, and committed it as one spec-only commit. `ursus check --strict` passes with no warnings. No product code or tests exist yet, so the named tests haven't been run.

**Added**
- `DEC-DISC-PIN-STORE`: pins are stored per user in their own `discussionPin` collection, and `pinned` is removed from the stored discussion.
- `DISC-PIN-MIGRATE`: old shared pins become pins of that team's admins.
- `DISC-PIN-DELETE`: deleting a discussion deletes its pins.
- `DISC-PIN-NOTE`: the discussions page says pins are personal.
- `DISC-PIN-SESSION`: the next person to sign in never sees the previous person's pins.

**Changed**
- The pin rules and endpoints now act for the person asking. The list puts your own pins first, and the Pin/Unpin buttons are for everyone.
- The create/edit, list and code-conventions nodes are updated to match, including which old tests get rewritten.

**Removed:** the admin-only rule, the limit of 3 and the two errors that enforced them (403 and 400). No whole node was deleted.

**Two problems the request didn't mention, both now specified**
- **Cached lists:** after signing out, the next person in the same tab could see the previous person's pins for up to 60 seconds.
- **Lost pins on upgrade:** the old `pinned` flags would be erased on the first save unless they're converted and written back at startup.

**Decisions I took for you (please overrule any you disagree with)**
- "Clear that a pin is only their own" is met by one line on the page: *"Your pins are personal: only you see them."* The "Pin", "Unpin" and "Pinned" wording stays as it is.
- Old pins go to whoever is an admin at the time of the upgrade; people who become admins later don't get them.
- Pins of deleted users can stay stored, since nobody can see them.

There is one unit, `U1`, in `/work/handoff/units.json`. Splitting storage from screens would have left the existing screen tests failing between the two developers.

**What the graph couldn't express well:** it has no way to say "delete the tests for the dropped rules", so I wrote that into the code-conventions node. The one tool friction, having to edit node text by hand, is in `/work/handoff/worklog.md`.
