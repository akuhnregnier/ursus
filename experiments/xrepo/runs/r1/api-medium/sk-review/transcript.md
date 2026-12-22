# api-medium / sk-review


**1. Bash** 
````
cat .claude/skills/ursus-review/SKILL.md && ls specgraph /opt/ursus/docs && git status --short && git log --oneline | head -5 && ls /work/handoff
````
<details><summary>result, 2366 chars</summary>

````
---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; no bare grep, file-exists check or test filter that selects no test (list what it selects)), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), decisions with rationale, `ambiguous_propagation` resolved with `supersedes`.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation.
6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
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
2b30ea1 Add spec graph for sharing items with other users
f02e257 Initial commit
````
</details>

**2. Bash** 
````
cat /opt/ursus/docs/{minimalism,validation,concepts,node-types,edge-types,constraints,layers}.md
````
<details><summary>result, 2008 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/2471548b-d7a7-4df1-8f3f-323e00b77221/tool-results/bi7qozvuu.txt

Preview (start and end):
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
[… 31.5KB omitted …]
### Ambiguous decisions

Each `decision` has a `category` (`architecture`, `stack`, `pattern`, `interface`). A node may inherit at most one active decision per category through layers. Two decisions in the same category inside the layers a node reaches make `ambiguous_propagation`; the finding is reported for every node that inherits both (including the layer's own contained nodes), not just once. Fix it with `supersedes`; see the [worked example](examples/layers.md).

## Foundations

A `foundation` is repository scaffolding that must exist before features can be built: directory layout, toolchain, migration tooling, test project. It is contract-shaped (`statement`, `verification[]`).

- A foundation may `depends_on` only a `decision`, `policy` or `foundation`; any other target type is `foundation_depends_invalid`. Upstream (`node-types/foundation.md`): "`depends_on` targets must be `decision`, `policy`, or `foundation` only." The upstream checker only rejects `layer`, `feature` and `behavior`; ursus enforces the documented allowlist, so a foundation depending on a `domain` or an extension type is an error here.
- Foundations typically carry shell-command verifications (`test -d src`, `npm run migrate -- --dry-run`). The documentation asks that they be self-contained; this is a convention, not a check.
- A layer or feature may depend on a foundation to say "needs this scaffolding first" (`DATA` depends on `FND-REPO-01` in the example above).
</persisted-output>
````
</details>

**3. Bash** 
````
ursus check --strict; echo "rc=$?"; ursus lint; echo "rc=$?"; ursus stats; cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done; git show --stat HEAD
````
<details><summary>result, 6556 chars</summary>

````
ok: 0 error(s), 0 warning(s)
rc=0
0 finding(s)
components: 1 (largest 28 node(s))
rc=0
nodes 28  edges 47  dangling 0
node types:
  behavior	18
  data_model	1
  decision	2
  domain	1
  feature	5
  policy	1
edge types:
  constrains	5
  contains	23
  depends_on	19
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "SHARE",
      "path": "nodes/features/SHARE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-DATA",
      "path": "nodes/features/SHARE-DATA.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-ITEMS",
      "path": "nodes/features/SHARE-ITEMS.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MANAGE",
      "path": "nodes/features/SHARE-MANAGE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MAIL",
      "path": "nodes/features/SHARE-MAIL.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-BACKEND",
      "path": "nodes/policies/POL-BACKEND.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-ACCESS",
      "path": "nodes/domain/DOM-ACCESS.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-ACCESS",
      "path": "nodes/decisions/DEC-ACCESS.json",
      "expectedType": "decision"
    },
    {
      "id": "DM-SHARE",
      "path": "nodes/data-models/DM-SHARE.json",
      "expectedType": "data_model"
    },
    {
      "id": "DATA-01",
      "path": "nodes/behaviors/DATA-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "DATA-02",
      "path": "nodes/behaviors/DATA-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-01",
      "path": "nodes/behaviors/ITEM-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-02",
      "path": "nodes/behaviors/ITEM-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-03",
      "path": "nodes/behaviors/ITEM-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-04",
      "path": "nodes/behaviors/ITEM-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-05",
      "path": "nodes/behaviors/ITEM-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-06",
      "path": "nodes/behaviors/ITEM-06.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-07",
      "path": "nodes/behaviors/ITEM-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-01",
      "path": "nodes/behaviors/MANAGE-01.json",
      "e
... [4056 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs && cat minimalism.md validation.md
````
<details><summary>result, 11363 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check),
... [8863 more characters]
````
</details>

**5. Bash** 
````
cd /opt/ursus/docs && cat concepts.md node-types.md
````
<details><summary>result, 8751 chars</summary>

````
# Concepts

## The pieces

| Term | Meaning |
|---|---|
| **Spec graph** | A directory with a `graph.json` index and one JSON file per node. |
| **Node** | One atomic specification unit with an `id`, a `type` and a `title`. |
| **Edge** | A typed, directed link from one node to another, stored in the source node under `links`. |
| **Grouping node** | A `feature` or `layer`. Carries a `description`, no normative content. |
| **Contract-shaped node** | A node with a `statement` and a list of `verification` checks (decision, domain, policy, foundation and the extension types). |
| **Behavior** | A node with an `expectation` (one trigger, one behavior, one outcome) and one `verification` string. |
| **Constraint** | A requirement that applies to a node: either an own `constraints[]` string, or the content of a node that `constrains` it, possibly through ancestors or layers. |
| **Pin** | A `{id, sha256}` record in a node's `pins`, fixing the version of a source it was `derived_from`. |

## File layout

```text
specgraph/
  graph.json              # index, required
  graph.index.json        # optional, derived flat edge list
  manifest.lock.json      # optional lockfile of one manifestation
  nodes/
    features/AUTH.json
    behaviors/AUTH-01.json
    decisions/DEC-AUTH-01.json
    ...
```

- `graph.json` is canonical for where each node lives. Each entry is `{id, path}` with optional `sha256` and `expectedType`. Paths are relative POSIX paths ending in `.json` with no leading slash and no `..`.
- The directory names under `nodes/` are convention. The checker follows the paths in `graph.json`, so subdirectories (for example one per feature) are fine.
- One file per node; the node's own `id` must equal the id in `graph.json` (`id_mismatch` otherwise).
- Optional top-level `graph.json` fields: `root` (must name an existing node, else `root_missing`), `nodeSearchPaths`, `defaults`. The checker does not otherwise use them.

## Identifiers

An id matches `^[A-Z][A-Z0-9-]{0,79}$`: upper case, digits and hyphens, starting with a letter, at most 80 characters. `feature` and `layer` ids are limited to 20 characters (`^[A-Z][A-Z0-9-]{0,19}$`).

Common conventions (not enforced): `AUTH` for a feature, `AUTH-01` for a behavior in it, `DEC-AUTH-01` decision, `DOM-USER-01` domain, `POL-PERF-01` policy, `FND-...` foundation.

## Structure: three relations

- **Containment** (`contains`) builds the hierarchy: features contain behaviors, layers contain decisions. A node may ha
... [6251 more characters]
````
</details>

**6. Bash** 
````
cd /opt/ursus/docs && cat edge-types.md constraints.md
````
<details><summary>result, 11249 chars</summary>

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
... [8749 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes && for f in features/* policies/* domain/* decisions/* data-models/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 8591 chars</summary>

````
=== features/SHARE-DATA.json
{
  "id": "SHARE-DATA",
  "type": "feature",
  "title": "Share storage",
  "description": "The share table, its migration and its lifetime.",
  "links": {
    "contains": [
      "DM-SHARE",
      "DATA-01",
      "DATA-02"
    ]
  }
}
=== features/SHARE-ITEMS.json
{
  "id": "SHARE-ITEMS",
  "type": "feature",
  "title": "Item endpoints for shared users",
  "description": "What the existing /items endpoints do once items can be shared.",
  "links": {
    "contains": [
      "ITEM-01",
      "ITEM-02",
      "ITEM-03",
      "ITEM-04",
      "ITEM-05",
      "ITEM-06",
      "ITEM-07"
    ]
  }
}
=== features/SHARE-MAIL.json
{
  "id": "SHARE-MAIL",
  "type": "feature",
  "title": "Share notification email",
  "description": "The email a person gets when an item is first shared with them.",
  "links": {
    "contains": [
      "MAIL-01",
      "MAIL-02"
    ]
  }
}
=== features/SHARE-MANAGE.json
{
  "id": "SHARE-MANAGE",
  "type": "feature",
  "title": "Share management endpoints",
  "description": "Endpoints under /items/{id}/shares.",
  "links": {
    "contains": [
      "MANAGE-01",
      "MANAGE-02",
      "MANAGE-03",
      "MANAGE-04",
      "MANAGE-05",
      "MANAGE-06",
      "MANAGE-07"
    ]
  }
}
=== features/SHARE.json
{
  "id": "SHARE",
  "type": "feature",
  "title": "Share items with other users",
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.",
  "links": {
    "contains": [
      "SHARE-DATA",
      "SHARE-ITEMS",
      "SHARE-MANAGE",
      "SHARE-MAIL"
    ]
  }
}
=== policies/POL-BACKEND.json
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(c
... [6091 more characters]
````
</details>

**8. Bash** 
````
for f in behaviors/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 16785 chars</summary>

````
=== behaviors/DATA-01.json
{
  "id": "DATA-01",
  "type": "behavior",
  "title": "Migration adds the share table and is reversible",
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
    "The migration only creates and drops itemshare; existing tables and rows are not altered."
  ],
  "verification": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check",
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
=== behaviors/DATA-02.json
{
  "id": "DATA-02",
  "type": "behavior",
  "title": "Shares disappear with the item or either account",
  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.",
  "constraints": [
    "Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.",
    "Deactivating an account (is_active=false) removes nothing."
  ],
  "verification": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account  # each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows; recipient test also finds the item still there",
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
=== behaviors/ITEM-01.json
{
  "id": "ITEM-01",
  "type": "behavior",
  "title": "Shared users can read the item",
  "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit  # shares inserted
... [14285 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/api/routes/items.py app/crud.py app/api/deps.py app/utils.py; cat app/api/routes/users.py; cat tests/conftest.py tests/utils/{item,user}.py; ls tests tests/api/routes app/alembic/versions; cat ../.env | grep -v -i -E 'password|secret'
````
<details><summary>result, 26056 chars</summary>

````
import uuid
from datetime import UTC, datetime

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on creation
class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserRegister(SQLModel):
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on update, all are optional
class UserUpdate(SQLModel):
    email: EmailStr | None = Field(default=None, max_length=255)
    is_active: bool | None = None
    is_superuser: bool | None = None
    full_name: str | None = Field(default=None, max_length=255)
    password: str | None = Field(default=None, min_length=8, max_length=128)


class UserUpdateMe(SQLModel):
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase):
    pass


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Database model, database table i
... [23556 more characters]
````
</details>

**10. Bash** 
````
git status --short; alembic heads; alembic current; alembic check; cat pyproject.toml; which ty bun; ls ../packages/react-email ../packages/react-email/emails ../frontend/src/client 2>&1 | head -40; cat ../package.json; cat tests/api/routes/test_items.py | head -60
````
<details><summary>result, 6680 chars</summary>

````
fe56fa70289e (head)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
fe56fa70289e (head)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.schemas
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
dependencies = [
    "fastapi[standard]>=0.141.1,<1.0.0",
    "python-multipart<1.0.0,>=0.0.27",
    "email-validator<3.0.0.0,>=2.1.0.post1",
    "pydantic>=2.13.5",
    "emails
... [4180 more characters]
````
</details>

**11. Bash** 
````
export PYTHONWARNINGS=ignore; (pytest -q 2>&1 | tail -5); mypy app | tail -1; ty check app | tail -1; ruff check app; ruff format app --check; for n in ITEM-04 ITEM-06 ITEM-07 MAIL-02; do echo "== $n"; ursus constraints $n; done; ursus --help; grep -n "def test_read_items" -A20 tests/api/routes/test_items.py; grep -rn "generate-client" ../.pre-commit-config.yaml
cd /work/full-stack-fastapi-template
cp backend/app/models.py /tmp/models.orig
cat >> backend/app/models.py <<'EOF'


class ItemShare(SQLModel, table=True):
    item_id: uuid.UUID = Field(foreign_key="item.id", ondelete="CASCADE", primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", ondelete="CASCADE", primary_key=True)
    permission: str | None = None
    created_at: datetime | None = None
EOF
echo "== DM-SHARE python check on a wrong model"
(cd backend && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2; print('PASS; indexes', t.indexes, 'permission', t.c.permission.type, 'nullable', t.c.permission.nullable, t.c.created_at.nullable, t.c.created_at.type)"; echo "== alembic check, model but no migration"; alembic check 2>&1 | tail -3)
cp /tmp/models.orig backend/app/models.py; git status --short
````
<details><summary>result, 4410 chars</summary>

````
..........................................................               [100%]
58 passed in 23.70s
Success: no issues found in 19 source files
All checks passed!
All checks passed!
19 files already formatted
== ITEM-04
error: unrecognized subcommand 'constraints'

  tip: a similar subcommand exists: 'context'

Usage: ursus [OPTIONS] <COMMAND>

For more information, try '--help'.
== ITEM-06
error: unrecognized subcommand 'constraints'

  tip: a similar subcommand exists: 'context'

Usage: ursus [OPTIONS] <COMMAND>

For more information, try '--help'.
== ITEM-07
error: unrecognized subcommand 'constraints'

  tip: a similar subcommand exists: 'context'

Usage: ursus [OPTIONS] <COMMAND>

For more information, try '--help'.
== MAIL-02
error: unrecognized subcommand 'constraints'

  tip: a similar subcommand exists: 'context'

Usage: ursus [OPTIONS] <COMMAND>

For more information, try '--help'.
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
68:def test_read_items(
69-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
70-) -> Non
... [1910 more characters]
````
</details>

The graph passes `check --strict` and `lint`. I'm now confirming the suspected weak verifications and cross-node conflicts against the code, then reverting my temporary edits.


**12. Bash** 
````
export PYTHONWARNINGS=ignore
for n in ITEM-04 ITEM-07 MAIL-02; do echo "== $n"; ursus context $n | head -60; done
cat >> backend/app/models.py <<'EOF'


class ItemShare(SQLModel, table=True):
    item_id: uuid.UUID = Field(foreign_key="item.id", ondelete="CASCADE", primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", ondelete="CASCADE", primary_key=True)
    permission: str | None = None
    created_at: datetime | None = None
EOF
cd backend
alembic revision --autogenerate -m tmpreview 2>&1 | tail -2
echo "== DM-SHARE full verification with wrong model"
alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1 && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2"; echo "rc=$?"
alembic downgrade fe56fa70289e 2>&1 | tail -1
rm app/alembic/versions/*tmpreview*.py; cp /tmp/models.orig app/models.py
alembic current 2>&1 | tail -1; alembic check 2>&1 | tail -1; cd ..; git status --short
````
<details><summary>result, 13184 chars</summary>

````
== ITEM-04
# ITEM-04 [behavior]: Every returned item says what the caller may do

{
  "expectation": "Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.",
  "verification": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field  # owner gets owner from POST, GET one, PUT and list; a recipient gets view/edit from GET one and list; a superuser gets owner on another user's item",
  "constraints": [
    "`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).",
    "For lists, load the caller's shares for the page in one query, not one query per item."
  ]
}

## Effective constraints (5)
- own: `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- own: For lists, load the caller's shares for the page in one query, not one query per item.
- POL-BACKEND (Backend conventions for the sharing work) [inherited]: All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing unchanged. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.
- DOM-ACCESS (Item access levels) [inherited]: A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and
... [10684 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
- [minor] Skill step 5 ("a test gap is a finding only when the node's verification claims to cover it") vs minimalism.md #2 (weak if it does not pin a property the node states). On a spec-only graph the tests do not exist, so these give different verdicts for e.g. ordering or concurrency rules stated in constraints but absent from the verification. Wanted one rule for spec-only graphs. Followed minimalism.md: an unpinned stated property counts.
- [minor] Skill step 4 / minimalism.md ask to list what a test filter selects and to mutation-check against existing code. Neither applies before tests exist; no guidance for spec-only review. Judged the test comments in `verification` by reading; mutation-checked only DM-SHARE, with a temporary model and migration.
- [minor] Tried `ursus constraints ID` to see effective constraints (constraints.md describes them but names no CLI command): "unrecognized subcommand". The command is `ursus context`; the skill only mentions `ursus show`. Wanted the skill/doc to name `context`.
EOF
cd /work/full-stack-fastapi-template && git status --short && ursus check --strict
````
<details><summary>result, 28 chars</summary>

````
ok: 0 error(s), 0 warning(s)
````
</details>

**Verdict: `findings`.** `ursus check --strict` and `ursus lint` are both clean, but reading the nodes turned up one contradiction and several verifications that would pass with a stated behaviour broken. I changed nothing in the graph.

The tests don't exist yet, so the test gaps below come from what each `verification` says it will assert. Only the `DM-SHARE` one was run.

## Blocking

| Node | Problem | Proposed fix |
|---|---|---|
| `DEC-ACCESS` / `ITEM-04` | **They contradict each other.** `DEC-ACCESS` says access is computed only in `get_item_access(session, user, item)`. `ITEM-04` requires lists to load shares in one query, not one per item. `ursus context ITEM-04` shows both apply. An implementer must either query per item or repeat the access rules. | Let `DEC-ACCESS` define one pure rule, such as `access_for(user, item, share)`, used by both the single-item lookup and the batched list. |
| `DEC-MAIL` | Its main choice, sending in the background, is never checked. The only test patches `send_email` to raise, so sending inline inside `try/except` passes, which is close to the rejected alternative. | Assert that the route hands the send to `BackgroundTasks.add_task` and doesn't call `send_email` itself. |
| `MAIL-02` | It claims a *rendering* failure doesn't fail sharing, but only `send_email` is made to raise. Rendering outside the `try` would pass. | Add a case where `generate_item_shared_email` raises. |
| `MAIL-01` | "Who shared it is the caller, also for a superuser" isn't checked. Using the item's owner as the sharer passes an owner-only test. The two name formats aren't checked either. | Add a superuser-shares case, with and without a full name. |
| `MANAGE-02` | It requires that simultaneous first shares don't return 500 and that only one counts as first. The test is sequential, so select-then-insert passes. | Add a test that forces the insert conflict, then assert 200, one row and no second email. |
| `ITEM-05` | The new tie-break (`id desc`, "all scopes") is checked nowhere. It is also only `ITEM-05`'s own constraint, so `ursus context ITEM-07` doesn't show it. Order and `skip`/`limit` aren't asserted, and the existing `test_read_items` only checks `len >= 2` (`backend/tests/api/routes/test_items.py:79`). | Move the ordering rule to a node that constrains `SHARE-ITEMS`. Test equal `created_at` values, order and paging. |
| `ITEM-06` | "Newest first" and the 422 for an unknown `scope` aren't in the verification. | Assert the exact order and `scope=own` returning 422. |
| `MANAGE-04` | The order `created_at desc, user_id` isn't checked. | Assert the exact order in the paging test. |
| `DM-SHARE` | **Confirmed by running it.** The full command passes (rc=0) with no index on `user_id`, an unbounded `VARCHAR` for `permission`, and `permission` and `created_at` nullable. | Also assert the index, column type and length, `nullable is False` and the timezone setting. |

## Nits
- **Missing `implements` links:** no behaviour links to `DOM-ACCESS`, although several restate its rules (`ITEM-01` to `03`, `MANAGE-06` and `07`). Adding the links makes the restatement legitimate.
- **Missing `depends_on` links:** these verifications need work from nodes they don't depend on:
  - `ITEM-01`, `02` and `05` need `ITEM-04` (the `access` field).
  - `MAIL-02` needs `MAIL-01`, and so does `MANAGE-03`, because both patch `send_email` in the new route module.
  - `MANAGE-02` needs `MANAGE-04` (list count).
  - `MANAGE-01` needs `ITEM-01` and `ITEM-04`.
  - The recipient list check in `ITEM-04` needs `ITEM-06` or `ITEM-07`.
- **`DM-SHARE` and `DATA-01`:** `DM-SHARE`'s `alembic check` needs the migration that `DATA-01` owns, yet `DATA-01` depends on `DM-SHARE`.
- **`POL-BACKEND`:** it bundles many rules into one policy, and nothing checks "don't edit `frontend/`". Its command already passes before any change (58 tests), which is fine as a regression guard. "`/api/v1`" is also repeated in `SHARE`.
- **Smaller untested statements:**
  - `DATA-02`: deactivating an account removes nothing.
  - `MANAGE-03`: the user check comes before the owner check, and a superuser naming the owner gets 400.
  - `MANAGE-01` and `05`: superuser self-share and superuser delete.
  - `MAIL-01`: repeating the same permission sends nothing, and sharing again after removal sends again.

I temporarily added an `ItemShare` model and migration to test `DM-SHARE`, then downgraded and removed both. `git status` is clean and the database is back at `fe56fa70289e`. The work log is in `/work/handoff/worklog.md`.
