# 3 / s1


**1. Bash** 
````
git status --short | head && git log --oneline | head -5 && ls . specgraph .claude/skills /opt/ursus/docs backend backend/app backend/app/api/routes backend/tests backend/tests/* && cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 14052 chars</summary>

````
f050540 Initial commit
backend/tests/__init__.py
backend/tests/conftest.py

.:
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

backend:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

backend/app:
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
__init__.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py

backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
__init__.py
routes

backend/tests/crud:
__init__.py
test_user.py

backend/tests/scripts:
__init__.py

backend/tests/utils:
__init__.py
item.py
user.py
utils.py

specgraph:
graph.json
nodes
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
    - 
... [11552 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline && ls specgraph/nodes && cat specgraph/graph.json; cd backend/app && cat models.py crud.py api/routes/items.py api/routes/item_shares.py api/routes/users.py api/deps.py api/main.py utils.py; 
````
<details><summary>result, 1987 chars</summary>

````
<persisted-output>
Output too large (40.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tool-results/bj867drzc.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context --outline; cat specgraph/graph.json
````
<details><summary>result, 8376 chars</summary>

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
... [5876 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat models.py crud.py api/routes/items.py api/routes/item_shares.py
````
<details><summary>result, 19141 chars</summary>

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
... [16641 more characters]
````
</details>

**5. Bash** 
````
cat api/routes/users.py api/routes/private.py api/routes/login.py api/deps.py api/main.py
````
<details><summary>result, 13959 chars</summary>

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
... [11459 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/utils.py app/initial_data.py; ls app/email-templates/src app/alembic/versions; cat tests/conftest.py tests/utils/*.py; ls tests/api/routes; cat pyproject.toml ../.pre-commit-config.yaml; ls scripts ../scripts ../hooks
````
<details><summary>result, 14340 chars</summary>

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
            "username": email,
      
... [11840 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context $(python3 -c "import json;print(' '.join(n['id'] for n in json.load(open('specgraph/graph.json'))['nodes']))") > /tmp/ctx.txt; wc -c /tmp/ctx.txt; head -c 28000 /tmp/ctx.txt
````
<details><summary>result, 14945 chars</summary>

````
14927 /tmp/ctx.txt
# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.

Rules: POL-BACKEND, DOM-ACCESS
Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE

# SHARE-DATA [feature]: Share storage

The share table, its migration and its lifetime.

Rules: POL-BACKEND, DOM-ACCESS
In: SHARE
Contains: DATA-01, DATA-02, DM-SHARE

# SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Rules: POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE
Contains: ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07

# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

# SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.

Rules: POL-BACKEND, DOM-ACCESS, DEC-MAIL
In: SHARE
Contains: MAIL-01, MAIL-02

# POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing unchanged. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.


# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete 
... [12445 more characters]
````
</details>

**8. Bash** 
````
cat specgraph/nodes/policies/POL-BACKEND.json specgraph/nodes/behaviors/MAIL-01.json specgraph/nodes/features/SHARE.json; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/edge-types.md; ursus new --help | tail -30; cat backend/app/email-templates/item_shared.html backend/app/email-templates/new_account.html backend/app/email-templates/reset_password.html| grep -n '{{'; cat backend/app/alembic/versions/c7da*.py; cat backend/app/core/db.py
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (42.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tool-results/bms07cngi.txt

Preview (first 2KB):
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
  "id": "MAIL-01",
  "type": "behavior",
  "title": "First share emails the recipient",
  "expectation": "When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
      "asserts": [
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat /opt/ursus/docs/node-types.md | head -150; ursus new --help | tail -30
````
<details><summary>result, 8531 chars</summary>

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
... [6031 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/core/db.py app/alembic/versions/c7da*.py; grep -n '{{' app/email-templates/item_shared.html app/email-templates/new_account.html app/email-templates/reset_password.html app/email-templates/test_email.html | cut -c1-300; cat tests/api/routes/test_item_shares.py | head -90; grep -n "email\|def test" tests/api/routes/test_item_shares.py | head -80; ls tests/scripts; cat scripts/lint.sh; grep -rn "DATA-01\|alembic\|downgrade" tests | head
````
<details><summary>result, 9362 chars</summary>

````
from sqlmodel import Session, create_engine, select

from app import crud
from app.core.config import settings
from app.models import User, UserCreate

engine = create_engine(str(settings.DATABASE_URL), pool_pre_ping=True)


# make sure all SQLModel models are imported (app.models) before initializing DB
# otherwise, SQLModel might fail to initialize relationships properly
# for more details: https://github.com/fastapi/full-stack-fastapi-template/issues/28


def init_db(session: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, create
    # the tables un-commenting the next lines
    # from sqlmodel import SQLModel

    # This works because the models are already imported and registered from app.models
    # SQLModel.metadata.create_all(engine)

    user = session.exec(
        select(User).where(User.email == settings.FIRST_SUPERUSER)
    ).first()
    if not user:
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            is_superuser=True,
        )
        user = crud.create_user(session=session, user_create=user_in)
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
app/email-templates/item_shared.html:1:<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; chars
... [6862 more characters]
````
</details>

I'm designing the history recording and checking where email addresses currently leak.


**11. Bash** 
````
cd /work/full-stack-fastapi-template && cat backend/tests/api/routes/test_users.py | grep -n "email\"\]\|\.email ==\|\"email\"\|def test" ; grep -rnE "\.email\b" frontend/src --include=*.tsx | grep -v client | head -20; python3 -c "
import re;s=open('backend/app/email-templates/item_shared.html').read();print(re.findall(r'.{60}\{\{[^}]*\}\}',s))"
````
<details><summary>result, 4804 chars</summary>

````
15:def test_get_users_superuser_me(
23:    assert current_user["email"] == settings.FIRST_SUPERUSER
26:def test_get_users_normal_user_me(
34:    assert current_user["email"] == settings.EMAIL_TEST_USER
37:def test_create_user_new_email(
47:        data = {"email": username, "password": password}
57:        assert user.email == created_user["email"]
60:def test_get_existing_user_as_superuser(
76:    assert existing_user.email == api_user["email"]
79:def test_get_non_existing_user_as_superuser(
90:def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
114:    assert existing_user.email == api_user["email"]
117:def test_get_existing_user_permissions_error(
132:def test_get_non_existing_user_permissions_error(
146:def test_create_user_existing_username(
154:    data = {"email": username, "password": password}
165:def test_create_user_by_normal_user(
170:    data = {"email": username, "password": password}
179:def test_retrieve_users(
198:        assert "email" in item
201:def test_update_user_me(
206:    data = {"full_name": full_name, "email": email}
214:    assert updated_user["email"] == email
217:    user_query = select(User).where(User.email == email)
220:    assert user_db.email == email
224:def test_update_password_me(
241:    user_query = select(User).where(User.email == settings.FIRST_SUPERUSER)
244:    assert user_db.email == settings.FIRST_SUPERUSER
267:def test_update_password_me_incorrect_password(
282:def test_update_user_me_email_exists(
290:    data = {"email": user.email}
300:def test_update_password_me_same_password_error(
319:def test_register_user(client: TestClient, db: Session) -> None:
323:    data = {"email": username, "password": password, "full_name": full_name}
330:    assert created_user["email"] == username
333:    user_query = select(User).where(User.email == username)
336:    assert user_db.email == username
342:def test_register_user_already_exists_error(client: TestClient) -> None:
346:        "email": settings.FIRST_SUPERUSER,
358:def test_update_user(
377:    user_query = select(User).where(User.email == username)
384:def test_update_user_not_exists(
397:def test_update_user_email_exists(
410:    data = {"email": user2.email}
420:def test_delete_user_me(client: TestClient, db: Session) -> None:
451:def test_delete_user_me_as_superuser(
463:def test_delete_user_super_user(
482:def test_delete_user_not_found(
493:def test_delete_user_current_super_user_error(
508:def test_delete_user_without_privilege
... [2304 more characters]
````
</details>

Design is settled: history is written in the same transaction as each change (including shares removed by account deletion), and one function decides how a person is named. Writing the code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, n=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    open(f, "w").write(s.replace(old, new, n))

f="app/models.py"
sub(f, '''class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''', '''class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
    # None unless the caller is this person or sent the address themselves
    email: EmailStr | None  # type: ignore[assignment]
    # What other people see this person as
    name: str
''')
sub(f, '''# Generic message''', '''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model, no ORM relationships: rows are removed by database cascades
class ItemHistory(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the account is deleted
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(32))
    created_at: datetime = Field(default_factory=get_datetime_utc)


class ItemHistoryEntryPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemHistoryEntryPublic]
    count: int


# Generic message''')

f="app/crud.py"
sub(f, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select\n")
sub(f, '''    Item,
    ItemAccess,
    ItemCreate,
''', '''    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemHistory,
''')
sub(f, '''    SharePermission,
    User,
    UserCreate,
    UserUpdate,
''', '''    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
    UserUpdate,
''')
sub(f, '''def get_user_by_email(''', '''def get_display_name(user: User | None) -> str:
    """
    How other people see this person. Never the full email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, show_email: bool) -> UserPublic:
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if show_email else None,
            "name": get_display_name(user),
        },
    )


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares this ends.
    """
    # Blocks new shares for this user until the account is gone
    session.exec(select(User.id).where(User.id == user.id).with_for_update())
    ended_shares = session.exec(
        delete(ItemShare)
        
... [11532 more characters]
````
<details><summary>result, 8830 chars</summary>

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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemhistory'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemhistory_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemhistory_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/2d85e18e2c3a_add_itemhistory_table.py ...  done
"""Add itemhistory table

Revision ID: 2d85e18e2c3a
Revises: c7da77eb8a43
Create Date: 2026-12-24 00:19:02.752551

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '2d85e18e2c3a'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemhistory',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=32), nullable=False),
    sa.Column('created_at', sqlmodel.sql.sqlty
... [6330 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
import glob
def sub(f, old, new):
    s = open(f).read(); assert old in s, (f, old); open(f, "w").write(s.replace(old, new, 1))
f=glob.glob("app/alembic/versions/*itemhistory*")[0]
sub(f,"sqlmodel.sql.sqltypes.UTCDateTime()","sa.DateTime(timezone=True)")
sub(f,"import sqlmodel.sql.sqltypes\n","")
f="tests/api/routes/test_item_shares.py"
sub(f,"                permission=SharePermission.edit,\n            )","                permission=SharePermission.edit,\n                actor_id=user_id,\n            )")
sub(f,'shared_by = f"{full_name} ({caller.email})" if full_name else caller.email','shared_by = full_name or caller.email.split("@")[0]')
sub(f,'''    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
''','''    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
    assert caller.email not in kwargs["subject"] + kwargs["html_content"]
''')
sub(f,'''<b>Bo</b> & Co ({owner.email}) "
        'shared''','''<b>Bo</b> & Co "
        'shared''')
f="tests/api/routes/test_users.py"
s=open(f).read()
a=s.index("def test_get_existing_user_as_superuser"); b=s.index("def test_get_non_existing_user_as_superuser")
seg=s[a:b].replace('    assert existing_user.email == api_user["email"]\n','    assert api_user["email"] is None\n    assert api_user["name"] == existing_user.email.split("@")[0]\n')
open(f,"w").write(s[:a]+seg+s[b:])
EOF
python /tmp/edit2.py
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.core.config import settings
from app.models import Item, ItemHistory, SharePermission, User
from tests.api.routes.test_item_shares import (
    add_share,
    headers_for,
    make_item,
    make_user,
)

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


@pytest.fixture(autouse=True)
def no_mail() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def history(
    client: TestClient, headers: dict[str, str], item_id: uuid.UUID | str
) -> list[tuple[str, str]]:
    response = client.get(f"{ITEMS}/{item_id}/history", headers=headers)
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == len(body["data"])
    assert all(set(entry) == {"action", "by", "at"} for entry in body["data"])
    return [(entry["action"], entry["by"]) for entry in body["data"]]


def rows(db: Session, item_id: uuid.UUID) -> list[ItemHistory]:
    db.expire_all()
    statement = select(ItemHistory).where(ItemHistory.item_id == item_id)
    return list(db.exec(statement).all())


def test_every_action_is_recorded_newest_first(
    client: TestClient, db: Session
) -> None:
    owner = make_user(db, full_name="Olive Owner")
    admin = ma
... [13859 more characters]
````
<details><summary>result (error), 3125 chars</summary>

````
Exit code 1
INFO  [alembic.runtime.migration] Running downgrade 2d85e18e2c3a -> c7da77eb8a43, Add itemhistory table
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 2d85e18e2c3a, Add itemhistory table
No new upgrade operations detected.
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
128 passed, 171 warnings in 27.98s
Success: no issues found in 20 source files
   |
15 |     email: EmailStr = Field(unique=True, index=True, max_length=255)
   |     ----- `UserBase.email` declared here

Found 1 diagnostic
All checks passed!
unformatted: File would be reformatted
  --> tests/api/routes/test_item_history.py:45:48
   |
44 |
   - def test_every_action_is_recorded_newest_first(
   -     client: TestClient, db: Session
   - ) -> None:
45 +
... [625 more characters]
````
</details>

**14. Bash** 
````
ty check app 2>&1 | head -30; ruff format app tests
````
<details><summary>result, 461 chars</summary>

````
error[incompatible-attribute-override]: Invalid override of attribute `email`
  --> app/models.py:64:5
   |
64 |     email: EmailStr | None  # type: ignore[assignment]
   |     ^^^^^ Type `str | None` is not assignable to inherited type `str`
   |
  ::: app/models.py:15:5
   |
15 |     email: EmailStr = Field(unique=True, index=True, max_length=255)
   |     ----- `UserBase.email` declared here

Found 1 diagnostic
1 file reformatted, 39 files left unchanged
````
</details>

**15. Bash** 
````
python - <<'EOF'
f="app/models.py"
s=open(f).read()
a=s.index("class UserPublic(UserBase):"); b=s.index("class UsersPublic(SQLModel):")
s=s[:a]+'''class UserPublic(SQLModel):
    # None unless the caller is this person or sent the address themselves
    email: EmailStr | None = Field(max_length=255)
    # What other people see this person as
    name: str
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    id: uuid.UUID
    created_at: datetime | None = None


'''+s[b:]
open(f,"w").write(s)
EOF
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
muts = [
 ("app/crud.py", 'return "Former member"', 'return "X"'),
 ("app/crud.py", 'user is None or not user.is_active', 'user is None'),
 ("app/crud.py", '(user.full_name or "").strip()', '(user.full_name or "")'),
 ("app/crud.py", 'user.email.rsplit("@", 1)[0]', 'user.email'),
 ("app/crud.py", '    if changed:\n', '    if True:\n'),
 ("app/crud.py", 'action=ItemAction.changed,', 'action=ItemAction.created,'),
 ("app/crud.py", 'action=ItemAction.unshared,\n        )\n    # The', 'action=ItemAction.changed,\n        )\n    # The'),
 ("app/crud.py", '    for (item_id,) in ended_shares:', '    for (item_id,) in []:'),
 ("app/crud.py", '.where(col(ItemShare.user_id) == user.id)\n        .returning', '.returning'),
 ("app/crud.py", 'if share.permission == permission:', 'if False:'),
 ("app/crud.py", 'return action == ItemAction.shared', 'return True'),
 ("app/crud.py", '    if session.exec(statement).first() is None:\n        return False', '    session.exec(statement)\n    if False:\n        return False'),
 ("app/crud.py", '        action=ItemAction.created,\n    )\n    session.commit', '        action=ItemAction.shared,\n    )\n    session.commit'),
 ("app/api/routes/items.py", '.where(ItemHistory.item_id == id)\n        .order_by', '.order_by'),
 ("app/api/routes/items.py", 'func.count()).select_from(ItemHistory).where(ItemHistory.item_id == id)', 'func.count()).select_from(ItemHistory)'),
 ("app/api/routes/items.py", 'col(ItemHistory.created_at).desc()', 'col(ItemHistory.created_at).asc()'),
 ("app/api/routes/items.py", 'le=100)] = 100', 'le=1000)] = 100'),
 ("app/api/routes/items.py", 'if not crud.get_item_access(session=session, user=current_user, item=item):', 'if False:'),
 ("app/api/routes/items.py", '        .offset(skip)\n        .limit(limit)\n    )\n    entries', '    )\n    entries'),
 ("app/api/routes/users.py", 'show_email=user.id == current_user.id', 'show_email=True'),
 ("app/api/routes/users.py", 'return crud.to_user_public(user, show_email=False)', 'return crud.to_user_public(user, show_email=True)'),
 ("app/api/routes/users.py", 'show_email = db_user.id == current_user.id or user_in.email == db_user.email', 'show_email = True'),
 ("app/api/routes/item_shares.py", 'shared_by = crud.get_display_name(curr
... [526 more characters]
````
<details><summary>result, 1623 chars</summary>

````
........................................................................ [ 56%]
........................................................                 [100%]
128 passed in 27.13s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
CAUGHT app/crud.py 'return "Former member"' -> 'return "X"'
CAUGHT app/crud.py 'user is None or not user.is_active' -> 'user is None'
CAUGHT app/crud.py '(user.full_name or "").strip()' -> '(user.full_name or "")'
CAUGHT app/crud.py 'user.email.rsplit("@", 1)[0]' -> 'user.email'
CAUGHT app/crud.py '    if changed:\n' -> '    if True:\n'
CAUGHT app/crud.py 'action=ItemAction.changed,' -> 'action=ItemAction.created,'
CAUGHT app/crud.py 'action=ItemAction.unshared,\n        )\n    # The' -> 'action=ItemAction.changed,\n   '
CAUGHT app/crud.py '    for (item_id,) in ended_shares:' -> '    for (item_id,) in []:'
CAUGHT app/crud.py '.where(col(ItemShare.user_id) == user.id)\n        ' -> '.returning'
CAUGHT app/crud.py 'if share.permission == permission:' -> 'if False:'
CAUGHT app/crud.py 'return action == ItemAction.shared' -> 'return True'
Command did not complete within its 120s timeout and was moved to the background (ID: bzcqx9jxi). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tasks/bzcqx9jxi.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

While the mutation checks run (they temporarily alter source files, so I'm only touching the graph), I'll write the spec nodes.


**16. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/graph.py <<'EOF'
import subprocess, json, sys
def u(*a):
    r = subprocess.run(["ursus", *a], capture_output=True, text=True)
    if r.returncode: print(a, r.stdout, r.stderr); sys.exit(1)
def new(ty, id, title, parent=None, links=(), cons=(), ver=None, asserts=(), **kw):
    a = ["new", ty, id, "--title", title]
    if parent: a += ["--parent", parent]
    for l in links: a += ["--link", l]
    for c in cons: a += ["--constraint", c]
    if ver: a += ["--verification", ver]
    for x in asserts: a += ["--assert", x]
    for k, v in kw.items(): a += ["--" + k, v]
    u(*a)
T = "cd backend && pytest tests/api/routes/"
H = T + "test_item_history.py::"
N = T + "test_names.py::"
R = T + "test_api_rules.py::"

new("feature", "APP", "Items application", description="The product: users keep items, share them and see what happened to them. Backend API below /api/v1.")
u("link", "APP", "contains", "SHARE")
u("root", "APP")
new("feature", "HISTORY", "What happened to an item", "APP", description="The history of each item: what was done to it and to who can reach it.")
new("feature", "NAMES", "How people are shown to each other", "APP", description="What one person gets to see of another: a name, not an email address.")

new("policy", "POL-NAMES", "Nobody is shown somebody else's email address", "APP",
 severity="hard",
 statement="We never show anybody's email address to somebody else, in the API or in mails, superusers included. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed it in. Everywhere else people see the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted.",
 links=["constrains:APP"],
 cons=["Everybody gets their own address, and an answer may repeat an address that the caller sent in that same request.",
       "A person's name comes from `get_display_name` in backend/app/crud.py; a full name of blanks only counts as none."],
 ver=N+"test_only_known_responses_have_an_email_field "+"tests/api/routes/test_names.py::test_display_name tests/api/routes/test_names.py::test_display_name_of_deleted_account",
 asserts=["no response schema beyond the user and share ones carries an email address", "full name, else the part before the @", "`Former member` for a deactivated or deleted account"])

new("policy", "POL-NEW-API", "Rules for new parts of the API", "APP",
 severity="hard",
 statement="The existing addresses stay as they are, because the frontend depends on them, but everything added from now on follows two rules: a list gives at most 100 entries at a time, a `limit` above 100 being refused with 422; and where something new is created, the answer is 201.",
 links=["constrains:APP"],
 cons=["The existing addresses that are not held to this are exactly the lists GET /items/, GET /users/ and GET /items/{id}/shares, and the answers of the POST addresses of i
... [7180 more characters]
````
<details><summary>result, 3613 chars</summary>

````
('new', 'behavior', 'NAME-01', '--title', 'User addresses of others are left out', '--parent', 'NAMES', '--link', 'implements:POL-NAMES', '--constraint', 'This holds for superusers in GET /users/, GET /users/{user_id} and PATCH /users/{user_id}; `full_name` stays the stored value, for editing.', '--verification', 'cd backend && pytest tests/api/routes/test_names.py::test_superuser_sees_no_address_of_others tests/api/routes/test_names.py::test_own_and_typed_in_addresses_are_returned', '--assert', 'a superuser gets no address of another account in list, read or update', '--assert', 'name is returned', '--assert', 'own and typed-in addresses are returned', '--expectation', "When a user record is returned, `name` holds how that person is shown, and `email` is null unless it is the caller's own or was sent by the caller in that request.")  error: behavior NAME-01 must not implements policy POL-NAMES (allowed: behavior -> domain, api_contract -> domain, behavior -> api_contract, behavior -> ui_contract); a policy binds a node by `POL-NAMES constrains NAME-01`, or through a group that contains it

Changed: APP, HISTORY, NAMES, POL-NAMES, POL-NEW-API, POL-HISTORY, DM-HISTORY, HIST-01, HIST-02, HIST-03, HIST-04

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-NAMES	Nobody is shown somebody else's email address	binds 24 nodes
POL-NEW-API	Rules for new parts of the API	binds 24 nodes
POL-HISTORY	An item's history is complete	binds 24 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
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
    "`Who shared it` is the caller (also when a superuser shares another's item): `Full
... [1113 more characters]
````
</details>

**17. Bash** 
````
sed -i 's/, links=\["implements:POL-NAMES"\],/,/' /tmp/graph.py && python3 - <<'EOF'
s=open('/tmp/graph.py').read()
a=s.index('new("feature", "APP"'); b=s.index('new("behavior", "NAME-01"')
open('/tmp/graph2.py','w').write(s[:a]+s[b:])
EOF
python3 /tmp/graph2.py && ursus check --strict; ursus fmt --check; echo $?; cat /tmp/claude-0/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tasks/bzcqx9jxi.output
````
<details><summary>result, 1781 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0
........................................................................ [ 56%]
........................................................                 [100%]
128 passed in 27.13s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
CAUGHT app/crud.py 'return "Former member"' -> 'return "X"'
CAUGHT app/crud.py 'user is None or not user.is_active' -> 'user is None'
CAUGHT app/crud.py '(user.full_name or "").strip()' -> '(user.full_name or "")'
CAUGHT app/crud.py 'user.email.rsplit("@", 1)[0]' -> 'user.email'
CAUGHT app/crud.py '    if changed:\n' -> '    if True:\n'
CAUGHT app/crud.py 'action=ItemAction.changed,' -> 'action=ItemAction.created,'
CAUGHT app/crud.py 'action=ItemAction.unshared,\n        )\n    # The' -> 'action=ItemAction.changed,\n   '
CAUGHT app/crud.py '    for (item_id,) in ended_shares:' -> '    for (item_id,) in []:'
CAUGHT app/crud.py '.where(col(ItemShare.user_id) == user.id)\n        ' -> '.returning'
CAUGHT app/crud.py 'if share.permission == permission:' -> 'if False:'
CAUGHT app/crud.py 'return action == ItemAction.shared' -> 'return True'
CAUGHT app/crud.py '    if session.exec(statement).first() is None:\n  ' -> '    session.exec(statement)\n  '
CAUGHT app/crud.py '        action=ItemAction.created,\n    )\n    sessi' -> '        action=ItemAction.shar'
CAUGHT app/api/routes/items.py '.where(ItemHistory.item_id == id)\n        .order_b' -> '.order_by'
CAUGHT app/api/routes/items.py 'func.count()).select_from(ItemHistory).where(ItemH' -> 'func.count()).select_from(Item'
CAUGHT app/api/routes/items.py 'col(ItemHistory.created_at).desc()' -> 'col(ItemHistory.created_at).as'
CAUGHT app/api/routes/items.py 'le=100)] = 100' -> 'le=1000)] = 100'
````
</details>

**18. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tasks/bzcqx9jxi.output | tail -8; cd /work/full-stack-fastapi-template && git status --short
````
<details><summary>result, 2047 chars</summary>

````
CAUGHT app/api/routes/items.py '.where(ItemHistory.item_id == id)\n        .order_b' -> '.order_by'
CAUGHT app/api/routes/items.py 'func.count()).select_from(ItemHistory).where(ItemH' -> 'func.count()).select_from(Item'
CAUGHT app/api/routes/items.py 'col(ItemHistory.created_at).desc()' -> 'col(ItemHistory.created_at).as'
CAUGHT app/api/routes/items.py 'le=100)] = 100' -> 'le=1000)] = 100'
CAUGHT app/api/routes/items.py 'if not crud.get_item_access(session=session, user=' -> 'if False:'
CAUGHT app/api/routes/items.py '        .offset(skip)\n        .limit(limit)\n    )\n' -> '    )\n    entries'
CAUGHT app/api/routes/users.py 'show_email=user.id == current_user.id' -> 'show_email=True'
CAUGHT app/api/routes/users.py 'return crud.to_user_public(user, show_email=False)' -> 'return crud.to_user_public(use'
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/login.py
 M backend/app/api/routes/private.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_item_shares.py
 M backend/tests/api/routes/test_users.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/2d85e18e2c3a_add_itemhistory_table.py
?? backend/tests/api/routes/test_api_rules.py
?? backend/tests/api/routes/test_item_history.py
?? backend/tests/api/routes/test_names.py
?? specgraph/nodes/behaviors/HIST-01.json
?? specgraph/nodes/behaviors/HIST-02.json
?? specgraph/nodes/behaviors/HIST-03.json
?? specgraph/nodes/behaviors/HIST-04.json
?? specgraph/nodes/behaviors/NAME-01.json
?? specgraph/nodes/data-models/DM-HISTORY.json
?? specgraph/nodes/features/APP.json
?? specgraph/nodes/features/HISTORY.json
?? specgraph/nodes/features/NAMES.json
?? specgraph/nodes/policies/POL-HISTORY.json
?? specgraph/nodes/policies/POL-NAMES.json
?? specgraph/nodes/policies/POL-NEW-API.json
````
</details>

**19. Bash** 
````
sleep 115; cat /tmp/claude-0/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tasks/bzcqx9jxi.output | tail -4; pgrep -f mut.py || echo done
````
<details><summary>result, 120 chars</summary>

````
?? ../specgraph/nodes/policies/POL-NAMES.json
?? ../specgraph/nodes/policies/POL-NEW-API.json

[exited with code 0]
done
````
</details>

**20. Bash** 
````
grep -E "CAUGHT|MISSED" /tmp/claude-0/-work-full-stack-fastapi-template/daae6c37-cc6d-406f-ac6e-3f44baa1aa24/tasks/bzcqx9jxi.output | tail -5; git diff --stat; ursus context HIST-01 HIST-02 HIST-03 HIST-04 DM-HISTORY NAME-01 MAIL-01 --checks
````
<details><summary>result, 4933 chars</summary>

````
CAUGHT app/api/routes/users.py 'show_email=user.id == current_user.id' -> 'show_email=True'
CAUGHT app/api/routes/users.py 'return crud.to_user_public(user, show_email=False)' -> 'return crud.to_user_public(use'
CAUGHT app/api/routes/users.py 'show_email = db_user.id == current_user.id or user' -> 'show_email = True'
CAUGHT app/api/routes/item_shares.py 'shared_by = crud.get_display_name(current_user)' -> 'shared_by = current_user.email'
MISSED app/models.py 'foreign_key="item.id", index=True, ondelete="CASCA' -> 'foreign_key="item.id", index=T'
 backend/app/api/routes/item_shares.py        |  13 ++-
 backend/app/api/routes/items.py              |  60 ++++++++---
 backend/app/api/routes/login.py              |   2 +-
 backend/app/api/routes/private.py            |   3 +-
 backend/app/api/routes/users.py              |  37 +++----
 backend/app/crud.py                          | 143 +++++++++++++++++++++++++--
 backend/app/models.py                        |  40 +++++++-
 backend/tests/api/routes/test_item_shares.py |   6 +-
 backend/tests/api/routes/test_users.py       |   3 +-
 specgraph/graph.json                         |  61 ++++++++++++
 specgraph/nodes/behaviors/MAIL-01.json       |   5 +-
 specgraph/nodes/decisions/DEC-ACCESS.json    |   5 +-
 specgraph/nodes/domain/DOM-ACCESS.json       |   3 +-
 specgraph/nodes/policies/POL-BACKEND.json    |   2 +-
 14 files changed, 326 insertions(+), 57 deletions(-)
cd backend && pytest tests/api/routes/test_item_history.py::test_whoever_opens_the_item_sees_its_history tests/api/routes/test_item_history.py::test_history_access_errors tests/api/routes/test_item_history.py::test_history_paging tests/api/routes/test_item_history.py::test_history_of_an_older_item_is_empty tests/api/routes/test_item_history.py::test_inactive_actor_is_a_former_member tests/api/routes/test_item_history.py::test_every_action_is_recorded_newest_first
  for HIST-01
  - owner, superuser, view and edit recipients can read it
  - others get 403, an unknown item 404
  - newest first
  - limit above 100 and negative values get 422, default 100, count is of all entries
  - older items are empty
  - a deactivated actor is `Former member`
cd backend && pytest tests/api/routes/test_item_history.py::test_every_action_is_recorded_newest_first tests/api/routes/test_item_history.py::test_saving_without_a_change_is_not_recorded tests/api/routes/test_item_history.py::test_refused_requests_are_not_recorded
  for HIST-02
  - each action is recorded with the
... [2433 more characters]
````
</details>

The one missed mutation changes only the model, and the cascade actually comes from the migration. I'll repeat it against the migration and then run the node checks.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend && export PYTHONWARNINGS=ignore; M=$(ls app/alembic/versions/*itemhistory*); cp $M /tmp/mig.bak
alembic downgrade c7da77eb8a43 >/dev/null 2>&1; sed -i "s/\['item.id'\], ondelete='CASCADE'/['item.id']/" $M; alembic upgrade head >/dev/null 2>&1; pytest -q -p no:warnings tests/api/routes/test_item_history.py::test_history_goes_with_the_item 2>&1 | tail -3
alembic downgrade c7da77eb8a43 >/dev/null 2>&1; cp /tmp/mig.bak $M; alembic upgrade head >/dev/null 2>&1
alembic downgrade fe56fa70289e 2>&1 | tail -1; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1
pytest -q -p no:warnings 2>&1 | tail -3; bash scripts/lint.sh 2>&1 | tail -8; ruff check tests; ruff format --check tests; cd ..; ursus check --strict; git status --short | wc -l; which typos
````
<details><summary>result (error), 902 chars</summary>

````
Exit code 1
FAILED tests/api/routes/test_item_history.py::test_history_goes_with_the_item[owner_by_admin]
ERROR tests/api/routes/test_item_history.py::test_history_goes_with_the_item[owner_by_admin]
3 failed, 1 error in 2.68s
INFO  [alembic.runtime.migration] Running downgrade c7da77eb8a43 -> fe56fa70289e, Add itemshare table
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 2d85e18e2c3a, Add itemhistory table
No new upgrade operations detected.
........................................................................ [ 56%]
........................................................                 [100%]
128 passed in 37.53s
+ mypy app
Success: no issues found in 20 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
20 files already formatted
All checks passed!
20 files already formatted
ok: 0 error(s), 0 warning(s)
30
````
</details>

**22. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major):** the request says nobody is ever shown somebody else's address, with one exception (the list of shares). It does not mention the superuser user-management endpoints, which the frontend's admin page uses. I applied the rule literally (email is null there). Consequence: the admin table's email column is empty and the edit form is no longer prefilled with the address.
- **Guess (minor):** whether an answer may repeat an address the caller sent in the same request (POST share, POST /users/, signup). Decided yes and wrote it into POL-NAMES.
- **Guess (minor):** whether deactivating an account or granting superuser belongs in item histories. Decided no (POL-HISTORY).
- **Repository vs. request (minor):** existing tests asserted the old behaviour (superuser sees addresses, share mail contains the sharer's address), and POL-BACKEND said existing tests stay unchanged. Changed those assertions, one `set_item_share` call (new `actor_id`), and the sentence in POL-BACKEND.
- **Tool (minor):** `ursus new behavior ... --link implements:POL-NAMES` was refused (behavior may not implement a policy). The message was clear; dropped the link, since the policy binds it through the root feature.
EOF
cd /work/full-stack-fastapi-template && git add -A && git commit -q -F - <<'EOF'
Add item history and stop showing email addresses to others

- GET /items/{id}/history lists what happened to an item, newest first.
  Entries are written in the same transaction as the change, including the
  shares ended by deleting an account. New table itemhistory.
- People are shown by full name, else the part before the @, else
  "Former member". The share mail and the user endpoints follow this.
- New spec root APP with rules for names, history and new API parts.

Breaking for the frontend: UserPublic.email is null for other accounts, so
the admin user table and edit form no longer get addresses.

Open decisions:
- Superuser user endpoints hide others' addresses; alternative: exempt user administration (POL-NAMES, NAME-01)
- An answer may repeat an address sent in the same request; alternative: omit it from POST share and POST users (POL-NAMES)
- UserPublic gained `name`, `full_name` stays as stored; alternative: no new field (NAME-01)
- Deactivation and superuser changes are not history events; alternative: record them on affected items (POL-HISTORY)
- History entries name only the actor, not who was shared with; alternative: add the affected person (DM-HISTORY)
- POL-BACKEND: "Existing tests keep passing unchanged." is now "Existing tests keep passing unchanged, except where a rule of the product changes what they assert."
- MAIL-01: "`Full Name (email)`, or just the email without a full name" is now the name as POL-NAMES says
EOF
ursus sync --code backend/app backend/tests; git status --short | wc -l; git log --oneline | head -2
````
<details><summary>result, 138 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
0
165c5e8 Add item history and stop showing email addresses to others
f050540 Initial commit
````
</details>

I added `GET /api/v1/items/{id}/history` and stopped showing other people's email addresses, in one commit (`165c5e8`).

**Check this before deploying: the admin page is affected.** I applied your "never, with one exception" rule to superusers too, so the user list, read and update endpoints now return `email: null` for other accounts. In the current frontend the admin table's email column will be empty. The edit form will ask for an address again, and whatever is typed there replaces the account's address. If user administration should be a second exception, it's a small change.

**What you get**
- **History:** entries are newest first, visible to everyone who can open the item, with at most 100 per request. It records creating, changing, sharing, permission changes and unsharing, including shares that end because someone's account is deleted.
- **Names:** the share mail and the user endpoints now use the full name, else the part before the `@`, else `Former member`.
- **Spec graph:** the history, the naming rule and your two rules for new API parts are written in, so they apply to later work too.

**Other decisions I made for you**
- An answer may repeat an address the caller just sent, for example when sharing an item, creating a user or signing up.
- User records have a new `name` field; `full_name` stays as stored, so editing still works.
- Deactivating an account or making someone a superuser doesn't appear in item histories.
- A history entry says who acted, but not who was shared with or what changed. If owners need that to settle arguments, I'd add it soon, because it can't be filled in for past entries.
- I updated existing tests that expected the old email behaviour, and loosened the spec rule that said existing tests must stay unchanged.

**Checks**
- **Tests and linting:** all 128 tests pass; `mypy`, `ty`, `ruff check` and `ruff format --check` are clean.
- **Migration:** downgrade, upgrade and `alembic check` succeed.
- **Spec graph:** `ursus check --strict` and `ursus sync` are ok.
- **Do the tests catch breakage?** I deliberately broke the code in 25 ways. The tests caught 24; the other only changed the model, and the same break made in the migration was caught.

No test covers simultaneous edits of the same item, or a share created while that account is being deleted. I didn't run the `typos` hook (it isn't installed) or regenerate the frontend client. The work log is in `/work/handoff/worklog.md`.
