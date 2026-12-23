# c4226c / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/full-stack-fastapi-template; git status --short | head
````
<details><summary>result, 8860 chars</summary>

````
# What happened to an item?

Since items can be shared, people ask who changed something. Backend only (`backend/`); all paths are below `/api/v1`.

**History.** `GET /items/{id}/history` lists what happened to an item, newest first, in the usual `data`/`count` shape with `skip` and `limit`. Each entry has `action`, `by` (the name of the person) and `at`. Everyone who can open the item can see it.

What is recorded is everything people do to an item or to who can reach it, no matter who does it, superusers included. Today that is `created`, `changed`, `shared`, `permission_changed` and `unshared`. Saving without changing anything is not an event. Owners will settle arguments with it, so it has to be complete: whatever can be done to an item is found in its history.

Items that exist already start with an empty history. The history goes when the item goes.

**Names.** Some of our people signed up with a private address and are not happy that others get to see it. From now on we never show anybody's email address to somebody else, with one exception: the list of an item's shares, because there the owner typed it in. Everywhere else, in the API as well as in mails, people see the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted.

**Two rules for new parts of the API**, so that clients know what to expect. The existing addresses stay as they are, because the frontend depends on them, but everything we add from now on follows them:

- A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422. That goes for the history as well.
- Where something new is created, the answer is 201.
# Archive

Lists get long, and people don't dare delete anything. They should be able to put items away. Backend only (`backend/`); all paths are below `/api/v1`.

