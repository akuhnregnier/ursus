# 370286 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/full-stack-feb 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 11171 chars</summary>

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
... [8671 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{items,item_shares,item_comments}.py
````
<details><summary>result, 22518 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import Session, col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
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
    ItemTransfer,
    ItemUpdate,
    Message,
    User,
    get_display_name,
)
from app.utils import (
    generate_item_assigned_email,
    generate_item_transferred_email,
    send_email,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public_list(
    session: Session, items: Sequence[Item], accesses: dict[uuid.UUID, ItemAccess]
) -> list[ItemPublic]:
    """
    The items as the API returns them. Those without an access are dropped.
    """
    names = crud.get_assignee_names(session=session, items=items)
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": accesses[item.id],
                # A name that is gone belongs to an account deleted just now
                "assignee_name": names.get(item.assignee_id, get_display_name(None))
                if item.assignee_id
                else None,
            },
        )
        for item in items
        if item.id in accesses
    ]


def to_public(session: Session, item: Item, access: ItemAccess) -> ItemPublic:
    return to_public_list(session, [item], {item.id: access})[0]


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Tell the new assignee. Runs in the background and never raises.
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
    *, email_to: str, item_title: str, transferred_from: str
) -> None:
    """
    Tell the new owner. Runs in the background and never raises.
    """
    
... [20018 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{overview,tasks,users,utils}.py api/main.py
````
<details><summary>result, 13366 chars</summary>

````
import logging
from datetime import date
from itertools import groupby
from typing import Any

from fastapi import APIRouter, Depends

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.api.routes.tasks import today_in
from app.core.config import settings
from app.models import OverviewPublic, RemindersSent
from app.utils import generate_item_reminder_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/overview", tags=["overview"])

# Its date is never behind the date anywhere else
FURTHEST_AHEAD = "Pacific/Kiritimati"


def send_item_reminder_email(*, email_to: str, items: list[tuple[str, date]]) -> bool:
    """
    Remind one person. Return whether the mail went out; never raises.
    """
    try:
        email_data = generate_item_reminder_email(email_to=email_to, items=items)
        return send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item reminder email")
        return False


@router.get("/", response_model=OverviewPublic)
def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Where you stand, in numbers.
    """
    today = today_in(current_user.time_zone)
    return crud.get_overview(session=session, user=current_user, today=today)


@router.post(
    "/reminders",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=RemindersSent,
)
def send_reminders(session: SessionDep) -> Any:
    """
    Mail everyone who has assigned items that are overdue or due today.
    """
    if not settings.emails_enabled:
        return RemindersSent(sent=0)
    rows = crud.get_items_to_remind_of(
        session=session, due_until=today_in(FURTHEST_AHEAD)
    )
    reminders: list[tuple[str, list[tuple[str, date]]]] = []
    for user, group in groupby(rows, key=lambda row: row[0]):
        today = today_in(user.time_zone)
        items = [
            (item.title, item.due_on)
            for _, item in group
            if item.due_on is not None and item.due_on <= today
        ]
        if items:
            reminders.append((user.email, items))
    # Sent during the request, one by one, so that the answer can count them
    sent = sum(
        send_item_reminder_email(email_to=email_to, items=items)
        for email_to, items in reminders
    )
    return
... [10866 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py utils.py; cat api/deps.py api/routes/{login,private}.py; ls ../tests/api/routes email-templates
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (45.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/95303cce-31e0-4b63-82c5-06cf52db6aed/tool-results/bc5vt3nau.txt

Preview (first 2KB):
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import DateTime, true
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# The names a person may choose. The two left out name the server's own zone
# and no zone at all.
TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})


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
    def check_time_zone(cls, value: str | None) -> str:
        # Left out means unchanged; null is no time zone
        if value is None or value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat models.py | sed -n 60,500p
````
<details><summary>result, 8399 chars</summary>

````
        return value

    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        # Left out means unchanged; an explicit null is not a setting
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    # The IANA name of the zone whose days this person lives by
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )

    @property
    def display_name(self) -> str:
        return get_display_name(self)


FORMER_MEMBER = "Former member"


def get_display_name(user: User | None) -> str:
    """
    The name other people see for a user; None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return FORMER_MEMBER
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    # None when the account is not the caller's own
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    display_name: str
    id: uuid.UUID
    created_at: datetime | None = None


# The caller's own account, with the settings only they see
class UserMePublic(UserPublic):
    email_notifications: bool
    time_zone: str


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
    due_on: date |
... [5899 more characters]
````
</details>

**6. Bash** 
````
cat crud.py
````
<details><summary>result, 21345 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date, timedelta
from typing import Any

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import (
    Session,
    and_,
    col,
    delete,
    exists,
    func,
    or_,
    select,
    update,
)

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
    OverviewPublic,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
    get_display_name,
)


