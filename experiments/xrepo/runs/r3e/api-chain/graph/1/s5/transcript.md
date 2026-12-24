# 1 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls . specgraph .claude/skills backend backend/app backend/tests backend/tests/*; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15761 chars</summary>

````
cfea846 Add assignees, due dates, the task list and per-user time zones
850786b Add comments on items and a switch for notification mails
0932cec Add archiving of items
951b97c Add item history and stop showing email addresses to others
8050988 Initial commit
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
    - Do not open the 
... [13261 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 13015 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: Listing the archive
    ARCH-03 [behavior]: Migration adds archived_at and is reversible
  COMMENT [feature]: Comments on items
    COM-01 [behavior]: List an item's comments
    COM-02 [behavior]: Comment on an item
    COM-03 [behavior]: Delete a comment
    COM-MAIL [behavior]: A comment mails those who take part
    COM-MIG [behavior]: Migration for comments and the mail setting
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Deleting an account records the lost access
  MAIL-SETTINGS [feature]: Mail settings
    PREF-01 [behavior]: Switch mails off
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
  TASKS [feature]: Items as tasks
    TASK-01 [behavior]: Set who is responsible and by when
    TASK-02 [behavior]: Who an item can be assigned to
    TASK-03 [behavior]: Who los
... [10515 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py; ls app/api app/api/routes app/email-templates/* app/alembic/versions; cat app/api/main.py app/api/deps.py
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/606f2b4d-c900-4526-b195-bbc74b876193/tool-results/bty8sv29f.txt

Preview (first 2KB):
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Names a person may choose. "localtime" and "Factory" are files of the time zone
# database, not zones: the former would mean wherever the server happens to be.
TIME_ZONES = frozenset(available_timezones()) - {"localtime", "Factory"}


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
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/item_comments.py; ls tests/api/routes tests/utils; cat tests/conftest.py; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 29320 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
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
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public_list(
    session: SessionDep, items: Sequence[Item], accesses: dict[uuid.UUID, ItemAccess]
) -> list[ItemPublic]:
    """
    Items without an access are dropped: their share was removed since the read.
    """
    names = crud.get_assignee_names(session=session, items=items)
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": accesses[item.id],
                "assignee_name": names.get(item.assignee_id)
                if item.assignee_id
                else None,
            },
        )
        for item in items
        if item.id in accesses
    ]


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    return to_public_list(session, [item], {item.id: access})[0]


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Send the assignment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_assigned_email(
            email_to=email_to, item_title=item_title, due_on=due_on
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item assigned email")


def notify_assignee(
    background_tasks: BackgroundTasks, item: Item, assignee: User, actor: User
) -> None:
    if settings.emails_enabled and crud.may_notify(assignee, actor_id=actor.id):
        background_tasks.add_task(
            send_item_assigned_email,
            email_to=assignee.email,
            item_title=item.title,
         
... [26820 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py | sed -n 90,500p
````
<details><summary>result, 6213 chars</summary>

````
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    email_notifications: bool
    time_zone: str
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
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
    # The owner or somebody with an edit share; crud keeps it that way
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
    # Set while the item is archived, which freezes it
    archived_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))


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


# Properties
... [3713 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py; 
````
<details><summary>result, 15625 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update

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


def public_name(user: User | None) -> str:
    """
    How a person is named to others. Never their email address.

    `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def get_assignee_names(
    *, session: Session, items: Sequence[Item]
) -> dict[uuid.UUID, str]:
    """
    Name per assignee of the items, loading them in one query.
    """
    ids = {item.assignee_id for item in items if item.assignee_id}
    users = session.exec(select(User).where(col(User.id).in_(ids))).all()
    return {user.id: public_name(user) for user in users}


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the access to others' items lost.
    """
    user_id = user.id
    # Blocks new shares for this user until the account is gone
    session.exec(select(User.id).where(User.id == user_id).with_for_update())
    # Before the shares go: items are locked before their shares everywhere
    assigned_ids = session.exec(
        update(Item)
        .where(col(Item.assig
... [13125 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/main.py app/api/deps.py; ls app/email-templates/*; cat app/email-templates/src/item_assigned.mjml; cat app/email-templates/build/item_assigned.html; cat ../hooks/* ../scripts/*lint* scripts/*; cat ../.pre-commit-config.yaml
````
<details><summary>result, 12218 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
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

... [9718 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_tasks.py | sed -n 1,200p; cat tests/api/routes/test_api_rules.py tests/utils/*.py
````
<details><summary>result, 11556 chars</summary>

````
import threading
import uuid
from collections.abc import Callable, Generator
from datetime import UTC, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemUpdate, SharePermission, User
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email

API = settings.API_V1_STR
Headers = dict[str, str]
REFUSED = "Cannot assign the item to this user"


@pytest.fixture(autouse=True)
def other_mails() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "localhost"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "a@example.com"),
    ):
        yield mock


class Person:
    def __init__(self, client: TestClient, db: Session, name: str) -> None:
        user = create_random_user(db)
        user.full_name = name
        db.add(user)
        db.commit()
        self.headers = authentication_token_from_email(
            client=client, email=user.email, db=db
        )
        db.refresh(user)
        self.id = user.id
        self.uid = str(user.id)
        self.email = user.email


class Scene:
    """Olga's items, shared with Eve (edit) and Vic (view); Sam has no share."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.olga = Person(client, db, "Olga")
        self.eve = Person(client, db, "Eve")
        self.vic = Person(client, db, "Vic")
        self.sam = Person(client, db, "Sam")
        self.item = self.new_item()

    def new_item(self, **fields: Any) -> str:
        r = self.client.post(
            f"{API}/items/",
            headers=self.olga.headers,
            json={"title": "Plan", **fields},
        )
        assert r.status_code == 200, r.text
        item = str(r.json()["id"])
        self.share(self.eve, "edit", item)
        self.share(self.vic, "view", item)
        return item

    def share(self, person: Person, permission: str, item: str | None = No
... [9056 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/tasks.py app/email-templates/item_assigned.html app/api/routes/utils.py; ursus context TASK-05 TASK-04 TASK-03 TASK-02 MANAGE-03 COM-01 ITEM-07 ITEM-04 MAIL-02
````
<details><summary>result, 1966 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/606f2b4d-c900-4526-b195-bbc74b876193/tool-results/b2ipsfoqw.txt

Preview (first 2KB):
from typing import Annotated, Any
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.routes.items import to_public_list
from app.models import Item, TaskPublic, TasksPublic, get_datetime_utc

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=TasksPublic)
def read_tasks(
    session: SessionDep,
    current_user: CurrentUser,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    The items assigned to you, earliest due first, those without a date last.

    `overdue` goes by the day in your time zone.
    """
    filters = (
        col(Item.assignee_id) == current_user.id,
        col(Item.archived_at).is_(None),
    )
    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(
            col(Item.due_on).asc().nulls_last(),
            col(Item.created_at).desc(),
            col(Item.id).desc(),
        )
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    today = get_datetime_utc().astimezone(ZoneInfo(current_user.time_zone)).date()
    tasks = [
        TaskPublic(
            **item.model_dump(),
            overdue=item.due_on is not None and item.due_on < today,
        )
        for item in to_public_list(session, items, accesses)
    ]
    return TasksPublic(data=tasks, count=count)
...
</persisted-output>
````
</details>

Reading the existing task code and the rules that will bind the three new features, before I write them into the spec graph.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ursus context TASK-05 TASK-04 TASK-03 TASK-02 MANAGE-03 > /tmp/ctx.txt; wc -c /tmp/ctx.txt; head -c 15000 /tmp/ctx.txt
````
<details><summary>result, 15019 chars</summary>

````
15584 /tmp/ctx.txt
# TASK-05 [behavior]: My tasks

GET /tasks/ returns {data, count} of the items assigned to the caller, the earliest due_on first and those without one last. Each entry is the item as elsewhere plus overdue: true when due_on is before today where the caller is.
- Equal dates are ordered newest item first. Archived items are left out of data and count.
- skip (default 0) and limit (default and at most 100) page the data; count is the number of all the caller's tasks. A larger limit and negative values get 422.

Rules: the shared ones
In: TASKS
Depends on: TASK-01, ZONE-01

# TASK-04 [behavior]: The assigned person is told by mail

When an item gets a new assignee, that person gets one mail naming the item's title and the day it is due (YYYY-MM-DD, or 'No due date'), unless POL-MAIL says they get none. Saving the same assignee again, clearing it or changing only the date sends nothing.
- The mail can be switched off. Its template source is packages/react-email/emails/item_assigned.tsx; title is user input and is HTML escaped in the body.

Rules: the shared ones, DEC-MAIL
In: TASKS
Depends on: TASK-01

# TASK-03 [behavior]: Who loses access is no longer responsible

When the assignee's share is removed (by the owner, a superuser or themselves) or changed to view, or their account is deleted, the item is assigned to nobody. due_on stays.
- The history records changed by the person who caused it, together with the change. This applies to archived items when an account is deleted.
- Deactivating an account removes no share and keeps the assignment; the name then shows as Former member.

Rules: the shared ones
In: TASKS
Depends on: TASK-01

# TASK-02 [behavior]: Who an item can be assigned to

An item can be assigned to its owner or to somebody who has it shared with edit. Anyone else is refused with 400 'Cannot assign the item to this user' and nothing changes; on POST /items/ no item is created.
- A superuser's rights do not count: without ownership or an edit share a superuser is refused too.
- A deactivated account cannot be newly assigned.
- It holds against requests arriving at once: whoever is losing the access or the account while being assigned does not end up assigned.

Rules: the shared ones
In: TASKS
Depends on: TASK-01

# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 40
... [12519 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/email-templates/item_assigned.html; cat app/api/routes/utils.py; ursus show COM-01 ITEM-07 ITEM-04 MAIL-02 COM-MAIL HIST-01 DM-EVENT PREF-01
````
<details><summary>result, 12328 chars</summary>

````
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item assigned to you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was assigned to you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role="presentation" align="center"><tbody><tr><td style="background-color:#f4f7f6;color:#1e293b;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif;margin:0;padding:32px 12px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="max-width:560px;background-color:#ffffff;border:1px solid #dce7e5;border-radius:8px;box-sizing:border-box;margin:0 auto;width:100%"><tbody><tr style="width:100%"><td><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody style="width:100%"><tr style="width:100%"><td data-id="__react-email-column" style="padding:40px 36px 32px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><hr style="width:32px;border:0;border-top:3px solid #00897b;margin:0 0 16px"/><p style="font-size:13px;line-height:20px;color:#334155;font-weight:700;letter-spacing:1px;margin:0 0 32px;text-transform:uppercase;margin-top:0
... [9828 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn "get_datetime_utc" backend/tests; grep -n "String(32)\|sa.Enum\|action" backend/app/alembic/versions/*.py | head; ls packages/react-email packages/react-email/*; cat packages/react-email/package.json packages/react-email/emails/item_assigned.tsx; ls packages/react-email/scripts 2>/dev/null; cat package.json; grep -n -i email development.md CONTRIBUTING.md backend/README.md | head -20
````
<details><summary>result, 5096 chars</summary>

````
backend/tests/api/routes/test_tasks.py:550:    with patch("app.api.routes.tasks.get_datetime_utc", return_value=now):
backend/tests/api/routes/test_item_shares.py:22:    get_datetime_utc,
backend/tests/api/routes/test_item_shares.py:291:    now = get_datetime_utc()
backend/tests/api/routes/test_items_sharing.py:19:    get_datetime_utc,
backend/tests/api/routes/test_items_sharing.py:311:    now = get_datetime_utc()
backend/tests/api/routes/test_items_sharing.py:350:    now = get_datetime_utc()
backend/tests/api/routes/test_items_sharing.py:382:    now = get_datetime_utc()
backend/app/alembic/versions/b4f1a2c9d8e7_add_itemevent_table.py:26:        sa.Column("action", sqlmodel.sql.sqltypes.AutoString(length=32), nullable=False),
packages/react-email/biome.json
packages/react-email/package.json
packages/react-email/tsconfig.json

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_assigned.tsx
item_comment.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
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
    "@types/react-dom": "^19.3.0"
  }
}
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemAssignedProps = {
  project_name: string
  item_title: string
  due_on: string
  link: string
}

export default function ItemAssigned({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  due_on = "{{ due_on }}",
  link = "{{ link }}",
}: ItemAssignedProps) {
  return (
    <Layout
      title={`${project_name} - Item assigned to you`}
      preview={`An item was assigned to you on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Head
... [2596 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import inspect
from emails.backend.smtp.backend import SMTPBackend
from emails.backend.response import SMTPResponse
print(inspect.getsource(SMTPBackend.__init__)); print(inspect.getsource(SMTPBackend.sendmail)); print(inspect.getsource(SMTPResponse))
E
ursus show ARCH-01 HIST-02 DATA-02 POL-DAYS --checks
````
<details><summary>result, 6388 chars</summary>

````
    def __init__(self, ssl: bool = False, fail_silently: bool = True,
                 mail_options: list[str] | None = None, **kwargs: Any) -> None:

        self.smtp_cls = self.connection_ssl_cls if ssl else self.connection_cls

        self.ssl = ssl
        self.tls = kwargs.get('tls')
        if self.ssl and self.tls:
            raise ValueError(
                "ssl/tls are mutually exclusive, so only set "
                "one of those settings to True.")

        kwargs.setdefault('timeout', self.DEFAULT_SOCKET_TIMEOUT)
        kwargs.setdefault('local_hostname', DNS_NAME.get_fqdn())
        kwargs['port'] = int(kwargs.get('port', 0))  # Issue #85

        self.smtp_cls_kwargs = kwargs

        self.host: str | None = kwargs.get('host')
        self.port: int = kwargs['port']  # always set as int two lines above
        self.fail_silently = fail_silently
        self.mail_options = mail_options or []

        self._client: SMTPClientWithResponse | None = None

    def sendmail(self, from_addr: str, to_addrs: str | list[str],
                 msg: Any, mail_options: list[str] | None = None,
                 rcpt_options: list[str] | None = None) -> SMTPResponse | None:

        if not to_addrs:
            return None

        if not isinstance(to_addrs, (list, tuple)):
            to_addrs = [to_addrs, ]

        send = self.retry_on_disconnect(self._send)

        response = send(from_addr=from_addr,
                        to_addrs=to_addrs,
                        msg=msg.as_bytes(),
                        mail_options=mail_options or self.mail_options,
                        rcpt_options=rcpt_options)

        if response and not self.fail_silently:
            response.raise_if_needed()

        return response

class SMTPResponse(Response):

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:

        super(SMTPResponse, self).__init__(exception=exception, backend=backend)

        self.responses: list[list] = []

        self.esmtp_opts: list[str] | None = None
        self.rcpt_options: list[str] | None = None

        self.status_code: int | None = None
        self.status_text: bytes | None = None
        self.last_command: str | None = None
        self.refused_recipients: dict[str, tuple[int, bytes]] = {}

    def set_status(self, command: str, code: int, text: bytes, **kwargs: Any) -> None:
        self.responses.append([command, code, text, kwargs])
        self.status_code = code
        self.
... [3888 more characters]
````
</details>

**14. Bash** 
````
set -e
ursus new feature OVERVIEW --parent APP --title "Where people stand" --text "People see in numbers where they stand, and are reminded every morning of what is due. Backend only (backend/); all paths are below /api/v1."
ursus new feature HANDOVER --parent APP --title "Handing over an item" --text "An item can be given to somebody else, who then owns it. Backend only (backend/); all paths are below /api/v1."

ursus new behavior OVER-01 --parent OVERVIEW --title "The overview counts" \
 --text "GET /overview/ answers exactly {items, overdue, due_this_week, new_comments}, all numbers about the caller. items: the items that belong to the caller or are shared with them, each once. overdue: items assigned to the caller whose due_on is before today. due_this_week: items assigned to the caller that are due today or on one of the six days after. new_comments: comments that others wrote in the last seven days on items the caller can read the comments of." \
 --constraint "A superuser's rights count for none of the numbers: items and new_comments cover only what belongs to or is shared with the caller." \
 --constraint "The last seven days are today and the six days before, by the day in the caller's time_zone, not the last 168 hours." \
 --constraint "A comment by a deleted account counts as written by somebody else." \
 --constraint "Archived items count in none of the numbers, and neither do their comments." \
 --link depends_on:TASK-01 --link depends_on:ZONE-01 --link depends_on:DM-SHARE --link depends_on:DM-COMMENT \
 --verification "cd backend && pytest tests/api/routes/test_overview.py" \
 --assert "items counts own and shared once each, not strangers' items, also for a superuser" \
 --assert "overdue and due_this_week count only the caller's assigned items; yesterday, today, day 6 and day 7" \
 --assert "days follow the caller's time zone" \
 --assert "new_comments leaves out own comments, counts those of deleted accounts, starts at the seventh day's midnight, and nothing from items the caller cannot read, superusers included" \
 --assert "archived items and their comments count nowhere"

ursus new behavior REMIND-01 --parent OVERVIEW --title "The morning reminder" \
 --text "When a superuser calls POST /overview/reminders (the scheduler does every morning), everyone who has items assigned that are overdue or due today gets one mail that lists the title and due day (YYYY-MM-DD) of each, earliest due first. The answer is 200 {sent: number of mails}. Others get 403." \
 --constraint "Overdue and today go by the day in the recipient's time_zone. Archived items are not listed. Deactivated accounts and people who switched mails off get none and are not counted; the calling superuser gets theirs like everybody, since a reminder is not about something somebody did." \
 --constraint "The mails are sent before the answer, not in the background, because the answer counts them: sent holds only those the mail server accepted. A mail that fails to render o
... [4176 more characters]
````
<details><summary>result, 10644 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/REMIND-01.json
created nodes/behaviors/HAND-01.json
created nodes/behaviors/HAND-02.json
edited
edited
edited
edited
linked
Changed: DOM-ACCESS, DEC-MAIL, POL-HISTORY, DM-EVENT, OVERVIEW, HANDOVER, OVER-01, REMIND-01, HAND-01, HAND-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Deleting an account records the lost access	via DM-EVENT
ARCH-02	Listing the archive	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 35 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds 11 nodes
POL-HISTORY	The history is complete	binds 48 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
ok: 0 error(s), 0 warning(s)
# DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently

Mails that tell people what others did (share, comment, assignment, handing over) are scheduled with FastAPI BackgroundTasks after the change is committed, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch it there (`app.api.routes.item_shares.send_email`, `app.api.routes.item_comments.send_email`, `app.api.routes.items.send_email`). Tests of sharing, commenting and assigning must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
--- links out:
constrains	COMMENT	Comments on items
constrains	HAND-02	The new owner is told by mail
constrains	SHARE-MAIL	Share notification email
constrains	TASK-04	The assigned person is told by mail
--- linked from:
# OVER-01 [behavior]: The overview counts

GET /overview/ answers exactly {items, overdue, due_this_week, new_comments}, all numbers about the caller. items: the items that belong to the caller or are shared with them, each once. overdue: items assigned to the caller whose due_on is before today. due_this_week: items assigned to the caller that are due today or on one of the s
... [8144 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; cat ui/Callout.tsx ui/Layout.tsx emails/item_shared.tsx; which bun; cd ..; cd ..; bun run email:export 2>&1 | tail -20; git status --short
````
<details><summary>result, 6505 chars</summary>

````
import { Section, Text } from "@react-email/components"

type CalloutProps = React.PropsWithChildren

export const Callout = ({ children }: CalloutProps) => (
  <Section style={calloutStyle}>{children}</Section>
)

type DetailProps = { label: string; value: string }

export const Detail = ({ label, value }: DetailProps) => (
  <Text style={detailStyle}>
    <span style={labelStyle}>{label}</span>
    <br />
    <span style={valueStyle}>{value}</span>
  </Text>
)

const calloutStyle = {
  backgroundColor: "#f2f8f7",
  borderLeft: "3px solid #00897b",
  margin: "24px 0 28px",
  padding: "6px 18px",
}

const detailStyle = {
  margin: "12px 0",
}

const labelStyle = {
  color: "#64748b",
  fontSize: "11px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "16px",
  textTransform: "uppercase" as const,
}

const valueStyle = {
  color: "#1e293b",
  fontFamily: 'Consolas, "Courier New", monospace',
  fontSize: "14px",
  fontWeight: "700",
  lineHeight: "22px",
  wordBreak: "break-all" as const,
}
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
  // Set for every mail that people can switch off
  switchable?: boolean
}

export const Layout = ({
  project_name,
  title,
  preview,
  switchable,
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
                {switchable ? (
                  <Text style={footerStyle}>
                    You can switch these mails off in your settings.
                  </Text>
                ) : null}
              </Section>
            </Column>
          
... [4005 more characters]
````
</details>

The email export reproduces the checked-in templates exactly, so I can generate the two new mails the normal way. Writing the code now.


**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, '    comment_deleted = "comment_deleted"\n', '    comment_deleted = "comment_deleted"\n    transferred = "transferred"\n')
sub(m, "# Generic message\n", """class Overview(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Generic message
""")

c = "backend/app/crud.py"
sub(c, "from datetime import date\n", "from datetime import date, datetime\n") if False else None
sub(c, "from typing import Any\n", "from typing import Any\nfrom zoneinfo import ZoneInfo\n")
sub(c, "from collections.abc import Sequence\n", "from collections.abc import Sequence\nfrom datetime import date, datetime\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\n", "from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\n")
sub(c, "from sqlmodel import Session, col, delete, or_, select, update\n", "from sqlmodel import Session, col, delete, exists, or_, select, update\n")
sub(c, '''def get_assignee_names(''', '''def local_day(moment: datetime, user: User) -> date:
    """
    The day it is at `moment` where the person is.
    """
    return moment.astimezone(ZoneInfo(user.time_zone)).date()


def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Condition on Item: the user has a share on it.
    """
    return exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == user_id,
    )


def get_assignee_names(''')

sub(c, '''def _lock_unarchived_item(session: Session, item_id: uuid.UUID) -> None:
    item = session.get(Item, item_id)
    if item:
        _lock_item(session, item)
        ensure_not_archived(item)
''', '''def _lock_unarchived_item(session: Session, item_id: uuid.UUID) -> Item | None:
    item = session.get(Item, item_id)
    if item:
        _lock_item(session, item)
        ensure_not_archived(item)
    return item
''')

sub(c, '''    _lock_unarchived_item(session, item_id)
    insert_statement = (''', '''    item = _lock_unarchived_item(session, item_id)
    # The item may have been handed to this user since the caller looked
    if item and item.owner_id == user_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )
    insert_statement = (''')

sub(c, '''def may_notify(recipient: User, *, actor_id: uuid.UUID) -> bool:''', '''def may_notify(recipient: User, *, actor_id: uuid.UUID | None) -> bool:''')
sub(c, '''    Whether the person gets a mail about something that `actor_id` did.
''', '''    Whether the person gets a mail about something that `actor_id` did, or,
    with None, abo
... [14709 more characters]
````
<details><summary>result, 1681 chars</summary>

````
0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/tasks.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_api_rules.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/item_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/REMIND-01.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
{% for item in items %}<p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">Item</span><br/><span style="color:#1e
{% endfor %}</td></tr></tbody></table><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Sign in to your dashboard to see them:</p><a href="{{ link }}" style="line-height:20px;text-decoration:none;display:inline-block;m
2 files reformatted, 21 files left unchanged
All checks passed!
Success: no issues found in 23 source files
All checks passed!
````
</details>

Lint and types are clean. Now the tests for the three areas.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 530,580p tests/api/routes/test_tasks.py; grep -n "def \|threading" tests/api/routes/test_tasks.py | sed -n 20,80p; grep -n SMTP ../.env
````
<details><summary>result, 3458 chars</summary>

````
        (9, "Pacific/Honolulu", "2026-03-09", False),
        (9, "UTC", "2026-03-09", True),
        (9, "UTC", "2026-03-10", False),
        (9, "UTC", None, False),
    ],
)
def test_overdue_goes_by_the_callers_day(
    client: TestClient,
    db: Session,
    hour: int,
    zone: str,
    due: str | None,
    overdue: bool,
) -> None:
    s = Scene(client, db)
    s.put(s.olga, due_on=due, assignee_id=s.eve.uid)
    client.patch(
        f"{API}/users/me", headers=s.eve.headers, json={"time_zone": zone}
    ).raise_for_status()
    now = datetime(2026, 3, 10, hour, tzinfo=UTC)
    with patch("app.api.routes.tasks.get_datetime_utc", return_value=now):
        [task] = tasks(client, s.eve)["data"]
    assert task["overdue"] is overdue
    assert task["due_on"] == due


# Time zone


def test_time_zone_setting(client: TestClient, db: Session) -> None:
    person = Person(client, db, "Tia")
    other = Person(client, db, "Oto")
    url = f"{API}/users/me"
    assert client.get(url, headers=person.headers).json()["time_zone"] == "UTC"
    r = client.patch(
        url, headers=person.headers, json={"time_zone": "Pacific/Auckland"}
    )
    assert (r.status_code, r.json()["time_zone"]) == (200, "Pacific/Auckland")
    for bad in ("Mars/Olympus", "pacific/auckland", "", "localtime", "Factory", None):
        r = client.patch(url, headers=person.headers, json={"time_zone": bad})
        assert r.status_code == 422, bad
    # Saving something else leaves it
    client.patch(url, headers=person.headers, json={"full_name": "T"})
    me = client.get(url, headers=person.headers).json()
    assert me["time_zone"] == "Pacific/Auckland"
    assert client.get(url, headers=other.headers).json()["time_zone"] == "UTC"


def test_existing_accounts_are_in_utc(db: Session) -> None:
    """A row written without the column, as those before the migration were."""
    user_id = uuid.uuid4()
243:def test_archived_item_is_frozen(client: TestClient, db: Session) -> None:
256:def unshare_by_owner(s: Scene) -> None:
261:def unshare_self(s: Scene) -> None:
266:def downgrade(s: Scene) -> None:
270:def delete_own_account(s: Scene) -> None:
283:def test_losing_access_unassigns(
299:def test_other_items_and_people_keep_their_assignment(
314:def test_superuser_deleting_an_account_unassigns_also_archived_items(
326:def test_deactivating_keeps_the_assignment(client: TestClient, db: Session) -> None:
334:def race(first: Callable[[Session], None], item: str, user_id: uuid.UUID) -> int:
341:  
... [958 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 334,398p tests/api/routes/test_tasks.py
````
<details><summary>result, 2088 chars</summary>

````
def race(first: Callable[[Session], None], item: str, user_id: uuid.UUID) -> int:
    """
    Assign the item while `first` has made its change but not yet committed it.
    Return the status of the refusal, 0 if the assignment went through.
    """
    result: list[int] = []

    def assign() -> None:
        with Session(engine) as session:
            db_item = session.get_one(Item, uuid.UUID(item))
            try:
                crud.update_item(
                    session=session,
                    db_item=db_item,
                    item_in=ItemUpdate(assignee_id=user_id),
                    actor_id=db_item.owner_id,
                )
                result.append(0)
            except HTTPException as e:
                result.append(e.status_code)

    thread = threading.Thread(target=assign)
    with Session(engine) as session:
        commit = session.commit
        # Keeps the transaction of `first` open
        session.commit = session.flush  # type: ignore[method-assign]
        first(session)
        thread.start()
        thread.join(timeout=1)
        commit()
    thread.join(timeout=10)
    return result[0]


@pytest.mark.parametrize("what", ["unshare", "downgrade", "delete"])
def test_assigning_while_access_goes_is_refused(
    client: TestClient, db: Session, what: str
) -> None:
    s = Scene(client, db)
    item_id = uuid.UUID(s.item)

    def lose(session: Session) -> None:
        if what == "unshare":
            crud.remove_item_share(
                session=session, item_id=item_id, user_id=s.eve.id, actor_id=s.olga.id
            )
        elif what == "downgrade":
            crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=s.eve.id,
                permission=SharePermission.view,
                actor_id=s.olga.id,
            )
        else:
            user = session.get_one(User, s.eve.id)
            crud.delete_user(session=session, user=user, actor_id=user.id)

    assert race(lose, s.item, s.eve.id) == 400
    assert s.assignee() is None


# Mail
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/utils/person.py <<'EOF'
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from tests.utils.user import authentication_token_from_email, create_random_user


class Person:
    def __init__(
        self, client: TestClient, db: Session, name: str, time_zone: str = "UTC"
    ) -> None:
        user = create_random_user(db)
        user.full_name = name
        user.time_zone = time_zone
        db.add(user)
        db.commit()
        self.headers = authentication_token_from_email(
            client=client, email=user.email, db=db
        )
        db.refresh(user)
        self.id: uuid.UUID = user.id
        self.email: str = user.email
EOF
cat > tests/api/routes/test_overview.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemCreate,
    ItemShare,
    SharePermission,
    get_datetime_utc,
)
from tests.utils.person import Person

API = settings.API_V1_STR
NOW = datetime(2026, 3, 10, 9, tzinfo=UTC)


@pytest.fixture(autouse=True)
def now() -> Generator[None]:
    with patch("app.api.routes.overview.get_datetime_utc", return_value=NOW):
        yield


def make_item(
    db: Session,
    owner: Person,
    *,
    due_on: str | None = None,
    assignee: Person | None = None,
    share_with: Person | None = None,
    archived: bool = False,
) -> uuid.UUID:
    item = Item.model_validate(
        ItemCreate(
            title="t",
            due_on=date.fromisoformat(due_on) if due_on else None,
        ),
        update={"owner_id": owner.id},
    )
    item.assignee_id = assignee.id if assignee else None
    item.archived_at = get_datetime_utc() if archived else None
    db.add(item)
    db.commit()
    if share_with:
        share(db, item.id, share_with)
    return item.id


def share(db: Session, item_id: uuid.UUID, person: Person) -> None:
    db.add(
        ItemShare(item_id=item_id, user_id=person.id, permission=SharePermission.edit)
    )
    db.commit()


def comment(
    db: Session, item_id: uuid.UUID, author: Person | None, at: datetime = NOW
) -> None:
    author_id = author.id if author else None
    db.add(ItemComment(item_id=item_id, author_id=author_id, text="x", created_at=at))
    db.commit()


def overview(client: TestClient, headers: dict[str, str]) -> dict[str, int]:
    r = client.get(f"{API}/overview/", headers=headers)
    assert r.status_code == 200, r.text
    return dict(r.json())


def test_items_are_own_and_shared_once(client: TestClient, db: Session) -> None:
    me, other = Person(client, db, "Me"), Person(client, db, "Other")
    empty = {"items": 0, "overdue": 0, "due_this_week": 0, "new_comments": 0}
    make_item(db, other)
 
... [21503 more characters]
````
<details><summary>result, 548 chars</summary>

````
2 files reformatted, 2 files left unchanged
All checks passed!
Command did not complete within its 120s timeout and was moved to the background (ID: bz2kw5svh). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/606f2b4d-c900-4526-b195-bbc74b876193/tasks/bz2kw5svh.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**20. Bash** 
````
sleep 45; cat /tmp/claude-0/-work-full-stack-fastapi-template/606f2b4d-c900-4526-b195-bbc74b876193/tasks/bz2kw5svh.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,now()-query_start,left(query,200) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
````
<details><summary>result, 2150 chars</summary>

````
2 files reformatted, 2 files left unchanged
All checks passed!
tests/api/routes/test_tasks.py: 36 warnings
tests/api/routes/test_transfer.py: 14 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_comments.py: 19 warnings
tests/api/routes/test_item_archive.py: 15 warnings
tests/api/routes/test_item_history.py: 11 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_overview.py: 9 warnings
tests/api/routes/test_reminders.py: 8 warnings
tests/api/routes/test_tasks.py: 41 warnings
tests/api/routes/test_transfer.py: 10 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_every_changing_address_of_an_item_is_known_to_be_frozen
FAILED tests/api/routes/test_item_history.py::test_every_changing_address_is_accounted_for
FAILED tests/api/routes/test_reminders.py::test_today_is_the_recipients - ass...
FAILED tests/api/routes/test_reminders.py::test_an_undelivered_mail_is_reported_by_send_email
4 failed, 227 passed, 379 warnings in 154.58s (0:02:34)

[exited with code 0]
 pid | state | wait_event_type | wait_event | ?column? | left 
-----+-------+-----------------+------------+----------+------
(0 rows)
````
</details>

The two "every changing address" tests are doing their job: they need to know about `transfer`. Checking them and the two reminder failures.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -B25 -A30 "def test_every_changing_address" tests/api/routes/test_item_archive.py tests/api/routes/test_item_history.py; pytest -q tests/api/routes/test_reminders.py -p no:warnings 2>&1 | grep -E "^E|assert|^>" | head -30
````
<details><summary>result, 10037 chars</summary>

````
tests/api/routes/test_item_archive.py-240-        r = client.request(method, url, headers=owner, json=body)
tests/api/routes/test_item_archive.py-241-        assert r.status_code == 404, (method, url)
tests/api/routes/test_item_archive.py-242-
tests/api/routes/test_item_archive.py-243-    for method, url, body in changes(item, editor, other):
tests/api/routes/test_item_archive.py-244-        for headers in (owner, superuser_token_headers):
tests/api/routes/test_item_archive.py-245-            r = client.request(method, url, headers=headers, json=body)
tests/api/routes/test_item_archive.py-246-            assert r.status_code == 409, (method, url)
tests/api/routes/test_item_archive.py-247-            assert r.json() == {"detail": "Item is archived"}
tests/api/routes/test_item_archive.py-248-    # Editors may edit and leave, but not now
tests/api/routes/test_item_archive.py-249-    url = f"{API}/items/{item}"
tests/api/routes/test_item_archive.py-250-    r = client.put(url, headers=editor_h, json={"title": "b"})
tests/api/routes/test_item_archive.py-251-    assert r.status_code == 409
tests/api/routes/test_item_archive.py-252-    r = client.delete(f"{url}/shares/{editor.id}", headers=editor_h)
tests/api/routes/test_item_archive.py-253-    assert r.status_code == 409
tests/api/routes/test_item_archive.py-254-
tests/api/routes/test_item_archive.py-255-    db.expire_all()
tests/api/routes/test_item_archive.py-256-    stored = db.get_one(Item, uuid.UUID(item))
tests/api/routes/test_item_archive.py-257-    assert stored.title == "a"
tests/api/routes/test_item_archive.py-258-    assert db.get_one(ItemShare, (stored.id, editor.id)).permission == "edit"
tests/api/routes/test_item_archive.py-259-    assert db.get(ItemShare, (stored.id, other.id)) is None
tests/api/routes/test_item_archive.py-260-    assert stored_actions(db, item) == ["created", "shared", "shared", "archived"]
tests/api/routes/test_item_archive.py-261-
tests/api/routes/test_item_archive.py-262-    assert client.delete(url, headers=owner).status_code == 200
tests/api/routes/test_item_archive.py-263-
tests/api/routes/test_item_archive.py-264-
tests/api/routes/test_item_archive.py:265:def test_every_changing_address_of_an_item_is_known_to_be_frozen() -> None:
tests/api/routes/test_item_archive.py-266-    changing = {
tests/api/routes/test_item_archive.py-267-        f"{method.upper()} {path.removeprefix(API)}"
tests/api/routes/test_item_archive.py-268-        for path, operations in app.openapi()["paths
... [7537 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A22 "def changes" tests/api/routes/test_item_archive.py
python - <<'E'
from pathlib import Path
def sub(f,a,b):
    p=Path("tests/api/routes/"+f);s=p.read_text();assert s.count(a)==1,(f,a);p.write_text(s.replace(a,b))
sub("test_reminders.py",'"Pacific/Kiritimati")\n','"Pacific/Auckland")\n')
sub("test_reminders.py","# At 11:00 UTC it is the 11th at UTC+14","# At 12:00 UTC it is the 11th in Auckland")
sub("test_reminders.py","hour=11)","hour=12)")
sub("test_reminders.py",'subject="s") is False','subject="s", html_content="x") is False')
sub("test_item_archive.py",'        "POST /items/{id}/shares",\n        "DELETE /items/{id}/shares/{user_id}",\n        # refused','        "POST /items/{id}/shares",\n        "DELETE /items/{id}/shares/{user_id}",\n        "POST /items/{id}/transfer",\n        # refused')
sub("test_item_history.py",'        "DELETE /items/{id}/comments/{comment_id}",\n        # the history','        "DELETE /items/{id}/comments/{comment_id}",\n        "POST /items/{id}/transfer",\n        # the history')
E
````
<details><summary>result, 1069 chars</summary>

````
208:def changes(item: str, recipient: User, other: User) -> list[Change]:
209-    url = f"{API}/items/{item}"
210-    return [
211-        ("PUT", url, {"title": "b"}),
212-        ("PUT", url, {}),
213-        ("POST", f"{url}/shares", {"email": other.email, "permission": "view"}),
214-        ("POST", f"{url}/shares", {"email": recipient.email, "permission": "view"}),
215-        ("POST", f"{url}/shares", {"email": "no@example.com", "permission": "view"}),
216-        ("DELETE", f"{url}/shares/{recipient.id}", None),
217-        ("DELETE", f"{url}/shares/{uuid.uuid4()}", None),
218-    ]
219-
220-
221-def test_archived_item_is_frozen(
222-    client: TestClient, db: Session, superuser_token_headers: Headers
223-) -> None:
224-    _, owner = person(client, db, "Olga")
225-    editor, editor_h = person(client, db, "Ed")
226-    other, _ = person(client, db, "Carl")
227-    item = new_item(client, owner)
228-    share(client, owner, item, editor, "edit")
229-    viewer, viewer_h = person(client, db, "Vera")
230-    _, stranger = person(client, db, "Sam")
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'E'
from pathlib import Path
p=Path("tests/api/routes/test_item_archive.py");s=p.read_text()
a='        ("DELETE", f"{url}/shares/{uuid.uuid4()}", None),\n'
assert s.count(a)==1
p.write_text(s.replace(a,a+'        ("POST", f"{url}/transfer", {"email": other.email}),\n        ("POST", f"{url}/transfer", {"email": "no@example.com"}),\n'))
E
ruff format tests >/dev/null; ruff check app tests; git diff --stat; pytest -q -p no:warnings 2>&1 | tail -8
````
<details><summary>result, 1319 chars</summary>

````
All checks passed!
 backend/app/api/main.py                       |   2 +
 backend/app/api/routes/items.py               |  71 ++++++++++++++++--
 backend/app/api/routes/tasks.py               |   3 +-
 backend/app/crud.py                           | 101 ++++++++++++++++++++++++--
 backend/app/models.py                         |  16 ++++
 backend/app/utils.py                          |  48 +++++++++++-
 backend/tests/api/routes/test_api_rules.py    |   7 +-
 backend/tests/api/routes/test_item_archive.py |   3 +
 backend/tests/api/routes/test_item_history.py |   1 +
 specgraph/graph.json                          |  30 ++++++++
 specgraph/nodes/data-models/DM-EVENT.json     |   2 +-
 specgraph/nodes/decisions/DEC-MAIL.json       |   5 +-
 specgraph/nodes/domain/DOM-ACCESS.json        |   2 +-
 specgraph/nodes/features/APP.json             |   4 +-
 specgraph/nodes/policies/POL-HISTORY.json     |   2 +-
 15 files changed, 275 insertions(+), 22 deletions(-)
........................................................................ [ 31%]
........................................................................ [ 62%]
........................................................................ [ 93%]
...............                                                          [100%]
231 passed in 153.76s (0:02:33)
````
</details>

All 231 pass. Next, I'll check that the new tests actually catch breakage by mutating each stated property and confirming that a test fails.


**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'E'
from pathlib import Path
p=Path("tests/api/routes/test_transfer.py");s=p.read_text()
def sub(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
sub("import uuid\nfrom collections.abc import Callable, Generator\n","import uuid\nfrom collections.abc import Callable, Generator\nfrom datetime import date\n")
sub("            assignee_id=self.olga.id,\n","            assignee_id=self.olga.id,\n            due_on=date(2030, 1, 2),\n")
sub('    assert s.events() == [("transferred", s.olga.id)]\n','    assert s.events() == [("transferred", s.olga.id)]\n    assert body["due_on"] == "2030-01-02"\n')
p.write_text(s)
E
cat > /tmp/mutate.py <<'EOF'
import subprocess
from pathlib import Path
O, C, I = "app/api/routes/overview.py", "app/crud.py", "app/api/routes/items.py"
T = "tests/api/routes/test_"
M = [
 ("shared items", O, "        crud.is_shared_with(current_user.id),\n", "", "overview"),
 ("archived in numbers", O, "where(is_current, *filters)", "where(*filters)", "overview"),
 ("superuser rights", O, "        col(Item.owner_id) == current_user.id,\n        crud", "        col(Item.owner_id) == current_user.id if not current_user.is_superuser else col(Item.id).is_not(None),\n        crud", "overview"),
 ("my assignment", O, "    is_assigned = col(Item.assignee_id) == current_user.id", "    is_assigned = col(Item.assignee_id).is_not(None)", "overview"),
 ("overdue bound", O, "col(Item.due_on) < today)", "col(Item.due_on) <= today)", "overview"),
 ("week bound", O, "between(today, today + timedelta(days=6))", "between(today, today + timedelta(days=7))", "overview"),
 ("comment window", O, "today - timedelta(days=6)", "today - timedelta(days=7)", "overview"),
 ("comment zone", O, "time(), ZoneInfo(current_user.time_zone)", "time(), ZoneInfo('UTC')", "overview"),
 ("day zone", C, "moment.astimezone(ZoneInfo(user.time_zone)).date()", "moment.date()", "overview"),
 ("own comments", O, "            col(ItemComment.author_id).is_distinct_from(current_user.id),\n", "", "overview"),
 ("deleted author", O, "col(ItemComment.author_id).is_distinct_from(current_user.id)", "col(ItemComment.author_id) != current_user.id", "overview"),
 ("archived comments", O, "            is_current,\n            is_mine", "            is_mine", "overview"),
 ("superuser only", O, "    dependencies=[Depends(get_current_active_superuser)],\n", "", "reminders"),
 ("archived reminded", O, "col(Item.archived_at).is_(None), col(Item.due_on)", "col(Item.due_on)", "reminders"),
 ("tomorrow reminded", O, "item.due_on <= crud.local_day(now, user)", "item.due_on <= latest_day", "reminders"),
 ("utc+ day", O, "latest_day = now.date() + timedelta(days=1)", "latest_day = now.date()", "reminders"),
 ("order", O, "            col(Item.due_on), col(Item.created_at).desc()", "            col(Item.created_at), col(Item.due_on)", "reminders"),
 ("switched off", O, "            and crud.may_notify(user, actor_id=None)\n", "", "reminders
... [2486 more characters]
````
<details><summary>result, 1719 chars</summary>

````
shared items caught
archived in numbers caught
superuser rights caught
my assignment caught
overdue bound caught
week bound caught
comment window caught
comment zone caught
day zone caught
own comments caught
deleted author caught
archived comments caught
superuser only caught
archived reminded caught
tomorrow reminded caught
utc+ day caught
Traceback (most recent call last):
  File "/tmp/mutate.py", line 49, in <module>
    p = Path(f); s = p.read_text(); assert s.count(a) == 1, (name, s.count(a))
                                           ^^^^^^^^^^^^^^^
AssertionError: ('order', 0)
 M app/api/main.py
 M app/api/routes/items.py
 M app/api/routes/tasks.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_api_rules.py
 M tests/api/routes/test_item_archive.py
 M tests/api/routes/test_item_history.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
?? app/api/routes/overview.py
?? app/email-templates/item_reminder.html
?? app/email-templates/item_transferred.html
?? tests/api/routes/test_overview.py
?? tests/api/routes/test_reminders.py
?? tests/api/routes/test_transfer.py
?? tests/utils/person.py
?? ../packages/react-email/emails/item_reminder.tsx
?? ../packages/react-email/emails/item_transferred.tsx
?? ../specgraph/nodes/behaviors/HAND-01.json
?? ../specgraph/nodes/behaviors/HAND-02.json
?? ../specgraph/nodes/behaviors/OVER-01.json
?? ../specgraph/nodes/behaviors/REMIND-01.json
?? ../specgraph/nodes/features/HANDOVER.json
?? ../specgraph/nodes/features/OVERVIEW.json
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A3 "order_by" app/api/routes/overview.py; python - <<'E'
s=open('/tmp/mutate.py').read()
a=s.index(' ("order"'); b=s.index(' ("switched off"')
s=s[:a]+''' ("order", O, "col(Item.due_on), col(Item.created_at).desc()", "col(Item.created_at), col(Item.due_on)", "reminders"),\n'''+s[b:]
s=s.replace("for name, f, a, b, t in M:", "for name, f, a, b, t in M[[m[0] for m in M].index('order'):]:")
open('/tmp/mutate.py','w').write(s)
E
timeout 590 python /tmp/mutate.py; git status --short app | wc -l
````
<details><summary>result, 746 chars</summary>

````
110:        .order_by(col(Item.due_on), col(Item.created_at).desc(), col(Item.id).desc())
111-    ).all()
112-    due: dict[uuid.UUID, list[tuple[str, date]]] = {}
113-    addresses: dict[uuid.UUID, str] = {}
order caught
switched off caught
refused counted caught
raising stops caught
send_email result caught
escape titles caught
new owner share caught
previous edit caught
event caught
403 caught
archived order caught
inactive caught
share recheck caught
former owner recheck caught
Traceback (most recent call last):
  File "/tmp/mutate.py", line 49, in <module>
    p = Path(f); s = p.read_text(); assert s.count(a) == 1, (name, s.count(a))
                                           ^^^^^^^^^^^^^^^
AssertionError: ('mail may_notify', 0)
9
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -B1 -A3 "may_notify" app/api/routes/items.py; python - <<'E'
s=open('/tmp/mutate.py').read()
a=s.index(' ("mail may_notify"'); b=s.index(' ("mail from whom"')
s=s[:a]+''' ("mail may_notify", I, "crud.may_notify(\\n        new_owner, actor_id=current_user.id\\n    )", "True", "transfer"),\n'''+s[b:]
s=s.replace("M.index","").replace("[[m[0] for m in M].index('order'):]","[[m[0] for m in M].index('mail may_notify'):]")
open('/tmp/mutate.py','w').write(s)
E
````
<details><summary>result, 448 chars</summary>

````
87-) -> None:
88:    if settings.emails_enabled and crud.may_notify(assignee, actor_id=actor.id):
89-        background_tasks.add_task(
90-            send_item_assigned_email,
91-            email_to=assignee.email,
--
313-    )
314:    if settings.emails_enabled and crud.may_notify(new_owner, actor_id=current_user.id):
315-        background_tasks.add_task(
316-            send_item_transferred_email,
317-            email_to=new_owner.email,
````
</details>

**27. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/ ("mail may_notify", I, .*$/ ("mail may_notify", I, "crud.may_notify(new_owner, actor_id=current_user.id)", "True", "transfer"),/' /tmp/mutate.py; timeout 590 python /tmp/mutate.py; git diff --stat -- app | tail -1
````
<details><summary>result, 117 chars</summary>

````
mail may_notify caught
mail from whom caught
mail swallow caught
 6 files changed, 226 insertions(+), 15 deletions(-)
````
</details>

**28. Bash** 
````
cd /work/full-stack-fastapi-template/backend; bash scripts/lint.sh 2>&1 | tail -8; pytest -q -p no:warnings 2>&1 | tail -3; cd ..; ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD | head -20; ursus context OVER-01 REMIND-01 HAND-01 HAND-02 --checks | grep -E "^cd|pytest" ; ls .git/hooks | grep -v sample; which typos; mkdir -p /work/handoff; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 2214 chars</summary>

````
Exit code 1
+ mypy app
Success: no issues found in 23 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
23 files already formatted
........................................................................ [ 93%]
...............                                                          [100%]
231 passed in 180.87s (0:03:00)
ok: 0 error(s), 0 warning(s)
fmt=0
Changed: DOM-ACCESS, DEC-MAIL, POL-HISTORY, DM-EVENT, OVERVIEW, HANDOVER, OVER-01, REMIND-01, HAND-01, HAND-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Deleting an account records the lost access	via DM-EVENT
ARCH-02	Listing the archive	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 35 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds 11 nodes
POL-HISTORY	The history is complete	binds 48 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd backend && pytest tests/api/routes/test_overview.py
cd backend && pytest tests/api/routes/test_reminders.py
cd backend && pytest tests/api/routes/test_transfer.py
cd backend && pytest tests/api/routes/test_transfer.py -k mail
cd backend && pytest tests/api/routes/test_names.py  # POL-NAMES
cd backend && pytest tests/api/routes/test_api_rules.py  # POL-NEW-API
cd backend && pytest tests/api/routes/test_item_history.py  # POL-HISTORY
cd backend && pytest tests/api/routes/test_item_archive.py -k owner_only  # POL-OWNER
cd backend && pytest tests/api/routes/test_item_archive.py  # POL-ARCHIVE
cd backend && pytest tests/api/routes/test_comments.py -k superuser  # POL-COMMENT-PRIVACY
cd backend && pytest tests/api/routes/test_mail_settings.py  # POL-MAIL
cd backend && pytest tests/api/routes/test_tasks.py -k 'overdue or time_zone'  # POL-DAYS
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
````
</details>

**29. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, repository) Reminders must count mails sent and survive a bad address. `send_email` in app/utils.py only logs SMTP failures (the `emails` library fails silently), so a refused mail looked like a sent one. Wanted: a result to act on. Changed `send_email` to return whether the server accepted the mail; existing callers ignore it.
- (minor, guess) "Comments ... in the last seven days": rolling 168 hours or calendar days? POL-DAYS does not quite settle it. Chose today and the six days before in the caller's time zone (OVER-01).
- (minor, guess) "The new owner is told ... from whom": previous owner or whoever did the handing over (differs for superusers). Chose the previous owner (HAND-02).
- (minor, tooling) The full test run takes 2.5 to 3 minutes, over the shell tool's default 2 minute limit; the first run was moved to the background. Reran with a longer limit.
EOF
cd /work/full-stack-fastapi-template && git add -A && git status --short && git commit -q -F - <<'EOF'
Add the overview, morning reminders and handing over items

- GET /overview/ counts items, overdue and due this week, and new comments
- POST /overview/reminders (superuser) mails everyone their due items
- POST /items/{id}/transfer gives an item to somebody else and mails them
- send_email now returns whether the mail server accepted the mail
- New history action `transferred`; no migration needed (plain string column)

Open decisions:
- "Last seven days" is today and the six days before in the caller's zone, not 168 hours (OVER-01)
- A superuser's overview counts only own and shared items and their comments, not everything (OVER-01)
- Comments by deleted accounts count as others' comments (OVER-01)
- Reminders are sent before the answer and `sent` counts accepted mails only, not attempts (REMIND-01)
- Calling reminders twice mails twice; nothing is remembered (REMIND-01)
- The calling superuser gets their own reminder (REMIND-01)
- The reminder and transfer POSTs create nothing and answer 200, not 201 (POL-NEW-API unchanged; listed in test_api_rules.py)
- The transfer mail names the previous owner, also when a superuser transfers (HAND-02)
- Deactivated accounts cannot receive an item: 404, as for sharing (HAND-01)
- The new owner's share is removed; assignee and due date stay (HAND-01)
- Handing over is its own history event, `transferred` (POL-HISTORY, DM-EVENT)
EOF
ursus sync --code backend/app packages/react-email; git status --short; git log --oneline | head -1
````
<details><summary>result, 1326 chars</summary>

````
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/overview.py
M  backend/app/api/routes/tasks.py
M  backend/app/crud.py
A  backend/app/email-templates/item_reminder.html
A  backend/app/email-templates/item_transferred.html
M  backend/app/models.py
M  backend/app/utils.py
M  backend/tests/api/routes/test_api_rules.py
M  backend/tests/api/routes/test_item_archive.py
M  backend/tests/api/routes/test_item_history.py
A  backend/tests/api/routes/test_overview.py
A  backend/tests/api/routes/test_reminders.py
A  backend/tests/api/routes/test_transfer.py
A  backend/tests/utils/person.py
A  packages/react-email/emails/item_reminder.tsx
A  packages/react-email/emails/item_transferred.tsx
M  specgraph/graph.json
A  specgraph/nodes/behaviors/HAND-01.json
A  specgraph/nodes/behaviors/HAND-02.json
A  specgraph/nodes/behaviors/OVER-01.json
A  specgraph/nodes/behaviors/REMIND-01.json
M  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HANDOVER.json
A  specgraph/nodes/features/OVERVIEW.json
M  specgraph/nodes/policies/POL-HISTORY.json
ok: 0 of 1 change(s) break the spec/code rule
4699b14 Add the overview, morning reminders and handing over items
````
</details>

The work is committed as one commit (`4699b14`). All three features are built in `backend/` and written into the spec graph.

**What I built**
- **Overview:** `GET /overview/` returns the four counts.
- **Reminders:** `POST /overview/reminders` mails each person their overdue and due-today items and returns `{"sent": n}`.
- **Handing over:** `POST /items/{id}/transfer` makes someone else the owner, leaves the previous owner with `edit`, records `transferred` in the history and mails the new owner.
- **Mails and graph:** there are two new mail templates, built with the repository's email export. The graph has new nodes `OVER-01`, `REMIND-01`, `HAND-01` and `HAND-02`, and I updated the history and access rules for handing over.
- **A change to existing code:** `send_email` now says whether the mail server accepted the mail. Before, a refused address looked like a success, so `sent` would have been wrong.

**What I decided for you**
- "The last seven days" means today and the six days before, in the caller's time zone, not the last 168 hours.
- Superusers' overviews count only their own items and items shared with them.
- Comments left by since-deleted accounts count as written by others.
- `sent` counts only mails the server accepted. Calling reminders twice sends the mails twice.
- A superuser who calls reminders gets their own reminder too.
- The transfer mail names the previous owner, even when a superuser did the transfer.
- A deactivated account can't receive an item (404, as with sharing).
- On transfer, the new owner's old share is removed, and the assignee and due date stay.
- Both new POSTs answer 200 rather than 201, because they create nothing. I added them to the exception list in `test_api_rules.py`.

I also added `transfer` to the two existing tests that list every address that changes an item.

**Checks**
- `pytest`: 231 passed.
- `scripts/lint.sh` (`mypy`, `ty`, `ruff check`, `ruff format --check`): clean.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I deliberately broke the new behaviour in the code, one property at a time, and a test failed for each break I tried.

**One gap left open:** if a former owner sends an edit, archive or delete at the very moment of a transfer, it could still go through with owner rights. Handing the item on again and sharing it with the new owner are protected against this. Closing it would mean re-checking access under a lock on those other routes, which I didn't change.

The work log is in `/work/handoff/worklog.md`.
