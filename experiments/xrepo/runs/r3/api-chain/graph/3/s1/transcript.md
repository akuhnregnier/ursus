# 3 / s1


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls -a . specgraph specgraph/nodes .claude/skills backend backend/app backend/app/* backend/tests backend/tests/* /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1898 chars</summary>

````
Exit code 1
c7c2a96 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py

.:
.
..
.agents
.claude
.dockerignore
.env
.fastapicloudignore
.git
.gitattributes
.github
.gitignore
.pre-commit-config.yaml
.python-version
.venv
.vscode
CONTRIBUTING.md
LICENSE
README.md
backend
bun.lock
compose.deploy.yml
compose.override.yml
compose.yml
deployment-docker-compose.md
deployment.md
development.md
frontend
hooks
img
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

.claude/skills:
.
..
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
.
..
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
.
..

backend:
.
..
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

backend/app:
.
..
__init__.py
alembic
api
core
crud.py
email-templates
frontend
initial_data.py
main.py
models.py
utils.py

backend/app/alembic:
.
..
README
env.py
script.py.mako
versions

backend/app/api:
.
..
__init__.py
deps.py
main.py
routes

backend/app/core:
.
..
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
.
..
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
.
..
index.html

backend/tests:
.
..
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
.
..
__init__.py
routes

backend/tests/crud:
.
..
__init__.py
test_user.py

backend/tests/scripts:
.
..
__init__.py

backend/tests/utils:
.
..
__init__.py
item.py
user.py
utils.py

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
behaviors
data-models
decisions
domain
features
policies
````
</details>

**2. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; ursus --help
````
<details><summary>result, 11571 chars</summary>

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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: the new decision `supersedes` the old one and takes over its `constrains` links; only then does the old one stop binding. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`
... [9071 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph && cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/18cbbfbc-9bdc-439f-a668-3190443bc410/tool-results/bwh87ikc6.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat models.py crud.py utils.py api/main.py api/deps.py; cat api/routes/*.py core/db.py email-templates/item_shared.html; ls api/routes alembic/versions
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (46.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/18cbbfbc-9bdc-439f-a668-3190443bc410/tool-results/b37n12ymi.txt

Preview (first 2KB):
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel, String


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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /opt/ursus/docs && cat node-types.md edge-types.md minimalism.md workflow.md constraints.md cli.md
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (47.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/18cbbfbc-9bdc-439f-a668-3190443bc410/tool-results/b3bu1m0e0.txt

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
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/18cbbfbc-9bdc-439f-a668-3190443bc410/tool-results/bwh87ikc6.txt",
 "allow_large": true
}
````
<details><summary>result, 33244 chars</summary>

````
1	{
2	  "specgraphVersion": "1.0.0",
3	  "nodes": [
4	    {
5	      "id": "SHARE",
6	      "path": "nodes/features/SHARE.json",
7	      "expectedType": "feature"
8	    },
9	    {
10	      "id": "SHARE-DATA",
11	      "path": "nodes/features/SHARE-DATA.json",
12	      "expectedType": "feature"
13	    },
14	    {
15	      "id": "SHARE-ITEMS",
16	      "path": "nodes/features/SHARE-ITEMS.json",
17	      "expectedType": "feature"
18	    },
19	    {
20	      "id": "SHARE-MANAGE",
21	      "path": "nodes/features/SHARE-MANAGE.json",
22	      "expectedType": "feature"
23	    },
24	    {
25	      "id": "SHARE-MAIL",
26	      "path": "nodes/features/SHARE-MAIL.json",
27	      "expectedType": "feature"
28	    },
29	    {
30	      "id": "POL-BACKEND",
31	      "path": "nodes/policies/POL-BACKEND.json",
32	      "expectedType": "policy"
33	    },
34	    {
35	      "id": "DOM-ACCESS",
36	      "path": "nodes/domain/DOM-ACCESS.json",
37	      "expectedType": "domain"
38	    },
39	    {
40	      "id": "DEC-ACCESS",
41	      "path": "nodes/decisions/DEC-ACCESS.json",
42	      "expectedType": "decision"
43	    },
44	    {
45	      "id": "DM-SHARE",
46	      "path": "nodes/data-models/DM-SHARE.json",
47	      "expectedType": "data_model"
48	    },
49	    {
50	      "id": "DATA-01",
51	      "path": "nodes/behaviors/DATA-01.json",
52	      "expectedType": "behavior"
53	    },
54	    {
55	      "id": "DATA-02",
56	      "path": "nodes/behaviors/DATA-02.json",
57	      "expectedType": "behavior"
58	    },
59	    {
60	      "id": "ITEM-01",
61	      "path": "nodes/behaviors/ITEM-01.json",
62	      "expectedType": "behavior"
63	    },
64	    {
65	      "id": "ITEM-02",
66	      "path": "nodes/behaviors/ITEM-02.json",
67	      "expectedType": "behavior"
68	    },
69	    {
70	      "id": "ITEM-03",
71	      "path": "nodes/behaviors/ITEM-03.json",
72	      "expectedType": "behavior"
73	    },
74	    {
75	      "id": "ITEM-04",
76	      "path": "nodes/behaviors/ITEM-04.json",
77	      "expectedType": "behavior"
78	    },
79	    {
80	      "id": "ITEM-05",
81	      "path": "nodes/behaviors/ITEM-05.json",
82	      "expectedType": "behavior"
83	    },
84	    {
85	      "id": "ITEM-06",
86	      "path": "nodes/behaviors/ITEM-06.json",
87	      "expectedType": "behavior"
88	    },
89	    {
90	      "id": "ITEM-07",
91	      "path": "nodes/behaviors/ITEM-07.json",
92	      "expectedType": "behavior"
93	    },
94	    {
95	      "id": "MANAGE-01",
96	      "path": "nodes/behaviors/MANAGE-01
... [30744 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/18cbbfbc-9bdc-439f-a668-3190443bc410/tool-results/b37n12ymi.txt",
 "allow_large": true
}
````
<details><summary>result, 51799 chars</summary>

````
1	import uuid
2	from datetime import UTC, datetime
3	from enum import StrEnum
4	
5	from pydantic import EmailStr
6	from sqlmodel import Field, Relationship, SQLModel, String
7	
8	
9	def get_datetime_utc() -> datetime:
10	    return datetime.now(UTC)
11	
12	
13	# Shared properties
14	class UserBase(SQLModel):
15	    email: EmailStr = Field(unique=True, index=True, max_length=255)
16	    is_active: bool = True
17	    is_superuser: bool = False
18	    full_name: str | None = Field(default=None, max_length=255)
19	
20	
21	# Properties to receive via API on creation
22	class UserCreate(UserBase):
23	    password: str = Field(min_length=8, max_length=128)
24	
25	
26	class UserRegister(SQLModel):
27	    email: EmailStr = Field(max_length=255)
28	    password: str = Field(min_length=8, max_length=128)
29	    full_name: str | None = Field(default=None, max_length=255)
30	
31	
32	# Properties to receive via API on update, all are optional
33	class UserUpdate(SQLModel):
34	    email: EmailStr | None = Field(default=None, max_length=255)
35	    is_active: bool | None = None
36	    is_superuser: bool | None = None
37	    full_name: str | None = Field(default=None, max_length=255)
38	    password: str | None = Field(default=None, min_length=8, max_length=128)
39	
40	
41	class UserUpdateMe(SQLModel):
42	    full_name: str | None = Field(default=None, max_length=255)
43	    email: EmailStr | None = Field(default=None, max_length=255)
44	
45	
46	class UpdatePassword(SQLModel):
47	    current_password: str = Field(min_length=8, max_length=128)
48	    new_password: str = Field(min_length=8, max_length=128)
49	
50	
51	# Database model, database table inferred from class name
52	class User(UserBase, table=True):
53	    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
54	    hashed_password: str
55	    created_at: datetime | None = Field(default_factory=get_datetime_utc)
56	    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
57	
58	
59	# Properties to return via API, id is always required
60	class UserPublic(UserBase):
61	    id: uuid.UUID
62	    created_at: datetime | None = None
63	
64	
65	class UsersPublic(SQLModel):
66	    data: list[UserPublic]
67	    count: int
68	
69	
70	# Shared properties
71	class ItemBase(SQLModel):
72	    title: str = Field(min_length=1, max_length=255)
73	    description: str | None = Field(default=None, max_length=255)
74	
75	
76	# Properties to receive on item creation
77	class ItemCreate(ItemBase):
... [49299 more characters]
````
</details>

**8. Bash** 
````
cd /opt/ursus/docs && cat node-types.md | sed -n 60,400p | head -150; cat workflow.md constraints.md
````
<details><summary>result, 18675 chars</summary>

````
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

Typical use seen in the example graphs: `api_contract` with an `http` check, `design_token` with an `observation` check, `pipeline` for CI stages linked by `depends_on`, `equivalence_contract` linked to pipelines by `verified_by`.

## Verification entries

A `verification` is an array of checks. A check is an object; on contract-shaped nodes it may also be a non-empty string (a command or description).

- `command` holds only what to run, so that it can be copied and run as it stands.
- `asserts` (optional, on every kind) lists what the check must prove, one property per entry. The check has to fail when such a property is broken. This is where the author tells the implementer what a test that does not exist yet must cover, and where a reviewer sees which stated properties are covered.
- `kind` se
... [16175 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat alembic/versions 2>/dev/null; cat app/alembic/versions/c7da*.py; cat tests/conftest.py tests/utils/*.py; sed -n 1,90p tests/api/routes/test_item_shares.py; grep -rn "full_name\|email" tests/api/routes/test_item_shares.py | sed -n 1,80p; ls tests/api/routes; grep -rnE "email|owner|shared_by" ../packages/react-email/emails/item_shared.tsx; ursus check --strict; python --version; pytest -q 2>&1 | tail -5
````
<details><summary>result, 11248 chars</summary>

````
"""Add itemshare table

Revision ID: c7da77eb8a43
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:36.288253

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c7da77eb8a43'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemshare',
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('user_id', sa.Uuid(), nullable=False),
    sa.Column('permission', sa.String(length=4), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('item_id', 'user_id')
    )
    op.create_index(op.f('ix_itemshare_user_id'), 'itemshare', ['user_id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_itemshare_user_id'), table_name='itemshare')
    op.drop_table('itemshare')
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models import Item, User
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session", autouse=True)
def db() -> Generator[Session]:
    with Session(engine) as session:
        init_db(session)
        yield session
        statement = delete(Item)
        session.execute(statement)
        statement = delete(User)
        session.execute(statement)
        session.commit()


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )
from sqlmodel import Session

from app import crud
from app.models import Item, ItemCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_lower_string


def create_random_item(db: Session) -> Item:
    user = create_random_user(db)
    o
... [8748 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template && ls frontend/src/components/Admin frontend/src/routes/_layout; grep -rn "email" frontend/src/components/Admin frontend/src/routes/_layout/admin.tsx | head -30; grep -n "email" backend/tests/api/routes/test_users.py | grep -n assert; grep -rn "\.email" backend/app/api backend/app/utils.py
````
<details><summary>result, 3797 chars</summary>

````
frontend/src/components/Admin:
AddUser.tsx
DeleteUser.tsx
EditUser.tsx
UserActionsMenu.tsx
columns.tsx

frontend/src/routes/_layout:
admin.tsx
index.tsx
items.tsx
settings.tsx
frontend/src/components/Admin/AddUser.tsx:36:    email: z.email({ message: "Invalid email address" }),
frontend/src/components/Admin/AddUser.tsx:65:      email: "",
frontend/src/components/Admin/AddUser.tsx:111:                name="email"
frontend/src/components/Admin/AddUser.tsx:120:                        type="email"
frontend/src/components/Admin/EditUser.tsx:36:    email: z.email({ message: "Invalid email address" }),
frontend/src/components/Admin/EditUser.tsx:69:      email: user.email,
frontend/src/components/Admin/EditUser.tsx:120:                name="email"
frontend/src/components/Admin/EditUser.tsx:129:                        type="email"
frontend/src/components/Admin/columns.tsx:36:    accessorKey: "email",
frontend/src/components/Admin/columns.tsx:39:      <span className="text-muted-foreground">{row.original.email}</span>
2:23:    assert current_user["email"] == settings.FIRST_SUPERUSER
3:34:    assert current_user["email"] == settings.EMAIL_TEST_USER
9:57:        assert user.email == created_user["email"]
13:76:    assert existing_user.email == api_user["email"]
17:114:    assert existing_user.email == api_user["email"]
28:198:        assert "email" in item
31:214:    assert updated_user["email"] == email
33:220:    assert user_db.email == email
35:244:    assert user_db.email == settings.FIRST_SUPERUSER
40:297:    assert r.json()["detail"] == "User with this email already exists"
43:330:    assert created_user["email"] == username
45:336:    assert user_db.email == username
47:355:    assert r.json()["detail"] == "The user with this email already exists in the system"
57:417:    assert r.json()["detail"] == "User with this email already exists"
backend/app/api/routes/login.py:65:            email_to=user.email, email=email, token=password_reset_token
backend/app/api/routes/login.py:68:            email_to=user.email,
backend/app/api/routes/login.py:118:        email_to=user.email, email=email, token=password_reset_token
backend/app/api/routes/users.py:61:    user = crud.get_user_by_email(session=session, email=user_in.email)
backend/app/api/routes/users.py:69:    if settings.emails_enabled and user_in.email:
backend/app/api/routes/users.py:71:            email_to=user_in.email, username=user_in.email, password=user_in.password
backend/app/api/routes/users.py:74:      
... [1297 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
m = "app/models.py"
sub(m, '''# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''', '''# Properties to return via API, id is always required
class UserPublic(UserBase):
    # None when the account is not the caller's own
    email: EmailStr | None  # type: ignore[assignment]
    display_name: str
    id: uuid.UUID
    created_at: datetime | None = None
''')
sub(m, '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''', '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def display_name(self) -> str:
        return get_display_name(self)


FORMER_MEMBER = "Former member"


def get_display_name(user: User | None) -> str:
    """
    The name other people see for a user; None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return FORMER_MEMBER
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]
''')
sub(m, '''# Properties to return via API, id is always required
class ItemPublic(ItemBase):''', '''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model, one row per thing somebody did to an item
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account of the person who did it is deleted
    actor_id: uuid.UUID | None = Field(
        foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(20))
    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to return via API
class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemEventsPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic(ItemBase):''')

c = "app/crud.py"
sub(c, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select\n")
sub(c, '''    ItemAccess,
    ItemCreate,
''', '''    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
''')
sub(c, '''    ItemShare,
    SharePermission,''', '''    ItemShare,
    ItemUpdate,
    SharePermission,''')
sub(c, '''    UserUpdate,
    get_datetime_utc,''', '''    UserUpdate,
    get_datetime_utc,''')
sub(c, '''def get_user_by_email(''', '''def delete_user(*, session: Session, db_user: User, actor_id: uuid.UUID) -> N
... [11825 more characters]
````
<details><summary>result, 8831 chars</summary>

````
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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemevent'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/4f201ece2e4a_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: 4f201ece2e4a
Revises: c7da77eb8a43
Create Date: 2026-12-23 08:55:54.389563

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '4f201ece2e4a'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=20), nullable=False),
    sa.Column('created_at', sqlmodel.sql.sqltypes.UTCDateT
... [6331 more characters]
````
</details>

**12. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
import pathlib, re, glob
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
sub("app/models.py", '''class UserPublic(UserBase):
    # None when the account is not the caller's own
    email: EmailStr | None  # type: ignore[assignment]
    display_name: str
    id: uuid.UUID
''', '''class UserPublic(SQLModel):
    # None when the account is not the caller's own
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    display_name: str
    id: uuid.UUID
''')
f = glob.glob("app/alembic/versions/*itemevent*.py")[0]
sub(f, "sqlmodel.sql.sqltypes.UTCDateTime()", "sa.DateTime(timezone=True)")
sub(f, "import sqlmodel.sql.sqltypes\n", "")
t = "tests/api/routes/test_item_shares.py"
sub(t, 'shared_by = f"{full_name} ({caller.email})" if full_name else caller.email', 'shared_by = full_name or caller.email.split("@")[0]')
sub(t, 'f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "', 'f"{settings.PROJECT_NAME} - <b>Bo</b> & Co "')
s = pathlib.Path(t).read_text()
i = s.index("def test_concurrent_first_shares_insert_once"); print(s[i-200:i+1500])
i = s.index("def test_share_email_sent_on_first"); print(s[i:i+2600])
EOF
python /tmp/edit2.py; grep -n -B25 -A5 'assert existing_user.email == api_user\|assert user.email == created_user' tests/api/routes/test_users.py
````
<details><summary>result, 7322 chars</summary>

````
    assert response.json()["permission"] == permission
        assert shares_of(db, item) == {recipient.id: permission}
    assert client.get(shares_url(item), headers=headers).json()["count"] == 1


def test_concurrent_first_shares_insert_once(db: Session) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
    workers = 8
    barrier = Barrier(workers)

    def share(_: int) -> bool:
        with Session(engine) as session:
            barrier.wait()
            return crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.edit,
            )

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(share, range(workers)))
    assert results.count(True) == 1
    assert shares_of(db, item) == {user_id: "edit"}


def assert_refused(
    client: TestClient,
    db: Session,
    send_email: MagicMock,
    *,
    email: str,
    status_code: int,
    detail: str,
) -> None:
    """Both the owner and a superuser are refused; nothing is stored or sent."""
    item, owner = make_item(db)
    body = {"email": email or owner.email, "permission": "view"}
    for caller in (owner, make_user(db, is_superuser=True)):
        response = client.post(
            shares_url(item), headers=headers_for(client, db, caller), json=body
        )
        assert response.status_code == status_code
        assert response.json() == {"detail": detail}
    assert shares_of(db, item) == {}
    send_email.assert_not_called()


def test_create_share_with_owner_refused(
    client: TestClient, db: Sessi
def test_share_email_sent_on_first_share_only(
    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
) -> None:
    item, _ = make_item(db)
    # The sharer is the caller, here a superuser rather than the item's owner
    caller = make_user(db, full_name=full_name, is_superuser=True)
    recipient = make_user(db)
    headers = headers_for(client, db, caller)
    shared_by = full_name or caller.email.split("@")[0]

    def share(permission: str) -> None:
        response = client.post(
            shares_url(item),
            headers=headers,
            json=share_body(recipient, permission),
        )
        assert response.status_code == 200

    share("view")
    send_email.assert_called_once()
    kwargs = send_email.call_args.kwargs
    assert kwargs["em
... [4822 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit3.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
t = "tests/api/routes/test_item_shares.py"
sub(t, '''                permission=SharePermission.edit,
            )
''', '''                permission=SharePermission.edit,
                actor_id=user_id,
            )
''')
u = "tests/api/routes/test_users.py"
sub(u, '        assert user.email == created_user["email"]\n', '''        assert created_user["email"] is None
        assert created_user["display_name"] == username.split("@")[0]
''')
sub(u, '''    assert existing_user
    assert existing_user.email == api_user["email"]


def test_get_non_existing''', '''    assert existing_user
    assert api_user["id"] == str(existing_user.id)
    assert api_user["email"] is None
    assert api_user["display_name"] == username.split("@")[0]


def test_get_non_existing''')
EOF
python /tmp/edit3.py
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    headers: dict[str, str],
    item_id: str,
    user: User,
    permission: str = "view",
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=headers,
        json={"email": user.email, "permission": permission},
    )
   
... [15515 more characters]
````
<details><summary>result, 555 chars</summary>

````
Success: no issues found in 20 source files
All checks passed!
All checks passed!
116 passed, 158 warnings in 36.84s

real	0m39.957s
user	0m52.368s
sys	0m6.115s
No new upgrade operations detected.
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
?? app/alembic/versions/4f201ece2e4a_add_itemevent_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
?? tests/api/test_api_rules.py
````
</details>

Code and tests pass (116). Now the graph.


**14. Bash** 
````
cd /work/full-stack-fastapi-template && ursus new --help | head -50; ursus link --help
````
<details><summary>result, 1397 chars</summary>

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

**15. Bash** 
````
cat > /tmp/graph.py <<'EOF'
import json, subprocess, pathlib
def u(*a): subprocess.run(["ursus", *a], check=True)
def new(ty, id, title, parent=None, **kw):
    a = ["new", ty, id, "--title", title]
    if parent: a += ["--parent", parent]
    cmd = kw.pop("verify", None); asserts = kw.pop("asserts", [])
    constraints = kw.pop("constraints", None)
    if cmd: a += ["--verification", cmd]
    for x in asserts: a += ["--assert", x]
    for k, v in kw.items(): a += [f"--{k}", v]
    u(*a)
    if constraints:
        p = next(pathlib.Path("specgraph/nodes").glob(f"*/{id}.json"))
        d = json.loads(p.read_text()); d["constraints"] = constraints
        p.write_text(json.dumps(d, indent=2) + "\n")
