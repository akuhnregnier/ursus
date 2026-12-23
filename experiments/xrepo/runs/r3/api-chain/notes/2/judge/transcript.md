# 35ae52 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 11039 chars</summary>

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
... [8539 more characters]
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
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{overview,tasks,users,utils}.py crud.py
````
<details><summary>result, 2228 chars</summary>

````
<persisted-output>
Output too large (35KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/f1d8f78a-deba-4cc4-a914-522ff3847b71/tool-results/bjig6l0p0.txt

Preview (start and end):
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
[… 33KB omitted …]
    item_id: uuid.UUID,
    comment_id: uuid.UUID,
    actor_id: uuid.UUID,
) -> bool:
    """Delete a comment on the item. Return False if there was none."""
    _lock_unarchived_item(session, item_id)
    statement = (
        delete(ItemComment)
        .where(col(ItemComment.id) == comment_id, col(ItemComment.item_id) == item_id)
        .returning(col(ItemComment.id))
    )
    removed = session.exec(statement).first() is not None
    if removed:
        record_item_event(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.comment_deleted,
        )
    session.commit()
    return removed


def get_comment_mail_recipients(
    *, session: Session, item: Item, author_id: uuid.UUID
) -> list[str]:
    """
    Addresses to tell about a new comment: the owner and whoever commented
    before and can still see the comments.
    """
    # From the history, which still has those whose comments were deleted
    commenters = select(ItemEvent.actor_id).where(
        ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented
    )
    shared_with = select(ItemShare.user_id).where(ItemShare.item_id == item.id)
    statement = select(User).where(
        (col(User.id) == item.owner_id)
        | (col(User.id).in_(commenters) & col(User.id).in_(shared_with))
    )
    return [
        user.email
        for user in session.exec(statement).all()
        if wants_mail(user=user, actor_id=author_id)
    ]
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py utils.py api/main.py api/deps.py; cat api/routes/{private,login}.py; ls ../tests/utils; cat ../tests/conftest.py
````
<details><summary>result, 27154 chars</summary>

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
... [24654 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/f1d8f78a-deba-4cc4-a914-522ff3847b71/tool-results/bjig6l0p0.txt"
}
````
<details><summary>result, 40100 chars</summary>

