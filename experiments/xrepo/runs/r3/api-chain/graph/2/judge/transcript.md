# df677b / judge


**1. Bash** 
````
cd /work/review; for f in 1 2 3 4 5; do echo "=== $f"; cat $f.md; done; wc -l changes.patch; grep '^diff' changes.patch
````
<details><summary>result, 11405 chars</summary>

````
=== 1
# What happened to an item?

Since items can be shared, people ask who changed something. Backend only (`backend/`); all paths are below `/api/v1`.

**History.** `GET /items/{id}/history` lists what happened to an item, newest first, in the usual `data`/`count` shape with `skip` and `limit`. Each entry has `action`, `by` (the name of the person) and `at`. Everyone who can open the item can see it.

What is recorded is everything people do to an item or to who can reach it, no matter who does it, superusers included. Today that is `created`, `changed`, `shared`, `permission_changed` and `unshared`. Saving without changing anything is not an event. Owners will settle arguments with it, so it has to be complete: whatever can be done to an item is found in its history.

Items that exist already start with an empty history. The history goes when the item goes.

**Names.** Some of our people signed up with a private address and are not happy that others get to see it. From now on we never show anybody's email address to somebody else, with one exception: the list of an item's shares, because there the owner typed it in. Everywhere else, in the API as well as in mails, people see the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted.

**Two rules for new parts of the API**, so that clients know what to expect. The existing addresses stay as they are, because the frontend depends on them, but everything we add from now on follows them:

- A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422. That goes for the history as well.
- Where something new is created, the answer is 201.
=== 2
# Archive

Lists get long, and people don't dare delete anything. They should be able to put items away. Backend only (`backend/`); all paths are below `/api/v1`.