def edit(id, fn):
    p = next(pathlib.Path("specgraph/nodes").glob(f"*/{id}.json"))
    d = json.loads(p.read_text()); fn(d); p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
T = "cd backend && pytest "
H = "tests/api/routes/test_item_history.py::"

new("feature", "APP", "Items", description="Everything people do with items: sharing them and seeing what happened to them. Backend only (backend/); all paths are below /api/v1.")
u("link", "APP", "contains", "SHARE")
new("feature", "HIST", "Item history", parent="APP", description="What happened to an item: what is recorded and who can read it.")

new("policy", "POL-NAMES", "Nobody sees another person's email address", severity="hard",
    statement="Neither the API nor a mail shows a person's email address to anybody else. Where a person is shown, it is by their display name: the full name without surrounding blanks; if there is none, the part of the address before the @; `Former member` if the account is deactivated or deleted. `get_display_name` in app/models.py is the only place that derives it.",
    constraints=[
        "Exception: the entries of an item's shares carry the recipient's address, in GET /items/{id}/shares and in the response of POST /items/{id}/shares (there it is the address the caller just sent).",
        "Exception: POST /password-recovery-html-content/{email} previews the mail to the address the superuser put in the path.",
        "A person sees their own address, and mails to a person may contain it.",
    ],
    verify=T + "tests/api/routes/test_names.py " + H + "test_history_names tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
    asserts=["full name, else the part before @ (also for a blank name), else for deactivated or deleted accounts `Former member`",
             "the users API gives no other person's address, to superusers either",
             "history entries and share mails name people without an address"])
