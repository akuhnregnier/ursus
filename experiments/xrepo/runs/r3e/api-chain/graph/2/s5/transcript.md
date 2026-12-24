# 2 / s5


**1. Bash** 
````
cat CLAUDE.md AGENTS.md README.md 2>/dev/null | head -80; ls; ls .claude/skills specgraph backend backend/app backend/app/* backend/tests backend/tests/*; git log --oneline | head; git status --short
````
<details><summary>result, 4612 chars</summary>

````
# Full Stack FastAPI Template

[![Test Docker Compose](../../actions/workflows/test-docker-compose.yml/badge.svg)](../../actions/workflows/test-docker-compose.yml)
[![Test Backend](../../actions/workflows/test-backend.yml/badge.svg)](../../actions/workflows/test-backend.yml)

## Technology Stack and Features

- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) for the Python backend API.
  - 🧰 [SQLModel](https://sqlmodel.tiangolo.com) for the Python SQL database interactions (ORM).
  - 🔍 [Pydantic](https://docs.pydantic.dev), used by FastAPI, for the data validation and settings management.
  - 💾 [PostgreSQL](https://www.postgresql.org) as the SQL database.
- 🚀 [React](https://react.dev) for the frontend.
  - 🧩 Built into the backend application and served by FastAPI on the same domain as the API.
  - 💃 Using TypeScript, hooks, [Vite](https://vitejs.dev), and other parts of a modern frontend stack.
  - 🎨 [Tailwind CSS](https://tailwindcss.com) and [shadcn/ui](https://ui.shadcn.com) for the frontend components.
  - 🤖 An automatically generated frontend client.
  - 🧪 [Playwright](https://playwright.dev) for end-to-end testing.
  - 🦇 Dark mode support.
- ☁️ [FastAPI Cloud](https://fastapicloud.com) for deployment.
- 🐋 [Docker Compose](https://www.docker.com) for local services and self-hosted deployment.
  - 📞 [Traefik](https://traefik.io) as a reverse proxy with automatic HTTPS.
- 🔒 Secure password hashing by default.
- 🔑 JWT (JSON Web Token) authentication.
- 📫 Email-based password recovery.
- ✉️ [React Email](https://react.email) for email templates.
- 📬 [Mailpit](https://mailpit.axllent.org) for local email testing during development.
- ✅ Tests with [Pytest](https://pytest.org).
- 🏭 CI (continuous integration) and CD (continuous deployment) based on GitHub Actions.

### Dashboard Login

![Dashboard login screenshot](img/login.png)

### Dashboard - Admin

![Admin dashboard screenshot](img/dashboard.png)

### Dashboard - Items

![Items dashboard screenshot](img/dashboard-items.png)

### Dashboard - Dark Mode

![Dark mode dashboard screenshot](img/dashboard-dark.png)

### React Email Templates

![Email templates screenshot](img/react-email.png)

### Mailpit - Local Email Testing

![Mailpit screenshot](img/mailpit.png)

### Interactive API Documentation

![API docs](img/docs.png)

## How to Use It

Click the **Use this template** button at the top of this page to create a new repository.

## Backend Development

Backend docs: [backend/README.md](./backend/README.
... [2112 more characters]
````
</details>

**2. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**3. Bash** 
````
ursus context --outline; cat /work/full-stack-fastapi-template/.claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 21204 chars</summary>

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
... [18704 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context TASK-01 TASK-02 TASK-03 TASK-04 COMMENT-01 COMMENT-04 ITEM-07 MANAGE-01 HIST-02 DM-EVENT
````
<details><summary>result, 19980 chars</summary>

````
# TASK-01 [behavior]: Set who does an item and by when

POST /items/ and PUT /items/{id} take assignee_id and due_on like the title: left out means unchanged, null clears. An item can be assigned to its owner or to an active user who has an edit share on it; anyone else (view share, no share, superuser without share, unknown id, deactivated account) is refused with 400 and nothing is saved.
- Only the owner and superusers change assignee_id and due_on: with an edit share, a request that would change either gets 403 and saves nothing, the title included. Sending the stored values back is no change.
- Only a new assignee is checked: sending the stored assignee_id back is accepted, also when that account is deactivated meanwhile.
- 404, 403 and 409 come before the 400. A change of either field is recorded as changed.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: TASKS
Depends on: DM-TASK

# TASK-02 [behavior]: Without access nobody stays assigned

When the assignee loses the right to be assigned (the share is removed by anybody, or changed to view) or their account is deleted, the item is assigned to nobody; due_on stays. Deactivating an account changes no assignment.
- The history records what caused it (unshared, permission_changed); there is no further event.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: TASKS
Depends on: TASK-01

# TASK-03 [behavior]: The new assignee gets a mail

When a request makes somebody the assignee of an item, one mail goes to that person (unless POL-MAIL forbids it) with the item title and the day it is due (YYYY-MM-DD), or that it has no due date. Changing only the day, sending the same assignee again, a refused request and clearing send nothing.
- A mail problem never fails the request.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: TASKS
Depends on: TASK-01

# TASK-04 [behavior]: GET /tasks/ lists what is assigned to me

GET /tasks/ answers {data, count} with the items assigned to the caller and no others, the earliest due_on first and those without one last. Each entry is the item as elsewhere plus overdue: true when due_on is before today where the caller is, false otherwise and without a date. skip (default 0) and limit (default 100, at most 100) page the data.
- Items with the same day are ordered by creation, oldest first, then id. A negative skip or limit, or a limit above 100, is refused with 422.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: TAS
... [17480 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 23248 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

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
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def _known_zone(cls, value: str | None) -> str:
        # `localtime` is the server's own zone, not a name of one
        if value == "localtime" or value not in available_timezones():
            raise ValueError("Unknown time zone")
        return value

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
    created_at: datetime | None = Field(default_factory=get_datetime_ut
... [20748 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/main.py app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/tasks.py app/api/routes/item_comments.py; cat app/utils.py; cat app/email-templates/item_assigned.html; ls tests/api/routes app/alembic/versions ../packages 2>/dev/null; cat app/api/deps.py
````
<details><summary>result, 2227 chars</summary>

````
<persisted-output>
Output too large (39.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/33cdccf4-fd39-4c24-8a14-14720846dc94/tool-results/br2xa7nyv.txt

Preview (start and end):
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_shares,
    items,
    login,
    private,
    tasks,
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
[… 37.4KB omitted …]
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_item_and_access(
    session: Session, user: User, id: uuid.UUID, *, for_change: bool = False
) -> tuple[Item, ItemAccess | None]:
    """
    The item and what the user may do with it, 404 if there is no such item.

    Every request that changes an item or who can reach it passes `for_change`,
    so that changes and archiving of the same item happen one after the other.
    The lock still lets rows that refer to the item be inserted.
    """
    item = session.get(
        Item, id, with_for_update={"key_share": True} if for_change else None
    )
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item, crud.get_item_access(session=session, user=user, item=item)


def refuse_if_archived(item: Item) -> None:
    """
    An archived item is frozen. Check after the permissions, on a locked item.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


def get_current_active_superuser(current_user: CurrentUser) -> User:
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    return current_user
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/tasks.py
````
<details><summary>result, 16897 chars</summary>

````
import logging
import uuid
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import Session, col, exists, func, or_, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_item_and_access,
    refuse_if_archived,
)
from app.core.config import settings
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
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

# What an edit share lets somebody change
CONTENT_FIELDS = {"title", "description"}
NOT_ASSIGNABLE = "Items can only be assigned to the owner or an editor"

router = APIRouter(prefix="/items", tags=["items"])


def to_public(
    session: Session, items: list[tuple[Item, ItemAccess]]
) -> list[ItemPublic]:
    names = crud.get_assignee_names(session=session, items=[item for item, _ in items])
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": access,
                "assignee_name": names.get(item.assignee_id)
                if item.assignee_id
                else None,
            },
        )
        for item, access in items
    ]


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


def _check_assignee(session: Session, item: Item, assignee_id: uuid.UUID) -> None:
    if not crud.can_be_assigned(session=session, item=item, user_id=assignee_id):
        raise HTTPException(status_code=400, detail=NOT_ASSIGNABLE)


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
    ar
... [14397 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/email-templates/item_assigned.html; echo; cat app/api/routes/item_comments.py; ls tests/api/routes app/alembic/versions ../packages/react-email ../packages/react-email/emails; cat ../packages/react-email/emails/item_assigned.tsx ../packages/react-email/package.json
````
<details><summary>result, 21194 chars</summary>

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
            # The template is n
... [18694 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_tasks.py | head -150; cat tests/utils/*.py tests/conftest.py
````
<details><summary>result, 9481 chars</summary>

````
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
            self.headers["owner"],
            item_id,
            self.users[role],
            permission,
        )

    def put(self, by: str, item_id: str | None = None, **fields: Any) -> Any:
        url = f"{API}/items/{item_id or self.item_id}"
        return self.client.put(url, headers=self.headers[by], json=fields)

    def stored(self, item_id: str | None = None) -> Item:
        self.db.expire_all()
        item = self.db.get(Item, uuid.UUID(item_id or self.item_id))
        assert item
        return item

    def assignee(self, item_id: str | None = None) -> str | None:
        assignee_id = self.s
... [6981 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python -c "import emails,inspect; from emails.message import Message; print(inspect.getsource(Message.send))"; python -c "import inspect; from emails.backend.smtp.backend import SMTPBackend as B; print(inspect.getsource(B.sendmail)); print(inspect.getsource(B._send))" 2>&1 | head -90; grep -rn "email\":\|== {\|\.keys()\|set(.*) == " tests/api/routes/test_item_shares.py tests/api/routes/test_names.py | head -30; grep -rln "alembic" tests; grep -rn "send_email" tests --include=*.py | grep -v patch | head; grep -n "datetime" app/alembic/versions/d9b35*.py app/alembic/versions/e5a2*.py app/alembic/versions/c7da*.py; ls ../node_modules/.bin | grep -i "email\|biome"; which bun node
````
<details><summary>result, 6110 chars</summary>

````
    def send(self,
             to: _AddressList = None,
             set_mail_to: bool = True,
             mail_from: _Address = None,
             set_mail_from: bool = False,
             render: dict[str, Any] | None = None,
             smtp_mail_options: list[str] | None = None,
             smtp_rcpt_options: list[str] | None = None,
             smtp: dict[str, Any] | SMTPBackend | None = None) -> Any:

        if smtp is None:
            smtp = {'host': 'localhost', 'port': 25, 'timeout': 5}

        if isinstance(smtp, dict):
            smtp = self.smtp_pool[smtp]

        if not hasattr(smtp, 'sendmail'):
            raise ValueError(
                "smtp must be a dict or an object with method 'sendmail'. got %s" % type(smtp))

        params = self._prepare_send_params(
            to=to, set_mail_to=set_mail_to, mail_from=mail_from,
            set_mail_from=set_mail_from, render=render,
            smtp_mail_options=smtp_mail_options, smtp_rcpt_options=smtp_rcpt_options)

        return smtp.sendmail(**params)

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

    def _send(self, **kwargs: Any) -> SMTPResponse | None:

        response = None
        try:
            client = self.get_client()
        except smtplib.SMTPException as exc:
            response = self.make_response(exception=exc)
            if not self.fail_silently:
                raise
        except IOError as exc:
            response = self.make_response(exception=SMTPConnectNetworkError.from_ioerror(exc))
            if not self.fail_silently:
                raise

        if response:
            return response
        else:
            return client.sendmail(**kwargs)

tests/api/routes/test_item_shares.py:89:    return {"email": user.email, "permission
... [3610 more characters]
````
</details>

I've read the graph and code, and I'm working out the design now, mainly how handing over interacts with the privacy rule on email addresses. Next I'll write the spec nodes, then the code.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pip show pydantic sqlmodel 2>/dev/null | grep -A1 Name; python -c "import inspect; from emails.backend.response import SMTPResponse as R; print(inspect.getsource(R))" | grep -B3 -A6 "def success"; sed -n 240,300p tests/api/routes/test_item_shares.py; psql "${DATABASE_URL/+psycopg/}" -c "select table_name,column_name,data_type from information_schema.columns where column_name in ('created_at','archived_at') and table_name in ('itemcomment','item')"; ls tests/scripts; sed -n 1,80p tests/api/routes/test_item_history.py; grep -n "DATA-01\|test_migrat\|downgrade" -r tests | head
````

**12. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-04 MANAGE-05 ITEM-03 ARCH-01 DATA-01 DM-SHARE --rule-titles --checks 2>&1 | head -120; ursus new --help
````
<details><summary>result, 4619 chars</summary>

````
Name: pydantic
Version: 2.13.5
        self.last_command = command

    @property
    def success(self) -> bool:
        return self._finished and self.status_code is not None and self.status_code == 250

    def __repr__(self) -> str:
        return "<emails.backend.SMTPResponse status_code=%s status_text=%s>" % (self.status_code.__repr__(),
                                                                                self.status_text.__repr__())

        send_email,
        email=random_email(),
        status_code=404,
        detail="User not found",
    )


def test_create_share_inactive_user(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email=make_user(db, is_active=False).email,
        status_code=404,
        detail="User not found",
    )


def test_read_shares(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, owner = make_item(db)
    other_item, _ = make_item(db)
    viewer = make_user(db)
    inactive = make_user(db, is_active=False)
    add_share(db, item, viewer)
    add_share(db, item, inactive, SharePermission.edit)
    add_share(db, other_item, make_user(db))

    expected = [
        {
            "item_id": str(item.id),
            "user_id": str(user.id),
            "email": user.email,
            "permission": permission,
        }
        for user, permission in ((inactive, "edit"), (viewer, "view"))
    ]
    for headers in (headers_for(client, db, owner), superuser_token_headers):
        response = client.get(shares_url(item), headers=headers)
        assert response.status_code == 200
        assert response.json() == {"data": expected, "count": 2}


def test_read_shares_paging(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    now = get_datetime_utc()
    older, tied_a, tied_b = make_user(db), make_user(db), make_user(db)
    for user, created_at in (
        (older, now - timedelta(days=1)),
        (tied_a, now),
        (tied_b, now),
    ):
        db.add(
            ItemShare(
                item_id=item.id,
                user_id=user.id,
                permission=SharePermission.view,
                created_at=created_at,
 table_name  | column_name |        data_type         
-------------+-------------+--------------------------
 item        | archived_at | timestamp with time zone
 item        | created_at  | timestamp with time zone
 i
... [2119 more characters]
````
</details>
<details><summary>result, 8252 chars</summary>

````
# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
- Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ARCH-01 [behavior]: Owners archive an item

When the owner or a superuser sends POST /items/{id}/archive they get 200 with the item, its archived_at set. On an archived item it changes nothing and is no error. Anyone else gets 403, an unknown item 404.

Rules: the shared ones, DEC-ACCESS
In: ARCHIVE
Depends on: DM-ARCHIVE

# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.

Rules: the shared ones
In: SHARE-DATA
Depends on: DM-SHARE

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
- Define no ORM
... [5752 more characters]
````
</details>

Now the graph: two new features (overview and handover), plus the existing nodes the request changes.


**13. Bash** 
````
set -e
ursus new feature OVERVIEW --parent APP --title "The morning overview" --text "People see in numbers where they stand, and are reminded each morning of what is due."
ursus new feature HANDOVER --parent APP --title "Hand an item over" --text "An item gets a new owner."

ursus new behavior OVER-01 --parent OVERVIEW --title "GET /overview/ counts where the caller stands" \
 --text "GET /overview/ answers {items, overdue, due_this_week, new_comments}, four numbers about the caller. items: the items the caller owns or has a share on, each once. overdue: the items assigned to the caller with due_on before today. due_this_week: the items assigned to the caller with due_on today or one of the six days after. new_comments: comments that others wrote in the last seven days, today and the six days before, on items the caller owns or has a share on." \
 --constraint "Being a superuser adds nothing to any of the four numbers." \
 --constraint "A comment whose author's account is deleted was written by somebody else and counts." \
 --constraint "The seven days of new_comments are calendar days where the caller is, not a span of 168 hours." \
 --link depends_on:DM-TASK --link depends_on:DM-TIMEZONE --link depends_on:DM-SHARE --link depends_on:DM-COMMENT \
 --verification "cd backend && pytest tests/api/routes/test_overview.py" \
 --assert "items counts own and shared items once each, nobody else's, also for a superuser" \
 --assert "overdue counts only items assigned to the caller due before today" \
 --assert "due_this_week counts today to today+6, not yesterday, not today+7, not undated, only the caller's" \
 --assert "new_comments counts others' comments only, of deleted authors too, on own and shared items only, superusers included" \
 --assert "new_comments starts at the beginning of the day six days ago in the caller's zone" \
 --assert "due days are judged by the day in the caller's zone" \
 --assert "archived items count in no number"

ursus new behavior OVER-02 --parent OVERVIEW --title "POST /overview/reminders mails what is overdue or due today" \
 --text "A superuser, our scheduler every morning, sends POST /overview/reminders; anyone else gets 403. Each person who has items assigned that are overdue or due today gets one mail that lists the title and due_on (YYYY-MM-DD) of each of them and of no other item, the earliest day first. The answer is 200 {sent}: the number of mails the mail server accepted." \
 --constraint "Today is the day where the recipient is." \
 --constraint "A reminder tells what is due, not what somebody did: the superuser who calls gets one too." \
 --constraint "A failure to render or send one person's mail, raised or reported by the mail server, does not stop the others and is not counted; the answer stays 200." \
 --constraint "The mails are sent before the answer, not in the background, because the answer counts them. Without a mail configuration nothing is sent and sent is 0." \
 --constraint "Each call sends again;
... [6335 more characters]
````
<details><summary>result, 11259 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/OVER-02.json
created nodes/behaviors/MOVE-01.json
created nodes/behaviors/MOVE-02.json
created nodes/behaviors/MOVE-03.json
edited
edited
edited
edited
edited
edited
edited
edited
linked
# OVER-01 [behavior]: GET /overview/ counts where the caller stands

GET /overview/ answers {items, overdue, due_this_week, new_comments}, four numbers about the caller. items: the items the caller owns or has a share on, each once. overdue: the items assigned to the caller with due_on before today. due_this_week: the items assigned to the caller with due_on today or one of the six days after. new_comments: comments that others wrote in the last seven days, today and the six days before, on items the caller owns or has a share on.
- Being a superuser adds nothing to any of the four numbers.
- A comment whose author's account is deleted was written by somebody else and counts.
- The seven days of new_comments are calendar days where the caller is, not a span of 168 hours.

Rules: the shared ones
In: OVERVIEW
Depends on: DM-COMMENT, DM-SHARE, DM-TASK, DM-TIMEZONE

# OVER-02 [behavior]: POST /overview/reminders mails what is overdue or due today

A superuser, our scheduler every morning, sends POST /overview/reminders; anyone else gets 403. Each person who has items assigned that are overdue or due today gets one mail that lists the title and due_on (YYYY-MM-DD) of each of them and of no other item, the earliest day first. The answer is 200 {sent}: the number of mails the mail server accepted.
- Today is the day where the recipient is.
- A reminder tells what is due, not what somebody did: the superuser who calls gets one too.
- A failure to render or send one person's mail, raised or reported by the mail server, does not stop the others and is not counted; the answer stays 200.
- The mails are sent before the answer, not in the background, because the answer counts them. Without a mail configuration nothing is sent and sent is 0.
- Each call sends again; calling once a day is the scheduler's job.
- Template packages/react-email/emails/item_reminder.tsx, exported to backend/app/email-templates; titles are escaped.

Rules: the shared ones
In: OVERVIEW
Depends on: DM-NOTIFY, DM-TASK, DM-TIMEZONE

# MOVE-01 [behavior]: Owners hand an item to somebody else

The owner or a superuser sends POST /items/{id}/transfer with email, and the active user wi
... [8759 more characters]
````
</details>

Graph written. Now the code.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '''    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing''', '''    created_at: datetime = Field(default_factory=get_datetime_utc)
    # False once the item was handed over, until the address is typed in again
    address_typed: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )


# Properties to receive when sharing''')
sub(m, '''class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
''', '''# A share that was there when the item was handed over: the present owner did not
# type the address in, so the person is shown by name
class ItemShareByName(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: None = None
    name: str
    permission: SharePermission


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic | ItemShareByName]
''')
sub(m, '''# Properties to return via API, id is always required
class ItemPublic(''', '''# Properties to receive when handing an item over
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Properties to return via API, id is always required
class ItemPublic(''')
sub(m, '''    comment_deleted = "comment_deleted"
''', '''    comment_deleted = "comment_deleted"
    transferred = "transferred"
''')
sub(m, '''# Generic message''', '''# Where the caller stands, in numbers
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


# Generic message''')

c = "app/crud.py"
sub(c, '''from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, func, or_, select, update
''', '''from collections.abc import Sequence
from datetime import date, datetime
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, exists, func, or_, select, update
''')
sub(c, '''def wants_notification(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether a mail about what `actor_id` did may go to the user.
''', '''def today_for(user: User) -> date:
    """
    The day where this person is.
    """
    return datetime.now(ZoneInfo(user.time_zone)).date()


def wants_notification(user: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether a mail about what `actor_id` did may go to the user. None: the mail
    is about nobody's action.
''')
sub(c, '''def _item_access(''', '''def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Filter on Item: the user has a s
... [17216 more characters]
````
<details><summary>result, 2973 chars</summary>

````
rendering item_commented.cjs
rendering item_reminder.cjs
rendering item_shared.cjs
rendering item_transferred.cjs
rendering new_account.cjs
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_assigned.html
├── item_commented.html
├── item_reminder.html
├── item_shared.html
├── item_transferred.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/tasks.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/MANAGE-04.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-NAMES.json
?? backend/app/alembic/versions/f1b8c3a6d920_add_itemshare_address_typed.py
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/item_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/MOVE-01.json
?? specgraph/nodes/behaviors/MOVE-02.json
?? specgraph/nodes/behaviors/MOVE-03.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
{% for item in items %}
{% endfor %}
argin-left:0">These items on <!-- -->{{ project_name }}<!-- --> are assigned to you:</p><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td>{% for item in items %}<p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">{{ item.due_on }}</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-bre
... [473 more characters]
````
</details>

Templates exported and the existing ones are unchanged. Now the tests.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > tests/api/routes/test_transfer.py <<'EOF'
import threading
import uuid
from collections.abc import Generator
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.db import engine
from app.models import Item, ItemShare
from tests.api.routes.test_item_history import API, make_user, share
from tests.api.routes.test_tasks import Circle
from tests.utils.utils import random_email


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """The mock of the handover mails. Other mails are kept from SMTP too."""
    with (
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.items.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def transfer(c: Circle, by: str, to: str, item_id: str | None = None) -> object:
    email = c.users[to].email if to in c.users else to
    return c.client.post(
        f"{API}/items/{item_id or c.item_id}/transfer",
        headers=c.headers[by],
        json={"email": email},
    )


def shares(c: Circle, item_id: str | None = None) -> dict[str, str]:
    c.db.expire_all()
    statement = select(ItemShare).where(
        ItemShare.item_id == uuid.UUID(item_id or c.item_id)
    )
    return {str(s.user_id): str(s.permission) for s in c.db.exec(statement).all()}


def add_superuser(c: Circle) -> None:
    user, headers = make_user(c.client, c.db, full_name="Root", is_superuser=True)
    c.users["super"], c.headers["super"] = user, headers
    c.ids["super"] = str(user.id)


def listed(c: Circle, by: str, item_id: str | None = None) -> dict[str, object]:
    url = f"{API}/items/{item_id or c.item_id}/shares"
    r = c.client.get(url, headers=c.headers[by])
    assert r.status_code == 200, r.text
    return {entry["user_id"]: entry for entry in r.json()["data"]}


def test_owner_hands_over(client: TestClient, db: Session) -> None:
    c = Circle(client, db)
    c.put("owner", assignee_id=c.ids["owner"], due_on="2030-05-01")

    r = transfer(c, "owner", "view")

    assert r.status_code == 200, r.text  # type: ignore[attr-defined]
    body = r.json()  # type: ignore[attr-defined]
    assert body["owner_id"] == c.ids["view"]
    assert body["access"] == "edit"
    assert body["assignee_id"] == c.ids["owner"]
    assert body["due_on"] == "2030-05-01"
    # The new owner has no share left, the previous one edit, others keep theirs
    assert shares(c) == {c.ids["owner"]: "edit", c.ids["edit"]: "edit"}
    assert str(c.stored().owner_id) == c.ids["view"]
    url = f"{API}/items/{c.item_id}/history"
    events = client.get(url, headers=c.headers["view"]).json()["data"]
    assert [e["by"] for e in events if e["action"] == "transferred"] == ["Owner"]
    assert e
... [18615 more characters]
````
<details><summary>result, 3290 chars</summary>

````
FAILED tests/crud/test_user.py::test_not_authenticate_user - sqlalchemy.exc.P...
FAILED tests/crud/test_user.py::test_check_if_user_is_active - sqlalchemy.exc...
FAILED tests/crud/test_user.py::test_check_if_user_is_active_inactive - sqlal...
FAILED tests/crud/test_user.py::test_check_if_user_is_superuser - sqlalchemy....
FAILED tests/crud/test_user.py::test_check_if_user_is_superuser_normal_user
FAILED tests/crud/test_user.py::test_get_user - sqlalchemy.exc.PendingRollbac...
FAILED tests/crud/test_user.py::test_update_user - sqlalchemy.exc.PendingRoll...
FAILED tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
ERROR tests/api/routes/test_items.py::test_read_item_not_enough_permissions
ERROR tests/api/routes/test_items.py::test_update_item_not_enough_permissions
ERROR tests/api/routes/test_items.py::test_delete_item_not_enough_permissions
ERROR tests/api/routes/test_login.py::test_recovery_password - sqlalchemy.exc...
ERROR tests/api/routes/test_login.py::test_recovery_password_user_not_exits
ERROR tests/api/routes/test_reminders.py::test_only_superusers - sqlalchemy.e...
ERROR tests/api/routes/test_reminders.py::test_one_mail_with_what_is_due - sq...
ERROR tests/api/routes/test_reminders.py::test_today_is_the_recipients - sqla...
ERROR tests/api/routes/test_reminders.py::test_who_gets_none - sqlalchemy.exc...
ERROR tests/api/routes/test_reminders.py::test_trouble_with_one_address[raises]
ERROR tests/api/routes/test_reminders.py::test_trouble_with_one_address[refused]
ERROR tests/api/routes/test_reminders.py::test_without_mail_configuration - s...
ERROR tests/api/routes/test_reminders.py::test_send_email_reports_an_unreachable_server
ERROR tests/api/routes/test_users.py::test_get_users_normal_user_me - sqlalch...
ERROR tests/api/routes/test_users.py::test_get_existing_user_permissions_error
ERROR tests/api/routes/test_users.py::test_get_non_existing_user_permissions_error
ERROR tests/api/routes/test_users.py::test_create_user_by_normal_user - sqlal...
ERROR tests/api/routes/test_users.py::test_update_user_me - sqlalchemy.exc.Pe...
ERROR tests/api/routes/test_users.py::test_update_user_me_email_exists - sqla...
ERROR tests/api/routes/test_users.py::test_delete_user_without_privileges - s...
ERROR tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
157 failed, 17 passed, 98 warnings, 21 errors in 64.79s (0:01:04)
Success: no issues found in 23 source files
All checks passed!
F401 [*] `tests.api.routes.t
... [790 more characters]
````
</details>

The failures come from the workstation database not having the new migration yet. I'll upgrade it and rerun.


**16. Bash** 
````
alembic upgrade head 2>&1 | tail -2; sed -i 's/import Circle, create, set_zone/import create, set_zone/' tests/api/routes/test_reminders.py; pytest -q 2>&1 | tail -30; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -3
````
<details><summary>result, 2869 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade e5a2c8d41f63 -> f1b8c3a6d920, Add itemshare.address_typed
ERROR tests/api/routes/test_names.py::test_creating_and_updating_others_shows_no_address
ERROR tests/api/routes/test_names.py::test_sending_back_what_was_shown_keeps_the_stored_values
ERROR tests/api/routes/test_names.py::test_recovery_preview_names_the_person
ERROR tests/api/routes/test_reminders.py::test_one_mail_with_what_is_due - Ke...
ERROR tests/api/routes/test_reminders.py::test_today_is_the_recipients - KeyE...
ERROR tests/api/routes/test_reminders.py::test_trouble_with_one_address[raises]
ERROR tests/api/routes/test_reminders.py::test_trouble_with_one_address[refused]
ERROR tests/api/routes/test_reminders.py::test_without_mail_configuration - K...
ERROR tests/api/routes/test_tasks.py::test_who_can_be_assigned - KeyError: 'a...
ERROR tests/api/routes/test_tasks.py::test_deleting_the_account_unassigns[False]
ERROR tests/api/routes/test_tasks.py::test_deleting_the_account_unassigns[True]
ERROR tests/api/routes/test_tasks.py::test_tasks_lists_my_items_in_order - Ke...
ERROR tests/api/routes/test_tasks.py::test_time_zone_setting - KeyError: 'acc...
ERROR tests/api/routes/test_users.py::test_get_users_superuser_me - KeyError:...
ERROR tests/api/routes/test_users.py::test_create_user_new_email - KeyError: ...
ERROR tests/api/routes/test_users.py::test_get_existing_user_as_superuser - K...
ERROR tests/api/routes/test_users.py::test_get_non_existing_user_as_superuser
ERROR tests/api/routes/test_users.py::test_create_user_existing_username - Ke...
ERROR tests/api/routes/test_users.py::test_retrieve_users - KeyError: 'access...
ERROR tests/api/routes/test_users.py::test_update_password_me - KeyError: 'ac...
ERROR tests/api/routes/test_users.py::test_update_password_me_incorrect_password
ERROR tests/api/routes/test_users.py::test_update_password_me_same_password_error
ERROR tests/api/routes/test_users.py::test_update_user - KeyError: 'access_to...
ERROR tests/api/routes/test_users.py::test_update_user_not_exists - KeyError:...
ERROR tests/api/routes/test_users.py::test_update_user_email_exists - KeyErro...
ERROR tests/api/routes/test_users.py::test_delete_user_me_as_superuser - KeyE...
ERROR tests/api/routes/test_users.py::test_delete_user_super_user - KeyError:...
ERROR tests/api/routes/test_users.py::test_delete_user_not_found - KeyError: ...
ERROR tests/api/routes/test_users.py::test_de
... [369 more characters]
````
</details>

**17. Bash** 
````
psql "${DATABASE_URL/+psycopg/}" -c 'select email, is_active, is_superuser from "user" order by created_at limit 8' -c 'select count(*) from "user"'; pytest -q 2>&1 | grep -E "^FAILED|passed" | head; pytest -q tests/api/routes/test_users.py 2>&1 | grep -m5 -B5 "^E "; grep -E "SUPERUSER" ../.env
````
<details><summary>result, 658 chars</summary>

````
 email | is_active | is_superuser 
-------+-----------+--------------
(0 rows)

 count 
-------
     0
(1 row)

FAILED tests/api/routes/test_reminders.py::test_send_email_reports_an_unreachable_server
FAILED tests/api/routes/test_tasks.py::test_overdue_is_judged_in_the_viewers_time_zone[Pacific/Pago_Pago-overdue0]
FAILED tests/api/routes/test_tasks.py::test_overdue_is_judged_in_the_viewers_time_zone[UTC-overdue1]
FAILED tests/api/routes/test_tasks.py::test_overdue_is_judged_in_the_viewers_time_zone[Pacific/Kiritimati-overdue2]
4 failed, 190 passed, 324 warnings in 109.71s (0:01:49)
FIRST_SUPERUSER=admin@example.com
FIRST_SUPERUSER_PASSWORD=changethis
````
</details>

The mass errors were leftovers from the first run and are gone now. Four failures remain; checking them.


**18. Bash** 
````
grep -n -B30 -A5 "def test_overdue_is_judged" tests/api/routes/test_tasks.py; pytest -q tests/api/routes/test_reminders.py -k unreachable 2>&1 | grep -B5 "^E \|Error" | head -30
````
<details><summary>result, 1834 chars</summary>

````
441-        item = Item(
442-            title=str(number),
443-            owner_id=user.id,
444-            assignee_id=user.id,
445-            due_on=date.fromordinal(date(2030, 1, 1).toordinal() + number),
446-        )
447-        db.add(item)
448-    db.commit()
449-
450-    default = tasks(client, headers)
451-    assert (len(default["data"]), default["count"]) == (100, 101)
452-    assert len(tasks(client, headers, "?limit=100")["data"]) == 100
453-    page = tasks(client, headers, "?skip=99&limit=5")
454-    assert [t["title"] for t in page["data"]] == ["99", "100"]
455-    assert page["count"] == 101
456-    for query in ("?limit=101", "?limit=-1", "?skip=-1"):
457-        r = client.get(f"{API}/tasks/{query}", headers=headers)
458-        assert r.status_code == 422, query
459-
460-
461-# At 10:30 UTC on 10 May it is 9 May in Pago Pago (-11) and 11 May in
462-# Kiritimati (+14)
463-@pytest.mark.parametrize(
464-    ("zone", "overdue"),
465-    [
466-        ("Pacific/Pago_Pago", [False, False, False, False]),
467-        ("UTC", [True, False, False, False]),
468-        ("Pacific/Kiritimati", [True, True, False, False]),
469-    ],
470-)
471:def test_overdue_is_judged_in_the_viewers_time_zone(
472-    client: TestClient, db: Session, zone: str, overdue: list[bool]
473-) -> None:
474-    user, headers = make_user(client, db)
475-    for due_on in ("2030-05-09", "2030-05-10", "2030-05-11", None):
476-        create(client, headers, assignee_id=str(user.id), due_on=due_on)
    
        _text = self._build_text_part()
        _html = self._build_html_part()
    
        if not (_html or _text):
>           raise ValueError("Message must contain 'html' or 'text'")
E           ValueError: Message must contain 'html' or 'text'

../.venv/lib/python3.14/site-packages/emails/message.py:324: ValueError
````
</details>

**19. Bash** 
````
sed -n 474,495p tests/api/routes/test_tasks.py
````
<details><summary>result, 797 chars</summary>

````
    user, headers = make_user(client, db)
    for due_on in ("2030-05-09", "2030-05-10", "2030-05-11", None):
        create(client, headers, assignee_id=str(user.id), due_on=due_on)
    set_zone(client, headers, zone)

    class Clock(datetime):
        @classmethod
        def now(cls, tz: Any = None) -> Clock:
            instant = cls(2030, 5, 10, 10, 30, tzinfo=UTC)
            assert isinstance(tz, ZoneInfo)
            return instant.astimezone(tz)

    with patch("app.api.routes.tasks.datetime", Clock):
        result = tasks(client, headers)
    assert [t["overdue"] for t in result["data"]] == overdue


def test_time_zone_setting(
    client: TestClient, db: Session, superuser_token_headers: Headers
) -> None:
    user, headers = make_user(client, db)
    me = f"{API}/users/me"
````
</details>

The tasks test patches the clock inside `tasks.py`, so I'll leave that file as it was. The other failure is a bug in my own test.


**20. Bash** 
````
git checkout app/api/routes/tasks.py && sed -i 's/real_send_email(email_to="a@example.com", subject="s") is False/real_send_email(\n            email_to="a@example.com", subject="s", html_content="x"\n        )\n        is False/; s/        assert real_send_email(/        assert (\n            real_send_email(/' tests/api/routes/test_reminders.py && python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_reminders.py"); s=p.read_text()
i=s.index("        assert (\n            real_send_email(")
s=s[:i]+'''        sent = real_send_email(
            email_to="a@example.com", subject="s", html_content="x"
        )
    assert sent is False
'''
p.write_text(s)
EOF
ruff format tests; ruff check app tests; ruff format app tests --check; mypy app; ty check app; pytest -q 2>&1 | grep -E "^FAILED|^ERROR|passed"
````
<details><summary>result, 228 chars</summary>

````
Updated 1 path from the index
1 file reformatted, 25 files left unchanged
All checks passed!
49 files already formatted
Success: no issues found in 23 source files
All checks passed!
194 passed, 324 warnings in 115.75s (0:01:55)
````
</details>

All 194 tests pass, and mypy, ty and ruff are clean. Next I'll break each stated property in the source and confirm a test catches it.


**21. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
O="app/api/routes/overview.py"; I="app/api/routes/items.py"; C="app/crud.py"; U="app/utils.py"; S="app/api/routes/item_shares.py"
ov="tests/api/routes/test_overview.py"; re_="tests/api/routes/test_reminders.py"; tr="tests/api/routes/test_transfer.py"
M=[
 (O,"crud.is_owned_or_shared(current_user.id)),","),",ov),
 (O,".where(col(Item.archived_at).is_(None), *filters)",".where(*filters)",ov),
 (O,'col(Item.due_on) < today)','col(Item.due_on) <= today)',ov),
 (O,'between(today, today + timedelta(days=6))','between(today, today + timedelta(days=7))',ov),
 (O,'between(today, today + timedelta(days=6))','between(today, today + timedelta(days=5))',ov),
 (O,'between(today, today + timedelta(days=6))','between(today - timedelta(days=1), today + timedelta(days=6))',ov),
 (O,'is_mine_to_do = col(Item.assignee_id) == current_user.id','is_mine_to_do = col(Item.assignee_id).is_not(None)',ov),
 (O,'today = crud.today_for(current_user)','today = datetime.now(UTC).date()',ov),
 (O,'            col(Item.archived_at).is_(None),\n            crud','            crud',ov),
 (O,'            crud.is_owned_or_shared(user.id),\n','',ov),
 (O,'col(ItemComment.author_id).is_distinct_from(user.id),','col(ItemComment.author_id) != user.id,',ov),
 (O,'            col(ItemComment.author_id).is_distinct_from(user.id),\n','',ov),
 (O,'today - timedelta(days=6), time.min','today - timedelta(days=7), time.min',ov),
 (O,'today - timedelta(days=6), time.min','today - timedelta(days=5), time.min',ov),
 (O,'tzinfo=ZoneInfo(user.time_zone)','tzinfo=UTC',ov),
 (O,'    dependencies=[Depends(get_current_active_superuser)],\n','',re_),
 (O,'item.due_on <= today\n','item.due_on < today\n',re_),
 (O,'item.due_on <= today\n','True\n',re_),
 (O,'today = crud.today_for(user)','today = datetime.now(UTC).date()',re_),
 (O,'.where(col(Item.archived_at).is_(None), col(Item.due_on) <= latest_today)','.where(col(Item.due_on) <= latest_today)',re_),
 (O,'.order_by(col(Item.due_on), col(Item.created_at), col(Item.id))','.order_by(col(Item.created_at), col(Item.id))',re_),
 (O,'        if crud.wants_notification(user, actor_id=None)\n','',re_),
 (O,'    except Exception:','    except KeyError:',re_),
 (O,'        return send_email(','        return True or send_email(',re_),
 (O,'    if not settings.emails_enabled:\n        return RemindersSent(sent=0)\n','',re_),
 (U,'{"title": html.escape(title)','{"title": title',re_),
 (U,'return response is not None and bool(response.success)','return True',re_),
 (I,'    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    refuse_if_archived(item)\n    found','    refuse_if_archived(item)\n    found',tr),
 (I,'    refuse_if_archived(item)\n    found','    found',tr),
 (I,'if not recipient or not recipient.is_active:','if not recipient:',tr),
 (I,'    if recipient.id == item.owner_id:\n        raise HTTPException(status_code=400, detail="Item already be
... [2344 more characters]
````
<details><summary>result, 319 chars</summary>

````
done 43
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
?? app/alembic/versions/f1b8c3a6d920_add_itemshare_address_typed.py
?? app/api/routes/overview.py
?? app/email-templates/item_reminder.html
?? app/email-templates/item_transferred.html
````
</details>

All 43 deliberate breakages were caught. Now the graph checks, the work log and the commit.


**22. Bash** 
````
cd /work/full-stack-fastapi-template && mkdir -p /work/handoff; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | tail -12; ursus context OVER-01 OVER-02 MOVE-01 MOVE-02 MOVE-03 --checks | sed -n '/# Checks/,$p'; ls .git/hooks | grep -v sample; ls .pre-commit-config.yaml hooks; cat /work/handoff/worklog.md 2>/dev/null; cd backend && pytest -q 2>&1 | tail -2; ty check app; ruff check app; ruff format app --check
````
<details><summary>result, 5320 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0
MANAGE-06	Recipients can remove themselves	via DM-SHARE
MANAGE-07	Others cannot manage shares	via DM-SHARE, MANAGE-04
HIST-01	Read an item's history	via DM-EVENT
HIST-03	Deleting an account records unshared	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 38 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04
POL-HISTORY	Everything done to an item is in its history	binds 52 nodes
POL-NAMES	Nobody is shown another person's email address	binds 52 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# Checks of the nodes

cd backend && pytest tests/api/routes/test_overview.py
  for OVER-01
  - items counts own and shared items once each, nobody else's, also for a superuser
  - overdue counts only items assigned to the caller due before today
  - due_this_week counts today to today+6, not yesterday, not today+7, not undated, only the caller's
  - new_comments counts others' comments only, of deleted authors too, on own and shared items only, superusers included
  - new_comments starts at the beginning of the day six days ago in the caller's zone
  - due days are judged by the day in the caller's zone
  - archived items count in no number
cd backend && pytest tests/api/routes/test_reminders.py
  for OVER-02
  - only superusers may call it, others get 403 and nothing is sent
  - one mail per person listing titles and days of their overdue and due today items only, earliest first
  - today is the recipient's day
  - archived, undated, later and other people's items are not listed
  - people with mails off or a deactivated account get none; the calling superuser gets theirs
  - a raising or refused mail does not stop the others and is not counted
  - without a mail configuration sent is 0
  - titles are escaped and the mail ends with the switch-off sentence
cd backend && pytest tests/api/routes/test_transfer.py
  for MOVE-01
  - new owner owns it, previous owner has edit, new owner has no share, assignee, day, other shares stay
  - owner and superuser may, editors, viewers and strangers get 403, unknown item 404, archived 409, all before the address
  - unknown or deactivated address 404, present owner 400, nothing changed and no event
  - one transferred eve
... [2820 more characters]
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template && cat .pre-commit-config.yaml | grep -E "entry|id:"; cd packages/react-email && ../../node_modules/.bin/biome check emails/item_reminder.tsx emails/item_transferred.tsx 2>&1 | tail -30; tail -c 200 ../../backend/app/email-templates/item_reminder.html | od -c | tail -3
````
<details><summary>result, 946 chars</summary>

````
      - id: check-added-large-files
      - id: check-toml
      - id: check-yaml
      - id: end-of-file-fixer
      - id: trailing-whitespace
      - id: typos
      - id: local-biome-check
        entry: npm run lint
      - id: local-ruff-check
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
      - id: local-ruff-format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
      - id: local-mypy
        entry: uv run mypy backend/app
      - id: local-ty
        entry: uv run ty check backend/app
      - id: generate-frontend-sdk
        entry: bash ./scripts/generate-client.sh
      - id: add-release-date
        entry: uv run python scripts/add_latest_release_date.py
      - id: zizmor
        entry: uv run zizmor .
Checked 2 files in 8ms. No fixes applied.
0000260   >   <   !   -   -   /   $   -   -   >   <   /   b   o   d   y
0000300   >   <   /   h   t   m   l   >
0000310
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph/request (guess, major).** POL-NAMES allows addresses in the share list "where the owner typed the address in". After a handover the new owner typed none of them, the previous owner's included. The request is silent. Chose to show those entries by name (`email: null`, `name`), which needed a column and a migration. Recorded in MOVE-03 and POL-NAMES.
- **Existing tests (minor).** `test_item_shares.py` compares share entries as exact dicts, so `name` could not be added to every entry. Used a second response model for handed-over entries only.
- **Existing tests (minor).** `test_tasks.py` patches `app.api.routes.tasks.datetime`, so moving the "today where the caller is" line into a shared `crud` helper broke three tests. Left `tasks.py` as it was; the same calculation now exists in two places.
- **Workstation (minor).** Ran pytest after adding a model column but before `alembic upgrade head`: mass failures. The next run, after upgrading, still had 49 errors (superuser login failed), apparently from rows the broken run left in the shared database. The run after that was clean.
- **Code (minor).** `send_email` did not report failures (the mail library returns a failed response instead of raising), so "sent" could not be counted. It now returns whether the server accepted the mail.
EOF
git add -A backend packages specgraph && git status --short && git commit -q -F - <<'EOF'
Add the morning overview, reminders and handing items over

GET /overview/ gives the caller's numbers, POST /overview/reminders mails
what is overdue or due today, POST /items/{id}/transfer gives an item a new
owner. A migration adds itemshare.address_typed. DELETE /items/{id} now locks
the item, so that it is judged against the owner after a running handover.

Open decisions:
- Shares left from a handover show name instead of email; alternative: keep showing addresses (MOVE-03, POL-NAMES)
- "Last seven days" means calendar days in the caller's zone; alternative: 168 hours (OVER-01)
- Superusers count only own and shared items and comments; alternative: everything for items (OVER-01)
- Reminders are sent within the request and count accepted mails; alternative: background, count scheduled (OVER-02)
- The calling superuser gets a reminder too; alternative: leave the caller out (OVER-02)
- A second call on the same day mails again; alternative: remember who was reminded (OVER-02)
- Handover mail names the caller, also a superuser; alternative: name the previous owner (MOVE-02)
- A deactivated address is refused like an unknown one; archived items cannot be handed over (MOVE-01)
- A handover is one history event, transferred; alternative: also shared/unshared events (MOVE-01)
EOF
ursus sync --code backend packages/react-email; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 1555 chars</summary>

````
A  backend/app/alembic/versions/f1b8c3a6d920_add_itemshare_address_typed.py
M  backend/app/api/main.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/overview.py
M  backend/app/crud.py
A  backend/app/email-templates/item_reminder.html
A  backend/app/email-templates/item_transferred.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_overview.py
A  backend/tests/api/routes/test_reminders.py
A  backend/tests/api/routes/test_transfer.py
A  packages/react-email/emails/item_reminder.tsx
A  packages/react-email/emails/item_transferred.tsx
M  specgraph/graph.json
M  specgraph/nodes/behaviors/HIST-02.json
M  specgraph/nodes/behaviors/MANAGE-04.json
A  specgraph/nodes/behaviors/MOVE-01.json
A  specgraph/nodes/behaviors/MOVE-02.json
A  specgraph/nodes/behaviors/MOVE-03.json
A  specgraph/nodes/behaviors/OVER-01.json
A  specgraph/nodes/behaviors/OVER-02.json
M  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/data-models/DM-SHARE.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HANDOVER.json
A  specgraph/nodes/features/OVERVIEW.json
M  specgraph/nodes/policies/POL-HISTORY.json
M  specgraph/nodes/policies/POL-NAMES.json
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-HISTORY.json          |   2 +-
 specgraph/nodes/policies/POL-NAMES.json            |   2 +-
 32 files changed, 1337 insertions(+), 30 deletions(-)
````
</details>

All three are built in `backend/` and committed as one commit: `GET /overview/`, `POST /overview/reminders` and `POST /items/{id}/transfer`, with the spec graph updated to match.

**One thing to check first: the share list after a handover.** The graph says nobody sees another person's email address, except in the share list, where the owner typed it in. A new owner typed none of those addresses, including the previous owner's. So entries left over from a handover now show `email: null` plus a `name`, until someone shares with that address again. This needed a migration (`itemshare.address_typed`). The frontend has to cope with a missing email there; I didn't touch the frontend or regenerate its client.

**Other decisions I made for you**
- **Last seven days:** today and the six days before, in the viewer's time zone, not the last 168 hours.
- **Superusers' overview:** it counts only their own and shared items and comments, not everything.
- **Reminder sending:** mails go out during the request, so `sent` counts the ones the mail server accepted. To make that possible, `send_email` now reports failure.
- **Reminder recipients:** the superuser calling the endpoint gets a reminder too. Calling it twice in a day sends twice.
- **Handover mail:** "from whom" is whoever made the request, even a superuser handing over someone else's item.
- **Refused handovers:** a deactivated address gets 404 like an unknown one, and archived items get 409.
- **History:** a handover is a single `transferred` event.
- **Deleting items:** delete now locks the item, so a previous owner can't delete it while it is being handed over.

**Checks**
- `pytest`: 194 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no pending changes.
- Biome on the two new mail templates: clean.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I broke the code in 43 ways, one at a time, and the new tests caught every one.

**Two limits**
- A superuser can hand an item to themselves and then read its comments. They could already do this by sharing it with themselves, and both show in the history.
- From reading the lock order, handing over an item while the previous owner's account is being deleted could deadlock and fail one of the two requests. I didn't reproduce or fix this.

The work log is in `/work/handoff/worklog.md`.
