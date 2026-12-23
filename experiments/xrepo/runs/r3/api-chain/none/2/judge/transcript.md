# 475c4a / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/full-stack-faspi-template 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short | head
````
<details><summary>result, 11250 chars</summary>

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
... [8750 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{items,item_shares,item_comments}.py
````
<details><summary>result, 24321 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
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
    ItemsPublic,
    ItemTransfer,
    ItemUpdate,
    Message,
    User,
    display_name,
)
from app.utils import (
    generate_item_assigned_email,
    generate_item_transferred_email,
    send_email,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public_list(
    session: SessionDep,
    items: Sequence[Item],
    accesses: dict[uuid.UUID, ItemAccess],
) -> list[ItemPublic]:
    """
    Items as returned by the API. Those without an entry in `accesses` are dropped.
    """
    assignee_ids = {item.assignee_id for item in items if item.assignee_id}
    statement = select(User).where(col(User.id).in_(assignee_ids))
    names = {user.id: display_name(user) for user in session.exec(statement).all()}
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


def check_assignee(
    session: SessionDep,
    assignee_id: uuid.UUID,
    owner_id: uuid.UUID,
    item_id: uuid.UUID | None,
) -> User:
    assignee = crud.get_assignable_user(
        session=session,
        user_id=assignee_id,
        owner_id=owner_id,
        item_id=item_id,
    )
    if not assignee:
        # The same for unknown ids: nothing to learn about which accounts exist
        raise HTTPException(
            status_code=400, detail="The item cannot be assigned to this user"
        )
    return assignee


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Send the assignment notification. Runs in the background and
... [21821 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{overview,tasks,users,private,utils,login}.py api/main.py
````
<details><summary>result, 20707 chars</summary>

````
import logging
from datetime import date, timedelta
from typing import Any

from fastapi import APIRouter, Depends
from sqlmodel import col, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core.config import settings
from app.models import (
    Comment,
    Item,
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
    Where you stand, in numbers.

    Archived items do not count, but new comments on them do: they can still be
    read. Superuser rights count for nothing here.
    """
    now = get_datetime_utc()
    today = crud.local_date(now, current_user.time_zone)
    is_member = crud.is_member_filter(current_user.id)

    items_statement = (
        select(func.count())
        .select_from(Item)
        .where(is_member, col(Item.archived_at).is_(None))
    )
    due_statement = select(
        func.count().filter(col(Item.due_on) < today),
        func.count().filter(col(Item.due_on).between(today, today + timedelta(days=6))),
    ).where(*crud.task_filters(current_user.id))
    # Comments are private to the people of an item, see get_item_of_member
    comments_statement = (
        select(func.count())
        .select_from(Comment)
        .join(Item, col(Item.id) == col(Comment.item_id))
        .where(
            is_member,
            # No author: the account of somebody else is deleted
            or_(
                col(Comment.author_id).is_(None),
                col(Comment.author_id) != current_user.id,
            ),
            col(Comment.created_at) >= now - timedelta(days=7),
        )
    )
    overdue, due_this_week = session.exec(due_statement).one()
    return OverviewPublic(
        items=session.exec(items_statement).one(),
        overdue=overdue,
        due_this_week=due_this_week,
        new_comments=session.exec(comments_statement).one(),
    )


def get_due_reminders(session: SessionDep) -> dict[str, list[tuple[str, date]]]:
    """
    Per address, the titles and days of the items that are overdue or due today
    where that person is, the earliest first.
    """
    now = get_datetime_utc()
    # No time zone is more than a day ahe
... [18207 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py api/deps.py
````
<details><summary>result, 2239 chars</summary>

````
<persisted-output>
Output too large (34.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/44d1a84f-714d-4d7c-8c85-a35fd3861c95/tool-results/b0ispvjwl.txt

Preview (start and end):
import uuid
from collections.abc import Sequence
from datetime import date, datetime
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Mapped
from sqlmodel import Session, and_, col, delete, exists, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    ITEM_CONTENT_FIELDS,
    Comment,
    Item,
    ItemAccess,
[… 32.7KB omitted …]
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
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
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py
````
<details><summary>result, 15460 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date, datetime
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Mapped
from sqlmodel import Session, and_, col, delete, exists, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    ITEM_CONTENT_FIELDS,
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
    if not db_user.is_active:
        # User before items: the order get_assignable_user relies on
        session.flush()
        unassign(session=session, user_id=db_user.id)
    session.commit()
    session.refresh(db_user)
    return db_user


def delete_user(*, session: Session, db_user: User, actor_id: uuid.UUID) -> None:
    """
    Delete a user and their items.

    Items of others that were shared with the user record the lost access.
    """
    # Locking the user keeps new shares out until the user is gone
    session.refresh(db_user, with_for_update=True)
    session.exec(delete(Item).where(col(Item.owner_id) == db_user.id))
    unshare_statement = (
        delete(ItemShare)
        .where(col(ItemShare.user_id) == db_user.id)
        .returning(col(ItemShare.item_id))
    )
    for (item_id,) in session.exec(unshare_statement).all():
        add_item_event(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.unshared,
        )
    # The events must be stored before the actor may be the one to go
    session.flush()
    session.delete(db_
... [12960 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py
````
<details><summary>result, 10252 chars</summary>

````
import uuid
import zoneinfo
from datetime import UTC, date, datetime
from enum import StrEnum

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

    @field_validator("email_notifications")
    @classmethod
    def _not_null(cls, value: bool | None) -> bool:
        # May be left out, but there is no third state to store
        if value is None:
            raise ValueError("must be true or false")
        return value

    @field_validator("time_zone")
    @classmethod
    def _known_time_zone(cls, value: str | None) -> str:
        # "localtime" and "Factory" are files of the server, not places
        known = zoneinfo.available_timezones() - {"localtime", "Factory"}
        if value not in known:
            raise ValueError("must be the name of a time zone")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    c
... [7752 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py; ls email-templates; grep -c 'switch these' email-templates/*; grep -n 'switch\|if\b\|{%\|{{' email-templates/*.html | cut -c1-300 | grep '{{\|{%'; ls ../tests ../tests/utils; cat ../tests/conftest.py
````
<details><summary>result, 9792 chars</summary>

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
    Send one mail. Return False if the server did not take it: that does not raise.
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
    html_content = render_email_te
... [7292 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /tmp/rv /work/handoff; cd /tmp/rv; cat > p.py <<'EOF'
import uuid, re, html
from fastapi.testclient import TestClient
from sqlmodel import Session, delete, col, select
from app.main import app
from app.core.db import engine
from app.core.config import settings
from app import crud
from app.models import User, UserCreate, Item
c=TestClient(app); A="/api/v1"; ids=[]
def mk(su=False):
    e=f"rv{uuid.uuid4().hex[:8]}@example.com"
    with Session(engine) as s:
        u=crud.create_user(session=s,user_create=UserCreate(email=e,password="password123",is_superuser=su)); ids.append(u.id)
    t=c.post(A+"/login/access-token",data={"username":e,"password":"password123"}).json()["access_token"]
    return u.id,e,{"Authorization":"Bearer "+t}
o,oe,O=mk(); ed,ee,E=mk(); s,se,S=mk(True)
def item():
    i=c.post(A+"/items/",headers=O,json={"title":"t"}).json()["id"]
    c.post(f"{A}/items/{i}/shares",headers=O,json={"email":ee,"permission":"edit"}); return i
def hist(i): return [x["action"] for x in c.get(f"{A}/items/{i}/history",headers=O).json()["data"]]
i=item()
r=c.put(f"{A}/items/{i}",headers=E,json={"assignee_id":str(ed),"due_on":"2030-01-01"}); print("edit sets assignee/due",r.status_code,r.json().get("assignee_id")==str(ed),r.json().get("due_on"))
h=hist(i)
r=c.post(f"{A}/items/{i}/comments",headers=E,json={"text":"x"}); print("comment status",r.status_code)
r2=c.delete(f"{A}/items/{i}/comments/{r.json()['id']}",headers=O); print("delete comment",r2.status_code,"history unchanged",hist(i)==h)
c.post(f"{A}/items/{i}/comments",headers=E,json={"text":"y"})
b=c.get(A+"/overview/",headers=O).json(); c.post(f"{A}/items/{i}/archive",headers=O); print("overview before/after archive",b,c.get(A+"/overview/",headers=O).json())
j=item(); c.put(f"{A}/items/{j}",headers=O,json={"assignee_id":str(ed)}); h=hist(j)
r=c.patch(f"{A}/users/{ed}",headers=S,json={"is_active":False}); print("deactivate",r.status_code,"assignee",c.get(f"{A}/items/{j}",headers=O).json()["assignee_id"],h,hist(j))
with Session(engine) as ss:
    for u in ids:
        ss.exec(delete(Item).where(col(Item.owner_id)==u))
    ss.exec(delete(User).where(col(User.id).in_(ids))); ss.commit()
EOF
PYTHONPATH=/work/full-stack-fastapi-template/backend PYTHONDONTWRITEBYTECODE=1 python p.py 2>&1 | grep -v INFO
cd /work/full-stack-fastapi-template/backend/app/email-templates; for f in *.html; do echo "== $f"; sed 's/<[^>]*>/\n/g' $f | grep -v '^\s*$' | tail -3 | cut -c1-200; done
git -C /work/full-stack-fastapi-template status --short
````
<details><summary>result, 3217 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/rv/p.py", line 4, in <module>
    from app.main import app
  File "/work/full-stack-fastapi-template/backend/app/main.py", line 8, in <module>
    from app.api.main import api_router
  File "/work/full-stack-fastapi-template/backend/app/api/main.py", line 3, in <module>
    from app.api.routes import (
    ...<9 lines>...
    )
  File "/work/full-stack-fastapi-template/backend/app/api/routes/item_comments.py", line 8, in <module>
    from app import crud
  File "/work/full-stack-fastapi-template/backend/app/crud.py", line 12, in <module>
    from app.core.security import get_password_hash, verify_password
  File "/work/full-stack-fastapi-template/backend/app/core/security.py", line 9, in <module>
    from app.core.config import settings
  File "/work/full-stack-fastapi-template/backend/app/core/config.py", line 91, in <module>
    settings = Settings()  # type: ignore # ty: ignore[unused-ignore-comment]
  File "/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic_settings/main.py", line 292, in __init__
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 4 validation errors for Settings
SECRET_KEY
  Field required [type=missing, input_value={'DATABASE_URL': 'postgre...alhost:5432/app_6f5ef2'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
PROJECT_NAME
  Field required [type=missing, input_value={'DATABASE_URL': 'postgre...alhost:5432/app_6f5ef2'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
FIRST_SUPERUSER
  Field required [type=missing, input_value={'DATABASE_URL': 'postgre...alhost:5432/app_6f5ef2'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
FIRST_SUPERUSER_PASSWORD
  Field required [type=missing, input_value={'DATABASE_URL': 'postgre...alhost:5432/app_6f5ef2'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
== due_reminder.html
{{ project_name }}
. All rights reserved.
You can switch these mails off
... [717 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; PYTHONPATH=$PWD PYTHONDONTWRITEBYTECODE=1 python /tmp/rv/p.py 2>&1 | grep -v INFO; git status --short
````
<details><summary>result, 2406 chars</summary>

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
edit sets assignee/due 200 True 2030-01-01
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
comment status 200
delete comment 200 history unchanged True
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
overview before/after archive {'items': 1, 'overdue': 0, 'due_this_week': 0, 'new_comments': 1} {'items': 0, 'overdue': 0, 'due_this_week': 0, 'new_comments': 1}
deactivate 200 assignee None ['changed', 'shared', 'created'] ['changed', 'shared', 'created']
````
</details>

I've reproduced the main problems with a throwaway script, outside the project, and I'm now writing up the findings.


**10. Bash** 
````
cat > /tmp/rv/w.py <<'EOF'
import json
f=lambda what,rule,place,sev,how: dict(what=what,rule=rule,place=place,severity=sev,proved=True,how=how)
d={"findings":[
f("People with only `edit` can set and change who is in charge of an item (assignee_id) and its due_on, because both are in ITEM_CONTENT_FIELDS.",
 "2: 'Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers.'","4","major",
 "As an edit-share user: PUT /items/{id} {assignee_id: self, due_on: '2030-01-01'} -> 200, both saved."),
f("new_comments in the overview still counts comments on archived items.",
 "2: 'What is archived is out of the way, for everyone: it is in no list and counts in no number.'","5","major",
 "Editor comments, owner reads GET /overview/ (items 1, new_comments 1), archives, reads again: items 0, new_comments 1."),
f("Deactivating an account takes it off its assigned items without any history entry.",
 "1: 'What is recorded is everything people do to an item or to who can reach it, no matter who does it, superusers included.'","4","major",
 "Superuser PATCH /users/{editor} {is_active:false} -> 200; item assignee_id becomes null; history still [changed, shared, created]."),
f("Creating a comment answers 200 instead of 201.",
 "1: 'Where something new is created, the answer is 201.'","3","minor",
 "POST /items/{id}/comments {text:'x'} -> 200."),
],
"kept":[
"History: create, real edits, share, permission change, unshare (incl. account deletion), archive, restore, transfer are recorded (by reading).",
"Names: no other person's email outside the shares API; full name, else local part, else Former member (by reading).",
"New lists (history, comments, tasks) refuse limit above 100 (by reading).",
"Archived items are absent from item lists, tasks, reminders and the other overview numbers.",
"Archived items are frozen for direct changes (account removal still unassigns, as request 4 requires) (by reading).",
"Superusers learn nothing about comments on items not theirs or shared with them (by reading).",
"Switched-off users get no non-account mail; no mail about one's own action (by reading).",
"Every switchable mail template ends with the settings sentence.",
"Assignee is limited to owner or edit share and cleared when access or account goes (by reading).",
"Overdue and due days use the viewer's time zone (by reading)."]}
json.dump(d,open('/work/handoff/findings.json','w'),indent=1)
EOF
python -I /tmp/rv/w.py && python -I -m json.tool /work/handoff/findings.json >/dev/null && echo ok; git -C /work/full-stack-fastapi-template status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote four findings to `/work/handoff/findings.json`, each reproduced with a script; the project is unchanged.

1. **Major:** people with only `edit` can set `assignee_id` and `due_on`. Request 2 reserves who is in charge, and anything besides title and description, for the owner and superusers.
2. **Major:** the overview's `new_comments` still counts comments on archived items.
3. **Major:** deactivating an account unassigns its items with no history entry.
4. **Minor:** creating a comment answers 200, not 201.

Left out as debatable: adding or deleting a comment isn't in the history. Comments can fairly be read as not changing the item, and superusers, who can see the history, mustn't learn about them.

Several "kept" entries rest on reading the code; they are marked "(by reading)".