u("link", "POL-NAMES", "constrains", "APP")

new("policy", "POL-NEW-API", "Limits and status codes of new endpoints", severity="hard",
    statement="Every endpoint that is not in the EXISTING list of backend/tests/api/test_api_rules.py follows tw
... [8285 more characters]
````
<details><summary>result, 7223 chars</summary>

````
created nodes/features/APP.json
linked
created nodes/features/HIST.json
created nodes/policies/POL-NAMES.json
linked
created nodes/policies/POL-NEW-API.json
linked
created nodes/decisions/DEC-HISTORY.json
linked
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/HIST-04.json
created nodes/behaviors/HIST-05.json
created nodes/behaviors/HIST-06.json
created nodes/behaviors/NAME-01.json
linked
linked
linked
linked
linked
linked
unlinked
linked
unlinked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 41 node(s))
Changed: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, MAIL-01, APP, HIST, POL-NAMES, POL-NEW-API, DEC-HISTORY, DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, HIST-06, NAME-01

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07
POL-NAMES	Nobody sees another person's email address	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
POL-NEW-API	Limits and status codes of new endpoints	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DEC-HISTORY	Changes and their history entry are one transaction	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, I
... [4723 more characters]
````
</details>

Graph passes strict check. Next I'm breaking the code on purpose, one property at a time, to see that the tests notice.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
M = [
 ("app/crud.py", "action=ItemAction.created,", "action=ItemAction.changed,"),
 ("app/crud.py", "    if changes:\n", "    if True:\n"),
 ("app/crud.py", "item_id, with_for_update=True, populate_existing=True)", "item_id, populate_existing=True)"),
 ("app/crud.py", "        if share.permission == permission:\n", "        if False:\n"),
 ("app/crud.py", "            with_for_update=True,\n", ""),
 ("app/crud.py", "    if session.exec(statement).first() is None:\n        return False\n", "    session.exec(statement)\n"),
 ("app/crud.py", "            actor_id=actor_id,\n            action=ItemAction.unshared,\n        )\n    # Insert", "            actor_id=db_user.id,\n            action=ItemAction.unshared,\n        )\n    # Insert"),
 ("app/crud.py", "    session.flush()\n    session.delete(db_user)", "    session.delete(db_user)"),
 ("app/api/routes/items.py", "    if not crud.get_item_access(session=session, user=current_user, item=item):\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    count", "    count"),
 ("app/api/routes/items.py", "le=100)] = 100", "le=1000)] = 100"),
 ("app/api/routes/items.py", "le=100)] = 100", "le=100)] = 50"),
 ("app/api/routes/items.py", "col(ItemEvent.created_at).desc()", "col(ItemEvent.created_at).asc()"),
 ("app/api/routes/items.py", ".offset(skip)\n        .limit(limit)\n    )\n    events", ".limit(limit)\n    )\n    events"),
 ("app/api/routes/items.py", "select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)", "select(func.count()).select_from(ItemEvent)"),
 ("app/api/routes/users.py", "public.email = None", "pass"),
 ("app/api/routes/users.py", "return to_public(db_user, current_user)", "return db_user"),
 ("app/api/routes/users.py", "    return to_public(user, current_user)\n\n\n@router.patch(\n    \"/me\"", "    return user\n\n\n@router.patch(\n    \"/me\""),
 ("app/models.py", "if user is None or not user.is_active:", "if user is None:"),
 ("app/models.py", '(user.full_name or "").strip()', '(user.full_name or "")'),
 ("app/api/routes/item_shares.py", "shared_by = current_user.display_name", "shared_by = current_user.email"),
]
tests = "tests/api/routes/test_item_history.py tests/api/routes/test_names.py tests/api/routes/test_item_shares.py tests/api/routes/test_users.py tests/api/test_api_rules.py".split()
for path, a, b in M:
    p = pathlib.Path(path); s = p.read_text()
    if a not in s: print("NOMATCH", path, a[:60]); continue
    p.write_text(s.replace(a, b, 1))
    try:
        r = subprocess.run(["pytest","-q","-x",*tests], capture_output=True, text=True, timeout=200)
        print("caught" if r.returncode else "SURVIVED", path, repr(a[:50]), "->", repr(b[:40]))
    finally:
        p.write_text(s)
