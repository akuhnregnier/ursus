# 2 / record


**1. Bash** 
````
cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short; git log --stat --format='--- %h %s%n%b' -15 | head -150; ls docs; wc -w docs/*.md *.md backend/*.md; ls /work/handoff
````
<details><summary>result, 8434 chars</summary>

````
--- 4a363b4 Add the morning overview, reminders and handing items over
- GET /overview/ and POST /overview/reminders
- POST /items/{id}/transfer; the previous owner keeps edit
- Share addresses the new owner did not type are hidden (migration
  085ebded780d adds itemshare.email_hidden)
- send_email returns whether the server took the mail


 .../085ebded780d_add_itemshare_email_hidden.py     |  25 ++
 backend/app/api/main.py                            |   2 +
 backend/app/api/routes/item_shares.py              |  35 ++-
 backend/app/api/routes/items.py                    |  84 ++++++-
 backend/app/api/routes/overview.py                 |  51 ++++
 backend/app/crud.py                                | 181 +++++++++++++-
 backend/app/email-templates/item_reminder.html     |   1 +
 backend/app/email-templates/item_transferred.html  |   1 +
 backend/app/models.py                              |  30 ++-
 backend/app/utils.py                               |  46 +++-
 backend/tests/api/routes/test_item_transfer.py     | 273 +++++++++++++++++++++
 backend/tests/api/routes/test_overview.py          | 249 +++++++++++++++++++
 backend/tests/api/test_send_email.py               |  18 ++
 docs/product.md                                    |  60 ++++-
 packages/react-email/emails/item_reminder.tsx      |  59 +++++
 packages/react-email/emails/item_transferred.tsx   |  60 +++++
 16 files changed, 1139 insertions(+), 36 deletions(-)
--- 61083ed Add item assignees, due dates, the task list and user time zones
PUT /items/{id} takes assignee_id and due_on, owner only; ItemUpdate stays the
content that edit users may change. Losing edit access or deleting the account
unassigns. New mail template item_assigned, exported with bun.


 ...abfc063_add_item_assignee_due_date_and_user_.py |  33 ++
 backend/app/api/main.py                            |   2 +
 backend/app/api/routes/items.py                    |  64 +++-
 backend/app/api/routes/tasks.py                    |  52 +++
 backend/app/crud.py                                | 172 ++++++++--
 backend/app/email-templates/item_assigned.html     |   1 +
 backend/app/models.py                              |  63 +++-
 backend/app/utils.py                               |  22 +-
 backend/tests/api/routes/test_item_tasks.py        | 360 +++++++++++++++++++++
 docs/product.md                                    |  57 +++-
 
... [5934 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/docs/product.md"
}
````
<details><summary>result, 37735 chars</summary>

````
1	# Sharing items with other users
2	
3	Owners share single items with other users as `view` or `edit`, every item has a history of what happened to it, items can be [archived](#archive), people can [comment](#comments) on them, and items can be [assigned to somebody with a due date](#tasks-who-does-what-by-when). There is a [morning overview](#the-morning-overview) with reminders, and an item can be [handed over](#handing-over) to somebody else. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
4	
5	## Backend conventions
6	
7	These are hard rules for the sharing, history, archive, comment, task, overview and hand-over work.
8	
9	- Follow the existing backend layout:
10	  - SQLModel tables and API schemas in `backend/app/models.py`
11	  - DB helpers in `backend/app/crud.py`
12	  - routes in `backend/app/api/routes/`, with routers registered in `app/api/main.py`
13	- Errors are `HTTPException` with a `detail` string. Ids are UUIDs. List responses are `{data, count}`.
14	- Do not edit `frontend/`, and do not commit a regenerated frontend client (the pre-commit hook `scripts/generate-client.sh` writes into `frontend/`).
15	- Every change to an item, or to who can reach it, goes through a helper in `crud.py` that records it in the [history](#item-history).
16	- Other people's email addresses are never shown: see [Names](#names).
17	- `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.
18	
19	## Rules for new parts of the API
20	
21	These apply to everything added from the item history on. Existing addresses stay as they are (status codes, limits), because the frontend depends on them.
22	
23	- A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422. New lists also refuse a negative `skip` or `limit` with 422.
24	- Where something new is created, the answer is 201.
25	
26	## Names
27	
28	We never show anybody's email address to somebody else. Wherever a person appears to others, in the API and in mails, they appear as (`crud.display_name`):
29	
30	1. `Former member`, if the account is deactivated or deleted;
31	2. otherwise the full name (surrounding spaces removed), if there is one;
32	3. otherwise the part of the address before the `@`.
33	
34	The one exception is the list of an item's shares, where the owner typed the address in. This covers `GET /items/{id}/shares` and the entry that `POST /items/{id}/shares` returns for the address just sent. After an it
... [35235 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py models.py utils.py
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/6b0d6c19-0529-462e-a987-42d8e9b0c543/tool-results/bsud72pnq.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from datetime import date, datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, exists, func, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemPublic,
    ItemShare,
    ItemUpdate,
    ItemUpdateRequest,
    OverviewPublic,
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
    session.commit()
    session.refresh(db_user)
    return db_user


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares and assignments
    that go with it.
    """
    # Holds back new shares with this user until the deletion is committed
    session.exec(select(User.id).where(User.id == user.id).with_for_update())
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    )
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/main.py api/deps.py api/routes/{items,item_shares,item_comments,overview,tasks,users,utils,login,private}.py core/config.py
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (42.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/6b0d6c19-0529-462e-a987-42d8e9b0c543/tool-results/buuzqoiak.txt

Preview (first 2KB):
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
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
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
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/6b0d6c19-0529-462e-a987-42d8e9b0c543/tool-results/bsud72pnq.txt"
}
````
<details><summary>result, 48815 chars</summary>

````
1	import uuid
2	from collections.abc import Sequence
3	from datetime import date, datetime, timedelta
4	from typing import Any
5	from zoneinfo import ZoneInfo
6	
7	from fastapi import HTTPException
8	from sqlalchemy import ColumnElement
9	from sqlalchemy.dialects.postgresql import insert
10	from sqlmodel import Session, col, delete, exists, func, or_, select, update
11	
12	from app.core.security import get_password_hash, verify_password
13	from app.models import (
14	    Item,
15	    ItemAccess,
16	    ItemAction,
17	    ItemComment,
18	    ItemCreate,
19	    ItemEvent,
20	    ItemPublic,
21	    ItemShare,
22	    ItemUpdate,
23	    ItemUpdateRequest,
24	    OverviewPublic,
25	    SharePermission,
26	    User,
27	    UserCreate,
28	    UserUpdate,
29	    get_datetime_utc,
30	)
31	
32	
33	def create_user(*, session: Session, user_create: UserCreate) -> User:
34	    db_obj = User.model_validate(
35	        user_create, update={"hashed_password": get_password_hash(user_create.password)}
36	    )
37	    session.add(db_obj)
38	    session.commit()
39	    session.refresh(db_obj)
40	    return db_obj
41	
42	
43	def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
44	    user_data = user_in.model_dump(exclude_unset=True)
45	    extra_data = {}
46	    if "password" in user_data:
47	        password = user_data["password"]
48	        hashed_password = get_password_hash(password)
49	        extra_data["hashed_password"] = hashed_password
50	    db_user.sqlmodel_update(user_data, update=extra_data)
51	    session.add(db_user)
52	    session.commit()
53	    session.refresh(db_user)
54	    return db_user
55	
56	
57	def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
58	    """
59	    Delete an account with its items, recording the shares and assignments
60	    that go with it.
61	    """
62	    # Holds back new shares with this user until the deletion is committed
63	    session.exec(select(User.id).where(User.id == user.id).with_for_update())
64	    statement = (
65	        delete(ItemShare)
66	        .where(col(ItemShare.user_id) == user.id)
67	        .returning(col(ItemShare.item_id))
68	    )
69	    for item_id in session.exec(statement).scalars().all():
70	        record_item_event(
71	            session=session,
72	            item_id=item_id,
73	            actor_id=actor_id,
74	            action=ItemAction.unshared,
75	        )
76	    # After the shares: assigning somebody waits for these rows, so that n
... [46315 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/6b0d6c19-0529-462e-a987-42d8e9b0c543/tool-results/buuzqoiak.txt"
}
````
<details><summary>result, 48835 chars</summary>

````
1	from fastapi import APIRouter
2	
3	from app.api.routes import (
4	    item_comments,
5	    item_shares,
6	    items,
7	    login,
8	    overview,
9	    private,
10	    tasks,
11	    users,
12	    utils,
13	)
14	from app.core.config import settings
15	
16	api_router = APIRouter()
17	api_router.include_router(login.router)
18	api_router.include_router(users.router)
19	api_router.include_router(utils.router)
20	api_router.include_router(items.router)
21	api_router.include_router(item_shares.router)
22	api_router.include_router(item_comments.router)
23	api_router.include_router(tasks.router)
24	api_router.include_router(overview.router)
25	
26	
27	if settings.FASTAPI_ENV == "development":
28	    api_router.include_router(private.router)
29	from collections.abc import Generator
30	from typing import Annotated
31	
32	import jwt
33	from fastapi import Depends, HTTPException, status
34	from fastapi.security import OAuth2PasswordBearer
35	from jwt.exceptions import InvalidTokenError
36	from pydantic import ValidationError
37	from sqlmodel import Session
38	
39	from app.core import security
40	from app.core.config import settings
41	from app.core.db import engine
42	from app.models import TokenPayload, User
43	
44	reusable_oauth2 = OAuth2PasswordBearer(
45	    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
46	)
47	
48	
49	def get_db() -> Generator[Session]:
50	    with Session(engine) as session:
51	        yield session
52	
53	
54	SessionDep = Annotated[Session, Depends(get_db)]
55	TokenDep = Annotated[str, Depends(reusable_oauth2)]
56	
57	
58	def get_current_user(session: SessionDep, token: TokenDep) -> User:
59	    try:
60	        payload = jwt.decode(
61	            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
62	        )
63	        token_data = TokenPayload(**payload)
64	    except InvalidTokenError, ValidationError:
65	        raise HTTPException(
66	            status_code=status.HTTP_403_FORBIDDEN,
67	            detail="Could not validate credentials",
68	        )
69	    user = session.get(User, token_data.sub)
70	    if not user:
71	        raise HTTPException(status_code=404, detail="User not found")
72	    if not user.is_active:
73	        raise HTTPException(status_code=400, detail="Inactive user")
74	    return user
75	
76	
77	CurrentUser = Annotated[User, Depends(get_current_user)]
78	
79	
80	def get_current_active_superuser(current_user: CurrentUser) -> User:
81	    if not current_user.is_superuser:
82	        raise HTTPExcep
... [46335 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cd backend/app; for f in email-templates/*.html; do echo "$f $(grep -c 'switch these mails off' $f)"; done; grep -H -E '^(down_)?revision' alembic/versions/{*085e,*c8ec,*4f60,*b3f1,*97c8}*.py; grep -L zzz alembic/versions/*.py; grep -l itemshare alembic/versions/*.py; cd ..; grep -rn "ItemUpdate.model_fields\|ItemUpdate\.\|set(ItemUpdate" tests | head; grep -n "SMTP\|EMAILS" ../.env; grep -n -A8 "def db(" tests/conftest.py; grep -rniE "overview/reminders|scheduler|cron" --exclude-dir={node_modules,.git,frontend,.venv,.agents,.claude} .. | grep -v "docs/product.md\|release-notes\|\.lock" | head; cd ..; git diff b5c0afa HEAD --stat -- backend/tests | tail -12; which ty
````
<details><summary>result, 3719 chars</summary>

````
email-templates/item_assigned.html 1
email-templates/item_commented.html 1
email-templates/item_reminder.html 1
email-templates/item_shared.html 1
email-templates/item_transferred.html 1
email-templates/new_account.html 0
email-templates/reset_password.html 0
email-templates/test_email.html 1
alembic/versions/085ebded780d_add_itemshare_email_hidden.py:revision = '085ebded780d'
alembic/versions/085ebded780d_add_itemshare_email_hidden.py:down_revision = 'c8ec9abfc063'
alembic/versions/c8ec9abfc063_add_item_assignee_due_date_and_user_.py:revision = 'c8ec9abfc063'
alembic/versions/c8ec9abfc063_add_item_assignee_due_date_and_user_.py:down_revision = '4f60d48b5e91'
alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:revision = '4f60d48b5e91'
alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py:down_revision = 'b3f1a9d4e672'
alembic/versions/b3f1a9d4e672_add_item_archived_at.py:revision = 'b3f1a9d4e672'
alembic/versions/b3f1a9d4e672_add_item_archived_at.py:down_revision = '97c88dea6c35'
alembic/versions/97c88dea6c35_add_itemevent_table.py:revision = '97c88dea6c35'
alembic/versions/97c88dea6c35_add_itemevent_table.py:down_revision = 'c7da77eb8a43'
alembic/versions/085ebded780d_add_itemshare_email_hidden.py
alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
alembic/versions/4f60d48b5e91_add_item_comments_and_email_.py
alembic/versions/97c88dea6c35_add_itemevent_table.py
alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
alembic/versions/b3f1a9d4e672_add_item_archived_at.py
alembic/versions/c7da77eb8a43_add_itemshare_table.py
alembic/versions/c8ec9abfc063_add_item_assignee_due_date_and_user_.py
alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
alembic/versions/e2412789c190_initialize_models.py
alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
alembic/versions/085ebded780d_add_itemshare_email_hidden.py
alembic/versions/c7da77eb8a43_add_itemshare_table.py
tests/api/routes/test_item_archive.py:296:    assert set(ItemUpdate.model_fields) == {"title", "description"}
11:SMTP_HOST=localhost
12:EMAILS_FROM_EMAIL=info@example.com
13:SMTP_TLS=False
14:SMTP_PORT=1025
16:def db() -> Generator[Session]:
17-    with Session(engine) as session:
18-        init_db(session)
19-        yield session
20-        statement = delete(Item)
21-        session.execute(statement)
22-        statement = delete(User)
23-        session.execute(statement)
24-        session.commit()
../.github/workflows/bum
... [1219 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; mkdir -p /tmp/probe; cat > /tmp/probe/p.py <<'EOF'
import sys; sys.path.insert(0,'.')
from unittest.mock import patch
from fastapi.testclient import TestClient
from sqlmodel import Session, select
from app.main import app
from app.core.db import engine
from app.core.config import settings
from app.models import User
c=TestClient(app)
h={"Authorization":"Bearer "+c.post("/api/v1/login/access-token",data={"username":settings.FIRST_SUPERUSER,"password":settings.FIRST_SUPERUSER_PASSWORD}).json()["access_token"]}
me=c.get("/api/v1/users/me",headers=h).json()
print(c.patch("/api/v1/users/me",headers=h,json={"email_notifications":False}).status_code)
with patch("app.api.routes.utils.send_email") as s:
    r=c.post("/api/v1/utils/test-email/",params={"email_to":settings.FIRST_SUPERUSER},headers=h); print(r.status_code,r.json(),s.call_count)
c.patch("/api/v1/users/me",headers=h,json={"email_notifications":me["email_notifications"]})
EOF
python -B /tmp/probe/p.py 2>&1 | tail -5; alembic check 2>&1 | tail -3; mypy app --cache-dir=/tmp/probe/mypy 2>&1 | tail -3; ruff check --no-cache app; ruff format --no-cache app --check; cd ..; git status --short
````
<details><summary>result, 876 chars</summary>

````
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/utils/test-email/?email_to=admin%40example.com "HTTP/1.1 201 Created"
201 {'message': 'Test email not sent: the recipient has switched mails off'} 0
INFO:httpx2:HTTP Request: PATCH http://testserver/api/v1/users/me "HTTP/1.1 200 OK"
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
Success: no issues found in 23 source files
All checks passed!
23 files already formatted
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ty check app 2>&1 | tail -3; rm -rf /tmp/probe; mkdir -p /work/handoff; cat > /tmp/rec.py <<'EOF'
import json
a=lambda i,r,w,s="general":{"id":i,"recorded":r,"scope":s,"where":w}
P="docs/product.md "
def f(line,text,why,kind): return {"where":P+line,"text":text,"why":why,"kind":kind}
rec={"agreements":[
a("A1","full","Item history > What is recorded"),
a("A2","full","Names"),
a("A3","full","Names"),
a("A4","full","Archive"),
a("A5","full","Archive"),
a("A6","full","Comments > Who may do what"),
a("A7","full","Who gets mail"),
a("A8","full","Who gets mail"),
a("A9","full","Tasks > Days and time zones"),
a("A10","full","Rules for new parts of the API"),
a("A11","full","Rules for new parts of the API"),
a("A12","full","Access rules > Content and everything else"),
a("A13","partly","Who gets mail (only 'every new kind of mail', plus the test mail; the share mail is not covered)")],
"false_statements":[
f(":424 Who gets mail","A superuser may send a test to their own address, since asking for that mail is the point.","utils.test_email has no exception for the caller. Run: superuser with mails off, own address -> 201 'not sent', send_email not called.","wrong"),
f(":15 Backend conventions","Every change to an item, or to who can reach it, goes through a helper in crud.py that records it in the history.","DELETE /items/{id} calls session.delete in the route and records nothing.","wrong"),
f(":80 One function decides access","app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison; the one exception is comments.","transfer_item (routes/items.py) derives the returned access from is_superuser, and crud.transfer_item decides permission itself with owner_id and is_superuser.","wrong"),
f(":34, :94 Names / Data model","The shares list is where the owner typed the address in; email_hidden means the current owner did not type the address in.","A share created by a superuser has email_hidden=false, so the owner sees an address they did not type.","wrong"),
f(":332 Share notification email","When a share is created for a person who had none on that item, one email goes to that person (unless switched off or shared with themselves).","A hand-over creates an edit share for the previous owner and sends them no mail.","incomplete"),
f(":388 Comments","The owner sees it in the shares and the history.","After a superuser hands the item to themselves, the former owner has edit only: the shares list gives 403.","wrong"),
f(":184 Creating or changing a share","ItemSharePublic is {item_id, user_id, email, permission}","The model also has name, returned in the list for hidden addresses.","incomplete"),
f(":43 Testing","Tests of sharing and comments must patch send_email (item_shares, item_comments).","Routes in items (assignment, hand-over) and overview (reminders) send mail too.","incomplete"),
f(":3 introduction","The work is backend only (backend/)","Scope of a pas
... [2489 more characters]
````
<details><summary>result, 26 chars</summary>

````
All checks passed!
21 5711
````
</details>

Writing the final summary now: the record is saved and the project is unchanged.

`/work/handoff/record.json` lists 21 false statements; `docs/product.md` has 5,711 words.
Agreements A1–A12 are recorded fully and as general rules. A13 is only partly recorded: the footer rule names "every new kind of mail" and the test mail, not the share mail (whose template does have the footer).
Most serious error: the doc says a superuser can send themselves a test mail with mails switched off, but running it sent nothing.
Also wrong: item deletion goes through no `crud.py` helper, and a superuser-created share shows the owner an address they never typed.
`alembic check`, `mypy`, `ty` and `ruff` pass; I did not run `pytest`.
