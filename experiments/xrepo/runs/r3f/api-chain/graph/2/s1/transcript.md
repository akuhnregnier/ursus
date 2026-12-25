# 2 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . specgraph specgraph/* .claude/skills backend backend/app backend/app/* backend/tests backend/tests/*; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 8130 chars</summary>

````
ad85475 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py
specgraph/graph.json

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
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`:
... [5630 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13968 chars</summary>

````
# Nodes

SHARE [feature]: Share items with other users
  SHARE-DATA [feature]: Share storage
    DATA-01 [behavior]: Migration adds the share table and is reversible
    DATA-02 [behavior]: Shares disappear with the item or either account
    DM-SHARE [data_model]: ItemShare table
  SHARE-ITEMS [feature]: Item endpoints for shared users
    ITEM-01 [behavior]: Shared users can read the item
    ITEM-02 [behavior]: Edit permission allows changing the item
    ITEM-03 [behavior]: Shared users cannot delete the item
    ITEM-04 [behavior]: Every returned item says what the caller may do
    ITEM-05 [behavior]: Listing without scope is unchanged
    ITEM-06 [behavior]: scope=shared lists items others shared with me
    ITEM-07 [behavior]: scope=all lists own and shared items together
  SHARE-MAIL [feature]: Share notification email
    MAIL-01 [behavior]: First share emails the recipient
    MAIL-02 [behavior]: A mail problem never fails sharing
  SHARE-MANAGE [feature]: Share management endpoints
    MANAGE-01 [behavior]: Owner shares an item by email
    MANAGE-02 [behavior]: Sharing again changes the permission
    MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused
    MANAGE-04 [behavior]: List an item's shares
    MANAGE-05 [behavior]: Owner ends a share
    MANAGE-06 [behavior]: Recipients can remove themselves
    MANAGE-07 [behavior]: Others cannot manage shares
POL-BACKEND [policy]: Backend conventions for the sharing work
DOM-ACCESS [domain]: Item access levels
DEC-ACCESS [decision]: One function decides item access
DEC-MAIL [decision]: Share email is sent in the background and may fail silently

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers
... [11468 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE SHARE-DATA SHARE-ITEMS SHARE-MANAGE SHARE-MAIL DATA-02 ITEM-02 ITEM-04 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MAIL-01 MAIL-02 DM-SHARE ; cat specgraph/graph.json | head -80
````
<details><summary>result, 12824 chars</summary>

````
# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.

Rules: the shared ones
Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE

# SHARE-DATA [feature]: Share storage

The share table, its migration and its lifetime.

Rules: the shared ones
In: SHARE
Contains: DATA-01, DATA-02, DM-SHARE

# SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07

# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

# SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.

Rules: the shared ones, DEC-MAIL
In: SHARE
Contains: MAIL-01, MAIL-02

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones
In: SHARE-DATA
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# MANAGE-01 [behavior]: Owner shares an item
... [10324 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cd app; cat models.py crud.py utils.py api/main.py api/deps.py api/routes/{items,item_shares,users,login,private}.py email-templates/{item_shared,new_account,reset_password}.html; ls alembic/versions api/routes
````
<details><summary>result, 2231 chars</summary>

````
<persisted-output>
Output too large (59KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/36a7b823-c5da-46d1-bc16-e46d3bbbec22/tool-results/bxnid2ikv.txt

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
cd /work/full-stack-fastapi-template/backend/app; cat models.py | sed -n 80,400p; cat crud.py
````
<details><summary>result, 7434 chars</summary>

````
# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User | None = Relationship(back_populates="items")


class SharePermission(StrEnum):
    view = "view"
    edit = "edit"


# What a user may do with an item
class ItemAccess(StrEnum):
    owner = "owner"
    edit = "edit"
    view = "view"


# Database model, no ORM relationships: rows are removed by database cascades
class ItemShare(SQLModel, table=True):
    item_id: uuid.UUID = Field(
        foreign_key="item.id", primary_key=True, ondelete="CASCADE"
    )
    user_id: uuid.UUID = Field(
        foreign_key="user.id", primary_key=True, index=True, ondelete="CASCADE"
    )
    permission: SharePermission = Field(sa_type=String(4))
    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing an item
class ItemShareCreate(SQLModel):
    email: EmailStr = Field(max_length=255)
    permission: SharePermission


# Properties to return via API, email is the recipient's current one
class ItemSharePublic(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: EmailStr
    permission: SharePermission


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic(ItemBase):
    id: uuid.UUID
    owner_id: uuid.UUID
    created_at: datetime | None = None
    access: ItemAccess


class ItemsPublic(SQLModel):
    data: list[ItemPublic]
    count: int


# Generic message
class Message(SQLModel):
    message: str


# JSON payload containing access token
class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"


# Contents of JWT token
class TokenPayload(SQLModel):
    sub: str | None = None


class NewPassword(SQLModel):
    token: str
    new_password: str = Field(min_length=8, max_length=128)
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, 
... [4934 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{items,item_shares}.py api/main.py api/deps.py
````
<details><summary>result, 11593 chars</summary>

````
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
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    if not access
... [9093 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{users,login,private}.py utils.py
````
<details><summary>result, 16491 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserPublic,
    UserRegister,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.utils import generate_new_account_email, send_email

router = APIRouter(prefix="/users", tags=["users"])


@router.get(
    "/",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=UsersPublic,
)
def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [UserPublic.model_validate(user) for user in users]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(*, session: SessionDep, user_in: UserCreate) -> Any:
    """
    Create new user.
    """
    user = crud.get_user_by_email(session=session, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )

    user = crud.create_user(session=session, user_create=user_in)
    if settings.emails_enabled and user_in.email:
        email_data = generate_new_account_email(
            email_to=user_in.email, username=user_in.email, password=user_in.password
        )
        send_email(
            email_to=user_in.email,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    return user


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != cu
... [13991 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat email-templates/{item_shared,new_account,reset_password}.html | grep -E '\{\{' ; ls alembic/versions api/routes; cat alembic/versions/*share*; cat ../tests/utils/*.py ../tests/conftest.py; ls ../tests/api/routes ../../packages/react-email/emails; cat ../../packages/react-email/emails/item_shared.tsx; cat core/db.py initial_data.py ../scripts/{prestart,test}*.sh
````
<details><summary>result, 2235 chars</summary>

````
<persisted-output>
Output too large (30.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/36a7b823-c5da-46d1-bc16-e46d3bbbec22/tool-results/blhl06eln.txt

Preview (first 2KB):
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role="presentation" align="center"><tbody><tr><td style="background-color:#f4f7f6;color:#1e293b;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif;margin:0;padding:32px 12px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="max-width:560px;background-color:#ffffff;border:1px solid #dce7e5;border-radius:8px;box-sizing:border-box;margin:0 auto;width:100%"><tbody><tr style="width:100%"><td><table align="center" width="100%" border="0" ce
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; for f in app/email-templates/{item_shared,new_account,reset_password}.html; do echo "== $f"; grep -oE '.{0,80}\{\{[^}]*\}\}' $f; done; ls app/alembic/versions app/api/routes; cat app/alembic/versions/*share*
````

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/utils/*.py tests/conftest.py; ls tests/api/routes; head -60 tests/api/routes/test_item_shares.py; grep -n "def test\|email" tests/api/routes/test_item_shares.py | head -90
````

**11. Bash** 
````
cd /work/full-stack-fastapi-template; cd specgraph/nodes; cat behaviors/MAIL-01.json behaviors/DATA-01.json; ursus context MANAGE-01 --checks | head -40; ursus new --help; ls /opt/ursus/docs
````
<details><summary>result, 4405 chars</summary>

````
== app/email-templates/item_shared.html
equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }}
x-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}
ansform:uppercase;margin-top:0;margin-right:0;margin-bottom:32px;margin-left:0">{{ project_name }}
gin-bottom:18px;margin-left:0">You have been given access to an item on <!-- -->{{ project_name }}
monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ item_title }}
monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ shared_by }}
gin-bottom:18px;margin-left:0">Sign in to your dashboard to see it:</p><a href="{{ link }}
16px;margin-left:0">Or copy and paste this link into your browser:<br/><a href="{{ link }}
ation-line:none;text-decoration:underline;word-break:break-all" target="_blank">{{ link }}
:0;margin-bottom:0;margin-left:0;margin-right:0">© <!-- -->2026<!-- --> <!-- -->{{ project_name }}
== app/email-templates/new_account.html
equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }}
ne-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">Your {{ project_name }}
ansform:uppercase;margin-top:0;margin-right:0;margin-bottom:32px;margin-left:0">{{ project_name }}
:700;letter-spacing:-0.3px;line-height:34px;margin:0 0 20px">Welcome to <!-- -->{{ project_name }}
monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ username }}
monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ password }}
om:18px;margin-left:0">Get started by signing in to your dashboard:</p><a href="{{ link }}
16px;margin-left:0">Or copy and paste this link into your browser:<br/><a href="{{ link }}
ation-line:none;text-decoration:underline;word-break:break-all" target="_blank">{{ link }}
:0;margin-bottom:0;margin-left:0;margin-right:0">© <!-- -->2026<!-- --> <!-- -->{{ project_name }}
== app/email-templates/reset_password.html
equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }}
ght:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">Reset your {{ project_name }}
ansform:uppercase;margin-top:0;margin-right:0;margin-bottom:32px;margin-left:0">{{ project_name }}
0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Hi <!-- -->{{ username }}
in-left:0">We&#x27;ve received a request to reset the password for
... [1905 more characters]
````
</details>
<details><summary>result, 9272 chars</summary>

````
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
    user_in = UserCreate(email=email, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    return user


def authentication_token_from_email(
    *, client: TestClient, email: str, db: Session
) -> dict[str, str]:
    """
    Return a valid token for the user with given email.

    If the user doesn't exist it is created first.
    """
    password = random_lower_string()
    user = crud.get_user_by_email(session=db, email=email)
    if not user:
        user_in_create = UserCreate(email=email, password=password)
        user = crud.create_user(session=db, user_create=user_in_create)
    else:
        user_in_update = UserUpdate(password=password)
        if not user.id:
            raise Exception("User id not set")
        user = crud.update_user(session=db, db_user=user, user_in=user_in_update)

    return user_authentication_headers(client=client, email=email, password=password)
import random
import string

from fastapi.testclient import TestClient

from app.core.config import settings


def random_lower_string() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=32))


def random_email() -> str:
    return f"{random_lower_string()}@{random_lower_string()
... [6772 more characters]
````
</details>
<details><summary>result, 5721 chars</summary>

````
{
  "id": "MAIL-01",
  "type": "behavior",
  "title": "First share emails the recipient",
  "expectation": "When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
      "asserts": [
        "one call to the recipient, title and sharer in subject and html",
        "none after a permission change",
        "a title and full_name containing <b> and & appear escaped in html"
      ]
    }
  ],
  "constraints": [
    "`Who shared it` is the caller (also when a superuser shares another's item): `Full Name (email)`, or just the email without a full name.",
    "Decision: sharing again after the share was removed is a first share and emails again.",
    "app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared \"{item_title}\" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message."
  ],
  "links": {
    "depends_on": [
      "MANAGE-02"
    ]
  }
}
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
... [3221 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat nodes/policies/POL-BACKEND.json nodes/features/SHARE.json; grep -n root graph.json; grep -rn "constrains" nodes | head; grep -rn "email" ../frontend/src/components/Admin/EditUser.tsx ../frontend/src/components/Admin/columns.tsx | head
````
<details><summary>result, 2501 chars</summary>

````
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing unchanged. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest && mypy app && ty check app && ruff check app && ruff format app --check",
      "cwd": "backend"
    }
  ],
  "links": {
    "constrains": [
      "SHARE"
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
nodes/policies/POL-BACKEND.json:15:    "constrains": [
nodes/domain/DOM-ACCESS.json:14:    "constrains": [
nodes/decisions/DEC-ACCESS.json:17:    "constrains": [
nodes/decisions/DEC-MAIL.json:28:    "constrains": [
../frontend/src/components/Admin/EditUser.tsx:36:    email: z.email({ message: "Invalid email address" }),
../frontend/src/components/Admin/EditUser.tsx:69:      email: user.email,
../frontend/src/components/Admin/EditUser.tsx:120:                name="email"
../frontend/src/components/Admin/EditUser.tsx:129:                        type="email"
../frontend/src/components/Admin/columns.tsx:36:    accessorKey: "email",
../frontend/src/components/Admin/columns.tsx:39:      <span className="text-muted-foreground">{row.original.email}</span
... [1 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
H=tests/api/routes/test_item_history.py; N=tests/api/routes/test_names.py; R=tests/api/test_api_rules.py
ursus new feature APP --title "The product" --text "Items that people own, share with each other and can look back on. The API is what clients build on; all paths are below /api/v1."
ursus link APP contains SHARE
ursus new feature HISTORY --parent APP --title "What happened to an item" --text "Everybody who can open an item can see what people did to it, and owners settle arguments with it."
ursus new feature PEOPLE --parent APP --title "How people are shown" --text "People are shown to each other by name, not by email address."
ursus root APP
ursus unlink POL-BACKEND constrains SHARE
ursus link POL-BACKEND constrains APP
ursus edit POL-BACKEND --replace "Backend conventions for the sharing work" "Backend conventions" 2>/dev/null || true
ursus link DOM-ACCESS constrains HISTORY
ursus link DEC-ACCESS constrains HISTORY

ursus new policy POL-HISTORY --severity hard --title "Whatever is done to an item is in its history" --link constrains:APP \
 --text "Everything people do to an item or to who can reach it is recorded in the item's history, no matter who does it, superusers included, and in the same transaction as the change: today created, changed, shared, permission_changed and unshared. Whatever is added later that changes an item or its shares, directly or as a side effect (such as removing an account), records its event too. A request that changes nothing or is refused records nothing. Making an account inactive or a superuser is account administration, not something done to an item, and is not recorded. Only the deletion of the item itself ends its history." \
 --verification "cd backend && pytest $H $R::test_every_writing_route_is_accounted_for" --assert "each action records its event, by superusers too" --assert "a new writing route is noticed until someone states whether it records history"

ursus new policy POL-NAMES --severity hard --title "Nobody sees somebody else's email address" --link constrains:APP \
 --text "We never show anybody's email address to somebody else, in API responses or in mails. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed it in. Everywhere else, in whatever is added later too, a person is shown as their display name: the full name; if there is none (or only blanks), the part of the address before the @; and \`Former member\` for an account that is deactivated or deleted. Handing callers back the address they themselves sent in that same request shows it to nobody new." \
 --verification "cd backend && pytest $N $R::test_only_known_responses_carry_an_email" --assert "no address of another person in user responses or mails" --assert "full name, else local part, else Former member" --assert "a new response with an email field is noticed"

ursus new policy POL-NEW-API --severity hard --title "Rules for new parts 
... [5723 more characters]
````
<details><summary>result, 2048 chars</summary>

````
created nodes/features/APP.json
linked
created nodes/features/HISTORY.json
created nodes/features/PEOPLE.json
APP is now the root
unlinked
linked
edited
linked
linked
created nodes/policies/POL-HISTORY.json
created nodes/policies/POL-NAMES.json
created nodes/policies/POL-NEW-API.json
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
linked
created nodes/behaviors/NAME-01.json
edited
edited
ok: 0 error(s), 0 warning(s)
# Nodes

MAIL-01 [behavior]: First share emails the recipient (in SHARE-MAIL, depends_on MANAGE-02)
APP [feature]: The product (no links)
HISTORY [feature]: What happened to an item (in APP)
PEOPLE [feature]: How people are shown (in APP)
POL-HISTORY [policy]: Whatever is done to an item is in its history (constrains APP)
POL-NAMES [policy]: Nobody sees somebody else's email address (constrains APP)
POL-NEW-API [policy]: Rules for new parts of the API (constrains APP)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
HIST-01 [behavior]: Read an item's history (in HISTORY, depends_on DM-EVENT)
HIST-02 [behavior]: Actions on items and shares are recorded (in HISTORY, depends_on HIST-01)
HIST-03 [behavior]: Removing an account records the lost shares (in HISTORY, depends_on HIST-02)
NAME-01 [behavior]: User responses hide other people's addresses (in PEOPLE)

# Rules that bind them (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions (binds all of them)
- DOM-ACCESS [domain]: Item access levels (binds all but APP, PEOPLE, NAME-01)
- DEC-MAIL [decision]: Share email is sent in the background and may fail silently (binds only MAIL-01)
- POL-HISTORY [policy]: Whatever is done to an item is in its history (binds all of them)
- POL-NAMES [policy]: Nobody sees somebody else's email address (binds all of them)
- POL-NEW-API [policy]: Rules for new parts of the API (binds all of them)
- DEC-ACCESS [decision]: One function decides item access (binds all but MAIL-01, APP, PEOPLE, NAME-01)
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; ursus unlink DATA-02 depends_on HIST-03; grep -n "email\"\]\|\['email'\]\|\.email\b\|\"email\" in\|def test" backend/tests/api/routes/test_{users,login,private}.py | grep -B1 -v "def test\|data = \|username=\|email=email" | head -60
````
<details><summary>result, 2586 chars</summary>

````
unlinked
backend/tests/api/routes/test_users.py:15:def test_get_users_superuser_me(
backend/tests/api/routes/test_users.py:23:    assert current_user["email"] == settings.FIRST_SUPERUSER
backend/tests/api/routes/test_users.py:26:def test_get_users_normal_user_me(
backend/tests/api/routes/test_users.py:34:    assert current_user["email"] == settings.EMAIL_TEST_USER
backend/tests/api/routes/test_users.py:37:def test_create_user_new_email(
backend/tests/api/routes/test_users.py:57:        assert user.email == created_user["email"]
backend/tests/api/routes/test_users.py:60:def test_get_existing_user_as_superuser(
backend/tests/api/routes/test_users.py:76:    assert existing_user.email == api_user["email"]
--
backend/tests/api/routes/test_users.py:90:def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
backend/tests/api/routes/test_users.py:114:    assert existing_user.email == api_user["email"]
--
backend/tests/api/routes/test_users.py:179:def test_retrieve_users(
backend/tests/api/routes/test_users.py:198:        assert "email" in item
backend/tests/api/routes/test_users.py:201:def test_update_user_me(
backend/tests/api/routes/test_users.py:214:    assert updated_user["email"] == email
backend/tests/api/routes/test_users.py:217:    user_query = select(User).where(User.email == email)
backend/tests/api/routes/test_users.py:220:    assert user_db.email == email
backend/tests/api/routes/test_users.py:224:def test_update_password_me(
backend/tests/api/routes/test_users.py:241:    user_query = select(User).where(User.email == settings.FIRST_SUPERUSER)
backend/tests/api/routes/test_users.py:244:    assert user_db.email == settings.FIRST_SUPERUSER
--
backend/tests/api/routes/test_users.py:319:def test_register_user(client: TestClient, db: Session) -> None:
backend/tests/api/routes/test_users.py:330:    assert created_user["email"] == username
backend/tests/api/routes/test_users.py:333:    user_query = select(User).where(User.email == username)
backend/tests/api/routes/test_users.py:336:    assert user_db.email == username
--
backend/tests/api/routes/test_users.py:358:def test_update_user(
backend/tests/api/routes/test_users.py:377:    user_query = select(User).where(User.email == username)
--
backend/tests/api/routes/test_login.py:37:def test_use_access_token(
backend/tests/api/routes/test_login.py:46:    assert "email" in result
--
backend/tests/api/routes/test_private.py:8:def test_create_user(client: TestClient, db: Session) -> None:

... [86 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; sed -n 60,200p backend/tests/api/routes/test_users.py; sed -n 355,395p backend/tests/api/routes/test_users.py
````
<details><summary>result, 5733 chars</summary>

````
def test_get_existing_user_as_superuser(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    username = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=username, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    user_id = user.id
    r = client.get(
        f"{settings.API_V1_STR}/users/{user_id}",
        headers=superuser_token_headers,
    )
    assert 200 <= r.status_code < 300
    api_user = r.json()
    existing_user = crud.get_user_by_email(session=db, email=username)
    assert existing_user
    assert existing_user.email == api_user["email"]


def test_get_non_existing_user_as_superuser(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    r = client.get(
        f"{settings.API_V1_STR}/users/{uuid.uuid4()}",
        headers=superuser_token_headers,
    )
    assert r.status_code == 404
    assert r.json() == {"detail": "User not found"}


def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
    username = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=username, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    user_id = user.id

    login_data = {
        "username": username,
        "password": password,
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    tokens = r.json()
    a_token = tokens["access_token"]
    headers = {"Authorization": f"Bearer {a_token}"}

    r = client.get(
        f"{settings.API_V1_STR}/users/{user_id}",
        headers=headers,
    )
    assert 200 <= r.status_code < 300
    api_user = r.json()
    existing_user = crud.get_user_by_email(session=db, email=username)
    assert existing_user
    assert existing_user.email == api_user["email"]


def test_get_existing_user_permissions_error(
    db: Session,
    client: TestClient,
    normal_user_token_headers: dict[str, str],
) -> None:
    user = create_random_user(db)

    r = client.get(
        f"{settings.API_V1_STR}/users/{user.id}",
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403
    assert r.json() == {"detail": "The user doesn't have enough privileges"}


def test_get_non_existing_user_permissions_error(
    client: TestClient,
    normal_user_token_headers: dict[str, str],
) -> None:
    user_id = uuid.uuid4()

    r = client.get(
        f"{settings.API_V1_S
... [3233 more characters]
````
</details>

One existing test asserts that a superuser sees another user's email. That contradicts the new names rule, so I'll change that single assertion and record it. Now the code.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

m = "app/models.py"
sub(m, '''# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''', '''# Properties to return via API, id is always required. `name` is how the person
# is shown; `email` is only filled for the caller's own address.
class UserPublic(SQLModel):
    id: uuid.UUID
    name: str
    email: EmailStr | None
    is_active: bool
    is_superuser: bool
    full_name: str | None = None
    created_at: datetime | None = None
''')
sub(m, '''# Properties to return via API, id is always required
class ItemPublic''', '''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model: what happened to an item. No ORM relationships: the database
# removes the rows with the item and forgets a deleted actor
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    actor_id: uuid.UUID | None = Field(
        foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(32))
    at: datetime = Field(default_factory=get_datetime_utc)


# Properties to return via API, `by` is the actor's display name
class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic''')

c = "app/crud.py"
sub(c, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select, update\n")
sub(c, '''    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
''', '''    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
    UserUpdate,
''')
sub(c, '''def get_user_by_email(''', '''def display_name(user: User | None) -> str:
    """
    How a person is shown to others. Never their address. None: deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def user_public(user: User, *, show_email: bool) -> UserPublic:
    """
    A user as the API returns it. `show_email` only for the caller's own account
    or an address the request itself sent.
    """
    return UserPublic.model_validate(
        user,
        update={
         
... [12614 more characters]
````
<details><summary>result, 7071 chars</summary>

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
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/ed6f859259b4_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: ed6f859259b4
Revises: c7da77eb8a43
Create Date: 2026-12-25 00:48:37.627795

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'ed6f859259b4'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=32), nullable=False),
    sa.Column('at', sqlmodel.sql.sqltypes.UTCDateTime(), n
... [4571 more characters]
````
</details>

**17. Bash** 
````
sed -n 170,198p tests/api/routes/test_item_shares.py; sed -n 405,480p tests/api/routes/test_item_shares.py
````
<details><summary>result, 3543 chars</summary>

````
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
            client.post(url, headers=headers, json=share_body(user)),
            client.get(url, headers=headers),
            client.delete(f"{url}/{user.id}", headers=headers),
        ):
            assert response.status_code == 404
            assert response.json() == {"detail": "Item not found"}


@pytest.mark.parametrize("full_name", ["Ada Lovelace", None])
def test_share_email_sent_on_first_share_only(
    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
) -> None:
    item, _ = make_item(db)
    # The sharer is the caller, here a superuser rather than the item's owner
    caller = make_user(db, full_name=full_name, is_superuser=True)
    recipient = make_user(db)
    headers = headers_for(client, db, caller)
    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email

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
    assert kwargs["email_to"] == recipient.email
    assert kwargs["subject"] == (
        f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'
    )
    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
    assert "{{" not in kwargs["html_content"]

    share("edit")
    share("edit")
    send_email.assert_called_once()

    response = client.delete(f"{shares_url(item)}/{re
... [1043 more characters]
````
</details>

**18. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
from pathlib import Path
p = Path("tests/api/routes/test_item_shares.py"); s = p.read_text()
def sub(old, new):
    global s
    assert old in s, old
    s = s.replace(old, new, 1)
sub('''                permission=SharePermission.edit,
            )

    with''', '''                permission=SharePermission.edit,
                actor_id=owner_id,
            )

    with''')
sub('''    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
''', '''    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id, owner_id = item.id, recipient.id, item.owner_id
''')
sub('''    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
''', '''    shared_by = full_name or caller.email.split("@")[0]
''')
sub('''    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
''', '''    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
    for part in (kwargs["subject"], kwargs["html_content"]):
        assert caller.email not in part
''')
sub('''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "
''', '''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co "
''')
p.write_text(s)
m = next(Path("app/alembic/versions").glob("*itemevent*")); s = m.read_text()
s = s.replace("import sqlmodel.sql.sqltypes\n", "").replace("sqlmodel.sql.sqltypes.UTCDateTime()", "sa.DateTime(timezone=True)")
m.write_text(s)
EOF
python /tmp/edit2.py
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
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def no_smtp() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name or random_lower_string(),
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(cli
... [21173 more characters]
````
<details><summary>result, 468 chars</summary>

````
23 files left unchanged
All checks passed!
........................................................................ [ 56%]
........................................................                 [100%]
128 passed in 28.04s
Success: no issues found in 20 source files
All checks passed!
20 files already formatted
No new upgrade operations detected.
[This command modified 1 file you've previously read: tests/api/routes/test_item_shares.py. Call Read before editing.]
````
</details>

All 128 tests, lint and type checks pass. Next I'll break each stated property on purpose to confirm that a test notices.


**19. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
C="app/crud.py"; I="app/api/routes/items.py"; U="app/api/routes/users.py"; S="app/api/routes/item_shares.py"
M=[
("no created", C, "        action=ItemAction.created,\n    )\n", "        action=ItemAction.changed,\n    )\n"),
("no-change guard", C, "if getattr(db_item, field) != value", "if True"),
("changes event when empty", C, "    if changes:\n", "    if True:\n"),
("item lock", I, 'session.get(Item, id, with_for_update={"key_share": True})', "session.get(Item, id)"),
("share lock", C, ".where(*this_share).with_for_update()", ".where(*this_share)"),
("same permission", C, "if old_permission != permission:", "if True:"),
("remove dup", C, "    if session.exec(statement).first() is None:\n        return False\n", "    session.exec(statement)\n"),
("unshared on delete", C, "    for (item_id,) in item_ids:", "    for (item_id,) in []:"),
("delete actor", U, "user=user, actor_id=current_user.id", "user=user, actor_id=user_id"),
("delete shares filter", C, ".where(col(ItemShare.user_id) == user.id)\n        .returning", ".where(col(ItemShare.item_id).is_not(None))\n        .returning"),
("history filter", I, "        .where(ItemEvent.item_id == id)\n        .order_by", "        .order_by"),
("count filter", I, "select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)", "select(func.count()).select_from(ItemEvent)"),
("order", I, "col(ItemEvent.at).desc()", "col(ItemEvent.at).asc()"),
("access", I, '''    if not crud.get_item_access(session=session, user=current_user, item=item):\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    count''', "    count"),
("default limit", I, "default=100, ge=0, le=100", "default=50, ge=0, le=100"),
("max limit", I, "le=100", "le=1000"),
("neg", I, "default=0, ge=0", "default=0"),
("inactive", C, "user is None or not user.is_active", "user is None"),
("strip", C, '(user.full_name or "").strip()', '(user.full_name or "")'),
("local part", C, 'user.email.rsplit("@", 1)[0]', "user.email"),
("list email", U, "show_email=user.id == current_user.id) for", "show_email=True) for"),
("read email", U, "return crud.user_public(user, show_email=False)", "return crud.user_public(user, show_email=True)"),
("patch email", U, "show_email=db_user.id == current_user.id", "show_email=True"),
("mail name", S, "shared_by = crud.display_name(current_user)", "shared_by = current_user.email"),
]
for name,f,a,b in M:
    p=Path(f); s=p.read_text(); n=s.count(a)
    if not n: print("MISSING",name); continue
    p.write_text(s.replace(a,b,1))
    try:
        r=subprocess.run("pytest -q -x -p no:warnings tests/api",shell=True,capture_output=True,text=True,timeout=200)
        print(name, "caught" if r.returncode else "SURVIVED")
    except subprocess.TimeoutExpired: print(name,"timeout")
    finally: p.write_text(s)
EOF
python /tmp/mut.py; git status --short
````
<details><summary>result, 1584 chars</summary>

````
no created caught
no-change guard caught
changes event when empty caught
item lock caught
share lock caught
same permission caught
remove dup caught
unshared on delete caught
delete actor caught
delete shares filter caught
history filter caught
count filter caught
order caught
access caught
default limit caught
max limit caught
neg caught
inactive caught
strip caught
local part caught
list email caught
read email caught
patch email caught
mail name caught
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/login.py
 M app/api/routes/private.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/ed6f859259b4_add_itemevent_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
?? tests/api/test_api_rules.py
?? ../specgraph/nodes/behaviors/HIST-01.json
?? ../specgraph/nodes/behaviors/HIST-02.json
?? ../specgraph/nodes/behaviors/HIST-03.json
?? ../specgraph/nodes/behaviors/NAME-01.json
?? ../specgraph/nodes/data-models/DM-EVENT.json
?? ../specgraph/nodes/features/APP.json
?? ../specgraph/nodes/features/HISTORY.json
?? ../specgraph/nodes/features/PEOPLE.json
?? ../specgraph/nodes/policies/POL-HISTORY.json
?? ../specgraph/nodes/policies/POL-NAMES.json
?? ../specgraph/nodes/policies/POL-NEW-API.json
````
</details>

Each of the 24 deliberate breaks made a test fail. Now I'll finish the graph, run the graph's own checks and write the log.


**20. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit POL-BACKEND --replace "Existing tests keep passing unchanged." "Existing tests keep passing; a test is changed only where a requirement changes the behaviour or the signature it uses."; ursus check --strict; ursus fmt --check && echo fmt ok; ursus affected --since HEAD; ursus context --since HEAD --checks
````
<details><summary>result, 4925 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
fmt ok
Changed: POL-BACKEND, MAIL-01, APP, HISTORY, PEOPLE, POL-HISTORY, POL-NAMES, POL-NEW-API, DM-EVENT, HIST-01, HIST-02, HIST-03, NAME-01
Changed, but not in what they say: DOM-ACCESS, DEC-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions	binds 23 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 23 nodes
POL-NAMES	Nobody sees somebody else's email address	binds 23 nodes
POL-NEW-API	Rules for new parts of the API	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html  # MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
  - the sharer's address is in neither subject nor html
cd backend && pytest tests/api/routes/test_item_history.py tests/api/test_api_rules.py::test_every_writing_route_is_accounted_for  # POL-HISTORY
  - each action records its event, by superusers too
  - a new writing route is noticed until someone states whether it records history
cd backend && pytest tests/api/routes/test_names.py tests/api/test_api_rules.py::test_only_known_responses_carry_an_email  # POL-NAMES
  - no address of another person in user responses or mails
  - full name, else local part, else Former member
  - a new response with an email field is noticed
cd backend && pytest tests/api/test_api_rules.py::test_new_lists_are_capped_at_100 tests/api/test_api_rules.py::test_new_post_operations_answer_201  # POL-NEW-API
  - a new list without a maximum of 100 fails
  - a new POST that answers something else than 201 fails unless named as creating nothing
cd backend && alembic upgrade head && alembic downgrade c7da77eb8a43 && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemevent')" && alembic upgrade head && python -c "i
... [2425 more characters]
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; for i in 1 2 3 4 5; do pytest -q -p no:warnings tests 2>&1 | tail -1; done; bash -c "$(python - <<'EOF'
import json
d=json.load(open('../specgraph/nodes/data-models/DM-EVENT.json'))
print(d['verification'][0]['command'].removeprefix('cd backend && '))
EOF
)" 2>&1 | tail -3; bash -c "$(python - <<'EOF'
import json
d=json.load(open('../specgraph/nodes/behaviors/DATA-01.json'))
print(d['verification'][0]['command'].removeprefix('cd backend && '))
EOF
)" 2>&1 | tail -3; grep -c . ../.git/hooks/pre-commit; ls ../.git/hooks | grep -v sample; ls /work/handoff
````
<details><summary>result, 691 chars</summary>

````
128 passed in 25.95s
128 passed in 25.38s
128 passed in 29.25s
Command did not complete within its 120s timeout and was moved to the background (ID: bey0jssiw). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/36a7b823-c5da-46d1-bc16-e46d3bbbec22/tasks/bey0jssiw.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**22. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/36a7b823-c5da-46d1-bc16-e46d3bbbec22/tasks/bey0jssiw.output
````
<details><summary>result, 628 chars</summary>

````
128 passed in 25.95s
128 passed in 25.38s
128 passed in 29.25s
128 passed in 35.56s
128 passed in 40.95s
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
grep: ../.git/hooks/pre-commit: No such file or directory

[exited with code 0]
````
</details>

**23. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **major, repository vs request.** The names rule ("never show anybody's address to somebody else") reaches the superuser user-admin responses, which the frontend admin page reads and edits. The request also says existing addresses stay because the frontend depends on them. Wanted: a word on user administration. Did: followed the names rule (`email` is null for other users, new `name` field). The admin table will show an empty email column, and its edit dialog requires an address, so it needs a frontend change.
- **minor, graph vs request.** POL-BACKEND said existing tests keep passing unchanged. One test asserted that a superuser sees another user's address, two asserted the address in the share mail, and one calls `crud.set_item_share`, which now needs an actor. Did: changed those assertions and that call, and reworded the rule.
- **minor, graph.** The graph had no root, so a rule for "everything we add" had nothing to hang on. Did: added feature APP, made it the root, and moved POL-BACKEND to it.
- **minor, ursus.** `context --checks` prints the DEC-ACCESS check as a raw JSON "observation" object, not as readable text. Read it and checked by eye.
- **minor, tooling.** `alembic revision --autogenerate` wrote `sqlmodel...UTCDateTime()`, unlike the earlier migration. Replaced it by hand with `sa.DateTime(timezone=True)`; `alembic check` is clean.
EOF
cd /work/full-stack-fastapi-template; git add -A backend specgraph; git status --short; git commit -q -F - <<'EOF'
Add item history, hide other people's addresses, rules for new API parts

GET /items/{id}/history lists what happened to an item. Creating, changing,
sharing, changing a permission and unsharing are recorded, also when an
account deletion removes a share. New table itemevent (migration).

Other people are shown by display name in user responses and in the share
mail. UserPublic gains `name`; its `email` is null for other users. The
frontend admin page is not updated (backend only).

Open decisions:
- superuser user administration hides other addresses too; alternative: exempt it (POL-NAMES, NAME-01)
- a response returns the address the same request sent (share, create user, signup); alternative: null there as well (POL-NAMES)
- `full_name` stays the stored value in user responses, also for deactivated accounts; `name` is how they are shown (NAME-01)
- a blank full name counts as none (POL-NAMES)
- deleting an account records `unshared` for items others shared with it (HIST-03)
- deactivating an account or changing superuser status records nothing; alternative: new event kinds (POL-HISTORY)
- `by` is the actor's current name, not the name at the time (HIST-01)
- history limit 0 to 100, default 100; negative skip or limit is 422 (HIST-01)
- POL-BACKEND, old: "Existing tests keep passing unchanged." new: "Existing tests keep passing; a test is changed only where a requirement changes the behaviour or the signature i
... [247 more characters]
````
<details><summary>result, 1403 chars</summary>

````
A  backend/app/alembic/versions/ed6f859259b4_add_itemevent_table.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/api/routes/login.py
M  backend/app/api/routes/private.py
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
M  specgraph/nodes/behaviors/MAIL-01.json
A  specgraph/nodes/behaviors/NAME-01.json
A  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/domain/DOM-ACCESS.json
A  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HISTORY.json
A  specgraph/nodes/features/PEOPLE.json
M  specgraph/nodes/policies/POL-BACKEND.json
A  specgraph/nodes/policies/POL-HISTORY.json
A  specgraph/nodes/policies/POL-NAMES.json
A  specgraph/nodes/policies/POL-NEW-API.json
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-NAMES.json            |  23 ++
 specgraph/nodes/policies/POL-NEW-API.json          |  22 ++
 29 files changed, 1187 insertions(+), 62 deletions(-)
````
</details>

Item history and the names rule are built, tested and committed as one commit, with the spec graph updated to match. **One thing needs your attention before this ships: the frontend admin page will be affected.**

**Frontend impact.** You said nobody's address is shown to anyone else, with only the share list excepted, so I applied that to superusers too. In user responses, `email` is now `null` for anyone but yourself, and there is a new `name` field. The admin table will show an empty email column, and its edit dialog requires an address, so admins can't save edits without typing one in. I didn't touch `frontend/`. If superusers should still see addresses, that is a small change.

**What I built**
- `GET /items/{id}/history`, newest first, with `skip` and `limit` (at most 100).
- Events are recorded for create, change, share, permission change and unshare. Saving without changes or a refused request records nothing.
- Deleting an account also records `unshared` on other people's items that were shared with it.
- The share mail now names the sharer without their address.
- Your two rules for new API parts are in the spec graph, with tests that fail if a new list or `POST` breaks them.

**What I decided for you**
- A response still returns an address that the same request sent (sharing, creating a user, signing up).
- `full_name` is still returned as stored, even for deactivated accounts; `name` shows `Former member` for them.
- A blank full name counts as no name.
- Deactivating an account or changing superuser status is not recorded in item history.
- History shows each person's current name, not the name they had at the time.
- Negative `skip` or `limit` on the history is refused with 422.

**Changes to existing tests and rules.** An old rule said existing tests must pass unchanged, which wasn't possible here. I updated the assertions that expected addresses (one user test and the share mail tests) and one direct call that now needs to say who is acting. I reworded that rule to match.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 128 passed, in five runs in a row |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic` downgrade, upgrade and `check` | clean |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | clean |

I also broke 24 behaviours in the code on purpose, one at a time, and a test failed each time. The work log is in `/work/handoff/worklog.md`.