EOF
python /tmp/mut.py; git diff --stat
````
<details><summary>result, 2636 chars</summary>

````
caught app/crud.py 'action=ItemAction.created,' -> 'action=ItemAction.changed,'
caught app/crud.py '    if changes:\n' -> '    if True:\n'
caught app/crud.py 'item_id, with_for_update=True, populate_existing=T' -> 'item_id, populate_existing=True)'
caught app/crud.py '        if share.permission == permission:\n' -> '        if False:\n'
caught app/crud.py '            with_for_update=True,\n' -> ''
caught app/crud.py '    if session.exec(statement).first() is None:\n  ' -> '    session.exec(statement)\n'
caught app/crud.py '            actor_id=actor_id,\n            action=' -> '            actor_id=db_user.id,\n       '
SURVIVED app/crud.py '    session.flush()\n    session.delete(db_user)' -> '    session.delete(db_user)'
caught app/api/routes/items.py '    if not crud.get_item_access(session=session, u' -> '    count'
caught app/api/routes/items.py 'le=100)] = 100' -> 'le=1000)] = 100'
caught app/api/routes/items.py 'le=100)] = 100' -> 'le=100)] = 50'
caught app/api/routes/items.py 'col(ItemEvent.created_at).desc()' -> 'col(ItemEvent.created_at).asc()'
caught app/api/routes/items.py '.offset(skip)\n        .limit(limit)\n    )\n    even' -> '.limit(limit)\n    )\n    events'
caught app/api/routes/items.py 'select(func.count()).select_from(ItemEvent).where(' -> 'select(func.count()).select_from(ItemEve'
caught app/api/routes/users.py 'public.email = None' -> 'pass'
caught app/api/routes/users.py 'return to_public(db_user, current_user)' -> 'return db_user'
NOMATCH app/api/routes/users.py     return to_public(user, current_user)


