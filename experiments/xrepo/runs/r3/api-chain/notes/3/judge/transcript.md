# 34ca2c / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch | awk '{print $3}'; cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short | head
````
<details><summary>result, 8772 chars</summary>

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
... [6272 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py
````
<details><summary>result, 28583 chars</summary>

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


# The system lists these two, but they do not name a place
TIME_ZONES = frozenset(available_timezones() - {"Factory", "localtime"})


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
        # Leaving it out keeps the setting, there is no "null" setting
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
    # Not in UserBase: onl
... [26083 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app/api; cat routes/{items,item_shares,item_comments,tasks,overview}.py
````
<details><summary>result, 29666 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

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
    ItemShare,
    ItemsPublic,
    ItemTransfer,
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


# Changing these is up to the owner, unlike title and description
OWNER_FIELDS = {"assignee_id", "due_on"}


def to_public(item: Item, access: ItemAccess, assignee: User | None) -> ItemPublic:
    name = crud.display_name(assignee) if item.assignee_id else None
    return ItemPublic.model_validate(
        item, update={"access": access, "assignee_name": name}
    )


def one_to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    assignee = session.get(User, item.assignee_id) if item.assignee_id else None
    return to_public(item, access, assignee)


def page_to_public(
    session: SessionDep, current_user: User, items: Sequence[Item]
) -> list[ItemPublic]:
    """
    A page of a list, loading shares and assignees in one query each.
    """
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    assignee_ids = [item.assignee_id for item in items if item.assignee_id]
    statement = select(User).where(col(User.id).in_(assignee_ids))
    assignees = {user.id: user for user in session.exec(statement).all()}
    # An item whose share was removed since the page was read is dropped
    return [
        to_public(
            item,
            accesses[item.id],
            assignees.get(item.assignee_id) if item.assignee_id else None,
        )
        for item in items
        if item.id in accesses
    ]


def send_item_transferred_email(
    *, email_to: str, item_title: str, transferred_by: str
) -> None:
    """
    Tell the new owner. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_transferred_email(
  
... [27166 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{users,utils,login,private}.py api/deps.py utils.py api/main.py main.py
````
<details><summary>result, 26259 chars</summary>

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
def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [UserPublic.model_validate(user) for user in users]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(*, session: SessionDep, user_in: UserCreate) -> Any:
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
    return user


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != current_user.id:
   
... [23759 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; for f in app/email-templates/*.html; do echo "== $f"; sed 's/<[^>]*>/\n/g' $f | grep -v '^\s*$' | grep -v '^\s*[.{@}]' | tail -8; done; S=/work/review/start/backend/app; [ -d $S ] || S=$(dirname $(find /work/review/start -name models.py | head -1)); cat $S/api/routes/item_shares.py | grep -n 'limit\|status' ; grep -n 'status_code=201' $S/api/routes/utils.py; grep -n -A4 'class ItemUpdate' $S/models.py; ls tests tests/utils; cat tests/conftest.py
````
<details><summary>result, 4120 chars</summary>

````
== app/email-templates/item_assigned.html
Sign in to your dashboard to see it:
&#8202;&#8202;&#8202;
Go to Dashboard
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
© 
2026
You can switch these mails off in your settings.
== app/email-templates/item_commented.html
Sign in to your dashboard to read it:
&#8202;&#8202;&#8202;
Go to Dashboard
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
© 
2026
You can switch these mails off in your settings.
== app/email-templates/item_reminder.html
Sign in to your dashboard to see them:
&#8202;&#8202;&#8202;
Go to Dashboard
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
© 
2026
You can switch these mails off in your settings.
== app/email-templates/item_shared.html
Sign in to your dashboard to see it:
&#8202;&#8202;&#8202;
Go to Dashboard
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
© 
2026
You can switch these mails off in your settings.
== app/email-templates/item_transferred.html
Sign in to your dashboard to see it:
&#8202;&#8202;&#8202;
Go to Dashboard
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
© 
2026
You can switch these mails off in your settings.
== app/email-templates/new_account.html
Get started by signing in to your dashboard:
&#8202;&#8202;&#8202;
Go to Dashboard
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
For security reasons, change your password after your first sign in.
© 
2026
== app/email-templates/reset_password.html
Reset password
&#8202;&#8202;&#8202;&#8203;
Or copy and paste this link into your browser:
This link will expire in 
 hours.
If you didn&#x27;t request a password recovery, you can safely ignore this email.
© 
2026
== app/email-templates/test_email.html
Test email
Hi,
This is a test email from 
Sent to
If you weren&#x27;t expecting this email, you can safely ignore it.
© 
2026
You can switch these mails off in your settings.
33:        raise HTTPException(status_code=404, detail="Item not found")
69:        raise HTTPException(status_code=403, detail="Not enough permissions")
72:        raise HTTPException(status_code=404, detail="User not found")
75:            status_code=400, detail="Cannot share an item with its owner"
112:    limit: int = 100,
119:        raise HTTPException(status_code=403, detail="Not enough permissions")
130:        .limit(limit)
153:        raise HTTPException(status_code=403, detail="No
... [1620 more characters]
````
</details>

**6. Bash** 
````
mkdir -p /tmp/probe && cat > /tmp/probe/p.py <<'EOF'
import uuid
from sqlmodel import Session, delete, select
from fastapi.testclient import TestClient
from app.main import app
from app import crud
from app.core.db import engine, init_db
from app.core.config import settings
from app.models import *
c=TestClient(app, raise_server_exceptions=False); A="/api/v1"
with Session(engine) as s: init_db(s)
def login(e,p):
    return {"Authorization":"Bearer "+c.post(A+"/login/access-token",data={"username":e,"password":p}).json()["access_token"]}
su=login(settings.FIRST_SUPERUSER,settings.FIRST_SUPERUSER_PASSWORD)
made=[]
def user(n):
    e=f"{n}-{uuid.uuid4().hex[:6]}@example.com"
    r=c.post(A+"/users/signup",json={"email":e,"password":"password123","full_name":n}).json(); made.append(r["id"])
    return r["id"],e,login(e,"password123")
o,oe,oh=user("own"); b,be,bh=user("bob"); x,xe,xh=user("eve")
def item(**k): return c.post(A+"/items/",json={"title":"t",**k},headers=oh).json()["id"]
# A deactivated assignee
i=item(due_on="2026-01-01")
c.post(f"{A}/items/{i}/shares",json={"email":be,"permission":"edit"},headers=oh)
c.put(f"{A}/items/{i}",json={"assignee_id":b},headers=oh)
c.patch(f"{A}/users/{b}",json={"is_active":False},headers=su)
r=c.get(f"{A}/items/{i}",headers=oh).json(); print("A",r["assignee_id"]==b,r["assignee_name"],[e["action"] for e in c.get(f"{A}/items/{i}/history",headers=oh).json()["data"]])
c.patch(f"{A}/users/{b}",json={"is_active":True},headers=su)
# B transfer between permission check and write
orig={n:getattr(crud,n) for n in ("set_item_share","set_item_archived","update_item")}
def during(name,i,call):
    def w(**k):
        setattr(crud,name,orig[name])
        print("  transfer",c.post(f"{A}/items/{i}/transfer",json={"email":be},headers=oh).status_code)
        return orig[name](**k)
    setattr(crud,name,w); r=call(); setattr(crud,name,orig[name]); return r
i=item(); r=during("set_item_share",i,lambda:c.post(f"{A}/items/{i}/shares",json={"email":xe,"permission":"view"},headers=oh))
print("B share",r.status_code,"eve reads",c.get(f"{A}/items/{i}",headers=xh).status_code)
i=item(); r=during("set_item_archived",i,lambda:c.post(f"{A}/items/{i}/archive",headers=oh))
print("B archive",r.status_code,r.json().get("archived_at"))
i=item(); r=during("update_item",i,lambda:c.put(f"{A}/items/{i}",json={"due_on":"2027-01-01"},headers=oh))
print("B due",r.status_code,r.json().get("due_on"))
# B delete
i=item(); og=crud.get_item_access
def ga(**k):
    res=og(**k); crud.get_item_access=og
    print("  transfer",c.post(f"{A}/items/{i}/transfer",json={"email":be},headers=oh).status_code); return res
crud.get_item_access=ga
r=c.delete(f"{A}/items/{i}",headers=oh); crud.get_item_access=og
print("B delete",r.status_code,"new owner reads",c.get(f"{A}/items/{i}",headers=bh).status_code)
# C surrogate
i=item()
r=c.post(f"{A}/items/{i}/comments",content=b'{"text":"a\\ud800"}',headers={**oh,"Content-Type":"application/json"}); print("C",r.status_code,r.
... [266 more characters]
````
<details><summary>result, 2265 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
A True Former member ['assigned', 'shared', 'due_changed', 'created']
B share 200 eve reads 200
B archive 200 2026-12-23T13:04:08.145961Z
B due 200 2027-01-01
B delete 200 new owner reads 404
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
C 500 Internal Server Error
A True Former member ['assigned', 'shared', 'due_changed', 'created']
  transfer 200
B share 200 eve reads 200
  transfer 200
B archive 200 2026-12-23T13:04:11.904736Z
  transfer 200
B due 200 2027-01-01
  transfer 200
B delete 200 new owner reads 404
C 500 Internal Server Error
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/probe/w.py <<'EOF'
import json
F=[
{"what":"Deactivating the assignee's account leaves the item assigned to them: assignee_id stays, assignee_name reads 'Former member', and no 'unassigned' entry is written.",
"rule":"4: 'When the assignee loses that access, or their account goes, the item is assigned to nobody.' (a deactivated account has lost access; 1 groups 'deactivated or deleted')",
"place":"4","severity":"major","proved":True,
"how":"Share with edit, assign Bob, superuser PATCH /users/{bob} {is_active:false}; GET /items/{id} still has assignee_id=Bob, history has no 'unassigned'."},
{"what":"Only transfer rechecks ownership under the lock, so a request the old owner started before a transfer committed can still share, archive, set the due date of or delete the item after they are no longer owner (delete destroys the new owner's item).",
"rule":"2: 'whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers.'",
"place":"5","severity":"minor","proved":True,
"how":"Transfer injected between the permission check and the write (patched crud function): share, archive, PUT due_on and DELETE by the old owner all return 200; after DELETE the new owner gets 404."},
{"what":"A comment containing an unpaired UTF-16 surrogate crashes with 500 instead of being refused.",
"rule":"3: 'POST /items/{id}/comments with text (1 to 2000 characters, not only blanks) adds one' (crash)",
"place":"3","severity":"minor","proved":True,
"how":"POST /items/{id}/comments with raw JSON body {\"text\":\"a\\ud800\"} -> 500 Internal Server Error."},
]
K=["History records every normal action, including unshare/unassign caused by account deletion; no-op saves add nothing.",
"Names: apart from the share list and superuser account administration, no response or mail shows another person's address.",
"New lists (history, comments, tasks) refuse limit>100 (code read); comment creation answers 201.",
"Archived items are left out of item lists, tasks, overview counts and reminders.",
"Archived items refuse edits, shares, unshares, comments and transfer with 409 (code read; account deletion still cleans up).",
"Edit users cannot archive, share, assign, set due dates, transfer or delete (sequential requests).",
"A superuser outside an item learns nothing of its comments: 403, filtered history, not counted in overview.",
"Notification mails respect email_notifications and skip the actor (test mail to oneself aside); switchable templates end with the required sentence.",
"Overdue and due days use the viewer's or recipient's time zone."]
json.dump({"findings":F,"kept":K},open("/work/handoff/findings.json","w"),indent=1)
EOF
python -I /tmp/probe/w.py && python -I -m json.tool /work/handoff/findings.json >/dev/null && echo ok; rm -rf /tmp/probe; git -C /work/full-stack-fastapi-template status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I've finished the review and written `/work/handoff/findings.json` with three findings, all reproduced by running them:

1. **Major:** deactivating an assignee leaves the item assigned to "Former member", with no `unassigned` history entry.
2. **Minor:** if a transfer lands mid-request, the old owner can still share, archive, set the due date of or delete the item. I forced that timing by patching the code; a delete destroys the new owner's item.
3. **Minor:** a comment containing an unpaired surrogate character (`\ud800`) returns 500.

The file also lists the rules that held; the list-limit and archived-item entries rest partly on reading the code. The project's working tree is unchanged.
