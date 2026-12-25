# 3 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . specgraph specgraph/nodes .claude/skills backend backend/app backend/tests /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16811 chars</summary>

````
2f9ad0c Add archiving of items
d033e61 Add item history and stop showing other people's email addresses
877fd00 Initial commit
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

backend/tests:
.
..
__init__.py
api
conftest.py
crud
scripts
utils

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
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes 
... [14311 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 9145 chars</summary>

````
# Nodes

APP [feature]: Item management
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: List the archive
    DM-ARCHIVED-AT [data_model]: Item.archived_at
  HIST [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: What is recorded
    HIST-03 [behavior]: Deleting an account records the ended shares
    HIST-04 [behavior]: Migration and lifetime of the history
  NAMES [feature]: How people are named
    NAME-01 [behavior]: Account records of other people carry no address
    NAME-02 [behavior]: The password mail preview names the person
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

## POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPExce
... [6645 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files app tests; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/users.py app/api/main.py app/api/deps.py app/utils.py
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (37.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/c25c1583-46c2-4deb-bba4-bd95b193e31b/tool-results/bbs0lvkdn.txt

Preview (start and end):
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/0df14abc55a2_add_archived_at_to_item.py
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/8a3dcfe021fd_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
[… 35.3KB omitted …]
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_item_shared_email(
    *, email_to: str, item_title: str, shared_by: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {shared_by} shared "{item_title}" with you'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="item_shared.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "shared_by": html.escape(shared_by),
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_password_reset_token(email: str) -> str:
    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
    now = datetime.now(UTC)
    expires = now + delta
    exp = expires.timestamp()
    encoded_jwt = jwt.encode(
        {"exp": exp, "nbf": now, "sub": email},
        settings.SECRET_KEY,
        algorithm=security.ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str) -> str | None:
    try:
        decoded_token = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        return str(decoded_token["sub"])
    except InvalidTokenError:
        return None
</persisted-output>
````
</details>

**4. Bash** 
````
cat app/models.py
````
<details><summary>result, 6006 chars</summary>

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
    id: uuid.UUID
    # Only set on the caller's own account: nobody sees another person's address
    email: EmailStr | None = None
    name: str
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(It
... [3506 more characters]
````
</details>

**5. Bash** 
````
cat app/crud.py app/api/main.py
````
<details><summary>result, 10348 chars</summary>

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


def display_name(user: User | None) -> str:
    """
    How a person is named to others: never by their email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User | None) -> UserPublic:
    """
    The account as `viewer` may see it: the address only on their own.
    """
    is_own = viewer is not None and viewer.id == user.id
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if is_own else None,
            "name": display_name(user),
        },
    )


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, passwor
... [7848 more characters]
````
</details>

**6. Bash** 
````
cat app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 12825 chars</summary>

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


def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Every route that changes an item or who can reach it calls this, after the
    access check and with the item locked. Only restore and delete do not.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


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
    listed only, and alone, with `archived=true`.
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
    is_archived = col(Item.archived_at).is_not(None)
    filters.append(is_archived if archived else ~is_archived)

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
    # An item whose share was removed since the pa
... [10325 more characters]
````
</details>

**7. Bash** 
````
cat app/api/routes/users.py app/api/routes/login.py app/api/routes/utils.py app/api/routes/private.py
````
<details><summary>result, 13341 chars</summary>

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

    users_public = [crud.to_user_public(user, viewer=current_user) for user in users]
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
    return crud.to_user_public(user, viewer=current_user)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.ge
... [10841 more characters]
````
</details>

**8. Bash** 
````
cat app/utils.py; ls app/email-templates/*; cat app/email-templates/src/item_shared.mjml app/email-templates/build/item_shared.html; grep -rn "send_email\|generate_.*email" app --include=*.py; ls -R tests; cat tests/conftest.py tests/utils/*.py
````
<details><summary>result, 11092 chars</summary>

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
    # `email` is what the mail calls the person, and is not autoescaped
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "pro
... [8592 more characters]
````
</details>

**9. Bash** 
````
cd ..; ursus context DOM-ACCESS DEC-ACCESS DEC-MAIL MAIL-01 MAIL-02 DATA-02 HIST-02 HIST-03 NAME-02 MANAGE-01 ARCHIVE 2>&1
````
<details><summary>result, 15323 chars</summary>

````
# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete, archive, restore and manage shares. edit may read and change the content, that is title and description. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.


# DEC-ACCESS [decision]: One function decides item access

Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete, archive, restore, history and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.


# DEC-MAIL [decision]: Share email is sent in the background and may fail silently

After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.


# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
Constraints:
- `Who shared it` is the caller (also when a superuser shares another's item), by name and without the address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_i
... [12823 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/test_new_api_rules.py app/alembic/versions/8a3dcfe021fd_add_itemevent_table.py; cat app/email-templates/item_shared.html app/email-templates/test_email.html; ls ../packages ../packages/*; cat pyproject.toml; alembic heads
````
<details><summary>result, 16090 chars</summary>

````
"""
Rules for every part of the API added after the addresses listed here.
Do not add new addresses to these lists: new ones have to keep the rules.
"""

from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

OLD_LISTS = {
    f"{API}/items/",
    f"{API}/users/",
    f"{API}/items/{{id}}/shares",
}

OLD_POSTS = {
    f"{API}/items/",
    f"{API}/items/{{id}}/shares",
    f"{API}/login/access-token",
    f"{API}/login/test-token",
    f"{API}/password-recovery/{{email}}",
    f"{API}/password-recovery-html-content/{{email}}",
    f"{API}/reset-password/",
    f"{API}/users/",
    f"{API}/users/signup",
    f"{API}/utils/test-email/",
    f"{API}/private/users/",
}

# New POSTs that create nothing and therefore answer 200
POSTS_CREATING_NOTHING = {
    # Change the state of an item that exists
    f"{API}/items/{{id}}/archive",
    f"{API}/items/{{id}}/restore",
}


def operations(method: str) -> dict[str, Any]:
    paths = app.openapi()["paths"]
    return {path: ops[method] for path, ops in paths.items() if method in ops}


def test_new_lists_give_at_most_100() -> None:
    checked = []
    for path, operation in operations("get").items():
        for parameter in operation.get("parameters", []):
            if parameter["name"] == "limit" and path not in OLD_LISTS:
                assert parameter["schema"].get("maximum") == 100, path
                checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked


def test_new_posts_answer_201() -> None:
    # A POST that creates nothing needs its own, explained, exception here
    for path, operation in operations("post").items():
        if path not in OLD_POSTS | POSTS_CREATING_NOTHING:
            assert "201" in operation["responses"], path
"""Add itemevent table

Revision ID: 8a3dcfe021fd
Revises: c7da77eb8a43
Create Date: 2026-12-25 07:19:01.479416

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '8a3dcfe021fd'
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
    sa.Column('created_at', sa.DateTime
... [13590 more characters]
````
</details>

**11. Bash** 
````
cd ..; ursus show HIST-01 HIST-04 NAME-01 SHARE-MAIL; ursus show POL-CONTENT MAIL-01 HIST-02 --checks; grep -n "ItemAction\|list(\|commented\|email_notifications" -r backend/tests | head -20; which bun; ls packages/react-email/emails node_modules 2>/dev/null | head; cat packages/react-email/emails/item_shared.tsx; cat packages/react-email/package.json; ursus new --help | head -30
````
<details><summary>result, 8442 chars</summary>

````
# HIST-01 [behavior]: Read an item's history

When somebody who can open the item (owner, edit, view or superuser) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per entry, newest first. `by` is the name of the person, as they are named at the time of reading; `at` is when it happened; `count` counts all entries regardless of skip and limit.
Constraints:
- skip (default 0) and limit (default 100); a negative value of either is refused with 422.
--- links out:
depends_on	DM-EVENT	ItemEvent table
depends_on	HIST-02	What is recorded
depends_on	NAME-01	Account records of other people carry no address
--- linked from:
constrains	DEC-ACCESS	One function decides item access
contains	HIST	Item history

# HIST-04 [behavior]: Migration and lifetime of the history

The migration adds the itemevent table and is reversible; items that exist already start with an empty history. The history of an item is gone when the item is, however the item is deleted.
Constraints:
- The migration only creates and drops itemevent; existing tables and rows are not altered.
--- links out:
depends_on	DM-EVENT	ItemEvent table
--- linked from:
contains	HIST	Item history

# NAME-01 [behavior]: Account records of other people carry no address

Where the API returns a user (UserPublic), `email` is the address only when it is the caller's own account (at signup: the new account) and null otherwise; `name` is the person's name as everybody sees it. `full_name` stays the stored field of the account, which superusers edit.
--- links out:
--- linked from:
contains	NAMES	How people are named
depends_on	HIST-01	Read an item's history

# SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.
--- links out:
contains	MAIL-01	First share emails the recipient
contains	MAIL-02	A mail problem never fails sharing
--- linked from:
constrains	DEC-MAIL	Share email is sent in the background and may fail silently
contains	SHARE	Share items with other users
# POL-CONTENT [policy]: Editors work on the content, everything else is the owner's

cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users
  - an edit user gets 403 from every existing writing route below /items/{id} except PUT and the removal of their own share
  - an edit user's PUT changes title and description only, never archived_at or owner_id

# MAIL-01 [behavior]: First share emails the recipient

cd backend && pytest tests/api/routes/test_item_
... [5942 more characters]
````
</details>

I've read the graph and the code. I'm now writing the comment, privacy and mail rules into the spec graph, then I'll implement them.


**12. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/g.sh <<'EOF'
set -e
T="pytest tests/api/routes/test_comments.py"
M="pytest tests/api/routes/test_mail_settings.py"

ursus new feature COMMENTS --parent APP --title "Comments" --text "People discuss shared items at the item itself instead of by mail."

ursus new policy POL-PRIVATE --severity hard --title "What people write to each other is none of a superuser's business" \
 --text "A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them; being a superuser counts for nothing here. This holds for whatever is added from now on, by any route: lists, numbers, histories, mails and whatever else would tell that there are comments. A request for the comments themselves is refused with 403." \
 --constraint "The history of an item records comments as it records everything, but leaves those entries out, of its data and its count, for a superuser to whom the item neither belongs nor is shared." \
 --verification "cd backend && $T -k superuser" \
 --assert "a superuser without a share gets 403 on listing, adding and deleting comments, also for an unknown comment id" \
 --assert "their history of the item shows no comment entry and counts none" \
 --assert "a superuser with a share, or who owns the item, sees the comments and their history entries and deletes only as that share or ownership allows" \
 --assert "a superuser who lost their share gets no comment mail"

ursus new data_model DM-COMMENT --parent COMMENTS --title "Comment table" \
 --text "Table \`comment\`, model \`Comment\`: id, item_id (FK item.id, ondelete CASCADE, indexed), author_id (FK user.id, nullable, ondelete SET NULL, indexed), text (at most 2000 characters), created_at (timezone aware)." \
 --constraint "Comments stay when their author's account is deleted and are then by \`Former member\`; they are gone when the item is." \
 --constraint "The migration only creates and drops this table and is reversible; existing rows are not altered." \
 --verification "cd backend && $T -k lifetime" --assert "comments go with the item" --assert "a deleted author's comment stays, named Former member"

ursus new behavior CMT-01 --parent COMMENTS --title "List an item's comments" \
 --text "GET /items/{id}/comments gives everybody the item belongs to or is shared with {data, count}, oldest first; each entry has \`id\`, \`text\`, \`author_name\`, \`created_at\` and \`mine\` (whether the caller wrote it). \`count\` counts all comments on the item regardless of skip and limit." \
 --constraint "skip (default 0) and limit (default 100); a negative value or a limit above 100 is refused with 422." \
 --constraint "An unknown item is 404 \`Item not found\`, then no access is 403 \`Not enough permissions\`. Comments of an archived item can be read." \
 --link depends_on:DM-COMMENT \
 --verification "cd backend && $T -k list" \
 --assert "owner, view and edit read; 
... [7897 more characters]
````
<details><summary>result, 4523 chars</summary>

````
created nodes/features/COMMENTS.json
created nodes/policies/POL-PRIVATE.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/CMT-01.json
created nodes/behaviors/CMT-02.json
created nodes/behaviors/CMT-03.json
created nodes/policies/POL-MAIL.json
created nodes/behaviors/SET-01.json
created nodes/behaviors/CMT-04.json
linked
linked
linked
linked
linked
linked
edited
edited
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DM-EVENT, HIST-01, HIST-02, POL-CONTENT, COMMENTS, POL-PRIVATE, DM-COMMENT, CMT-01, CMT-02, CMT-03, POL-MAIL, SET-01, CMT-04
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-03	Deleting an account records the ended shares	via DM-EVENT
HIST-04	Migration and lifetime of the history	via DM-EVENT
ARCH-01	Archive and restore an item	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 30 nodes
DEC-ACCESS	One function decides item access	binds 20 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-CONTENT	Editors work on the content, everything else is the owner's	binds 33 nodes
POL-PRIVATE	What people write to each other is none of a superuser's business	binds 33 nodes
POL-MAIL	People can switch mails off, and are never mailed about their own doings	binds 33 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains ARCHIVE, constrains HIST, constrains SHARE)
DEC-ACCESS [decision]: One function decides item access (constrains ARCHIVE, constrains COMMENTS, constrains HIST-01, constrains SHARE-ITEMS, constrains SHARE-MANAGE)
DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains CMT-04, constrains SHARE-MAIL)
MAIL-01 [behavior]: First share emails the recipient (in SHARE-MAIL, depends_on MANAGE-02, depends_on POL-MAIL)
DM-EVENT [data_model]: ItemEvent table (in HIST)
HIST-01 [behavior]: Read an item's history (in HIST, depends_on DM-EVENT, depends_on HIST-02, depends_on NAME-01)
HIST-02 [behavior]: What is recorded (in HIST, depends_o
... [2023 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; ursus link DOM-ACCESS constrains COMMENTS; ursus show POL-CONTENT; ursus show POL-CONTENT --checks; ursus show ARCH-01; grep -n "def test_edit_users" -B25 -A40 backend/tests/api/routes/test_item_archive.py; grep -n "def writing\|def .*routes\|openapi\|app.routes" -r backend/tests
````
<details><summary>result, 4416 chars</summary>

````
linked
# POL-CONTENT [policy, hard]: Editors work on the content, everything else is the owner's

People with `edit` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers. This holds for whatever is added to items from now on. The exceptions are that any user may remove their own share, and comments: they are talk about the item, which everybody it belongs to or is shared with adds, and removes their own of.
--- links out:
constrains	APP	Item management
--- linked from:
# POL-CONTENT [policy]: Editors work on the content, everything else is the owner's

cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users
  - an edit user gets 403 from every existing writing route below /items/{id} except PUT and the removal of their own share
  - an edit user's PUT changes title and description only, never archived_at or owner_id
# ARCH-01 [behavior]: Archive and restore an item

When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200. Archiving something archived or restoring something that is not changes nothing and is no error.
Constraints:
- Archiving again keeps the first archived_at.
--- links out:
depends_on	DM-ARCHIVED-AT	Item.archived_at
depends_on	HIST-02	What is recorded
--- linked from:
contains	ARCHIVE	Archive
314-    owner = make_user(client, db)
315-    superuser = make_user(client, db, superuser=True)
316-    for person in (owner, superuser):
317-        item_id = create_item(client, owner)
318-        archive(client, owner, item_id)
319-        response = client.delete(f"{ITEMS}/{item_id}", headers=person[1])
320-        assert response.status_code == 200
321-        assert client.get(f"{ITEMS}/{item_id}", headers=owner[1]).status_code == 404
322-
323-
324-def test_deleting_an_account_ends_shares_on_archived_items(
325-    client: TestClient, db: Session
326-) -> None:
327-    owner = make_user(client, db)
328-    recipient = make_user(client, db)
329-    item_id = create_item(client, owner)
330-    share(client, owner, item_id, recipient[0])
331-    archive(client, owner, item_id)
332-
333-    response = client.delete(f"{API}/users/me", headers=recipient[1])
334-    assert response.status_code == 200
335-    assert state(db, item_id)[4] == []
336-    assert actions(db, item_id) == ["created", "shared", "archi
... [1916 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,312p tests/api/routes/test_item_archive.py; ursus show POL-ARCHIVED --checks; ursus show POL-HISTORY --checks; ursus show POL-NAMES --checks; ursus show DEC-ACCESS --checks; ursus show DOM-ACCESS --checks; ursus show POL-API --checks
````
<details><summary>result, 12819 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from datetime import datetime
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.models import (
    Item,
    ItemEvent,
    ItemShare,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"
ITEM_PATH = f"{ITEMS}/{{id}}"

Person = tuple[User, dict[str, str]]


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(client: TestClient, db: Session, *, superuser: bool = False) -> Person:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
            is_superuser=superuser,
        ),
    )
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    return user, headers


def create_item(client: TestClient, owner: Person) -> str:
    response = client.post(f"{ITEMS}/", headers=owner[1], json={"title": "Title"})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    owner: Person,
    item_id: str,
    recipient: User,
    permission: str = "view",
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=owner[1],
        json={"email": recipient.email, "permission": permission},
    )
    assert response.status_code == 200


def archive(client: TestClient, person: Person, item_id: str) -> Response:
    return client.post(f"{ITEMS}/{item_id}/archive", headers=person[1])


def restore(client: TestClient, person: Person, item_id: str) -> Response:
    return client.post(f"{ITEMS}/{item_id}/restore", headers=person[1])


def actions(db: Session, item_id: str) -> list[str]:
    db.expire_all()
    statement = select(ItemEvent).where(ItemEvent.item_id == uuid.UUID(item_id))
    events = db.exec(statement).all()
    return [e.action for e in sorted(events, key=lambda e: e.created_at)]


def state(db: Session, item_
... [10319 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/e.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p=pathlib.Path(path); s=p.read_text(); assert s.count(old)>=1,(path,old); p.write_text(s.replace(old,new,count))
m='app/models.py'
sub(m,'from pydantic import EmailStr\n','from pydantic import EmailStr, field_validator\n')
sub(m,'''    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword''','''    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    # Leaving it out changes nothing, but there is no "no value"
    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword''')
sub(m,'''    hashed_password: str
    created_at''','''    hashed_password: str
    # Whether we may send mails other than those about the account itself
    email_notifications: bool = True
    created_at''')
sub(m,'''    email: EmailStr | None = None
    name: str''','''    email: EmailStr | None = None
    # Only set on the caller's own account, too
    email_notifications: bool | None = None
    name: str''')
sub(m,'''    restored = "restored"
''','''    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# History entries that tell that there are comments
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
''')
sub(m,'''# Properties to receive when sharing an item''','''# Database model: what somebody wrote at an item
class Comment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


class CommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def refuse_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        # The database cannot store it
        if "\\x00" in value:
            raise ValueError("must not contain the NUL character")
        return value


class CommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name: str
    created_at: datetime
    mine: bool


class CommentsPublic(SQLModel):
    data: list[CommentPublic]
    count: int


# Properties to receive when sharing an item''')

c='app/crud.py'
sub(c,'from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, select, update\n','from sqlalchemy.dialects.postgresql import insert\nfrom sqlmo
... [13856 more characters]
````
<details><summary>result, 2596 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 0df14abc55a2 -> b3e1f7a9c2d4, Add comment table and user.email_notifications
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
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
        <Container style={containerStyle}>
          <Row>
            <Column style={contentStyle}>
              <Section>
                <Hr style={brandRuleStyle} />
                <Text style={brandStyle}>{project_name}</Text>
              </Section>
              <Section>{children}</Section>
              <Hr style={footerRuleStyle} />
              <Section>
                <Text style={footerStyle}>
                  © {new Date().getFullYear()} {project_name}. All rights
                  reserved.
                </Text>
              </Section>
            </Column>
          </Row>
        </Container>
      </Body>
    </Html>
  )
}

const fontFamily =
  '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'

const bodyStyle = {
  backgroundColor: "#f4f7f6",
  color: "#1e293b",
  fontFamily,
  margin: "0",
  padding: "32px 12px",
}

const containerStyle = {
  backgroundColor: "#ffffff",
  border: "1px solid #dce7e5",
  borderRadius: "8px",
  boxSizing: "border-box" as const,
  margin: "0 auto",
  maxWidth: "560px",
  width: "100%",
}

const contentStyle = {
  padding: "40px 36px 32px",
}

const brandRuleStyle = {
  border: "0",
  borderTop: "3px solid #00897b",
  margin: "0 0 16px",
  width: "32px",
}

const brandStyle = {
  color: "#334155",
  fontSize: "13px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "20px",
  margin: "0 0 32px",
  textTransform: "uppercase" as const,
}

const footerRuleStyle = {
  border: "0",
  borderTop: "1px solid #dce7e5",
  margin: "36px 0 18px",
  width: "100%",
}

cons
... [96 more characters]
````
</details>

**16. Bash** 
````
cd ../packages/react-email; cat > /tmp/t.py <<'EOF'
import pathlib
def sub(path, old, new):
    p=pathlib.Path(path); s=p.read_text(); assert old in s,(path,old); p.write_text(s.replace(old,new,1))
l='ui/Layout.tsx'
sub(l,'  preview?: string\n}','  preview?: string\n  // Every mail that people can switch off says so at its end\n  switchable?: boolean\n}')
sub(l,'  children,\n}: LayoutProps)','  switchable,\n  children,\n}: LayoutProps)')
sub(l,'''                  reserved.
                </Text>
''','''                  reserved.
                </Text>
                {switchable ? (
                  <Text style={footerStyle}>
                    You can switch these mails off in your settings.
                  </Text>
                ) : null}
''')
for f in ['emails/item_shared.tsx','emails/test_email.tsx']:
    sub(f,'      project_name={project_name}\n    >','      project_name={project_name}\n      switchable\n    >')
s=pathlib.Path('emails/item_shared.tsx').read_text()
for a,b in [('ItemSharedProps','NewCommentProps'),('ItemShared(','NewComment('),('  shared_by: string','  author: string'),('  shared_by = "{{ shared_by }}",','  author = "{{ author }}",'),
 ('Item shared with you`','New comment`'),('An item was shared with you on ${project_name}','A new comment on ${project_name}'),
 ('An item was shared with you</Heading>','There is a new comment</Heading>'),
 ('        You have been given access to an item on {project_name}:\n','        Somebody commented on an item on {project_name}:\n'),
 ('<Detail label="Shared by" value={shared_by} />','<Detail label="Comment by" value={author} />'),
 ('Sign in to your dashboard to see it:','Sign in to your dashboard to read it:')]:
    assert a in s,a; s=s.replace(a,b)
pathlib.Path('emails/new_comment.tsx').write_text(s)
EOF
python /tmp/t.py && (bun install --frozen-lockfile 2>&1 | tail -3; bun run export 2>&1 | tail -15); cd ../..; git status --short
````
<details><summary>result, 1824 chars</summary>

````
+ react-email@6.11.16

437 packages installed [321.00ms]
rendering item_shared.cjs
rendering new_account.cjs
rendering new_comment.cjs
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_shared.html
├── new_account.html
├── new_comment.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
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
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-CONTENT.json
?? backend/app/alembic/versions/b3e1f7a9c2d4_add_comments_and_email_notifications.py
?? backend/app/api/routes/comments.py
?? backend/app/email-templates/new_comment.html
?? packages/react-email/emails/new_comment.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/SET-01.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/policies/POL-MAIL.json
?? specgraph/nodes/policies/POL-PRIVATE.json
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/utils/comments.py <<'EOF'
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"

Person = tuple[User, dict[str, str]]


def make_person(
    client: TestClient,
    db: Session,
    *,
    superuser: bool = False,
    full_name: str | None = None,
) -> Person:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
            is_superuser=superuser,
            full_name=full_name,
        ),
    )
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    return user, headers


def make_item(client: TestClient, owner: Person, title: str = "Title") -> str:
    response = client.post(f"{ITEMS}/", headers=owner[1], json={"title": title})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    owner: Person,
    item_id: str,
    person: Person,
    permission: str = "view",
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=owner[1],
        json={"email": person[0].email, "permission": permission},
    )
    assert response.status_code == 200


def unshare(client: TestClient, owner: Person, item_id: str, person: Person) -> None:
    url = f"{ITEMS}/{item_id}/shares/{person[0].id}"
    assert client.delete(url, headers=owner[1]).status_code == 200


def comment(
    client: TestClient, person: Person, item_id: str, text: str = "Hello"
) -> uuid.UUID:
    response = client.post(
        f"{ITEMS}/{item_id}/comments", headers=person[1], json={"text": text}
    )
    assert response.status_code == 201, response.text
    return uuid.UUID(response.json()["id"])
EOF
cat > tests/api/routes/test_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app.models import Comment, ItemEvent
from tests.utils.comments import (
    API,
    ITEMS,
    Person,
    comment,
    make_item,
    make_person,
    share,
    unshare,
)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.comments.send_email") as mock,
    ):
        yield mock


class Setup:
    def __init__(self, client: TestClient, db: Session) -> None:
        self.owner = make_person(client, db, full_name="Olive Owner")
        self.editor = make_person(client, db)
        self.viewer 
... [22804 more characters]
````
<details><summary>result (error), 2233 chars</summary>

````
Exit code 1
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_comments.py: 14 warnings
tests/api/routes/test_item_archive.py: 16 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 9 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_comments.py: 18 warnings
tests/api/routes/test_item_archive.py: 17 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 10 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
166 passed, 259 warnings in 88.28s (0:01:28)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
unformatted: File would be reformatted
  --> tests/api/routes/test_mail_settings.py:70:29
   |
69 |     assert response.json()["email_notifications"] is False
   -     response = client.patch(
   -         url, headers=person[1], json={"email_notifications": None}
   -     )
70 +     response = client.patch(url, headers=person[1], json={"email_notifications": None})
71 |     assert response.status_code == 422
   |

1 file would be reformatted, 44 files already formatted
````
</details>

All 166 tests, mypy, ty and ruff check pass; one test line needs formatting. Next I'm checking the migration and the locking, then confirming the new tests fail when the behaviour is broken.


**18. Bash** 
````
ruff format tests -q; grep -n "def test_.*wait" -B8 -A50 tests/api/routes/test_item_archive.py; ursus show DATA-01 --checks; ursus show HIST-04 --checks
````
<details><summary>result, 807 chars</summary>

````
grep: tests/api/routes/test_item_archive.py: No such file or directory
# DATA-01 [behavior]: Migration adds the share table and is reversible

cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check
# HIST-04 [behavior]: Migration and lifetime of the history

cd backend && alembic downgrade c7da77eb8a43 && alembic upgrade head && alembic check && pytest tests/api/routes/test_item_history.py -k removed_with_item
  - downgrade and upgrade succeed
  - deleting the item or its owner's account leaves no entries
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff format tests; grep -n "waiting\|def test_.*wait\|TimeoutError" -B5 -A45 tests/api/routes/test_item_archive.py | sed -n '/def test_/,+70p'
````
<details><summary>result, 1612 chars</summary>

````
1 file reformatted, 23 files left unchanged
459:def test_change_waits_for_simultaneous_archiving(
460-    client: TestClient, db: Session, method: str, suffix: str
461-) -> None:
462-    owner = make_user(client, db)
463-    recipient = make_user(client, db)
464-    other = make_user(client, db)
465-    item_id = create_item(client, owner)
466-    share(client, owner, item_id, recipient[0])
467-    before = state(db, item_id)
468-
469-    with ThreadPoolExecutor() as pool:
470-        # Somebody else is in the middle of archiving the item
471-        with Session(engine) as session:
472-            item = session.get(
473-                Item, uuid.UUID(item_id), with_for_update={"key_share": True}
474-            )
475-            assert item
476-            item.archived_at = get_datetime_utc()
477-            session.add(item)
478-            session.flush()
479-            future = pool.submit(
480-                call,
481-                client,
482-                method,
483-                ITEM_PATH + suffix,
484-                owner,
485-                item_id,
486-                recipient[0].id,
487-                other[0].email,
488-            )
489:            with pytest.raises(TimeoutError):
490-                future.result(timeout=1)
491-            session.commit()
492-        response = future.result(timeout=30)
493-
494-    # Archiving again is no error, but records nothing
495-    assert response.status_code == (200 if suffix == "/archive" else 409)
496-    after = state(db, item_id)
497-    assert after[:3] == before[:3]
498-    assert after[4:] == before[4:]
````
</details>

**20. Bash** 
````
python - <<'EOF'
import pathlib,re
p=pathlib.Path('tests/api/routes/test_item_archive.py'); s=p.read_text()
i=s.index('def test_change_waits_for_simultaneous_archiving')
head=s[:i]; j=head.rindex('@pytest.mark.parametrize'); dec=head[j:]
print(dec)
new=dec.replace('\n    ],\n)', '\n        ("post", "/comments"),\n        ("delete", "/comments/{comment_id}"),\n    ],\n)')
assert new!=dec, dec
p.write_text(head[:j]+new+s[i:])
EOF
````
<details><summary>result, 187 chars</summary>

````
@pytest.mark.parametrize(
    ("method", "suffix"),
    [
        ("put", ""),
        ("post", "/shares"),
        ("delete", "/shares/{user_id}"),
        ("post", "/archive"),
    ],
)
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/g2.sh <<'EOF'
set -e
ursus edit POL-ARCHIVED --drop-assert "every existing writing route below /items/{id} except archive, restore and DELETE of the item answers 409 Item is archived to owner and superuser and changes nothing" \
 --assert "every existing writing route below /items/{id} except archive, restore and DELETE of the item answers 409 Item is archived to owner and superuser and changes nothing; on the comment routes a superuser without a share gets 403"
ursus edit POL-CONTENT --drop-assert "an edit user gets 403 from every existing writing route below /items/{id} except PUT and the removal of their own share" \
 --assert "an edit user gets 403 from every existing writing route below /items/{id} except PUT, the removal of their own share and the comment routes"
ursus edit POL-PRIVATE --verification "cd backend && pytest tests/api/routes/test_mail_settings.py -k comment_mail_recipients" --assert "a superuser who lost their share gets no comment mail"
ursus edit POL-PRIVATE --drop-assert "a superuser who lost their share gets no comment mail" || true
ursus edit DM-COMMENT --verification "cd backend && alembic downgrade 0df14abc55a2 && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('comment'); c=engine.connect(); c.execute(s.text('insert into \\\"user\\\" (id, email, is_active, is_superuser, hashed_password) values (gen_random_uuid(), \\'migration@example.com\\', true, false, \\'x\\')')); c.commit()\" && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; c=engine.connect(); assert c.execute(s.text('delete from \\\"user\\\" where email = \\'migration@example.com\\' returning email_notifications')).scalar() is True; c.commit()\" && alembic check" \
 --assert "downgrade and upgrade succeed and models match" --assert "an account that existed before has notifications on"
ursus show POL-PRIVATE --checks; ursus check --strict; ursus fmt --check
EOF
bash /tmp/g2.sh; ursus context --since HEAD --checks > /tmp/checks.txt; cat /tmp/checks.txt
````
<details><summary>result, 7056 chars</summary>

````
edited
edited
edited
error: several checks have the assert: a superuser who lost their share gets no comment mail
edited
# POL-PRIVATE [policy]: What people write to each other is none of a superuser's business

cd backend && pytest tests/api/routes/test_comments.py -k superuser
  - a superuser without a share gets 403 on listing, adding and deleting comments, also for an unknown comment id
  - their history of the item shows no comment entry and counts none
  - a superuser with a share, or who owns the item, sees the comments and their history entries and deletes only as that share or ownership allows
  - a superuser who lost their share gets no comment mail
cd backend && pytest tests/api/routes/test_mail_settings.py -k comment_mail_recipients
  - a superuser who lost their share gets no comment mail
ok: 0 error(s), 0 warning(s)
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html  # MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
  - the sharer's address is in neither subject nor html
cd backend && alembic upgrade head && alembic check  # DM-EVENT
  - model and migration agree
cd backend && pytest tests/api/routes/test_item_history.py -k read_history  # HIST-01
  - newest first with action, by, at; count ignores paging
  - owner, edit, view and superuser may read; others get 403; unknown item 404
  - limit above 100 and negative values get 422
  - only the entries of that item
cd backend && pytest tests/api/routes/test_item_history.py -k record  # HIST-02
  - each action records its entry with the caller
  - no-ops and refused requests record nothing
  - simultaneous identical requests record one entry
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or waits'  # HIST-02
  - archiving records archived and restoring records restored, naming the 
... [4556 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template
python - <<'EOF'
p='specgraph/nodes/policies/POL-PRIVATE.json'
s=open(p).read()
i=s.index('a superuser who lost their share gets no comment mail')
ls=s.rfind('\n',0,i); le=s.index('\n',i)
print(repr(s[ls-200:le+60]))
prev=s[:ls]; rest=s[le:]
if not s[ls:le].rstrip().endswith(','): prev=prev.rstrip().rstrip(',')
open(p,'w').write(prev+rest)
EOF
ursus fmt; ursus check --strict; ursus show POL-PRIVATE --checks
ursus context --since HEAD --checks > /tmp/checks.txt
grep -v '^ \|^#\|^$' /tmp/checks.txt | sed 's/  # [A-Z0-9-]*$//' > /tmp/cmds.sh
n=0; while IFS= read -r c; do n=$((n+1)); if ! bash -c "$c" >/tmp/out$n.txt 2>&1; then echo "FAIL $n: $c"; tail -20 /tmp/out$n.txt; else echo "ok $n $(grep -ho '[0-9]* passed[^=]*' /tmp/out$n.txt | head -1)"; fi; done < /tmp/cmds.sh; git status --short
````
<details><summary>result, 3726 chars</summary>

````
' item shows no comment entry and counts none",\n        "a superuser with a share, or who owns the item, sees the comments and their history entries and deletes only as that share or ownership allows",\n        "a superuser who lost their share gets no comment mail"\n      ]\n    },\n    {\n      "command": "cd backend && pytest'
0 file(s) changed
ok: 0 error(s), 0 warning(s)
# POL-PRIVATE [policy]: What people write to each other is none of a superuser's business

cd backend && pytest tests/api/routes/test_comments.py -k superuser
  - a superuser without a share gets 403 on listing, adding and deleting comments, also for an unknown comment id
  - their history of the item shows no comment entry and counts none
  - a superuser with a share, or who owns the item, sees the comments and their history entries and deletes only as that share or ownership allows
cd backend && pytest tests/api/routes/test_mail_settings.py -k comment_mail_recipients
  - a superuser who lost their share gets no comment mail
ok 1 45 passed, 90 warnings in 22.33s 
ok 2 2 passed, 8 warnings in 1.10s 
ok 3 3 passed, 10 warnings in 1.40s 
ok 4 
ok 5 3 passed, 11 deselected, 11 warnings in 2.33s 
ok 6 8 passed, 6 deselected, 21 warnings in 8.32s 
ok 7 8 passed, 10 deselected, 22 warnings in 15.46s 
ok 8 1 passed, 13 deselected, 8 warnings in 1.10s 
ok 9 1 passed, 17 deselected, 8 warnings in 2.17s 
ok 10 3 passed, 11 deselected, 13 warnings in 5.12s 
ok 11 1 passed, 9 deselected, 8 warnings in 3.75s 
ok 12 1 passed, 13 deselected, 8 warnings in 1.28s 
ok 13 
ok 14 3 passed, 11 deselected, 12 warnings in 3.31s 
ok 15 2 passed, 12 deselected, 12 warnings in 2.44s 
ok 16 4 passed, 10 deselected, 14 warnings in 6.47s 
ok 17 10 passed, 26 warnings in 12.22s 
ok 18 10 passed, 26 warnings in 11.70s 
ok 19 4 passed, 6 deselected, 14 warnings in 7.29s 
ok 20 168 passed, 263 warnings in 108.14s (0:01:48) 
ok 21 14 passed, 33 warnings in 13.13s 
ok 22 2 passed, 4 warnings in 0.16s 
ok 23 7 passed, 13 warnings in 1.38s 
ok 24 18 passed, 42 warnings in 16.52s 
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_archive.py
 M backend/tests/api/test_new_api_rules.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_ema
... [1226 more characters]
````
</details>

Every check command passes. Now I'm breaking each stated rule in the source on purpose, to confirm a test notices.


**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
C='app/api/routes/comments.py'; R='app/crud.py'; M='app/models.py'; S='app/api/routes/item_shares.py'; U='app/api/routes/utils.py'
mut=[
('superuser counts in comments',C,'superuser_counts=False\n    )\n    if not access','superuser_counts=True\n    )\n    if not access'),
('history unfiltered',S,'filters.append(col(ItemEvent.action).not_in(COMMENT_ACTIONS))','pass'),
('history count unfiltered',S,'select_from(ItemEvent).where(*filters)','select_from(ItemEvent).where(ItemEvent.item_id == id)'),
('list order',C,'.order_by(col(Comment.created_at), col(Comment.id))','.order_by(col(Comment.created_at).desc(), col(Comment.id))'),
('list item filter',C,'.where(Comment.item_id == id)\n        .order_by','.order_by'),
('count item filter',C,'select_from(Comment).where(Comment.item_id == id)','select_from(Comment)'),
('mine',C,'mine=comment.author_id == viewer.id','mine=True'),
('limit cap',C,'le=100)] = 100','le=1000)] = 100'),
('skip ge',C,'skip: Annotated[int, Query(ge=0)] = 0','skip: int = 0'),
('status 201',C,'status_code=201','status_code=200'),
('max 2000',M,'min_length=1, max_length=2000)','min_length=1, max_length=2001)'),
('blank',M,'if not value.strip():','if False:'),
('nul',M,'if "\\x00" in value:','if False:'),
('archived post',C,'    ensure_not_archived(item)\n\n    # Read','\n    # Read'),
('archived delete',C,'    ensure_not_archived(item)\n    comment =','    comment ='),
('lock post',C,'current_user, id, lock=True)\n    ensure_not_archived(item)\n\n','current_user, id)\n    ensure_not_archived(item)\n\n'),
('lock delete',C,'item, access = get_item_for_comments(session, current_user, id, lock=True)','item, access = get_item_for_comments(session, current_user, id)'),
('cross item',C,'if not comment or comment.item_id != id:','if not comment:'),
('delete others',C,'if access != ItemAccess.owner and comment.author_id != current_user.id:','if False:'),
('owner any',C,'if access != ItemAccess.owner and comment.author_id != current_user.id:','if comment.author_id != current_user.id:'),
('event commented',R,'session.add(comment)\n    record_item_event(\n        session=session, item_id=item_id, actor=actor, action=ItemAction.commented\n    )','session.add(comment)'),
('event deleted',R,'    record_item_event(\n        session=session,\n        item_id=db_comment.item_id,\n        actor=actor,\n        action=ItemAction.comment_deleted,\n    )\n',''),
('recip item filter',R,'ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented','ItemEvent.action == ItemAction.commented'),
('recip action filter',R,'ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented','ItemEvent.item_id == item.id'),
('recip active',R,'        col(User.is_active),\n    )','    )'),
('recip access',R,'        and get_item_access(\n            session=session, user=user, item=item, superuser_counts=False\n        )\n',''),
('recip superuser',R,'user=
... [1996 more characters]
````
<details><summary>result, 1341 chars</summary>

````
CAUGHT superuser counts in comments
CAUGHT history unfiltered
CAUGHT history count unfiltered
CAUGHT list order
CAUGHT list item filter
CAUGHT count item filter
CAUGHT mine
CAUGHT limit cap
CAUGHT skip ge
CAUGHT status 201
CAUGHT max 2000
CAUGHT blank
CAUGHT nul
CAUGHT archived post
CAUGHT archived delete
CAUGHT lock post
CAUGHT lock delete
CAUGHT cross item
CAUGHT delete others
CAUGHT owner any
CAUGHT event commented
CAUGHT event deleted
CAUGHT recip item filter
SURVIVED recip action filter
CAUGHT recip active
CAUGHT recip access
CAUGHT recip superuser
CAUGHT wants self
CAUGHT wants setting
CAUGHT share gate
CAUGHT test gate
CAUGHT test case
CAUGHT emails enabled
CAUGHT mail swallow
CAUGHT escape title
Command did not complete within its 600s timeout and was moved to the background (ID: bo76fmdtx). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/c25c1583-46c2-4deb-bba4-bd95b193e31b/tasks/bo76fmdtx.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**24. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/c25c1583-46c2-4deb-bba4-bd95b193e31b/tasks/bo76fmdtx.output
````
<details><summary>result, 874 chars</summary>

````
CAUGHT superuser counts in comments
CAUGHT history unfiltered
CAUGHT history count unfiltered
CAUGHT list order
CAUGHT list item filter
CAUGHT count item filter
CAUGHT mine
CAUGHT limit cap
CAUGHT skip ge
CAUGHT status 201
CAUGHT max 2000
CAUGHT blank
CAUGHT nul
CAUGHT archived post
CAUGHT archived delete
CAUGHT lock post
CAUGHT lock delete
CAUGHT cross item
CAUGHT delete others
CAUGHT owner any
CAUGHT event commented
CAUGHT event deleted
CAUGHT recip item filter
SURVIVED recip action filter
CAUGHT recip active
CAUGHT recip access
CAUGHT recip superuser
CAUGHT wants self
CAUGHT wants setting
CAUGHT share gate
CAUGHT test gate
CAUGHT test case
CAUGHT emails enabled
CAUGHT mail swallow
CAUGHT escape title
CAUGHT escape author
CAUGHT others see setting
CAUGHT null accepted
CAUGHT default off
 8 files changed, 196 insertions(+), 17 deletions(-)

[exited with code 0]
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
import pathlib
p=pathlib.Path('tests/api/routes/test_mail_settings.py'); s=p.read_text()
old='''    comment(client, silent, other_item)
    mock = mails["comments"]
'''
new='''    comment(client, silent, other_item)
    # Changing the item is not commenting on it
    share(client, owner, item_id, silent, "edit")
    url = f"{ITEMS}/{item_id}"
    assert client.put(url, headers=silent[1], json={"title": "New"}).is_success
    mock = mails["comments"]
'''
assert old in s; p.write_text(s.replace(old,new))
EOF
pytest -q -p no:warnings tests/api/routes/test_mail_settings.py | tail -1
cp app/crud.py /tmp/crud.bak; sed -i 's/ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented/ItemEvent.item_id == item.id/' app/crud.py; pytest -q -p no:warnings tests/api/routes/test_mail_settings.py | tail -1; cp /tmp/crud.bak app/crud.py
pytest -q -p no:warnings | tail -1; mypy app | tail -1; ty check app | tail -1; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1
cd ..; ursus check --strict; ursus affected --since HEAD; ls /work/handoff; git diff --stat HEAD -- backend/app | tail -1; grep -rn "comment\|email_notif" README.md backend/README.md | head
````
<details><summary>result, 1853 chars</summary>

````
10 passed in 9.66s
1 failed, 9 passed in 5.46s
168 passed in 61.70s (0:01:01)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
45 files already formatted
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DM-EVENT, HIST-01, HIST-02, POL-CONTENT, COMMENTS, POL-PRIVATE, DM-COMMENT, CMT-01, CMT-02, CMT-03, POL-MAIL, SET-01, CMT-04
Changed, but not in what they say: APP, POL-ARCHIVED

Not edited, but built on a change. Read each one:
HIST-03	Deleting an account records the ended shares	via DM-EVENT
HIST-04	Migration and lifetime of the history	via DM-EVENT
ARCH-01	Archive and restore an item	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 30 nodes
DEC-ACCESS	One function decides item access	binds 20 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-CONTENT	Editors work on the content, everything else is the owner's	binds 33 nodes
POL-PRIVATE	What people write to each other is none of a superuser's business	binds 33 nodes
POL-MAIL	People can switch mails off, and are never mailed about their own doings	binds 33 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
 8 files changed, 196 insertions(+), 17 deletions(-)
backend/README.md:113:If you don't want to use migrations at all, uncomment the lines in the file at `./backend/app/core/db.py` that end in:
backend/README.md:119:and comment the line in the file `scripts/prestart.sh` that contains:
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- [minor] `ursus edit ID --drop-assert P`: the same property stood under two checks of POL-PRIVATE and the command refused ("several checks have the assert"). Wanted a way to say which check. Removed the line from the JSON file and ran `ursus fmt`.
- [major, guessed] POL-HISTORY (every action is in the history, which superusers read) collides with "a superuser learns nothing about comments". Kept both: entries are recorded, and left out of the history for a superuser without ownership or share.
- [minor, guessed] Whether the superuser's test mail counts as "mail from us" and as "about something they did". Treated it as switchable; still sent to one's own address on request.
- [minor] The existing route-enumerating tests in test_item_archive.py expected 403 for editors and 409 for superusers on every new writing route. The request changes both for comments, so these tests and the assert texts of POL-CONTENT and POL-ARCHIVED got an explicit exception.
EOF
cat > /tmp/msg <<'EOF'
Add comments on items and a switch for email notifications

People the item belongs to or is shared with can list, add and delete
comments; a comment mails the owner and earlier commenters. Accounts get
email_notifications. Superusers as such learn nothing about comments.

Open decisions:
- History: comment actions are recorded but hidden from superusers without ownership or share; alternative: not recording them (POL-PRIVATE).
- POL-CONTENT old: "The one exception is that any user may remove their own share." New: "The exceptions are that any user may remove their own share, and comments: they are talk about the item, which everybody it belongs to or is shared with adds, and removes their own of." (POL-CONTENT)
- DOM-ACCESS old: "view may only read." New: "view may only read the item; comments are open to all three", and "For comments, being a superuser does not make anybody `owner`" (DOM-ACCESS).
- Archived items: comments can be read, not added or deleted (409); alternative: keep the talk open (CMT-02, CMT-03).
- A deleted account's comments stay as `Former member`; alternative: delete them (DM-COMMENT).
- Whoever lost access cannot delete their old comments (CMT-03).
- Somebody whose comment was deleted still counts as having commented (CMT-04).
- Deactivated accounts get no comment mail (CMT-04).
- Text is stored as sent, surrounding blanks included; NUL is refused (CMT-02).
- The test mail is not sent to accounts with mails off, and may be sent to oneself (POL-MAIL).
- email_notifications is null in other people's account records and only self can set it (SET-01).
EOF
git add -A && git commit -qF /tmp/msg; git status --short; git log --stat --oneline -1 | tail -3; ursus sync --code backend/app packages/react-email
````
<details><summary>result, 223 chars</summary>

````
 specgraph/nodes/policies/POL-MAIL.json             |  27 ++
 specgraph/nodes/policies/POL-PRIVATE.json          |  33 +++
 40 files changed, 1424 insertions(+), 36 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Comments and the email notifications setting are built in `backend/`, described in the spec graph, and committed as one commit.

**What you get**
- `GET`, `POST` and `DELETE` for `/items/{id}/comments`, with the permissions you described.
- Comment mails to the owner and earlier commenters who still have access. They name the item and the writer, never the text.
- `email_notifications` in `/users/me`, on by default, including for existing accounts. It needs the included database migration.
- Every mail that can be switched off now ends with your sentence, and nobody is mailed about their own actions.

**Check your privacy statement**
As built, superusers without ownership or a share get 403 on comments, and comment entries are hidden from their view of the item history. But they can still get at comments in two ways that already existed:
- They can share any item with themselves. The owner can see this in the share list and history.
- They can get into another account, by setting its password or using the reset link in the password mail preview.

If the promise has to hold against these too, they need to be restricted.

**What I decided for you**
- **History:** comments and deletions are recorded, because the project requires every action on an item to be. Only the superusers described above don't see them.
- **Existing rules:** view-only users can now comment, which changes two older rules that limited what they and editors could do.
- **Archived items:** comments can be read, but not added or deleted.
- **Deleted accounts:** their comments stay, shown as `Former member`.
- **Lost access:** people can no longer delete their old comments.
- **Who gets mail:** someone whose comment was deleted still counts as having commented. Deactivated accounts get nothing.
- **Test mail:** it isn't sent to accounts that switched mails off. A superuser can still send it to their own address.
- **Text:** it is stored as typed, including surrounding spaces.

The commit message lists these and a few smaller ones under `Open decisions`.

**Checks**
- **Tests:** all 168 pass.
- **Lint and types:** `mypy app`, `ty check app`, `ruff check` and `ruff format --check` are clean.
- **Database:** `alembic check` is clean, and the migration downgrades and upgrades with existing accounts set to on.
- **Spec graph:** `ursus check --strict` and `ursus sync` are ok, and all the graph's check commands passed.
- **Test strength:** I broke the rules in the code one at a time. One break went unnoticed (someone who only edited an item would have been mailed), so I added a test that now catches it.

I changed two existing tests, in `test_item_archive.py`, because editors may now comment and superusers get 403 rather than 409 on comments of archived items. The work log is in `/work/handoff/worklog.md`.