@router.patch(
  
caught app/models.py 'if user is None or not user.is_active:' -> 'if user is None:'
caught app/models.py '(user.full_name or "").strip()' -> '(user.full_name or "")'
caught app/api/routes/item_shares.py 'shared_by = current_user.display_name' -> 'shared_by = current_user.email'
 backend/app/api/routes/item_shares.py        |  13 ++-
 backend/app/api/routes/items.py              |  63 ++++++++++---
 backend/app/api/routes/users.py              |  40 +++++----
 backend/app/crud.py                          | 130 ++++++++++++++++++++++++---
 backend/app/models.py                        |  56 +++++++++++-
 backend/tests/api/routes/test_item_shares.py |   5 +-
 backend/tests/api/routes/test_users.py       |   7 +-
 specgraph/graph.json                         |  65 ++++++++++++++
 specgraph/nodes/behaviors/MAIL-01.json       |   4 +-
 specgraph/nodes/decisions/DEC-ACCESS.json    |   3 +-
 specgraph/nodes/domain/DOM
... [136 more characters]
````
</details>

**17. Bash** 
````
sed -i 's/^M = \[/M = [\n ("app\/api\/routes\/users.py", "    return to_public(user, current_user)\\n\\n\\n@router.patch(", "    return user\\n\\n\\n@router.patch("),\n]\n_unused = [/' /tmp/mut.py && python /tmp/mut.py; git status --short app; ruff format app --check; ruff check app; mypy app; ty check app; pytest -q 2>&1 | tail -1; alembic upgrade head 2>/dev/null; alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1; alembic downgrade c7da77eb8a43 >/dev/null 2>&1; python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemevent'); print('down ok')" 2>&1 | tail -1; alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1; alembic current 2>&1 | tail -1; grep -n "from app.core.config\|DATABASE" /dev/null
````
<details><summary>result, 514 chars</summary>

````
caught app/api/routes/users.py '    return to_public(user, current_user)\n\n\n@router' -> '    return user\n\n\n@router.patch('
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
?? app/alembic/versions/4f201ece2e4a_add_itemevent_table.py
20 files already formatted
All checks passed!
Success: no issues found in 20 source files
All checks passed!
116 passed, 158 warnings in 23.33s
down ok
No new upgrade operations detected.
4f201ece2e4a (head)
````
</details>

**18. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess, major.** The request says nobody sees another's address except in the share list, but the superuser `/users` endpoints return addresses and the frontend admin screens use them. I read the rule literally: `email` is null for others. Wanted: a word on user administration. Effect on the frontend: the admin table shows no addresses, and the edit dialog requires one to be typed before it saves.
- **Guess, minor.** POST `/items/{id}/shares` returns the address and the password-recovery HTML preview contains it. In both the caller has just sent that address, so I left them and listed them as exceptions in POL-NAMES.
- **Graph, minor.** POL-BACKEND said "existing tests keep passing unchanged" (written for the sharing work), which the new name rule cannot satisfy. Reworded it and updated the affected assertions.
- **Graph, minor.** The graph had no node above SHARE for rules about the whole product or about future endpoints. Added a root feature APP; a future feature gets these rules only if it is put under APP.
- **Tool, minor.** After attaching rules to the root, `ursus affected` listed almost every node once per rule, which is hard to review. Wanted one list of nodes with the rules that reach each.
- **Repo, minor.** `ty check` rejected overriding `email` as optional in a subclass of `UserBase` (mypy accepted it with an ignore). `UserPublic` now declares its fields itself.
EOF
cd /work/full-stack-fastapi-template && ursus check --strict && ursus fmt --check && git add -A && git status --short && git commit -q -F - <<'EOF'
Add item history and stop showing other people's email addresses

GET /items/{id}/history lists what happened to an item. Each change to an
item or its shares records an event in the same transaction, including the
shares that end when a recipient's account is deleted.

Share mails and the users API name people by display name. UserPublic.email
is null for anybody but the caller and UserPublic.display_name is new. The
frontend is unchanged: its admin screens show no addresses for others, and
the edit dialog asks for one before saving.

New graph nodes: APP, HIST, DM-EVENT, HIST-01..06, NAME-01, POL-NAMES,
POL-NEW-API, DEC-HISTORY.

Open decisions:
- superuser /users endpoints hide others' addresses; alternative: exempt user administration (POL-NAMES, NAME-01)
- the share POST response and the password-recovery preview keep the address the caller sent; alternative: hide it (POL-NAMES)
- full_name stays the stored value next to display_name; alternative: replace it with the derived name (NAME-01)
- account deletion records `unshared` by whoever deleted; alternative: record nothing (HIST-05)
- deactivation and superuser changes are not item events; alternative: record them per item (HIST-05)
- entries do not say whom a share concerned, as only action, by, at were asked; alternative: add the person (HIST-02)
- history skip/limit refuse negative values with 422 (HIST-02)

Co-Aut
... [134 more characters]
````
<details><summary>result, 1363 chars</summary>

````
ok: 0 error(s), 0 warning(s)
A  backend/app/alembic/versions/4f201ece2e4a_add_itemevent_table.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/api/routes/users.py
M  backend/app/crud.py
M  backend/app/models.py
A  backend/tests/api/routes/test_item_history.py
M  backend/tests/api/routes/test_item_shares.py
A  backend/tests/api/routes/test_names.py
M  backend/tests/api/routes/test_users.py
A  backend/tests/api/test_api_rules.py
M  specgraph/graph.json
A  specgraph/nodes/behaviors/HIST-01.json
A  specgraph/nodes/behaviors/HIST-02.json
A  specgraph/nodes/behaviors/HIST-03.json
A  specgraph/nodes/behaviors/HIST-04.json
A  specgraph/nodes/behaviors/HIST-05.json
A  specgraph/nodes/behaviors/HIST-06.json
M  specgraph/nodes/behaviors/MAIL-01.json
A  specgraph/nodes/behaviors/NAME-01.json
A  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
A  specgraph/nodes/decisions/DEC-HISTORY.json
M  specgraph/nodes/domain/DOM-ACCESS.json
A  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HIST.json
M  specgraph/nodes/policies/POL-BACKEND.json
A  specgraph/nodes/policies/POL-NAMES.json
A  specgraph/nodes/policies/POL-NEW-API.json
ok: 0 of 1 change(s) break the spec/code rule
2b987e5 Add item history and stop showing other people's email addresses
c7c2a96 Initial commit
````
</details>

I added the item history (`GET /api/v1/items/{id}/history`) and stopped the API and mails from showing other people's email addresses. It's all in one commit.

**One thing to check first:** I applied "never show anybody's email address" to the superuser `/users` endpoints too, and the current frontend depends on those addresses:
- The admin user table will show no address for anyone but yourself.
- The admin "edit user" dialog won't save until an address is typed in, and whatever is typed becomes that user's address.

I didn't touch the frontend. If user administration should be exempt, it's a small change; otherwise the admin screens need updating before this ships.

**What you get**
- **History:** it records `created`, `changed`, `shared`, `permission_changed` and `unshared`, saved together with the change itself. Saving without changes records nothing, even when identical requests arrive at once.
- **Deleted accounts:** deleting a recipient's account ends their shares, so those items now show `unshared`.
- **Names:** share mails and history use the full name, else the part before `@`, else `Former member`. In `/users` responses, `email` is now empty for other people and there is a new `display_name` field.
- **New API rules:** a test now fails if a new list allows more than 100 entries or a new creation doesn't answer 201.
- **Spec graph:** updated to match. The rules for the whole product sit under a new root feature, `APP`, so future features need to go under it to inherit them.

**Other decisions for you**
- The response after sharing, and the superuser's password-recovery preview, still contain the address, because the caller has just typed it.
- `full_name` in `/users` stays as stored, even for deactivated accounts, so editing a user doesn't save a made-up name.
- After someone deletes their own account, their history entries, including the `unshared` ones, show `Former member`.
- Deactivating an account or changing superuser status is not recorded in any item's history.
- History entries don't say who a share was with, since you asked for `action`, `by` and `at` only. If owners will use this to settle arguments, you may want that added. It isn't stored now, so it couldn't be filled in for past entries.

**Checks**
- `pytest`: 116 passed. I updated a few old assertions that expected email addresses.
- `mypy app`, `ty check app`, `ruff check app` and `ruff format app --check`: all clean.
- Migration: downgrade and upgrade both work, and `alembic check` finds no differences.
- `ursus check --strict` and `ursus sync`: both ok.
- I broke the code on purpose in about 20 places, and the tests caught all but one: removing an explicit database flush during account deletion, which changes nothing today. The lock that stops a new share arriving mid-deletion has no test.

The work log is in `/work/handoff/worklog.md`.
