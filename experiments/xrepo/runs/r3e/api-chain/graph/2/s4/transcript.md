# 2 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git status --short; git log --oneline | head -5; ls -a . specgraph specgraph/* backend backend/app backend/app/api/routes backend/tests backend/tests/* /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16240 chars</summary>

````
0527f92 Add comments on items and a setting to switch mails off
8f0fd53 Add an archive for items
5560014 Add item history and stop showing people's email addresses
8050988 Initial commit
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
node_modules
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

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
.mypy_cache
.pytest_cache
.ruff_cache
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

backend/app/api/routes:
.
..
__init__.py
item_comments.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py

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
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request chang
... [13740 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; ursus check --strict
````
<details><summary>result, 11738 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Owners archive an item
    ARCH-02 [behavior]: Owners restore an item
    ARCH-03 [behavior]: archived=true lists the archive
    DM-ARCHIVE [data_model]: Items carry archived_at
  COMMENT [feature]: Comments on items
    COMMENT-01 [behavior]: Read an item's comments
    COMMENT-02 [behavior]: Add a comment
    COMMENT-03 [behavior]: Delete a comment
    COMMENT-04 [behavior]: Commented people and the owner get a mail
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Item and share requests are recorded
    HIST-03 [behavior]: Deleting an account records unshared
  NAMES [feature]: People are shown by name
    NAME-01 [behavior]: User records of others hide the address
    NAME-02 [behavior]: Sending back a shown record changes no stored name or address
    NAME-03 [behavior]: Password recovery preview names the person
  NOTIFY [feature]: Mail settings
    DM-NOTIFY [data_model]: Users carry email_notifications
    NOTIFY-01 [behavior]: People switch mails off in /users/me
    NOTIFY-02 [behavior]: The test mail respects the setting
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
      MANAGE-03 [behavior]: Sharing with
... [9238 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/users.py
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (39.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/8ddf4555-723b-4d9e-9279-812df3392cc3/tool-results/bobrn3dbd.txt

Preview (start and end):
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
[… 37.3KB omitted …]
        if existing_user and existing_user.id != user_id:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )

    if user_id != current_user.id:
        # Clients send back what they were shown about somebody else: a null
        # email and the displayed name must not overwrite the stored values
        ignored = set()
        if user_in.email is None:
            ignored.add("email")
        if user_in.full_name == crud.display_name(db_user):
            ignored.add("full_name")
        user_in = UserUpdate.model_validate(
            user_in.model_dump(exclude_unset=True, exclude=ignored)
        )

    db_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)
    return crud.to_user_public(user=db_user, viewer=current_user)


@router.delete("/{user_id}", dependencies=[Depends(get_current_active_superuser)])
def delete_user(
    session: SessionDep, current_user: CurrentUser, user_id: uuid.UUID
) -> Message:
    """
    Delete a user.
    """
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user == current_user:
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    crud.delete_user_account(session=session, user=user, actor_id=current_user.id)
    return Message(message="User deleted successfully")
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/main.py app/api/deps.py app/api/routes/item_comments.py app/api/routes/private.py pyproject.toml scripts/*lint* scripts/test*; ls app/email-templates/* app/alembic/versions tests/api/routes; cat ../.pre-commit-config.yaml
````
<details><summary>result, 20539 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / template_name
    ).read_text()
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")


def generate_test_email(email_to: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Test email"
    html_content = render_email_template(
        template_name="test_email.html",
        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            # The template is not aut
... [18039 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py
````
<details><summary>result, 7828 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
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
    # Left out means unchanged. There is no "no value" for it
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def _not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("Must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mails except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required. Shown to anybody but the
# user themself, email is null and full_name is the name from 
... [5328 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py
````
<details><summary>result, 12275 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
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


def display_name(user: User | None) -> str:
    """
    How a person is shown to other people. Never the whole email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rpartition("@")[0]


def to_user_public(*, user: User, viewer: User) -> UserPublic:
    if user.id == viewer.id:
        return UserPublic.model_validate(user)
    return UserPublic.model_validate(
        user,
        update={
            "email": None,
            "full_name": display_name(user),
            "email_notifications": None,
        },
    )


def wants_notification(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether a mail about what `actor_id` did may go to the user.

    Every mail except those about the account itself asks this.
    """
    return user.is_active and user.email_notifications and user.id != actor_id


def has_opted_out(*, session: Session, email: str) -> bool:
    """
    Whether a
... [9775 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py 
````
<details><summary>result, 12329 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_item_and_access,
    refuse_if_archived,
)
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemHistoryPublic,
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
    with you. `all`: own items and items shared with you. Archived items are
    left out; with `archived` only they are returned.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    is_archived = col(Item.archived_at).is_not(None)
    filters: list[ColumnElement[bool]] = [is_archived if archived else ~is_archived]
    if scope == "shared":
        filters += [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters.append(or_(is_own, is_shared_with_me))
    elif not current_user.is_superuser:
        filters.append(is_own)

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


@router.get("/{id}
... [9829 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/login.py app/email-templates/item_shared.html | head -500
````
<details><summary>result, 18414 chars</summary>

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
def read_users(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [
        crud.to_user_public(user=user, viewer=current_user) for user in users
    ]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(
    *, session: SessionDep, current_user: CurrentUser, user_in: UserCreate
) -> Any:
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
    return crud.to_user_public(user=user, viewer=current_user)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
       
... [15914 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context POL-BACKEND ITEM-02 ITEM-04 ITEM-05 MANAGE-02 MANAGE-05 MANAGE-06 DATA-02 HIST-02 HIST-03 NOTIFY-01 MAIL-01 DM-NOTIFY DM-EVENT ARCH-01 NAME-02 --checks > /dev/null; ursus context DM-EVENT HIST-01 HIST-02 HIST-03 ITEM-02 ITEM-04 MANAGE-02 MANAGE-05 MANAGE-06 DATA-02 NOTIFY-01 DM-NOTIFY NAME-02 MAIL-01
````
<details><summary>result, 20062 chars</summary>

````
# DM-EVENT [data_model]: ItemEvent table

Table itemevent (model ItemEvent): id, item_id (removed with the item by database cascade), actor_id (who did it, set to null when that account is deleted), action (created, changed, shared, permission_changed, unshared, archived, restored, commented, comment_deleted), created_at (timezone aware). Its Alembic revision follows c7da77eb8a43, only creates and drops this table and adds no events: items that existed before have an empty history.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: HISTORY

# HIST-01 [behavior]: Read an item's history

When somebody who can open the item calls GET /items/{id}/history they get 200 with {data, count}: one {action, by, at} per event of that item (events about comments only for its owner and those it is shared with), newest first; by is the person's name. count is the total, skip (default 0) and limit (default 100, at most 100) page the data.
- A negative skip or limit, or a limit above 100, is refused with 422.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: HISTORY
Depends on: DM-EVENT

# HIST-02 [behavior]: Item and share requests are recorded

Creating an item records created; a save that changes a value records changed; a new share records shared, another permission records permission_changed, ending a share (by anybody, the recipient included) records unshared; archiving records archived and restoring records restored. Adding a comment records commented, deleting one comment_deleted. Each is recorded with the caller. Deleting the item removes its history.
- Whether a save changes something is judged against the values stored when it is applied, also when another save is under way.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: HISTORY
Depends on: DM-EVENT

# HIST-03 [behavior]: Deleting an account records unshared

When an account is deleted, by its owner or by a superuser, every item of somebody else that was shared with it records unshared, by whoever deleted the account (shown as Former member when that was the person themself).

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: HISTORY
Depends on: HIST-02

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-
... [17562 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/Dockerfile; python -c "import zoneinfo,importlib.util as u;print(len(zoneinfo.available_timezones()), u.find_spec('tzdata'), 'localtime' in zoneinfo.available_timezones(),zoneinfo.TZPATH)"; which bun uv; cat packages/react-email/package.json package.json; ls packages/react-email packages/react-email/emails; cat packages/react-email/emails/item_shared.tsx; cat backend/tests/conftest.py backend/tests/utils/*.py; head -90 backend/tests/api/routes/test_item_comments.py; cat backend/app/alembic/versions/c4a8* backend/app/alembic/versions/d9b3*; grep -rn "down_revision" backend/app/alembic/versions
````
<details><summary>result, 14696 chars</summary>

````
FROM oven/bun:1 AS frontend-build

WORKDIR /app

COPY package.json bun.lock /app/
COPY frontend/package.json /app/frontend/

WORKDIR /app/frontend

RUN bun install

COPY ./frontend /app/frontend

ARG VITE_API_URL=

RUN bun run build


FROM python:3.14

ENV PYTHONUNBUFFERED=1

# Install uv
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /uvx /bin/

# Compile bytecode
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#compiling-bytecode
ENV UV_COMPILE_BYTECODE=1

# uv Cache
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#caching
ENV UV_LINK_MODE=copy

WORKDIR /app/

# Place executables in the environment at the front of the path
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#using-the-environment
ENV PATH="/app/.venv/bin:$PATH"

# Install dependencies
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-workspace --package app

COPY ./backend/scripts /app/backend/scripts

COPY ./backend/pyproject.toml ./backend/alembic.ini /app/backend/

COPY ./backend/app /app/backend/app

COPY --from=frontend-build /app/backend/app/frontend /app/backend/app/frontend

# Sync the project
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --package app

WORKDIR /app/backend/

CMD ["fastapi", "run", "--workers", "4"]
498 None True ('/usr/share/zoneinfo', '/usr/lib/zoneinfo', '/usr/share/lib/zoneinfo', '/etc/zoneinfo')
/root/.bun/bin/bun
/root/.local/bin/uv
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
 
... [12196 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ARCHIVE NOTIFY ITEM-05 NAME-01 DM-ARCHIVE --rule-titles --checks; ursus show ARCHIVE NOTIFY ITEM-05 MAIL-02 DATA-01 --checks
````
<details><summary>result, 11181 chars</summary>

````
# ARCHIVE [feature]: Put items away

People put items away instead of deleting them, and get them back.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: APP
Contains: ARCH-01, ARCH-02, ARCH-03, DM-ARCHIVE

# NOTIFY [feature]: Mail settings

Which mails the system sends to a person, and how they stop them.

Rules: the shared ones
In: APP
Contains: DM-NOTIFY, NOTIFY-01, NOTIFY-02

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items (in both cases without the archived ones), newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# NAME-01 [behavior]: User records of others hide the address

When the user endpoints (list, read, create, update) answer with somebody else's account, email is null and full_name is the name that person is shown by. One's own record is complete.

Rules: the shared ones, POL-BACKEND
In: NAMES

# DM-ARCHIVE [data_model]: Items carry archived_at

Items have the field archived_at (timezone aware), part of every returned item: null as long as the item is not archived, else when it was archived. Existing and new items are not archived.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: ARCHIVE

# Binding: rules, by title (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions
- DOM-ACCESS [domain]: Item access levels
- DEC-ACCESS [decision]: One function decides item access
- POL-HISTORY [policy]: Everything done to an item is in its history
- POL-NAMES [policy]: Nobody is shown another person's email address
- POL-NEW-API [policy]: Limits and statuses of new parts of the API
- POL-CONTENT [policy]: Edit permission covers title and description only
- POL-ARCHIVE-HIDDEN [policy]: Archived items are in no list and no number
- POL-ARCHIVE-FROZEN [policy]: Archived items are frozen
- POL-COMMENT-PRIVATE [policy]: Superusers learn nothing about comments on others' items
- POL-MAIL [policy]: Mails can be switched off and never report one's own action

Shared rules, which bind every node above: POL-HISTORY, POL-NAMES, POL
... [8681 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
T="cd backend && pytest tests/api/routes/test_tasks.py::"
ursus new feature TASKS --parent APP --title "Who does what by when" --text "Items turn into tasks: somebody is responsible for them, by a certain day." >/dev/null
for r in POL-BACKEND DOM-ACCESS DEC-ACCESS; do ursus link $r constrains TASKS >/dev/null; done

ursus new policy POL-DAY --severity hard --title "A day is the viewer's day" --text "Wherever the product speaks of a day (today, past, due), whatever is added from now on, it means the day where the person is who gets to see it: in that person's time_zone, not the server's, not UTC and not that of whoever set the value. A stored date such as due_on is a calendar date and is shown to everybody as the same date." --link constrains:APP \
 --verification "${T}test_overdue_is_judged_in_the_viewers_time_zone" --assert "the same date is overdue for a viewer east of the date line side and not for one west of it" >/dev/null

ursus new data_model DM-TASK --parent TASKS --title "Items carry assignee_id and due_on" --text "Items have assignee_id (a user; set to null by the database when that account is deleted) and due_on (a date without time). Both are null for new and existing items unless given. Every returned item has assignee_id, due_on and assignee_name, the name of the assignee as people are shown to each other (POL-NAMES), null when nobody is assigned." \
 --verification "cd backend && alembic upgrade head && alembic check && alembic downgrade d9b35c7a1e08 && alembic upgrade head" --assert "the migration matches the model and is reversible" \
 --verification "${T}test_every_returned_item_names_the_assignee" --assert "null at first" --assert "assignee_name on create, read, update, lists, archive and restore" --assert "a name, never an address; Former member when deactivated" >/dev/null

ursus new behavior TASK-01 --parent TASKS --title "Set who does an item and by when" --text "POST /items/ and PUT /items/{id} take assignee_id and due_on like the title: left out means unchanged, null clears. An item can be assigned to its owner or to an active user who has an edit share on it; anyone else (view share, no share, superuser without share, unknown id, deactivated account) is refused with 400 and nothing is saved." \
 --link depends_on:DM-TASK \
 --constraint "Only the owner and superusers change assignee_id and due_on: with an edit share, a request that would change either gets 403 and saves nothing, the title included. Sending the stored values back is no change." \
 --constraint "Only a new assignee is checked: sending the stored assignee_id back is accepted, also when that account is deactivated meanwhile." \
 --constraint "404, 403 and 409 come before the 400. A change of either field is recorded as changed." \
 --verification "${T}test_assign_on_create ${T#cd backend && pytest }test_set_and_clear_like_the_title ${T#cd backend && pytest }test_who_can_be_assigned" --assert "set and cleared by PO
... [5671 more characters]
````
<details><summary>result, 7420 chars</summary>

````
note: TASK-04 depends_on DM-TIMEZONE: there is no node DM-TIMEZONE yet. Create it, or `ursus unlink TASK-04 depends_on DM-TIMEZONE`; until then `ursus check` fails
ok: 0 error(s), 0 warning(s)
Changed: ITEM-04, ITEM-05, DEC-MAIL, POL-ARCHIVE-FROZEN, TASKS, POL-DAY, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, DM-TIMEZONE, TASK-05
Changed, but not in what they say: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04
POL-ARCHIVE-FROZEN	Archived items are frozen	binds 46 nodes
POL-DAY	A day is the viewer's day	binds 46 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# TASKS [feature]: Who does what by when

Items turn into tasks: somebody is responsible for them, by a certain day.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS, POL-HISTORY, POL-NAMES, POL-NEW-API, POL-CONTENT, POL-ARCHIVE-HIDDEN, POL-ARCHIVE-FROZEN, POL-COMMENT-PRIVATE, POL-MAIL
In: APP
Contains: DM-TASK, DM-TIMEZONE, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05

# POL-DAY [policy, hard]: A day is the viewer's day

Wherever the product speaks of a day (today, past, due), whatever is added from now on, it means the day where the person is who gets to see it: in that person's time_zone, not the server's, not UTC and not that of whoever set the value. A stored date such as due_on is a calendar date and is shown to everybody as the same date.


# TASK-01 [behavior]: Set who does an item and by when

POST /items/ and PUT /items/{id} take assignee_id and due_on like the title: left out means unchanged, null clears. An item can be assigned to its owner or to an active user who has an edit share on it; anyone else (view share, no share, superuser without share, unknown id, deactivated account) is refused with 400 and nothing is saved.
- Only the owner and superusers change assignee_id and due_on: with an edit share, a request that would change either gets 403 and saves nothing, the title included. Sending the stored values back is no change.
- Only a new assignee is checked: sending the stored assignee_id back is accepted, also when that account is deactivated meanwhile.
- 404, 403 and 409 come before the 400. A change of either field is recorded as changed.

Rules: the shared ones,
... [4920 more characters]
````
</details>

The spec nodes are written and pass `ursus check --strict`. Now I'm implementing them: model, migration, routes, mail and tests.


**13. Bash** 
````
cat > /tmp/impl.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

m = "backend/app/models.py"
sub(m, "from datetime import UTC, datetime\nfrom enum import StrEnum\n", "from datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(m, '''    email_notifications: bool | None = None

    @field_validator("email_notifications")''', '''    email_notifications: bool | None = None
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def _known_zone(cls, value: str | None) -> str:
        # `localtime` is the server's own zone, not a name of one
        if value == "localtime" or value not in available_timezones():
            raise ValueError("Unknown time zone")
        return value

    @field_validator("email_notifications")''')
sub(m, '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''', '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # The zone in which this person's days begin and end
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
''')
sub(m, '''    email_notifications: bool | None = None


class UsersPublic''', '''    email_notifications: bool | None = None
    time_zone: str | None = None


class UsersPublic''')
sub(m, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''', '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
    # The owner or somebody with an edit share, null if nobody
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
''')
sub(m, '''    archived_at: datetime | None = None
    access: ItemAccess
''', '''    archived_at: datetime | None = None
    access: ItemAccess
    assignee_id: uuid.UUID | None
    assignee_name: str | None
    due_on: date | None
''')
sub(m, '''# What people do to an item or to who''', '''# An
... [13496 more characters]
````
<details><summary>result, 1417 chars</summary>

````
emails export: ├── item_assigned.html
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/ITEM-04.json
 M specgraph/nodes/behaviors/ITEM-05.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/e5a2c8d41f63_add_item_assignee_due_on_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/data-models/DM-TIMEZONE.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAY.json
````
</details>

**14. Bash** 
````
rm /tmp/impl.py && python - <<'EOF'
p="backend/app/api/routes/items.py"; s=open(p).read()
old='''    if item_in.assignee_id:
        # A new item has no shares yet. No mail: only the creator can pass this
        draft = Item(title=item_in.title, owner_id=current_user.id)
        _check_assignee(session, draft, item_in.assignee_id)
'''
new='''    # A new item has no shares, so only its creator can do it. No mail for that
    if item_in.assignee_id not in (None, current_user.id):
        raise HTTPException(status_code=400, detail=NOT_ASSIGNABLE)
'''
assert old in s; s=s.replace(old,new)
s=s.replace('''        raise HTTPException(
            status_code=400,
            detail="Items can only be assigned to the owner or an editor",
        )
''','''        raise HTTPException(status_code=400, detail=NOT_ASSIGNABLE)
''')
s=s.replace('''CONTENT_FIELDS = {"title", "description"}
''','''CONTENT_FIELDS = {"title", "description"}
NOT_ASSIGNABLE = "Items can only be assigned to the owner or an editor"
''')
open(p,"w").write(s)
EOF
cat > backend/tests/api/routes/test_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime
from typing import Any
from unittest.mock import MagicMock, patch
from zoneinfo import ZoneInfo

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.models import Item, User
from tests.api.routes.test_item_history import API, make_user, share
from tests.utils.utils import random_email, random_lower_string

Headers = dict[str, str]


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """The mock of the assignment mails. Share mails are kept from SMTP too."""
    with (
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.items.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class Circle:
    """An owner, an editor, a viewer, a stranger and the owner's item."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.users: dict[str, User] = {}
        self.headers: dict[str, Headers] = {}
        self.ids: dict[str, str] = {}
        for role in ("owner", "edit", "view", "stranger"):
            user, headers = make_user(client, db, full_name=role.title())
            self.users[role], self.headers[role] = user, headers
            self.ids[role] = str(user.id)
        self.item_id = self.new_item()

    def new_item(self, **fields: Any) -> str:
        item = create(self.client, self.headers["owner"], **fields)
        for role in ("edit", "view"):
            self.share(item["id"], role, role)
        return str(item["id"])

    def share(self, item_id: str, role: str, permission: str) -> None:
        share(
            self.client,
            self.headers["ow
... [16933 more characters]
````
<details><summary>result, 6757 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade d9b35c7a1e08 -> e5a2c8d41f63, Add item assignee and due date, user time zone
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
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  w
... [4257 more characters]
````
</details>

**15. Bash** 
````
sed -i 's/# At 11:00 UTC on 10 May/# At 10:30 UTC on 10 May/; s/cls(2030, 5, 10, 11, 0, tzinfo=UTC)/cls(2030, 5, 10, 10, 30, tzinfo=UTC)/; s/-> "Clock":/-> Clock:/; s/assert c.history(item_id)\[0\] in ("unshared", "archived")/assert c.history(item_id)[0] == "unshared"/' tests/api/routes/test_tasks.py && ruff check app tests && ruff format --check app tests && pytest -q -p no:warnings tests/api/routes/test_tasks.py 2>&1 | tail -3
cat > ../.mut.py <<'EOF'
import subprocess, sys
I="app/api/routes/items.py"; T="app/api/routes/tasks.py"; C="app/crud.py"; M="app/models.py"; U="app/utils.py"
muts = [
 ("view may be assigned", C, "access in (ItemAccess.owner, ItemAccess.edit)", "access is not None"),
 ("superuser counts", C, "item=item, as_member=True)\n    return access in", "item=item)\n    return access in"),
 ("inactive assignable", C, "user is None or not user.is_active:\n        return False", "user is None:\n        return False"),
 ("create unchecked", I, "if item_in.assignee_id not in (None, current_user.id):", "if False:"),
 ("edit may change", I, "changes.keys() - CONTENT_FIELDS:", "False:"),
 ("recheck unchanged", I, 'changes.get("assignee_id")', 'item_in.assignee_id'),
 ("check before archive", I, "    refuse_if_archived(item)\n    email_to = None", "    email_to = None"),
 ("no unassign on remove", C, "    unassign(session=session, item_id=item_id, user_id=user_id)\n    record", "    record"),
 ("no unassign on view", C, "if permission != SharePermission.edit:", "if False:"),
 ("unassign all users", C, "col(Item.id) == item_id, col(Item.assignee_id) == user_id", "col(Item.id) == item_id"),
 ("unassign all items", C, "col(Item.id) == item_id, col(Item.assignee_id) == user_id", "col(Item.assignee_id) == user_id"),
 ("mail to self", I, "if crud.wants_notification(assignee, actor_id=current_user.id):", "if True:"),
 ("unescaped", U, '"item_title": html.escape(item_title),\n            "due_on"', '"item_title": item_title,\n            "due_on"'),
 ("mail raises", I, 'logger.exception("Could not send the item assigned email")', 'raise'),
 ("not only mine", T, "col(Item.assignee_id) == current_user.id,", "col(Item.assignee_id).is_not(None),"),
 ("archived listed", T, "        col(Item.archived_at).is_(None),\n", ""),
 ("undated first", T, ".asc().nulls_last()", ".asc().nulls_first()"),
 ("newest tie", T, "col(Item.created_at),", "col(Item.created_at).desc(),"),
 ("limit 1000", T, "le=100", "le=1000"),
 ("default 50", T, "le=100)] = 100", "le=100)] = 50"),
 ("today overdue", T, "item.due_on < today", "item.due_on <= today"),
 ("utc day", T, "ZoneInfo(current_user.time_zone)", 'ZoneInfo("UTC")'),
 ("count is page", T, "return TasksPublic(data=tasks, count=count)", "return TasksPublic(data=tasks, count=len(tasks))"),
 ("any zone", M, 'if value == "localtime" or value not in available_timezones():', "if value is None:"),
 ("others see zone", C, '"time_zone": None,', ""),
 ("name not hidden", C, "return {user.id: display_name(user)", "return {user.id:
... [400 more characters]
````
<details><summary>result, 1650 chars</summary>

````
All checks passed!
45 files already formatted
..................                                                       [100%]
18 passed in 9.25s
view may be assigned caught
superuser counts caught
inactive assignable caught
create unchecked caught
edit may change caught
recheck unchanged caught
check before archive caught
no unassign on remove caught
no unassign on view caught
unassign all users caught
unassign all items caught
mail to self caught
unescaped caught
mail raises caught
not only mine caught
archived listed caught
undated first caught
newest tie caught
limit 1000 caught
default 50 caught
today overdue caught
utc day caught
count is page caught
any zone caught
others see zone caught
name not hidden caught
 backend/app/api/main.py                          |  2 +
 backend/app/api/routes/items.py                  | 93 +++++++++++++++++++++---
 backend/app/crud.py                              | 58 +++++++++++++--
 backend/app/models.py                            | 51 ++++++++++++-
 backend/app/utils.py                             | 22 +++++-
 specgraph/graph.json                             | 45 ++++++++++++
 specgraph/nodes/behaviors/ITEM-04.json           |  4 +-
 specgraph/nodes/behaviors/ITEM-05.json           |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json        |  3 +-
 specgraph/nodes/decisions/DEC-MAIL.json          |  2 +-
 specgraph/nodes/domain/DOM-ACCESS.json           |  3 +-
 specgraph/nodes/features/APP.json                |  3 +-
 specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json |  2 +-
 specgraph/nodes/policies/POL-BACKEND.json        |  3 +-
 14 files changed, 263 insertions(+), 30 deletions(-)
````
</details>

All 26 deliberate breakages were caught. Next: the graph's own checks, the work log and the commit.


**16. Bash** 
````
cd /work/full-stack-fastapi-template && ursus edit POL-DAY --drop-assert "the same date is overdue for a viewer east of the date line side and not for one west of it" --assert "at one instant the same date is overdue for a viewer in Kiritimati and not for one in Pago Pago" >/dev/null; ursus check --strict; ursus fmt --check && echo fmt-ok; ursus context TASKS POL-DAY TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 DM-TASK DM-TIMEZONE POL-ARCHIVE-FROZEN DEC-MAIL ITEM-04 ITEM-05 --checks | grep -v '^ ' ; ls .git/hooks | grep -v sample; git config core.hooksPath
````
<details><summary>result (error), 3985 chars</summary>

````
Exit code 1
ok: 0 error(s), 0 warning(s)
fmt-ok
# Checks of the nodes

cd backend && pytest tests/api/routes/test_tasks.py::test_overdue_is_judged_in_the_viewers_time_zone
cd backend && pytest tests/api/routes/test_tasks.py::test_assign_on_create tests/api/routes/test_tasks.py::test_set_and_clear_like_the_title tests/api/routes/test_tasks.py::test_who_can_be_assigned
cd backend && pytest tests/api/routes/test_tasks.py::test_edit_share_cannot_change_assignee_or_day tests/api/routes/test_tasks.py::test_error_order_and_resending
cd backend && pytest tests/api/routes/test_tasks.py::test_losing_access_unassigns tests/api/routes/test_tasks.py::test_deleting_the_account_unassigns
cd backend && pytest tests/api/routes/test_tasks.py::test_assignment_mail tests/api/routes/test_tasks.py::test_no_assignment_mail tests/api/routes/test_tasks.py::test_assignment_mail_problem_does_not_fail
cd backend && pytest tests/api/routes/test_tasks.py::test_tasks_lists_my_items_in_order tests/api/routes/test_tasks.py::test_tasks_paging
cd backend && pytest tests/api/routes/test_tasks.py::test_time_zone_setting
cd backend && alembic upgrade head && alembic check && alembic downgrade d9b35c7a1e08 && alembic upgrade head
cd backend && pytest tests/api/routes/test_tasks.py::test_every_returned_item_names_the_assignee
cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_item_is_frozen tests/api/routes/test_item_archive.py::test_archived_item_can_be_read_and_deleted tests/api/routes/test_item_archive.py::test_deleting_recipient_of_archived_item tests/api/routes/test_item_archive.py::test_changes_wait_for_archiving
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)
cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all

# Checks of the rules and contracts that bind them

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
cd backend && pytest tests/api/routes/test_item_comments.py::test_add_comment tests/api/routes/test_item_comments.py::test_delete_comment tests/api/routes/test_item_comments.py::test_superuser_learns_nothing  # DOM-ACCE
... [1485 more characters]
````
</details>

**17. Bash** 
````
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; cd ..; ursus affected --since HEAD | head -12; git status --short | grep -v '^ M'; typos --version 2>/dev/null
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, guess) The request does not say what deactivating an account does to assignments. Decided: kept; only deletion or losing the share clears them. New assignments to deactivated accounts are refused.
- (minor, guess) "Set like the title" suggests edit shares may set assignee/day, but POL-CONTENT reserves "who is in charge" and anything added to items for owner and superusers. Followed the policy.
- (minor, own slip) Wrote two throwaway scripts outside the intended place (/tmp/impl.py, and .mut.py in the repository root); both removed, neither committed.
EOF
````
<details><summary>result, 1664 chars</summary>

````
........................................................................ [ 87%]
.....................                                                    [100%]
165 passed in 65.19s (0:01:05)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
45 files already formatted
No new upgrade operations detected.
Changed: ITEM-04, ITEM-05, DEC-MAIL, POL-ARCHIVE-FROZEN, TASKS, POL-DAY, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, DM-TIMEZONE, TASK-05
Changed, but not in what they say: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04
POL-ARCHIVE-FROZEN	Archived items are frozen	binds 46 nodes
POL-DAY	A day is the viewer's day	binds 46 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
?? backend/app/alembic/versions/e5a2c8d41f63_add_item_assignee_due_on_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? backend/tests/api/routes/test_tasks.py
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/data-models/DM-TIMEZONE.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAY.json
````
</details>

**18. Bash** 
````
git add -A && git status --short && git commit -q -F - <<'EOF'
Add assignees and due days to items, GET /tasks/ and time zones

Items get assignee_id and due_on, answers also assignee_name. The owner or
an active edit share can be assigned; losing the share or the account
clears it. The new assignee gets a mail. GET /tasks/ lists one's items by
due day with `overdue`, judged in the caller's time_zone, a new setting in
/users/me. Spec: feature TASKS and policy POL-DAY.

Open decisions:
- Edit shares cannot change assignee_id or due_on (403); alternative: like the title (TASK-01, follows POL-CONTENT)
- Deactivation keeps assignments; alternative: clear them (TASK-02)
- Deactivated accounts cannot be newly assigned; alternative: allow (TASK-01)
- Account deletion also clears the assignee on archived items. POL-ARCHIVE-FROZEN old: "deleting an account removes that account's shares, as everywhere." new: "deleting an account removes that account's shares and leaves what was assigned to it assigned to nobody, as everywhere."
- Automatic unassigning adds no history event of its own; alternative: an extra `changed` (TASK-02)
- Mail only when the assignee changes, not for a new day (TASK-03)
- Ties in /tasks/ by creation, oldest first; limit at most 100 (TASK-04)
- Others see time_zone as null and cannot set it (TASK-05)
EOF
ursus sync --code backend/app; git status --short; git log --oneline | head -2
````
<details><summary>result, 1328 chars</summary>

````
A  backend/app/alembic/versions/e5a2c8d41f63_add_item_assignee_due_on_time_zone.py
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/tasks.py
M  backend/app/crud.py
A  backend/app/email-templates/item_assigned.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_tasks.py
A  packages/react-email/emails/item_assigned.tsx
M  specgraph/graph.json
M  specgraph/nodes/behaviors/ITEM-04.json
M  specgraph/nodes/behaviors/ITEM-05.json
A  specgraph/nodes/behaviors/TASK-01.json
A  specgraph/nodes/behaviors/TASK-02.json
A  specgraph/nodes/behaviors/TASK-03.json
A  specgraph/nodes/behaviors/TASK-04.json
A  specgraph/nodes/behaviors/TASK-05.json
A  specgraph/nodes/data-models/DM-TASK.json
A  specgraph/nodes/data-models/DM-TIMEZONE.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/TASKS.json
M  specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
M  specgraph/nodes/policies/POL-BACKEND.json
A  specgraph/nodes/policies/POL-DAY.json
ok: 0 of 1 change(s) break the spec/code rule
ac97bc8 Add assignees and due days to items, GET /tasks/ and time zones
0527f92 Add comments on items and a setting to switch mails off
````
</details>

I built assignees and due days for items, `GET /tasks/`, the `time_zone` setting and the assignment mail. It is committed as `ac97bc8`, with code and spec graph together.

**What you get**
- Items have `assignee_id` and `due_on`, and answers also give `assignee_name`. Both are set through `POST /items/` and `PUT /items/{id}`.
- Only the owner or an active user with an `edit` share can be assigned; anyone else gets 400. Removing that share, downgrading it to `view` or deleting the account clears the assignee.
- The new assignee gets a mail with the title and due day, unless they assigned it themselves or have mails switched off.
- `GET /tasks/` lists your unarchived tasks, earliest due first, with `overdue` judged by the day in your own time zone.
- In the spec graph, this is the new feature `TASKS` and a product-wide rule `POL-DAY` for what "a day" means.

**Decisions I made for you**
- **Edit shares:** they can't change the assignee or due day (403). "Set like the title" could suggest they can, but your existing rule `POL-CONTENT` reserves who is in charge for the owner and superusers.
- **Deactivated accounts:** they keep their assignments, because the account hasn't gone, but they can't be given new ones.
- **Archived items:** deleting an account also clears its assignments on archived items. I reworded `POL-ARCHIVE-FROZEN`, which otherwise allowed only share removal.
- **History:** automatic unassigning adds no entry of its own; the `unshared` or `permission_changed` entry shows the cause.
- **Mail:** changing only the due day sends nothing.
- **`/tasks/`:** items due the same day are listed oldest first, and `limit` is at most 100.
- **Time zone privacy:** other people see your `time_zone` as `null` and can't set it.

**Checks**
- `pytest`: 165 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check` found no differences, and downgrading then upgrading again worked.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync`: ok.
- I broke 26 rules in the code on purpose, one at a time, and the new tests caught every one.

The work log is in `/work/handoff/worklog.md`. It also notes that I briefly wrote two throwaway scripts in the wrong places (one in `/tmp`, one in the repository root); both are deleted and neither was committed.
