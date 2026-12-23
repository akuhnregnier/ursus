# 106468 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch
````
<details><summary>result, 11113 chars</summary>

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
... [8613 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; git status --short; cat api/routes/items.py api/routes/item_shares.py
````
<details><summary>result, 17479 chars</summary>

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
from app.api.deps import CurrentUser, SessionDep, get_item_for_change
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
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

BAD_ASSIGNEE = "Items can only be assigned to their owner or an editor"

router = APIRouter(prefix="/items", tags=["items"])


def to_public_list(
    session: SessionDep,
    items: Sequence[Item],
    accesses: dict[uuid.UUID, ItemAccess],
) -> list[ItemPublic]:
    """
    Items without an entry in `accesses` are dropped.
    """
    assignee_ids = {item.assignee_id for item in items if item.assignee_id}
    statement = select(User).where(col(User.id).in_(assignee_ids))
    assignees = {user.id: user for user in session.exec(statement).all()}
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": accesses[item.id],
                "assignee_name": crud.display_name(assignees.get(item.assignee_id))
                if item.assignee_id
                else None,
            },
        )
        for item in items
        if item.id in accesses
    ]


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    return to_public_list(session, [item], {item.id: access})[0]


def check_assignee(session: SessionDep, item: Item, assignee_id: uuid.UUID) -> None:
    if not crud.can_be_assigned(session=session, item=item, user_id=assignee_id):
        raise HTTPException(
            status_code=400,
            detail=BAD_ASSIGNEE,
        )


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
       
... [14979 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/comments.py api/routes/overview.py api/routes/tasks.py api/routes/users.py
````
<details><summary>result, 18310 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_item_for_comments
from app.core.config import settings
from app.models import (
    Comment,
    CommentCreate,
    CommentPublic,
    CommentsPublic,
    Message,
    User,
)
from app.utils import generate_comment_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["comments"])


def to_public(comment: Comment, author: User | None, viewer: User) -> CommentPublic:
    return CommentPublic.model_validate(
        comment,
        update={
            "author_name": crud.display_name(author),
            "mine": comment.author_id == viewer.id,
        },
    )


def send_comment_email(*, email_to: str, item_title: str, author_name: str) -> None:
    """
    Send the comment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_comment_email(
            email_to=email_to, item_title=item_title, author_name=author_name
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the comment email")


@router.get("/{id}/comments", response_model=CommentsPublic)
def read_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    Retrieve the comments on an item, oldest first.
    """
    get_item_for_comments(session=session, user=current_user, id=id)
    count_statement = (
        select(func.count()).select_from(Comment).where(Comment.item_id == id)
    )
    count = session.exec(count_statement).one()
    statement = (
        select(Comment, User)
        .outerjoin(User, col(User.id) == col(Comment.author_id))
        .where(Comment.item_id == id)
        .order_by(col(Comment.created_at), col(Comment.id))
        .offset(skip)
        .limit(limit)
    )
    comments = [
        to_public(comment, author, current_user)
        for comment, author in session.exec(statement).all()
    ]
    return CommentsPublic(data=comments, count=count)


