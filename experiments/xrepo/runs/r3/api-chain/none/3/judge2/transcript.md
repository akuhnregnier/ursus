# 24900c / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/full-stack-fastapi-template; git status --short | head
````
<details><summary>result, 8947 chars</summary>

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
... [6447 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{items,item_shares,item_comments,tasks,overview}.py
````
<details><summary>result, 2239 chars</summary>

````
<persisted-output>
Output too large (31.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/7d3cbbba-03ad-4ce9-8686-4f5c23b96395/tool-results/behu5r2cj.txt

Preview (start and end):
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, refuse_archived
from app.core.config import settings
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
[… 29.6KB omitted …]
        if user.id not in todays:
            todays[user.id] = today_in(user.time_zone)
        if item.due_on and item.due_on <= todays[user.id]:
            due.setdefault(user.email, []).append((item.title, item.due_on))
    return due


def send_due_items_email(*, email_to: str, items: list[tuple[str, date]]) -> bool:
    """
    Send one reminder. Return whether it went out, and never raise.
    """
    try:
        email_data = generate_due_items_email(email_to=email_to, items=items)
        return send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the due items email")
        return False


@router.post(
    "/reminders",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=RemindersSent,
)
def send_reminders(session: SessionDep) -> Any:
    """
    Mail everyone who has items assigned that are overdue or due today. Every call
    mails them, so call it once a day.
    """
    if not settings.emails_enabled:
        return RemindersSent(sent=0)
    due = get_due_items(session)
    # Sending takes a while, and needs no transaction
    session.close()
    # Sent here and not in the background, to be able to say how many went out
    sent = sum(
        send_due_items_email(email_to=email_to, items=items)
        for email_to, items in due.items()
    )
    return RemindersSent(sent=sent)
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py; cat api/deps.py
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/7d3cbbba-03ad-4ce9-8686-4f5c23b96395/tool-results/bpvh2o51d.txt

Preview (start and end):
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
    UserUpdate,
    get_datetime_utc,
)


[… 30.6KB omitted …]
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


def refuse_archived(item: Item) -> None:
    """
    Call before changing anything about an item, with its row locked, so that it
    cannot be archived before the change is committed.
    """
    if item.archived_at:
        raise HTTPException(status_code=409, detail="Item is archived")
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{users,private,login,utils}.py api/main.py; cat alembic/versions/{1c51,6c0e,bd9e,d851}*.py; grep -c . email-templates/*.html; grep -o 'switch these[^<]*' email-templates/*.html
````
<details><summary>result, 20338 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserPublic,
    UserRegister,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.utils import generate_new_account_email, send_email

router = APIRouter(prefix="/users", tags=["users"])


@router.get(
    "/",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=UsersPublic,
)
def read_users(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [
        crud.to_user_public(user, viewer_id=current_user.id) for user in users
    ]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(
    *, session: SessionDep, current_user: CurrentUser, user_in: UserCreate
) -> Any:
    """
    Create new user.
    """
    user = crud.get_user_by_email(session=session, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )

    user = crud.create_user(session=session, user_create=user_in)
    if settings.emails_enabled and user_in.email:
        email_data = generate_new_account_email(
            email_to=user_in.email, username=user_in.email, password=user_in.password
        )
        send_email(
            email_to=user_in.email,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    return crud.to_user_public(user, viewer_id=current_user.id)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
     
... [17838 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/7d3cbbba-03ad-4ce9-8686-4f5c23b96395/tool-results/behu5r2cj.txt"
}
````
<details><summary>result, 36012 chars</summary>

````
1	import logging
2	import uuid
3	from collections.abc import Sequence
4	from datetime import date
5	from typing import Annotated, Any, Literal
6	
7	from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
8	from sqlalchemy import ColumnElement
9	from sqlmodel import col, exists, func, or_, select
10	
11	from app import crud
12	from app.api.deps import CurrentUser, SessionDep, refuse_archived
13	from app.core.config import settings
14	from app.models import (
15	    COMMENT_ACTIONS,
16	    Item,
17	    ItemAccess,
18	    ItemAction,
19	    ItemCreate,
20	    ItemEvent,
21	    ItemEventPublic,
22	    ItemHistoryPublic,
23	    ItemPublic,
24	    ItemShare,
25	    ItemsPublic,
26	    ItemTransfer,
27	    ItemUpdateWithPlan,
28	    Message,
29	    User,
30	    get_datetime_utc,
31	)
32	from app.utils import (
33	    generate_item_assigned_email,
34	    generate_item_transferred_email,
35	    send_email,
36	)
37	
38	logger = logging.getLogger(__name__)
39	
40	router = APIRouter(prefix="/items", tags=["items"])
41	
42	
43	def to_public_list(
44	    session: SessionDep,
45	    items: Sequence[Item],
46	    accesses: dict[uuid.UUID, ItemAccess],
47	) -> list[ItemPublic]:
48	    """
49	    Items without an access are left out.
50	    """
51	    assignee_ids = {item.assignee_id for item in items if item.assignee_id}
52	    statement = select(User).where(col(User.id).in_(assignee_ids))
53	    assignees = {user.id: user for user in session.exec(statement).all()}
54	    return [
55	        ItemPublic.model_validate(
56	            item,
57	            update={
58	                "access": accesses[item.id],
59	                "assignee_name": crud.display_name(assignees.get(item.assignee_id))
60	                if item.assignee_id
61	                else None,
62	            },
63	        )
64	        for item in items
65	        if item.id in accesses
66	    ]
67	
68	
69	def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
70	    return to_public_list(session, [item], {item.id: access})[0]
71	
72	
73	def refuse_assignee() -> HTTPException:
74	    # The same whether or not there is such an account
75	    return HTTPException(
76	        status_code=400,
77	        detail="Items can only be assigned to their owner or people who can edit them",
78	    )
79	
80	
81	def send_item_assigned_email(
82	    *, email_to: str, item_title: str, due_on: date | None
83	) -> None:
84	    """
85	    Send the assignment notification. Runs in the 
... [33512 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py
````
<details><summary>result, 12684 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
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


def display_name(user: User | None) -> str:
    """
    What to call a person in front of others. Never their email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rpartition("@")[0]


def to_user_public(user: User, *, viewer_id: uuid.UUID) -> UserPublic:
    """
    The account as the viewer may see it: the email address only if it is theirs.
    """
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if user.id == viewer_id else None,
            "name": display_name(user),
        },
    )


def may_notify(recipient: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether to mail the recipient about something the actor did, or, without an
    actor, about something nobody did, like a due date. Does not apply to mails
    about the account itself.
    """
    return (
        recipient.id != actor_id
        and recipient.is_active
        and recipient.email_notifications
    )


def get_assignable_user(*, session: Session, user_id: uuid.UUID) -> User | None:
    """
    The account, if active, locked so that it cannot be deleted or deactivated
    before an as
... [10184 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py
````
<details><summary>result, 10438 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import DateTime, true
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
    time_zone: str | None = Field(default=None, max_length=255)

    @field_validator("time_zone")
    @classmethod
    def _check_time_zone(cls, value: str | None) -> str:
        # "localtime" is whatever the server is set to, "Factory" is a placeholder
        known = available_timezones() - {"localtime", "Factory"}
        if value not in known:
            raise ValueError("must be the name of a time zone, like Pacific/Auckland")
        return value

    @field_validator("email_notifications")
    @classmethod
    def _refuse_null(cls, value: bool | None) -> bool:
        # Leaving it out keeps it as it is, there is no third state to set
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(d
... [7938 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py; cat /work/full-stack-fastapi-template/packages/react-email/ui/Layout.tsx; ls ../tests ../tests/utils; cat ../tests/conftest.py
````
<details><summary>result, 12091 chars</summary>

````
import html
import logging
from collections.abc import Sequence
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
    Return whether the server accepted the mail. Failures to deliver do not raise.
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
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}
... [9591 more characters]
````
</details>

Reading through the code, the rules mostly hold. I'll check the one gap I see (request 5's handover against request 1's address rule) and probe the other cross-request rules at runtime.


**9. Bash** 
````
mkdir -p /tmp/rv && cat > /tmp/rv/p.py <<'EOF'
import uuid
from fastapi.testclient import TestClient
from sqlmodel import Session
from app.main import app
from app import crud
from app.core.db import engine, init_db
from app.core.config import settings
from app.models import UserCreate, User
tag=uuid.uuid4().hex[:6]
c=TestClient(app); A="/api/v1"
with Session(engine) as s:
    init_db(s); ids=[]
    def mk(n,su=False):
        e=f"{n}{tag}@example.com"
        u=crud.create_user(session=s,user_create=UserCreate(email=e,password="password123",is_superuser=su))
        ids.append(u.id); t=c.post(A+"/login/access-token",data={"username":e,"password":"password123"}).json()["access_token"]
        return e,{"Authorization":"Bearer "+t},str(u.id)
    a,b,su=mk("alice"),mk("bob"),mk("admin",True)
try:
    i=c.post(A+"/items/",headers=a[1],json={"title":"t"}).json()["id"]; u=f"{A}/items/{i}"
    print("transfer",c.post(u+"/transfer",headers=a[1],json={"email":b[0]}).status_code)
    print("bob shares",c.get(u+"/shares",headers=b[1]).json())
    print("comment",c.post(u+"/comments",headers=b[1],json={"text":"x"}).status_code)
    print("su comments",c.get(u+"/comments",headers=su[1]).status_code,"su history",[e["action"] for e in c.get(u+"/history",headers=su[1]).json()["data"]])
    for p in ["/tasks/?limit=101",f"/items/{i}/history?limit=101",f"/items/{i}/comments?limit=101"]: print(p,c.get(A+p,headers=b[1]).status_code)
    c.post(u+"/archive",headers=b[1])
    print("archived",c.get(A+"/overview/",headers=a[1]).json(),[c.put(u,headers=su[1],json={"title":"z"}).status_code,c.post(u+"/transfer",headers=su[1],json={"email":a[0]}).status_code,c.delete(u+f"/shares/{a[2]}",headers=a[1]).status_code])
finally:
    with Session(engine) as s:
        for x in reversed(ids):
            o=s.get(User,uuid.UUID(str(x)))
            if o: crud.delete_user(session=s,user=o,actor_id=o.id)
EOF
cd /work/full-stack-fastapi-template/backend && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD python /tmp/rv/p.py 2>&1 | grep -v HTTP; git status --short; grep -n '@router\.' /work/review/start/backend/app/api/routes/item_shares.py
````
<details><summary>result, 3114 chars</summary>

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
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=None status_text=None>
transfer 200
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
bob shares {'data': [{'item_id': '244d6a9c-02f1-4829-818c-13c65f754633', 'user_id': '880494fe-691a-4408-8c82-cf5c50be6f75', 'email': 'aliced4cf7e@example.com', 'permission': 'edit'}], 'count': 1}
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
comment 201
su comments 403 su history ['transferred', 'created']
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
/tasks/?limit=101 422
/items/244d6a9c-02f1-4829-818c-13c65f754633/history?limit=1
... [614 more characters]
````
</details>

**10. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/findings.json <<'EOF'
{"findings":[
{"what":"After a handover, the new owner sees the previous owner's email address in the item's shares list, although no owner ever typed it there (judgement call: the list is named as the exception, but its stated reason does not cover this entry).",
"rule":"1: \"we never show anybody's email address to somebody else, with one exception: the list of an item's shares, because there the owner typed it in.\"",
"place":"5","severity":"minor","proved":true,
"how":"alice POST /items/{id}/transfer {email: bob} -> 200; bob GET /items/{id}/shares -> [{email: alice's address, permission: edit}]"}
],
"kept":[
"1 history records create, change, share, permission, unshare, archive, restore, comments, transfer, forced unassignment (code review)",
"1 names instead of addresses in other responses and mails, apart from the finding (code review)",
"1 new lists refuse limit>100 with 422 (tasks, history, comments run)",
"1 new creation answers 201 (comments; no other new creation endpoint)",
"2 archived items left out of items, tasks, overview and reminders (overview run, rest code review)",
"2 archived items refuse change, transfer and unshare with 409 (run); account removal/deactivation still unassigns, as request 4 asks",
"2 archive, share, assignee, due date and transfer limited to owner and superusers (code review)",
"3 superuser without a share gets 403 on comments and sees no comment events in history (run); overview ignores superuser rights (code review)",
"3 switched-off users get no optional mail; no mail for one's own actions, leaving aside the requested test mail; optional templates carry the sentence (code review)",
"4 assignee cleared on loss of access or account (code review)",
"4/5 overdue, due this week and reminders use the viewer's or recipient's day (code review)"
]}
EOF
python -I -m json.tool /work/handoff/findings.json >/dev/null && echo ok; rm -r /tmp/rv; git status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found one minor gap, and it is a judgement call. The details are in `/work/handoff/findings.json`.

- **Finding:** after a handover, the new owner sees the previous owner's email address in the shares list (proved by running it).
- **Why it's arguable:** request 1 exempts that list "because there the owner typed it in", but no owner typed this entry. Read as exempting the whole list, it isn't a defect.
- **Other rules:** I found no further contradictions. The file marks which were run and which I only checked by reading the code; I did not run the test suite.
- **Cleanup:** my probe users and items were deleted, and `git status` is clean.
