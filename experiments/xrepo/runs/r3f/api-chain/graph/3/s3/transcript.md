# 3 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head; git status --short; ls -a . .claude/skills specgraph specgraph/* backend backend/app backend/app/* /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 19376 chars</summary>

````
67680c8 Let people archive items
5c0b676 Add item history, stop showing email addresses to others
afd9227 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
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
2.
... [16876 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cd backend; cat app/models.py app/crud.py app/api/main.py app/api/deps.py app/utils.py; ls app/api/routes app/alembic/versions tests tests/*/ tests/*/*/
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (32.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d6f6cca7-dbc1-46b9-8a5d-5c13fe55dada/tool-results/b7o70dqpz.txt

Preview (start and end):
# Nodes

APP [feature]: Item management application
  ARCH [feature]: Put items away
    ARCH-01 [behavior]: Owners archive and restore items
    ARCH-02 [behavior]: The archive is listed on request
    ARCH-03 [behavior]: Migration adds archived_at and is reversible
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item are recorded
[… 30.2KB omitted …]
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
app/alembic/versions:
172e09e2e4b2_add_archived_at_to_item.py
1a31ce608336_add_cascade_delete_relationships.py
9c0a54914c78_add_max_length_for_string_varchar_.py
aafea0927c06_add_itemevent_table.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

app/api/routes:
__init__.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py

tests:
__init__.py
api
conftest.py
crud
scripts
utils

tests/api/:
__init__.py
routes

tests/api/routes/:
__init__.py
test_archive.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_names.py
test_new_api_rules.py
test_private.py
test_users.py

tests/crud/:
__init__.py
test_user.py

tests/scripts/:
__init__.py

tests/utils/:
__init__.py
item.py
user.py
utils.py
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 9380 chars</summary>

````
# Nodes

APP [feature]: Item management application
  ARCH [feature]: Put items away
    ARCH-01 [behavior]: Owners archive and restore items
    ARCH-02 [behavior]: The archive is listed on request
    ARCH-03 [behavior]: Migration adds archived_at and is reversible
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item are recorded
    HIST-03 [behavior]: Sharing and unsharing are recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
  NAMES [feature]: How people are named to each other
    NAME-01 [behavior]: User answers hide other people's addresses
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

## POL-NAMES [policy, hard]: Nobody's email address is shown to somebody else

No email address is ever shown to somebody other than its holder, in the API and in mails, superusers as viewers included. The one exception is the list of an item's shares (GET /items/{id}/shares), where the owner typed
... [6880 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 15782 chars</summary>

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


FORMER_MEMBER = "Former member"


def display_name(user: User | None) -> str:
    """
    How a person is named to others. Never their email address.

    `None` stands for an account that no longer exists.
    """
    if user is None or not user.is_active:
        return FORMER_MEMBER
    if user.full_name and user.full_name.strip():
        return user.full_name.strip()
    return user.email.rsplit("@", 1)[0]


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def name(self) -> str:
        return display_name(self)


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    # None where showing it would give away somebody else's address
    email: EmailSt
... [13282 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/main.py app/api/deps.py app/utils.py app/api/routes/item_shares.py
````
<details><summary>result, 12400 chars</summary>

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
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(reusable_oauth2)]


def get_current_user(session: SessionDep, token: TokenDep) -> User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
    except InvalidTokenError, ValidationError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    user = session.get(User, token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_current_active_superuser(current_user: CurrentUser) -> User:
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    return current_user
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


... [9900 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/users.py app/api/routes/private.py; cat app/api/routes/login.py app/api/routes/utils.py
````
<details><summary>result, 20580 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    display_name,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


def require_not_archived(item: Item) -> None:
    """
    Every operation that changes an item or who can reach it must call this,
    after the permission check, on a locked item. Restoring and deleting are the
    exceptions.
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
    with you. `all`: own items and items shared with you. `archived`: the
    archived items of that selection instead of the others.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    archived_at = col(Item.archived_at)
    filters: list[ColumnElement[bool]] = [
        archived_at.is_not(None) if archived else archived_at.is_(None)
    ]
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

    accesses = crud.get_item_acces
... [18080 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MAIL-01 MAIL-02 DATA-01 DATA-02 HIST-01 HIST-02 HIST-04 ARCH-01 NAME-01 DM-SHARE ITEM-03
````
<details><summary>result, 16738 chars</summary>

````
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item): named without the address (the name of the caller as others see it).
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-02, POL-NAMES

# MAIL-02 [behavior]: A mail problem never fails sharing

When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-01

# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.

Rules: the shared ones, DOM-ACCESS
In: SHARE-DATA
Depends on: DM-SHARE

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items
... [14238 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/email-templates/item_shared.html app/email-templates/test_email.html app/alembic/versions/172e*.py; alembic heads; cat tests/conftest.py tests/utils/*.py tests/api/routes/test_archive.py; sed -n 1,80p tests/api/routes/test_item_history.py; grep -n "def test_.*mig\|alembic" -r tests | head; grep -rn "send_email\|emails_enabled" app tests | grep -v "^tests/api/routes/test_item_shares" | head -30; ls ../hooks ../scripts scripts; cat ../.pre-commit-config.yaml
````
<details><summary>result, 2248 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d6f6cca7-dbc1-46b9-8a5d-5c13fe55dada/tool-results/b1u4nspc8.txt

Preview (start and end):
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div s
[… 40.4KB omitted …]
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
        require_serial: true
        language: unsupported
        types: [python]

      - id: local-ruff-format
        name: ruff format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
        require_serial: true
        language: unsupported
        types_or: [python, markdown]

      - id: local-mypy
        name: mypy check
        entry: uv run mypy backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: local-ty
        name: ty check
        entry: uv run ty check backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: generate-frontend-sdk
        name: Generate Frontend SDK
        entry: bash ./scripts/generate-client.sh
        pass_filenames: false
        language: unsupported
        files: ^backend/app/.*\.py$|^backend/pyproject\.toml$|^uv\.lock$|^frontend/openapi-ts\.config\.ts$|^scripts/generate-client\.sh$

      - id: add-release-date
        language: unsupported
        name: add date to latest release header
        entry: uv run python scripts/add_latest_release_date.py
        files: ^release-notes\.md$
        pass_filenames: false

      - id: zizmor
        name: zizmor
        language: python
        entry: uv run zizmor .
        files: ^\.github\/workflows\/
        require_serial: true
        pass_filenames: false
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/versions/172e*.py; alembic heads; cat tests/conftest.py tests/utils/*.py; cat tests/api/routes/test_archive.py | head -90
````

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -rn "send_email\|emails_enabled\|alembic\|command\." app tests --include=*.py | grep -v "tests/api/routes/test_item_shares\|app/alembic"; ls ../packages/react-email ../packages/react-email/*; cat ../packages/react-email/emails/item_shared.tsx; ls ../node_modules 2>/dev/null | head -3; which bun; ursus context ARCH-03 --checks
````
<details><summary>result, 7647 chars</summary>

````
"""Add archived_at to item

Revision ID: 172e09e2e4b2
Revises: aafea0927c06
Create Date: 2026-12-25 02:40:56.447409

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '172e09e2e4b2'
down_revision = 'aafea0927c06'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=True)
    )


def downgrade():
    op.drop_column('item', 'archived_at')
172e09e2e4b2 (head)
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
from tests.utils.utils impor
... [5147 more characters]
````
</details>
<details><summary>result, 5302 chars</summary>

````
app/api/routes/login.py:16:    send_email,
app/api/routes/login.py:67:        send_email(
app/api/routes/users.py:27:from app.utils import generate_new_account_email, send_email
app/api/routes/users.py:82:    if settings.emails_enabled and user_in.email:
app/api/routes/users.py:86:        send_email(
app/api/routes/item_shares.py:22:from app.utils import generate_item_shared_email, send_email
app/api/routes/item_shares.py:54:        send_email(
app/api/routes/item_shares.py:105:    if is_new and settings.emails_enabled:
app/api/routes/utils.py:6:from app.utils import generate_test_email, send_email
app/api/routes/utils.py:21:    send_email(
app/utils.py:35:def send_email(
app/utils.py:41:    assert settings.emails_enabled, "no provided configuration for email variables"
app/core/config.py:61:    def emails_enabled(self) -> bool:
tests/api/routes/test_archive.py:514:    def alembic(*args: str) -> None:
tests/api/routes/test_archive.py:517:            [sys.executable, "-m", "alembic", *args], cwd=BACKEND, check=True
tests/api/routes/test_archive.py:524:        alembic("downgrade", "aafea0927c06")
tests/api/routes/test_archive.py:526:        alembic("upgrade", "head")
tests/api/routes/test_archive.py:527:        alembic("downgrade", "aafea0927c06")
tests/api/routes/test_archive.py:529:        alembic("upgrade", "head")
tests/api/routes/test_users.py:41:        patch("app.utils.send_email", return_value=None),
tests/api/routes/test_item_history.py:355:    def alembic(*args: str) -> None:
tests/api/routes/test_item_history.py:358:            [sys.executable, "-m", "alembic", *args], cwd=BACKEND, check=True
tests/api/routes/test_item_history.py:362:        alembic("downgrade", "c7da77eb8a43")
tests/api/routes/test_item_history.py:364:        alembic("upgrade", "head")
tests/api/routes/test_item_history.py:365:        alembic("downgrade", "c7da77eb8a43")
tests/api/routes/test_item_history.py:367:        alembic("upgrade", "head")
tests/api/routes/test_names.py:104:        patch("app.api.routes.item_shares.send_email") as send_email,
tests/api/routes/test_names.py:113:    kwargs = send_email.call_args.kwargs
../packages/react-email/biome.json
../packages/react-email/package.json
../packages/react-email/tsconfig.json

../packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

../packages/react-email/emails:
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

../packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link
... [2802 more characters]
````
</details>

I've read the rules and the sharing, history and archive code. Next are the tests that police product-wide rules and the email templates, then I'll write the spec.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_new_api_rules.py; sed -n 90,560p tests/api/routes/test_archive.py
````
<details><summary>result, 17322 chars</summary>

````
from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

# The operations the frontend depends on, which stay as they are
EXISTING = {
    ("get", "/items/"),
    ("post", "/items/"),
    ("get", "/items/{id}/shares"),
    ("post", "/items/{id}/shares"),
    ("get", "/users/"),
    ("post", "/users/"),
    ("post", "/users/signup"),
    ("post", "/login/access-token"),
    ("post", "/login/test-token"),
    ("post", "/password-recovery/{email}"),
    ("post", "/password-recovery-html-content/{email}"),
    ("post", "/reset-password/"),
    ("post", "/utils/test-email/"),
    ("post", "/private/users/"),
}


# POSTs that change something which exists, so there is no 201 to answer
CREATE_NOTHING = {"/items/{id}/archive", "/items/{id}/restore"}


def new_operations() -> list[tuple[str, str, dict]]:  # type: ignore[type-arg]
    return [
        (method, path, operation)
        for path, operations in app.openapi()["paths"].items()
        for method, operation in operations.items()
        if (method, path.removeprefix(API)) not in EXISTING
    ]


def test_new_lists_are_capped_at_100() -> None:
    lists = {}
    for method, path, operation in new_operations():
        limit = [p for p in operation.get("parameters", []) if p["name"] == "limit"]
        schema = operation["responses"].get("200", {}).get("content", {})
        ref = schema.get("application/json", {}).get("schema", {}).get("$ref", "")
        if method == "get" and (limit or ref.endswith("sPublic")):
            assert limit, f"{path} is a list without a limit"
            lists[path] = limit[0]["schema"].get("maximum")
    assert f"{API}/items/{{id}}/history" in lists
    assert set(lists.values()) == {100}


def test_new_creations_answer_201() -> None:
    for method, path, operation in new_operations():
        if method == "post" and path.removeprefix(API) not in CREATE_NOTHING:
            assert "201" in operation["responses"], path
        response = self.client.post(
            f"{self.url}/archive", headers=self.headers(self.owner)
        )
        assert response.status_code == 200

    def state(self) -> Any:
        self.db.expire_all()
        item = self.db.get(Item, self.item_id)
        shares = self.db.exec(
            select(ItemShare.user_id, ItemShare.permission)
            .where(ItemShare.item_id == self.item_id)
            .order_by(col(ItemShare.user_id))
        ).all()
        events = self.db.exec(
            select(ItemEvent.ac
... [14822 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/tests/api/routes/test_names.py; cat packages/react-email/ui/Layout.tsx packages/react-email/package.json; grep -o "You have been.\{0,100\}\|.\{600\}</body>" backend/app/email-templates/item_shared.html | head -5
````
<details><summary>result, 7944 chars</summary>

````
import uuid
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import Item, User, UserCreate, display_name
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR


def make_user(db: Session, **fields: Any) -> User:
    fields.setdefault("email", random_email())
    user_in = UserCreate(password=random_lower_string(), **fields)
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


@pytest.mark.parametrize(
    ("full_name", "is_active", "expected"),
    [
        ("Ada Lovelace", True, "Ada Lovelace"),
        (None, True, "ada.private"),
        ("", True, "ada.private"),
        ("  ", True, "ada.private"),
        ("Ada Lovelace", False, "Former member"),
    ],
)
def test_display_name(full_name: str | None, is_active: bool, expected: str) -> None:
    user = User(
        email="ada.private@example.com",
        full_name=full_name,
        is_active=is_active,
        hashed_password="x",
    )
    assert display_name(user) == expected
    assert display_name(None) == "Former member"


def test_superuser_does_not_see_addresses(client: TestClient, db: Session) -> None:
    admin = make_user(db, is_superuser=True)
    local = f"private.{random_lower_string()}"
    other = make_user(db, email=f"{local}@example.com")
    gone = make_user(db, full_name="Gone Away", is_active=False)
    other_id, gone_id, admin_email = other.id, gone.id, admin.email
    headers = headers_for(client, db, admin)

    response = client.get(f"{API}/users/?limit=10000", headers=headers)
    users = {uuid.UUID(u["id"]): u for u in response.json()["data"]}
    assert users[other_id]["email"] is None
    assert users[other_id]["name"] == local
    assert users[gone_id]["name"] == "Former member"
    assert [u["email"] for u in users.values() if u["email"]] == [admin_email]

    one = client.get(f"{API}/users/{other_id}", headers=headers).json()
    assert (one["email"], one["name"]) == (None, local)
    own = client.get(f"{API}/users/{admin.id}", headers=headers).json()
    assert own["email"] == admin_email
... [5444 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; T=backend/tests/api/routes
ursus new feature COMMENTS --parent APP --title "Talk about an item" --text "The people an item belongs to or is shared with discuss it at the item. Backend only (backend/); all paths are below /api/v1." >/dev/null
ursus new feature NOTIFY --parent APP --title "Which mails people get" --text "People can switch off the mails that are not about their account." >/dev/null

ursus new policy POL-COMMENT-PRIVACY --severity hard --title "Superusers learn nothing about other people's comments" --text "A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them: the privacy statement promises it. Being a superuser counts for nothing here, in every way of reaching an item, including ones added later: the comment operations answer 403, the item's history leaves out its comment entries and does not count them, no mail about a comment reaches them, and nothing else (a field, a number, a log, an export) tells it." --link constrains:APP \
 --verification "cd backend && pytest tests/api/routes/test_comments.py -k 'superuser or privacy'" --assert "403 on list, add and delete, with and without comments, existing or unknown comment id" --assert "history and its count show no comment entries to a superuser outside the item" --assert "no comment mail to a superuser outside the item" --assert "a superuser with a share or their own item is treated like anybody else"

ursus new policy POL-MAIL --severity hard --title "Mails can be switched off and are never about one's own doing" --text "Whoever has email_notifications off gets no mail from us, whatever the occasion, except about their account itself (new account, forgotten password); this binds every mail added later. Nobody gets a mail about something they did themselves. Every mail that can be switched off ends with the sentence 'You can switch these mails off in your settings.'" --link constrains:APP \
 --constraint "The test mail of POST /utils/test-email/ can be switched off too: to the address (in any letter case) of an account that has switched mails off nothing is sent, and the answer, still 201, says so. A superuser may send it to their own address: it is the thing asked for, not news about what they did." \
 --verification "cd backend && pytest tests/api/routes/test_mail_settings.py" --assert "no share, comment or test mail to who switched off" --assert "account mails still go to them" --assert "no share mail to a superuser sharing with themselves, no comment mail to the writer" --assert "every template except new_account and reset_password ends with the sentence"

ursus new behavior NOTIFY-01 --parent NOTIFY --title "People switch their mails on and off" --text "Users have the setting email_notifications, true for every new and every existing account. GET /users/me shows it and PATCH /users/me changes it." --constraint "null is refused with 422; a
... [7312 more characters]
````
<details><summary>result, 5377 chars</summary>

````
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/policies/POL-MAIL.json
created nodes/behaviors/NOTIFY-01.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/CMT-01.json
created nodes/behaviors/CMT-02.json
created nodes/behaviors/CMT-03.json
created nodes/behaviors/CMT-04.json
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
linked
linked
linked
linked
linked
linked
linked
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-01, POL-ARCHIVED-HIDDEN, POL-FROZEN, POL-OWNER, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, NOTIFY-01, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Owners archive and restore items	via DOM-ACCESS, DEC-ACCESS, DM-EVENT
ARCH-02	The archive is listed on request	via DOM-ACCESS, DEC-ACCESS, DM-EVENT
ARCH-03	Migration adds archived_at and is reversible	via DEC-ACCESS, DM-EVENT
HIST-02	Creating and changing an item are recorded	via DM-EVENT
HIST-03	Sharing and unsharing are recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
DEC-ACCESS	One function decides item access	binds 20 nodes
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	Everything done to an item or to who can reach it is in its history	binds 33 nodes
POL-ARCHIVED-HIDDEN	What is archived is out of the way	binds 33 nodes
POL-FROZEN	An archived item is frozen	binds 33 nodes
POL-OWNER	Only the content of an item is open to people with edit	binds 33 nodes
POL-COMMENT-PRIVACY	Superusers learn nothing about other people's comments	binds 33 nodes
POL-MAIL	Mails can be switched off and are never about one's own doing	binds 33 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains SHARE)
DEC-ACCESS [decision]: One function decides item access (constrains ARCH, constrains HIST-01, constrains SHARE-ITEMS, constrains SHARE-MANAGE)
DEC-MAIL [decision]: No
... [2877 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; ursus link POL-BACKEND constrains COMMENTS; ursus link POL-BACKEND constrains NOTIFY; ursus link DEC-ACCESS constrains COMMENTS
cat > /tmp/impl.py <<'EOF'
import re, pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

M = "backend/app/models.py"
sub(M, "from pydantic import EmailStr\n", "from pydantic import EmailStr, field_validator\n")
sub(M, "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n",
"from sqlalchemy import true\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(M, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        # Only runs for a value that was sent: leaving the field out is fine
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword""")
sub(M, """    hashed_password: str
    created_at""", """    hashed_password: str
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    created_at""")
sub(M, """    full_name: str | None = None
    name: str
""", """    full_name: str | None = None
    email_notifications: bool = True
    name: str
""")
sub(M, '''    restored = "restored"
''', '''    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# History entries that only those may see who may see the item's comments
COMMENT_ACTIONS = (ItemEventAction.commented, ItemEventAction.comment_deleted)
''')
sub(M, "# Generic message\n", '''# Database model, what people write to each other about an item
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the account of the author is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


# Properties to receive on commenting
class CommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def refuse_blank_and_nul(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("text cannot be only blanks")
        # PostgreSQL cannot store it
        if "\\x00" in value:
            raise ValueError("text 
... [16580 more characters]
````
<details><summary>result, 2154 chars</summary>

````
linked
linked
linked
ls: cannot access 'node_modules': No such file or directory
ls: cannot access 'packages/react-email/node_modules': No such file or directory
+ react@19.3.1
+ react-dom@19.3.1
+ react-email@6.11.16

437 packages installed [585.00ms]
✔ Copying static files
email-templates
├── item_commented.html
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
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
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-ARCHIVED-HIDDEN.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-FROZEN.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/3b8d1f6a2c90_add_email_notifications_to_user.py
?? backend/app/alembic/versions/8e4c27b5d913_add_itemcomment_table.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/NOTIFY-01.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/NOTIFY.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-MAIL.json
````
</details>

The templates exported cleanly. Now the migrations and the tests, including the updates the existing archive tests need for the new item operations.


**15. Bash** 
````
cd /work/full-stack-fastapi-template
cat > backend/tests/api/routes/test_comments.py <<'EOF'
import subprocess
import sys
import uuid
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from collections.abc import Generator
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemComment,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
BACKEND = Path(__file__).parents[3]
SEND = "app.api.routes.item_comments.send_email"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch(SEND) as send,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield send


def make_user(db: Session, **fields: Any) -> User:
    fields.setdefault("email", random_email())
    user_in = UserCreate(password=random_lower_string(), **fields)
    return crud.create_user(session=db, user_create=user_in)


class Talk:
    """An item with its owner, an edit and a view recipient and a stranger."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.owner = make_user(db, full_name="Olga Owner")
        self.editor = make_user(db, full_name="Ed Editor")
        self.viewer = make_user(db, full_name="Vera Viewer")
        self.stranger = make_user(db)
        item = Item(title="Ladder", owner_id=self.owner.id)
        db.add(item)
        db.commit()
        self.item_id = item.id
        self.share(self.editor, SharePermission.edit)
        self.share(self.viewer, SharePermission.view)
        self.url = f"{API}/items/{item.id}"
        self.comments = f"{self.url}/comments"

    def share(self, user: User, permission: SharePermission) -> None:
        self.db.add(
            ItemShare(item_id=self.item_id, user_id=user.id, permission=permission)
        )
        self.db.commit()

    def unshare(self, user: User) -> None:
        self.db.delete(self.db.get_one(ItemShare, (self.item_id, user.id)))
        self.db.commit()

    def headers(self, user: User) -> dict[str, str]:
        return authentication_token_from_email(
            client=self.client, email=user.email, db=self.db
        )

    def add(self, user: User, text: str = "hello") -> Any:
        response = self.client.post(
            self.comments, headers=self.headers(user), json={"text": text}
        )
        assert response.status_code == 201, response.text
        return response.json()

    d
... [23903 more characters]
````
<details><summary>result (error), 4156 chars</summary>

````
Exit code 1
INFO  [alembic.runtime.migration] Running upgrade 172e09e2e4b2 -> 3b8d1f6a2c90, Add email_notifications to user
INFO  [alembic.runtime.migration] Running upgrade 3b8d1f6a2c90 -> 8e4c27b5d913, Add itemcomment table
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
tests/api/routes/test_comments.py: 26 warnings
tests/api/routes/test_item_history.py: 7 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 6 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_archive.py: 98 warnings
tests/api/routes/test_comments.py: 26 warnings
tests/api/routes/test_item_history.py: 7 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_archive.py::test_only_content_for_editor_and_others[True-viewer-delete-/items/{id}/comments/{comment_id}]
FAILED tests/api/routes/test_item_history.py::test_writing_operations_are_known
2 failed, 254 passed, 420 warnings in 153.13s (0:02:33)
Success: no issues found in 21 source files
All checks passed!
  --> tests/api/routes/test_mail_settings.py:33:45
   |
31 |     modules = ["item_comments", "item_shares", "users", "
... [1656 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "WRITING\|KNOWN\|def test_writing_operations" -B3 -A30 tests/api/routes/test_item_history.py | head -90; grep -rn "history.*superuser\|def test_" tests/api/routes/test_item_history.py | head -30
````
<details><summary>result, 2070 chars</summary>

````
370-    assert entries(db, item_id) == []
371-
372-
373:def test_writing_operations_are_known() -> None:
374-    """
375-    Everything done to an item or to who can reach it is recorded. A new
376-    operation belongs here only once it records, or cannot touch either.
377-    """
378-    writing = {
379-        (method.upper(), path.removeprefix(API))
380-        for path, operations in app.openapi()["paths"].items()
381-        for method in operations
382-        if method != "get" and path.startswith((ITEMS, f"{API}/users"))
383-    }
384-    assert writing == {
385-        ("POST", "/items/"),  # created
386-        ("PUT", "/items/{id}"),  # changed
387-        ("POST", "/items/{id}/archive"),  # archived
388-        ("POST", "/items/{id}/restore"),  # restored
389-        ("DELETE", "/items/{id}"),  # the history goes with the item
390-        ("POST", "/items/{id}/shares"),  # shared, permission_changed
391-        ("DELETE", "/items/{id}/shares/{user_id}"),  # unshared
392-        ("DELETE", "/users/me"),  # unshared
393-        ("DELETE", "/users/{user_id}"),  # unshared
394-        ("POST", "/users/"),  # a new account reaches nothing
395-        ("POST", "/users/signup"),
396-        ("PATCH", "/users/me"),  # the account, not an item
397-        ("PATCH", "/users/me/password"),
398-        ("PATCH", "/users/{user_id}"),
399-    }
94:def test_create_and_change(client: TestClient, db: Session) -> None:
120:def test_share_events(client: TestClient, db: Session) -> None:
149:def test_concurrent_shares_and_removals_record_once(db: Session) -> None:
190:def test_account_deletion_by_holder(client: TestClient, db: Session) -> None:
218:def test_account_deletion_by_superuser(client: TestClient, db: Session) -> None:
239:def test_read_history(client: TestClient, db: Session) -> None:
300:def test_history_names_people(client: TestClient, db: Session) -> None:
336:def test_history_goes_with_item(client: TestClient, db: Session) -> None:
350:def test_migration(db: Session) -> None:
373:def test_writing_operations_are_known() -> None:
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
def sub(f,a,b):
    p=pathlib.Path(f); s=p.read_text(); assert a in s,(f,a); p.write_text(s.replace(a,b,1))
sub("tests/api/routes/test_item_history.py", '''        ("DELETE", "/items/{id}/shares/{user_id}"),  # unshared
''', '''        ("DELETE", "/items/{id}/shares/{user_id}"),  # unshared
        ("POST", "/items/{id}/comments"),  # commented
        ("DELETE", "/items/{id}/comments/{comment_id}"),  # comment_deleted
''')
sub("tests/api/routes/test_archive.py", '''    may_comment = (method, path) in COMMENTING and (
        who == "editor" or (who == "viewer" and method == "post")
    )
''', '''    may_comment = (method, path) in COMMENTING and (
        who == "editor" or (who == "viewer" and method == "post")
    )
    # On an archived item the 409 comes before whose comment it is
    if archived and who == "viewer" and (method, path) in COMMENTING:
        may_comment = True
''')
sub("tests/api/routes/test_mail_settings.py", "zip(modules, patches)}", "zip(modules, patches, strict=True)}")
EOF
ruff check app tests --fix; ruff format app tests; ruff check app tests; git diff --stat; pytest -q -p no:warnings 2>&1 | tail -5; mypy app; ty check app; ruff format app --check
cd ../packages/react-email && timeout 100 bunx biome check . 2>&1 | tail -15; cd ../..; git status --short
````
<details><summary>result, 4193 chars</summary>

````
Found 3 errors (3 fixed, 0 remaining).
1 file reformatted, 43 files left unchanged
All checks passed!
 backend/app/api/main.py                           | 11 ++-
 backend/app/api/routes/item_shares.py             |  3 +-
 backend/app/api/routes/items.py                   | 11 ++-
 backend/app/api/routes/utils.py                   |  7 +-
 backend/app/crud.py                               | 93 ++++++++++++++++++++++-
 backend/app/email-templates/item_shared.html      |  2 +-
 backend/app/email-templates/test_email.html       |  2 +-
 backend/app/models.py                             | 67 +++++++++++++++-
 backend/app/utils.py                              | 20 +++++
 backend/tests/api/routes/test_archive.py          | 61 +++++++++++----
 backend/tests/api/routes/test_item_history.py     |  2 +
 packages/react-email/emails/item_shared.tsx       |  1 +
 packages/react-email/emails/test_email.tsx        |  1 +
 packages/react-email/ui/Layout.tsx                |  8 ++
 specgraph/graph.json                              | 50 ++++++++++++
 specgraph/nodes/behaviors/HIST-01.json            |  2 +-
 specgraph/nodes/behaviors/MAIL-01.json            |  2 +-
 specgraph/nodes/data-models/DM-EVENT.json         |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json         |  5 +-
 specgraph/nodes/decisions/DEC-MAIL.json           |  7 +-
 specgraph/nodes/domain/DOM-ACCESS.json            |  2 +-
 specgraph/nodes/features/APP.json                 |  4 +-
 specgraph/nodes/policies/POL-ARCHIVED-HIDDEN.json |  2 +-
 specgraph/nodes/policies/POL-BACKEND.json         |  4 +-
 specgraph/nodes/policies/POL-FROZEN.json          |  2 +-
 specgraph/nodes/policies/POL-HISTORY.json         |  2 +-
 specgraph/nodes/policies/POL-OWNER.json           |  2 +-
 27 files changed, 334 insertions(+), 41 deletions(-)
........................................................................ [ 28%]
........................................................................ [ 56%]
........................................................................ [ 84%]
........................................                                 [100%]
256 passed in 117.71s (0:01:57)
Success: no issues found in 21 source files
All checks passed!
21 files already formatted
Checked 13 files in 6ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.ht
... [1693 more characters]
````
</details>

All 256 pass, and lint and type checks are clean. Next, as the implement skill requires, I'll break each stated property in the source and confirm a test notices.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
R="app/api/routes/"; C="app/crud.py"; IC=R+"item_comments.py"
T="tests/api/routes/test_comments.py"; MS="tests/api/routes/test_mail_settings.py"; A="tests/api/routes/test_archive.py"
muts=[
("superuser counts", C, "    return _membership(user, item, share.permission if share else None)", "    return _item_access(user, item, share.permission if share else None)", [T]),
("history unfiltered", R+"items.py", "filters.append(col(ItemEvent.action).not_in(COMMENT_ACTIONS))", "pass", [T]),
("history count unfiltered", R+"items.py", "select(ItemEvent).where(*filters)", "select(ItemEvent).where(ItemEvent.item_id == id)", [T]),
("list desc", IC, "order_by(col(ItemComment.created_at), ", "order_by(col(ItemComment.created_at).desc(), ", [T]),
("list all items", IC, "        .where(ItemComment.item_id == id)\n        .order_by", "        .order_by", [T]),
("count all items", IC, "select(ItemComment).where(ItemComment.item_id == id)", "select(ItemComment)", [T]),
("mine", IC, "mine=comment.author_id == viewer_id", "mine=True", [T]),
("limit cap", IC, "le=100)] = 100", "le=1000)] = 100", [T,"tests/api/routes/test_new_api_rules.py"]),
("limit default", IC, "le=100)] = 100", "le=100)] = 50", [T]),
("201", IC, ", status_code=201)", ")", [T]),
("2000", "app/models.py", "min_length=1, max_length=2000)", "min_length=1, max_length=2001)", [T]),
("blank", "app/models.py", "if not value.strip():", "if False:", [T]),
("nul", "app/models.py", 'if "\\x00" in value:', "if False:", [T]),
("frozen post", IC, "    require_not_archived(item)\n\n    # Read", "\n    # Read", [A]),
("frozen delete", IC, "    require_not_archived(item)\n    comment =", "    comment =", [A]),
("lock", IC, 'with_for_update={"key_share": True} if for_change else None', "with_for_update=None", [A]),
("other item's comment", IC, "not comment or comment.item_id != id", "not comment", [T]),
("delete others", IC, "membership != ItemAccess.owner and comment.author_id", "False and comment.author_id", [T]),
("owner cannot delete any", IC, "membership != ItemAccess.owner and comment.author_id", "comment.author_id", [T]),
("no commented event", C, "    session.add(comment)\n    record_item_event(\n        session=session,\n        item_id=item_id,\n        action=ItemEventAction.commented,\n        actor_id=author_id,\n    )", "    session.add(comment)", [T]),
("event separately", C, "    session.add(comment)\n    record_item_event(", "    session.add(comment)\n    session.commit()\n    record_item_event(", [T]),
("mail writer", C, "return user.is_active and user.email_notifications and user.id != actor_id", "return user.is_active and user.email_notifications", [T,MS]),
("mail ignores setting", C, "return user.is_active and user.email_notifications and user.id != actor_id", "return user.is_active and user.id != actor_id", [MS]),
("mail inactive", C, "return user.is_active and user.email_notifications and", "return u
... [2302 more characters]
````
<details><summary>result, 493 chars</summary>

````
caught  superuser counts FAILED tests/api/routes/test_comments.py::test_superuser_learns_nothing - Ass...
caught  history unfiltered FAILED tests/api/routes/test_comments.py::test_superuser_learns_nothing - Ass...
Traceback (most recent call last):
  File "/tmp/mut.py", line 45, in <module>
    p=pathlib.Path(f); s=p.read_text(); assert a in s,(name,a)
                                               ^^^^^^
AssertionError: ('history count unfiltered', 'select(ItemEvent).where(*filters)')
44
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
import re
s=open('/tmp/mut.py').read()
i=s.index('("history count unfiltered"'); j=s.index('\n',i)
s=s[:i]+'("history count unfiltered", R+"items.py", "count_statement = select(func.count()).select_from(ItemEvent).where(*filters)", "count_statement = select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)", [T]),'+s[j:]
s=s.replace('("superuser counts"','("superuser counts"',1)
# skip those already run
a=s.index('("superuser counts"'); b=s.index('("history count unfiltered"')
s=s[:a]+s[b:]
# check every pattern before running
s=s.replace("for name,f,a,b,tests in muts:","bad=[n for n,f,a,b,t in muts if a not in pathlib.Path(f).read_text()]\nassert not bad,bad\nfor name,f,a,b,tests in muts:")
open('/tmp/mut.py','w').write(s)
EOF
timeout 590 python /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 158 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/mut.py", line 43, in <module>
    assert not bad,bad
           ^^^^^^^
AssertionError: ['count all items']
44
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend
grep -n -B3 -A4 "select_from(ItemComment)" app/api/routes/item_comments.py
python - <<'EOF'
s=open('/tmp/mut.py').read()
i=s.index('("count all items"'); j=s.index('\n',i)
s=s[:i]+'("count all items", IC, ".where(ItemComment.item_id == id)\\n    )\\n    count", "\\n    )\\n    count", [T]),'+s[j:]
open('/tmp/mut.py','w').write(s)
EOF
timeout 595 python /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 4008 chars</summary>

````
90-    """
91-    get_item_and_membership(session, current_user, id)
92-    count_statement = (
93:        select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)
94-    )
95-    count = session.exec(count_statement).one()
96-    statement = (
97-        select(ItemComment, User)
caught  history count unfiltered FAILED tests/api/routes/test_comments.py::test_superuser_learns_nothing - Ass...
caught  list desc FAILED tests/api/routes/test_comments.py::test_list_oldest_first_with_mine - ...
caught  list all items FAILED tests/api/routes/test_comments.py::test_list_oldest_first_with_mine - ...
caught  count all items FAILED tests/api/routes/test_comments.py::test_list_oldest_first_with_mine - ...
caught  mine FAILED tests/api/routes/test_comments.py::test_list_oldest_first_with_mine - ...
caught  limit cap FAILED tests/api/routes/test_comments.py::test_list_is_capped_and_checked - a...
caught  limit default FAILED tests/api/routes/test_comments.py::test_list_is_capped_and_checked - a...
caught  201 FAILED tests/api/routes/test_comments.py::test_add_by_everyone_the_item_reaches
caught  2000 FAILED tests/api/routes/test_comments.py::test_add_text_limits[text4-422] - s...
caught  blank FAILED tests/api/routes/test_comments.py::test_add_text_limits[   \n\t -422]
caught  nul FAILED tests/api/routes/test_comments.py::test_add_text_limits[a\x00b-422] - ...
caught  frozen post FAILED tests/api/routes/test_archive.py::test_frozen_for_writing[post-/items/{id}/comments-False]
caught  frozen delete FAILED tests/api/routes/test_archive.py::test_frozen_for_writing[delete-/items/{id}/comments/{comment_id}-Fals
caught  lock FAILED tests/api/routes/test_archive.py::test_concurrent_with_archiving[delete-/items/{id}/comments/{comment_i
caught  other item's comment FAILED tests/api/routes/test_comments.py::test_remove_only_comments_of_this_item
caught  delete others FAILED tests/api/routes/test_comments.py::test_remove_own_but_not_others[editor]
caught  owner cannot delete any FAILED tests/api/routes/test_comments.py::test_remove_any_as_owner - Assertio...
caught  no commented event FAILED tests/api/routes/test_comments.py::test_add_by_everyone_the_item_reaches
caught  event separately FAILED tests/api/routes/test_comments.py::test_add_and_remove_need_their_history[add]
caught  mail writer FAILED tests/api/routes/test_comments.py::test_mail_goes_to_the_conversation
caught  mail ignores setting FAILED tests/api/routes/test_mail_settings.py::test_no_share_or
... [1508 more characters]
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat >> tests/api/routes/test_comments.py <<'EOF'


def test_mail_only_for_this_conversation(talk: Talk, send_email: MagicMock) -> None:
    other = Talk(talk.client, talk.db)
    other.share(talk.editor, SharePermission.view)
    other.add(talk.editor)
    send_email.reset_mock()

    talk.add(talk.viewer)

    assert recipients(send_email) == [talk.owner.email]
EOF
alembic downgrade 172e09e2e4b2 2>&1 | tail -1; alembic upgrade head 2>&1 | tail -1
sed -i 's/from concurrent.futures import ThreadPoolExecutor, TimeoutError\n//' tests/api/routes/test_comments.py; grep -n "ThreadPool\|TimeoutError" tests/api/routes/test_comments.py
python - <<'EOF'
import pathlib
p=pathlib.Path("app/crud.py"); s=p.read_text()
a="ItemEvent.item_id == item.id, ItemEvent.action"
p.write_text(s.replace(a,"ItemEvent.action"))
import subprocess
r=subprocess.run(["pytest","-q","-p","no:warnings","tests/api/routes/test_comments.py","-k","this_conversation"],capture_output=True,text=True)
print(r.returncode, r.stdout[-200:]); p.write_text(s)
EOF
cd ..
ursus edit MAIL-01 --verification "cd backend && pytest tests/api/routes/test_mail_settings.py -k 'share'" --assert "no mail to a recipient who switched mails off or to a superuser sharing with themselves" 2>&1 | tail -3
ursus edit HIST-01 --verification "cd backend && pytest tests/api/routes/test_comments.py -k superuser" --assert "comment entries are left out, and not counted, for a superuser outside the item" 2>&1 | tail -3
ursus show MAIL-01 --checks; ursus show HIST-01 --checks
ursus check --strict; ursus fmt --check; ursus affected --since HEAD; ursus context --since HEAD --checks
````
<details><summary>result, 8981 chars</summary>

````
INFO  [alembic.runtime.migration] Running downgrade 3b8d1f6a2c90 -> 172e09e2e4b2, Add email_notifications to user
INFO  [alembic.runtime.migration] Running upgrade 3b8d1f6a2c90 -> 8e4c27b5d913, Add itemcomment table
1 eated"
=========================== short test summary info ============================
FAILED tests/api/routes/test_comments.py::test_mail_only_for_this_conversation
1 failed, 27 deselected in 1.51s

edited
edited
# MAIL-01 [behavior]: First share emails the recipient

cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
cd backend && pytest tests/api/routes/test_mail_settings.py -k 'share'
  - no mail to a recipient who switched mails off or to a superuser sharing with themselves
# HIST-01 [behavior]: Read an item's history

cd backend && pytest tests/api/routes/test_item_history.py -k 'read or names_people'
  - owner, superuser, edit and view get it; a stranger 403; unknown item 404
  - newest first, skip and limit page it, count is the total of this item only
  - limit 101 and negative values are 422
  - by follows the naming rule
cd backend && pytest tests/api/routes/test_comments.py -k superuser
  - comment entries are left out, and not counted, for a superuser outside the item
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-01, POL-ARCHIVED-HIDDEN, POL-FROZEN, POL-OWNER, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, NOTIFY-01, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04
Changed, but not in what they say: POL-BACKEND, APP

Not edited, but built on a change. Read each one:
ARCH-01	Owners archive and restore items	via DOM-ACCESS, DEC-ACCESS, DM-EVENT
ARCH-02	The archive is listed on request	via DOM-ACCESS, DEC-ACCESS, DM-EVENT
ARCH-03	Migration adds archived_at and is reversible	via DEC-ACCESS, DM-EVENT
HIST-02	Creating and changing an item are recorded	via DM-EVENT
HIST-03	Sharing and unsharing are recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
DEC-ACC
... [6481 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor (graph): POL-BACKEND is titled "for the sharing work" and reaches new features only when linked by hand; same for DEC-ACCESS. `ursus context --since HEAD --titles` showed the gap; I linked both to COMMENTS (and POL-BACKEND to NOTIFY).
- minor (guess): the request's privacy rule ("unless ... shared with them") meets MANAGE-01, which lets a superuser share any item with themselves and so gain access to its comments. I followed the request's wording and left sharing as it is; it needs the owner's decision.
- minor (repository): a first mutation script of mine stopped twice on patterns that `ruff format` had re-wrapped; fixed the patterns.
- minor (repository): mutating a migration's server default and running its migration test left my database with the wrong default, because the test re-applies the mutated revision on the way out. Downgraded and upgraded again.
EOF
cd backend; ruff check app tests; ruff format app tests --check; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; alembic check 2>&1 | tail -1; cd ..; ursus check --strict; ursus fmt --check; ls .git/hooks | grep -v sample; git status --short | grep -v "^ M" 
````
<details><summary>result, 1186 chars</summary>

````
All checks passed!
44 files already formatted
........................................................................ [ 84%]
.........................................                                [100%]
257 passed in 152.89s (0:02:32)
Success: no issues found in 21 source files
All checks passed!
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
?? backend/app/alembic/versions/3b8d1f6a2c90_add_email_notifications_to_user.py
?? backend/app/alembic/versions/8e4c27b5d913_add_itemcomment_table.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? backend/tests/api/routes/test_comments.py
?? backend/tests/api/routes/test_mail_settings.py
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/NOTIFY-01.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/NOTIFY.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-MAIL.json
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template
git add -A && git commit -q -F - <<'EOF'
Add comments on items and a switch for notification mails

People the item belongs to or is shared with can list, add and remove
comments. Superusers from outside get 403 and see no trace of them.
New user setting email_notifications, honoured by every mail that is not
about the account.

Open decisions:
- Comments are recorded in the item history, hidden from superusers outside the item; alternative: not recorded (POL-HISTORY, POL-COMMENT-PRIVACY, HIST-01)
- POL-OWNER old: "The one exception: any user may remove their own share." New: also, everybody the item belongs to or is shared with may comment and remove their own comments (POL-OWNER)
- DOM-ACCESS old: view may only read, superusers are owner everywhere. New: comments are the exception to both (DOM-ACCESS)
- A superuser can still share an item with themselves and then read its comments; alternative: refuse self-shares (MANAGE-01, POL-COMMENT-PRIVACY)
- Archived items: comments can be read, not added or removed (409); alternative: stay open for talk (POL-FROZEN)
- Comments of deleted accounts stay as "Former member"; alternative: delete them (DM-COMMENT)
- Removing one's comment still counts as having commented for mails; alternative: only existing comments (CMT-04)
- Test mail is not sent to an opted-out address, but is sent to the superuser's own; alternative: no exception either way (POL-MAIL)
- Comment text is stored untrimmed, NUL is refused (CMT-02)
- email_notifications is part of every user answer and only its holder changes it; alternative: only in /users/me (NOTIFY-01)
EOF
ursus sync --code backend packages; git status --short; git log --oneline | head -2
````
<details><summary>result, 144 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
52bc0ef Add comments on items and a switch for notification mails
67680c8 Let people archive items
````
</details>

Comments and the mail setting are built and committed as one commit (`52bc0ef`), with code, tests and spec graph together.

**What you got**
- `GET`, `POST` and `DELETE` on `/items/{id}/comments`, as you described them.
- A mail to the owner and earlier commenters who still have access, naming the item and the writer, never the text.
- The `email_notifications` setting in `/users/me`, which the share, comment and test mails respect and which now end with your sentence.
- Two database migrations and a new comment mail template.

**One thing you should decide**

A superuser can still share any item with themselves and then read its comments. That fits your wording ("shared with them"), but it weakens the privacy promise. The share does show in the item's history. A superuser can also change a user's password or email through the existing account functions and sign in as them. If the privacy statement should hold against that, I'd start by refusing self-shares.

**Other decisions I made for you**
- **History:** adding and removing comments is recorded, because an existing rule requires it. Superusers outside the item don't see or count those entries.
- **Changed rules:** people with `view` or `edit` could previously only touch content (with `edit`) and remove their own share. They can now also comment and remove their own comments.
- **Archived items:** comments can be read but not added or removed (409).
- **Deleted accounts:** their comments stay, shown as "Former member".
- **Comment mails:** someone who later removed their comment still counts as having commented.
- **Share mail:** a superuser sharing an item with themselves used to get a mail about it; they no longer do.
- **Test mail:** it isn't sent to someone who switched mails off. A superuser testing with their own address still gets it unless they have switched mails off.
- **Visibility of the setting:** `email_notifications` appears in every user answer, but only the account holder can change it.

The commit message lists these under "Open decisions" with the alternatives.

**Checks**
- `pytest`: 257 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences between models and migrations.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I deliberately broke the new behaviour one piece at a time to see that a test fails. One case went unnoticed (mailing people who had commented on other items), so I added a test for it.
- I didn't also run the new tests against the old code, since most would fail only because the features didn't exist there.

I updated two existing guard tests (archive and history) to include the new comment operations. I didn't regenerate the frontend client, since the work is backend only. The work log is in `/work/handoff/worklog.md`.
