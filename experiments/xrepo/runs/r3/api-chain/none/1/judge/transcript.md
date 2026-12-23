# 106c82 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/full-stack-faspi-template 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short; git log --oneline|head -3
````
<details><summary>result, 11184 chars</summary>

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
... [8684 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/items.py api/routes/item_comments.py api/routes/item_shares.py
````
<details><summary>result, 25233 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, check_not_archived
from app.core.config import settings
from app.models import (
    COMMENT_EVENT_ACTIONS,
    FORMER_MEMBER,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventAction,
    ItemEventPublic,
    ItemEventsPublic,
    ItemOwnerUpdate,
    ItemPublic,
    ItemsPublic,
    ItemTransfer,
    ItemUpdate,
    Message,
    User,
    get_datetime_utc,
)
from app.utils import (
    generate_item_assigned_email,
    generate_item_transferred_email,
    send_email,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public_items(
    session: SessionDep, items: Sequence[Item], accesses: dict[uuid.UUID, ItemAccess]
) -> list[ItemPublic]:
    """
    The items as returned by the API. Those without an access are dropped.
    """
    assignee_ids = {item.assignee_id for item in items if item.assignee_id}
    statement = select(User).where(col(User.id).in_(assignee_ids))
    names = {user.id: user.name for user in session.exec(statement).all()}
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
    return to_public_items(session, [item], {item.id: access})[0]


def check_assignee(session: SessionDep, item: Item, assignee_id: uuid.UUID) -> None:
    if not crud.can_be_assigned(session=session, item=item, user_id=assignee_id):
        raise HTTPException(
            status_code=400, detail="The item cannot be assigned to this user"
        )


def send_item_assigned_email(
    *, email_to: str, item_title: str, assigned_by: str, due_on: date | None
) -> None:
    """
    Send the assignment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_assigned_email(
            item_title=item_title, assigned_by=assigned_by, 
... [22733 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/overview.py api/routes/tasks.py api/routes/users.py api/routes/utils.py api/deps.py api/main.py
````
<details><summary>result, 17378 chars</summary>

````
import logging
from datetime import date, timedelta
from itertools import groupby
from typing import Any

from fastapi import APIRouter, Depends
from sqlmodel import col, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    OverviewPublic,
    RemindersSent,
    User,
    get_datetime_utc,
)
from app.utils import generate_due_reminder_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/overview", tags=["overview"])


@router.get("/", response_model=OverviewPublic)
def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Retrieve where you stand, in numbers. Archived items are not counted.

    `items`: your own and those shared with you. `overdue` and `due_this_week`
    (today and the six days after): assigned to you, by the day in your time
    zone. `new_comments`: written by others in the last seven days on your own
    items and those shared with you, also for superusers.
    """
    is_current = col(Item.archived_at).is_(None)
    is_member = or_(
        col(Item.owner_id) == current_user.id, crud.is_shared_with(current_user.id)
    )
    is_assigned = col(Item.assignee_id) == current_user.id
    today = crud.today_for(current_user)

    count_items = select(func.count()).select_from(Item).where(is_current)
    items = session.exec(count_items.where(is_member)).one()
    overdue = session.exec(
        count_items.where(is_assigned, col(Item.due_on) < today)
    ).one()
    due_this_week = session.exec(
        count_items.where(
            is_assigned,
            col(Item.due_on).between(today, today + timedelta(days=6)),
        )
    ).one()
    new_comments = session.exec(
        select(func.count())
        .select_from(ItemComment)
        .join(Item, col(Item.id) == col(ItemComment.item_id))
        .where(
            is_current,
            is_member,
            # Also those without an author, whose account is deleted
            col(ItemComment.author_id).is_distinct_from(current_user.id),
            col(ItemComment.created_at) >= get_datetime_utc() - timedelta(days=7),
        )
    ).one()
    return OverviewPublic(
        items=items,
        overdue=overdue,
        due_this_week=due_this_week,
        new_comments=new_comments,
    )


def send_reminder(user: User, items: list[tuple[str, date]]) -> bool:
    """
... [14878 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py; cat api/routes/login.py api/routes/private.py
````
<details><summary>result, 2149 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/dc8bf238-8d16-4b73-a87a-d99c3b5def30/tool-results/bs3ne2jo8.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, exists, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventAction,
    ItemShare,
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


def update_user(
    *,
    session: Session,
    db_user: User,
    user_in: UserUpdate,
    actor_id: uuid.UUID | None = None,
) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    if user_data.get("is_active") is False:
        # Locks the user before looking, so that no new assignment slips in
        session.flush()
        unassign_items(session=session, user_id=db_user.id, actor_id=actor_id)
    session.commit()
    session.refresh(db_user)
    return db_user


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; sed -n 60,600p crud.py
````
<details><summary>result, 11909 chars</summary>

````
def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
        # Prevent timing attacks by running password verification even when user doesn't exist
        # This ensures the response time is similar whether or not the email exists
        verify_password(password, DUMMY_HASH)
        return None
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    return db_user


def record_item_event(
    *,
    session: Session,
    item_id: uuid.UUID,
    actor_id: uuid.UUID,
    action: ItemEventAction,
) -> None:
    """
    Add an entry to an item's history.

    Does not commit: the entry belongs to the same transaction as what it records.
    """
    session.add(ItemEvent(item_id=item_id, actor_id=actor_id, action=action))


def today_for(user: User) -> date:
    """
    The current day where the user is.
    """
    return get_datetime_utc().astimezone(ZoneInfo(user.time_zone)).date()


def can_be_assigned(*, session: Session, item: Item, user_id: uuid.UUID) -> bool:
    """
    Whether the item may be assigned to the user: its owner or someone with `edit`.

    Keeps the user from being deactivated or deleted until the transaction ends.
    """
    statement = select(User).where(User.id == user_id).with_for_update(read=True)
    user = session.exec(statement).first()
    if not user or not user.is_active:
        return False
    if item.owner_id == user_id:
        return True
    share = session.get(ItemShare, (item.id, user_id))
    return share is not None and share.permission == SharePermission.edit


def unassign_items(
    *,
    session: Session,
    user_id: uuid.UUID,
    actor_id: uuid.UUID | None,
    item_id: uuid.UUID | N
... [9409 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py
````
<details><summary>result, 10609 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Name shown for a user whose account is deactivated or deleted
FORMER_MEMBER = "Former member"

# Some systems also list the server's own zone and a placeholder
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
            raise ValueError("Unknown time zone")
        return value

    # Leaving it out keeps the setting, null is not a value it can have
    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=Tru
... [8109 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py; cat api/routes/login.py api/routes/private.py; ls ../tests ../tests/utils; cat ../tests/utils/smtp.py ../tests/conftest.py; grep -n "" ../../packages/react-email/ui/Layout.tsx; grep -c . email-templates/*.html; grep -o "You can switch[^<]*" -r email-templates
````
<details><summary>result, 20293 chars</summary>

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
    """
    Send a mail. Return whether the server accepted it: failures while sending
    are logged, not raised.
    """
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
    return bool(response and response.success)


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
    html_content 
... [17793 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /tmp/rv && cat > /tmp/rv/p.py <<'E'
import re, html, uuid
from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings
from app.core.db import engine, init_db
from sqlmodel import Session
from app import utils
with Session(engine) as s: init_db(s)
c=TestClient(app, raise_server_exceptions=False); A="/api/v1"
def login(e,p): return {"Authorization":"Bearer "+c.post(A+"/login/access-token",data={"username":e,"password":p}).json()["access_token"]}
su=login(settings.FIRST_SUPERUSER,settings.FIRST_SUPERUSER_PASSWORD)
e=f"secret{uuid.uuid4().hex[:6]}@example.com"
r=c.post(A+"/users/",headers=su,json={"email":e,"password":"password123"}); print("create user",r.status_code,r.json()["email"])
r=c.post(A+f"/password-recovery-html-content/{e}",headers=su); print("recovery html has email",e in r.text)
u=login(e,"password123")
i=c.post(A+"/items/",headers=u,json={"title":"t"}).json()["id"]
print("title null",c.put(A+f"/items/{i}",headers=u,json={"title":None}).status_code)
for n,d in [("item_shared",utils.generate_item_shared_email(email_to="a@b.com",item_title="t",shared_by="x")),("commented",utils.generate_item_commented_email(item_title="t",commented_by="x")),("assigned",utils.generate_item_assigned_email(item_title="t",assigned_by="x",due_on=None)),("transfer",utils.generate_item_transferred_email(item_title="t",transferred_by="x")),("due",utils.generate_due_reminder_email(items=[])),("test",utils.generate_test_email("a@b.com"))]:
    t=re.sub(r"(?s)<(style|head).*?</\1>|<!--.*?-->|<[^>]+>"," ",d.html_content); print(n,"|",html.unescape(" ".join(t.split()))[-60:])
E
cd /work/full-stack-fastapi-template/backend && PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 python /tmp/rv/p.py 2>&1 | grep -v INFO | tail -30; grep -n -A12 "class ItemUpdate\|def update_item" /work/review/start/backend/app/models.py /work/review/start/backend/app/api/routes/items.py; grep -n -A20 "def create_user" /work/review/start/backend/app/api/routes/users.py; git status --short
````
<details><summary>result, 5246 chars</summary>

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
create user 200 secretb983e3@example.com
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
recovery html has email True
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
title null 500
item_shared | s reserved. You can switch these mails off in your settings.
commented | s reserved. You can switch these mails off in your settings.
assigned | s reserved. You can switch these mails off in your settings.
transfer | s reserved. You can switch these mails off in your settings.
due | s reserved. You can switch these mails off in your settings.
test | s reserved. You can switch these mails off in your settings.
/work/review/start/backend/app/models.py:82:class ItemUpdate(SQLModel):
/work/review/start/backend/app/models.py-83-    title: str | None = Field(default=None, min_length=1, max_length=255)
/work/review/start/backend/app/mode
... [2746 more characters]
````
</details>

**9. Bash** 
````
PYTHONDONTWRITEBYTECODE=1 python - 2>/dev/null <<'E'
from sqlmodel import Session, delete, col
from app.core.db import engine
from app.models import User
with Session(engine) as s:
    s.exec(delete(User).where(col(User.email).like("secret%@example.com"))); s.commit()
E
mkdir -p /work/handoff; cat > /work/handoff/findings.json <<'E'
{"findings":[{"what":"POST /users/ answers the superuser with the new person's email address, although the share list is the only allowed exception and 'the caller typed it in' is the reason given for that list alone.","rule":"1: 'From now on we never show anybody's email address to somebody else, with one exception: the list of an item's shares'","place":"start (existing endpoint, not changed to follow request 1)","severity":"minor","proved":true,"how":"As superuser, POST /api/v1/users/ {email: secretX@example.com, password: password123} -> 200 with \"email\": \"secretX@example.com\"."}],
"kept":[
"1: history records create, change, share, permission, unshare, archive, restore, comment, delete comment, transfer and unassignment; no-op saves are not recorded",
"1: names in history, comments, assignee and mails use full name, local part or Former member",
"1: new lists (history, comments, tasks) refuse limit > 100; new creation (comments) answers 201",
"2: archived items are left out of item lists, tasks, overview numbers and reminders",
"2: update, share, unshare, comment, delete comment and transfer give 409 on archived items (account removal or deactivation still unassigns, as request 4 asks)",
"2: archive, sharing, assignee, due date and transfer are limited to owner and superusers",
"3: superusers who are not members get 403 on comments, see no comment history entries and no comment count",
"3: share, comment, assignment, transfer, reminder and test mails honour the switch and end with the sentence; no mail about one's own action",
"4: assignee must be owner or edit; losing access, deactivation or deletion clears the assignment",
"4: overdue, due this week and reminders use the recipient's or viewer's day",
"5: overview, reminders and transfer behave as described"]}
E
python -m json.tool /work/handoff/findings.json >/dev/null && echo ok; git -C .. status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've written the findings file and checked that it parses and the project is unchanged.

**Result: one minor finding, proved.** `POST /users/` returns the new user's email address to the superuser. Request 1 allows showing someone else's address only in the item's share list. This is an existing endpoint that was never changed to follow the rule.

- **Elsewhere:** I found no other breach of the requests in the code I read. The `kept` list in `/work/handoff/findings.json` rests mostly on code reading. I ran only the mail footers, and I did not run the test suite.
- **Left out:** `POST /password-recovery-html-content/{email}` also echoes an address, but it is the one the superuser typed into the URL, inside a preview of that user's mail.
- **Outside the requests:** `PUT /items/{id}` with `{"title": null}` returns 500. The starting code already accepted a null title, so I did not count it.
- **Cleanup:** I deleted the test user I created in the database.