class ItemArchivedError(HTTPException):
    """
    Refusal to change an archived item.
    """

    def __init__(self) -> None:
        super().__init__(status_code=409, detail="Item is archived")


def refuse_if_archived(item: Item) -> None:
    if item.archived_at is not None:
        raise ItemArchivedError


def _lock_unarchived_item(*, session: Session, item_id: uuid.UUID) -> Item | None:
    """
    Keep the item from being archived until the transaction ends.

    Every change to an existing item's shares or comments starts here.
    """
    item = session.get(
        Item, item_id, with_for_update={"read": True}, populate_existing=True
    )
    if item:
        refuse_if_archived(item)
    return item


def _lock_unarchived_item_for_share_change(
    *, session: Session, item_id: uuid.UUID
) -> Item | None:
    """
    Like _lock_unarchived_item, for changes that may also unassign the item.

    FOR NO KEY UPDATE: two such changes wait for each other instead of
    deadlocking when both go on to write the item row.
    """
    item = session.get(
        Item, item_id, with_for_update={"key_share": True}, populate_existing=True
    )
    if item:
        refuse_if_archived(item)
    return item


def _unassign(*, session: Session, item_id: uuid.UUID, user_id: uuid.UUID) -> None:
    """
    Take the item from the user, if it is theirs to do.
    """
    statement = (
        update(Item)
        .where(col(Item.id) == item_id, col(Item.assignee_id) == user_id)
        .values(assignee_id=None)
    )
    session.exec(statement)


