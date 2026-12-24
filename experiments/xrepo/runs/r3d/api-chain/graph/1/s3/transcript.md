# 1 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git status; git log --oneline | head; ls; ls specgraph specgraph/* .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15057 chars</summary>

````
On branch main
nothing to commit, working tree clean
a3e8d7f Add an archive for items
c84e932 Add item history and stop showing other people's email addresses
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
node_modules
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock
specgraph/graph.json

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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose te
... [12557 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; ursus --help
````
<details><summary>result, 11770 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Owner archives and restores an item
    ARCH-02 [behavior]: Lists show either the archive or the rest
    ARCH-03 [behavior]: An archived item cannot be changed
    DM-ARCHIVE [data_model]: Item.archived_at
  HISTORY [feature]: Item history
    DEC-EVENTS [decision]: History is written by the crud function that makes the change
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing is recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
    HIST-05 [behavior]: Archiving and restoring is recorded
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User responses name people without their address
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

## POL-BACKEND [policy, hard]: Backend conventions

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in
... [9270 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png$'; cat app/models.py app/crud.py app/utils.py; cat app/api/routes/items.py app/api/routes/users.py app/api/deps.py app/api/main.py
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (39.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/8bc9b095-ed91-404a-bc5f-fff472ff7243/tool-results/bnedhkm93.txt

Preview (start and end):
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
app/alembic/versions/5f1c2a9d7b34_add_itemevent_table.py
app/alembic/versions/8d3e6b1f4a20_add_item_archived_at.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
[… 37.2KB omitted …]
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
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 16950 chars</summary>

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


# Properties to return via API, id is always required.
# Build it with crud.to_user_public, which decides what the viewer may see.
class UserPublic(SQLModel):
    id: uuid.UUID
    # Only the account's own holder gets the address (or whoever just sent it)
    email: EmailStr | None
    name: str
    is_active: bool
    is_superuser: bool
    full_name: str | None
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties t
... [14450 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/{items,item_shares,users,private,utils,login}.py app/api/main.py
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/8bc9b095-ed91-404a-bc5f-fff472ff7243/tool-results/bzdlwkka5.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . ; ls app/email-templates/*; cat app/email-templates/src/*; cat tests/conftest.py tests/utils/{item,user}.py; cat alembic.ini | head -20; cat app/alembic/versions/8d3e*; alembic heads; cat ../.pre-commit-config.yaml ../hooks/* 2>/dev/null | head -80
````

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MAIL-01 MAIL-02 DATA-02 HIST-04 NAME-01 ARCH-03; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/edge-types.md
````
<details><summary>result, 8940 chars</summary>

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
app/alembic/versions/5f1c2a9d7b34_add_itemevent_table.py
app/alembic/versions/8d3e6b1f4a20_add_item_archived_at.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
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
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
cat: 'app/email-templates/src/*': No such file or directory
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


@pytest.fixture(scope="sessio
... [6440 more characters]
````
</details>
<details><summary>result, 28473 chars</summary>

````
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item): they are named as POL-NAMES says, never by their address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message.

Rules: the shared ones, DEC-MAIL, DEC-EVENTS
In: SHARE-MAIL
Depends on: MANAGE-02

# MAIL-02 [behavior]: A mail problem never fails sharing

When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.

Rules: the shared ones, DEC-MAIL, DEC-EVENTS
In: SHARE-MAIL
Depends on: MANAGE-01

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones, DEC-EVENTS
In: SHARE-DATA
Depends on: DM-SHARE

# HIST-04 [behavior]: Deleting an account records the shares it ends

When an account is deleted, by its holder or by a superuser, every item shared with it gets an `unshared` entry by whoever deleted it (`Former member` when that was the holder). Entries the account made stay an
... [25973 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py; cat app/api/routes/{items,item_shares}.py
````
<details><summary>result, 16854 chars</summary>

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
      
... [14354 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{users,private,login,utils}.py
````
<details><summary>result, 13142 chars</summary>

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
    return crud.to_user_public(user, viewer=current_user, sent_email=user_in.email)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
     
... [10642 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/email-templates/item_shared.html; ls ../packages/react-email ../packages/react-email/emails; cat ../packages/react-email/emails/item_shared.tsx ../packages/react-email/package.json; cat tests/api/routes/test_item_shares.py | head -80; grep -n "def test\|send_email\|item_shared" tests/api/routes/test_item_shares.py | head -60; which bun
````
<details><summary>result, 12980 chars</summary>

````
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role="presentation" align="center"><tbody><tr><td style="background-color:#f4f7f6;color:#1e293b;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif;margin:0;padding:32px 12px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="max-width:560px;background-color:#ffffff;border:1px solid #dce7e5;border-radius:8px;box-sizing:border-box;margin:0 auto;width:100%"><tbody><tr style="width:100%"><td><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody style="width:100%"><tr style="width:100%"><td data-id="__react-email-column" style="padding:40px 36px 32px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><hr style="width:32px;border:0;border-top:3px solid #00897b;margin:0 0 16px"/><p style="font-size:13px;line-height:20px;color:#334155;font-weight:700;letter-spacing:1px;margin:0 0 32px;text-transform:uppercase;margin-top:0
... [10480 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/ui/Layout.tsx; ursus context HIST-01 HIST-03 ARCH-02 DM-ARCHIVE ITEM-04 MANAGE-04 --rule-titles; cd packages/react-email && timeout 100 bun run export 2>&1 | tail -15; cd ../..; git status --short
````
<details><summary>result, 11729 chars</summary>

````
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

const footerStyle = {
  color: "#64748b",
  fontSize: "12px",
  lineHeight: "20px",
  margin: "0",
}
# HIST-01 [behavior]: Read an item's history

When somebody who can open an item calls GET /items/{id}/history, they get {data, count} with its entries newest first, each {action, by, at}: `by` is the name of the person as i
... [9229 more characters]
````
</details>

Exploring is done and the email export works. Next I'm writing the comment, privacy and mail rules into the spec graph, then the code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template
T="pytest tests/api/routes/test_item_comments.py"
M="pytest tests/api/routes/test_mail_settings.py"
ursus new feature COMMENTS --title "Comments on items" --parent APP --description "People discuss an item at the item. Backend only."
ursus new feature MAILS --title "Which mails people get" --parent APP --description "What holds for the mail the product sends, and the setting that switches it off."

ursus new policy POL-COMMENT-PRIVACY --severity hard --title "A superuser outside an item learns nothing about its comments" \
 --statement "Superusers look after accounts and items, but what people write to each other is none of their business; the privacy statement promises it. Comments on an item are for its members: the item's owner and whoever has a share on it (view included). A superuser who is neither learns nothing about them, neither what they say nor that there are any, by no route and including what is added later (counts, flags, history entries, mails, exports, searches). Asking for the comments, or to add or remove one, is answered with 403." \
 --constraint "Superuser standing counts for nothing here: a superuser with a share is a member like anyone with that share." \
 --verification "$T -k superuser" --assert "a superuser outside the item gets 403 on list, add and remove, also for unknown comments and archived items" --assert "their history of the item has no entry about comments and does not count them" --assert "they get no comment mail" --assert "a superuser with a share is treated as any member" --link constrains:APP

ursus new policy POL-MAIL --severity hard --title "Mail can be switched off and is never about one's own action" \
 --statement "A person who has switched email_notifications off gets no mail from the product, whatever the occasion, except mail about their account itself (new account, forgotten password). Nobody gets a mail about something they did themselves. Every mail that can be switched off ends with the sentence \`You can switch these mails off in your settings.\` All of this holds for every mail added later." \
 --constraint "Decision: the test mail of POST /utils/test-email/ is one that can be switched off. A superuser sending it to their own address still gets it, since the mail is what they asked for, not news about what they did." \
 --constraint "The account mails are sent whatever the setting and do not carry the sentence." \
 --verification "$M" --assert "no share, comment or test mail reaches a person who switched mails off" --assert "account mails still do" --assert "nobody is mailed about their own share or comment" --assert "every switchable mail ends with the sentence, account mails lack it" --link constrains:APP

ursus new behavior MAIL-SET-01 --parent MAILS --title "People switch mails off and on in their own settings" \
 --expectation "GET /users/me includes email_notifications, true for every account at first, and PATCH /users/me with email_notifications chan
... [7450 more characters]
````
<details><summary>result, 5609 chars</summary>

````
created nodes/features/COMMENTS.json
created nodes/features/MAILS.json
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/policies/POL-MAIL.json
created nodes/behaviors/MAIL-SET-01.json
created nodes/behaviors/MAIL-SET-02.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/COM-01.json
created nodes/behaviors/COM-02.json
created nodes/behaviors/COM-03.json
created nodes/behaviors/COM-04.json
created nodes/behaviors/HIST-06.json
edited
edited
edited
edited
edited
edited
edited
# DEC-MAIL [decision]: Notification mail is sent in the background and may fail silently

After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
--- links out:
constrains	SHARE-MAIL	Share notification email
--- linked from:

# HIST-01 [behavior]: Read an item's history

When somebody who can open an item calls GET /items/{id}/history, they get {data, count} with its entries newest first, each {action, by, at}: `by` is the name of the person as it is now, `at` the time with its zone. `skip` (default 0) and `limit` (default 100, at most 100) page it; count is the total.
- Unknown item 404, no access 403, as DOM-ACCESS orders them; negative skip or limit is 422.
--- links out:
depends_on	DM-EVENT	ItemEvent table
implements	DOM-ACCESS	Item access levels
--- linked from:
contains	HISTORY	Item history

# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item): they are named as POL-NAMES says, never by their address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settin
... [3109 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit DEC-MAIL --text - <<'EOF'
After the change is committed, the POST route (sharing, commenting) schedules its notification mails with FastAPI BackgroundTasks, only when settings.emails_enabled, and only for recipients that `wants_mail_about` in backend/app/crud.py allows; every mail a person can switch off is decided by it. Each mail is a task of its own that gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch it there (`app.api.routes.item_shares.send_email`, `app.api.routes.item_comments.send_email`). Tests of sharing and commenting must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
EOF
ursus link DEC-MAIL constrains COMMENTS
ursus edit MAIL-01 --replace "When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing." "When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing. No mail goes to somebody who switched mails off, or to a caller who shares with themselves."
ursus edit HIST-01 --replace "count is the total." "count is the total. Entries about comments are left out, of both, for a caller who is not a member of the item (HIST-06)."
ursus link HIST-01 depends_on HIST-06 2>&1
ursus check --strict; ursus affected --since HEAD
````
<details><summary>result, 1464 chars</summary>

````
error: not a valid node:
  /statement: "" is shorter than 1 character
linked
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, MAIL-01, POL-HISTORY, DM-EVENT, DEC-EVENTS, HIST-01, COMMENTS, MAILS, POL-COMMENT-PRIVACY, POL-MAIL, MAIL-SET-01, MAIL-SET-02, DM-COMMENT, COM-01, COM-02, COM-03, COM-04, HIST-06
Changed, but not in what they say: DEC-MAIL, APP, HISTORY

Not edited, but built on a change. Read each one:
ARCH-01	Owner archives and restores an item	via DOM-ACCESS
ARCH-03	An archived item cannot be changed	via DOM-ACCESS
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Sharing is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	Archiving and restoring is recorded	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 34 nodes
DEC-ACCESS	One function decides item access	binds 21 nodes
POL-HISTORY	An item's history is complete	binds 34 nodes
DEC-EVENTS	History is written by the crud function that makes the change	binds 32 nodes
POL-COMMENT-PRIVACY	A superuser outside an item learns nothing about its comments	binds 34 nodes
POL-MAIL	Mail can be switched off and is never about one's own action	binds 34 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/decmail.txt <<'EOF'
After the change is committed, the POST route (sharing, commenting) schedules its notification mails with FastAPI BackgroundTasks, only when settings.emails_enabled, and only for recipients that `wants_mail_about` in backend/app/crud.py allows. Each mail is a task of its own that gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. A route module imports send_email from app.utils by name, so tests patch it there (`app.api.routes.item_shares.send_email`, `app.api.routes.item_comments.send_email`). Tests of sharing and commenting must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
EOF
ursus edit DEC-MAIL --text - < /tmp/decmail.txt; echo $?; ursus show DEC-MAIL; rm /tmp/decmail.txt
mkdir -p /work/handoff; 
````
<details><summary>result, 794 chars</summary>

````
error: not a valid node:
  /statement: "" is shorter than 1 character
2
# DEC-MAIL [decision]: Notification mail is sent in the background and may fail silently

After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
--- links out:
constrains	COMMENTS	Comments on items
constrains	SHARE-MAIL	Share notification email
--- linked from:
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit DEC-MAIL --text "After the change is committed, the POST route (sharing, commenting) schedules its notification mails with FastAPI BackgroundTasks, only when settings.emails_enabled, and only for recipients that \`wants_mail_about\` in backend/app/crud.py allows. Each mail is a task of its own that gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. A route module imports send_email from app.utils by name, so tests patch it there (\`app.api.routes.item_shares.send_email\`, \`app.api.routes.item_comments.send_email\`). Tests of sharing and commenting must patch send_email: the development .env points SMTP at localhost, so emails count as enabled."
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `ursus edit DEC-MAIL --text - < file` (also with a heredoc), as the help describes ("`-` reads it from stdin"), answered `/statement: "" is shorter than 1 character` with a non-empty file. Wanted: the stdin text. Did: passed the text as an argument.
EOF
ursus check --strict
````
<details><summary>result, 35 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/p.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr, field_validator\n")
sub(m, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None


class UpdatePassword""")
sub(m, """    hashed_password: str
""", """    hashed_password: str
    # Off: no mail but about the account itself. Only the holder changes it
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
""")
sub(m, "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n",
    "from sqlalchemy import true\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m, """class UsersPublic(SQLModel):""", """# One's own account as GET and PATCH /users/me return it
class UserMePublic(UserPublic):
    email_notifications: bool


class UsersPublic(SQLModel):""")
sub(m, """    restored = "restored"
""", """    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# History entries that only the item's members may see
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)


# Database model, removed with the item by the database
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account that wrote it is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def check_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Text must not be blank")
        # PostgreSQL cannot store it
        if "\\x00" in value:
            raise ValueError("Text must not contain NUL characters")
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
""")

c = "app/crud.py"
sub(c, """    ItemAction,
    ItemCreate,""", """    ItemAction,
    ItemComment,
    ItemCreate,""")
sub(c, """    UserCreate,
    UserPublic,""", """    UserCreate,
    UserMePublic,
    UserPublic,""")
sub(c,
... [16730 more characters]
````
<details><summary>result, 2440 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 8d3e6b1f4a20 -> a4b7c9d2e1f3, Add item comments and User.email_notifications
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
INFO  [alembic.runtime.migration] Running downgrade a4b7c9d2e1f3 -> 8d3e6b1f4a20, Add item comments and User.email_notifications
INFO  [alembic.runtime.migration] Running upgrade 8d3e6b1f4a20 -> a4b7c9d2e1f3, Add item comments and User.email_notifications
$ email export --outDir ../../backend/app/email-templates
Checked 13 files in 120ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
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
 M specgraph/nodes/decisions/DEC-EVENTS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/features/HISTORY.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/alembic/versions/a4b7c9d2e1f3_add_item_comments_and_mail_setting.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/comment_added.html
?? packages/react-email/emails/comment_added.tsx
?? specgraph/nodes/behaviors/COM-01.json
?? specgraph/nodes/behaviors/COM-02.json
?? specgraph/nodes/behaviors/COM-03.json
?? specgraph/nodes/behaviors/COM-04.json
?? specgraph/nodes/behaviors/HIST-06.json
?? specgraph/nodes/behaviors/MAIL-SET-01.json
?? specgraph/nodes/behaviors/MAIL-SET-02.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/MAILS.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-MAIL.json
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show DATA-01; ursus context DATA-01 --checks | head -30
````
<details><summary>result, 1857 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-DATA	Share storage
cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check
  for DATA-01
{"command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}
  for POL-BACKEND
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py::test_names_follow_the_account tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  for POL-NAMES
cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging_and_limit
  for POL-NEWAPI
cd backend && pytest tests/api/routes/test_item_history.py
  for POL-HISTORY, DEC-EVENTS
cd backend && pytest tests/api/routes/test_item_archive.py
  for POL-ARCHIVE
pytest tests/api/routes/test_item_comments.py -k superuser
  for POL-COMMENT-PRIVACY
pytest tests/api/routes/test_mail_settings.py
  for POL-MAIL
````
</details>

Graph, code and migration are in place (`alembic check` is clean, and downgrade/upgrade works). Now I'm writing the tests.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def url(item: Item, comment_id: object = None) -> str:
    base = f"{ITEMS}/{item.id}/comments"
    return f"{base}/{comment_id}" if comment_id else base


def add_comment(
    client: TestClient, db: Session, item: Item, user: User, text: str = "Hello"
) -> str:
    r = client.post(url(item), headers=headers(client, db, user), json={"text": text})
    assert r.status_code == 201, r.text
    return str(r.json()["id"])


def stored(db: Session, item: Item) -> list[str]:
    db.expire_all()
    statement = (
        select(ItemComment)
        .where(ItemComment.item_id == item.id)
        .order_by(col(ItemComment.created_at))
    )
    return [comment.text for comment in db.exec(statement).all()]


def actions(db: Session, item: Item) -> list[tuple[str, uuid.UUID | None]]:
    db.expire_all()
    statement = (
        select(ItemEvent)
        .where(ItemEvent.item_id == item.id)
        .order_by(col(ItemEvent.at))
    )
    return [(event.action, event.actor_id) for event 
... [24317 more characters]
````
<details><summary>result, 1959 chars</summary>

````
4 files reformatted, 19 files left unchanged
All checks passed!
tests/api/routes/test_item_archive.py: 13 warnings
tests/api/routes/test_item_comments.py: 30 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 8 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_comments.py: 30 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 10 warnings
tests/api/routes/test_names.py: 7 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_comments.py::test_item_takes_its_comments_along
1 failed, 173 passed, 274 warnings in 73.88s (0:01:13)
Success: no issues found in 21 source files
All checks passed!
21 files already formatted
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q tests/api/routes/test_item_comments.py -k takes -p no:warnings 2>&1 | grep -v "^ " | tail -30
````
<details><summary>result, 3047 chars</summary>

````
mapper = <Mapper at 0x7f77b2323380; Item>
state = <sqlalchemy.orm.state.InstanceState object at 0x7f77afbeb490>
attribute_names = {'archived_at', 'created_at', 'description', 'id', 'owner', 'owner_id', ...}
passive = symbol('PASSIVE_OFF')

>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<Item at 0x7f77afbeb330>' has been deleted, or its row is otherwise not present.

../.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py:1686: ObjectDeletedError
----------------------------- Captured stderr call -----------------------------
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/ef93bd55-faa2-4910-940f-ca2c329b5594/comments "HTTP/1.1 201 Created"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/61420bfa-dc8d-4b8d-9e5b-2bd5df4a989c/comments "HTTP/1.1 201 Created"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: DELETE http://testserver/api/v1/items/ef93bd55-faa2-4910-940f-ca2c329b5594 "HTTP/1.1 200 OK"
------------------------------ Captured log call -------------------------------
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ef93bd55-faa2-4910-940f-ca2c329b5594/comments "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST 
... [547 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/p.py <<'EOF'
import pathlib
p = pathlib.Path("tests/api/routes/test_item_comments.py"); s = p.read_text()
old = '''    r = client.delete(f"{ITEMS}/{item.id}", headers=headers(client, db, owner))

    assert r.status_code == 200
    assert stored(db, item) == []
'''
new = '''    item_id = item.id

    r = client.delete(f"{ITEMS}/{item_id}", headers=headers(client, db, owner))

    assert r.status_code == 200
    db.expire_all()
    statement = select(ItemComment).where(ItemComment.item_id == item_id)
    assert db.exec(statement).all() == []
'''
assert old in s; p.write_text(s.replace(old, new))
EOF
python -I /tmp/p.py; rm /tmp/p.py; ruff format tests/api/routes/test_item_comments.py; ruff check tests app; pytest -q -p no:warnings 2>&1 | tail -3
# base-revision check and mutations
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess, sys
T = "tests/api/routes/test_item_comments.py"; M = "tests/api/routes/test_mail_settings.py"
C="app/crud.py"; R="app/api/routes/item_comments.py"; I="app/api/routes/items.py"; S="app/api/routes/item_shares.py"; U="app/api/routes/users.py"; X="app/api/routes/utils.py"; Mo="app/models.py"
muts = [
 ("member ignores superuser", R, "access = crud.get_member_access(", "access = crud.get_item_access(", T),
 ("history filter", I, "filters.append(col(ItemEvent.action).not_in(COMMENT_ACTIONS))", "pass", T),
 ("history count filter", I, "count_statement = select(func.count()).select_from(ItemEvent).where(*filters)", "count_statement = select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)", T),
 ("order", R, ".order_by(col(ItemComment.created_at), col(ItemComment.id))", ".order_by(col(ItemComment.created_at).desc())", T),
 ("list item filter", R, """        .where(ItemComment.item_id == id)
        .order_by""", "        .order_by", T),
 ("limit cap", R, "le=100", "le=1000", T),
 ("default limit", R, "le=100)] = 100", "le=100)] = 50", T),
 ("skip", R, ".offset(skip)", ".offset(0)", T),
 ("mine", R, "mine=comment.author_id == viewer.id", "mine=True", T),
 ("201", R, "status_code=201", "status_code=200", T),
 ("blank", Mo, "if not value.strip():", "if False:", T),
 ("nul", Mo, 'if "\\x00" in value:', "if False:", T),
 ("max", Mo, "min_length=1, max_length=2000)\n\n    @field", "min_length=1, max_length=3000)\n\n    @field", T),
 ("archived add", R, """    crud.ensure_not_archived(item)
    comment = crud.create""", "    comment = crud.create", T),
 ("archived remove order", R, """    crud.ensure_not_archived(item)
    comment = session.get""", "    comment = session.get", T),
 ("other item comment", R, "if not comment or comment.item_id != id:", "if not comment:", T),
 ("author check", R, "if access != ItemAccess.owner and comment.author_id != current_user.id:", "if False:", T),
 ("owner removes any", R, "if access != ItemAccess.owner and comment.author_id != current_user.id:", "if comment.author_id != current_user.id:", T),
 ("event add", C, "action=It
... [1863 more characters]
````
<details><summary>result, 860 chars</summary>

````
1 file left unchanged
All checks passed!
........................................................................ [ 82%]
..............................                                           [100%]
174 passed in 63.65s (0:01:03)
member ignores superuser caught
history filter caught
history count filter caught
order caught
list item filter caught
limit cap caught
default limit caught
skip caught
mine caught
201 caught
blank caught
nul caught
max caught
archived add SURVIVED
archived remove order caught
other item comment SURVIVED
author check caught
owner removes any caught
event add caught
event delete caught
mail owner caught
mail commenters item caught
mail membership caught
self caught
active caught
setting caught
share uses setting caught
null setting caught
test mail caught
test mail case caught
escape caught
mail try caught
sentence caught
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python -I - <<'EOF'
import pathlib
def sub(f,o,n):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(o)==1,o; p.write_text(s.replace(o,n))
sub("app/api/routes/item_comments.py", '''    item, _ = get_item_as_member(session, current_user, id)
    crud.ensure_not_archived(item)
    comment = crud.create''', '''    item, _ = get_item_as_member(session, current_user, id)
    # Refuses an archived item, under lock
    comment = crud.create''')
sub("tests/api/routes/test_item_comments.py", '''    for comment_id in (elsewhere, uuid.uuid4()):
        r = client.delete(url(item, comment_id), headers=owner_auth)''', '''    for comment_id, auth in (
        (elsewhere, owner_auth),
        (elsewhere, editor_auth),
        (uuid.uuid4(), owner_auth),
    ):
        r = client.delete(url(item, comment_id), headers=auth)''')
EOF
ursus edit DM-COMMENT --replace " or migration'" "'"
ursus edit MAIL-SET-02 --replace "-k test_mail" "-k test_test_mail"
for k in superuser "account or item_takes" read add remove mail history; do echo "$k: $(pytest tests/api/routes/test_item_comments.py -k "$k" -q -p no:warnings 2>&1 | tail -1)"; done
for k in setting test_test_mail; do echo "$k: $(pytest tests/api/routes/test_mail_settings.py -k "$k" -q -p no:warnings 2>&1 | tail -1)"; done
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check
alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1
cd ..; which typos zizmor; typos 2>&1 | tail -3; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | tail -20; ursus lint | head -20
ursus context COM-01 COM-02 COM-03 COM-04 MAIL-SET-01 MAIL-SET-02 HIST-06 DM-COMMENT MAIL-01 HIST-01
````
<details><summary>result, 19928 chars</summary>

````
edited
edited
superuser: 3 passed, 26 deselected in 2.65s
account or item_takes: 2 passed, 27 deselected in 1.75s
read: 4 passed, 25 deselected in 2.27s
add: 11 passed, 18 deselected in 5.03s
remove: 3 passed, 26 deselected in 4.42s
mail: 5 passed, 24 deselected in 7.52s
history: 2 passed, 27 deselected in 1.97s
setting: 12 passed in 4.67s
test_test_mail: 3 passed, 9 deselected in 1.25s
........................................................................ [ 82%]
..............................                                           [100%]
174 passed in 74.53s (0:01:14)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
43 files already formatted
No new upgrade operations detected.
/work/full-stack-fastapi-template/.venv/bin/zizmor
/bin/bash: line 50: typos: command not found
ok: 0 error(s), 0 warning(s)
0
Changed, but not in what they say: APP, HISTORY

Not edited, but built on a change. Read each one:
ARCH-01	Owner archives and restores an item	via DOM-ACCESS
ARCH-03	An archived item cannot be changed	via DOM-ACCESS
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Sharing is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	Archiving and restoring is recorded	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 34 nodes
DEC-ACCESS	One function decides item access	binds 21 nodes
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	An item's history is complete	binds 34 nodes
DEC-EVENTS	History is written by the crud function that makes the change	binds 32 nodes
POL-COMMENT-PRIVACY	A superuser outside an item learns nothing about its comments	binds 34 nodes
POL-MAIL	Mail can be switched off and is never about one's own action	binds 34 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
[redundant_edge] HIST-01: HIST-01 depends_on DM-EVENT is implied via HIST-06
1 finding(s)
root: APP
components: 1 (largest 60 node(s))
# COM-01 [behavior]: Members read an item's comments

When a member of the item calls GET /items/{id}/comments, they get {data, count} with its comments oldest first, each {id, text, author_name, created_at, mine}.
- skip (default 0) and limit (default 100, at most 100) page it; count is the to
... [17428 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template
ursus unlink HIST-01 depends_on HIST-06
ursus edit MAIL-01 --replace "Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with \`bun run email:export\` (run \`bun install\` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message." "The template is exported from packages/react-email/emails/item_shared.tsx to backend/app/email-templates/item_shared.html."
ursus edit MAIL-01 --verification "cd backend && pytest tests/api/routes/test_mail_settings.py -k 'share_mail or oneself'" --assert "nothing is sent to a recipient who switched mails off" --assert "nothing is sent to a caller who shares with themselves"
ursus edit HIST-01 --verification "cd backend && pytest tests/api/routes/test_item_comments.py -k superuser" --assert "entries about comments are in neither data nor count for a caller who is not a member"
(cd backend && pytest tests/api/routes/test_mail_settings.py -k 'share_mail or oneself' -q -p no:warnings | tail -1)
cat > /tmp/mut2.py <<'EOF'
import pathlib, subprocess
T="tests/api/routes/test_item_comments.py"
for name,f,old,new in [
 ("lock on add","app/crud.py","""    lock_unarchived_item(session=session, item_id=item_id)
    comment = ItemComment(""","    comment = ItemComment("),
 ("other item","app/api/routes/item_comments.py","if not comment or comment.item_id != id:","if not comment:"),
]:
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==1
    p.write_text(s.replace(old,new))
    try: print(name, "caught" if subprocess.run(["pytest","-q","-x","-p","no:warnings",T],capture_output=True).returncode else "SURVIVED")
    finally: p.write_text(s)
EOF
(cd backend && python /tmp/mut2.py); rm /tmp/mut2.py /tmp/mut.py
ursus lint; ursus check --strict; ursus fmt --check; ls .git/hooks | grep -v sample; git status --short | wc -l
````
<details><summary>result, 188 chars</summary>

````
unlinked
edited
edited
edited
3 passed, 9 deselected in 1.34s
lock on add caught
other item caught
0 finding(s)
root: APP
components: 1 (largest 60 node(s))
ok: 0 error(s), 0 warning(s)
42
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) The pre-commit config runs `typos`, which is not installed here. Did not run it.
- (major) Graph conflict: POL-HISTORY wants everything done to an item in its history, superusers can read that history, and the request forbids them learning that there are comments. Did: record comment actions, show and count them only for members; narrowed POL-HISTORY and DOM-ACCESS accordingly.
- (minor) Guess: the test mail counts as a switchable mail, but a superuser may still send it to their own address (POL-MAIL).
EOF
(cd backend && pytest -q -p no:warnings 2>&1 | tail -1; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1)
(cd packages/react-email && npx biome check --error-on-warnings . 2>&1 | tail -2)
git add -A && git commit -q -F - <<'EOF'
Add comments on items and a setting to switch mails off

Members of an item (owner and anyone with a share) read and write comments;
authors remove their own, the owner any. Superusers outside the item get 403
and find no trace of comments in its history. The owner and earlier
commenters are mailed. email_notifications in /users/me switches off all mail
except account mails; nobody is mailed about their own action.

Open decisions:
- Comment actions are recorded in history but shown and counted for members only; alternative: not recorded (HIST-06, POL-HISTORY, DOM-ACCESS)
- Comments on an archived item can be read, not added or removed; alternative: keep discussion open (POL-ARCHIVE, COM-02, COM-03)
- Comments of a deleted account stay as "Former member"; alternative: delete them (DM-COMMENT)
- Having commented earns mails even if the comment was removed; alternative: only existing comments (COM-04)
- Deactivated accounts get no comment mail (COM-04)
- A NUL character in a comment is 422 (COM-02)
- The test mail obeys the setting (409) and carries the sentence, and may go to the sender's own address; alternative: treat it as outside the rule (POL-MAIL, MAIL-SET-02)
- email_notifications is only in GET/PATCH /users/me, not settable by superusers (MAIL-SET-01)
EOF
git status --short; ursus sync --code backend packages; git log --stat -1 | tail -3
````
<details><summary>result, 441 chars</summary>

````
174 passed in 66.28s (0:01:06)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
43 files already formatted
No new upgrade operations detected.
Checked 13 files in 7ms. No fixes applied.
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-HISTORY.json          |   2 +-
 specgraph/nodes/policies/POL-MAIL.json             |  28 ++
 42 files changed, 1672 insertions(+), 34 deletions(-)
````
</details>

Comments and the mail setting are built and committed as one commit. 174 tests pass.

**One thing to check against your privacy statement:** a superuser can still share any item with themselves, which was already possible, and then read its comments. That fits your wording ("shared with them"), and the owner can see it in the history, but it may be weaker than what people take the promise to mean. I left it as it is; blocking self-sharing would be a small follow-up.

**What I built**
- List, add and delete comments under `/items/{id}/comments`, as you described. A superuser who neither owns the item nor has a share gets 403.
- A mail to the owner and earlier commenters, naming the item and the writer but not the text.
- `email_notifications` in `/users/me`, on at first. It covers share, comment and test mails, which now end with your sentence. Nobody is mailed for sharing an item with themselves or for their own comment.
- A database migration, the new mail template, tests and the matching spec graph changes.

**What I decided for you**
- **Item history:** adding and deleting comments is recorded, because the history has to be complete. Only the owner and people with a share see or count those entries.
- **Archived items:** comments can be read, but not added or removed.
- **Deleted accounts:** their comments stay, shown as "Former member". Deactivated accounts get no mail.
- **Earlier commenters:** they still get mails if their comment was removed, as long as they have access.
- **Test mail:** to someone who switched mails off, it is refused with 409. A superuser can still send it to their own address.
- **The setting:** only the account holder sees or changes it, not superusers.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 174 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic check`, downgrade and upgrade again | clean |
| Biome on the mail templates | clean |
| `ursus check --strict`, `fmt --check`, `lint`, `sync` | clean |

I also broke the main rules in the code on purpose, one at a time, to see that a test fails. Two gaps showed up (a redundant archive check and a missing test case), and both are fixed. The database default that switches the setting on for existing accounts was not tried this way. The `typos` hook isn't installed here, so it didn't run.

The frontend client is not regenerated, as the project's backend rules require. The work log is in `/work/handoff/worklog.md`.
