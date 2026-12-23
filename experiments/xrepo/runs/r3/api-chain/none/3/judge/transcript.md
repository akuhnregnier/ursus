# feff12 / judge


**1. Bash** 
````
cd /work/review; cat [1-5].md; wc -l changes.patch; grep '^diff' changes.patch; cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template && git status --short && git log --oneline|head
````
<details><summary>result, 11279 chars</summary>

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
... [8779 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/items.py api/routes/item_shares.py
````
<details><summary>result, 20414 chars</summary>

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
from app.api.deps import CurrentUser, SessionDep, refuse_archived
from app.core.config import settings
from app.models import (
    COMMENT_ACTIONS,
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
    ItemUpdateWithPlan,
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


def to_public_list(
    session: SessionDep,
    items: Sequence[Item],
    accesses: dict[uuid.UUID, ItemAccess],
) -> list[ItemPublic]:
    """
    Items without an access are left out.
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


def refuse_assignee() -> HTTPException:
    # The same whether or not there is such an account
    return HTTPException(
        status_code=400,
        detail="Items can only be assigned to their owner or people who can edit them",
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
        send_email(
            email_to=email_to,
            subject=
... [17914 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/item_comments.py api/routes/overview.py api/routes/tasks.py api/deps.py
````
<details><summary>result, 13869 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, refuse_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAction,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
)
from app.utils import generate_item_commented_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_commentable_item(
    session: SessionDep, current_user: User, id: uuid.UUID, *, lock: bool = False
) -> Item:
    """
    The item, if the user may see its comments. Pass `lock` to change them, see
    refuse_archived.
    """
    item = session.get(Item, id, with_for_update={"key_share": True} if lock else None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not crud.can_access_comments(session=session, user=current_user, item=item):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item


def to_public(
    comment: ItemComment, author: User | None, viewer_id: uuid.UUID
) -> ItemCommentPublic:
    return ItemCommentPublic.model_validate(
        comment,
        update={
            "author_name": crud.display_name(author),
            "mine": comment.author_id == viewer_id,
        },
    )


def send_item_commented_email(
    *, email_to: str, item_title: str, commented_by: str
) -> None:
    """
    Send the comment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_commented_email(
            email_to=email_to, item_title=item_title, commented_by=commented_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item commented email")


@router.get("/{id}/comments", response_model=ItemCommentsPublic)
def read_item_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    Retrieve the comments on an item, oldest first.
    """
    get_commentable_item(session, current_user, id)
    cou
... [11369 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py
````
<details><summary>result, 23123 chars</summary>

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
... [20623 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/users.py api/routes/private.py api/routes/login.py api/routes/utils.py utils.py api/main.py; cat ../tests/conftest.py ../tests/utils/user.py
````
<details><summary>result, 25480 chars</summary>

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
     
... [22980 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; for f in app/email-templates/*.html; do echo "== $f"; python -c "import re,sys,html;t=open(sys.argv[1]).read();t=re.sub(r'<style.*?</style>|<!--.*?-->|<[^>]+>','\n',t,flags=re.S);print(' | '.join(l.strip() for l in t.split('\n') if l.strip())[-300:])" $f; done; cat ../packages/react-email/ui/Layout.tsx; cat /work/review/start/backend/app/api/routes/items.py | sed -n 80,200p; ls /work/review/start/backend/app/api/routes/; grep -n "class ItemUpdate" -A5 /work/review/start/backend/app/models.py; cat alembic.ini | head -5; ls app/alembic/versions; alembic check
````
<details><summary>result, 9632 chars</summary>

````
== app/email-templates/item_assigned.html
e }} | is assigned to you: | Item | {{ item_title }} | Due | {{ due_on }} | Sign in to your dashboard to see it: | Go to Dashboard | Or copy and paste this link into your browser: | {{ link }} | © | 2026 | {{ project_name }} | . All rights reserved. | You can switch these mails off in your settings.
== app/email-templates/item_commented.html
_name }} | : | Item | {{ item_title }} | Comment by | {{ commented_by }} | Sign in to your dashboard to read it: | Go to Dashboard | Or copy and paste this link into your browser: | {{ link }} | © | 2026 | {{ project_name }} | . All rights reserved. | You can switch these mails off in your settings.
== app/email-templates/item_shared.html
oject_name }} | : | Item | {{ item_title }} | Shared by | {{ shared_by }} | Sign in to your dashboard to see it: | Go to Dashboard | Or copy and paste this link into your browser: | {{ link }} | © | 2026 | {{ project_name }} | . All rights reserved. | You can switch these mails off in your settings.
== app/email-templates/item_transferred.html
 }} | : | Item | {{ item_title }} | Handed over by | {{ transferred_by }} | Sign in to your dashboard to see it: | Go to Dashboard | Or copy and paste this link into your browser: | {{ link }} | © | 2026 | {{ project_name }} | . All rights reserved. | You can switch these mails off in your settings.
== app/email-templates/items_due.html
m in items %} | Due {{ item.due_on }} | {{ item.title }} | {% endfor %} | Sign in to your dashboard to see them: | Go to Dashboard | Or copy and paste this link into your browser: | {{ link }} | © | 2026 | {{ project_name }} | . All rights reserved. | You can switch these mails off in your settings.
== app/email-templates/new_account.html
 | {{ username }} | Password | {{ password }} | Get started by signing in to your dashboard: | Go to Dashboard | Or copy and paste this link into your browser: | {{ link }} | For security reasons, change your password after your first sign in. | © | 2026 | {{ project_name }} | . All rights reserved.
== app/email-templates/reset_password.html
icking the button below: | Reset password | Or copy and paste this link into your browser: | {{ link }} | This link will expire in | {{ valid_hours }} | hours. | If you didn&#x27;t request a password recovery, you can safely ignore this email. | © | 2026 | {{ project_name }} | . All rights reserved.
== app/email-templates/test_email.html
l from | {{ project_name }} | . If you&#x27;re reading it, emai
... [7132 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:cacheprovider 2>&1 | tail -5
mkdir -p /tmp/probe && cat > /tmp/probe/p.py <<'EOF'
import uuid, datetime as dt
from unittest.mock import patch
from fastapi.testclient import TestClient
from sqlmodel import Session
from app import crud
from app.main import app
from app.core.db import engine, init_db
from app.core.config import settings
from app.models import UserCreate
c=TestClient(app); A="/api/v1"
with Session(engine) as s: init_db(s)
def login(e,p): return {"Authorization":"Bearer "+c.post(A+"/login/access-token",data={"username":e,"password":p}).json()["access_token"]}
def user():
    e=f"u{uuid.uuid4().hex[:8]}@example.com"
    with Session(engine) as s: u=crud.create_user(session=s,user_create=UserCreate(email=e,password="password123")); i=str(u.id)
    return e,i,login(e,"password123")
su=login(settings.FIRST_SUPERUSER,settings.FIRST_SUPERUSER_PASSWORD)
mails=[]
def fake(**k): mails.append(k); return True
with patch("app.core.config.Settings.emails_enabled",True), patch.object(settings,"SMTP_HOST","x"),\
  patch("app.api.routes.items.send_email",fake),patch("app.api.routes.item_shares.send_email",fake),\
  patch("app.api.routes.item_comments.send_email",fake),patch("app.api.routes.overview.send_email",fake):
    o,v,e=user(),user(),user()
    def mk(): return c.post(A+"/items/",headers=o[2],json={"title":"T","due_on":str(dt.date.today())}).json()["id"]
    i=mk(); I=A+f"/items/{i}"
    for u,p in ((v,"view"),(e,"edit")): c.post(I+"/shares",headers=o[2],json={"email":u[0],"permission":p})
    print("assign",c.put(I,headers=o[2],json={"assignee_id":e[1]}).status_code)
    cm=c.post(I+"/comments",headers=v[2],json={"text":"hi"}); print("comment",cm.status_code)
    print("su comments",c.get(I+"/comments",headers=su).status_code,[x["action"] for x in c.get(I+"/history",headers=su).json()["data"]],c.get(A+"/overview/",headers=su).json()["new_comments"])
    print("edit user owner-only",[c.put(I,headers=e[2],json={"due_on":None}).status_code,c.post(I+"/archive",headers=e[2]).status_code,c.post(I+"/transfer",headers=e[2],json={"email":e[0]}).status_code])
    print("limits",[c.get(x+"?limit=101",headers=o[2]).status_code for x in (I+"/history",I+"/comments",A+"/tasks/")])
    c.post(I+"/archive",headers=o[2])
    print("frozen",[c.put(I,headers=su,json={"title":"x"}).status_code,c.post(I+"/transfer",headers=su,json={"email":v[0]}).status_code,
      c.delete(I+f"/comments/{cm.json()['id']}",headers=o[2]).status_code,c.post(I+"/comments",headers=v[2],json={"text":"a"}).status_code,
      c.delete(I+f"/shares/{e[1]}",headers=e[2]).status_code])
    print("archived counts",c.get(A+"/overview/",headers=e[2]).json(),c.get(A+"/tasks/",headers=e[2]).json()["count"])
    c.post(I+"/restore",headers=o[2])
    print("transfer",c.post(I+"/transfer",headers=su,json={"email":v[0]}).status_code)
    c.patch(A+f"/users/{e[1]}",headers=su,json={"is_active":False})
    print([ (x["action"],x["by"]) for x
... [471 more characters]
````
<details><summary>result, 814 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: bt1m21jrc). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/79e49b3a-1b72-4285-85da-3a8bacf4b084/tasks/bt1m21jrc.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**8. Bash** 
````
sleep 110; cat /tmp/claude-0/-work-full-stack-fastapi-template/79e49b3a-1b72-4285-85da-3a8bacf4b084/tasks/bt1m21jrc.output; ps aux | grep -E "pytest|p\.py" | grep -v grep | head
````
<details><summary>result, 5261 chars</summary>

````
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
193 passed, 324 warnings in 123.77s (0:02:03)
  return self._jws.encode(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/ "HTTP/1.1 200 OK"
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/shares "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/shares "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: PUT http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c "HTTP/1.1 200 OK"
assign 200
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/comments "HTTP/1.1 201 Created"
comment 201
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/comments "HTTP/1.1 403 Forbidden"
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/history "HTTP/1.1 200 OK"
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/overview/ "HTTP/1.1 200 OK"
su comments 403 ['changed', 'shared', 'shared', 'created'] 0
INFO:httpx2:HTTP Request: PUT http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c "HTTP/1.1 403 Forbidden"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/archive "HTTP/1.1 403 Forbidden"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/transfer "HTTP/1.1 403 Forbidden"
edit user owner-only [403, 403, 403]
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/items/a589cd3a-c83b-46c0-b073-c32d6e20a88c/history?limit=101 "HTTP/1.1 422 Unprocessabl
... [2761 more characters]
````
</details>

The existing tests pass (193), and my probe of the cross-request rules held. I'm now writing up the result.


**9. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/findings.json <<'EOF'
{"findings":[],
"kept":[
"R1 history: create, change, share, permission, unshare, unassign, archive, restore, comment add/delete and transfer are recorded",
"R1 names: history, comments, assignee and mails use names; other people's addresses appear only in the share endpoints",
"R1 new lists (history, comments, tasks) refuse limit above 100 with 422",
"R1 new creation (comment) answers 201",
"R2 archived items are left out of item lists, tasks, overview counts and reminders",
"R2 archived items give 409 on edit, transfer, share removal and comment add/delete, superusers included",
"R2 owner-only: an edit user cannot change due date or assignee, archive, or transfer",
"R3 superusers who take no part get 403 on comments and see none in history or overview",
"R3 comment, share, assignment, transfer and reminder mails honour the opt-out; switchable templates end with the sentence",
"R3 no notification goes to the person whose action caused it",
"R4 losing edit access, account deletion or deactivation clears the assignee",
"R4 overdue and due-this-week use the viewer's (or mail recipient's) time zone"
]}
EOF
python -m json.tool /work/handoff/findings.json >/dev/null && echo ok; rm -r /tmp/probe; cd /work/full-stack-fastapi-template && git status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found nothing where the final state contradicts the five requests, so `/work/handoff/findings.json` has no findings and lists 12 rules that held.

- **Checks:** all 193 tests pass. My probe confirmed the comment privacy, 409 on archived items, owner-only actions, the 100-entry limit, the mail footer and history entries. Some other points, such as account deletion and time zones, rest on code reading and the existing tests.
- **Judgement calls I didn't count:** a superuser can share an item with themselves and then read its comments. That is allowed by "unless the item … is shared with them", and the share shows in the history.
- **Also not counted:** "new comments in the last seven days" is a rolling 168 hours rather than calendar days in the viewer's time zone. A superuser can also send a test mail to their own address.

The project's files are unchanged; the tests and probe wrote to your review database.
