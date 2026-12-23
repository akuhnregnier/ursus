# 1 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 12615 chars</summary>

````
b56c85c Add an archive for items
04347d2 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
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
fastapi
library-skills
sqlmodel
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
behaviors
data-models
decisions
domain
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
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the pers
... [10115 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (53.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/35eb17bb-76fe-42f7-b491-c8a96745bea8/tool-results/bmyrl7p4b.txt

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

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png$'; ursus --help
````
<details><summary>result, 4007 chars</summary>

````
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/737872b7e537_add_itemevent_table.py
app/alembic/versions/8e807ca2512d_add_archived_at_to_item.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_history.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
app/initial_data.py
app/main.py
app/models.py
app/utils.py
pyproject.toml
scripts/format.sh
scripts/lint.sh
scripts/prestart.sh
scripts/test.sh
scripts/tests-start.sh
tests/__init__.py
tests/api/__init__.py
tests/api/routes/__init__.py
tests/api/routes/test_item_archive.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_users.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Nodes that contain every TERM (case-insensitive substring) in id, title, text, constraints, verification or metadata. Prints `ID<TAB>title`. Quote a phrase
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature, which becomes the graph's root: the product, or the part of it that the graph describes

... [1507 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in features/* policies/* domain/* decisions/* data-models/*; do echo "=== $f"; cat $f; done; ls behaviors contracts 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
=== features/APP.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Items application",
  "description": "The product: people keep items and share them with each other. The HTTP API is in backend/.",
  "links": {
    "contains": [
      "SHARE",
      "HISTORY",
      "NAMES",
      "ARCHIVE"
    ]
  }
}
=== features/ARCHIVE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ARCHIVE",
  "type": "feature",
  "title": "Archive",
  "description": "People put items away instead of deleting them. POST /items/{id}/archive and /restore, GET /items/?archived=true.",
  "links": {
    "contains": [
      "DM-ARCHIVE",
      "ARCH-01",
      "ARCH-02",
      "ARCH-03"
    ]
  }
}
=== features/HISTORY.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HISTORY",
  "type": "feature",
  "title": "Item history",
  "description": "What happened to an item: who did what to it, or to who can reach it, and when. GET /api/v1/items/{id}/history.",
  "links": {
    "contains": [
      "DM-HISTORY",
      "HIST-05",
      "HIST-01",
      "HIST-02",
      "HIST-03",
      "HIST-04",
      "HIST-06"
    ]
  }
}
=== features/NAMES.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "NAMES",
  "type": "feature",
  "title": "Names instead of addresses",
  "description": "What people see of each other.",
  "links": {
    "contains": [
      "NAME-01"
    ]
  }
}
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

... [7539 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes/behaviors; for f in *; do echo "=== $f"; cat $f; done
````
<details><summary>result, 29625 chars</summary>

````
=== ARCH-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ARCH-01",
  "type": "behavior",
  "title": "Archive and restore an item",
  "expectation": "When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, they get 200 with the item, archived_at set to the time of archiving or null again. Archiving something archived (archived_at keeps its first value) or restoring something that is not changes nothing and is no error. Anyone else gets 403, an unknown item 404.",
  "constraints": [
    "Both lock the item row before looking at archived_at, so that requests at the same time record one event.",
    "Each actual change adds one history event by the caller: archived or restored."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore cd backend && pytest tests/api/routes/test_item_archive.py::test_only_owner_and_superuser_archive_and_restore cd backend && pytest tests/api/routes/test_item_archive.py::test_waiting_for_the_same_archive_change_records_nothing",
      "asserts": [
        "owner and superuser get the item; archived_at is the time of archiving, then null",
        "repeating either changes nothing and records nothing, also when concurrent",
        "view, edit and stranger 403; unknown item 404; nothing changes",
        "one archived or restored event by the caller"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-ARCHIVE"
    ]
  }
}
=== ARCH-02.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ARCH-02",
  "type": "behavior",
  "title": "Lists hold either the archive or the rest",
  "expectation": "When GET /items/ is called with archived=true, data and count hold only the archived items among those the same call would otherwise cover, for every scope and without; without it (or with false) they hold only the items that are not archived.",
  "constraints": [
    "Decision: the archive is ordered and paged like the other lists (created_at desc, id desc; not by archived_at)."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_only_listed_on_request",
      "asserts": [
        "no scope, shared and all, for a normal user and a superuser: data, order, count and paging"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-ARCHIVE"
    ]
  }
}
=== ARCH-03.json
{
  "$schema": "h
... [27125 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat domain/* decisions/DEC-ACCESS.json policies/*; ls decisions policies domain contracts 2>/dev/null
````
<details><summary>result (error), 10469 chars</summary>

````
Exit code 2
{
  "id": "DOM-ACCESS",
  "type": "domain",
  "title": "Item access levels",
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and manage shares. edit may read and change the title and description (POL-CONTENT). view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py",
      "cwd": "backend"
    }
  ],
  "links": {
    "constrains": [
      "SHARE",
      "HISTORY",
      "ARCHIVE"
    ]
  }
}
{
  "id": "DEC-ACCESS",
  "type": "decision",
  "title": "One function decides item access",
  "category": "architecture",
  "statement": "Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.",
  "verification": [
    {
      "kind": "observation",
      "description": "app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."
    }
  ],
  "metadata": {
    "rationale": "Permission checks are currently repeated inline in three item routes; adding two more levels and three share routes would let them drift apart."
  },
  "links": {
    "constrains": [
      "SHARE-ITEMS",
      "SHARE-MANAGE",
      "HISTORY",
      "ARCHIVE"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ARCHIVED",
  "type": "policy",
  "title": "What is archived is out of the way and f
... [7969 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py api/deps.py
````
<details><summary>result, 16974 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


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
class UserPublic(SQLModel):
    # Null for everyone but the account itself
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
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


# Pr
... [14474 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares,item_history,users,login,utils,private}.py app/api/main.py; cat app/utils.py
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/35eb17bb-76fe-42f7-b491-c8a96745bea8/tool-results/b9ibyc48f.txt

Preview (first 2KB):
import uuid
from typing import Any, Literal

from fastapi import APIRouter, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import Session, col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


def _set_archived(
    session: Session, current_user: User, id: uuid.UUID, *, archived: bool
) -> ItemPublic:
    item = crud.get_item_for_change(session=session, item_id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    crud.set_item_archived(
        session=session, item=item, archived=archived, actor_id=current_user.id
    )
    return to_public(item, access)


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you.

    `archived=true` returns the archived items instead of the others.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/item_shares.py api/routes/users.py
````
<details><summary>result, 12960 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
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
    session: SessionDep,
    current_user: User,
    id: uuid.UUID,
    *,
    for_change: bool = False,
) -> tuple[Item, ItemAccess | None]:
    if for_change:
        item = crud.get_item_for_change(session=session, item_id=id)
    else:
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
    item, access = get_item_and_access(session, current_user, id, for_change=True)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    ensure_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=4
... [10460 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{item_history,login,utils,private}.py api/main.py utils.py; cat email-templates/item_shared.html; ls ../../packages/react-email ../../packages/react-email/emails; cat ../../packages/react-email/emails/item_shared.tsx ../../packages/react-email/package.json; which bun
````
<details><summary>result, 21091 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, LimitQuery, SessionDep, SkipQuery
from app.models import Item, ItemEvent, ItemEventPublic, ItemEventsPublic, User

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/{id}/history", response_model=ItemEventsPublic)
def read_item_history(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: SkipQuery = 0,
    limit: LimitQuery = 100,
) -> Any:
    """
    Retrieve what happened to an item, newest first.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not crud.get_item_access(session=session, user=current_user, item=item):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    count_statement = (
        select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)
    )
    count = session.exec(count_statement).one()
    statement = (
        select(ItemEvent, User)
        .join(User, col(User.id) == col(ItemEvent.actor_id), isouter=True)
        .where(ItemEvent.item_id == id)
        .order_by(col(ItemEvent.at).desc(), col(ItemEvent.id).desc())
        .offset(skip)
        .limit(limit)
    )
    events = [
        ItemEventPublic(action=event.action, by=crud.display_name(user), at=event.at)
        for event, user in session.exec(statement).all()
    ]
    return ItemEventsPublic(data=events, count=count)
from datetime import timedelta
from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.security import OAuth2PasswordRequestForm

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core import security
from app.core.config import settings
from app.models import Message, NewPassword, Token, UserPublic, UserUpdate
from app.utils import (
    generate_password_reset_token,
    generate_reset_password_email,
    send_email,
    verify_password_reset_token,
)

router = APIRouter(tags=["login"])


@router.post("/login/access-token")
def login_access_token(
    session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Token:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    user = crud.authentic
... [18591 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat decisions/DEC-MAIL.json; cd ../../backend/tests; cat conftest.py utils/*.py; sed -n 1,80p api/routes/test_item_shares.py; grep -n "send_email\|def test" api/routes/test_item_shares.py | head -40; grep -rn "full_name\|UserPublic" api/routes/test_users.py | head
````
<details><summary>result, 10435 chars</summary>

````
{
  "id": "DEC-MAIL",
  "type": "decision",
  "title": "Share email is sent in the background and may fail silently",
  "category": "pattern",
  "statement": "After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share",
      "cwd": "backend"
    }
  ],
  "metadata": {
    "rationale": "A slow or broken mail server must not delay or fail sharing; send_email asserts configuration and rendering can raise, so both are guarded.",
    "rejected_alternatives": [
      {
        "title": "Send inline like create_user does",
        "reason": "An exception or a slow SMTP server would fail or stall the share request."
      },
      {
        "title": "Task queue with retries",
        "reason": "No queue exists in the project and delivery guarantees were not requested."
      }
    ]
  },
  "links": {
    "constrains": [
      "SHARE-MAIL"
    ]
  }
}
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
def normal
... [7935 more characters]
````
</details>

**12. Bash** 
````
cat /opt/ursus/docs/node-types.md /opt/ursus/docs/edge-types.md; cat /opt/ursus/docs/minimalism.md | head -80
````
<details><summary>result, 19868 chars</summary>

````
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
| `behavior` | - | R | - | R (array, 1+, no strings) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `s
... [17368 more characters]
````
</details>

I've read the graph and code, and I'm now designing comments around four existing rules they collide with (superuser access, history, "edit only touches content", archive freeze).


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; alembic heads; grep -n "server_default\|compare" app/alembic/env.py; cat app/alembic/versions/737872*.py; ls ../packages/react-email/ui ../node_modules/.bin/email ../packages/react-email/node_modules 2>&1 | head -20; cat ../packages/react-email/ui/Layout.tsx; sed -n '/def test_change_waiting/,+60p' tests/api/routes/test_item_archive.py; grep -rn "test-email\|test_email" tests
````
<details><summary>result, 6522 chars</summary>

````
8e807ca2512d (head)
51:        url=url, target_metadata=target_metadata, literal_binds=True, compare_type=True
76:            connection=connection, target_metadata=target_metadata, compare_type=True
"""Add itemevent table

Revision ID: 737872b7e537
Revises: c7da77eb8a43
Create Date: 2026-12-23 14:30:41.152846

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '737872b7e537'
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
    sa.Column('at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['actor_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemevent_actor_id'), 'itemevent', ['actor_id'], unique=False)
    op.create_index(op.f('ix_itemevent_item_id'), 'itemevent', ['item_id'], unique=False)
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_itemevent_item_id'), table_name='itemevent')
    op.drop_index(op.f('ix_itemevent_actor_id'), table_name='itemevent')
    op.drop_table('itemevent')
    # ### end Alembic commands ###
ls: cannot access '../node_modules/.bin/email': No such file or directory
ls: cannot access '../packages/react-email/node_modules': No such file or directory
../packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
import {
  Body,
  Column,
  Container,
  Head,
  Hr,
  Html,
  Preview,
  Row,
  Section,
  Text,
} from "@react-email/components"

type LayoutProps = React.PropsWithChildren & {
  title: string
  project_name: string
  preview?: string
}

export const Layout = ({
  project_name,
  title,
  preview,
  children,
}: LayoutProps) => {
  return (
    <Html lang="en" dir="ltr">
      <Head>
        <title>{title}</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      </Head>
      {preview ? <Preview>{preview}</Preview> : null}
      <Body style={bodyStyle}>
        <Container styl
... [4022 more characters]
````
</details>

Now the code.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

m = "app/models.py"
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr, field_validator\n")
sub(m, "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n",
    "from sqlalchemy import true\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    # May be left out, but not be null
    email_notifications: bool = True


class UpdatePassword""")
sub(m, """    items: list[Item] = Relationship""", """    # Off: no mails but those about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship""")
sub(m, """    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    id: uuid.UUID""", """    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    email_notifications: bool
    id: uuid.UUID""")
sub(m, """    restored = "restored"
""", """    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# Events that only the item's members may learn of
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
""")
sub(m, """# Properties to return via API, id is always required
class ItemPublic""", """class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account of the author is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(default_factory=get_datetime_utc)


class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def check_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Text must not be blank")
        # PostgreSQL cannot store it
        if "\\x00" in value:
            raise ValueError("Text must not contain null characters")
        return value


class ItemCommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name: str
    created_at: datetime
    mine: bool


class ItemCommentsPublic(SQLModel):
    data: list[ItemCommentPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic""")

c = "app/crud.py"
sub(c, "from sqlmodel import Session, col, delete, select, update\n",
    "f
... [12752 more characters]
````
<details><summary>result, 3154 chars</summary>

````
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemcomment'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_author_id' on '('author_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_item_id' on '('item_id',)'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.email_notifications'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/7be89e03582b_add_item_comments_and_email_.py ...  done
"""Add item comments and email notification setting

Revision ID: 7be89e03582b
Revises: 8e807ca2512d
Create Date: 2026-12-23 14:57:50.547160

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '7be89e03582b'
down_revision = '8e807ca2512d'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemcomment',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('author_id', sa.Uuid(), nullable=True),
    sa.Column('text', sqlmodel.sql.sqltypes.AutoString(length=2000), nullable=False),
    sa.Column('created_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=False),
    sa.ForeignKeyConstraint(['author_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemcomment_author_id'), 'itemcomment', ['author_id'], unique=False)
    op.create_index(op.f('ix_itemcomment_item_id'), 'itemcomment', ['item_id'], unique=False)
    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable=False))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('user', 'email_notifications')
    op.drop_index(op.f('ix_itemcomment_item_id'), table_name='itemcomment')
    op.drop_index(op.f('ix_itemcomment_author_id'), table_name='itemcomment')
    op.drop_table('itemcomment')
    # ### end Alembic commands ###
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 8e807ca2512d -> 7be89e03582b, Add item comments and email notification setting
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.aut
... [654 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; f=$(ls backend/app/alembic/versions/7be*); sed -i 's/sqlmodel.sql.sqltypes.UTCDateTime()/sa.DateTime(timezone=True)/' $f
(cd packages/react-email && timeout 200 bun run export 2>&1 | tail -8); git status --short; git diff --stat
````
<details><summary>result, 1609 chars</summary>

````
✔ Copying static files
email-templates
├── item_commented.html
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/item_history.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? backend/app/alembic/versions/7be89e03582b_add_item_comments_and_email_.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
 backend/app/api/main.py                      |  2 +
 backend/app/api/routes/item_history.py       | 19 +++++--
 backend/app/api/routes/item_shares.py        |  5 +-
 backend/app/api/routes/utils.py              | 12 +++--
 backend/app/crud.py                          | 77 +++++++++++++++++++++++++++-
 backend/app/email-templates/item_shared.html |  2 +-
 backend/app/email-templates/test_email.html  |  2 +-
 backend/app/models.py                        | 54 ++++++++++++++++++-
 backend/app/utils.py                         | 19 +++++++
 packages/react-email/emails/item_shared.tsx  |  1 +
 packages/react-email/emails/test_email.tsx   |  1 +
 packages/react-email/ui/Layout.tsx           |  8 +++
 12 files changed, 189 insertions(+), 13 deletions(-)
````
</details>

Templates exported cleanly, and the account mails are unchanged. Now the tests.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    return crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
            full_name=full_name,
            is_superuser=is_superuser,
        ),
    )


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session, owner: User, title: str = "Tea") -> Item:
    return crud.create_item(
        session=db, item_in=ItemCreate(title=title), owner_id=owner.id
    )


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def comment(
    client: TestClient, headers: dict[str, str], item: Item, text: str = "Hello"
) -> dict[str, Any]:
    r = client.post(
        f"{ITEMS}/{item.id}/comments", headers=headers, json={"text": text}
    )
    assert r.status_code == 201, r.text
    result: dict[str, Any] = r.json()
    return result


def texts(db: Session, item: Item) -> list[str]:
    db.expire_all()
    statement = select(ItemComment.text).where(ItemComment.item_id == item.id)
    return sorted(db.exec(statement).all())


def mailed(send_email: MagicMock) -> list[str]:
    return sorted(c.kwargs["email_to"] for c in send_email.call_args_list)


@pytest.mark.parametrize("permission", [None, *SharePermission])
def test_add_and_list_comment(
    client: TestClient, db: Session, permission: SharePermissi
... [20486 more characters]
````
<details><summary>result, 1839 chars</summary>

````
1 file reformatted, 23 files left unchanged
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_email_notifications.py: 4 warnings
tests/api/routes/test_item_archive.py: 27 warnings
tests/api/routes/test_item_comments.py: 28 warnings
tests/api/routes/test_item_history.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_email_notifications.py: 6 warnings
tests/api/routes/test_item_archive.py: 28 warnings
tests/api/routes/test_item_comments.py: 28 warnings
tests/api/routes/test_item_history.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 5 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
194 passed, 301 warnings in 108.10s (0:01:48)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
22 files already formatted
````
</details>

All 194 tests and the checks pass. Next, mutation checks: I'll break each stated property and confirm a test notices.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess
R="app/api/routes/"
M=[
(R+"item_comments.py","if not crud.is_item_member(session=session, user=current_user, item=item):","if not crud.get_item_access(session=session, user=current_user, item=item):"),
(R+"item_history.py","        filters.append(","        0 and filters.append("),
("app/crud.py","return user.id in (comment.author_id, item.owner_id)","return True"),
("app/crud.py","return user.id in (comment.author_id, item.owner_id)","return user.is_superuser or user.id in (comment.author_id, item.owner_id)"),
(R+"item_comments.py","    ensure_not_archived(item)\n\n","\n"),
(R+"item_comments.py","    ensure_not_archived(item)\n    comment =","    comment ="),
(R+"item_comments.py","id, for_change=True)\n    ensure_not_archived(item)\n\n","id)\n    ensure_not_archived(item)\n\n"),
(R+"item_comments.py","id, for_change=True)\n    ensure_not_archived(item)\n    comment","id)\n    ensure_not_archived(item)\n    comment"),
(R+"item_comments.py","comment.item_id != item.id","False"),
(R+"item_comments.py",".where(ItemComment.item_id == id)\n        .order_by",".where(True)\n        .order_by"),
(R+"item_comments.py","select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)","select(func.count()).select_from(ItemComment)"),
(R+"item_comments.py","col(ItemComment.created_at), col(ItemComment.id)","col(ItemComment.created_at).desc(), col(ItemComment.id)"),
(R+"item_comments.py","mine=comment.author_id == viewer_id","mine=True"),
(R+"item_comments.py","status_code=201","status_code=200"),
(R+"item_comments.py","limit: LimitQuery = 100","limit: int = 100"),
(R+"item_comments.py",'logger.exception("Could not send the comment email")','raise'),
(R+"item_comments.py","if settings.emails_enabled:","if True:"),
("app/crud.py","        col(User.id) != author_id,\n",""),
("app/crud.py","        col(User.is_active),\n",""),
("app/crud.py","        col(User.email_notifications),\n",""),
("app/crud.py","        col(ItemEvent.item_id) == item.id,\n",""),
("app/crud.py","        col(ItemEvent.action) == ItemAction.commented,\n",""),
("app/crud.py","and_(has_commented, has_share)","has_commented"),
("app/crud.py","and_(has_commented, has_share)","has_share"),
("app/crud.py","col(User.id) == item.owner_id, ",""),
(R+"item_shares.py","recipient_notified and share_public","share_public"),
(R+"item_shares.py"," and share_public.user_id != sharer_id",""),
(R+"utils.py","if user and not user.email_notifications:","if False:"),
("app/models.py","        if not value.strip():","        if not value:"),
("app/models.py","max_length=2000)\n\n    @field","max_length=2001)\n\n    @field"),
("app/models.py","    email_notifications: bool = True\n","    email_notifications: bool | None = None\n"),
]
for i,(f,a,b) in enumerate(M):
    s=open(f).read(); assert a in s,(i,a)
    open(f,"w").write(s.replace(a,b,1))
    try:
        r=subprocess.run("timeout 200 pytest -q -x -p
... [425 more characters]
````
<details><summary>result, 4175 chars</summary>

````
0 CAUGHT if not crud.is_item_member(session=session, user=current_use | es !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 13 passed in 9.49s

1 CAUGHT         filters.append( | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 16 passed in 12.21s

2 CAUGHT return user.id in (comment.author_id, item.owner_id) | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 15 passed in 10.04s

3 CAUGHT return user.id in (comment.author_id, item.owner_id) | es !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 15 passed in 7.59s

4 CAUGHT     ensure_not_archived(item)   | tests/api/routes/test_item_comments.py::test_archived_item
5 CAUGHT     ensure_not_archived(item)     comment = | tests/api/routes/test_item_comments.py::test_archived_item
6 CAUGHT id, for_change=True)     ensure_not_archived(item)   | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 22 passed in 11.71s

7 CAUGHT id, for_change=True)     ensure_not_archived(item)     comme | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 23 passed in 12.85s

8 CAUGHT comment.item_id != item.id | es !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 19 passed in 6.93s

9 CAUGHT .where(ItemComment.item_id == id)         .order_by | res !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 1 passed in 1.05s

10 CAUGHT select(func.count()).select_from(ItemComment).where(ItemComm | res !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 1 passed in 1.08s

11 CAUGHT col(ItemComment.created_at), col(ItemComment.id) | res !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 3 passed in 2.35s

12 CAUGHT mine=comment.author_id == viewer_id | res !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 3 passed in 2.55s

13 CAUGHT status_code=201 | er 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed in 0.57s

14 CAUGHT limit: LimitQuery = 100 | tests/api/routes/test_item_comments.py::test_list_limits
15 CAUGHT logger.exception("Could not send the comment email") | /api/routes/test_item_comments.py::test_comment_mail_failure
16 CAUGHT if settings.emails_enabled: | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 27 passed in 21.94s

17 CAUGHT         col(User.id) != author_id,  | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 25 passed in 17.71s

18 CAUGHT         col(User.is_active),  | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 25 passed in 18.96s

19 CAUGHT         col(User.email_notifications),  | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 25 passed in 20.81s

20 CAUGHT         col(ItemEvent.item_id) == item.id,  | s !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 25 passed in 19.62s

21 SURVIVED         col(ItemEvent.action) == ItemAction.commented,  | ...............                       
... [1675 more characters]
````
</details>

One mutation survived: if the recipient query drops the "action is commented" filter, someone who only *edited* the item would get comment mail. I'll add that case to the test.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p="tests/api/routes/test_item_comments.py"
s=open(p).read()
s=s.replace("""    comment(client, headers_for(client, db, silent), other_item)
""","""    comment(client, headers_for(client, db, silent), other_item)
    # Nor does doing something else to this item
    crud.record_item_event(
        session=db, item_id=item.id, actor_id=silent.id, action=ItemAction.changed
    )
    db.commit()
""")
s=s.replace("    Item,\n    ItemComment,\n","    Item,\n    ItemAction,\n    ItemComment,\n")
open(p,"w").write(s)
EOF
ruff format tests/api/routes/test_item_comments.py; ruff check tests
sed -i 's/        col(ItemEvent.action) == ItemAction.commented,/        True,/' app/crud.py; pytest -q -p no:warnings tests/api/routes/test_item_comments.py -k recipients 2>&1 | tail -3; git diff --stat app/crud.py; sed -i 's/^        True,$/        col(ItemEvent.action) == ItemAction.commented,/' app/crud.py; pytest -q -p no:warnings tests/api/routes/test_item_comments.py 2>&1 | tail -3; grep -n "ItemAction.commented" app/crud.py
````
<details><summary>result, 559 chars</summary>

````
1 file left unchanged
All checks passed!
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_comments.py::test_comment_mail_recipients
1 failed, 27 deselected in 2.76s
 backend/app/crud.py | 77 ++++++++++++++++++++++++++++++++++++++++++++++++++++-
 1 file changed, 76 insertions(+), 1 deletion(-)
............................                                             [100%]
28 passed in 16.85s
184:        action=ItemAction.commented,
215:        col(ItemEvent.action) == ItemAction.commented,
````
</details>

The survivor is now caught. I'll add a migration test for existing accounts, then update the graph.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat >> tests/api/routes/test_email_notifications.py <<'EOF'


def test_accounts_without_a_choice_have_notifications_on(db: Session) -> None:
    # As the rows that existed before the column: the database fills it in
    statement = text(
        'INSERT INTO "user" (id, email, hashed_password, is_active, is_superuser) '
        "VALUES (:id, :email, 'x', true, false) RETURNING email_notifications"
    )
    values = {"id": uuid.uuid4(), "email": random_email()}
    assert db.execute(statement, values).scalar_one() is True
    db.rollback()
EOF
sed -i 's/^import re$/import re\nimport uuid/; s/^from sqlmodel import Session$/from sqlalchemy import text\nfrom sqlmodel import Session/' tests/api/routes/test_email_notifications.py
ruff format tests/api/routes/test_email_notifications.py; ruff check tests
alembic downgrade 8e807ca2512d 2>&1|tail -1 && alembic upgrade head 2>&1|tail -1 && alembic check 2>&1|tail -1 && pytest -q -p no:warnings tests/api/routes/test_email_notifications.py 2>&1|tail -3
cd ../specgraph; cat > /tmp/graph.py <<'EOF'
import json,subprocess
def load(p): return json.load(open(p))
def save(p,d): json.dump(d,open(p,"w"),indent=2); open(p,"a").write("\n")
def edit(p,field,old,new):
    d=load(p); assert old in d[field],(p,old); d[field]=d[field].replace(old,new); save(p,d)
def ursus(*a):
    r=subprocess.run(["ursus",*a],capture_output=True,text=True)
    if r.returncode: raise SystemExit(f"{a}: {r.stdout}{r.stderr}")
def patch(id,dir,**kw):
    p=f"nodes/{dir}/{id}.json"; d=load(p)
    for k,v in kw.items(): d[k]=v
    save(p,d)
def check(cmd,*asserts): return [{"command":cmd,"asserts":list(asserts)}]
T="cd backend && pytest tests/api/routes/test_item_comments.py"
N="cd backend && pytest tests/api/routes/test_email_notifications.py"
def tests(base,*names): return base.split("pytest ")[0]+"pytest "+" ".join(base.split("pytest ")[1]+"::"+n for n in names)

def feature(id,title,desc):
    ursus("new","feature",id,"--title",title,"--description",desc,"--parent","APP")
def behavior(id,parent,title,expectation,cmd,asserts,constraints=(),deps=()):
    a=["new","behavior",id,"--title",title,"--expectation",expectation,"--parent",parent,"--verification",cmd]
    for x in asserts: a+=["--assert",x]
    for x in constraints: a+=["--constraint",x]
    for x in deps: a+=["--link","depends_on:"+x]
    ursus(*a)

feature("COMMENTS","Comments on items","People discuss an item at the item. GET and POST /api/v1/items/{id}/comments, DELETE /api/v1/items/{id}/comments/{comment_id}.")
feature("NOTIFY","Email notifications","Which mails people get, and how they switch them off.")

ursus("new","data_model","DM-COMMENT","--title","ItemComment table","--parent","COMMENTS",
 "--statement","Table model `ItemComment` (table `itemcomment`) in app/models.py: id UUID primary key; item_id FK item.id, ondelete CASCADE, indexed; author_id nullable FK user.id, ondelete SET NULL, indexed; text string of 2000; created_at, 
... [11543 more characters]
````
<details><summary>result, 1567 chars</summary>

````
1 file left unchanged
All checks passed!
INFO  [alembic.runtime.migration] Running downgrade 7be89e03582b -> 8e807ca2512d, Add item comments and email notification setting
INFO  [alembic.runtime.migration] Running upgrade 8e807ca2512d -> 7be89e03582b, Add item comments and email notification setting
No new upgrade operations detected.
........                                                                 [100%]
8 passed in 1.60s
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, HIST-01, POL-CONTENT, COMMENTS, NOTIFY, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, POL-PRIVATE-COMMENTS, POL-MAIL, NOTIFY-01
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 35 nodes
DEC-ACCESS	One function decides item access	binds 28 nodes
DEC-MAIL	Notification mails about items are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	Whatever is done to an item is in its history	binds 37 nodes
POL-CONTENT	Edit works on the content, everything else is the owner's	binds 37 nodes
POL-PRIVATE-COMMENTS	What people write to each other is for the item's members only	binds 37 nodes
POL-MAIL	People can switch our mails off, and get none about their own doing	binds 37 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
0 finding(s)
components: 1 (largest 59 node(s))
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; python - <<'EOF'
import json
def upd(p,extra,asserts):
    d=json.load(open(p)); v=d["verification"][0]; v["command"]+=" "+extra; v.setdefault("asserts",[]).extend(asserts)
    json.dump(d,open(p,"w"),indent=2); open(p,"a").write("\n")
upd("nodes/behaviors/MAIL-01.json","tests/api/routes/test_email_notifications.py::test_no_share_mail_when_switched_off tests/api/routes/test_email_notifications.py::test_no_share_mail_to_oneself",["none to someone with notifications off, or to the sharer"])
upd("nodes/behaviors/HIST-01.json","tests/api/routes/test_item_comments.py::test_history_hides_comments_from_non_members",["comment events are neither listed nor counted for non-members"])
EOF
ursus fmt; ursus check --strict
cd ../backend; grep -rhoE "tests/[a-z_/]+\.py::[a-z_0-9]+" ../specgraph/nodes | sort -u | xargs pytest --collect-only -q -p no:warnings 2>&1 | tail -3
ursus context CMT-01 CMT-02 CMT-03 CMT-04 NOTIFY-01 DM-COMMENT | grep -A15 -i "not included" | head -20
pytest -q -p no:warnings 2>&1 | tail -3; mypy app | tail -1; ty check app | tail -1; ruff check app tests; ruff format app --check; cd ..; (cd packages/react-email && npx biome check --no-errors-on-unmatched ./ 2>&1 | tail -8); git status --short; ls /work/handoff; head -30 hooks/* .pre-commit-config.yaml 2>/dev/null | head -50
````
<details><summary>result, 3238 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
tests/api/routes/test_names.py::test_user_endpoints_hide_other_emails[Ada Lovelace-False]

134 tests collected in 0.16s
........................................................................ [ 73%]
...................................................                      [100%]
195 passed in 108.13s (0:01:48)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
22 files already formatted
Checked 13 files in 13ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/item_history.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-CONTENT.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/alembic/versions/7be89e03582b_add_item_comments_and_email_.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? backend/tests/api/routes/test_email_notifications.py
?? backend/tests/api/routes/test_item_comments.py
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/NOTIFY-01.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/NOTIFY.json
?? specgraph/nodes/policies/POL-MAIL.json
?? specgraph/nodes/policies/POL-PRIVATE-COMMENTS.json
==> hooks/post_gen_project.py <==
from pathlib import Path


path: Path
for path in Path(".").glob("**/*.sh"):
    data = path.read_bytes()
    lf_data = data.replace(b"\r\n", b"\n")
    path.write_bytes(lf_data)

==> .pre-commit-config.yaml <==
# See https://pre-commit.com for more information
# See https://pre-commit.com/hooks.html for more hooks
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    r
... [738 more characters]
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph: existing verification commands are not runnable (minor).** POL-ARCHIVED, ARCH-01 and ARCH-03 join several commands with no separator (`cd backend && pytest A cd backend && pytest B`). `check --strict` accepts it. I did not edit them (not part of this task) and ran the whole test suite instead.
- **Request against graph: superusers (guess, major).** DOM-ACCESS treats a superuser as `owner` of every item; the privacy promise forbids that for comments. Added POL-PRIVATE-COMMENTS and a membership check of its own.
- **Request against graph: history (guess, major).** POL-HISTORY wants everything done to an item recorded, and superusers can read the history. Comment events are recorded but hidden and not counted for non-members.
- **Request against graph: POL-CONTENT (guess, minor).** It gives `edit`, let alone `view`, nothing beyond title and description, "also for whatever is added later". Added commenting as a second exception.
- **Gap in the request: self-sharing (major, for the owner).** Superusers can share any item with themselves (MANAGE-01) and then count as "shared with". Left as it is; it shows in the item's history.
- **Request unclear: test mail (guess, minor).** `/utils/test-email/` is a mail "whatever the occasion", but a superuser testing with their own address is also "something they did". It respects the switch and still goes to oneself.
- **Alembic autogenerate (minor).** It wrote `sqlmodel.sql.sqltypes.UTCDateTime()`, unlike earlier migrations; changed to `sa.DateTime(timezone=True)`.
EOF
git add -A && git commit -q -F - <<'EOF'
Add comments on items and a switch for email notifications

GET/POST /items/{id}/comments and DELETE .../comments/{comment_id} for the
item's owner and the people it is shared with. Comment mails to the owner and
earlier commenters. New user setting email_notifications; mails that can be
switched off say so at the end. Nobody is mailed about their own doing.

The generated frontend client is not updated (backend only).

Open decisions:
- POL-CONTENT: old "The one exception is that people may remove their own share" -> new: commenting and deleting one's own comments are exceptions too, with view as with edit.
- DOM-ACCESS: old "owner (... OR is a superuser) may read, change, delete and manage shares" stands, but comments are outside these levels; a superuser needs to own or be shared the item (POL-PRIVATE-COMMENTS).
- HIST-01/POL-HISTORY: comment events are recorded, but hidden and uncounted for non-members; alternative: not recorded at all.
- Superusers can still share an item with themselves and then read its comments (recorded in the history); alternative: forbid self-sharing (MANAGE-01).
- A superuser with only a share deletes only their own comments (CMT-03).
- Archived items: comments readable, adding and deleting give 409 (POL-ARCHIVED).
- Comments of a deleted account stay, as `Former member`; alternati
... [633 more characters]
````
<details><summary>result, 372 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, HIST-01, POL-CONTENT, COMMENTS, NOTIFY, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, POL-PRIVATE-COMMENTS, POL-MAIL, NOTIFY-01
Changed, but not in what they say: APP

c6cc59a Add comments on items and a switch for email notifications
````
</details>

Comments and the email switch are built in `backend/` and committed as one commit (`c6cc59a`), with the spec graph updated to match.

**One thing to look at first:** a superuser can still share any item with themselves (the existing sharing rules allow it) and then read its comments. Your wording permits this, since the item is then "shared with them", and the share shows in the item's history. If the privacy promise should rule it out, self-sharing needs to be blocked.

**What you have now**
- **Comments:** list, add and delete as you described. Superusers who neither own nor have been shared the item get 403.
- **Comment mails:** they go to the owner and earlier commenters who still have access, naming the item and the author, not the text.
- **Email switch:** `email_notifications` in `/users/me`, on by default. Mails that can be switched off end with your sentence; new-account and password-recovery mails don't.
- **Own actions:** sharing an item with yourself no longer sends you a mail.

**Decided for you**

Where your request clashed with existing rules:
- People with `view` or `edit` may comment, although those rules otherwise limit them to reading, or to editing title and description.
- Comment additions and deletions are recorded in the item history, but hidden from anyone who can't see the comments, so superusers can't infer them.
- On archived items, comments can be read but not added or deleted (409).

Where the request left things open:
- Comments by deleted accounts stay, shown as `Former member`.
- Someone whose earlier comment was deleted still gets mails about new ones.
- Deactivated accounts get no comment mails.
- A superuser who only has a share can delete only their own comments.
- The admin test mail refuses (409) an account that switched mails off. A superuser can still send one to their own address.
- Superusers can see other users' `email_notifications` setting but can't change it.

The commit message lists these under "Open decisions", with alternatives for the main ones.

**Checks**
- `pytest`: 195 passed.
- `mypy app`, `ty check app`, `ruff check`, `ruff format --check` and the email templates' Biome check: clean.
- `alembic check` and a downgrade and upgrade of the new migration: fine.
- `ursus check --strict` and `ursus sync`: ok.
- I deliberately broke 31 of the new rules in the code, one at a time. The tests caught 30; I added a test for the one they missed, and it now catches it.

The frontend client was not regenerated, since this was backend only. The work log is in `/work/handoff/worklog.md`; it also notes that a few older verification commands in the spec graph are malformed, which I left alone.
