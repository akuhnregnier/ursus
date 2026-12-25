# 2 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls -a . specgraph .claude/skills backend backend/app /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null | head -80; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16693 chars</summary>

````
a532044 Initial commit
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

specgraph:
.
..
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rule
... [14193 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 5041 chars</summary>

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
... [2541 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py; ls app/api app/api/routes app/core app/alembic/versions app/email-templates/* tests tests/*/ tests/*/*/ scripts; cat app/api/main.py app/api/deps.py app/api/routes/items.py
````
<details><summary>result, 21970 chars</summary>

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
... [19470 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/routes/private.py app/api/routes/login.py app/api/routes/utils.py; cat app/email-templates/item_shared.html | head -30; grep -rn "email\|full_name\|{{" app/email-templates/*.html | grep "{{"; cat tests/conftest.py tests/utils/*.py; cat app/alembic/versions/c7da*
````
<details><summary>result, 2226 chars</summary>

````
<persisted-output>
Output too large (57.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e98c8b73-cd00-4601-8d68-cd430676d350/tool-results/bhocomszj.txt

Preview (start and end):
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

[… 55.4KB omitted …]
    return f"{random_lower_string()}@{random_lower_string()}.com"


def get_superuser_token_headers(client: TestClient) -> dict[str, str]:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    tokens = r.json()
    a_token = tokens["access_token"]
    headers = {"Authorization": f"Bearer {a_token}"}
    return headers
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
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE DOM-ACCESS; ursus context SHARE --checks | head -60; cat specgraph/graph.json | head -60; ls specgraph/nodes | head; cat /opt/ursus/docs/node-types.md | head -80; cat .pre-commit-config.yaml; cat backend/scripts/lint.sh
````
<details><summary>result, 10177 chars</summary>

````
# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.

Rules: the shared ones, POL-BACKEND
Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE

# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.


# Binding: rules and contracts

## POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing unchanged. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.

Shared rules, which bind every node above: DOM-ACCESS

What to run when the work is done: the same command with `--checks`
# Checks of the nodes

none

#
... [7677 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py; 
````
<details><summary>result, 5092 chars</summary>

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
... [2592 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py; cat app/api/routes/private.py app/api/routes/login.py app/api/routes/utils.py
````
<details><summary>result, 12565 chars</summary>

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
... [10065 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; for f in app/email-templates/*.html; do echo "== $f"; grep -o "{{[^}]*}}" $f; done; cat tests/conftest.py tests/utils/{item,user}.py; cat app/core/db.py app/initial_data.py
````
<details><summary>result, 5751 chars</summary>

````
== app/email-templates/item_shared.html
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ item_title }}
{{ shared_by }}
{{ link }}
{{ link }}
{{ link }}
{{ project_name }}
== app/email-templates/new_account.html
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ username }}
{{ password }}
{{ link }}
{{ link }}
{{ link }}
{{ project_name }}
== app/email-templates/reset_password.html
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ username }}
{{ project_name }}
{{ link }}
{{ link }}
{{ link }}
{{ valid_hours }}
{{ project_name }}
== app/email-templates/test_email.html
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ email }}
{{ project_name }}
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
from
... [3251 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 ITEM-02 MAIL-01 DATA-02 DM-SHARE
````
<details><summary>result, 10429 chars</summary>

````
# MANAGE-01 [behavior]: Owner shares an item by email

When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.
Constraints:
- Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.
- Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.
- A superuser may create a share for any non-owner, including themselves.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
Constraints:
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
Constraints:
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
Constraints:
- Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-06 [behavior]: Recipients can remove themselves

When a user with a v
... [7929 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -rn "crud\.\|shared_by\|\[\"email\"\]" tests | grep -v "create_user\|get_user_by_email\|authenticate" ; grep -n "def test\|email" tests/api/routes/test_users.py | sed -n 1,200p; grep -rn "crud\." app --include=*.py | grep -v alembic; grep -rn "email" ../frontend/src/routes/_layout/admin.tsx ../frontend/src/components/Admin/*.tsx | head; pytest -q 2>&1 | tail -3
````
<details><summary>result, 8784 chars</summary>

````
tests/api/routes/test_item_shares.py:183:            return crud.set_item_share(
tests/api/routes/test_item_shares.py:422:    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
tests/api/routes/test_item_shares.py:437:        f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'
tests/api/routes/test_item_shares.py:439:    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
tests/api/routes/test_users.py:23:    assert current_user["email"] == settings.FIRST_SUPERUSER
tests/api/routes/test_users.py:34:    assert current_user["email"] == settings.EMAIL_TEST_USER
tests/api/routes/test_users.py:57:        assert user.email == created_user["email"]
tests/api/routes/test_users.py:76:    assert existing_user.email == api_user["email"]
tests/api/routes/test_users.py:114:    assert existing_user.email == api_user["email"]
tests/api/routes/test_users.py:214:    assert updated_user["email"] == email
tests/api/routes/test_users.py:330:    assert created_user["email"] == username
tests/utils/user.py:47:        user = crud.update_user(session=db, db_user=user, user_in=user_in_update)
tests/utils/item.py:16:    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
tests/crud/test_user.py:88:        crud.update_user(session=db, db_user=user, user_in=user_in_update)
12:from tests.utils.utils import random_email, random_lower_string
15:def test_get_users_superuser_me(
23:    assert current_user["email"] == settings.FIRST_SUPERUSER
26:def test_get_users_normal_user_me(
34:    assert current_user["email"] == settings.EMAIL_TEST_USER
37:def test_create_user_new_email(
41:        patch("app.utils.send_email", return_value=None),
45:        username = random_email()
47:        data = {"email": username, "password": password}
55:        user = crud.get_user_by_email(session=db, email=username)
57:        assert user.email == created_user["email"]
60:def test_get_existing_user_as_superuser(
63:    username = random_email()
65:    user_in = UserCreate(email=username, password=password)
74:    existing_user = crud.get_user_by_email(session=db, email=username)
76:    assert existing_user.email == api_user["email"]
79:def test_get_non_existing_user_as_superuser(
90:def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
91:    username = random_email()
93:    user_in = UserCreate(email=username, password=password)
112:    existing_user = crud.get_user_by_email(session=db, email=u
... [6284 more characters]
````
</details>

I've read the graph and code. Next I'm checking the existing tests that the new naming rule touches, then writing the spec nodes.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 160,215p tests/api/routes/test_item_shares.py; sed -n 395,450p tests/api/routes/test_item_shares.py; sed -n 60,116p tests/api/routes/test_users.py;  cat ../specgraph/nodes/features/SHARE.json; cat ../specgraph/nodes/policies/POL-BACKEND.json; sed -n 1,80p /opt/ursus/docs/constraints.md; ursus show MAIL-01 --checks; ursus root --help
````
<details><summary>result, 13147 chars</summary>

````
    headers = headers_for(client, db, owner)
    for permission in ("view", "edit", "edit"):
        response = client.post(
            shares_url(item),
            headers=headers,
            json=share_body(recipient, permission),
        )
        assert response.status_code == 200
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
    send_email.assert_not_called()


def test_manage_shares_item_not_found(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    user = make_user(db)
    url = f"{ITEMS}/{uuid.uuid4()}/shares"
    for headers in (headers_for(client, db, user), superuser_token_headers):
        for response in (
            client.post(url, headers=headers, json=share_body(user)),
            client.get(url, headers=headers),
            client.delete(f"{url}/{user.id}", headers=headers),
        ):
            assert response.status_code == 404
           
... [10647 more characters]
````
</details>

Now writing the spec first: a product root so the new product-wide rules bind future features too, then the history and naming nodes.


**12. Bash** 
````
cd /work/full-stack-fastapi-template
set -e
ursus new feature APP --title "The product" --text "Users keep items and share them with each other. Its API is the backend (backend/)." --link contains:SHARE
ursus root APP
ursus new feature HISTORY --title "Item history" --text "What happened to an item, who did it and when."
ursus new feature PEOPLE --title "How people are shown to each other" --text "What somebody gets to see of another person."
ursus link APP contains HISTORY
ursus link APP contains PEOPLE

ursus new policy POL-NEW-API --title "What clients can expect from new parts of the API" --severity hard \
 --text "Every part of the API that is added from now on follows both: (1) a list gives at most 100 entries at a time, and a limit above 100 is refused with 422; (2) where something new is created, the answer is 201. The addresses that existed before this rule stay as they are, because the frontend depends on them: GET /items/, GET /items/{id}/shares and GET /users/ keep their limit handling, and POST /items/, POST /items/{id}/shares, POST /users/, POST /users/signup and POST /private/users/ keep answering 200." \
 --verification "cd backend && pytest tests/api/routes/test_item_history.py -k limit" --assert "history: limit 101 is refused with 422 and limit 100 is accepted"
ursus link POL-NEW-API constrains APP

ursus new policy POL-NAMES --title "Nobody is shown another person's email address" --severity hard \
 --text "Nobody is ever shown the email address of somebody else, in the API, in mails or anywhere else, whatever is added from now on, superusers included as readers. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed the address in. Everywhere else people are shown by name: the full name; if there is none (or it is blank), the part of the address before the @; and Former member for somebody whose account is deactivated or deleted." \
 --constraint "The name is computed in one place, display_name in backend/app/crud.py; whatever names a person uses it." \
 --constraint "An answer may repeat an address that the caller sent in that same request, and a mail to a person may name that person's own address: neither shows the caller somebody else's address they did not have." \
 --verification "cd backend && pytest tests/api/routes/test_names.py" --assert "full name, else the part before the @, else Former member for deactivated or deleted accounts" --assert "no answer or mail carries another person's address outside the share list"
ursus link POL-NAMES constrains APP

ursus new policy POL-HISTORY --title "Whatever is done to an item is in its history" --severity hard \
 --text "Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included, and whatever way of doing it is added from now on: owners settle arguments with the history, so it has to be complete. Today that is created, changed, shared, permission_change
... [5475 more characters]
````
<details><summary>result, 3465 chars</summary>

````
created nodes/features/APP.json
APP is now the root
created nodes/features/HISTORY.json
note: HISTORY: APP does not contain it, so rules on APP do not bind it (`--parent`, or `ursus link GROUP contains HISTORY`)
created nodes/features/PEOPLE.json
note: PEOPLE: APP does not contain it, so rules on APP do not bind it (`--parent`, or `ursus link GROUP contains PEOPLE`)
linked
linked
created nodes/policies/POL-NEW-API.json
linked
created nodes/policies/POL-NAMES.json
linked
created nodes/policies/POL-HISTORY.json
linked
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/HIST-04.json
created nodes/behaviors/NAME-01.json
linked
linked
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, MAIL-01, APP, HISTORY, PEOPLE, POL-NEW-API, POL-NAMES, POL-HISTORY, DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 23 nodes
POL-NEW-API	What clients can expect from new parts of the API	binds 23 nodes
POL-NAMES	Nobody is shown another person's email address	binds 23 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

POL-BACKEND [policy]: Backend conventions for the sharing work (constrains HISTORY, constrains PEOPLE, constrains SHARE)
MAIL-01 [behavior]: First share emails the recipient (in SHARE-MAIL, depends_on MANAGE-02)
APP [feature]: The product (no links)
HISTORY [feature]: Item history (in APP)
PEOPLE [feature]: How people are shown to each other (in APP)
POL-NEW-API [policy]: What clients can expect from new parts of the API (constrains APP)
POL-NAMES [policy]: Nobody is shown another person's email address (constrains APP)
POL-HISTORY [policy]: Whatever is done to an item is in its history (constrains APP)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
HIST-01 [behavior]: Actions on an item are recorded (in HISTORY, depends_on DM-EVENT)
HIST-02 [behavior]: Read an item's history (in HISTORY, depends_on HIST-01)
HIST-03 [behavior]: Deleting an account records the s
... [965 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template
ursus link DOM-ACCESS constrains HIST-02; ursus link DEC-ACCESS constrains HIST-02
cd backend
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text(); assert s.count(old) == 1, (f, old); p.write_text(s.replace(old, new))

f = "app/models.py"
sub(f, '''class UsersPublic(SQLModel):
    data: list[UserPublic]''', '''# An account as the API returns it
class UserAccount(UserPublic):
    # Null for another person's account, unless the caller just sent the address
    email: EmailStr | None  # type: ignore[assignment]
    # How the person is shown to others
    name: str


class UsersPublic(SQLModel):
    data: list[UserAccount]''')
sub(f, '''# Properties to receive when sharing an item''', '''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# One entry of an item's history. No ORM relationships: the database removes the
# rows with their item and clears actor_id with the actor's account.
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(20))
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )


class ItemHistoryEntry(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemHistoryEntry]
    count: int


# Properties to receive when sharing an item''')
# match how the other timestamps are declared
sub(f, '''    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )
''', '''    created_at: datetime = Field(default_factory=get_datetime_utc)
''')

f = "app/crud.py"
sub(f, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select, update\n")
sub(f, '''    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,''', '''    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,''')
sub(f, '''def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.commit()''', '''def display_name(user: User | None) -> str:
    """
    How a person is shown to others. Never their email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def _record_item_
... [13628 more characters]
````
<details><summary>result (error), 3502 chars</summary>

````
Exit code 1
linked
linked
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
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/a5297236389f_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: a5297236389f
Revises: c7da77eb8a43
Create Date: 2026-12-25 05:58:45.914764

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'a5297236389f'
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
    sa.Column('created_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=False),
    sa.ForeignKeyConstraint(['actor_id'], ['user.id'], ondelete
... [1002 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
import pathlib,re,glob
p=pathlib.Path("app/models.py"); s=p.read_text()
a=s.index("# Properties to return via API, id is always required\nclass UserPublic"); b=s.index("class UsersPublic")
s=s[:a]+'''# Properties to return via API, id is always required
class UserPublic(SQLModel):
    id: uuid.UUID
    # Null for another person's account, unless the caller just sent the address
    email: EmailStr | None
    # How the person is shown to others
    name: str
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    created_at: datetime | None = None


'''+s[b:]
s=s.replace("data: list[UserAccount]","data: list[UserPublic]")
p.write_text(s)
for f in glob.glob("app/api/routes/*.py"):
    p=pathlib.Path(f); s=p.read_text()
    if "UserAccount" in s: p.write_text(s.replace("UserAccount","UserPublic"))
for f in glob.glob("app/alembic/versions/*itemevent*.py"):
    p=pathlib.Path(f); s=p.read_text()
    s=s.replace("sqlmodel.sql.sqltypes.UTCDateTime()","sa.DateTime(timezone=True)").replace("import sqlmodel.sql.sqltypes\n","").replace("    # ### commands auto generated by Alembic - please adjust! ###\n","").replace("    # ### end Alembic commands ###\n","")
    p.write_text(s)
EOF
ruff format app; ruff check --fix app; mypy app; ty check app; grep -rn "UserPublic\|to_account" app/api/routes | head -30
alembic upgrade head 2>&1 | tail -2; alembic check 2>&1 | tail -2
````
<details><summary>result, 2326 chars</summary>

````
20 files left unchanged
Found 1 error (1 fixed, 0 remaining).
Success: no issues found in 20 source files
All checks passed!
app/api/routes/login.py:10:from app.api.routes.users import to_account
app/api/routes/login.py:13:from app.models import Message, NewPassword, Token, UserPublic, UserUpdate
app/api/routes/login.py:46:@router.post("/login/test-token", response_model=UserPublic)
app/api/routes/login.py:51:    return to_account(current_user, current_user)
app/api/routes/users.py:20:    UserPublic,
app/api/routes/users.py:31:def to_account(user: User, caller: User, sent_email: str | None = None) -> UserPublic:
app/api/routes/users.py:37:    return UserPublic.model_validate(
app/api/routes/users.py:66:    users_public = [to_account(user, current_user) for user in users]
app/api/routes/users.py:73:    response_model=UserPublic,
app/api/routes/users.py:98:    return to_account(user, current_user, sent_email=user_in.email)
app/api/routes/users.py:101:@router.patch("/me", response_model=UserPublic)
app/api/routes/users.py:120:    return to_account(current_user, current_user)
app/api/routes/users.py:144:@router.get("/me", response_model=UserPublic)
app/api/routes/users.py:149:    return to_account(current_user, current_user)
app/api/routes/users.py:165:@router.post("/signup", response_model=UserPublic)
app/api/routes/users.py:178:    return to_account(user, user)
app/api/routes/users.py:181:@router.get("/{user_id}", response_model=UserPublic)
app/api/routes/users.py:190:        return to_account(current_user, current_user)
app/api/routes/users.py:198:    return to_account(user, current_user)
app/api/routes/users.py:204:    response_model=UserPublic,
app/api/routes/users.py:231:    return to_account(db_user, current_user, sent_email=user_in.email)
app/api/routes/private.py:7:from app.api.routes.users import to_account
app/api/routes/private.py:11:    UserPublic,
app/api/routes/private.py:24:@router.post("/users/", response_model=UserPublic)
app/api/routes/private.py:40:    return to_account(user, user)
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> a5297236389f, Add itemevent table
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
````
</details>

Code type-checks. Now the tests: two existing ones need updating for the new rules, plus new history and naming tests.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend
ursus edit POL-BACKEND --replace "except where a requested change of behaviour contradicts what they assert." "except where a requested change contradicts what they assert or changes what a function they call needs."
python - <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text(); assert s.count(old) == 1, (f, old); p.write_text(s.replace(old, new))
f="tests/api/routes/test_item_shares.py"
sub(f,'''                permission=SharePermission.edit,
            )''','''                permission=SharePermission.edit,
                actor_id=user_id,
            )''')
sub(f,'''    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
''','''    shared_by = full_name or caller.email.split("@")[0]
''')
sub(f,'''    assert "{{" not in kwargs["html_content"]

    share("edit")''','''    assert "{{" not in kwargs["html_content"]
    assert caller.email not in kwargs["subject"] + kwargs["html_content"]

    share("edit")''')
f="tests/api/routes/test_users.py"
sub(f,'''    api_user = r.json()
    existing_user = crud.get_user_by_email(session=db, email=username)
    assert existing_user
    assert existing_user.email == api_user["email"]


def test_get_non_existing_user_as_superuser(''','''    api_user = r.json()
    assert api_user["email"] is None
    assert api_user["name"] == username.split("@")[0]


def test_get_non_existing_user_as_superuser(''')
EOF
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from threading import Barrier
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, ItemUpdate, SharePermission, User, UserCreate
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


def make_user(db: Session, **fields: Any) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), **fields
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session, **owner_fields: Any) -> tuple[Item, User]:
    owner = make_user(db, **owner_fields)
    item = crud.create_item(
        session=db,
        item_in=create_r
... [14546 more characters]
````
<details><summary>result, 2003 chars</summary>

````
edited
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/1baae3b9-6368-4c69-b2bb-47660194dcef/shares "HTTP/1.1 200 OK"
------------------------------ Captured log call -------------------------------
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/1baae3b9-6368-4c69-b2bb-47660194dcef/shares "HTTP/1.1 200 OK"
=============================== warnings summary ===============================
../.venv/lib/python3.14/site-packages/anyio/pytest_plugin.py:14
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

app/core/config.py:75

app/core/config.py:75

app/core/config.py:75

tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
    return self._jws.encode(

tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
1 failed, 121 passed, 162 warnings in 51.10s
All checks passed!
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A35 "def test_share_email_escapes_html" tests/api/routes/test_item_shares.py
````
<details><summary>result, 1325 chars</summary>

````
455:def test_share_email_escapes_html(
456-    client: TestClient, db: Session, send_email: MagicMock
457-) -> None:
458-    owner = make_user(db, full_name="<b>Bo</b> &\r\nCo")
459-    item = Item(title="<b>Tea</b> &\n\n biscuits", owner_id=owner.id)
460-    db.add(item)
461-    db.commit()
462-    db.refresh(item)
463-    response = client.post(
464-        shares_url(item),
465-        headers=headers_for(client, db, owner),
466-        json=share_body(make_user(db)),
467-    )
468-    assert response.status_code == 200
469-    kwargs = send_email.call_args.kwargs
470-    assert kwargs["subject"] == (
471-        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "
472-        'shared "<b>Tea</b> & biscuits" with you'
473-    )
474-    html_content = kwargs["html_content"]
475-    assert "<b>" not in html_content
476-    assert "&lt;b&gt;Tea&lt;/b&gt; &amp;" in html_content
477-    assert "&lt;b&gt;Bo&lt;/b&gt; &amp;" in html_content
478-
479-
480-@pytest.mark.parametrize(
481-    "failing",
482-    [
483-        "app.api.routes.item_shares.send_email",
484-        "app.api.routes.item_shares.generate_item_shared_email",
485-    ],
486-)
487-def test_share_email_failure_does_not_fail_share(
488-    client: TestClient, db: Session, failing: str
489-) -> None:
490-    item, owner = make_item(db)
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i 's|        f"{settings.PROJECT_NAME} - <b>Bo</b> \& Co ({owner.email}) "|        f"{settings.PROJECT_NAME} - <b>Bo</b> \& Co "|' tests/api/routes/test_item_shares.py
pytest -q 2>&1 | tail -3; ruff check app tests; ruff format app tests --check; mypy app; ty check app
cp -r app /tmp/appbak
mut(){ python - "$1" "$2" "$3" <<'EOF'
import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(); assert sys.argv[2] in s,sys.argv[2]; p.write_text(s.replace(sys.argv[2],sys.argv[3],1))
EOF
echo "== $1: $2 -> $3"; pytest -q -p no:warnings tests/api/routes/test_item_history.py tests/api/routes/test_names.py tests/api/routes/test_item_shares.py tests/api/routes/test_users.py 2>&1 | tail -1; cp /tmp/appbak/${1#app/} $1; }
R=app/api/routes/items.py; C=app/crud.py
mut $R "le=100" "le=101"
mut $R "Query(ge=0)] = 0" "Query()] = 0"
mut $R ".where(ItemEvent.item_id == id)
        .order" ".order"
mut $R "select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)" "select(func.count()).select_from(ItemEvent)"
mut $R "col(ItemEvent.created_at).desc()" "col(ItemEvent.created_at).asc()"
mut $R ".offset(skip)
        .limit(limit)
    )
    entries" ".limit(limit)
    )
    entries"
mut $R "    if not crud.get_item_access(" "    if False and crud.get_item_access("
mut $C 'session.refresh(db_item, with_for_update={"key_share": True})' 'pass'
mut $C "    if changes:
" "    if True:
"
mut $C ".with_for_update()
    )
    while" "
    )
    while"
mut $C "if share.permission == permission:" "if False:"
mut $C ".where(col(ItemShare.user_id) == db_user.id)" ""
mut $C "    for row in session.exec(statement).all():" "    for row in []:"
mut $C "if user is None or not user.is_active:" "if user is None:"
mut $C "full_name = (user.full_name or \"\").strip()" "full_name = user.full_name or \"\""
mut app/api/routes/users.py "may_see_email = user.id == caller.id or" "may_see_email = True or"
mut app/api/routes/users.py "or user.email == sent_email" ""
git -C .. status --short
````
<details><summary>result, 3311 chars</summary>

````
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
122 passed, 162 warnings in 56.63s
All checks passed!
39 files already formatted
Success: no issues found in 20 source files
All checks passed!
== app/api/routes/items.py: le=100 -> le=101
1 failed, 71 passed in 35.94s
== app/api/routes/items.py: Query(ge=0)] = 0 -> Query()] = 0
1 failed, 71 passed in 32.23s
== app/api/routes/items.py: .where(ItemEvent.item_id == id)
        .order -> .order
2 failed, 70 passed in 33.99s
== app/api/routes/items.py: select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id) -> select(func.count()).select_from(ItemEvent)
2 failed, 70 passed in 32.20s
== app/api/routes/items.py: col(ItemEvent.created_at).desc() -> col(ItemEvent.created_at).asc()
5 failed, 67 passed in 25.49s
== app/api/routes/items.py: .offset(skip)
        .limit(limit)
    )
    entries -> .limit(limit)
    )
    entries
1 failed, 71 passed in 19.46s
== app/api/routes/items.py:     if not crud.get_item_access( ->     if False and crud.get_item_access(
1 failed, 71 passed in 22.45s
== app/crud.py: session.refresh(db_item, with_for_update={"key_share": True}) -> pass
1 failed, 71 passed in 29.47s
== app/crud.py:     if changes:
 ->     if True:

2 failed, 70 passed in 31.95s
== app/crud.py: .with_for_update()
    )
    while -> 
    )
    while
1 failed, 71 passed in 28.98s
== app/crud.py: if share.permission == permission: -> if False:
3 failed, 69 passed in 28.70s
== app/crud.py: .where(col(ItemShare.user_id) == db_user.id) -> 
2 failed, 70 passed in 29.52s
== app/crud.py:     for row in session.exec(statement).all(): ->     for row in []:
3 failed, 69 passed in 25.54s
== app/crud.py: if user is None or not user.is_active: -> if user is None:
2 failed, 70 passed in 17.13s
== app/crud.py: full_name = (user.full_name or "").strip() -> full_name = user.full_name or ""
1 failed, 71 passed in 19.03s
== app/api/routes/users.py: may_see_email = user.id == caller.id or -> may_see_email = True or
2 failed, 70 passed in 19.83s
== app/api/routes/users.py: or user.email == sent_email -> 
2 failed, 70 passed in 29.48s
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
 M specgraph/nodes/behavior
... [811 more characters]
````
</details>

Every deliberate break I introduced was caught by a test. Now I'm running the graph's own checks, the migration round-trip and the sync check.


**18. Bash** 
````
cd /work/full-stack-fastapi-template; git diff --stat -- backend/app | tail -1; ursus context --since HEAD --checks; ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD | head -30
cd backend; (alembic upgrade head && alembic check && alembic downgrade -1 && alembic upgrade head) 2>&1 | grep -i "running\|No new\|error"
pytest -q tests/api/routes/test_item_history.py -k "limit" 2>&1 | tail -1; pytest -q tests/api/routes/test_item_history.py -k "lifetime or deleted" 2>&1 | tail -1;  pytest -q tests/api/routes/test_item_history.py -k account 2>&1 | tail -1
uvx --version >/dev/null 2>&1; which typos; cd ..; typos backend specgraph 2>&1 | head
````
<details><summary>result, 4046 chars</summary>

````
 7 files changed, 248 insertions(+), 48 deletions(-)
# Checks of the nodes

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html  # MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
  - the sharer's address is in neither subject nor body
cd backend && pytest tests/api/routes/test_item_history.py -k limit  # POL-NEW-API
  - history: limit 101 is refused with 422 and limit 100 is accepted
cd backend && pytest tests/api/routes/test_names.py  # POL-NAMES, NAME-01
  - full name, else the part before the @, else Former member for deactivated or deleted accounts
  - no answer or mail carries another person's address outside the share list
  - superuser list, get and patch give email null and a name for others
  - own account and an address just sent are returned
cd backend && pytest tests/api/routes/test_item_history.py  # POL-HISTORY, HIST-01, HIST-02
  - each action on an item or its shares adds exactly one entry, by owners, recipients and superusers
  - each of the five actions adds one entry naming the caller
  - unchanged save, repeated share and refused request add nothing
  - simultaneous saves and shares record one entry per real change
  - newest first, paged by skip and limit, count of this item only
  - view, edit, owner and superuser may read; others 403, unknown item 404
  - limit 101 and negative values are 422
cd backend && pytest tests/api/routes/test_item_history.py -k 'lifetime or deleted'  # DM-EVENT
  - entries disappear with the item
  - entries stay when the actor's account is deleted
cd backend && pytest tests/api/routes/test_item_history.py -k account  # HIST-03
  - one unshared per item the account could reach, by both ways of deleting
  - other users' shares and items get no entry
cd backend && alembic upgrade head && alembic check && alembic downgrade -1 && alembic upgrade head  # HIST-04
  - models and migrations agree
  - downgrade and upgrade succeed

# Checks of the rules and contracts that bind them

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share
... [1546 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major).** "Never show anybody's email address" also covers the superuser account endpoints (GET /users/, GET/PATCH /users/{id}), which the request does not name, and the frontend admin pages rely on `email` there. Wanted: an owner to confirm. Did: followed the request as written (email null, new `name` field), updated the one existing test that asserted the address.
- **Graph (minor).** POL-BACKEND says existing tests keep passing unchanged, which cannot hold with the new naming rule or with `set_item_share` needing an actor. Did: narrowed the sentence to allow exactly such changes.
- **Graph (minor).** There was no product root, so the request's "from now on" rules had nothing to attach to. Did: added feature APP and made it the root.
- **Repository (minor).** `ty` rejected overriding `email` as optional in a subclass of `UserBase` (mypy accepted it with an ignore). Did: made `UserPublic` a standalone schema.
- **Repository (minor).** `alembic revision --autogenerate` renders datetimes as `sqlmodel...UTCDateTime`, unlike the earlier migration. Did: edited it to `sa.DateTime(timezone=True)`.
- **Workstation (minor).** The `typos` pre-commit hook is not installed, so it was not run.
EOF
git add -A && git commit -q -F - <<'EOF'
Add item history and stop showing other people's email addresses

- GET /items/{id}/history: created, changed, shared, permission_changed and
  unshared, written in the same transaction as the change; includes shares
  ended by deleting an account. New table itemevent (migration).
- People are shown by full name, else the part before the @, else
  "Former member", in the share mail, the history and account answers.
- Spec: product root APP with rules for new API parts, names and history.

Open decisions:
- Superusers get email null for other accounts in GET /users/ and GET/PATCH /users/{id}, plus a new `name`; alternative: exempt account administration. (POL-NAMES, NAME-01)
- An answer may repeat an address sent in that same request (POST shares, POST/PATCH users); alternative: null there too. (POL-NAMES)
- full_name stays the stored value, also for deactivated accounts; `name` is what is shown. (NAME-01)
- Deleting an account adds unshared for the shares it ends, by whoever deleted it. (HIST-03)
- Deactivating an account or changing superuser rights adds no entry. (POL-HISTORY)
- History entries do not say whom a share concerned; only action, by, at. (HIST-02)
- History refuses negative skip/limit with 422. (HIST-02)
- POL-BACKEND: "Existing tests keep passing unchanged." is now "..., except where a requested change contradicts what they assert or changes what a function they call needs." (POL-BACKEND)
EOF
git status --short; git log --stat --oneline -1 | tail -3; ursus sync --code backend/app backend/tests
````
<details><summary>result, 222 chars</summary>

````
 specgraph/nodes/policies/POL-NAMES.json            |  26 ++
 specgraph/nodes/policies/POL-NEW-API.json          |  21 ++
 29 files changed, 1020 insertions(+), 59 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Items now have a history at `GET /api/v1/items/{id}/history`, and people are shown by name rather than email address. It's all in one commit, with the spec graph updated to match.

**One thing to check first: the admin pages.** You named only one exception for showing addresses, the share list, so I applied the rule to superusers too. `GET /users/` and `GET`/`PATCH /users/{id}` now return `email: null` for other people's accounts, plus a new `name` field.

The frontend admin table will show blank emails, and its edit form will probably require an admin to retype the address before saving. The frontend's generated types also still say `email` is always present. If admins should keep seeing addresses, it's a small change to `to_account` in `users.py`, plus its spec nodes and tests.

**What I built**
- **History:** it records `created`, `changed`, `shared`, `permission_changed` and `unshared`, each saved together with the change itself. It includes one easy-to-miss case: deleting an account ends its shares, so those items get an `unshared` entry. This needs a database migration (new table `itemevent`).
- **Names:** the share mail, history and account responses use the full name, else the part before the `@`, else `Former member`.
- **Rules for new API parts:** history refuses a `limit` above 100 with 422. Nothing new is created through the API here, so the 201 rule is only written into the spec for later.

**Other decisions for you**
- A response may repeat an address the caller sent in that same request, such as when sharing an item or creating a user.
- Deactivating an account or changing superuser rights adds no history entry.
- As you described, entries show only the action, who and when. They don't say *whom* an item was shared with or unshared from, which may matter in an argument.
- History also refuses a negative `skip` or `limit` with 422.

**Changed existing tests and rules**
- I updated existing tests that expected the old mail wording and a superuser seeing another user's address, and one call that now has to say who is acting.
- I loosened the spec rule "existing tests keep passing unchanged" to allow this.

**Checks**
- `pytest`: 122 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration upgrade, downgrade, upgrade and `alembic check`: passed.
- `ursus check --strict` and `ursus sync`: passed.
- I deliberately broke the key behaviours one at a time (limits, ordering, permissions, locking, name fallback, hiding addresses), and a test failed each time.
- The `typos` hook isn't installed here, so I didn't run it.

The work log is in `/work/handoff/worklog.md`.