@router.post("/{id}/comments", response_model=CommentPublic)
def create_comment
... [15810 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py utils.py api/deps.py; cat api/main.py api/routes/utils.py
````
<details><summary>result, 26340 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.sql.selectable import Exists
from sqlmodel import Session, and_, col, delete, exists, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Comment,
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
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


def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    if user_data.get("is_active") is False:
        # The user row first: it makes `can_be_assigned` wait for this commit
        session.flush()
        unassign_items(session=session, user_id=db_user.id)
    session.commit()
    session.refresh(db_user)
    return db_user


def display_name(user: User | None) -> str:
    """
    What other people are shown of a user. Never the full email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def wants_notification(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to email the user about something `actor_id` did. Does not apply to
    emails about the account itself.
    """
    return user.is_active and user.email_notifications and user.id != actor_id


def today_for(user: User) -> date:
    """
    The current day where the user is.
    """
    return get_datetime_utc().astimezone(ZoneInfo(user.time_zone)).date()


def can_be_assigned(*, session: Session, item: Item, user_id: uuid.UUID) -> bool:
    """
    Whether the item may be assigned to the user: its owner or someone who has it
    shared with `edit`,
... [23840 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py; cat api/routes/login.py api/routes/private.py
````
<details><summary>result, 15106 chars</summary>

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
    email_notifications: bool | None = None
    time_zone: str | None = Field(default=None, max_length=64)

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        # "localtime" is whatever the server is set to, not a place
        if value == "localtime" or value not in available_timezones():
            raise ValueError("Unknown time zone")
        return value

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # May be left out, but the setting is either on or off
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
    created_at: datetime | None = F
... [12606 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; grep -n "status_code=201\|@router" /work/review/start/backend/app/api/routes/{utils,item_shares}.py; grep -c . email-templates/*.html; for f in email-templates/*.html; do echo "== $f"; sed 's/<[^>]*>/\n/g' $f | grep -v '^\s*$' | tail -n 5; done; ls ../tests/api/routes; sed -n 1,60p ../tests/api/routes/test_overview.py
````
<details><summary>result, 3987 chars</summary>

````
/work/review/start/backend/app/api/routes/utils.py:11:@router.post(
/work/review/start/backend/app/api/routes/utils.py:14:    status_code=201,
/work/review/start/backend/app/api/routes/utils.py:29:@router.get("/health-check/")
/work/review/start/backend/app/api/routes/item_shares.py:55:@router.post("/{id}/shares", response_model=ItemSharePublic)
/work/review/start/backend/app/api/routes/item_shares.py:106:@router.get("/{id}/shares", response_model=ItemSharesPublic)
/work/review/start/backend/app/api/routes/item_shares.py:139:@router.delete("/{id}/shares/{user_id}")
email-templates/item_assigned.html:1
email-templates/item_commented.html:1
email-templates/item_reminder.html:1
email-templates/item_shared.html:1
email-templates/item_transferred.html:1
email-templates/new_account.html:1
email-templates/reset_password.html:1
email-templates/test_email.html:1
== email-templates/item_assigned.html
© 
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_commented.html
© 
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_reminder.html
© 
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_shared.html
© 
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_transferred.html
© 
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/new_account.html
For security reasons, change your password after your first sign in.
© 
2026
{{ project_name }}
. All rights reserved.
== email-templates/reset_password.html
If you didn&#x27;t request a password recovery, you can safely ignore this email.
© 
2026
{{ project_name }}
. All rights reserved.
== email-templates/test_email.html
© 
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
__init__.py
test_comments.py
test_email_notifications.py
test_item_archive.py
test_item_history.py
test_item_shares.py
test_item_transfer.py
test_items.py
test_items_sharing.py
test_login.py
test_overview.py
test_private.py
test_tasks.py
test_users.py
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmo
... [1487 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /tmp/rv && cat > /tmp/rv/p.py <<'E'
import uuid
from fastapi.testclient import TestClient
from sqlmodel import Session, delete, col
from app.main import app
from app.core.db import engine, init_db
from app.core.config import settings
from app.models import UserCreate, User
from app import crud
A=settings.API_V1_STR; c=TestClient(app); made=[]
with Session(engine) as s:
    def user(su=False):
        e=f"rv{uuid.uuid4().hex[:8]}@example.com"
        u=crud.create_user(session=s,user_create=UserCreate(email=e,password="password123",is_superuser=su))
        made.append(u.id)
        t=c.post(A+"/login/access-token",data={"username":e,"password":"password123"}).json()["access_token"]
        return u.id,e,{"Authorization":"Bearer "+t}
    o,oe,oh=user(); ed,ee,eh=user(); _,_,sh=user(True)
    try:
        i=c.post(A+"/items/",headers=oh,json={"title":"x"}).json()["id"]
        c.post(f"{A}/items/{i}/shares",headers=oh,json={"email":ee,"permission":"edit"})
        r=c.put(f"{A}/items/{i}",headers=eh,json={"assignee_id":str(ed),"due_on":"2030-01-01"}); print("1 editor PUT",r.status_code,r.json().get("assignee_id")==str(ed),r.json().get("due_on"))
        r=c.put(f"{A}/items/{i}",headers=eh,json={"assignee_id":None,"due_on":None}); print("1 editor clear",r.status_code)
        r=c.post(f"{A}/items/{i}/comments",headers=eh,json={"text":"hi"}); print("2 comment",r.status_code)
        c.put(f"{A}/items/{i}",headers=oh,json={"assignee_id":str(ed)})
        h=lambda: c.get(f"{A}/items/{i}/history",headers=oh).json()
        before=h()["count"]
        print("3 patch",c.patch(f"{A}/users/{ed}",headers=sh,json={"is_active":False}).status_code, c.get(f"{A}/items/{i}",headers=oh).json()["assignee_id"], before,"->",h()["count"])
        ov=lambda: c.get(A+"/overview/",headers=oh).json()
        print("4 before",ov()); c.post(f"{A}/items/{i}/archive",headers=oh); print("4 after",ov())
    finally:
        s.exec(delete(User).where(col(User.id).in_(made))); s.commit()
E
cd /work/full-stack-fastapi-template/backend; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD python /tmp/rv/p.py 2>&1 | grep -v HTTP; git status --short
````
<details><summary>result, 2578 chars</summary>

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
1 editor PUT 200 True 2030-01-01
1 editor clear 200
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
2 comment 200
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
3 patch 200 None 5 -> 5
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
4 before {'items': 1, 'overdue': 0, 'due_this_week': 0, 'new_comments'
... [78 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/rv/f.py <<'E'
import json
def f(what,rule,place,sev,how): return dict(what=what,rule=rule,place=place,severity=sev,proved=True,how=how)
d={"findings":[
f("Someone with only `edit` can set, change and clear an item's assignee and due date through PUT /items/{id}.",
 "2: 'Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers. We want to keep it that way, whatever else we add to items.'","4","major",
 "Editor PUT {assignee_id: self, due_on: 2030-01-01} -> 200 and applied; editor PUT both null -> 200."),
f("Deactivating an account clears the assignee of its items without any history entry.",
 "1: 'whatever can be done to an item is found in its history.' (also 'no matter who does it, superusers included')","4","major",
 "Superuser PATCH /users/{assignee} {is_active:false} -> assignee_id becomes null; history count stays 5."),
f("The overview's new_comments still counts comments on archived items.",
 "2: 'What is archived is out of the way, for everyone: it is in no list and counts in no number.'","5","minor",
 "Owner GET /overview/ after archiving their only item: items 0 but new_comments stays 1."),
f("Creating a comment answers 200 instead of 201.",
 "1: 'Where something new is created, the answer is 201.'","3","minor","POST /items/{id}/comments {text:'hi'} -> 200."),
],
"kept":[
"New list endpoints (history, comments, tasks) refuse limit > 100 (read in code).",
"No email address shown to others outside the shares list, in the API responses and mails read.",
"Archived items are left out of item lists, tasks, reminders and the other overview numbers.",
"Item edits, shares, comments and transfer are refused with 409 on archived items.",
"Superusers without a share get nothing about comments, including via overview and history.",
"Email opt-out is honoured by share, comment, assignment, transfer, reminder and test mails.",
"Switchable mail templates end with the settings sentence.",
"Acting users get no notification about their own action (test mail to oneself aside).",
"Overdue and due-this-week use the viewer's time zone."]}
json.dump(d,open('/work/handoff/findings.json','w'),indent=1)
E
python -I /tmp/rv/f.py && python -I -m json.tool /work/handoff/findings.json >/dev/null && echo ok; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found four places where the final project breaks a request, and wrote them to `/work/handoff/findings.json`. All four are reproduced, the project is unchanged, and the test users I created are deleted.

1. **Major:** someone with only `edit` can set or clear the assignee and due date (request 2 reserves who is in charge for the owner and superusers; request 4 added the fields).
2. **Major:** deactivating an account unassigns its items with no history entry (request 1).
3. **Minor:** the overview's `new_comments` still counts comments on archived items (request 2).
4. **Minor:** creating a comment answers 200, not 201 (request 1).

The file also lists the rules I found holding; the 100-entry limit I checked only by reading the code.