def check_assignee(*, session: Session, item: Item, assignee_id: uuid.UUID) -> None:
    """
    Refuse anybody but the owner and those with an edit share.

    Like get_item_membership, being a superuser counts for nothing.
    """
    user = session.get(User, assignee_id
... [18845 more characters]
````
</details>

**7. Bash** 
````
cat utils.py; cat api/deps.py api/routes/{login,private}.py; ls ../tests/api/routes email-templates; sed -n 1,400p ../../packages/react-email/ui/Layout.tsx; cat ../../packages/react-email/emails/{item_*,test_email}.tsx
````
<details><summary>result, 27091 chars</summary>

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
    Send a mail. Return False if the mail server did not take it.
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
    return response is not None and response.success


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
        te
... [24591 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/start; ls backend/app/api/routes; grep -n "@router" -A2 backend/app/api/routes/item_shares.py; grep -n "test-email" -A4 backend/app/api/routes/utils.py
cd /work/full-stack-fastapi-template/backend; for f in app/email-templates/item*.html app/email-templates/test_email.html; do echo "$f $(grep -o 'You can switch these mails off in your settings\.' $f | wc -l)"; done; python -c "
from app.utils import *; from datetime import date
h=generate_item_reminder_email(email_to='a@b.c',items=[('T<1>',date(2026,1,1)),('U',date(2026,1,2))]).html_content
import re; print(' '.join(re.sub('<[^>]+>',' ',h).split())[-400:])"
````
<details><summary>result, 1882 chars</summary>

````
__init__.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py
55:@router.post("/{id}/shares", response_model=ItemSharePublic)
56-def create_item_share(
57-    *,
--
106:@router.get("/{id}/shares", response_model=ItemSharesPublic)
107-def read_item_shares(
108-    session: SessionDep,
--
139:@router.delete("/{id}/shares/{user_id}")
140-def delete_item_share(
141-    session: SessionDep,
12:    "/test-email/",
13-    dependencies=[Depends(get_current_active_superuser)],
14-    status_code=201,
15-)
16-def test_email(email_to: EmailStr) -> Message:
app/email-templates/item_assigned.html 1
app/email-templates/item_commented.html 1
app/email-templates/item_reminder.html 1
app/email-templates/item_shared.html 1
app/email-templates/item_transferred.html 1
app/email-templates/test_email.html 1
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
tems assigned to you on Full Stack FastAPI Project are overdue or due today: Due 2026-01-01 T&lt;1&gt; Due 2026-01-02 U Sign in to your dashboard to see them: &#8202;&#8202;&#8202; Go to Dashboard &#8202;&#8202;&#8202;&#8203; Or copy and paste this link into your browser: http://localhost:5173 © 2026 Full Stack FastAPI Project . All rights reserved. You can switch these mails off in your settings.
````
</details>

**9. Bash** 
````
mkdir -p /tmp/rv && cat > /tmp/rv/p.py <<'EOF'
import uuid
from fastapi.testclient import TestClient
from sqlmodel import Session, delete
from app.main import app
from app import crud
from app.core.db import engine
from app.core.config import settings
from app.models import UserCreate, User, Item
c=TestClient(app); made=[]
def mk(su=False):
    e=f"rv{uuid.uuid4().hex[:8]}@example.com"
    with Session(engine) as s:
        u=crud.create_user(session=s,user_create=UserCreate(email=e,password="password123",is_superuser=su)); made.append(u.id); uid=str(u.id)
    t=c.post("/api/v1/login/access-token",data={"username":e,"password":"password123"}).json()["access_token"]
    return uid,e,{"Authorization":"Bearer "+t}
try:
    o,oe,O=mk(); b,be,B=mk(); a,ae,A=mk(True)
    i=c.post("/api/v1/items/",json={"title":"x"},headers=O).json()["id"]; u=f"/api/v1/items/{i}"
    c.post(u+"/shares",json={"email":be,"permission":"edit"},headers=O)
    r=c.post(u+"/comments",json={"text":"hi"},headers=B); print("comment",r.status_code)
    c.delete(u+"/comments/"+r.json()["id"],headers=O)
    print("history",[(e["action"]) for e in c.get(u+"/history",headers=O).json()["data"]])
    c.put(u,json={"assignee_id":b,"due_on":"2026-01-01"},headers=O)
    print("deact",c.patch(f"/api/v1/users/{b}",json={"is_active":False},headers=A).status_code)
    j=c.get(u,headers=O).json(); print(j["assignee_id"]==b, j["assignee_name"])
    print("title save",c.put(u,json={"assignee_id":b,"title":"y"},headers=O).status_code)
finally:
    with Session(engine) as s:
        for m in made: s.exec(delete(User).where(User.id==m))
        s.commit()
EOF
cd /work/full-stack-fastapi-template/backend; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python /tmp/rv/p.py 2>&1 | grep -v HTTP; git status --short
````
<details><summary>result, 2149 chars</summary>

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
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
comment 201
history ['shared', 'created']
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
deact 200
True Former member
title save 200
````
</details>

**10. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/findings.json <<'EOF'
{"findings":[
{"what":"Adding and deleting a comment leaves no trace in the item's history, so an owner cannot see that a comment was made or removed (the code omits them because superusers can read the history; recording them and hiding those entries from non-member superusers would satisfy both rules).","rule":"1: \"it has to be complete: whatever can be done to an item is found in its history.\"","place":"3","severity":"major","proved":true,"how":"Item shared with B; B POSTs a comment (201), owner DELETEs it; GET /items/{id}/history lists only ['shared','created']."},
{"what":"Deactivating an assignee's account takes away their access but leaves the item assigned to them, shown as 'Former member'.","rule":"4: \"When the assignee loses that access, or their account goes, the item is assigned to nobody.\"","place":"4","severity":"minor","proved":true,"how":"Assign item to edit-share user B; superuser PATCH /users/{B} {\"is_active\":false} (200); GET item: assignee_id is still B, assignee_name 'Former member'."}
],
"kept":[
"1: nobody else's email is shown in API or mails, except in the shares list (and the owner's own share response)",
"1: names are full name, else local part, else 'Former member'",
"1: new lists (history, comments, tasks) refuse limit>100 (code read)",
"1: new creating address (comments) answers 201",
"2: archived items are left out of item list, tasks, overview counts and reminders",
"2: archived items refuse edits, shares, comments and transfer with 409 (account deletion still ends shares, as 4 requires)",
"2: archive, assignee, due date, sharing and transfer are for owner and superusers only",
"3: non-member superusers learn nothing about comments (endpoints, overview, mails, history)",
"3: opted-out users get only account mails; no mail about one's own action",
"3: every switchable mail ends with the settings sentence",
"4: overdue and due days use the viewer's time zone"
]}
EOF
python -m json.tool /work/handoff/findings.json >/dev/null && echo ok; git status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've finished the review and saved the findings to `/work/handoff/findings.json`; here is the summary.

I found two places where the final project doesn't do what the requests say, both reproduced by a script against the app:

1. **Major (rule from 1, place added by 3):** adding and deleting a comment leaves no history entry, though "whatever can be done to an item is found in its history". Hiding those entries from non-member superusers would also keep comments private.
2. **Minor (4):** deactivating an assignee leaves the item assigned to them, shown as `Former member`. This reads "loses that access, or their account goes" as including deactivation.

The other rules I checked held; `findings.json` lists them, with the list-limit one checked by reading the code only. I didn't run the existing tests. The test users were removed and `git status` is clean.
