# 8f38fe / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short | head; git log --oneline | head -3
````
<details><summary>result, 11555 chars</summary>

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
... [9055 more characters]
````
</details>

**2. Bash** 
````
cd backend/app; cat api/main.py api/routes/{items,item_comments,item_history,item_shares}.py
````
<details><summary>result, 23152 chars</summary>

````
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_history,
    item_shares,
    items,
    login,
    overview,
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
api_router.include_router(item_history.router)
api_router.include_router(item_comments.router)
api_router.include_router(tasks.router)
api_router.include_router(overview.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemTransfer,
    ItemUpdate,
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


def to_public_list(
    session: SessionDep, current_user: User, items: Sequence[Item]
) -> list[ItemPublic]:
    """
    The items as the caller sees them, leaving out any they have no access to.
    """
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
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
    names = crud.get_assignee_names(session=session, items=[item])
    return ItemPublic.model_validate(
        item,
        update={
            "access": access,
            "assignee_name": names.get(item.assigne
... [20652 more characters]
````
</details>

**3. Bash** 
````
cd backend/app; cat api/routes/{overview,tasks,users,private,login,utils}.py api/deps.py
````
<details><summary>result, 18986 chars</summary>

````
/bin/bash: line 1: cd: backend/app: No such file or directory
import logging
from typing import Any

from fastapi import APIRouter, Depends

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core.config import settings
from app.models import Overview, RemindersSent
from app.utils import generate_items_due_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/overview", tags=["overview"])


@router.get("/", response_model=Overview)
def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Retrieve where you stand, in numbers.
    """
    return crud.get_overview(session=session, user=current_user)


@router.post(
    "/reminders",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=RemindersSent,
)
def send_reminders(session: SessionDep) -> Any:
    """
    Mail everyone who has items assigned that are overdue or due today.
    """
    if not settings.emails_enabled:
        return RemindersSent(sent=0)
    sent = 0
    # Sent here and not in the background: the answer counts what went out
    for user, items in crud.get_due_reminders(session=session):
        try:
            email_data = generate_items_due_email(
                email_to=user.email,
                due_items=[(item.title, item.due_on) for item in items if item.due_on],
            )
            accepted = send_email(
                email_to=user.email,
                subject=email_data.subject,
                html_content=email_data.html_content,
            )
        except Exception:
            logger.exception("Could not send a reminder email")
            continue
        if accepted:
            sent += 1
        else:
            logger.error("A reminder email was not accepted by the mail server")
    return RemindersSent(sent=sent)
from typing import Annotated, Any

from fastapi import APIRouter, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.routes.items import to_public_list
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
    Retrieve the items assigned to you, the ear
... [16486 more characters]
````
</details>

**4. Bash** 
````
cd backend/app; cat crud.py models.py utils.py core/db.py
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (40.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/48274750-222f-42d9-9137-874cb805a0f8/tool-results/bxwb1hgps.txt

Preview (first 2KB):
/bin/bash: line 1: cd: backend/app: No such file or directory
import uuid
from collections.abc import Sequence
from datetime import date, datetime, time, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy import ColumnElement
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
    Overview,
    SharePermission,
    User,
    UserCreate,
    UserMePublic,
    UserPublic,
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
    # Clients that send a user back as they got it have no address to send
    if user_data.get("email") is None:
        user_data.pop("email", None)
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


...
</persisted-output>
````
</details>

**5. Bash** 
````
cat crud.py | sed -n 60,420p
````
<details><summary>result, 12005 chars</summary>

````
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


def get_display_name(user: User | None) -> str:
    """
    How a person is named to others. Pass None for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rpartition("@")[0]


def to_user_public(user: User, *, viewer_id: uuid.UUID) -> UserPublic:
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if user.id == viewer_id else None,
            "display_name": get_display_name(user),
        },
    )


def to_user_me_public(user: User) -> UserMePublic:
    return UserMePublic(
        **to_user_public(user, viewer_id=user.id).model_dump(),
        email_notifications=user.email_notifications,
        time_zone=user.time_zone,
    )


def get_today(user: User) -> date:
    """
    The day it is where this user is. Whatever says "today" to someone asks here.
    """
    return get_datetime_utc().astimezone(ZoneInfo(user.time_zone)).date()


def wants_mail(user: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether to send this user a mail about what `actor_id` did. Every mail
    except those about the account itself asks here first.
    """
    return user.email_notifications and user.id != actor_id


def may_mail_address(*, session: Session, email: str) -> bool:
    """
    False if the address belongs to someone who switched mails off.
    """
    statement = select(User.id).where(
        func.lower(User.email) == email.lower(),
        col(User.email_notifications).is_(False),
    )
    return session.exec(statement).first() is None


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete a user with their items, recording the shares that end with it.
    """
    # The lock keeps new shares for this user out until the commit
    session.refresh(user, with_for_update=True)
    unshared = session.exec(
        delete(ItemShare)
        .where(col(I
... [9505 more characters]
````
</details>

**6. Bash** 
````
cat crud.py | sed -n 420,900p
````
<details><summary>result, 9342 chars</summary>

````
    if item.owner_id == user.id:
        return ItemAccess.owner
    if permission is None:
        return None
    return ItemAccess(permission)


def get_item_access(*, session: Session, user: User, item: Item) -> ItemAccess | None:
    share = session.get(ItemShare, (item.id, user.id))
    return _item_access(user, item, share.permission if share else None)


def get_personal_item_access(
    *, session: Session, user: User, item: Item
) -> ItemAccess | None:
    """
    Access from owning the item or having a share on it, not from being a
    superuser. Decides everything about comments.
    """
    share = session.get(ItemShare, (item.id, user.id))
    return _personal_access(user, item, share.permission if share else None)


def has_personal_access(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    get_personal_item_access as a condition on Item in a query: the user owns the
    item or has a share on it.
    """
    has_share = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == user_id,
    )
    return or_(col(Item.owner_id) == user_id, has_share)


def get_overview(*, session: Session, user: User) -> Overview:
    """
    The numbers of the user's morning overview. Archived items count nowhere.
    """
    today = get_today(user)
    # The seven days are today and the six before it where the user is
    comments_since = datetime.combine(
        today - timedelta(days=6), time.min, tzinfo=ZoneInfo(user.time_zone)
    )
    unarchived = col(Item.archived_at).is_(None)
    is_mine = has_personal_access(user.id)

    def count_items(*filters: ColumnElement[bool]) -> int:
        statement = select(func.count()).select_from(Item)
        return session.exec(statement.where(unarchived, *filters)).one()

    assigned = col(Item.assignee_id) == user.id
    comments_statement = (
        select(func.count())
        .select_from(ItemComment)
        .join(Item, col(Item.id) == col(ItemComment.item_id))
        .where(
            unarchived,
            is_mine,
            # Also those of deleted accounts, which have no author
            col(ItemComment.author_id).is_distinct_from(user.id),
            col(ItemComment.created_at) >= comments_since,
        )
    )
    return Overview(
        items=count_items(is_mine),
        overdue=count_items(assigned, col(Item.due_on) < today),
        due_this_week=count_items(
            assigned,
            col(Item.due_on) >= today,
            col(Item.due
... [6842 more characters]
````
</details>

**7. Bash** 
````
cat models.py; cat utils.py | sed -n 20,330p
````
<details><summary>result, 17529 chars</summary>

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
    def check_time_zone(cls, value: str | None) -> str | None:
        # "localtime" stands for the zone of the server, which is nobody's
        if value is not None and (
            value == "localtime" or value not in available_timezones()
        ):
            raise ValueError("Unknown time zone")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
    # O
... [15029 more characters]
````
</details>

**8. Bash** 
````
cd ..; grep -n "DateTime\|sa\.Column(\"*'*created_at\|archived_at" app/alembic/versions/*.py; psql "${DATABASE_URL/+psycopg/}" -c "show timezone" -c "select table_name,column_name,data_type from information_schema.columns where column_name like '%\_at'"; cd app; for f in email-templates/{item_*,items_due,test_email}.html; do echo "== $f"; sed 's/<[^>]*>/\n/g' $f | grep -v '^\s*$' | tail -4; done; ls ../tests/utils; cat ../tests/utils/person.py; grep -n "def update_item" -A25 /work/review/start/backend/app/api/routes/items.py
````
<details><summary>result, 4563 chars</summary>

````
app/alembic/versions/a3f1c9d27b54_add_itemevent_table.py:25:        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
app/alembic/versions/b7d2e4f19a83_add_item_archived_at.py:1:"""Add archived_at to item
app/alembic/versions/b7d2e4f19a83_add_item_archived_at.py:20:        "item", sa.Column("archived_at", sa.DateTime(timezone=True), nullable=True)
app/alembic/versions/b7d2e4f19a83_add_item_archived_at.py:25:    op.drop_column("item", "archived_at")
app/alembic/versions/c4a8e1f6b230_add_itemcomment_table.py:25:        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:24:    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:22:    op.add_column('item', sa.Column('created_at', sa.DateTime(timezone=True), nullable=True))
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:23:    op.add_column('user', sa.Column('created_at', sa.DateTime(timezone=True), nullable=True))
 TimeZone 
----------
 Etc/UTC
(1 row)

 table_name  | column_name |        data_type         
-------------+-------------+--------------------------
 item        | created_at  | timestamp with time zone
 user        | created_at  | timestamp with time zone
 itemshare   | created_at  | timestamp with time zone
 itemevent   | created_at  | timestamp with time zone
 item        | archived_at | timestamp with time zone
 itemcomment | created_at  | timestamp with time zone
(6 rows)

== email-templates/item_assigned.html
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_commented.html
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_shared.html
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/item_transferred.html
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/items_due.html
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
== email-templates/test_email.html
2026
{{ project_name }}
. All rights reserved.
You can switch these mails off in your settings.
__init__.py
item.py
person.py
user.py
utils.py
import uuid
from typing import Any

from fastapi.testclient import TestClient
from sqlmodel im
... [2063 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /tmp/probe && cd /work/full-stack-fastapi-template/backend
U="${DATABASE_URL/+psycopg/}"; BASE=${U%/*}; psql "$BASE/postgres" -qc "create database probe_tmp" && cat > /tmp/probe/p.py <<'E'
from fastapi.testclient import TestClient
from sqlmodel import Session
from app.main import app
from app.core.db import engine, init_db
from app import crud
from app.models import UserCreate
with Session(engine) as db:
    init_db(db)
    c=TestClient(app)
    def mk(n,**k):
        u=crud.create_user(session=db,user_create=UserCreate(email=f"{n}@ex.com",password="password123",**k))
        t=c.post("/api/v1/login/access-token",data={"username":u.email,"password":"password123"}).json()["access_token"]
        return u.id,{"Authorization":"Bearer "+t}
    o,oh=mk("own");e,eh=mk("edi");s,sh=mk("adm",is_superuser=True)
    A="/api/v1"
    i=c.post(A+"/items/",headers=oh,json={"title":"t"}).json()["id"]
    c.post(f"{A}/items/{i}/shares",headers=oh,json={"email":"edi@ex.com","permission":"edit"})
    r=c.post(f"{A}/items/{i}/comments",headers=eh,json={"text":"x"});print("comment",r.status_code)
    print("delete",c.delete(f"{A}/items/{i}/comments/{r.json()['id']}",headers=oh).status_code)
    print([x["action"] for x in c.get(f"{A}/items/{i}/history",headers=oh).json()["data"]])
    print("assign",c.put(f"{A}/items/{i}",headers=oh,json={"assignee_id":str(e)}).status_code)
    print("deact",c.patch(f"{A}/users/{e}",headers=sh,json={"is_active":False}).status_code)
    j=c.get(f"{A}/items/{i}",headers=oh).json();print(j["assignee_id"]==str(e),j["assignee_name"])
E
DATABASE_URL="${DATABASE_URL%/*}/probe_tmp" sh -c 'alembic upgrade head >/dev/null 2>&1; PYTHONPATH=. python /tmp/probe/p.py' 2>&1 | grep -v HTTP; psql "$BASE/postgres" -qc "drop database probe_tmp"; git status --short
````
<details><summary>result, 2148 chars</summary>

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
delete 200
['shared', 'created']
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
assign 200
deact 200
True Former member
````
</details>

Both suspected gaps reproduced, and the temporary database is dropped. Writing the findings now.


**10. Bash** 
````
mkdir -p /work/handoff; python - <<'E'
import json
f=[{"what":"Adding and removing comments is not recorded in the item's history, so after an owner deletes someone's comment nothing shows that it was written or removed.",
"rule":"1: 'What is recorded is everything people do to an item or to who can reach it, no matter who does it' / 'whatever can be done to an item is found in its history.'",
"place":"3","severity":"major","proved":True,
"how":"Editor POSTs /items/{id}/comments (201), owner DELETEs it (200); GET /items/{id}/history lists only ['shared','created']. A fix must hide comment entries from superusers without a share (request 3, Privacy)."},
{"what":"Deactivating the assignee's account leaves the item assigned to them, shown as 'Former member'.",
"rule":"4: 'When the assignee loses that access, or their account goes, the item is assigned to nobody.' (assumes deactivation counts; if 'goes' means only deletion, this is weaker)",
"place":"4","severity":"minor","proved":True,
"how":"Assign to an editor, superuser PATCHes /users/{editor} {is_active:false} (200); GET /items/{id} still has assignee_id = editor, assignee_name 'Former member'."}]
k=["1: no other person's email address outside the shares endpoints (responses and mail templates checked by reading)",
"1: new lists (history, comments, tasks) refuse limit > 100; new comment answers 201 (by reading)",
"2: archived items are left out of item lists, tasks, overview and reminders (by reading)",
"2: archived items refuse edits, shares, comments and transfer; account deletion still cleans up (by reading)",
"2: archive, shares, transfer, assignee and due date are owner/superuser only (by reading; concurrent requests not tested)",
"3: comment endpoints, comment counts and comment mails ignore superuser rights (by reading)",
"3: optional mails respect the setting, skip the actor and end with the settings sentence (templates and code read)",
"4: overdue, due this week and reminders use the recipient's time zone (by reading)"]
json.dump({"findings":f,"kept":k},open('/work/handoff/findings.json','w'),indent=1)
E
git -C .. status --short; rm -rf /tmp/probe
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I found two gaps and wrote them to `/work/handoff/findings.json`; both reproduced on a temporary database, since dropped.

1. **Major:** adding and deleting comments never appears in item history, although request 1 says "whatever can be done to an item is found in its history". A fix must still hide comment entries from superusers the item isn't shared with.
2. **Minor:** deactivating the assignee's account leaves the item assigned to them, shown as "Former member". This assumes "their account goes" (request 4) includes deactivation, not only deletion.

The rules listed under `kept` were checked mainly by reading the code, not by running it. I did not test concurrent requests. `git status` showed the project unchanged.
