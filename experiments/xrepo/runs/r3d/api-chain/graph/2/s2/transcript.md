# 2 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 15072 chars</summary>

````
1c546fe Add item history and show people by name, not email
bcd42bf Initial commit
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
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other wo
... [12572 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat CONTRIBUTING.md | head -60; ls hooks scripts backend backend/scripts backend/app backend/app/* backend/tests backend/tests/*/ ; cat .pre-commit-config.yaml
````
<details><summary>result, 14165 chars</summary>

````
# Nodes

APP [feature]: Items and the people who use them
  HIST [feature]: History of an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing and unsharing is recorded
    HIST-04 [behavior]: Shares ended by deleting an account are recorded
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

# Rules that bind them

## POL-NAMES [policy, hard]: People see names, never each other's email address

Nobody is shown the email address of another person, in any API answer or mail, including whatever is added later. The one exception in what people see of each other is an item's list of shares, because there the owner typed the address in (the answer to POST /items/{id}/shares is the new entry of that list). Everywhere else a person is shown as: `Former member` if the account is deactivated or deleted; otherwise the full name; if there is none (also an empty or blank one), the part of the email address before the `@`.
- The name shown is computed in o
... [11665 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HIST HIST-01 HIST-02 HIST-03 HIST-04 DM-EVENT ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07
````
<details><summary>result, 13669 chars</summary>

````
# HIST [feature]: History of an item

What happened to an item and who did it. Backend only (backend/).

Rules: the shared ones
In: APP
Contains: DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04

# HIST-01 [behavior]: Read an item's history

When somebody who can open the item (owner, superuser, edit or view share) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per entry of that item, newest first; `by` is the person's name.
- skip (default 0) and limit (default 100) page the data while count is the total; a negative skip or limit, or a limit above 100, is 422.

Rules: the shared ones
In: HIST
Implements: DOM-ACCESS
Depends on: DM-EVENT

# HIST-02 [behavior]: Creating and changing an item is recorded

When an item is created, or saved with a title or description that differs from the stored one, an entry `created` or `changed` by the caller is added; saving without a difference adds none, also when two equal saves run at once.

Rules: the shared ones
In: HIST
Depends on: DM-EVENT

# HIST-03 [behavior]: Sharing and unsharing is recorded

When a share is created, gets another permission or is removed (by the owner, a superuser or the recipient), an entry `shared`, `permission_changed` or `unshared` by the caller is added; a call that changes nothing adds none, also when two equal calls run at once.

Rules: the shared ones
In: HIST
Depends on: DM-EVENT, MANAGE-02, MANAGE-06

# HIST-04 [behavior]: Shares ended by deleting an account are recorded

When an account is deleted (DELETE /users/me or DELETE /users/{user_id}), every item of somebody else that was shared with it gets an entry `unshared` by whoever deleted the account.
- Entries of a deleted account stay and show `Former member`, so a self-deletion reads as `unshared` by `Former member`.
- Deactivating or reactivating an account is not an entry: the shares stay.

Rules: the shared ones
In: HIST
Depends on: DATA-02, DM-EVENT

# DM-EVENT [data_model]: ItemEvent table

Table `itemevent` (model ItemEvent): id UUID; seq, an identity number that orders entries of equal time; item_id (FK item.id, ondelete CASCADE, indexed); actor_id, the person who acted (FK user.id, nullable, ondelete SET NULL, indexed); action (ItemAction, one of the recorded actions); at, timezone aware. The migration adds the table without entries, so items that existed before have an empty history, and is reversible.

Rules: the shared ones
In: HIST
Depends on: DM-SHARE

# ITEM-01 [behavior]: Shared users can 
... [11169 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/users.py; ls app/api/routes app/alembic/versions; cat app/api/main.py
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (31.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/32b7ec65-615a-46b3-a0b2-6d8a085f34c1/tool-results/bb0xwtuqm.txt

Preview (first 2KB):
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlalchemy import BigInteger, Column, Identity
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 80,400p app/models.py
````
<details><summary>result, 3526 chars</summary>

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


# What people do to an item or to who can reach it
class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model of one history entry, removed with its item by the database
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    # Orders entries that carry the same time
    seq: int | None = Field(
        default=None,
        sa_column
... [1026 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py
````
<details><summary>result, 8740 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)


def create_user(*, session: Session, user_create: UserCreate) -> User:
    db_obj = User.model_validate(
        user_create, update={"hashed_password": get_password_hash(user_create.password)}
    )
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj


def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
        # Prevent timing attacks by running password verification even when user doesn't exist
        # This ensures the response time is similar whether or not the email exists
        verify_password(password, DUMMY_HASH)
        return None
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    return db_user


def display_name(user: User | None) -> 
... [6240 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 9421 chars</summary>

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
... [6921 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/private.py; ls app/alembic/versions tests/api/routes; grep -rn "Item\b\|item" app --include=*.py -il; cat tests/utils/item.py tests/conftest.py
````
<details><summary>result, 10474 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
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
        if existing_user and existing_user.id != current_user.id:
   
... [7974 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE-MANAGE MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 DM-SHARE DATA-02 SHARE-MAIL MAIL-01 MAIL-02 --rule-titles; ursus context HIST-02 HIST-01 --checks
````
<details><summary>result, 9484 chars</summary>

````
# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

# MANAGE-01 [behavior]: Owner shares an item by email

When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.
- Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.
- Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.
- A superuser may create a share for any non-owner, including themselves.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.
- Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.
- Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
- Decision: skip
... [6984 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | tail -40; ursus new policy --help | head -40; for i in POL-HISTORY POL-NEW-API DOM-ACCESS DM-EVENT HIST; do ursus show $i; done; cat specgraph/nodes/policies/POL-HISTORY*; ls specgraph/nodes/*; ls .git/hooks | grep -v sample; cat backend/app/alembic/versions/2ef9996bc621*
````
<details><summary>result, 10861 chars</summary>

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
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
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
      --ve
... [8361 more characters]
````
</details>

I've read the code and graph, and I'm now writing the archive rules into the graph before changing any code.


**11. Bash** 
````
cd /work/full-stack-fastapi-template
set -e
T='cd backend && pytest tests/api/routes/test_item_archive.py'
ursus new feature ARCH --title "Archive items" --parent APP --description "Putting items away without deleting them. Backend only (backend/)."
ursus new policy POL-OWNER --title "Editors work on the content, the rest is the owner's" --severity hard --link constrains:APP \
 --statement "People with \`edit\` work on the content of an item, that is its title and description. Everything else about an item, such as whether it is put away, who gets to see it and who is in charge of it, is up to the owner and superusers. This holds for whatever is added to items later." \
 --constraint "The one exception is that any user may remove their own share of an item that is not archived." \
 --verification "$T::test_only_owner_and_superuser_archive_and_restore $T::test_editor_changes_content_only" --assert "edit and view users and strangers get 403 on archive and restore" --assert "an editor changes title and description but cannot archive, share or set archived_at or the owner"
ursus new policy POL-ARCHIVE --title "Archived items are out of the way and frozen" --severity hard --link constrains:APP \
 --statement "What is archived is out of the way for everyone, superusers included: it is in no list of items and counts in no number, including lists and numbers added later; only a request that asks for the archive gets it. An archived item is frozen: whoever could open it still can, by its address, but nothing about it can be changed by anyone, superusers included, through any endpoint, including ones added later. Such a request is answered with 409 \`Item is archived\`. Only restoring and deleting it are possible." \
 --constraint "The 409 comes after 404 and 403 and before anything else is looked up (share, user by email), also when the request would have changed nothing." \
 --constraint "The check and the change are made under a lock on the item row, so that no change can slip in while the item is being archived." \
 --constraint "Deleting an account is not a change to an item in this sense: its shares end and are recorded also on archived items, and its own items are deleted, archived or not." \
 --verification "$T::test_archived_item_is_in_no_list $T::test_archived_item_is_frozen $T::test_account_deletion_reaches_archived_items $T::test_change_waits_for_a_concurrent_archive" --assert "no list or count without archived=true includes an archived item, for owners, recipients and superusers" --assert "every change is 409 for owner, superuser and editor, and nothing changes or is recorded" --assert "403 and 404 come before 409" --assert "account deletion still ends and records shares of archived items" --assert "a change that runs while the item is being archived is refused"
ursus new data_model DM-ARCH --title "Item.archived_at" --parent ARCH \
 --statement "Item has \`archived_at\`, timezone aware and nullable, null as long as the item is not archived. E
... [3279 more characters]
````
<details><summary>result, 5532 chars</summary>

````
created nodes/features/ARCH.json
created nodes/policies/POL-OWNER.json
created nodes/policies/POL-ARCHIVE.json
created nodes/data-models/DM-ARCH.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
edited
edited
edited
# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items (archived ones in neither case), newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# MANAGE-06 [behavior]: Recipients can remove themselves

When a user with a view or edit share calls DELETE /items/{id}/shares/{their own user_id}, their share is removed with 200; other shares stay.
- Response as for the owner removing a share: Message `Share removed successfully`.
--- links out:
depends_on	MANAGE-05	Owner ends a share
--- linked from:
contains	SHARE-MANAGE	Share management endpoints
depends_on	HIST-03	Sharing and unsharing is recorded

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# ITEM-06 [behavior]: scope=shared lists items others shared with me

When GET /items/?scope=shared is called, `data` holds only items the c
... [3032 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit ITEM-04 --constraint "\`access\` is the caller's level also on an archived item; that such an item is frozen is told by \`archived_at\`."
ursus edit MANAGE-06 --replace 'calls DELETE /items/{id}/shares/{their own user_id}, their share is removed' 'calls DELETE /items/{id}/shares/{their own user_id} and the item is not archived, their share is removed'
ursus affected --since HEAD; ursus check --strict
ursus context ARCH ARCH-01 ARCH-02 DM-ARCH POL-ARCHIVE POL-OWNER --rule-titles
````
<details><summary>result, 7735 chars</summary>

````
edited
edited
Changed: DOM-ACCESS, ITEM-04, ITEM-05, MANAGE-06, POL-HISTORY, ARCH, POL-OWNER, POL-ARCHIVE, DM-ARCH, ARCH-01, ARCH-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS
HIST-03	Sharing and unsharing is recorded	via MANAGE-06

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 27 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 27 nodes
POL-OWNER	Editors work on the content, the rest is the owner's	binds 27 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 27 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
ok: 0 error(s), 0 warning(s)
# ARCH [feature]: Archive items

Putting items away without deleting them. Backend only (backend/).

Rules: POL-NAMES, POL-NEW-API, POL-HISTORY, POL-OWNER, POL-ARCHIVE
In: APP
Contains: ARCH-01, ARCH-02, DM-ARCH

# ARCH-01 [behavior]: Owner archives and restores an item

When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the answer is 200 with the item, archived_at being the time of archiving or null; anyone else gets 403 and nothing changes.
- Archiving an archived item or restoring one that is not archived answers 200 with the item as it is, keeps archived_at and adds no history entry, also when two equal calls run at once.
- An actual change adds the history entry `archived` or `restored` by the caller.
- Shares are kept while an item is archived and work again after restoring.

Rules: POL-NAMES, POL-NEW-API, POL-HISTORY, POL-OWNER, POL-ARCHIVE
In: ARCH
Implements: DOM-ACCESS
Depends on: DM-ARCH, DM-EVENT

# ARCH-02 [behavior]: The archive is listed only on request

When GET /items/?archived=true is called, data and count hold the archived items instead of the others, chosen by scope and caller exactly as without it; archived=false is the same as leaving it out.
- GET /items/ is an existing list, so its limit stays as it is with archived=true too.

Rules: POL-NAMES, POL-NEW-API, POL-HISTORY, POL-OWNER, POL-ARCHIVE
In: ARCH
Depends on: DM-ARCH, ITEM-06, ITEM-07

# DM-ARCH [data_model]: Item.archived_at

Item has `archived_at`, timezone aware and nullable, null as long as the item is not archived. Every item the API returns carries it. Only archiving and restoring set it:
... [5235 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'E'
import re
def sub(f, old, new, count=1):
    s=open(f).read(); assert s.count(old)>=1,(f,old); s=s.replace(old,new,count); open(f,'w').write(s)
f='app/models.py'
sub(f,"from sqlalchemy import BigInteger, Column, Identity\n","from sqlalchemy import BigInteger, Column, DateTime, Identity\n")
sub(f,'''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User''','''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Set while the item is archived
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore
    )
    owner: User''')
sub(f,'''    created_at: datetime | None = None
    access: ItemAccess
''','''    created_at: datetime | None = None
    archived_at: datetime | None = None
    access: ItemAccess
''')
sub(f,'''    unshared = "unshared"
''','''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
f='app/crud.py'
sub(f,'''def _item_access(''','''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore an item. Only an actual change is written and recorded.

    The caller loads `db_item` with a row lock, so that the comparison holds.
    """
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        action = ItemAction.archived if archived else ItemAction.restored
        _record_item_event(
            session, item_id=db_item.id, actor_id=actor_id, action=action
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def _item_access(''')
f='app/api/routes/items.py'
sub(f,'''    return ItemPublic.model_validate(item, update={"access": access})
''','''    return ItemPublic.model_validate(item, update={"access": access})


def get_item_and_access(
    session: SessionDep, current_user: User, id: uuid.UUID, *, lock: bool = False
) -> tuple[Item, ItemAccess | None]:
    """
    Load an item and the user's access to it, or raise 404.

    Every route that changes an item passes `lock`: the row stays locked until
    the commit, so that it cannot be archived in between. New shares and history
    entries of other transactions are not blocked.
    """
    item = session.get(
        Item, id, with_for_update={"key_share": True} if lock else None
    )
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    return item, access


def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item. Call it after the permission check.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
''')
sub(f,'''    scope: Literal["shared", "all"] | Non
... [4770 more characters]
````
<details><summary>result, 2275 chars</summary>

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
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.archived_at'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/d299a9818021_add_archived_at_to_item.py ...  done
"""Add archived_at to item

Revision ID: d299a9818021
Revises: 2ef9996bc621
Create Date: 2026-12-24 15:33:24.760987

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'd299a9818021'
down_revision = '2ef9996bc621'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=True))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('item', 'archived_at')
    # ### end Alembic commands ###
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i '/^import sqlmodel.sql.sqltypes$/d;/# ### .*Alembic/d' app/alembic/versions/d299a9818021*; alembic upgrade head 2>&1 | tail -2; alembic check 2>&1 | tail -1
ls tests/scripts; sed -n 1,90p tests/api/routes/test_item_history.py; grep -n "def test_history_concurrent" -A50 tests/api/routes/test_item_history.py; grep -rn "alembic\|downgrade" tests | head
````
<details><summary>result, 6452 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 2ef9996bc621 -> d299a9818021, Add archived_at to item
No new upgrade operations detected.
__init__.py
import uuid
from collections.abc import Callable, Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import httpx
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, delete, select, update

from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, ItemShare, SharePermission, User
from tests.api.routes.test_item_shares import (
    add_share,
    headers_for,
    make_item,
    make_user,
)

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


def history(
    client: TestClient, headers: dict[str, str], item_id: object, **params: int
) -> httpx.Response:
    return client.get(f"{ITEMS}/{item_id}/history", headers=headers, params=params)


def entries(db: Session, item_id: uuid.UUID) -> list[tuple[str, uuid.UUID | None]]:
    """The stored entries, oldest first."""
    db.expire_all()
    statement = (
        select(ItemEvent)
        .where(ItemEvent.item_id == item_id)
        .order_by(col(ItemEvent.seq))
    )
    return [(e.action, e.actor_id) for e in db.exec(statement).all()]


def create_item(client: TestClient, headers: dict[str, str]) -> uuid.UUID:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    assert response.status_code == 200
    return uuid.UUID(response.json()["id"])


def share(
    client: TestClient,
    headers: dict[str, str],
    item_id: object,
    user: User,
    permission: str,
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=headers,
        json={"email": user.email, "permission": permission},
    )
    assert response.status_code == 200


def test_history_of_everything_done_to_an_item(client: TestClient, db: Session) -> None:
    owner = make_user(db, full_name="Olive Owner")
    editor = make_user(db, full_name="Eddie Editor")
    admin = make_user(db, full_name="Ada Admin", is_superuser=True)
    as_owner = headers_for(client, db, owner)
    as_editor = headers_
... [3952 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend
grep -n "def while_uncommitted" -A28 tests/api/routes/test_item_history.py; grep -n "def make_item\|def make_user\|def headers_for\|def add_share" -A14 tests/api/routes/test_item_shares.py
````
<details><summary>result, 2428 chars</summary>

````
284:def while_uncommitted(
285-    statement: Any, request: Callable[[], httpx.Response]
286-) -> httpx.Response:
287-    """Send the request while another transaction holds the statement's rows."""
288-    with Session(engine) as other:
289-        other.exec(statement)
290-        with ThreadPoolExecutor(max_workers=1) as pool:
291-            future = pool.submit(request)
292-            with pytest.raises(TimeoutError):
293-                future.result(timeout=1)
294-            other.commit()
295-            return future.result(timeout=10)
296-
297-
298-def test_history_concurrent_equal_change_counts_once(
299-    client: TestClient, db: Session
300-) -> None:
301-    item, owner = make_item(db)
302-    headers = headers_for(client, db, owner)
303-    before = entries(db, item.id)
304-    response = while_uncommitted(
305-        update(Item).where(col(Item.id) == item.id).values(title="Same"),
306-        lambda: client.put(
307-            f"{ITEMS}/{item.id}", headers=headers, json={"title": "Same"}
308-        ),
309-    )
310-    assert response.status_code == 200
311-    assert entries(db, item.id) == before
312-
42:def make_user(
43-    db: Session,
44-    *,
45-    full_name: str | None = None,
46-    is_active: bool = True,
47-    is_superuser: bool = False,
48-) -> User:
49-    user_in = UserCreate(
50-        email=random_email(),
51-        password=random_lower_string(),
52-        full_name=full_name,
53-        is_active=is_active,
54-        is_superuser=is_superuser,
55-    )
56-    return crud.create_user(session=db, user_create=user_in)
--
59:def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
60-    return authentication_token_from_email(client=client, email=user.email, db=db)
61-
62-
63:def make_item(db: Session) -> tuple[Item, User]:
64-    item = create_random_item(db)
65-    return item, db.get_one(User, item.owner_id)
66-
67-
68:def add_share(
69-    db: Session,
70-    item: Item,
71-    user: User,
72-    permission: SharePermission = SharePermission.view,
73-) -> None:
74-    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
75-    db.commit()
76-
77-
78-def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
79-    db.expire_all()
80-    statement = select(ItemShare).where(ItemShare.item_id == item.id)
81-    return {share.user_id: share.permission for share in db.exec(statement).all()}
82-
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/api/routes/test_item_archive.py <<'E'
import uuid
from collections.abc import Generator
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import httpx
import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app.models import Item, SharePermission, User, get_datetime_utc
from tests.api.routes.test_item_history import (
    ITEMS,
    USERS,
    entries,
    while_uncommitted,
)
from tests.api.routes.test_item_shares import (
    add_share,
    headers_for,
    make_item,
    make_user,
    shares_of,
)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


class Shared:
    """An item with its owner, an editor, a viewer, a superuser and a stranger."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.item, self.owner = make_item(db)
        self.item_id = self.item.id
        self.url = f"{ITEMS}/{self.item_id}"
        self.editor = make_user(db)
        self.viewer = make_user(db)
        admin = make_user(db, is_superuser=True)
        stranger = make_user(db)
        add_share(db, self.item, self.editor, SharePermission.edit)
        add_share(db, self.item, self.viewer)
        self.as_owner = headers_for(client, db, self.owner)
        self.as_editor = headers_for(client, db, self.editor)
        self.as_viewer = headers_for(client, db, self.viewer)
        self.as_admin = headers_for(client, db, admin)
        self.as_stranger = headers_for(client, db, stranger)
        self.admin_id = admin.id


def archive(db: Session, item_id: uuid.UUID) -> None:
    db.exec(
        update(Item)
        .where(col(Item.id) == item_id)
        .values(archived_at=get_datetime_utc())
    )
    db.commit()


def state(db: Session, item_id: uuid.UUID) -> dict[str, Any]:
    db.expire_all()
    return db.get_one(Item, item_id).model_dump()


def test_archive_and_restore(client: TestClient, db: Session) -> None:
    s = Shared(client, db)
    before_shares = shares_of(db, s.item)
    expected: list[tuple[str, uuid.UUID | None]] = entries(db, s.item_id)

    for headers, actor_id in ((s.as_owner, s.owner.id), (s.as_admin, s.admin_id)):
        response = client.post(f"{s.url}/archive", headers=headers)
        assert response.status_code == 200
        archived = response.json()
        assert archived["id"] == str(s.item_id)
        assert archived["access"] == "owner"
        assert datetime.fromisoformat(archived["archived_at"]).tzinfo
        again = client.post(f"{s.url}/archive", headers=headers)
        assert again.status_code == 200
        assert again.json() == archived
        expected.append(("archived", actor_id))
        assert entries(db, s.item_id) == expected

        response = client.post(f"{s.url}/
... [11435 more characters]
````
<details><summary>result (error), 3455 chars</summary>

````
Exit code 1
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 13 warnings
tests/api/routes/test_item_history.py: 21 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_history.py: 21 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
137 passed, 208 warnings in 59.74s
app/models.py:98: error: Unused "type: ignore" comment  [unused-ignore]
app/api/routes/item_history.py:9: error: Module "app.api.routes.item_shares" does not explicitly export attribute "get_item_and_access"  [attr-defined]
Found 2 errors in 2 files (checked 21 source files)
warning[unused-type-ignore-comment]: Unused blanket `type: ignore` directive
  --> app/models.py:98:43
   |
98 |         sa_type=DateTime(timezone=True),  # type: ignore
   |                                           ^^^^^^^^^^^^^^
help: Remove the unused suppression comment
   |
97 |         default=None,
   -         sa_type=DateTime(timezone=True),  # type: ignore
9
... [955 more characters]
````
</details>

All 137 tests pass. I'm now fixing two type-check errors and the formatting, then checking that the new tests fail when the behaviour is broken.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i 's|        sa_type=DateTime(timezone=True),  # type: ignore|        sa_type=DateTime(timezone=True),|' app/models.py
sed -i 's|from app.api.routes.item_shares import get_item_and_access|from app.api.routes.items import get_item_and_access|' app/api/routes/item_history.py
ruff check --fix app tests/api/routes/test_item_archive.py; ruff format app tests/api/routes/test_item_archive.py
mypy app; ty check app; ruff check app; ruff format app --check; git diff app/api/routes/item_history.py app/api/routes/item_shares.py
cat > /tmp/mut.py <<'E'
import subprocess, sys
M=[
("app/api/routes/items.py",'    ensure_not_archived(item)\n    item = crud.update_item','    item = crud.update_item'),
("app/api/routes/item_shares.py",'    ensure_not_archived(item)\n    recipient','    recipient'),
("app/api/routes/item_shares.py",'    ensure_not_archived(item)\n    removed','    removed'),
("app/api/routes/item_shares.py",'access = get_item_and_access(session, current_user, id, lock=True)\n    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    ensure','access = get_item_and_access(session, current_user, id)\n    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    ensure'),
("app/api/routes/item_shares.py",'access = get_item_and_access(session, current_user, id, lock=True)\n    # Without','access = get_item_and_access(session, current_user, id)\n    # Without'),
("app/api/routes/items.py",'id, lock=True)\n    if access not in','id)\n    if access not in'),
("app/api/routes/items.py",'id, lock=True)\n    if access != ItemAccess.owner','id)\n    if access != ItemAccess.owner'),
("app/api/routes/items.py",'    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    item = crud.set_item','    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    item = crud.set_item'),
("app/api/routes/items.py",'archived_at.is_not(None) if archived else archived_at.is_(None)','archived_at.is_not(None) if archived else col(Item.id).is_not(None)'),
("app/api/routes/items.py",'count_statement = select(func.count()).select_from(Item).where(*filters)','count_statement = select(func.count()).select_from(Item).where(*filters[1:])'),
("app/api/routes/items.py",'filters += [is_shared_with_me, ~is_own]','filters = [is_shared_with_me, ~is_own]'),
("app/crud.py",'if (db_item.archived_at is not None) != archived:','if True:'),
("app/crud.py",'action = ItemAction.archived if archived else ItemAction.restored','action = ItemAction.changed'),
]
for f,a,b in M:
    s=open(f).read(); assert a in s,a
    open(f,'w').write(s.replace(a,b,1))
    r=subprocess.run("pytest -q -p no:warnings tests/api/routes/test_item_archive.py",shell=True,capture_output=True,text=True)
    open(f,'w').write(s
... [118 more characters]
````
<details><summary>result, 2763 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/32b7ec65-615a-46b3-a0b2-6d8a085f34c1/tasks/bvfy5hhzk.output]
-    access = crud.get_item_access(session=session, user=current_user, item=item)
-    return item, access
-
-
 def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
     """
     Send the share notification. Runs in the background and never raises.
@@ -64,9 +54,10 @@ def create_item_share(
     """
     Share an item with a user, or change the permission of an existing share.
     """
-    item, access = get_item_and_access(session, current_user, id)
+    item, access = get_item_and_access(session, current_user, id, lock=True)
     if access != ItemAccess.owner:
         raise HTTPException(status_code=403, detail="Not enough permissions")
+    ensure_not_archived(item)
     recipient = crud.get_user_by_email(session=session, email=share_in.email)
     if not recipient or not recipient.is_active:
         raise HTTPException(status_code=404, detail="User not found")
@@ -146,11 +137,12 @@ def delete_item_share(
     """
     Remove a share. Recipients may remove their own.
     """
-    _, access = get_item_and_access(session, current_user, id)
+    item, access = get_item_and_access(session, current_user, id, lock=True)
     # Without ownership, only one's own existing share (some access) may go
     is_own_share = access is not None and user_id == current_user.id
     if access != ItemAccess.owner and not is_own_share:
         raise HTTPException(status_code=403, detail="Not enough permissions")
+    ensure_not_archived(item)
     removed = crud.delete_item_share(
         session=session, item_id=id, user_id=user_id, actor_id=current_user.id
     )
1 app/api/routes/items.py '    item = crud.update_item' 2 failed, 11 passed in 16.07s
1 app/api/routes/item_shares.py '    recipient' 2 failed, 11 passed in 23.20s
1 app/api/routes/item_shares.py '    removed' 2 failed, 11 passed in 21.91s
1 app/api/routes/item_shares.py 'access = get_item_and_access(session, current_user, id)\n    ' 1 failed, 12 passed in 21.00s
Command did not complete within its 120s timeout and was moved to the background (ID: bvfy5hhzk). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/32b7ec65-615a-46b3-a0b2-6d8a085f34c1/tasks/bvfy5hhzk.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. I
... [263 more characters]
````
</details>

**18. Bash** 
````
sleep 110; cat /tmp/claude-0/-work-full-stack-fastapi-template/32b7ec65-615a-46b3-a0b2-6d8a085f34c1/tasks/bvfy5hhzk.output | tail -15
````
<details><summary>result, 1204 chars</summary>

````
     if access != ItemAccess.owner and not is_own_share:
         raise HTTPException(status_code=403, detail="Not enough permissions")
+    ensure_not_archived(item)
     removed = crud.delete_item_share(
         session=session, item_id=id, user_id=user_id, actor_id=current_user.id
     )
1 app/api/routes/items.py '    item = crud.update_item' 2 failed, 11 passed in 16.07s
1 app/api/routes/item_shares.py '    recipient' 2 failed, 11 passed in 23.20s
1 app/api/routes/item_shares.py '    removed' 2 failed, 11 passed in 21.91s
1 app/api/routes/item_shares.py 'access = get_item_and_access(session, current_user, id)\n    ' 1 failed, 12 passed in 21.00s
1 app/api/routes/item_shares.py 'access = get_item_and_access(session, current_user, id)\n    ' 1 failed, 12 passed in 23.59s
1 app/api/routes/items.py 'id)\n    if access not in' 1 failed, 12 passed in 21.98s
1 app/api/routes/items.py 'id)\n    if access != ItemAccess.owner' 2 failed, 11 passed in 24.91s
1 app/api/routes/items.py '    if access not in (ItemAccess.owner, ItemAccess.edit):\n  ' 1 failed, 12 passed in 21.69s
1 app/api/routes/items.py 'archived_at.is_not(None) if archived else col(Item.id).is_no' 1 failed, 12 passed in 17.66s
````
</details>

**19. Bash** 
````
sleep 100; tail -4 /tmp/claude-0/-work-full-stack-fastapi-template/32b7ec65-615a-46b3-a0b2-6d8a085f34c1/tasks/bvfy5hhzk.output
````
<details><summary>result, 115 chars</summary>

````
?? ../specgraph/nodes/policies/POL-ARCHIVE.json
?? ../specgraph/nodes/policies/POL-OWNER.json

[exited with code 0]
````
</details>

**20. Read** 
````
{
 "file_path": "/tmp/claude-0/-work-full-stack-fastapi-template/32b7ec65-615a-46b3-a0b2-6d8a085f34c1/tasks/bvfy5hhzk.output"
}
````
<details><summary>result, 5698 chars</summary>

````
1	All checks passed!
2	2 files reformatted, 20 files left unchanged
3	Success: no issues found in 21 source files
4	All checks passed!
5	All checks passed!
6	21 files already formatted
7	diff --git a/backend/app/api/routes/item_history.py b/backend/app/api/routes/item_history.py
8	index d4c2b33..07f08cb 100644
9	--- a/backend/app/api/routes/item_history.py
10	+++ b/backend/app/api/routes/item_history.py
11	@@ -6,7 +6,7 @@ from sqlmodel import col, func, select
12	 
13	 from app import crud
14	 from app.api.deps import CurrentUser, SessionDep
15	-from app.api.routes.item_shares import get_item_and_access
16	+from app.api.routes.items import get_item_and_access
17	 from app.models import ItemEvent, ItemEventPublic, ItemHistoryPublic, User
18	 
19	 router = APIRouter(prefix="/items", tags=["items"])
20	diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
21	index 104625c..d4d3189 100644
22	--- a/backend/app/api/routes/item_shares.py
23	+++ b/backend/app/api/routes/item_shares.py
24	@@ -7,9 +7,9 @@ from sqlmodel import col, func, select
25	 
26	 from app import crud
27	 from app.api.deps import CurrentUser, SessionDep
28	+from app.api.routes.items import ensure_not_archived, get_item_and_access
29	 from app.core.config import settings
30	 from app.models import (
31	-    Item,
32	     ItemAccess,
33	     ItemShare,
34	     ItemShareCreate,
35	@@ -25,16 +25,6 @@ logger = logging.getLogger(__name__)
36	 router = APIRouter(prefix="/items", tags=["items"])
37	 
38	 
39	-def get_item_and_access(
40	-    session: SessionDep, current_user: User, id: uuid.UUID
41	-) -> tuple[Item, ItemAccess | None]:
42	-    item = session.get(Item, id)
43	-    if not item:
44	-        raise HTTPException(status_code=404, detail="Item not found")
45	-    access = crud.get_item_access(session=session, user=current_user, item=item)
46	-    return item, access
47	-
48	-
49	 def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
50	     """
51	     Send the share notification. Runs in the background and never raises.
52	@@ -64,9 +54,10 @@ def create_item_share(
53	     """
54	     Share an item with a user, or change the permission of an existing share.
55	     """
56	-    item, access = get_item_and_access(session, current_user, id)
57	+    item, access = get_item_and_access(session, current_user, id, lock=True)
58	     if access != ItemAccess.owner:
59	         raise HTTPException(status_code=403, detail="Not enough p
... [3198 more characters]
````
</details>

All 13 deliberate breakages were caught by the new tests. Next come the work log, the graph checks, the full suite and the commit.


**21. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit POL-HISTORY --replace 'each of the five actions is recorded' 'each action on content and shares is recorded'
ursus check --strict; ursus fmt --check; echo fmt=$?
mkdir -p /work/handoff
cat > /work/handoff/worklog.md <<'E'
# Work log: item archive

- (minor, guess/graph conflict) DOM-ACCESS and MANAGE-06 let any recipient remove their own share; the request says an archived item cannot be changed by anyone, only restored or deleted. Followed the request: self-removal on an archived item is 409, and both nodes now say so.
- (minor, guess) Deleting an account ends shares on archived items (DATA-02 needs the deletion to succeed). Treated as not being a change to the item; recorded in history as before (POL-ARCHIVE).
- (minor, guess) POL-NEW-API caps new lists at 100 but exempts the existing GET /items/. Read `?archived=true` as that existing list, so no cap (ARCH-02).
E
cd backend && pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app; ruff format app --check; ruff check tests; ruff format --check tests; alembic check 2>&1 | tail -1
cd ..; git diff --stat; git status --short frontend
````
<details><summary>result, 1132 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
fmt=0
........................................................................ [ 52%]
.................................................................        [100%]
137 passed in 48.23s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
21 files already formatted
All checks passed!
19 files already formatted
No new upgrade operations detected.
 backend/app/api/routes/item_history.py    |  2 +-
 backend/app/api/routes/item_shares.py     | 18 ++-----
 backend/app/api/routes/items.py           | 84 ++++++++++++++++++++++++-------
 backend/app/crud.py                       | 20 ++++++++
 backend/app/models.py                     | 10 +++-
 specgraph/graph.json                      | 30 +++++++++++
 specgraph/nodes/behaviors/ITEM-04.json    |  3 +-
 specgraph/nodes/behaviors/ITEM-05.json    |  2 +-
 specgraph/nodes/behaviors/MANAGE-06.json  |  2 +-
 specgraph/nodes/domain/DOM-ACCESS.json    |  2 +-
 specgraph/nodes/features/APP.json         |  3 +-
 specgraph/nodes/policies/POL-HISTORY.json | 10 +++-
 12 files changed, 147 insertions(+), 39 deletions(-)
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template
git add backend specgraph && git commit -q -F - <<'E'
Add archiving of items

Owners and superusers can archive and restore items. Archived items are
in no list unless ?archived=true is asked for, and are frozen: changes
answer 409 until they are restored or deleted.

Open decisions:
- Recipients cannot remove their own share of an archived item (409); alternative: allow leaving. DOM-ACCESS was "any user may remove their own share", now "... (while the item is not archived)"; the request allows only restore and delete (POL-ARCHIVE, MANAGE-06).
- DOM-ACCESS was "edit may read and change", now "edit may read and change title and description" (POL-OWNER).
- Account deletion still ends and records shares of archived items; alternative: keep or block them (POL-ARCHIVE).
- Archiving and restoring are history entries `archived` and `restored` (POL-HISTORY, ARCH-01).
- A request on an archived item that would change nothing is also 409; alternative: 200 (POL-ARCHIVE).
- `access` on an archived item stays the caller's level; alternative: report it as view (ITEM-04).
- GET /items/?archived=true has no limit cap, as the existing list; alternative: max 100 (ARCH-02).
E
ursus sync --code backend; ursus check --strict; git status --short; git log --oneline | head -1
````
<details><summary>result, 105 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
bc15412 Add archiving of items
````
</details>

Archiving is built in the backend and committed as one commit, `bc15412`, with code, migration, tests and spec graph together.

**What you get**
- `POST /items/{id}/archive` and `/restore` for owners and superusers. Both answer 200 with the item, and repeating them changes nothing.
- Items have a new `archived_at` field, added by a reversible migration.
- `GET /items/?archived=true` returns the archive instead of the normal list, with every `scope`. Without it, archived items are neither listed nor counted.
- Changes to an archived item, including sharing and unsharing, give 409 `Item is archived`. It can still be opened, restored and deleted.
- Your two rules ("out of the way and frozen" and "editors only touch title and description") are in the graph as product-wide policies, so they also bind features added later.

**What I decided for you**
- **Leaving a shared item:** someone it was shared with can't remove their own share while it is archived (409). This narrows the earlier rule that anyone may always do that.
- **Account deletion:** deleting an account still ends its shares on archived items, and deletes the items it owns, archived ones included.
- **History:** archiving and restoring appear in the item's history as `archived` and `restored`.
- **No-op requests:** a request on an archived item that would change nothing also gets 409.
- **Access field:** `access` on an archived item still shows the person's normal level; `archived_at` is what tells a client it is frozen.
- **List limit:** the archive list has no 100-entry cap, the same as the existing item list.

**Checks**
- `pytest`: 137 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences between models and migrations.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code backend`: clean.
- I broke the new behaviour 13 ways on purpose (removing the 409, the row locks, the list filter and so on), and the new tests caught every one.

I didn't touch the frontend or regenerate its client, so it has no archive controls yet. The work log is in `/work/handoff/worklog.md`.
