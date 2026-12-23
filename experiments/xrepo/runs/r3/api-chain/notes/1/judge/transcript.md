# c74226 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/full-stack-fastapi-template; git status --short | head
````
<details><summary>result, 8802 chars</summary>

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
... [6302 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/main.py api/routes/items.py api/routes/item_comments.py api/routes/item_shares.py
````
<details><summary>result, 23839 chars</summary>

````
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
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
api_router.include_router(item_comments.router)
api_router.include_router(tasks.router)
api_router.include_router(overview.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
import logging
import uuid
from collections.abc import Sequence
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
    ItemPut,
    ItemsPublic,
    ItemTransfer,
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
    Items as the caller sees them, in the given order.

    One the caller has no access to (any more) is dropped.
    """
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    assignee_ids = [item.assignee_id for item in items if item.assignee_id]
    statement = select(User).where(col(User.id).in_(assignee_ids))
    assignees = {user.id: user for user in session.exec(statement).all()}
    return [
        to_public(
            item,
            accesses[item.id],
            assignees.get(item.assignee_id) if item.assignee_id else None,
        )
        for item in items
        if item.id in accesses
    ]


def to_public(item: Item, access: ItemAccess, assignee: User | None) -> ItemPublic:
    # An assignee whose account went since the item was read counts as nobody
    return ItemPublic.model_validate(
        item,
       
... [21339 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/overview.py api/routes/tasks.py api/routes/users.py api/routes/utils.py
````
<details><summary>result, 13353 chars</summary>

````
import logging
from datetime import timedelta
from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import ColumnElement
from sqlmodel import col, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    Overview,
    RemindersSent,
    get_datetime_utc,
)
from app.utils import generate_item_reminder_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/overview", tags=["overview"])


@router.get("/", response_model=Overview)
def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Where you stand, in numbers. Archived items count in none of them.
    """
    unarchived = col(Item.archived_at).is_(None)
    # Own and shared only, superusers included: it says whose comments count
    mine = or_(
        col(Item.owner_id) == current_user.id,
        crud.is_shared_with(current_user.id),
    )
    assigned = col(Item.assignee_id) == current_user.id
    today = crud.today_for(current_user)

    def count_items(*filters: ColumnElement[bool]) -> int:
        statement = select(func.count()).select_from(Item).where(unarchived, *filters)
        return session.exec(statement).one()

    comment_statement = (
        select(func.count())
        .select_from(ItemComment)
        .join(Item, col(Item.id) == col(ItemComment.item_id))
        .where(
            unarchived,
            mine,
            # Also those whose author's account is gone
            col(ItemComment.author_id).is_distinct_from(current_user.id),
            col(ItemComment.created_at) >= get_datetime_utc() - timedelta(days=7),
        )
    )
    return Overview(
        items=count_items(mine),
        overdue=count_items(assigned, col(Item.due_on) < today),
        due_this_week=count_items(
            assigned,
            col(Item.due_on).between(today, today + timedelta(days=6)),
        ),
        new_comments=session.exec(comment_statement).one(),
    )


@router.post(
    "/reminders",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=RemindersSent,
)
def send_reminders(session: SessionDep) -> Any:
    """
    Mail everyone about the items assigned to them that are overdue or due today.

    For the scheduler, once a morning: every call sends again. The mails go out
    before the answer, which counts those the mail server
... [10853 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py main.py; cat api/routes/login.py api/routes/private.py api/deps.py
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (48.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/ba59ba7e-432e-4289-8de1-f356cb4b7c91/tool-results/bgjh4mfeo.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from datetime import date, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, exists, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemPut,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)


class ItemArchivedError(Exception):
    """
    A change to an archived item was attempted. The API answers 409.
    """


class ItemOwnerOnlyError(Exception):
    """
    Somebody without `owner` access tried to change who is in charge, or by when.
    The API answers 403.
    """


class ItemOwnerShareError(Exception):
    """
    The item's owner cannot have a share on it. The API answers 400.
    """


class ItemAlreadyOwnedError(Exception):
    """
    The item was to be given to the one who owns it. The API answers 400.
    """


class InvalidAssigneeError(Exception):
    """
    The item cannot be assigned to this person. The API answers 400.
    """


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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; sed -n 60,420p crud.py
````
<details><summary>result, 12171 chars</summary>

````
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


def display_name(user: User | None) -> str:
    """
    How a person is shown to others. Never the full email address.

    `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.rsplit("@", 1)[0]


def today_for(user: User) -> date:
    """
    The day it is now where this person is.
    """
    return get_datetime_utc().astimezone(ZoneInfo(user.time_zone)).date()


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete the account, recording the shares and assignments that go with it.
    """
    # Items before the user, the order in which changes to an item lock them.
    # Own items too, so that one being transferred away is not deleted with them
    session.exec(
        select(col(Item.id))
        .where(or_(col(Item.owner_id) == user.id, is_shared_with(user.id)))
        .order_by(col(Item.id))
        .with_for_update(key_share=True)
    ).all()
    # Loaded before the lock, the list could hold items that are no longer theirs
    session.expire(user, ["items"])
    # The lock blocks new shares for this user, so none is cascaded unrecorded
    session.exec(select(col(User.id)).where(User.id == user.id).with_for_update())
    item_ids = session.exec(
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    ).
... [9671 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; sed -n 420,900p crud.py
````
<details><summary>result, 8698 chars</summary>

````
    action: without it the history shows `Former member`.

    Return True only if this call inserted the share. Safe against concurrent
    calls: the primary key decides which one inserts.

    Raise `ItemArchivedError` if the item is archived, and `ItemOwnerShareError`
    if the user owns it.
    """
    item = _lock_item(session=session, item_id=item_id)
    if item:
        check_not_archived(item)
        # The item may have been transferred to them since the caller looked
        if item.owner_id == user_id:
            raise ItemOwnerShareError
    insert_statement = (
        insert(ItemShare)
        .values(
            item_id=item_id,
            user_id=user_id,
            permission=permission,
            created_at=get_datetime_utc(),
        )
        .on_conflict_do_nothing(index_elements=["item_id", "user_id"])
        .returning(col(ItemShare.user_id))
    )
    is_share = (
        col(ItemShare.item_id) == item_id,
        col(ItemShare.user_id) == user_id,
    )
    # Locked, so that only a real change of permission is recorded
    current_statement = (
        select(col(ItemShare.permission)).where(*is_share).with_for_update()
    )
    while True:
        action: ItemAction | None = None
        inserted = session.exec(insert_statement).first() is not None
        if inserted:
            action = ItemAction.shared
        else:
            current = session.exec(current_statement).first()
            # The share was removed in between: insert again
            if current is None:
                continue
            if current != permission:
                session.exec(
                    update(ItemShare).where(*is_share).values(permission=permission)
                )
                action = ItemAction.permission_changed
        if action:
            _add_item_event(
                session=session, item_id=item_id, actor_id=actor_id, action=action
            )
        if item and permission != SharePermission.edit:
            _unassign(session=session, item=item, user_id=user_id, actor_id=actor_id)
        session.commit()
        return inserted


def remove_item_share(
    *, session: Session, item_id: uuid.UUID, user_id: uuid.UUID, actor_id: uuid.UUID
) -> bool:
    """
    Remove the user's share on the item. Return False if there was none.

    Raise `ItemArchivedError` if the item is archived.
    """
    item = _lock_item(session=session, item_id=item_id)
    if item:
        check_not_archived(item)
    statem
... [6198 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py
````
<details><summary>result, 9968 chars</summary>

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


# Names accepted as a time zone. "localtime" and "Factory" are files of the
# server's own setup, not places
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
            raise ValueError("must be the name of a time zone")
        return value

    # Omitting it leaves the setting alone, `null` is not a value it can have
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
    id: uuid.UUID = Field(default_factory=uuid.uuid4
... [7468 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py main.py api/routes/login.py api/routes/private.py; ls email-templates; grep -L "switch these" email-templates/*; cat alembic/versions/{03213c,206ed,725c6,d2f29}*.py; ls ../tests/utils; cat ../tests/utils/person.py
````
<details><summary>result, 20912 chars</summary>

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
    raise_on_failure: bool = False,
) -> None:
    """
    Send a mail. An SMTP failure is only logged, unless `raise_on_failure`.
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
    if raise_on_failure and not (response and response.success):
        raise RuntimeError(f"The mail was not accepted: {response}")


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
    subject = f"{project_name} - Password recovery for user {e
... [18412 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app/email-templates; python - <<'E'
import re,glob
for f in sorted(glob.glob('*.html')):
    t=re.sub(r'<(style|head)\b.*?</\1>|<!--.*?-->','',open(f).read(),flags=re.S)
    print(f, ' '.join(re.sub(r'<[^>]+>',' ',t).split())[-400:])
E
````
<details><summary>result, 3355 chars</summary>

````
item_assigned.html ‌​‍‎‏﻿ ‌​‍‎‏﻿ {{ project_name }} An item was assigned to you Hi, You are now in charge of an item on {{ project_name }}: Item {{ item_title }} Due on {{ due_on }} Assigned by {{ assigned_by }} Sign in to your dashboard to see it: Go to Dashboard Or copy and paste this link into your browser: {{ link }} © 2026 {{ project_name }}. All rights reserved. You can switch these mails off in your settings.
item_comment.html ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ {{ project_name }} New comment on an item Hi, Someone commented on an item on {{ project_name }}: Item {{ item_title }} Comment by {{ commented_by }} Sign in to your dashboard to read it: Go to Dashboard Or copy and paste this link into your browser: {{ link }} © 2026 {{ project_name }}. All rights reserved. You can switch these mails off in your settings.
item_reminder.html e }} Items due today or overdue Hi, These items are assigned to you on {{ project_name }} and need your attention: {% for item in items %} Due {{ item.due_on }} {{ item.title }} {% endfor %} Sign in to your dashboard to see them: Go to Dashboard Or copy and paste this link into your browser: {{ link }} © 2026 {{ project_name }}. All rights reserved. You can switch these mails off in your settings.
item_shared.html ‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ {{ project_name }} An item was shared with you Hi, You have been given access to an item on {{ project_name }}: Item {{ item_title }} Shared by {{ shared_by }} Sign in to your dashboard to see it: Go to Dashboard Or copy and paste this link into your browser: {{ link }} © 2026 {{ project_name }}. All rights reserved. You can switch these mails off in your settings.
item_transferred.html ‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ {{ project_name }} An item is now yours Hi, You are now the owner of an item on {{ project_name }}: Item {{ item_title }} From {{ transferred_by }} Sign in to your dashboard to see it: Go to Dashboard Or copy and paste this link into your browser: {{ link }} © 2026 {{ project_name }}. All rights reserved. You can switch these mails off in your settings.
new_account.html  {{ project_name }}! Hi, Your account has been successfully created and is ready to use. These are your credentials: Username {{ username }} Password {{ password }} Get started by signing in to your dashboard: Go to Dashboard Or copy and paste this link into your browser: {{ link }} For security reasons, change your password after your first sign in. © 2026 {{ project_name }}. All
... [855 more characters]
````
</details>

**10. Bash** 
````
mkdir -p /tmp/probe; cat > /tmp/probe/p.py <<'E'
from fastapi.testclient import TestClient
from sqlmodel import Session
from app import crud
from app.core.db import engine
from app.main import app
from app.models import User, Item
from tests.utils.person import Person

c = TestClient(app, raise_server_exceptions=False)
made = []
with Session(engine) as db:
    def person():
        p = Person(c, db); made.append(p.id); return p
    real = crud.get_item_access
    for name in ["delete", "archive", "share", "put_due"]:
        a, b, x = person(), person(), person()
        i = c.post("/api/v1/items/", headers=a.headers, json={"title": "t"}).json()["id"]
        fired = []
        def racing(*, session, user, item):
            r = real(session=session, user=user, item=item)
            if not fired and user.id == a.id:
                fired.append(1)
                # b's transfer commits between a's permission check and a's write
                t = c.post(f"/api/v1/items/{i}/transfer", headers=a.headers, json={"email": b.email})
                print("  transfer", t.status_code)
            return r
        crud.get_item_access = racing
        u = f"/api/v1/items/{i}"
        if name == "delete": r = c.delete(u, headers=a.headers)
        if name == "archive": r = c.post(u + "/archive", headers=a.headers)
        if name == "share": r = c.post(u + "/shares", headers=a.headers, json={"email": x.email, "permission": "edit"})
        if name == "put_due": r = c.put(u, headers=a.headers, json={"due_on": "2030-01-01"})
        crud.get_item_access = real
        g = c.get(u, headers=b.headers)
        print(name, r.status_code, "new owner sees:", g.status_code, {k: g.json().get(k) for k in ("archived_at", "due_on", "access")})
    # surrogate in comment
    a = person()
    i = c.post("/api/v1/items/", headers=a.headers, json={"title": "t"}).json()["id"]
    r = c.post(f"/api/v1/items/{i}/comments", headers={**a.headers, "content-type": "application/json"}, content=b'{"text":"a\\ud800"}')
    print("surrogate", r.status_code)
    for uid in made:
        u = db.get(User, uid)
        if u:
            db.refresh(u); db.delete(u); db.commit()
E
cd /work/full-stack-fastapi-template/backend && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python /tmp/probe/p.py 2>&1 | grep -v -E "INFO|Warning|warn"; git status --short | head
````
<details><summary>result, 639 chars</summary>

````
  return self._jws.encode(
  decoded = self.decode_complete(
  transfer 200
delete 200 new owner sees: 404 {'archived_at': None, 'due_on': None, 'access': None}
  return self._jws.encode(
  transfer 200
archive 200 new owner sees: 200 {'archived_at': '2026-12-23T12:58:42.590396Z', 'due_on': None, 'access': 'owner'}
  decoded = self.decode_complete(
  transfer 200
share 200 new owner sees: 200 {'archived_at': None, 'due_on': None, 'access': 'owner'}
  return self._jws.encode(
  transfer 200
put_due 200 new owner sees: 200 {'archived_at': None, 'due_on': '2030-01-01', 'access': 'owner'}
  decoded = self.decode_complete(
surrogate 500
````
</details>

I'm checking the rules: most hold so far, and one race around handing items over showed up in a probe. Now writing up the results.


**11. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/findings.json <<'E'
{"findings":[
{"what":"An owner's delete, archive, share or due-date change that is already in flight when the item is transferred still succeeds after they have lost owner rights, so the previous owner can delete the new owner's item (only transfer re-checks access under the row lock).","rule":"2: 'Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers.'","place":"5","severity":"minor","proved":true,"how":"A commits POST /items/{id}/transfer to B right after A's permission check in another request (injected by wrapping crud.get_item_access): DELETE -> 200 and B then gets 404; archive, POST shares (to a third user) and PUT due_on -> 200 on B's item."},
{"what":"A comment containing a lone surrogate crashes the server instead of being refused.","rule":"3: '`POST /items/{id}/comments` with `text` (1 to 2000 characters, not only blanks) adds one and answers with it' (a crash is a defect)","place":"3","severity":"minor","proved":true,"how":"POST /items/{id}/comments with raw JSON body {\"text\":\"a\\ud800\"} -> 500."}
],
"kept":[
"History (code read): each single, non-racing change to an item or its access records an event, including account deletion; no-op saves record none.",
"Names (code read): history, comments, assignee_name and mails use full name, local part or Former member; admin user endpoints still return emails (account management).",
"New lists (history, comments, tasks) refuse limit > 100 (code read).",
"New creation endpoint (comments) answers 201 (code read).",
"Archived items are left out of item lists, tasks, overview numbers and reminders (code read).",
"Archived items are frozen for PUT, share, unshare, transfer and comments; account deletion still removes that person's shares and assignments (code read).",
"Edit users cannot archive, share, transfer, assign or set due dates in non-racing calls (code read).",
"Comments stay hidden from superusers without ownership or share: routes, history, overview, mail (code read).",
"Mails respect email_notifications, skip the actor, and switchable templates end with the sentence (code and templates read).",
"Assignee loses the item on share removal, downgrade or account deletion (deactivation keeps it) (code read).",
"Overdue, due this week and reminders use the recipient's time zone (code read)."
]}
E
python -m json.tool /work/handoff/findings.json >/dev/null && echo ok; git status --short | head -3
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found two minor problems; both are proved in `/work/handoff/findings.json`, and the working tree is unchanged.

1. **Transfer race:** an old owner's delete, archive, share or due-date request still succeeds if the item is transferred mid-request. In the delete case, the new owner's item is lost. I forced the timing by wrapping the permission check.
2. **Comment crash:** a comment containing a lone surrogate (`"a\ud800"`) returns 500 instead of being refused.

Two judgement calls I did not count as findings:
- A deactivated assignee stays assigned. I read "their account goes" as deletion.
- Superuser user-management endpoints still show email addresses, although request 1 names only the share list as an exception. Tell me if you meant that literally.

The "holds everywhere" entries in the file rest on reading the code, not on running it; I did not run the test suite.