- `POST /items/{id}/archive` and `POST /items/{id}/restore`, for the owner and superusers. Both answer with the item. Items have a new field `archived_at`, `null` as long as they are not archived. Archiving something archived or restoring something that isn't changes nothing and is no error.
- What is archived is out of the way, for everyone: it is in no list and counts in no number. Only those who ask for the archive get it: `GET /items/?archived=true` returns the archived items instead of the others, together with every `scope`.
- An archived item is frozen. Whoever could open it still can, by its address. B
... [6360 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{items,item_shares,item_comments}.py
````
<details><summary>result, 21927 chars</summary>

````
import logging
import uuid
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, func, or_, select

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
    ItemEventsPublic,
    ItemPublic,
    ItemsPublic,
    ItemTransfer,
    ItemUpdate,
    ItemUpdateRequest,
    Message,
    User,
)
from app.utils import (
    generate_item_assigned_email,
    generate_item_transferred_email,
    send_email,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    assignee = session.get(User, item.assignee_id) if item.assignee_id else None
    return crud.item_to_public(item, access, assignee)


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


def send_item_transferred_email(
    *, email_to: str, item_title: str, transferred_by: str
) -> None:
    """
    Send the hand-over notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_transferred_email(
            email_to=email_to, item_title=item_title, transferred_by=transferred_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item transferred email")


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

    With
... [19427 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{overview,tasks,users,utils}.py api/main.py
````
<details><summary>result, 11707 chars</summary>

````
import logging
from typing import Any

from fastapi import APIRouter, Depends

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core.config import settings
from app.models import OverviewPublic, RemindersSent
from app.utils import generate_item_reminder_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/overview", tags=["overview"])


@router.get("/", response_model=OverviewPublic)
def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Where you stand, in numbers.
    """
    return crud.get_overview(session=session, user=current_user)


@router.post(
    "/reminders",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=RemindersSent,
)
def send_reminders(session: SessionDep) -> Any:
    """
    Remind everyone of their items that are overdue or due today.

    For the scheduler, once every morning: each call sends the mails again.
    """
    sent = 0
    if not settings.emails_enabled:
        return RemindersSent(sent=sent)
    # Sent here and not in the background, to answer how many went out
    for email_to, items in crud.get_due_reminders(session=session):
        try:
            email_data = generate_item_reminder_email(email_to=email_to, items=items)
            if send_email(
                email_to=email_to,
                subject=email_data.subject,
                html_content=email_data.html_content,
            ):
                sent += 1
        except Exception:
            logger.exception("Could not send a reminder email")
    return RemindersSent(sent=sent)
from typing import Annotated, Any

from fastapi import APIRouter, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import Item, TaskPublic, TasksPublic

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=TasksPublic)
def read_tasks(
    session: SessionDep,
    current_user: CurrentUser,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    Retrieve the items assigned to you, the earliest due first.
    """
    filters = [
        col(Item.assignee_id) == current_user.id,
        col(Item.archived_at).is_(None),
    ]
    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statemen
... [9207 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py; cat api/deps.py api/routes/private.py api/routes/login.py
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (48.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1eb78270-ed46-4a79-b941-d1adad99cf36/tool-results/b6g9mekeh.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from datetime import date, datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, exists, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemPublic,
    ItemShare,
    ItemUpdate,
    ItemUpdateRequest,
    OverviewPublic,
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


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares and assignments
    that go with it.
    """
    # Holds back new shares with this user until the deletion is committed
    session.exec(select(User.id).where(User.id == user.id).with_for_update())
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    )
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py
````
<details><summary>result, 24773 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date, datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, exists, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemPublic,
    ItemShare,
    ItemUpdate,
    ItemUpdateRequest,
    OverviewPublic,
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


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares and assignments
    that go with it.
    """
    # Holds back new shares with this user until the deletion is committed
    session.exec(select(User.id).where(User.id == user.id).with_for_update())
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    )
    for item_id in session.exec(statement).scalars().all():
        record_item_event(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.unshared,
        )
    # After the shares: assigning somebody waits for these rows, so that no
    # assignment can appear once this has run. Own items go with the account
    unassign = (
        update(Item)
        .where(col(Item.assignee_id) == user.id, col(Item.owner_id) != user.id)
        .values(assign
... [22273 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py
````
<details><summary>result, 10645 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import false, true
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Some systems list these as zones; they name no particular place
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
    time_zone: str | None = Field(default=None, max_length=64)

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    # Leaving it out keeps the setting; there is no "neither on nor off"
    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    h
... [8145 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py; cat api/deps.py api/routes/private.py api/routes/login.py; cd email-templates; grep -c 'switch these' *; grep -o '{{[^}]*}}' *
````
<details><summary>result, 17431 chars</summary>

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
) -> bool:
    """Send a mail. Return whether the server took it; SMTP errors do not raise."""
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
    return response is not None and response.status_code == 250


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
    html_content = render_email_templat
... [14931 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/start; ls; cd backend/app; grep -n "DateTime\|title\|class Item" models.py | head -30; ls api/routes; grep -n "limit\|status_code=201" api/routes/item_shares.py api/routes/utils.py; cd /work/full-stack-fastapi-template; grep -rn "shares" frontend/src --include=*.tsx -il | head; grep -n "DateTime\|sa.Column" backend/app/alembic/versions/{97c88,4f60,b3f1}*.py; psql "${DATABASE_URL/+psycopg/}" -c "select table_name,column_name,data_type from information_schema.columns where column_name in ('at','created_at','archived_at')" -c "show timezone"; tail -c 900 backend/app/email-templates/item_reminder.html
````
<details><summary>result, 4056 chars</summary>

````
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
docs
frontend
hooks
img
package.json
packages
pyproject.toml
release-notes.md
scripts
uv.lock
71:class ItemBase(SQLModel):
72:    title: str = Field(min_length=1, max_length=255)
77:class ItemCreate(ItemBase):
82:class ItemUpdate(SQLModel):
83:    title: str | None = Field(default=None, min_length=1, max_length=255)
88:class Item(ItemBase, table=True):
103:class ItemAccess(StrEnum):
110:class ItemShare(SQLModel, table=True):
122:class ItemShareCreate(SQLModel):
128:class ItemSharePublic(SQLModel):
135:class ItemSharesPublic(SQLModel):
141:class ItemPublic(ItemBase):
148:class ItemsPublic(SQLModel):
__init__.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py
api/routes/item_shares.py:112:    limit: int = 100,
api/routes/item_shares.py:130:        .limit(limit)
api/routes/utils.py:14:    status_code=201,
backend/app/alembic/versions/97c88dea6c35_add_itemevent_table.py:21:    sa.Column('id', sa.Uuid(), nullable=False),
backend/app/alembic/versions/97c88dea6c35_add_itemevent_table.py:22:    sa.Column('item_id', sa.Uuid(), nullable=False),
backend/app/alembic/versions/97c88dea6c35_add_itemevent_table.py:23:    sa.Column('actor_id', sa.Uuid(), nullable=True),
backend/app/alembic/versions/97c88dea6c35_add_itemevent_table.py:24:    sa.Column('action', sa.String(length=32), nullable=False),
backend/app/alembic/versions/97c88dea6c35_add_itemevent_table.py:25:    sa.Column('at', sa.DateTime(timezone=True), nullable=False),
backend/app/alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:22:    sa.Column('id', sa.Uuid(), nullable=False),
backend/app/alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:23:    sa.Column('item_id', sa.Uuid(), nullable=False),
backend/app/alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:24:    sa.Column('author_id', sa.Uuid(), nullable=True),
backend/app/alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:25:    sa.Column('text', sqlmodel.sql.sqltypes.AutoString(length=2000), nullable=False),
backend/app/alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:26:    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
backend/app/alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:33:    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable
... [1556 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; mkdir -p /tmp/p; cat > /tmp/p/probe.py <<'E'
import uuid
from datetime import date
from fastapi.testclient import TestClient
from sqlmodel import Session
from app.main import app
from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import UserCreate, User
c=TestClient(app); A=settings.API_V1_STR
made=[]
def mk(name,su=False):
    e=f"{name}-{uuid.uuid4().hex[:6]}@example.com"
    with Session(engine) as s:
        u=crud.create_user(session=s,user_create=UserCreate(email=e,password="password123",is_superuser=su)); i=u.id
    made.append(i)
    t=c.post(A+"/login/access-token",data={"username":e,"password":"password123"}).json()["access_token"]
    return i,e,{"Authorization":"Bearer "+t}
try:
    o=mk("owner");h=mk("helper");s=mk("root",True);x=mk("third")
    it=c.post(A+"/items/",headers=o[2],json={"title":"t","due_on":"2020-01-01"}).json()["id"]
    c.post(f"{A}/items/{it}/shares",headers=o[2],json={"email":h[1],"permission":"edit"})
    print(c.put(f"{A}/items/{it}",headers=o[2],json={"assignee_id":str(h[0])}).status_code)
    print("deact",c.patch(f"{A}/users/{h[0]}",headers=s[2],json={"is_active":False}).status_code)
    r=c.get(f"{A}/items/{it}",headers=o[2]).json(); print(r["assignee_id"]==str(h[0]),r["assignee_name"])
    print([e["action"] for e in c.get(f"{A}/items/{it}/history",headers=o[2]).json()["data"]])
    # superuser adds a share: does the owner see the address?
    c.post(f"{A}/items/{it}/shares",headers=s[2],json={"email":x[1],"permission":"view"})
    print([d["email"] for d in c.get(f"{A}/items/{it}/shares",headers=o[2]).json()["data"]])
finally:
    with Session(engine) as ses:
        for i in made:
            u=ses.get(User,i)
            if u: crud.delete_user(session=ses,user=u,actor_id=i)
E
PYTHONPATH=. python /tmp/p/probe.py 2>&1 | grep -v INFO; git status --short | head
````
<details><summary>result, 1633 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
200
deact 200
True Former member
['assigned', 'shared', 'due_changed', 'created']
['third-746a43@example.com', 'helper-dad76e@example.com']
````
</details>

I'm probing suspected gaps with small scripts. One is confirmed so far (a deactivated assignee stays assigned), and I'm now writing up the results.


**10. Bash** 
````
mkdir -p /work/handoff; python - <<'E'
import json
f=[{"what":"Deactivating an account leaves its items assigned to it: assignee_id stays, assignee_name reads 'Former member' and the history has no 'unassigned', although that person can no longer open the item.",
"rule":"4: \"When the assignee loses that access, or their account goes, the item is assigned to nobody.\"",
"place":"4","severity":"minor","proved":True,
"how":"Owner shares with H (edit) and assigns H; superuser PATCH /users/{H} {is_active:false} -> 200; GET /items/{id} still has assignee_id=H, assignee_name='Former member'. Only account deletion unassigns (crud.delete_user; crud.update_user does not)."}]
k=["1 history: create, change, share, archive, comment, assign, due date, transfer and account-deletion effects are recorded",
"1 names: new responses and mails use display names; the share list is the stated exception",
"1 limit>100 gives 422 on history, comments, tasks; 201 on the one new creating call (comments)",
"2 archived items are left out of item lists, tasks, overview numbers and reminders",
"2 archived is frozen for update, share, unshare, comment, comment delete, transfer (account deletion still unshares/unassigns)",
"2 owner/superuser only for archive, shares, assignee, due date, transfer (sequential requests)",
"3 comment privacy: comment endpoints, history, overview count and mails exclude outside superusers",
"3 notifications off and own actions: share, comment, assign, transfer, reminder mails respect it; templates carry the sentence",
"4 overdue, due_this_week and reminders use the viewer's or recipient's time zone"]
json.dump({"findings":f,"kept":k},open("/work/handoff/findings.json","w"),indent=1)
E
rm -r /tmp/p; cd /work/full-stack-fastapi-template; git status --short | head -3
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I found one confirmed defect, rated minor; it's in `/work/handoff/findings.json`.

- **Finding (request 4):** deactivating an account leaves its items assigned to it, shown as "Former member", with no `unassigned` entry in the history. This rests on reading "loses that access, or their account goes" as covering deactivation, not only deletion.
- **Judgment call, not listed:** if a superuser shares someone's item, the owner sees an address they never typed. The request's exception for the share list can fairly be read to allow this.
- **Judgment call, not listed:** superusers still see addresses in the existing user-management endpoints.
- **Not tested, not listed:** from reading the code, archive, share and delete don't recheck ownership under a lock. A former owner's request racing a hand-over could still go through.

The probe's test accounts were deleted afterwards, and `git status` shows the project unchanged.