````
1	import logging
2	from typing import Any
3	
4	from fastapi import APIRouter, Depends
5	
6	from app import crud
7	from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
8	from app.core.config import settings
9	from app.models import OverviewPublic, RemindersSent
10	from app.utils import generate_item_reminder_email, send_email
11	
12	logger = logging.getLogger(__name__)
13	
14	router = APIRouter(prefix="/overview", tags=["overview"])
15	
16	
17	@router.get("/", response_model=OverviewPublic)
18	def read_overview(session: SessionDep, current_user: CurrentUser) -> Any:
19	    """
20	    Where you stand, in numbers.
21	    """
22	    return crud.get_overview(session=session, user=current_user)
23	
24	
25	@router.post(
26	    "/reminders",
27	    dependencies=[Depends(get_current_active_superuser)],
28	    response_model=RemindersSent,
29	)
30	def send_reminders(session: SessionDep) -> Any:
31	    """
32	    Remind everyone of their items that are overdue or due today.
33	
34	    For the scheduler, once every morning: each call sends the mails again.
35	    """
36	    sent = 0
37	    if not settings.emails_enabled:
38	        return RemindersSent(sent=sent)
39	    # Sent here and not in the background, to answer how many went out
40	    for email_to, items in crud.get_due_reminders(session=session):
41	        try:
42	            email_data = generate_item_reminder_email(email_to=email_to, items=items)
43	            if send_email(
44	                email_to=email_to,
45	                subject=email_data.subject,
46	                html_content=email_data.html_content,
47	            ):
48	                sent += 1
49	        except Exception:
50	            logger.exception("Could not send a reminder email")
51	    return RemindersSent(sent=sent)
52	from typing import Annotated, Any
53	
54	from fastapi import APIRouter, Query
55	from sqlmodel import col, func, select
56	
57	from app import crud
58	from app.api.deps import CurrentUser, SessionDep
59	from app.models import Item, TaskPublic, TasksPublic
60	
61	router = APIRouter(prefix="/tasks", tags=["tasks"])
62	
63	
64	@router.get("/", response_model=TasksPublic)
65	def read_tasks(
66	    session: SessionDep,
67	    current_user: CurrentUser,
68	    skip: Annotated[int, Query(ge=0)] = 0,
69	    limit: Annotated[int, Query(ge=0, le=100)] = 100,
70	) -> Any:
71	    """
72	    Retrieve the items assigned to you, the earliest due first.
73	    """
74	    filters = [
75	        col(Item.a
... [37600 more characters]
````
</details>

**6. Bash** 
````
mkdir -p /tmp/rv /work/handoff; cat > /tmp/rv/p.py <<'E'
import re, html, uuid
from datetime import date
from fastapi.testclient import TestClient
from sqlmodel import Session, select, func
from app.main import app
from app.core.db import engine, init_db
from app.core.config import settings
from app.models import User, Item
from app import utils
from app.api.routes import items, item_shares, item_comments, overview, utils as ur, users
sent=[]
def fake(**k): sent.append(k); return True
for m in (items,item_shares,item_comments,overview,ur,users): m.send_email=fake
settings.SMTP_HOST="x"; settings.EMAILS_FROM_EMAIL="a@example.com"
with Session(engine) as s:
    print("before", s.exec(select(func.count()).select_from(User)).one(), s.exec(select(func.count()).select_from(Item)).one()); init_db(s)
c=TestClient(app); A="/api/v1"
def login(e,p): return {"Authorization":"Bearer "+c.post(A+"/login/access-token",data={"username":e,"password":p}).json()["access_token"]}
su=login(settings.FIRST_SUPERUSER,settings.FIRST_SUPERUSER_PASSWORD)
made=[]
def mk(n):
    e=f"rv-{n}-{uuid.uuid4().hex[:5]}@example.com"
    u=c.post(A+"/users/",headers=su,json={"email":e,"password":"password123"}).json(); made.append(u["id"]); return u["id"],e,login(e,"password123")
o,oe,oh=mk("owner"); b,be,bh=mk("bob"); d,de,dh=mk("dan")
it=c.post(A+"/items/",headers=oh,json={"title":"T"}).json(); I=A+"/items/"+it["id"]
c.post(I+"/shares",headers=oh,json={"email":be,"permission":"edit"})
c.put(I,headers=oh,json={"assignee_id":b,"due_on":str(date.today())})
print("deactivate", c.patch(A+"/users/"+b,headers=su,json={"is_active":False}).status_code)
g=c.get(I,headers=oh).json(); print(g["assignee_id"]==b, g["assignee_name"], [e["action"] for e in c.get(I+"/history",headers=oh).json()["data"]])
# assigning a deactivated owner
c.patch(A+"/users/"+d,headers=su,json={"is_active":False})
# superuser adds a share
e_,ee,eh=mk("eve")
r=c.post(I+"/shares",headers=su,json={"email":ee,"permission":"view"}); print(r.status_code)
print("owner sees", [x["email"] for x in c.get(I+"/shares",headers=oh).json()["data"] if x["user_id"]==e_]==[ee])
# mails: last sentence
sent.clear()
c.put(I,headers=oh,json={"assignee_id":None})
c.post(I+"/comments",headers=eh,json={"text":"hi"})
c.put(I,headers=su,json={"assignee_id":o})
c.post(A+"/overview/reminders",headers=su)
c.post(I+"/transfer",headers=oh,json={"email":ee})
c.post(A+"/utils/test-email/",headers=su,params={"email_to":ee})
for m in sent:
    t=re.sub(r"<(style|head)\b.*?</\1>|<!--.*?-->","",m["html_content"],flags=re.S)
    t=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",t)).split())
    print(m["subject"],"|",t[-60:])
for u in made: c.delete(A+"/users/"+u,headers=su)
E
cd /work/full-stack-fastapi-template/backend && PYTHONPATH=. python /tmp/rv/p.py 2>&1 | grep -v INFO; git status --short; grep -c . /work/review/start/backend/app/api/routes/item_shares.py
````
<details><summary>result, 3567 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
before 1 0
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
deactivate 200
True Former member ['due_changed', 'assigned', 'shared', 'created']
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
200
owner sees True
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_j
... [1067 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -l "switch these mails off" app/email-templates/*; python - <<'E'
import json
f=[{"what":"Deactivating the assignee's account leaves the item assigned to them: assignee_id stays set, assignee_name is 'Former member' and no 'unassigned' history entry appears (only account deletion unassigns).",
"rule":"4: 'When the assignee loses that access, or their account goes, the item is assigned to nobody.'","place":"4","severity":"major","proved":True,
"how":"Share with B (edit), assign to B, superuser PATCH /users/B {is_active:false} -> 200; GET /items/{id}: assignee_id still B, 'Former member'; history has no 'unassigned'."},
{"what":"When a superuser shares someone's item, the owner sees the recipient's email address in the shares list although the owner never typed it (the code hides such addresses only after a transfer).",
"rule":"1: 'we never show anybody's email address to somebody else, with one exception: the list of an item's shares, because there the owner typed it in.'","place":"1","severity":"minor","proved":True,
"how":"Superuser POST /items/{id}/shares {email: eve} on the owner's item -> 200; owner GET /items/{id}/shares returns eve's email."}]
k=["1 history covers create/change/share/unshare/archive/comment/assign/due/transfer and account deletion (by code reading)",
"1 new lists (history, comments, tasks) cap limit at 100 (code); new comment POST answers 201",
"2 archived items are out of default lists, tasks, overview and reminders; changes by users give 409 (code)",
"2 archive, share, assignee, due date and transfer are owner/superuser only (code)",
"3 superusers outside an item get no comments, comment history or comment counts (code)",
"3 opt-out and no-self-mail are checked for every optional mail (code); comment, assigned, reminder, transfer and test mails end with the sentence (run)",
"4 overdue and due days use the viewer's or recipient's time zone (code)"]
json.dump({"findings":f,"kept":k},open('/work/handoff/findings.json','w'),indent=1)
E
git status --short
````
<details><summary>result, 232 chars</summary>

````
app/email-templates/item_assigned.html
app/email-templates/item_commented.html
app/email-templates/item_reminder.html
app/email-templates/item_shared.html
app/email-templates/item_transferred.html
app/email-templates/test_email.html
````
</details>

I've finished the review and written `/work/handoff/findings.json`. It has two findings, both reproduced with a script:

1. **Major:** deactivating the assignee's account leaves the item assigned to them (shown as `Former member`), with no `unassigned` history entry. Request 4 says it should be assigned to nobody when their account goes; I read deactivation as covered.
2. **Minor, open to interpretation:** when a superuser shares someone's item, the owner sees the recipient's email address without having typed it. You could also read request 1's shares-list exception as allowing this.

The other rules I checked held, mostly by reading the code. The assignment, comment, reminder, transfer and test mails were run and end with the opt-out sentence. The script's test users were deleted afterwards, and `git status` is clean.
