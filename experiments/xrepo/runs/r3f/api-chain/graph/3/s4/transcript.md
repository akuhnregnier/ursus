# 3 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16244 chars</summary>

````
52bc0ef Add comments on items and a switch for notification mails
67680c8 Let people archive items
5c0b676 Add item history, stop showing email addresses to others
afd9227 Initial commit
On branch main
nothing to commit, working tree clean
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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), 
... [13744 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat /opt/ursus/docs/cli.md | head -80; mkdir -p /work/handoff 2>&1; ls /work/handoff
````
<details><summary>result, 15759 chars</summary>

````
# Nodes

APP [feature]: Item management application
  ARCH [feature]: Put items away
    ARCH-01 [behavior]: Owners archive and restore items
    ARCH-02 [behavior]: The archive is listed on request
    ARCH-03 [behavior]: Migration adds archived_at and is reversible
  COMMENTS [feature]: Talk about an item
    CMT-01 [behavior]: Read an item's comments
    CMT-02 [behavior]: Add a comment
    CMT-03 [behavior]: Remove a comment
    CMT-04 [behavior]: A comment mails the people in the conversation
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item are recorded
    HIST-03 [behavior]: Sharing and unsharing are recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
  NAMES [feature]: How people are named to each other
    NAME-01 [behavior]: User answers hide other people's addresses
  NOTIFY [feature]: Which mails people get
    NOTIFY-01 [behavior]: People switch their mails on and off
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
      MANAGE-06 [behavior]: Recipients can remove the
... [13259 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls . app app/* app/alembic/versions tests tests/*/ scripts; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/users.py app/api/deps.py
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (37.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5f3187bb-ce11-47c7-a2b1-ee72c90628f5/tool-results/b3j2t90km.txt

Preview (start and end):
app/__init__.py
app/crud.py
app/initial_data.py
app/main.py
app/models.py
app/utils.py

.:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

app:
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

app/alembic:
README
env.py
script.py.mako
versions

app/alembic/versions:
172e09e2e4b2_add_archived_at_to_item.py
1a31ce608336_add_cascade_delete_relationships.py
3b8d1f6a2c90_add_email_notifications_to_user.py
[… 36KB omitted …]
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
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py; cat app/crud.py
````
<details><summary>result, 20678 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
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
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        # Only runs for a value that was sent: leaving the field out is fine
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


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
    # 
... [18178 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/users.py app/api/routes/item_shares.py
````
<details><summary>result, 20776 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    COMMENT_ACTIONS,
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

    accesses 
... [18276 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/private.py app/api/main.py app/utils.py app/api/routes/item_comments.py; ls app/email-templates/* app/alembic/versions tests tests/*/ scripts; cat pyproject.toml ../.pre-commit-config.yaml 2>/dev/null | head -150
````
<details><summary>result, 17132 chars</summary>

````
from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from app.api.deps import SessionDep
from app.core.security import get_password_hash
from app.models import (
    User,
    UserPublic,
)

router = APIRouter(tags=["private"], prefix="/private")


class PrivateUserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    is_verified: bool = False


@router.post("/users/", response_model=UserPublic)
def create_user(user_in: PrivateUserCreate, session: SessionDep) -> Any:
    """
    Create a new user.
    """

    user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=get_password_hash(user_in.password),
    )

    session.add(user)
    session.commit()

    return user
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_shares,
    items,
    login,
    private,
    users,
    utils,
)
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_router.include_router(item_shares.router)
api_router.include_router(item_comments.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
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
        mail_from=(settings.EMAILS_FROM_NAME, set
... [14632 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-02 ITEM-04 MANAGE-02 MANAGE-05 MANAGE-06 DATA-02 HIST-02 HIST-04 NOTIFY-01 ARCH-03
````
<details><summary>result, 17272 chars</summary>

````
# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
- Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-06 [behavior]: Recipients can remove themselves

When a user with a view or edit share calls DELETE /items/{id}/shares/{their own user_id}, their share is removed with 200; other shares stay.
- Response as for the owner removing a share: Message `Share removed successfully`.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-05

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's a
... [14772 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls tests/api/routes; cat Dockerfile; grep -n 'tzdata' -B3 ../uv.lock | head -20; pip list 2>/dev/null | grep -i tzdata; python -c "
import zoneinfo,sys; a=zoneinfo.available_timezones(); print(len(a), zoneinfo.TZPATH, [x for x in ['localtime','Factory','posixrules','UTC'] if x in a])"; ursus show ARCH-03 --checks; ursus new --help; grep -rn "alembic" tests | head; cat app/email-templates/item_commented.html | head -30; cat tests/utils/*.py; grep -n "def \|@" tests/api/routes/test_item_comments.py | head -40
````
<details><summary>result, 15201 chars</summary>

````
__init__.py
test_archive.py
test_comments.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_mail_settings.py
test_names.py
test_new_api_rules.py
test_private.py
test_users.py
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
1220-version = "3.3.9"
1221-source = { registry = "https://pypi.org/simple" }
1222-dependencies = [
1223:    { name = "tzdata", marker = "sys_platform == 'win32'" },
--
1772-]
1773-
1774-[[package]]
1775:name = "tzdata"
1776-version = "2026.2"
1777-source = { registry = "https://pypi.org/simple" }
1778:sdist = { url = "https://files.pythonhosted.org/packages/ba/19/1b9b0e29f30c6d35cb345486df41110984ea67ae69dddbc0e8a100999493/tzdata-2026.2.tar.gz", hash = "sha256:9173fde7d80d9018e02a662e168e5a2d04f87c4
... [12701 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_new_api_rules.py | head -80; sed -n 1,60p tests/api/routes/test_mail_settings.py; sed -n 180,230p tests/api/routes/test_mail_settings.py; sed -n 540,600p tests/api/routes/test_archive.py; cat tests/conftest.py; grep -rn "openapi\|for route in\|app.routes" tests | head; cat app/alembic/versions/3b8d*.py; pytest -q 2>&1 | tail -5
````
<details><summary>result, 2767 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/5f3187bb-ce11-47c7-a2b1-ee72c90628f5/tasks/b4wlor44h.output]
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
tests/api/routes/test_archive.py:341:        for path, operations in app.openapi()["paths"].items()
tests/api/routes/test_item_history.py:380:        for path, operations in app.openapi()["paths"].items()
tests/api/routes/test_new_api_rules.py:32:        for path, operations in app.openapi()["paths"].items()
"""Add email_notifications to user

Revision ID: 3b8d1f6a2c90
Revises: 172e09e2e4b2
Create Date: 2026-12-25 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '3b8d1f6a2c90'
down_revision = '172e09e2e4b2'
branch_labels = None
depends_on = None


def upgrade():
    # The server default switches mails on for the accounts that exist
    op.add_column(
        'user',
        sa.Column(
            'email_notifications', sa.Boolean(), server_default=sa.true(), nullable=False
        ),
    )


def downgrade():
    op.drop_column('user', 'email_notifications')
Command did not complete within its 120s timeout and was moved to the background (ID: b4wlor44h). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/5f3187bb-ce11-47c7-a2b1-ee72c90628f5/tasks/b4wlor44h.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notifie
... [267 more characters]
````
</details>

I've read the graph rules and the existing item, share and account code. I'm checking the existing tests and the baseline run before writing the new spec nodes.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,80p tests/api/routes/test_new_api_rules.py; sed -n 325,420p tests/api/routes/test_archive.py; sed -n 370,420p tests/api/routes/test_item_history.py; sed -n 1,60p tests/api/routes/test_mail_settings.py; sed -n 180,230p tests/api/routes/test_mail_settings.py; sed -n 540,600p tests/api/routes/test_archive.py
````
<details><summary>result, 11557 chars</summary>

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
        comments = world.client.get(f"{world.url}/comments", headers=headers)
        assert comments.status_code == (403 if user.is_superuser else 200)
        assert [entry["action"] for entry in history.json()["data"]] == ["archived"]
    shares = world.client.get(f"{world.url}/shares", headers=world.headers(world.owner))
    assert shares.json()["count"] == 2
    response = world.client.get(world.url, headers=world.headers(world.stranger))
    assert response.status_code == 403


def test_writing_operations_are_all_covered
... [9057 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ls packages packages/*/ packages/*/*/ | head -30; ursus show POL-OWNER DEC-MAIL DEC-ACCESS HIST-04 SHARE-MAIL --checks; ursus show POL-OWNER POL-MAIL; ursus context CMT-04 MAIL-01 --rule-titles | head -40
````
<details><summary>result, 6213 chars</summary>

````
packages:
react-email

packages/react-email/:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails/:
item_commented.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

packages/react-email/ui/:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
# POL-OWNER [policy]: Only the content of an item is open to people with edit

cd backend && pytest tests/api/routes/test_archive.py -k 'only_content or editor'
  - PUT alters nothing but title and description
  - every other writing operation on an item answers 403 to people with edit or view, except removing their own share

# DEC-MAIL [decision]: Notification emails are sent in the background and may fail silently

(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)

# DEC-ACCESS [decision]: One function decides item access

{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}

# HIST-04 [behavior]: Deleting an account records the shares it ends

cd backend && pytest tests/api/routes/test_item_history.py -k account_deletion
  - DELETE /users/me and DELETE /users/{user_id} record unshared on each shared item
  - other items get nothing

# SHARE-MAIL [feature]: Share notification email

none
# POL-OWNER [policy, hard]: Only the content of an item is open to people with edit

People with `edit` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, and stays that way whatever is added to items.
- The exceptions: any user may remove their own share, and everybody the item belongs to or is shared with may comment on it and remove their own comments. Who may comment is not widened by being a superuser.
--- links out:
constrains	APP	Item management application
--- linked from:

# POL-MAIL [policy, hard]: Mails can be switched off and are never about one's own doing

Whoever has email_notifications off gets no mail from us, whatever the occasion, except about their account itself (new account, forgotten password); this binds every mail added later. Nobody gets a mail about something they did themselves. Every mail that can be switched off ends with the sentence 'You can switch these mails off in your settings.'
- The test mail of POST /ut
... [3713 more characters]
````
</details>

**12. MarkChapter** 
````
{
 "title": "Spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template
T="cd backend && pytest tests/api/routes/test_tasks.py"
ursus new feature TASKS --parent APP --title "Who does what by when" --text "Items can be given to somebody to do, by a day. Backend only (backend/); all paths are below /api/v1." &&
ursus new policy POL-DAYS --severity hard --title "A day is the day of the person who sees it" \
 --text "Wherever the product speaks of a day (today, overdue, and whatever is added), it means the day where the person is who gets to see it, in their time_zone: not the server's day, not UTC's, and not that of whoever set a date. A stored date such as due_on is a calendar day and is shown as it is, never shifted." \
 --link constrains:APP --verification "$T -k overdue" --assert "people in different zones get different answers at the same instant" &&
ursus new behavior TASK-01 --parent TASKS --title "Items carry an assignee and a due day" \
 --text "Items have assignee_id and due_on (a date), both null until set. POST /items/ and PUT /items/{id} set them like the title; null clears them. Every returned item has both and assignee_name, which is null when nobody is assigned." \
 --constraint "A PUT that leaves a field out leaves it. Setting or clearing either is a change to the item." \
 --constraint "On PUT, somebody with edit who sends another assignee_id or due_on than the stored one gets 403 and nothing changes; sending the stored values is allowed." \
 --verification "$T -k fields" --assert "set and cleared by POST and PUT, left alone when omitted" --assert "assignee_name in every answer, null without assignee" --assert "a change is recorded in the history" --assert "people with edit cannot change them and may resend them" &&
ursus new behavior TASK-02 --parent TASKS --title "Only the owner or people with edit can be assigned" \
 --text "An item can be assigned to its owner or to somebody who has it shared with edit. Assigning anybody else is refused with 400 'Item cannot be assigned to this user' and nothing changes; on POST no item is created." \
 --constraint "Refused too: a view share, an unknown id, a deactivated account, and a superuser without an edit share of an item they do not own. On creation only the creator qualifies." \
 --constraint "Only a new assignee is checked: a request that keeps the stored one is not refused." \
 --link depends_on:TASK-01 --verification "$T -k assignable" --assert "owner and edit share accepted" --assert "view, stranger, superuser, unknown and deactivated refused with 400 and nothing changes" --assert "keeping a deactivated assignee is allowed" &&
ursus new behavior TASK-03 --parent TASKS --title "Losing access or the account unassigns" \
 --text "When the assignee's share is removed (by the owner, a superuser or themselves) or turned into view, or their account is deleted, the item is assigned to nobody; due_on stays. The item's history gets 'changed' beside the entry for what caused it, by whoever did that." \
 --constraint "This inclu
... [4943 more characters]
````
<details><summary>result, 4643 chars</summary>

````
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
created nodes/behaviors/TASK-05.json
created nodes/behaviors/TASK-06.json
note: TASK-06 depends_on TASK-07: there is no node TASK-07 yet. Create it, or `ursus unlink TASK-06 depends_on TASK-07`; until then `ursus check` fails
created nodes/behaviors/TASK-07.json
created nodes/behaviors/TASK-08.json
linked
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
# Nodes

DEC-ACCESS [decision]: One function decides item access (constrains ARCH, constrains COMMENTS, constrains HIST-01, constrains SHARE-ITEMS, constrains SHARE-MANAGE)
DEC-MAIL [decision]: Notification emails are sent in the background and may fail silently (constrains CMT-04, constrains SHARE-MAIL, constrains TASK-04)
HIST-04 [behavior]: Deleting an account records the shares it ends (in HISTORY, depends_on DATA-02, depends_on DM-EVENT, depends_on TASK-03)
TASKS [feature]: Who does what by when (in APP)
POL-DAYS [policy]: A day is the day of the person who sees it (constrains APP)
TASK-01 [behavior]: Items carry an assignee and a due day (in TASKS)
TASK-02 [behavior]: Only the owner or people with edit can be assigned (in TASKS, depends_on TASK-01)
TASK-03 [behavior]: Losing access or the account unassigns (in TASKS, depends_on TASK-02)
TASK-04 [behavior]: A new assignee is mailed (in TASKS, depends_on TASK-02)
TASK-05 [behavior]: GET /tasks/ lists what is assigned to me (in TASKS, depends_on TASK-02)
TASK-06 [behavior]: A task is overdue after its due day (in TASKS, depends_on TASK-05, depends_on TASK-07)
TASK-07 [behavior]: People set their time zone (in TASKS)
TASK-08 [behavior]: Migration adds assignment, due day and time zone (in TASKS, depends_on TASK-01, depends_on TASK-07)

# Rules that bind them (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions for the sharing work (binds only HIST-04)
- POL-NAMES [policy]: Nobody's email address is shown to somebody else (binds all of them)
- POL-NEW-API [policy]: New parts of the API cap lists at 100 and answer 201 on creation (binds all of them)
- POL-HISTORY [policy]: Everything done to an item or to who can reach it is in its history (binds all of them)
- POL-ARCHIVED-HIDDEN [policy]: What is archived is out of the way (binds all of them)
- POL-FROZEN [policy]: An archived item is frozen (binds all of them
... [2143 more characters]
````
</details>

**14. Bash** 
````
tail -8 /tmp/claude-0/-work-full-stack-fastapi-template/5f3187bb-ce11-47c7-a2b1-ee72c90628f5/tasks/b4wlor44h.output; cd /work/full-stack-fastapi-template; cat packages/react-email/emails/item_commented.tsx packages/react-email/package.json; cat package.json; git status --short
````
<details><summary>result, 3775 chars</summary>

````
    op.drop_column('user', 'email_notifications')
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
257 passed, 422 warnings in 136.55s (0:02:16)

[exited with code 0]
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemCommentedProps = {
  project_name: string
  item_title: string
  commented_by: string
  link: string
}

export default function ItemCommented({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  commented_by = "{{ commented_by }}",
  link = "{{ link }}",
}: ItemCommentedProps) {
  return (
    <Layout
      title={`${project_name} - New comment`}
      preview={`There is a new comment on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Heading>There is a new comment</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Somebody commented on an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Comment by" value={commented_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to read it:</Text>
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
    "r
... [1275 more characters]
````
</details>

Baseline is green (257 tests). Now the implementation.


**15. Bash** 
````
cd /work/full-stack-fastapi-template
ursus link POL-BACKEND constrains TASKS; ursus link TASK-01 implements DOM-ACCESS; ursus link TASK-02 implements DOM-ACCESS; ursus check --strict
cat > /tmp/impl.py <<'EOF'
import re
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

m = "backend/app/models.py"
sub(m, "import uuid\nfrom datetime import UTC, datetime\nfrom enum import StrEnum\n", "import uuid\nfrom datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom zoneinfo import ZoneInfo, available_timezones\n")
sub(m, """def get_datetime_utc() -> datetime:
    return datetime.now(UTC)
""", """def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# `localtime` and `Factory` stand for whatever the server is set to, not a place
TIME_ZONES = frozenset(available_timezones()) - {"localtime", "Factory"}


def today_in(time_zone: str) -> date:
    \"\"\"
    The current day where somebody with this time zone is.

    Whenever we speak of a day, it is the viewer's: use their `time_zone`.
    \"\"\"
    return get_datetime_utc().astimezone(ZoneInfo(time_zone)).date()
""")
sub(m, """    email_notifications: bool | None = None

    @field_validator("email_notifications")""", """    email_notifications: bool | None = None
    time_zone: str | None = Field(default=None, max_length=64)

    @field_validator("time_zone")
    @classmethod
    def refuse_unknown_zone(cls, value: str | None) -> str:
        # Only runs for a value that was sent: leaving the field out is fine
        if value not in TIME_ZONES:
            raise ValueError("Unknown time zone")
        return value

    @field_validator("email_notifications")""")
sub(m, """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
""", """    # IANA name. Says which day it is for this person
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
""")
sub(m, """    email_notifications: bool = True
    name: str
""", """    email_notifications: bool = True
    time_zone: str = "UTC"
    name: str
""")
sub(m, """class ItemCreate(ItemBase):
    pass
""", """class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
""")
sub(m, """    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(""", """    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database 
... [14903 more characters]
````
<details><summary>result, 1932 chars</summary>

````
linked
linked
linked
ok: 0 error(s), 0 warning(s)
11:  due_on: string
18:  due_on = "{{ due_on }}",
35:        <Detail label="Due on" value={due_on} />
emails export: Preparing files...
emails export: ✔ Preparing files...
emails export: rendering item_assigned.cjs
emails export: rendering item_commented.cjs
emails export: rendering item_shared.cjs
emails export: rendering new_account.cjs
emails export: rendering reset_password.cjs
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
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
 M specgraph/nodes/behaviors/HIST-04.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/5a7e9c2d4b16_add_assignee_due_day_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/behaviors/TASK-06.json
?? specgraph/nodes/behaviors/TASK-07.json
?? specgraph/nodes/behaviors/TASK-08.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template
python - <<'EOF'
from pathlib import Path
p=Path("backend/app/api/routes/items.py"); s=p.read_text()
old=s[s.index("    if item_in.assignee_id:\n        # A new item"):s.index("    item = crud.create_item(")]
s=s.replace(old,'''    # A new item has no shares, so only its creator qualifies: nobody to mail
    if item_in.assignee_id not in (None, current_user.id):
        raise HTTPException(
            status_code=400, detail="Item cannot be assigned to this user"
        )
''')
s=s.replace('''def require_assignable(session: SessionDep, user_id: uuid.UUID, item: Item) -> None:
    if not crud.can_be_assigned(session=session, user_id=user_id, item=item):
        raise HTTPException(
            status_code=400, detail="Item cannot be assigned to this user"
        )


''','')
s=s.replace('''def to_public(item: Item''','''def cannot_be_assigned() -> HTTPException:
    return HTTPException(status_code=400, detail="Item cannot be assigned to this user")


def to_public(item: Item''')
s=s.replace('''        raise HTTPException(
            status_code=400, detail="Item cannot be assigned to this user"
        )
    item = crud.create_item(''','''        raise cannot_be_assigned()
    item = crud.create_item(''')
s=s.replace('''    if new_assignee_id and is_new_assignee:
        require_assignable(session, new_assignee_id, item)
''','''    if (
        new_assignee_id
        and is_new_assignee
        and not crud.can_be_assigned(session=session, user_id=new_assignee_id, item=item)
    ):
        raise cannot_be_assigned()
''')
p.write_text(s)
EOF
cat > backend/tests/api/routes/test_tasks.py <<'EOF'
import subprocess
import sys
import threading
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlalchemy import inspect, text
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, ItemEventAction, SharePermission, User
from tests.api.routes.test_comments import make_user
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers, random_lower_string

API = settings.API_V1_STR
BACKEND = Path(__file__).parents[3]
REFUSED = {"detail": "Item cannot be assigned to this user"}


@pytest.fixture(autouse=True)
def mail() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.items.send_email") as send,
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield send


class Team:
    def __init__(self, client: TestClient, db: Session) -> None:
        self.cli
... [18992 more characters]
````
<details><summary>result, 3722 chars</summary>

````
44:def make_user(db: Session, **fields: Any) -> User:
45-    fields.setdefault("email", random_email())
46-    user_in = UserCreate(password=random_lower_string(), **fields)
47-    return crud.create_user(session=db, user_create=user_in)
48-
49-
50-class Talk:
51-    """An item with its owner, an edit and a view recipient and a stranger."""
52-
E           psycopg.errors.UndefinedColumn: column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           [SQL: SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".email_notifications, "user".time_zone, "user".created_at 
E           FROM "user" 
E           WHERE "user".email = %(email_1)s::VARCHAR]
E           [parameters: {'email_1': 'admin@example.com'}]
E           (Background on this error at: https://sqlalche.me/e/20/f405)
../.venv/lib/python3.14/site-packages/psycopg/cursor.py:117: ProgrammingError
E           psycopg.errors.UndefinedColumn: column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           [SQL: SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".email_notifications, "user".time_zone, "user".created_at 
E           FROM "user" 
E           WHERE "user".email = %(email_1)s::VARCHAR]
E           [parameters: {'email_1': 'admin@example.com'}]
E           (Background on this error at: https://sqlalche.me/e/20/f405)
../.venv/lib/python3.14/site-packages/psycopg/cursor.py:117: ProgrammingError
E           psycopg.errors.UndefinedColumn: column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_no
... [1222 more characters]
````
</details>

**17. Bash** 
````
alembic upgrade head 2>&1 | tail -3; alembic check 2>&1 | tail -5; pytest -q tests/api/routes/test_tasks.py 2>&1 | grep -v Warning | grep -E "passed|failed|^E |^FAILED" | head -40
````
<details><summary>result, 4240 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
ERROR [alembic.util.messaging] Multiple head revisions are present for given argument 'head'; please specify a specific target revision, '<branchname>@head' to narrow to a specific head, or 'heads' for all heads
FAILED: Multiple head revisions are present for given argument 'head'; please specify a specific target revision, '<branchname>@head' to narrow to a specific head, or 'heads' for all heads
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
ERROR [alembic.util.messaging] Target database is not up to date.
FAILED: Target database is not up to date.
E           psycopg.errors.UndefinedColumn: column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           [SQL: SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".email_notifications, "user".time_zone, "user".created_at 
E           FROM "user" 
E           WHERE "user".email = %(email_1)s::VARCHAR]
E           [parameters: {'email_1': 'admin@example.com'}]
E           (Background on this error at: https://sqlalche.me/e/20/f405)
E           psycopg.errors.UndefinedColumn: column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column user.time_zone does not exist
E           LINE 1: ...ser".hashed_password, "user".email_notifications, "user".tim...
E                                                                        ^
E           [SQL: SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".email_notifications, "user".time_zone, "user".created_at 
E           FROM "user" 
E           WHERE "user".email = %(email_1)s::VARCHAR]
E           [parameters: {'email_1
... [1740 more characters]
````
</details>

**18. Bash** 
````
alembic heads; alembic history | head
````
<details><summary>result, 728 chars</summary>

````
5a7e9c2d4b16 (head)
8e4c27b5d913 (head)
3b8d1f6a2c90 -> 5a7e9c2d4b16 (head), Add assignee and due day to item, time zone to user
3b8d1f6a2c90 -> 8e4c27b5d913 (head), Add itemcomment table
172e09e2e4b2 -> 3b8d1f6a2c90 (branchpoint), Add email_notifications to user
aafea0927c06 -> 172e09e2e4b2, Add archived_at to item
c7da77eb8a43 -> aafea0927c06, Add itemevent table
fe56fa70289e -> c7da77eb8a43, Add itemshare table
1a31ce608336 -> fe56fa70289e, Add created_at to User and Item
d98dd8ec85a3 -> 1a31ce608336, Add cascade delete relationships
9c0a54914c78 -> d98dd8ec85a3, Edit replace id integers in all models to use UUID instead
e2412789c190 -> 9c0a54914c78, Add max length for string(varchar) fields in User and Items models
````
</details>

**19. Bash** 
````
f=app/alembic/versions/5a7e9c2d4b16_add_assignee_due_day_and_time_zone.py
sed -i 's/3b8d1f6a2c90/8e4c27b5d913/g' $f tests/api/routes/test_tasks.py
ursus edit TASK-08 --replace 3b8d1f6a2c90 8e4c27b5d913
alembic heads; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1; pytest -q tests/api/routes/test_tasks.py 2>&1 | grep -v Warning | grep -E "passed|failed|^E |^FAILED|test_tasks.py:" | head -40
````
<details><summary>result, 2284 chars</summary>

````
edited
5a7e9c2d4b16 (head)
INFO  [alembic.runtime.migration] Running upgrade 8e4c27b5d913 -> 5a7e9c2d4b16, Add assignee and due day to item, time zone to user
No new upgrade operations detected.
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119: 
E       TypeError: make_user() takes 1 positional argument but 2 were given
tests/api/routes/test_tasks.py:46: TypeError
tests/api/routes/test_tasks.py:119:
````
</details>

**20. Bash** 
````
sed -i 's/make_user(db, "\([^"]*\)")/make_user(db, full_name="\1")/' tests/api/routes/test_tasks.py
pytest -q tests/api/routes/test_tasks.py 2>&1 | grep -v Warning | grep -E "passed|failed|^E |^FAILED|test_tasks.py:" | head -40
````
<details><summary>result, 368 chars</summary>

````
E       IndexError: list index out of range
tests/api/routes/test_tasks.py:334: IndexError
tests/api/routes/test_tasks.py: 38 warnings
tests/api/routes/test_tasks.py: 46 warnings
tests/api/routes/test_tasks.py::test_loses_race_with_account_deletion
FAILED tests/api/routes/test_tasks.py::test_loses_race_with_account_deletion
1 failed, 37 passed, 89 warnings in 28.11s
````
</details>

The feature works: 37 of the 38 new tests pass. I'm checking the last one, which assigns an item while the assignee's account is being deleted.


**21. Bash** 
````
pytest -q tests/api/routes/test_tasks.py -k race 2>&1 | grep -E "Exception|Error|deadlock|DETAIL|Process|passed|failed" | head -30
````
<details><summary>result, 1177 chars</summary>

````
E       IndexError: list index out of range
tests/api/routes/test_tasks.py:334: IndexError
INFO:httpx2:HTTP Request: PUT http://testserver/api/v1/items/be5cae14-3453-4006-81a7-e53e78b39c2a "HTTP/1.1 500 Internal Server Error"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/v1/items/be5cae14-3453-4006-81a7-e53e78b39c2a "HTTP/1.1 500 Internal Server Error"
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/_pytest/threadexception.py:54: PytestUnhandledThreadExceptionWarning: Exception in thread Thread-2 (<lambda>)
  psycopg.errors.DeadlockDetected: deadlock detected
  DETAIL:  Process 23225 waits for ShareLock on transaction 1351019; blocked by process 23175.
  Process 23175 waits for ShareLock on transaction 1351020; blocked by process 23225.
  sqlalchemy.exc.OperationalError: (psycopg.errors.DeadlockDetected) deadlock detected
  DETAIL:  Process 23225 waits for ShareLock on transaction 1351019; blocked by process 23175.
  Process 23175 waits for ShareLock on transaction 1351020; blocked by process 23225.
    warnings.warn(pytest.PytestUnhandledThreadExceptionWarning(msg))
1 failed, 37 deselected, 8 warnings in 2.15s
````
</details>

**22. Bash** 
````
python - <<'EOF'
from pathlib import Path
p=Path("app/crud.py"); s=p.read_text()
start=s.index("def can_be_assigned("); end=s.index("def unassign_item(")
s=s[:start]+'''def lock_account(*, session: Session, user_id: uuid.UUID) -> None:
    """
    Keep the account from being deleted until the commit.

    Lock the account before the item, the order `delete_user` takes them in.
    """
    session.get(User, user_id, with_for_update={"read": True, "key_share": True})


def can_be_assigned(*, session: Session, user_id: uuid.UUID, item: Item) -> bool:
    """
    Whether the item may be assigned to this user: its owner or somebody with an
    edit share. Being a superuser counts for nothing.

    The account and the item should be locked, so the answer stays true.
    """
    user = session.get(User, user_id)
    if not user or not user.is_active:
        return False
    membership = get_membership(session=session, user=user, item=item)
    return membership in (ItemAccess.owner, ItemAccess.edit)


'''+s[end:]
p.write_text(s)
p=Path("app/api/routes/items.py"); s=p.read_text()
old='''    item = session.get(Item, id, with_for_update=True)
    if not item:'''
assert old in s
s=s.replace(old,'''    if item_in.assignee_id:
        crud.lock_account(session=session, user_id=item_in.assignee_id)
    item = session.get(Item, id, with_for_update=True)
    if not item:''')
p.write_text(s)
EOF
pytest -q tests/api/routes/test_tasks.py 2>&1 | tail -3
````
<details><summary>result, 104 chars</summary>

````
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
38 passed, 88 warnings in 25.81s
````
</details>

**23. Bash** 
````
pytest -q 2>&1 | tail -3; mypy app 2>&1 | tail -5; ty check app 2>&1 | tail -20; ruff check app tests; ruff format app tests --check; typos --version 2>&1|head -1
````
<details><summary>result, 3602 chars</summary>

````
=========================== short test summary info ============================
FAILED tests/api/routes/test_archive.py::test_editor_alters_only_content - As...
1 failed, 294 passed, 502 warnings in 149.60s (0:02:29)
Success: no issues found in 22 source files
2462 | def selectinload(
     |     ^^^^^^^^^^^^
2463 |     *keys: _AttrType, recursion_depth: Optional[int] = None
     |     ---------------- Parameter declared here

error[invalid-argument-type]: Argument to function `selectinload` is incorrect
  --> app/api/routes/tasks.py:34:31
   |
34 |         .options(selectinload(Item.assignee))  # type: ignore[arg-type]
   |                               ^^^^^^^^^^^^^ Expected `Literal["*"] | QueryableAttribute[Any]`, found `User | None`
info: element `User` of union `User | None` is not assignable to `Literal["*"] | QueryableAttribute[Any]`
info: Function defined here
    --> /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/sqlalchemy/orm/strategy_options.py:2462:5
     |
2462 | def selectinload(
     |     ^^^^^^^^^^^^
2463 |     *keys: _AttrType, recursion_depth: Optional[int] = None
     |     ---------------- Parameter declared here

Found 2 diagnostics
F401 [*] `app.models.SharePermission` imported but unused
  --> tests/api/routes/test_tasks.py:20:58
   |
18 | from app.core.config import settings
19 | from app.core.db import engine
20 | from app.models import Item, ItemEvent, ItemEventAction, SharePermission, User
   |                                                          ^^^^^^^^^^^^^^^
21 | from tests.api.routes.test_comments import make_user
22 | from tests.utils.user import authentication_token_from_email
   |
help: Remove unused import: `app.models.SharePermission`
   |
19 | from app.core.db import engine
   - from app.models import Item, ItemEvent, ItemEventAction, SharePermission, User
20 + from app.models import Item, ItemEvent, ItemEventAction, User
21 | from tests.api.routes.test_comments import make_user
   |

Found 1 error.
[*] 1 fixable with `--fix`.
unformatted: File would be reformatted
   --> app/api/routes/items.py:254:38
    |
253 |         and is_new_assignee
    -         and not crud.can_be_assigned(session=session, user_id=new_assignee_id, item=item)
254 +         and not crud.can_be_assigned(
255 +             session=session, user_id=new_assignee_id, item=item
256 +         )
257 |     ):
    |

unformatted: File would be reformatted
   --> app/crud.py:380:19
    |
379 |     )
    -     unassign_item(
 
... [1102 more characters]
````
</details>

**24. Bash** 
````
sed -i '/selectinload/d' app/api/routes/items.py app/api/routes/tasks.py; sed -i 's/ItemEventAction, SharePermission, User$/ItemEventAction, User/' tests/api/routes/test_tasks.py; ruff format app tests; ruff check app tests; mypy app | tail -1; ty check app | tail -3; grep -n "def test_editor_alters_only_content" -B5 -A30 tests/api/routes/test_archive.py
````
<details><summary>result, 1379 chars</summary>

````
3 files reformatted, 43 files left unchanged
All checks passed!
Success: no issues found in 22 source files
All checks passed!
450-
451-    assert response.status_code == 403
452-    assert world.state() == state
453-
454-
455:def test_editor_alters_only_content(world: World) -> None:
456-    assert set(ItemUpdate.model_fields) == {"title", "description"}
457-
458-    response = world.client.put(
459-        world.url,
460-        headers=world.headers(world.editor),
461-        json={
462-            "title": "new",
463-            "archived_at": get_datetime_utc().isoformat(),
464-            "owner_id": str(world.editor.id),
465-        },
466-    )
467-
468-    assert response.status_code == 200
469-    stored = world.state()[0]
470-    assert stored == ("new", "text", world.owner.id, None)
471-
472-
473-def test_restore_and_delete_of_frozen_item(world: World) -> None:
474-    headers = world.headers(world.owner)
475-    world.archive()
476-
477-    assert world.client.post(f"{world.url}/restore", headers=headers).status_code == 200
478-    response = world.client.put(world.url, headers=headers, json={"title": "again"})
479-    assert response.status_code == 200
480-
481-    world.archive()
482-    response = world.client.delete(world.url, headers=headers)
483-    assert response.status_code == 200
484-    assert world.state() == (None, [], [], [])
485-
````
</details>

**25. Bash** 
````
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_archive.py"); s=p.read_text()
s=s.replace('    assert set(ItemUpdate.model_fields) == {"title", "description"}\n','''    content = {"title", "description"}
    # The others are the owner's: test_tasks checks that editors cannot alter them
    assert set(ItemUpdate.model_fields) == content | {"assignee_id", "due_on"}
''')
p.write_text(s)
EOF
ursus edit POL-OWNER --verification "cd backend && pytest tests/api/routes/test_tasks.py -k closed_to_editors" --assert "people with edit cannot set or clear assignee_id or due_on"
pytest -q tests/api/routes/test_archive.py 2>&1 | tail -1
# mutation checks
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
M=[
("crud owner/edit","app/crud.py","return membership in (ItemAccess.owner, ItemAccess.edit)","return membership is not None","assignable"),
("superuser counts","app/crud.py","membership = get_membership(session=session, user=user, item=item)\n    return","membership = get_item_access(session=session, user=user, item=item)\n    return","assignable"),
("inactive","app/crud.py","if not user or not user.is_active:","if not user:","assignable"),
("create check","app/api/routes/items.py","(None, current_user.id):","(None, item_in.assignee_id):","creation"),
("owner-only assignee","app/api/routes/items.py",'for key in ("assignee_id", "due_on")','for key in ("due_on",)',"closed"),
("owner-only due","app/api/routes/items.py",'for key in ("assignee_id", "due_on")','for key in ("assignee_id",)',"closed"),
("keep not checked","app/api/routes/items.py","new_assignee_id is not None and new_assignee_id != item.assignee_id","new_assignee_id is not None","kept or unsent or without_news"),
("lock","app/api/routes/items.py","    if item_in.assignee_id:\n        crud.lock_account(session=session, user_id=item_in.assignee_id)\n","","race"),
("downgrade","app/crud.py","if permission != SharePermission.edit:","if False:","loses"),
("downgrade always","app/crud.py","if permission != SharePermission.edit:","if True:","loses or assign"),
("unshare","app/crud.py","    unassign_item(session=session, item_id=item_id, user_id=user_id, actor_id=actor_id)\n    session.commit()\n    return True","    session.commit()\n    return True","loses"),
("unassign user filter","app/crud.py","col(Item.id) == item_id, col(Item.assignee_id) == user_id","col(Item.id) == item_id","loses"),
("history unconditional","app/crud.py","if session.exec(statement).first() is not None:\n        record","session.exec(statement)\n    if True:\n        record","loses"),
("account history","app/crud.py","for item_id in assigned_ids.all():","for item_id in []:","loses"),
("account filter","app/crud.py",".where(col(Item.assignee_id) == db_user.id)\n",".where(col(Item.assignee_id).is_not(None))\n","account"),
("mail self","app/api/routes/items.py","and crud.wants_notification(assignee, actor_id=actor_id)","and assignee.email_notifications","without_news"),
("mail off","app/a
... [2052 more characters]
````
<details><summary>result, 2671 chars</summary>

````
edited
98 passed, 200 warnings in 50.77s
crud owner/edit caught 2 failed, 7 passed, 29 deselected in 3.75s
superuser counts caught 2 failed, 7 passed, 29 deselected in 3.48s
inactive caught 1 failed, 8 passed, 29 deselected in 3.64s
create check caught 1 failed, 37 deselected in 0.68s
owner-only assignee caught 1 failed, 1 passed, 36 deselected in 1.25s
owner-only due caught 1 failed, 1 passed, 36 deselected in 2.28s
keep not checked caught 2 failed, 36 deselected in 1.33s
lock caught 1 failed, 37 deselected in 2.08s
downgrade caught 1 failed, 7 passed, 30 deselected in 5.09s
downgrade always SURVIVED 20 passed, 18 deselected in 13.44s
unshare caught 2 failed, 6 passed, 30 deselected in 6.53s
unassign user filter caught 1 failed, 7 passed, 30 deselected in 6.09s
history unconditional caught 1 failed, 7 passed, 30 deselected in 7.24s
account history caught 2 failed, 6 passed, 30 deselected in 7.00s
account filter caught 2 failed, 1 passed, 35 deselected in 3.84s
mail self caught 1 failed, 37 deselected in 0.98s
mail off caught 1 failed, 37 deselected in 0.77s
mail enabled caught 1 failed, 37 deselected in 0.79s
mail swallow caught 1 failed, 37 deselected in 0.96s
escape caught 1 failed, 37 deselected in 0.74s
name caught 1 failed, 3 passed, 34 deselected in 1.95s
list user caught 5 failed, 33 deselected in 2.46s
archived caught 1 failed, 4 passed, 33 deselected in 2.33s
nulls last caught 1 failed, 4 passed, 33 deselected in 2.34s
tie caught 1 failed, 4 passed, 33 deselected in 2.49s
skip caught 1 failed, 4 passed, 33 deselected in 2.48s
limit100 caught 1 failed, 4 passed, 33 deselected in 2.50s
overdue <= caught 4 failed, 34 deselected in 2.78s
overdue utc caught 2 failed, 2 passed, 34 deselected in 2.67s
zone null/unknown caught 1 failed, 1 passed, 36 deselected in 0.97s
localtime caught 1 failed, 1 passed, 36 deselected in 0.97s
 backend/app/api/main.py                   |  2 +
 backend/app/api/routes/items.py           | 90 +++++++++++++++++++++++++++++--
 backend/app/crud.py                       | 71 +++++++++++++++++++++++-
 backend/app/models.py                     | 68 +++++++++++++++++++++--
 backend/app/utils.py                      | 22 +++++++-
 backend/tests/api/routes/test_archive.py  |  4 +-
 specgraph/graph.json                      | 50 +++++++++++++++++
 specgraph/nodes/behaviors/HIST-04.json    |  5 +-
 specgraph/nodes/decisions/DEC-ACCESS.json |  2 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |  5 +-
 specgraph/nodes/features/APP.json  
... [171 more characters]
````
</details>

**26. Bash** 
````
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_tasks.py"); s=p.read_text()
s=s.replace('''@pytest.mark.parametrize("by_superuser", [False, True])
def test_loses_with''','''def test_loses_nothing_while_edit_stays(team: Team) -> None:
    item_id = team.create()
    team.assign(item_id, team.editor)
    before = len(team.changes(item_id))
    team.share(item_id, team.editor, "edit")
    team.share(item_id, team.viewer, "edit")
    assert team.get(item_id)["assignee_id"] == str(team.editor.id)
    assert len(team.changes(item_id)) == before


@pytest.mark.parametrize("by_superuser", [False, True])
def test_loses_with''')
s=s.replace('''def test_assignable_on_creation_only''','''def test_assignable_is_not_asked_of_archived_items(team: Team) -> None:
    item_id = team.create()
    team.client.post(f"{API}/items/{item_id}/archive", headers=team.headers(team.owner))

    response = team.put(item_id, assignee_id=str(team.stranger.id))

    assert response.status_code == 409


def test_assignable_on_creation_only''')
p.write_text(s)
EOF
ursus edit TASK-02 --assert "an archived item answers 409 first"
python - <<'EOF'
import subprocess
from pathlib import Path
p=Path("app/crud.py"); s=p.read_text()
p.write_text(s.replace("if permission != SharePermission.edit:","if True:"))
r=subprocess.run(["pytest","-q","-p","no:warnings","tests/api/routes/test_tasks.py","-k","stays"],capture_output=True,text=True); print(r.stdout.strip().splitlines()[-1])
p.write_text(s)
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) I guessed the newest migration from the files in `alembic/versions` and chose the wrong `down_revision`, which gave two heads. Wanted: check `alembic heads` first. Fixed by rebasing on 8e4c27b5d913.
- (minor) The request's new fields contradict `test_editor_alters_only_content`, which asserted that `ItemUpdate` has only title and description. Updated that assertion; editors being unable to change the new fields is tested in `test_tasks.py`.
- (minor) POL-BACKEND is titled "for the sharing work" but is applied to later features too; `ursus context --since HEAD --titles` showed it did not bind the new nodes. Linked it to TASKS by hand.
- (minor) The pre-commit `typos` check could not be run: `typos` is not installed.
EOF
cd ..; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -30; ursus context --since HEAD --checks
````
<details><summary>result, 5130 chars</summary>

````
edited
1 failed, 39 deselected in 0.77s
ok: 0 error(s), 0 warning(s)
0
Changed: DEC-ACCESS, DEC-MAIL, HIST-04, TASKS, POL-DAYS, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06, TASK-07, TASK-08
Changed, but not in what they say: POL-BACKEND, APP, POL-OWNER

Not edited, but built on a change. Read each one:
ARCH-01	Owners archive and restore items	via DEC-ACCESS
CMT-01	Read an item's comments	via DEC-ACCESS
CMT-02	Add a comment	via DEC-ACCESS
CMT-03	Remove a comment	via DEC-ACCESS
HIST-01	Read an item's history	via DEC-ACCESS
ARCH-02	The archive is listed on request	via DEC-ACCESS
ARCH-03	Migration adds archived_at and is reversible	via DEC-ACCESS
CMT-04	A comment mails the people in the conversation	via DEC-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 27 nodes
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-DAYS	A day is the day of the person who sees it	binds 43 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}  # DEC-ACCESS
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_history.py -k account_deletion  # HIST-04
  - DELETE /users/me and DELETE /users/{user_id} record unshared on each shared item
  - other items get nothing
cd backend && pytest tests/api/routes/test_tasks.py -k overdue  # POL-DAYS, TASK-06
  - people in different zones get different answers at the same instant
  - due today is not overdue, due yesterday is
  - the caller's time zone decides, on both sides of the date line
  - no due date is not overdue
cd backend && pytest tests/api/routes/test_tasks.py -k fields  # TASK-01
  - set and cleared by POST and PUT, left alone when omitted
  - assignee_name in every answer, null without assignee
  - a change is recorded in the history
  - people with edit cannot change them and may resend them
cd ba
... [2630 more characters]
````
</details>

**27. Bash** 
````
cd backend && pytest -q 2>&1 | tail -2; mypy app | tail -1; ty check app | tail -1; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cd ..; ls .git/hooks | grep -v sample; git status --short
````
<details><summary>result, 1395 chars</summary>

````
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
297 passed, 508 warnings in 122.67s (0:02:02)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
46 files already formatted
No new upgrade operations detected.
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_archive.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-04.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/5a7e9c2d4b16_add_assignee_due_day_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? backend/tests/api/routes/test_tasks.py
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/behaviors/TASK-06.json
?? specgraph/nodes/behaviors/TASK-07.json
?? specgraph/nodes/behaviors/TASK-08.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**28. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Assign items to people with a due day, and list one's tasks

Items get assignee_id and due_on, answers also assignee_name. GET /tasks/
lists what is assigned to the caller, with overdue judged by the caller's
new time_zone setting. New assignees are mailed; losing edit access or the
account unassigns.

test_editor_alters_only_content: ItemUpdate now has the two new fields.

Open decisions:
- Only owner and superusers set assignee_id and due_on (POL-OWNER); people with edit get 403 unless resending the stored value. Alternative: editors may set due_on (TASK-01)
- Superusers without an edit share and deactivated accounts cannot be assigned. Alternative: allow them (TASK-02)
- Deactivating an account keeps its assignments, shown as Former member; only deletion unassigns. Alternative: deactivation unassigns (TASK-03)
- Automatic unassignment adds a 'changed' history entry. Alternative: only the causing entry (TASK-03)
- Only a new assignee is mailed, not a changed due day. Alternative: mail on date changes too (TASK-04)
- Ties and undated tasks list newest first; archived items are not tasks (TASK-05, POL-ARCHIVED-HIDDEN)
- localtime and Factory are not time zones; names are case-sensitive (TASK-07)
EOF
ursus sync --code backend/app; ursus check --strict; git status --short
````
<details><summary>result, 74 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

The backend now lets items be assigned with a due day, and `GET /api/v1/tasks/` lists your own tasks with `overdue`. It's all in one commit, with the spec graph updated to match.

**What's built**
- Items have `assignee_id` and `due_on`, and answers also give `assignee_name`.
- Only the owner or someone with an `edit` share can be assigned; anyone else gets 400. Removing that access, downgrading it to `view`, or deleting the account unassigns the item.
- A new assignee is mailed the title and due day, unless they assigned it themselves or have mails switched off.
- `/users/me` has `time_zone`, and `overdue` is judged by the day where the caller is.
- There's one new migration and a new mail template.

**Decisions I made for you** (also listed in the commit message)
- **Who sets the fields:** only the owner and superusers can change the assignee or due day, because an existing rule says editors work on title and description only. Editors get 403, unless they send back the values already stored. If editors should be able to move due dates, that rule needs changing.
- **Who can be assigned:** superusers without an `edit` share and deactivated accounts can't be.
- **Deactivation:** it keeps existing assignments, shown as "Former member". Only deleting the account unassigns.
- **History:** an automatic unassignment also adds a `changed` entry.
- **Mails:** changing only the due day sends nothing.
- **Task list:** archived items are left out, and tasks with the same or no due day are listed newest first.
- **Time zones:** names are case-sensitive, and `localtime` and `Factory` are refused.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 297 passed (257 before this change) |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` (`app` and `tests`) | clean |
| `alembic check` | no missing migrations |
| `ursus check --strict`, `ursus sync`, `ursus fmt --check` | ok |

I also deliberately broke the new code in about 30 places to see whether the tests notice. All but one break was caught, and I added a test for that one (re-sharing with `edit` must keep the assignment).

A test also found a deadlock between assigning someone and deleting their account at the same moment, which I fixed.

I changed one line in an existing test, which asserted that an item update accepts only title and description. The `typos` pre-commit check didn't run because the tool isn't installed. The work log is in `/work/handoff/worklog.md`.