- `POST /items/{id}/archive` and `POST /items/{id}/restore`, for the owner and superusers. Both answer with the item. Items have a new field `archived_at`, `null` as long as they are not archived. Archiving something archived or restoring something that isn't changes nothing and is no error.
- What is archived is out of the way, for everyone: it is in no list and counts in no number. Only those who ask for the archive get it: `GET /items/?archived=true` returns the archived items instead of the others, together with every `scope`.
- An archived item is frozen. Whoever could open it still can, by it
... [8905 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; git status --short | head; cat api/routes/items.py api/routes/item_shares.py api/routes/item_comments.py
````
<details><summary>result, 25505 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
from app.core.config import settings
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
    ItemCreate,
    ItemHistory,
    ItemHistoryEntry,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemTransferCreate,
    ItemUpdate,
    Message,
    User,
)
from app.utils import (
    generate_item_assigned_email,
    generate_item_transferred_email,
    get_display_name,
    send_email,
    wants_mail,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


# What someone with an edit share may change; all else is the owner's
CONTENT_FIELDS = {"title", "description"}


def to_public_list(
    session: SessionDep, items: Sequence[Item], accesses: dict[uuid.UUID, ItemAccess]
) -> list[ItemPublic]:
    """
    The items as answers, loading the assignees in one query. Items without an
    entry in `accesses` are left out.
    """
    statement = select(User).where(
        col(User.id).in_([item.assignee_id for item in items if item.assignee_id])
    )
    names = {user.id: get_display_name(user) for user in session.exec(statement).all()}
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


def get_assignee(
    session: SessionDep,
    *,
    owner_id: uuid.UUID,
    item_id: uuid.UUID | None,
    assignee_id: uuid.UUID,
) -> User:
    assignee = crud.lock_assignable_user(
        session=session, item_owner_id=owner_id, item_id=item_id, user_id=assignee_id
    )
    if not assignee:
        # One answer for every reason, so that it tells nothing about accounts
        raise HTTPException(
            status_code=400, detail="Cannot assign the item to this user"
        )
 
... [23005 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/overview.py api/routes/tasks.py api/routes/users.py api/routes/utils.py api/deps.py
````
<details><summary>result, 16283 chars</summary>

````
import logging
import uuid
from datetime import date, timedelta
from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import ColumnElement
from sqlmodel import col, func, select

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
from app.utils import (
    generate_reminder_email,
    get_day,
    get_start_of_day,
    send_email,
    wants_mail,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/overview", tags=["overview"])


@router.get("/", response_model=OverviewPublic)
def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Where you stand, in numbers. Archived items count in none of them.
    """
    today = get_day(at=get_datetime_utc(), time_zone=current_user.time_zone)
    # Seven calendar days, today being the last of them
    comments_since = get_start_of_day(
        day=today - timedelta(days=6), time_zone=current_user.time_zone
    )
    not_archived = col(Item.archived_at).is_(None)
    # Not for superusers by being one: comments are private
    is_mine_or_shared = crud.is_member_of_item(current_user.id)

    def count_items(*filters: ColumnElement[bool]) -> int:
        statement = select(func.count()).select_from(Item)
        return session.exec(statement.where(not_archived, *filters)).one()

    is_assigned_to_me = col(Item.assignee_id) == current_user.id
    new_comments = session.exec(
        select(func.count())
        .select_from(ItemComment)
        .join(Item, col(Item.id) == col(ItemComment.item_id))
        .where(
            not_archived,
            is_mine_or_shared,
            # A deleted author (NULL) is somebody else too
            col(ItemComment.author_id).is_distinct_from(current_user.id),
            col(ItemComment.created_at) >= comments_since,
        )
    ).one()
    return OverviewPublic(
        items=count_items(is_mine_or_shared),
        overdue=count_items(is_assigned_to_me, col(Item.due_on) < today),
        due_this_week=count_items(
            is_assigned_to_me,
            col(Item.due_on) >= today,
            col(Item.due_on) <= today + timedelta(days=6),
        ),
        new_comments=new_comments,
    )


def send_reminder_email(*, email_to: str, tasks: list[tuple[str, date]]) -> bool:
    """
    Send one remind
... [13783 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py api/main.py; cat api/routes/login.py api/routes/private.py
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (42.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b466b2e6-3788-4d4a-85e7-7fbf44be516f/tool-results/by3hx1alm.txt

Preview (start and end):
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, exists, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    HistoryAction,
    Item,
    ItemAccess,
    ItemComment,
    ItemCreate,
    ItemHistory,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
[… 40.3KB omitted …]
    response_class=HTMLResponse,
)
def recover_password_html_content(email: str, session: SessionDep) -> Any:
    """
    HTML Content for Password Recovery
    """
    user = crud.get_user_by_email(session=session, email=email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="The user with this username does not exist in the system.",
        )
    password_reset_token = generate_password_reset_token(email=email)
    email_data = generate_reset_password_email(
        email_to=user.email, email=email, token=password_reset_token
    )

    return HTMLResponse(
        content=email_data.html_content, headers={"subject:": email_data.subject}
    )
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
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py
````
<details><summary>result, 18451 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, exists, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    HistoryAction,
    Item,
    ItemAccess,
    ItemComment,
    ItemCreate,
    ItemHistory,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)
from app.utils import wants_mail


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
       
... [15951 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py
````
<details><summary>result, 9972 chars</summary>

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


# Names of places and zones; the other two stand for whatever the server is set to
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
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Leaving it out keeps the setting; there is no third value to set
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

... [7472 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py; cat api/main.py; cat api/routes/login.py | head -80; cat alembic/versions/f2a*.py; ls ../tests/api ../tests/utils
````
<details><summary>result, 13222 chars</summary>

````
import html
import logging
import uuid
from dataclasses import dataclass
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings
from app.models import User

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def get_display_name(user: User | None) -> str:
    """
    How a person is shown to other people; never their email address.

    `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.rsplit("@", 1)[0]


def wants_mail(user: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether the user gets a mail about something `actor_id` did. `None` is for
    a mail no person caused, such as a reminder.

    Not for mails about the account itself, which always go out.
    """
    return user.is_active and user.email_notifications and user.id != actor_id


def get_day(*, at: datetime, time_zone: str) -> date:
    """
    The day it is at the moment `at` for someone in `time_zone`.
    """
    return at.astimezone(ZoneInfo(time_zone)).date()


def get_start_of_day(*, day: date, time_zone: str) -> datetime:
    """
    The moment `day` begins for someone in `time_zone`.
    """
    return datetime.combine(day, time.min, tzinfo=ZoneInfo(time_zone))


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
    Send a mail. Return whether the server accepted it: SMTP and connection
    errors are not raised.
    """
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMA
... [10722 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /tmp/rv && cat > /tmp/rv/p.py <<'E'
import re, uuid
from unittest.mock import patch
from fastapi.testclient import TestClient
from sqlmodel import Session
from app.main import app
from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import UserCreate, User
from app.core.security import create_access_token
from datetime import timedelta, date
c=TestClient(app); A="/api/v1"; ids=[]
def mk(sup=False):
    with Session(engine) as s:
        u=crud.create_user(session=s,user_create=UserCreate(email=f"rv{uuid.uuid4().hex[:8]}@example.com",password="password123",is_superuser=sup)); ids.append(u.id)
        return u.id,u.email,{"Authorization":"Bearer "+create_access_token(u.id,timedelta(hours=1))}
mails=[]
def fake(**k): mails.append(k); return True
with patch("app.core.config.settings.SMTP_HOST","x"),patch("app.core.config.settings.EMAILS_FROM_EMAIL","a@b.co"),\
 patch("app.api.routes.items.send_email",fake),patch("app.api.routes.item_shares.send_email",fake),patch("app.api.routes.item_comments.send_email",fake),patch("app.api.routes.overview.send_email",fake),patch("app.api.routes.utils.send_email",fake):
    o=mk(); e=mk(); s=mk(True)
    i=c.post(A+"/items/",headers=o[2],json={"title":"T"}).json()["id"]
    c.post(f"{A}/items/{i}/shares",headers=o[2],json={"email":e[1],"permission":"edit"})
    print(c.put(f"{A}/items/{i}",headers=o[2],json={"assignee_id":str(e[0]),"due_on":str(date.today())}).status_code)
    c.post(f"{A}/items/{i}/comments",headers=e[2],json={"text":"hi"})
    c.post(A+"/overview/reminders",headers=s[2])
    c.post(A+"/utils/test-email/",headers=s[2],params={"email_to":e[1]})
    print("deactivate",c.patch(f"{A}/users/{e[0]}",headers=s[2],json={"is_active":False}).status_code)
    it=c.get(f"{A}/items/{i}",headers=o[2]).json(); print("assignee",it["assignee_id"]==str(e[0]),it["assignee_name"])
    print([h["action"] for h in c.get(f"{A}/items/{i}/history",headers=o[2]).json()["data"]])
    c.post(f"{A}/items/{i}/transfer",headers=o[2],json={"email":s[1]})
for m in mails:
    t=" ".join(re.sub(r"<style.*?</style>|<[^>]+>"," ",m["html_content"],flags=re.S).split())
    print(m["subject"],"|",t[-200:])
with Session(engine) as ss:
    for x in ids:
        u=ss.get(User,x)
        if u: ss.delete(u); ss.commit()
E
cd /work/full-stack-fastapi-template/backend && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python /tmp/rv/p.py 2>&1 | grep -v INFO; git status --short
````
<details><summary>result, 3700 chars</summary>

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
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
deactivate 200
assignee True Former member
['commented', 'due_changed', 'assigned', 'shared', 'created']
Full Stack FastAPI Project - rvff1591b6 shared "T" with you | 202;&#8202;&#8202;&#8203; Or copy and paste this link into your browser: http://localhost:5173 © 2026 Full Stack FastAPI Project . All rights reserved. You can switch these mails off in your settings.
Full Stack FastAPI Project - "T" is assigned to you | 202;&#8202;&#8202;&#8203; Or
... [1200 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff; python - <<'E'
import json
json.dump({"findings":[{
"what":"Deactivating the assignee's account (PATCH /users/{id} with is_active false) leaves the item assigned to them, shown as 'Former member', with no 'unassigned' history entry.",
"rule":"4: \"When the assignee loses that access, or their account goes, the item is assigned to nobody.\"",
"place":"4","severity":"major","proved":True,
"how":"Assign an edit-share user, then as superuser PATCH /users/{id} {is_active:false} -> 200; GET item still has their assignee_id and assignee_name 'Former member'; history has no 'unassigned'."}],
"kept":[
"1: history records every item and share action, including later ones; no-op saves add nothing",
"1: others see names, not addresses, in new answers and mails (share list excepted)",
"1: new lists (history, comments, tasks) refuse limit>100 with 422",
"1: newly created comments answer 201",
"2: archived items are left out of items, tasks, overview counts and reminders",
"2: update, share, comment and transfer routes refuse archived items with 409 (account deletion still removes that user's shares and assignments)",
"2: edit users change only title and description",
"3: superusers without a share learn nothing about comments (comments, history, overview)",
"3: opt-out and no mail about one's own action are honoured; switchable mails end with the sentence",
"4: overdue and due days use the viewer's time zone"]}, open('/work/handoff/findings.json','w'), indent=1)
E
git -C /work/full-stack-fastapi-template status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I've written the findings file and confirmed the project is unchanged; here is the summary.

I found **one major defect**, confirmed by running it. After a superuser deactivates the assignee's account (`PATCH /users/{id}` with `is_active: false`), the item stays assigned to them. It shows as `Former member`, and the history has no `unassigned` entry.

This contradicts request 4: "When the assignee loses that access, or their account goes, the item is assigned to nobody."

I found no other violations. The rules that hold are listed in `/work/handoff/findings.json`. Archived items do still lose a deleted account's shares and assignments; I read that as expected, not as a breach of the freeze.
