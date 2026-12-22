# 3 / build


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head; git status; ls -a . specgraph specgraph/nodes .claude/skills backend backend/app backend/app/* backend/tests/*/ /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; ursus --help
````
<details><summary>result, 3553 chars</summary>

````
1d2002e Initial commit
On branch main
nothing to commit, working tree clean
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py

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

backend/tests/api/:
.
..
__init__.py
routes

backend/tests/crud/:
.
..
__init__.py
test_user.py

backend/tests/scripts/:
.
..
__init__.py

backend/tests/utils/:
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
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without chang
... [1053 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-{author,implement}/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 8322 chars</summary>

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
... [5822 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a5cbb798-3780-44b1-afbf-1a1c2a63d93e/tool-results/baqk24jzf.txt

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
cd /opt/ursus/docs; cat workflow.md node-types.md edge-types.md minimalism.md
````
<details><summary>result, 27906 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [25406 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/main.py app/api/deps.py app/api/routes/items.py app/api/routes/users.py app/utils.py app/email-templates/item_shared.html; ls app/api/routes app/alembic/versions tests/api/routes; cat tests/conftest.py tests/utils/*.py pyproject.toml scripts/*.sh; ls ../scripts; cat ../.pre-commit-config.yaml
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (43.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a5cbb798-3780-44b1-afbf-1a1c2a63d93e/tool-results/bxzzwgo43.txt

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

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json | python -c "import json,sys;d=json.load(sys.stdin);d.pop('nodes');print(d)"; for f in specgraph/nodes/{features,policies,domain,decisions,data-models}/*.json; do cat $f; done
````
<details><summary>result, 8333 chars</summary>

````
{'specgraphVersion': '1.0.0'}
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
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading r
... [5833 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/nodes/behaviors/*.json
````
<details><summary>result, 17660 chars</summary>

````
{
  "id": "DATA-01",
  "type": "behavior",
  "title": "Migration adds the share table and is reversible",
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
    "The migration only creates and drops itemshare; existing tables and rows are not altered."
  ],
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
{
  "id": "DATA-02",
  "type": "behavior",
  "title": "Shares disappear with the item or either account",
  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.",
  "constraints": [
    "Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.",
    "Deactivating an account (is_active=false) removes nothing."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account",
      "asserts": [
        "each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows",
        "recipient test also finds the item still there"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
{
  "id": "ITEM-01",
  "type": "behavior",
  "title": "Shared users can read the item",
  "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_item
... [15160 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 9724 chars</summary>

````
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


#
... [7224 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/main.py app/api/routes/items.py app/api/routes/users.py app/utils.py app/email-templates/item_shared.html; ls app/api/routes app/alembic/versions tests/api/routes ../packages ../packages/*
````
<details><summary>result, 23172 chars</summary>

````
from fastapi import APIRouter

from app.api.routes import item_shares, items, login, private, users, utils
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_router.include_router(item_shares.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
import uuid
from typing import Any, Literal

from fastapi import APIRouter, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item
... [20672 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py pyproject.toml scripts/*.sh; ls ../scripts; cat ../.pre-commit-config.yaml
````
<details><summary>result, 9152 chars</summary>

````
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
    owner_id = user.id
    assert owner_id is not None
    title = random_lower_string()
    description = random_lower_string()
    item_in = ItemCreate(title=title, description=description)
    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate, UserUpdate
from tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> dict[str, str]:
    data = {"username": email, "password": password}

    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=data)
    response = r.json()
    auth_token = response["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_in = Us
... [6652 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/alembic/versions/c7da*.py; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a5cbb798-3780-44b1-afbf-1a1c2a63d93e/tool-results/bbj4zby8d.txt

Preview (first 2KB):
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemShare,
    ItemShareCreate,
    ItemSharePublic,
    ItemSharesPublic,
    Message,
    User,
)
from app.utils import generate_item_shared_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_access(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess | None]:
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    return item, access


def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
    """
    Send the share notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_shared_email(
            email_to=email_to, item_title=item_title, shared_by=shared_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item shared email")


@router.post("/{id}/shares", response_model=ItemSharePublic)
def create_item_share(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    share_in: ItemShareCreate,
    background_tasks: BackgroundTasks,
) -> Any:
    """
    Share an item with a user, or change the permission of an existing share.
    """
    item, access = get_item_and_access(session, current_user, id)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
...
</persisted-output>
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json; cat package.json; which bun; ls node_modules | head; date; ursus new --help; (cd backend && pytest -q 2>&1 | tail -5; ursus check --strict)
````
<details><summary>result, 4177 chars</summary>

````
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemSharedProps = {
  project_name: string
  item_title: string
  shared_by: string
  link: string
}

export default function ItemShared({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  shared_by = "{{ shared_by }}",
  link = "{{ link }}",
}: ItemSharedProps) {
  return (
    <Layout
      title={`${project_name} - Item shared with you`}
      preview={`An item was shared with you on ${project_name}`}
      project_name={project_name}
    >
      <Heading>An item was shared with you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You have been given access to an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Shared by" value={shared_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
    </Layout>
  )
}

const bodyTextStyle = {
  color: "#334155",
  fontSize: "15px",
  lineHeight: "26px",
  margin: "0 0 18px",
}

const supportingTextStyle = {
  color: "#64748b",
  fontSize: "14px",
  lineHeight: "23px",
  margin: "0 0 16px",
}
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/email-templates"
  },
  "dependencies": {
    "@react-email/components": "1.0.12",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-email": "6.11.16"
  },
  "devDependencies": {
    "@biomejs/biome": "^2.6.9",
    "@react-email/ui": "6.11.16",
    "@types/react": "^19.3.3",
    "@types/react-dom": "^19.3.0"
  }
}
{
  "name": "fastapi-full-stack-template",
  "private": true,
  "workspaces": [
    "frontend",
    "packages/*"
  ],
  "scripts": {
    "dev": "bun run --filter frontend dev",
    "lint": "bun run --filter frontend lint",
    "test": "bun run 
... [1677 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/alembic/versions/c7da*.py
````
<details><summary>result, 6108 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemShare,
    ItemShareCreate,
    ItemSharePublic,
    ItemSharesPublic,
    Message,
    User,
)
from app.utils import generate_item_shared_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_access(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess | None]:
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    return item, access


def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
    """
    Send the share notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_shared_email(
            email_to=email_to, item_title=item_title, shared_by=shared_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item shared email")


@router.post("/{id}/shares", response_model=ItemSharePublic)
def create_item_share(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    share_in: ItemShareCreate,
    background_tasks: BackgroundTasks,
) -> Any:
    """
    Share an item with a user, or change the permission of an existing share.
    """
    item, access = get_item_and_access(session, current_user, id)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the objects
    share_public = ItemSharePublic(
        item_id=item.id,
        user_id=recipient.id,
        email=re
... [3608 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py
````
<details><summary>result, 16902 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_active: bool = True,
    is_superuser: bool = False,
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_active=is_active,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share.permission for share in db.exec(statement).all()}


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"email": user.ema
... [14402 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_items_sharing.py; ls ~/.bun/install/cache 2>/dev/null | head; grep -rn "itemshare\|ItemShare\|item_shared\|set_item_share" --include=* -rI .. --exclude-dir={node_modules,.venv,.git,specgraph} -l
````
<details><summary>result, 13910 chars</summary>

````
import uuid
from datetime import timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import Session, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def share_item(
    db: Session, item: Item, user: User, permission: SharePermission
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def make_item(db: Session, owner: User, **fields: Any) -> Item:
    item = Item(title=random_lower_string(), owner_id=owner.id, **fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def count_shares(db: Session, *, item_id: uuid.UUID) -> int:
    db.expire_all()
    statement = (
        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == item_id)
    )
    return db.exec(statement).one()


def list_items(
    client: TestClient, headers: dict[str, str], **params: Any
) -> dict[str, Any]:
    response = client.get(f"{ITEMS}/", headers=headers, params=params)
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def entries(content: dict[str, Any]) -> dict[str, str]:
    return {item["id"]: item["access"] for item in content["data"]}


def test_shares_removed_with_item(client: TestClient, db: Session) -> None:
    item = create_random_item(db)
    item_id = item.id
    owner = db.get_one(User, item.owner_id)
    share_item(db, item, create_random_user(db), SharePermission.view)
    share_item(db, item, create_random_user(db), SharePermission.edit)

    response = client.delete(
        f"{ITEMS}/{item_id}", headers=headers_for(cli
... [11410 more characters]
````
</details>

I've read the code and the spec graph. Now writing the change: pending invitations on the share table, the invitation endpoints, the migration and the email, followed by tests and the graph updates.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, "from datetime import UTC, datetime\n", "from datetime import UTC, datetime, timedelta\n")
sub(m, """# Database model, no ORM relationships""", """class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# How long an invitation can be accepted
INVITATION_LIFETIME = timedelta(days=14)


# Database model, no ORM relationships""")
sub(m, """    permission: SharePermission = Field(sa_type=String(4))
    created_at: datetime = Field(default_factory=get_datetime_utc)
""", """    permission: SharePermission = Field(sa_type=String(4))
    created_at: datetime = Field(default_factory=get_datetime_utc)
    # NULL: accepted. Otherwise a pending invitation, lapsed once in the past
    expires_at: datetime | None = None
    # Who sent the invitation; NULL once that account is deleted
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )
""")
sub(m, """    email: EmailStr
    permission: SharePermission


class ItemSharesPublic""", """    email: EmailStr
    permission: SharePermission
    status: ShareStatus
    expires_at: datetime | None


class ItemSharesPublic""")
sub(m, """# Properties to return via API, id is always required
class ItemPublic""", """# An open invitation, as the invited person sees it
class InvitationPublic(SQLModel):
    item_id: uuid.UUID
    item_title: str
    permission: SharePermission
    invited_by: EmailStr
    expires_at: datetime


class InvitationsPublic(SQLModel):
    data: list[InvitationPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic""")

c = "app/crud.py"
sub(c, "from collections.abc import Sequence\nfrom typing import Any\n", "from collections.abc import Sequence\nfrom datetime import datetime\nfrom typing import Any\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, select, update\n",
 "from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, or_, select, update\n")
sub(c, "from app.models import (\n    Item,", "from app.models import (\n    INVITATION_LIFETIME,\n    Item,")
sub(c, """def get_item_access(*, session: Session, user: User, item: Item) -> ItemAccess | None:
    share = session.get(ItemShare, (item.id, user.id))
    return _item_access(user, item, share.permission if share else None)
""", """def is_accepted_share() -> ColumnElement[bool]:
    \"\"\"Only these shares give access.\"\"\"
    return col(ItemShare.expires_at).is_(None)


def is_open_invitation(now: datetime) -> ColumnElement[bool]:
    return col(ItemShare.expires_at) > now


def is_current_share(now: datetime) -> Co
... [13550 more characters]
````
<details><summary>result, 3790 chars</summary>

````
21 files left unchanged
All checks passed!
Success: no issues found in 21 source files
All checks passed!
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 5d0b7e2a9c41, Add invitations to itemshare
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
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/route
... [1290 more characters]
````
</details>

The export changed only `item_shared.html`. Next come the tests, including one that runs the migration on real rows in both directions.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit2.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))
f = "tests/api/routes/test_item_shares.py"
sub(f, """        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read""", """        "permission": "edit",
        "status": "pending",
        "expires_at": response.json()["expires_at"],
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    accept = client.post(
        f"{settings.API_V1_STR}/invitations/{item.id}/accept",
        headers=headers_for(client, db, recipient),
    )
    assert accept.status_code == 200
    read""")
sub(f, """    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
""", """    item, owner = make_item(db)
    recipient = make_user(db)
    item_id, user_id, owner_id = item.id, recipient.id, owner.id
""")
sub(f, """    def share(_: int) -> bool:""", """    def share(_: int) -> tuple[bool, datetime | None]:""")
sub(f, """                permission=SharePermission.edit,
            )

    with""", """                permission=SharePermission.edit,
                invited_by_id=owner_id,
            )

    with""")
sub(f, """    assert results.count(True) == 1
""", """    assert [is_new for is_new, _ in results].count(True) == 1
    assert len({expires_at for _, expires_at in results}) == 1
""")
sub(f, "from datetime import timedelta\n", "from datetime import datetime, timedelta\n")
sub(f, """            "permission": permission,
        }
        for user, permission in""", """            "permission": permission,
            "status": "accepted",
            "expires_at": None,
        }
        for user, permission in""")
sub(f, """f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'""", """f'{settings.PROJECT_NAME} - {shared_by} invited you to "{item.title}"'""")
sub(f, """        'shared "<b>Tea</b> & biscuits" with you'""", """        'invited you to "<b>Tea</b> & biscuits"'""")

pathlib.Path("tests/api/routes/test_invitations.py").write_text('''import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from threading import Barrier
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemShare, SharePermission, User, get_datetime_utc
from app.utils import generate_item_shared_email
from tests.api.routes.test_item_shares import (
    headers_for,
    make_item,
    make_user,
    share_body,
    shares_url,
)

API = settings.API_V1_STR
ITEMS = f"{API}/items"
INVITATIONS = f"{API}/invitations"
N
... [17080 more characters]
````
<details><summary>result, 2822 chars</summary>

````
UP017 [*] Use `datetime.UTC` alias
   --> tests/api/routes/test_invitations.py:171:13
    |
169 |     for entry in (*content["data"], *expected):
170 |         entry["expires_at"] = datetime.fromisoformat(entry["expires_at"]).astimezone(
171 |             timezone.utc
    |             ^^^^^^^^^^^^
172 |         )
173 |     assert content == {"data": expected, "count": 2}
    |
help: Convert to `datetime.UTC` alias
    |
3   | from concurrent.futures import ThreadPoolExecutor
    - from datetime import datetime, timedelta, timezone
4   + from datetime import datetime, timedelta, timezone, UTC
5   | from threading import Barrier
--------------------------------------------------------------------------------
170 |         entry["expires_at"] = datetime.fromisoformat(entry["expires_at"]).astimezone(
    -             timezone.utc
171 +             UTC
172 |         )
    |

UP017 [*] Use `datetime.UTC` alias
   --> tests/api/routes/test_invitations.py:413:70
    |
411 |     item, owner = make_item(db)
412 |     share = invite(client, db, item, owner, make_user(db))
413 |     expires = datetime.fromisoformat(share["expires_at"]).astimezone(timezone.utc)
    |                                                                      ^^^^^^^^^^^^
414 |     until = f"{expires.day} {expires:%B %Y, %H:%M} UTC"
    |
help: Convert to `datetime.UTC` alias
    |
3   | from concurrent.futures import ThreadPoolExecutor
    - from datetime import datetime, timedelta, timezone
4   + from datetime import datetime, timedelta, timezone, UTC
5   | from threading import Barrier
--------------------------------------------------------------------------------
412 |     share = invite(client, db, item, owner, make_user(db))
    -     expires = datetime.fromisoformat(share["expires_at"]).astimezone(timezone.utc)
413 +     expires = datetime.fromisoformat(share["expires_at"]).astimezone(UTC)
414 |     until = f"{expires.day} {expires:%B %Y, %H:%M} UTC"
    |

Found 2 errors.
[*] 2 fixable with `--fix`.
........................................................................ [ 58%]
....................................................                     [100%]
124 passed in 34.72s
No new upgrade operations detected.
 backend/app/api/main.py                      |   3 +-
 backend/app/api/routes/item_shares.py        |  70 ++++++++++------
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 121 +++++++++++++++++++++------
 backend/app/emai
... [322 more characters]
````
</details>

All 124 tests pass. I'll fix the two lint hits in the new test file, then break each rule on purpose to confirm a test notices.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff check --fix app tests/api/routes/test_invitations.py tests/scripts; ruff format app tests/api/routes/test_invitations.py tests/scripts
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
M = [
 ("app/crud.py","accepted = share is not None and share.expires_at is None","accepted = share is not None"),
 ("app/crud.py","        is_accepted_share(),\n    )","    )"),
 ("app/api/routes/items.py","        crud.is_accepted_share(),\n",""),
 ("app/crud.py","return col(ItemShare.expires_at) > now","return col(ItemShare.expires_at).is_not(None)"),
 ("app/crud.py","return or_(is_accepted_share(), is_open_invitation(now))","return or_(is_accepted_share(), col(ItemShare.expires_at).is_not(None))"),
 ("app/crud.py","where=col(ItemShare.expires_at) <= now,","where=col(ItemShare.expires_at).is_not(None),"),
 ("app/crud.py","where=col(ItemShare.expires_at) <= now,","where=col(ItemShare.expires_at) <= now - INVITATION_LIFETIME,"),
 ("app/models.py","timedelta(days=14)","timedelta(days=15)"),
 ("app/crud.py",".values(permission=permission)\n",".values(permission=permission, expires_at=now + INVITATION_LIFETIME)\n"),
 ("app/crud.py",".values(permission=permission)\n",".values(permission=permission, invited_by_id=invited_by_id)\n"),
 ("app/api/routes/item_shares.py","if is_new and expires_at and","if expires_at and"),
 ("app/api/routes/item_shares.py","if not share or lapsed:","if not share:"),
 ("app/api/routes/item_shares.py","        crud.is_current_share(get_datetime_utc()),\n",""),
 ("app/api/routes/invitations.py","        crud.is_open_invitation(get_datetime_utc()),\n",""),
 ("app/api/routes/invitations.py","col(ItemShare.user_id) == current_user.id,\n",""),
 ("app/api/routes/invitations.py","func.coalesce(col(inviter.email), col(owner.email))","col(owner.email)"),
 ("app/api/routes/invitations.py","func.coalesce(col(inviter.email), col(owner.email))","col(inviter.email)"),
 ("app/api/routes/invitations.py",".offset(skip)\n",""),
 ("app/api/routes/invitations.py",".order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))",".order_by(col(ItemShare.created_at))"),
 ("app/utils.py","expires = expires_at.astimezone(UTC)","expires = expires_at"),
 ("app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py","    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\n",""),
]
for f,o,n in M:
    p=pathlib.Path(f); s=p.read_text(); assert s.count(o)==1,(f,o,s.count(o))
    p.write_text(s.replace(o,n))
    try:
        r=subprocess.run("pytest -q -x -p no:warnings",shell=True,capture_output=True,text=True,timeout=300)
        fails=[l for l in r.stdout.splitlines() if l.startswith("FAILED")]
        print("SURVIVED" if r.returncode==0 else "killed", "|", o.strip()[:50], "->", n.strip()[:40], "|", fails[0][7:110] if fails else r.stdout[-200:] if r.returncode else "")
    finally:
        p.write_text(s)
EOF
python /tmp/mut.py; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1|tail -1; g
... [17 more characters]
````
<details><summary>result, 2746 chars</summary>

````
Found 3 errors (3 fixed, 0 remaining).
24 files left unchanged
killed | accepted = share is not None and share.expires_at  -> accepted = share is not None | tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]
SURVIVED | is_accepted_share(),
    ) -> ) | 
killed | crud.is_accepted_share(), ->  | tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]
killed | return col(ItemShare.expires_at) > now -> return col(ItemShare.expires_at).is_not( | tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
killed | return or_(is_accepted_share(), is_open_invitation -> return or_(is_accepted_share(), col(Item | tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner
killed | where=col(ItemShare.expires_at) <= now, -> where=col(ItemShare.expires_at).is_not(N | tests/api/routes/test_invitations.py::test_concurrent_reinvites_send_once
Traceback (most recent call last):
  File "/tmp/mut.py", line 29, in <module>
    r=subprocess.run("pytest -q -x -p no:warnings",shell=True,capture_output=True,text=True,timeout=300)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 557, in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1221, in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 2154, in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1268, in _check_timeout
    raise TimeoutExpired(
    ...<2 lines>...
            stderr=b''.join(stderr_seq) if stderr_seq else None)
subprocess.TimeoutExpired: Command 'pytest -q -x -p no:warnings' timed out after 300 seconds
INFO  [alembic.runtime.migration] Will assume transactional DDL.
No new upgrade operations detected.
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_ite
... [246 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git diff app/crud.py | grep -n "where=col"
cat >> tests/api/routes/test_invitations.py <<'EOF'


def test_item_accesses_ignore_pending_invitations(
    client: TestClient, db: Session
) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    invite(client, db, item, owner, recipient)
    db.expire_all()

    assert (
        crud.get_item_accesses(session=db, user=recipient, items=[item]) == {}
    )
EOF
ruff format tests/api/routes/test_invitations.py
python - <<'EOF'
s=open('/tmp/mut.py').read()
s=s.replace('for f,o,n in M:','import sys\nfor f,o,n in [M[1]]+M[7:]:').replace('timeout=300','timeout=90')
open('/tmp/mut2.py','w').write(s)
EOF
timeout 590 python /tmp/mut2.py; git diff --stat; alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1
````
<details><summary>result, 1981 chars</summary>

````
95:+                where=col(ItemShare.expires_at) <= now,
1 file reformatted
Traceback (most recent call last):
  File "/tmp/mut2.py", line 30, in <module>
    r=subprocess.run("pytest -q -x -p no:warnings",shell=True,capture_output=True,text=True,timeout=90)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 557, in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1221, in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 2154, in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1268, in _check_timeout
    raise TimeoutExpired(
    ...<2 lines>...
            stderr=b''.join(stderr_seq) if stderr_seq else None)
subprocess.TimeoutExpired: Command 'pytest -q -x -p no:warnings' timed out after 90 seconds
 backend/app/api/main.py                      |   3 +-
 backend/app/api/routes/item_shares.py        |  70 ++++++++++------
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 121 +++++++++++++++++++++------
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  33 +++++++-
 backend/app/utils.py                         |   7 +-
 backend/tests/api/routes/test_item_shares.py |  25 ++++--
 packages/react-email/emails/item_shared.tsx  |  17 ++--
 9 files changed, 213 insertions(+), 66 deletions(-)
No new upgrade operations detected.
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
s=open('/tmp/mut2.py').read()
s=s.replace('r=subprocess.run("pytest -q -x -p no:warnings",shell=True,capture_output=True,text=True,timeout=90)','r=subprocess.run("timeout -k 5 80 pytest -v -x -p no:warnings",shell=True,capture_output=True,text=True)\n        if r.returncode in (124,137): print("HUNG |",o.strip()[:50],"->",n.strip()[:40],"| last:",r.stdout.strip().splitlines()[-1][-150:],flush=True); continue')
s=s.replace('r.stdout[-200:] if r.returncode else "")','r.stdout[-200:] if r.returncode else "", flush=True)')
open('/tmp/mut3.py','w').write(s)
EOF
timeout 595 python -u /tmp/mut3.py; git diff --stat | tail -1; alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1
````
<details><summary>result, 1173 chars</summary>

````
HUNG | is_accepted_share(),
    ) -> ) | last: tests/api/routes/test_invitations.py::test_item_accesses_ignore_pending_invitations FAILED [ 16%]
HUNG | timedelta(days=14) -> timedelta(days=15) | last: tests/api/routes/test_invitations.py::test_decline_invitation FAILED     [  6%]
HUNG | .values(permission=permission) -> .values(permission=permission, expires_a | last: tests/api/routes/test_invitations.py::test_sharing_again_while_pending FAILED [ 12%]
HUNG | .values(permission=permission) -> .values(permission=permission, invited_b | last: tests/api/routes/test_invitations.py::test_sharing_again_while_pending FAILED [ 12%]
HUNG | if is_new and expires_at and -> if expires_at and | last: tests/api/routes/test_invitations.py::test_sharing_again_while_pending FAILED [ 12%]
HUNG | if not share or lapsed: -> if not share: | last: tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner FAILED [ 10%]
HUNG | crud.is_current_share(get_datetime_utc()), ->  | last: tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner FAILED [ 10%]
 9 files changed, 213 insertions(+), 66 deletions(-)
No new upgrade operations detected.
````
</details>

Every one of those mutations did make its test fail, but pytest then hung instead of exiting. A test suite that hangs on failure is worth understanding, so I'll look into it.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/timedelta(days=14)/timedelta(days=15)/' app/models.py; (timeout 60 pytest -x -q -p no:warnings -o faulthandler_timeout=30 > /tmp/hang.log 2>&1 &); sleep 40; python -c "
from sqlalchemy import text; from app.core.db import engine
for r in engine.connect().execute(text(\"select pid,state,wait_event_type,wait_event,left(query,150) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()\")): print(tuple(r))" 2>&1 | grep -v Warn | grep "^("; grep -n "File\|Timeout\|passed\|failed" /tmp/hang.log | grep -v site-packages/_pytest | tail -30; sleep 22; sed -i 's/timedelta(days=15)/timedelta(days=14)/' app/models.py; git diff app/models.py | grep days
````
<details><summary>result, 1273 chars</summary>

````
(19716, 'idle in transaction', 'Client', 'ClientRead', 'SELECT "user".email AS user_email, "user".is_active AS user_is_active, "user".is_superuser AS user_is_superuser, "user".full_name AS user_full_name, "')
(19922, 'idle in transaction', 'Client', 'ClientRead', 'UPDATE itemshare SET permission=$1::VARCHAR WHERE itemshare.item_id = $2::UUID AND itemshare.user_id = $3::UUID AND (itemshare.expires_at IS NULL OR i')
(2266, 'idle', 'Client', 'ClientRead', 'ROLLBACK')
(8579, 'idle', 'Client', 'ClientRead', 'COMMIT')
(8575, 'idle', 'Client', 'ClientRead', 'COMMIT')
(8578, 'active', 'Lock', 'transactionid', 'DELETE FROM item')
(8577, 'idle', 'Client', 'ClientRead', 'COMMIT')
(24502, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(14896, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(20819, 'active', 'Lock', 'transactionid', 'DELETE FROM item')
(11808, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(12562, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(10122, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(20899, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(5094, 'active', 'Lock', 'tuple', 'DELETE FROM item')
(18884, 'idle', 'Client', 'ClientRead', 'ROLLBACK')
(19031, 'active', 'Lock', 'tuple', 'DELETE FROM item')
+INVITATION_LIFETIME = timedelta(days=14)
````
</details>

The database shows many stuck `DELETE FROM item` sessions. They look like leftovers from my killed mutation runs, so I'll check for orphaned pytest processes.


**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ps -eo pid,ppid,etimes,args | grep -E "pytest|alembic|mut" | grep -v grep
````
<details><summary>result, 293 chars</summary>

````
  69019       1    1078 /work/full-stack-fastapi-template/.venv/bin/python /work/full-stack-fastapi-template/.venv/bin/pytest -q -x -p no:warnings
  74758       1     768 /work/full-stack-fastapi-template/.venv/bin/python /work/full-stack-fastapi-template/.venv/bin/pytest -q -x -p no:warnings
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; kill 69019 74758; sleep 2
python - <<'EOF'
s=open('/tmp/mut.py').read()
s=s.replace('r=subprocess.run("pytest -q -x -p no:warnings",shell=True,capture_output=True,text=True,timeout=300)','''r=subprocess.run(["timeout","-s","KILL","90","pytest","-q","-x","-p","no:warnings"],capture_output=True,text=True)''')
s=s.replace('r.stdout[-200:] if r.returncode else "")','("rc=%s" % r.returncode) if r.returncode else "", flush=True)')
open('/tmp/mut4.py','w').write(s)
EOF
timeout 595 python -u /tmp/mut4.py; git diff --stat | tail -1; alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1; ps -eo args | grep -c "[b]in/pytest"; pytest -q -p no:warnings 2>&1 | tail -3
````
<details><summary>result, 2586 chars</summary>

````
killed | accepted = share is not None and share.expires_at  -> accepted = share is not None | tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]
killed | is_accepted_share(),
    ) -> ) | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | crud.is_accepted_share(), ->  | tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]
killed | return col(ItemShare.expires_at) > now -> return col(ItemShare.expires_at).is_not( | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | return or_(is_accepted_share(), is_open_invitation -> return or_(is_accepted_share(), col(Item | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | where=col(ItemShare.expires_at) <= now, -> where=col(ItemShare.expires_at).is_not(N | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | where=col(ItemShare.expires_at) <= now, -> where=col(ItemShare.expires_at) <= now - | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | timedelta(days=14) -> timedelta(days=15) | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | .values(permission=permission) -> .values(permission=permission, expires_a | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | .values(permission=permission) -> .values(permission=permission, invited_b | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | if is_new and expires_at and -> if expires_at and | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | if not share or lapsed: -> if not share: | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | crud.is_current_share(get_datetime_utc()), ->  | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
Traceback (most recent call last):
  File "/tmp/mut4.py", line 26, in <module>
    p=pathlib.Path(f); s=p.read_text(); assert s.count(o)==1,(f,o,s.count(o))
                                               ^^^^^^^^^^^^^
AssertionError: ('app/api/routes/invitations.py', '        crud.is_open_invitation(get_datetime_utc()),\n', 0)
 9 files changed, 213 insertions(+), 66 deletions(-)
No new upgrade operations detected.
0
FAILED tests/api/routes/test_invitations.py::test_lapsed_invitation_cannot_be_answered[accept]
FAILED tests/api/routes/test_invitations
... [86 more characters]
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("app/api/routes/invitations.py"); s=p.read_text()
old="        col(ItemShare.user_id) == current_user.id,\n    ]"
assert s.count(old)==1
p.write_text(s.replace(old,"        col(ItemShare.user_id) == current_user.id,\n        crud.is_open_invitation(get_datetime_utc()),\n    ]"))
ns={}
src=open('/tmp/mut.py').read(); exec(src[:src.index("for f,o,n in M:")],ns)
for f,o,n in ns["M"]:
    c=pathlib.Path(f).read_text().count(o); print(c, f, repr(o[:50]))
EOF
ruff format app --check; pytest -q -p no:warnings 2>&1 | tail -3
````
<details><summary>result, 1606 chars</summary>

````
1 app/crud.py 'accepted = share is not None and share.expires_at '
1 app/crud.py '        is_accepted_share(),\n    )'
1 app/api/routes/items.py '        crud.is_accepted_share(),\n'
1 app/crud.py 'return col(ItemShare.expires_at) > now'
1 app/crud.py 'return or_(is_accepted_share(), is_open_invitation'
1 app/crud.py 'where=col(ItemShare.expires_at) <= now,'
1 app/crud.py 'where=col(ItemShare.expires_at) <= now,'
1 app/models.py 'timedelta(days=14)'
1 app/crud.py '.values(permission=permission)\n'
1 app/crud.py '.values(permission=permission)\n'
1 app/api/routes/item_shares.py 'if is_new and expires_at and'
1 app/api/routes/item_shares.py 'if not share or lapsed:'
1 app/api/routes/item_shares.py '        crud.is_current_share(get_datetime_utc()),'
1 app/api/routes/invitations.py '        crud.is_open_invitation(get_datetime_utc()'
1 app/api/routes/invitations.py 'col(ItemShare.user_id) == current_user.id,\n'
1 app/api/routes/invitations.py 'func.coalesce(col(inviter.email), col(owner.email)'
1 app/api/routes/invitations.py 'func.coalesce(col(inviter.email), col(owner.email)'
1 app/api/routes/invitations.py '.offset(skip)\n'
1 app/api/routes/invitations.py '.order_by(col(ItemShare.created_at).desc(), col(It'
1 app/utils.py 'expires = expires_at.astimezone(UTC)'
1 app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py "    op.execute('DELETE FROM itemshare WHERE expire"
21 files already formatted
........................................................................ [ 57%]
.....................................................                    [100%]
125 passed in 56.71s
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/"90","pytest"/"150","pytest"/' /tmp/mut4.py; python -u /tmp/mut4.py > /tmp/mut.log 2>&1
````
<details><summary>result, 430 chars</summary>

````
Command running in background with ID: b9t3hs36n. Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/a5cbb798-3780-44b1-afbf-1a1c2a63d93e/tasks/b9t3hs36n.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/graph.py <<'EOF'
import json, pathlib, subprocess, glob
def path(i): return pathlib.Path(glob.glob(f"specgraph/nodes/*/{i}.json")[0])
def load(i): return json.loads(path(i).read_text())
def save(i,d): path(i).write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def u(*a): subprocess.run(["ursus",*a],check=True)
def rep(i, field, old, new):
    d=load(i)
    if field=="constraints":
        assert sum(old in c for c in d[field])==1,(i,old)
        d[field]=[c.replace(old,new) for c in d[field]]
    else:
        assert old in d[field],(i,old); d[field]=d[field].replace(old,new)
    save(i,d)
def setf(i,**k):
    d=load(i); d.update(k); save(i,d)
def add_c(i,*c):
    d=load(i); d.setdefault("constraints",[]).extend(c); save(i,d)
def add_v(i,cmd,*asserts):
    d=load(i); d["verification"].append({"command":cmd,"asserts":list(asserts)}); save(i,d)
def pt(*names, f="test_invitations.py"):
    return "cd backend && pytest " + " ".join(f"tests/api/routes/{f}::{n}" for n in names)

# new feature and nodes
u("new","feature","SHARE-INVITE","--title","Invitations","--description","Sharing is an invitation: the invited person lists, accepts or declines it under /invitations.","--parent","SHARE")
u("new","domain","DOM-INVITE","--title","Share invitation lifecycle","--statement",
 "A new share is a `pending` invitation and becomes `accepted` only when the invited person accepts it; only an accepted share gives access or makes the item appear in a list (DOM-ACCESS). A pending invitation can be accepted for 14 days from when it was sent. After that it has lapsed and is treated as if it had never been sent: it is listed nowhere, cannot be answered or withdrawn, and the same person can be invited again with a new 14 days. A declined or withdrawn invitation leaves nothing behind. Changing the permission of an accepted share needs no new consent.",
 "--verification", pt("test_pending_invitation_gives_no_access","test_lapsed_invitation_cannot_be_answered","test_lapsed_invitation_is_gone_for_owner","test_lapsed_invitation_can_be_sent_again","test_changing_accepted_permission_needs_no_consent"))
u("link","DOM-INVITE","constrains","SHARE")

def beh(i,title,expectation,cmd,asserts,constraints=(),deps=("DM-SHARE",),parent="SHARE-INVITE"):
    a=[x for s in asserts for x in ("--assert",s)]
    u("new","behavior",i,"--title",title,"--expectation",expectation,"--verification",cmd,*a,"--parent",parent)
    if constraints: add_c(i,*constraints)
    for dep in deps: u("link",i,"depends_on",dep)

beh("INVITE-01","Invited person lists open invitations",
 "When a user calls GET /invitations/, they get {data, count} with one {item_id, item_title, permission, invited_by, expires_at} for each pending invitation to them that has not lapsed.",
 pt("test_read_invitations","test_invited_by_falls_back_to_owner"),
 ["only the caller's open invitations: none that are accepted, lapsed or for someone else","invited_by is the sender's emai
... [11721 more characters]
````
<details><summary>result, 8660 chars</summary>

````
created nodes/features/SHARE-INVITE.json
created nodes/domains/DOM-INVITE.json
linked
created nodes/behaviors/INVITE-01.json
linked
created nodes/behaviors/INVITE-02.json
linked
created nodes/behaviors/INVITE-03.json
linked
created nodes/behaviors/INVITE-04.json
linked
created nodes/behaviors/DATA-03.json
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 35 node(s))
== DOM-INVITE: constrained	SHARE	0	Share items with other users constrained	SHARE-DATA	0	Share storage constrained	SHARE-ITEMS	0	Item endpoints for shared users constrained	SHARE-MANAGE	0	Share management endpoints constrained	SHARE-MAIL	0	Invitation email constrained	DM-SHARE	0	ItemShare table constrained	DATA-01	0	Migration adds the share table and is reversible constrained	DATA-02	0	Shares disappear with the item or either account constrained	ITEM-01	0	Shared users can read the item constrained	ITEM-02	0	Edit permission allows changing the item constrained	ITEM-03	0	Shared users cannot delete the item constrained	ITEM-04	0	Every returned item says what the caller may do constrained	ITEM-05	0	Listing without scope is unchanged constrained	ITEM-06	0	scope=shared lists items others shared with me constrained	ITEM-07	0	scope=all lists own and shared items together constrained	MANAGE-01	0	Owner shares an item by email constrained	MANAGE-02	0	Sharing again changes the permission constrained	MANAGE-03	0	Sharing with the owner or an unknown person is refused constrained	MANAGE-04	0	List an item's shares constrained	MANAGE-05	0	Owner ends a share constrained	MANAGE-06	0	Recipients can remove themselves constrained	MANAGE-07	0	Others cannot manage shares constrained	MAIL-01	0	Each invitation emails the invited person constrained	MAIL-02	0	A mail problem never fails sharing constrained	SHARE-INVITE	0	Invitations constrained	INVITE-01	0	Invited person lists open invitations constrained	INVITE-02	0	Accepting an invitation gives access constrained	INVITE-03	0	Declining removes the invitation constrained	INVITE-04	0	Answering without an open invitation is 404 constrained	DATA-03	0	Migration keeps existing shares accepted 
== DOM-ACCESS: constrained	SHARE	0	Share items with other users constrained	SHARE-DATA	0	Share storage constrained	SHARE-ITEMS	0	Item endpoints for shared users constrained	SHARE-MANAGE	0	Share management endpoints constrained	SHARE-MAIL	0	Invitation email constrained	DM-SHARE	0	ItemShare table constrained	DATA-01	0	Migration adds the s
... [6160 more characters]
````
</details>

**27. Bash** 
````
cd /work/full-stack-fastapi-template; mv specgraph/nodes/domains/DOM-INVITE.json specgraph/nodes/domain/ && rmdir specgraph/nodes/domains && sed -i 's#nodes/domains/#nodes/domain/#' specgraph/graph.json && ursus fmt; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **ursus new, directory for domain nodes** (minor): `ursus new domain DOM-INVITE` created `nodes/domains/`, although the existing domain node is in `nodes/domain/`. Expected it to follow the graph's layout. Moved the file and edited the path in `graph.json` by hand.
- **Frontend cannot answer invitations** (major, for the owner): the request and POL-BACKEND keep the work in `backend/`, so there is no accept/decline screen. The email asks people to sign in and accept, which they can only do through the API until a screen exists. Built backend only.
- **POL-BACKEND "existing tests keep passing unchanged"** (minor): the new behaviour contradicts some existing sharing tests (response fields, email subject, access right after sharing). Changed those assertions and reworded the policy.
- **Mutation check, my own script** (minor, cost time): its timeout killed only the shell, so looping pytest processes survived, held row locks and made later runs hang at teardown; a second wrapper timeout then left one source mutation unrestored. Found it through the full test run and `pg_stat_activity`, restored the line, reran with the timeout on pytest itself.
EOF
sleep 240; cat /tmp/mut.log
````
<details><summary>result, 1539 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
killed | accepted = share is not None and share.expires_at  -> accepted = share is not None | tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]
killed | is_accepted_share(),
    ) -> ) | tests/api/routes/test_invitations.py::test_item_accesses_ignore_pending_invitations
killed | crud.is_accepted_share(), ->  | tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]
killed | return col(ItemShare.expires_at) > now -> return col(ItemShare.expires_at).is_not( | tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
killed | return or_(is_accepted_share(), is_open_invitation -> return or_(is_accepted_share(), col(Item | tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner
killed | where=col(ItemShare.expires_at) <= now, -> where=col(ItemShare.expires_at).is_not(N | tests/api/routes/test_invitations.py::test_concurrent_reinvites_send_once
killed | where=col(ItemShare.expires_at) <= now, -> where=col(ItemShare.expires_at) <= now - | rc=-9
killed | timedelta(days=14) -> timedelta(days=15) | tests/api/routes/test_invitations.py::test_decline_invitation - assert...
killed | .values(permission=permission) -> .values(permission=permission, expires_a | tests/api/routes/test_invitations.py::test_sharing_again_while_pending
killed | .values(permission=permission) -> .values(permission=permission, invited_b | tests/api/routes/test_invitations.py::test_sharing_again_while_pending
````
</details>

**28. Bash** 
````
sleep 420; cat /tmp/mut.log | tail -12; ps -eo args | grep -c "[m]ut4.py"
````
<details><summary>result, 1731 chars</summary>

````
killed | .values(permission=permission) -> .values(permission=permission, invited_b | tests/api/routes/test_invitations.py::test_sharing_again_while_pending
killed | if is_new and expires_at and -> if expires_at and | tests/api/routes/test_invitations.py::test_sharing_again_while_pending
killed | if not share or lapsed: -> if not share: | tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner
killed | crud.is_current_share(get_datetime_utc()), ->  | tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner
killed | crud.is_open_invitation(get_datetime_utc()), ->  | tests/api/routes/test_invitations.py::test_read_invitations - pydantic...
killed | col(ItemShare.user_id) == current_user.id, ->  | tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
killed | func.coalesce(col(inviter.email), col(owner.email) -> col(owner.email) | tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
killed | func.coalesce(col(inviter.email), col(owner.email) -> col(inviter.email) | tests/api/routes/test_invitations.py::test_invited_by_falls_back_to_owner
killed | .offset(skip) ->  | tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
killed | .order_by(col(ItemShare.created_at).desc(), col(It -> .order_by(col(ItemShare.created_at)) | tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
killed | expires = expires_at.astimezone(UTC) -> expires = expires_at | tests/api/routes/test_invitations.py::test_invitation_email_date_is_utc
killed | op.execute('DELETE FROM itemshare WHERE expires_at ->  | tests/scripts/test_invitation_migration.py::test_existing_shares_stay_accepted_and_downgrade_drops_pend
0
````
</details>

**29. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json,glob,subprocess
cmds={}
for f in glob.glob("specgraph/nodes/*/*.json"):
    d=json.load(open(f))
    for v in d.get("verification",[]):
        if isinstance(v,dict) and "command" in v:
            c=v["command"]
            if v.get("cwd"): c=f"cd {v['cwd']} && {c}"
            cmds.setdefault(c,[]).append(d["id"])
bad=0
for c,ids in cmds.items():
    r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=400)
    if r.returncode: bad+=1; print("FAIL",ids,r.stdout[-1500:],r.stderr[-1500:])
print(len(cmds),"commands,",bad,"failed")
EOF
cd backend; bash scripts/lint.sh 2>&1 | tail -6; pytest -q -p no:warnings 2>&1 | tail -3; alembic check 2>&1 | tail -1; cd ..; which typos pre-commit; ls .git/hooks | grep -v sample; git status --short; grep -c "" /work/handoff/worklog.md
````
<details><summary>result, 2006 chars</summary>

````
36 commands, 0 failed
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
21 files already formatted
........................................................................ [ 57%]
.....................................................                    [100%]
125 passed in 44.20s
No new upgrade operations detected.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_shares.py
 M packages/react-email/emails/item_shared.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/ITEM-01.json
 M specgraph/nodes/behaviors/ITEM-02.json
 M specgraph/nodes/behaviors/ITEM-06.json
 M specgraph/nodes/behaviors/ITEM-07.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/behaviors/MANAGE-01.json
 M specgraph/nodes/behaviors/MANAGE-02.json
 M specgraph/nodes/behaviors/MANAGE-04.json
 M specgraph/nodes/behaviors/MANAGE-05.json
 M specgraph/nodes/behaviors/MANAGE-06.json
 M specgraph/nodes/behaviors/MANAGE-07.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/SHARE-DATA.json
 M specgraph/nodes/features/SHARE-MAIL.json
 M specgraph/nodes/features/SHARE.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py
?? backend/app/api/routes/invitations.py
?? backend/tests/api/routes/test_invitations.py
?? backend/tests/scripts/test_invitation_migration.py
?? specgraph/nodes/behaviors/DATA-03.json
?? specgraph/nodes/behaviors/INVITE-01.json
?? specgraph/nodes/behaviors/INVITE-02.json
?? specgraph/nodes/behaviors/INVITE-03.json
?? specgraph/nodes/behaviors/INVITE-04.json
?? specgraph/nodes/domain/DOM-INVITE.json
?? specgraph/nodes/features/SHARE-INVITE.json
6
````
</details>

**30. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A backend packages specgraph && git commit -q -F - <<'EOF'
Make sharing an invitation that has to be accepted

Sharing an item now creates a pending invitation that lapses after 14 days.
The invited person lists, accepts or declines it under /invitations and has
no access until they accept. Existing shares stay accepted.

The frontend has no screen for answering invitations yet.

Open decisions:
- Downgrading the migration deletes pending invitations, rather than turning them into access (DATA-03)
- Sharing again while pending changes the permission only: same expiry, same sender, no email (MANAGE-02)
- invited_by falls back to the owner's email if the sender's account was deleted, rather than removing the invitation (INVITE-01)
- Every unanswerable accept/decline is 404 "Invitation not found", also for unknown items (INVITE-04)
- A pending invitee declines; DELETE on their own share stays 403 (MANAGE-06)
- A superuser keeps their superuser access to an item, but a pending invitation does not list it as shared (DOM-ACCESS, ITEM-06)
- The invitation list is paged with skip/limit, newest first (INVITE-01)
- The email states the deadline in UTC (MAIL-01)
EOF
git status --short; git log --oneline | head -2; ursus sync --code backend/app --code packages; ursus check --strict
````
<details><summary>result, 156 chars</summary>

````
7e6bf25 Make sharing an invitation that has to be accepted
1d2002e Initial commit
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

Sharing is now an invitation, committed as `7e6bf25`. One thing to act on before release: **the frontend has no screen for accepting or declining.** I kept to the backend, so the email asks people to sign in and answer, but they can only do that through the API for now.

**What's built**
- `POST` and `GET /items/{id}/shares` now return `status` and `expires_at`.
- New endpoints: `GET /invitations/`, `POST /invitations/{item_id}/accept` and `.../decline`.
- A pending invitation gives no access and keeps the item out of every list. It lapses after 14 days.
- The email now says it is an invitation and until when it can be accepted.
- A migration keeps all existing shares accepted.
- The spec graph is updated in the same commit.

**What I decided for you**
- **Sharing again while an invitation is pending:** it changes the offered permission only. The deadline and sender stay the same, and no second email goes out.
- **Rolling back the migration:** pending invitations are deleted. Otherwise the old code would treat them as granted access.
- **Deleted sender account:** `invited_by` shows the item owner's email instead.
- **Failed accept or decline:** always 404 `Invitation not found`, including for unknown items.
- **Pending invitee trying to delete their own share:** 403. They use decline instead.
- **Superusers:** they keep their normal access to every item, but a pending invitation doesn't list it as shared with them.
- **Invitation list and email:** the list is paged with `skip`/`limit`, newest first. The email gives the deadline in UTC.

I also changed some existing sharing tests, which asserted the old behaviour, and reworded the policy that said they must stay unchanged.

**Checks**
- `pytest`: 125 passed.
- `mypy`, `ty`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences.
- All 36 verification commands in the graph pass.
- `ursus check --strict` and `ursus sync`: ok.
- I broke each new rule on purpose in 21 ways, and the tests caught every one. One showed up as a hang rather than a failure.

The work log is in `/work/handoff/worklog.md`.
