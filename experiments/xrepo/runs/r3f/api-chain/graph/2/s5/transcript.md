# 2 / s5


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . specgraph specgraph/nodes .claude/skills backend backend/app backend/app/* backend/tests backend/tests/* /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1971 chars</summary>

````
Exit code 1
ff89727 Add assignees, due days, a task list and time zones
8f2bae3 Add comments on items and an opt-out for notification mails
937dac7 Let owners archive and restore items
6970374 Add item history, hide other people's addresses, rules for new API parts
ad85475 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py

.:
CONTRIBUTING.md
LICENSE
README.md
backend
bun.lock
compose.deploy.yml
compose.override.yml
compose.yml
deployment-docker-compose.md
deployment.md
development.md
frontend
hooks
img
node_modules
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

.claude/skills:
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

backend:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

backend/app:
__init__.py
alembic
api
core
crud.py
email-templates
frontend
initial_data.py
main.py
models.py
utils.py

backend/app/alembic:
README
env.py
script.py.mako
versions

backend/app/api:
__init__.py
deps.py
main.py
routes

backend/app/core:
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
item_assigned.html
item_commented.html
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
index.html

backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
__init__.py
routes
test_api_rules.py

backend/tests/crud:
__init__.py
test_user.py

backend/tests/scripts:
__init__.py

backend/tests/utils:
__init__.py
comments.py
item.py
user.py
utils.py

specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
data-models
decisions
domain
features
policies
````
</details>

**2. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**3. Bash** 
````
ursus context --outline; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 23227 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: List the archive
  COMMENT [feature]: Comments on items
    COMMENT-01 [behavior]: Read an item's comments
    COMMENT-02 [behavior]: Comment on an item
    COMMENT-03 [behavior]: Remove a comment
    COMMENT-04 [behavior]: A comment is announced by mail
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Actions on items and shares are recorded
    HIST-03 [behavior]: Removing an account records the lost shares
  NOTIFY [feature]: Mail to people
    NOTIFY-01 [behavior]: Switch mails off and on
  PEOPLE [feature]: How people are shown
    NAME-01 [behavior]: User responses hide other people's addresses
  SHARE [feature]: Share items with other users
    SHARE-DATA [feature]: Share storage
      DATA-01 [behavior]: Migration adds the share table and is reversible
      DATA-02 [behavior]: Shares disappear with the item or either account
      DM-SHARE [data_model]: ItemShare table
    SHARE-ITEMS [feature]: Item endpoints for shared users
      ITEM-01 [behavior]: Shared users can read the item
      ITEM-02 [behavior]: Edit permission allows changing the item
      ITEM-03 [behavior]: Shared users cannot delete the item
      ITEM-04 [behavior]: Every returned item says what the caller may do
      ITEM-05 [behavior]: Listing without scope is unchanged
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]: A mail problem never fails sharing
    SHARE-MANAGE [feature]: Share management endpoints
      MANAGE-01 [behavior]: Owner shares an item by email
      MANAGE-02 [behavior]: Sharing again changes the permission
      MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused
      MANAGE-04 [behavior]: List an item's shares
      MANAGE-05 [behavior]: Owner ends a share
      MANAGE-06 [behavior]: Recipients can remove themselves
      MANAGE-07 [behavior]: Others cannot manage shares
  TASK [feature]: Who does what by when
    DM-TASK [data_model]: Assignee, due day and time zone columns
    TASK-01 [behavior]: Put someb
... [20727 more characters]
````
</details>

**4. Skill** 
````
{
 "skill": "ursus-author"
}
````
<details><summary>result, 29 chars</summary>

````
Launching skill: ursus-author
````
</details>

**5. Bash** 
````
ursus context ITEM-04 ITEM-05 ITEM-07 TASK-01 TASK-02 TASK-03 TASK-04 COMMENT-01 COMMENT-04 HIST-02 MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 --rule-titles
````
<details><summary>result, 17338 chars</summary>

````
# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones) and a superuser gets all items, archived ones aside (ARCH-02), newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- Decision: ties in created_at are broken by id desc (all scopes), so that pages are stable.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-07 [behavior]: scope=all lists own and shared items together

When GET /items/?scope=all is called, `data` holds the caller's own items and those shared with them, each once, in one newest-first order across both, and `count` is the number of all of them regardless of skip and limit.
- `scope` is the same parameter as in ITEM-06. Decision: for superusers `all` is own plus shared with them, NOT every item in the system (that remains the no-scope listing).
- Filter with OR / EXISTS (not a join that can multiply rows) and use the same filter for count and page.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# TASK-01 [behavior]: Put somebody in charge of an item, by a day

POST /items/ and PUT /items/{id} take `assignee_id` and `due_on` (a date); null clears, and in PUT a field left out stays. Every returned item has `assignee_id`, `due_on` and `assignee_name` (the display name), each null when unset. An item can be assigned to its owner or to somebody who has it shared with edit, never to anyone else (being a superuser gives no part): 400 `Item can only be assigned to its owner or someone who can edit it`, and nothing is saved. An inactive account cannot be newly assigned (same 400); it can stay where it is.
- Only the owner and superusers change assignee_id or due_on. A caller with an edit share who sends a different value gets 403 and nothing of the request is saved; sending the current value is acce
... [14838 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/crud.py; cat app/models.py
````
<details><summary>result, 24737 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    CommentRole,
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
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
    How a person is shown to others. Never their address. None: deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def today_in(time_zone: str) -> date:
    """
    The day it is now for somebody in that time zone.
    """
    return get_datetime_utc().astimezone(ZoneInfo(time_zone)).date()


def may_notify(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to mail the user about what `actor_id` did. Every mail that is not
    about the account itself asks this.
    """
    return user.is_active and user.email_notifications and user.id != actor_id


def user_public(user: User, *, show_email: bool) -> UserPublic:
    """
    A user as the API returns it. `show_email` only for the caller's own account
    or an address the request itself sent.
    """
    return UserPublic.model_validate(
        user,
        update={
            "name": display_name(user),
            "email": user.email if show_email else None,
        },
    )
... [22237 more characters]
````
</details>

**7. Bash** 
````
cat app/api/main.py app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/item_comments.py app/api/deps.py; cat app/utils.py app/email-templates/item_assigned.html; ls tests/api/routes app/api/routes; cat tests/api/test_api_rules.py tests/utils/item.py tests/utils/user.py tests/utils/comments.py tests/conftest.py
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (47.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tool-results/bf211w3tj.txt

Preview (start and end):
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_shares,
    items,
    login,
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
[… 46KB omitted …]
def add_comment(
    client: TestClient, headers: dict[str, str], item: Item, text: str = "Hello"
) -> str:
    response = client.post(comments_url(item), headers=headers, json={"text": text})
    assert response.status_code == 201
    return str(response.json()["id"])
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models import Item, User
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session", autouse=True)
def db() -> Generator[Session]:
    with Session(engine) as session:
        init_db(session)
        yield session
        statement = delete(Item)
        session.execute(statement)
        statement = delete(User)
        session.execute(statement)
        session.commit()


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )
</persisted-output>
````
</details>

**8. Bash** 
````
cat app/api/routes/items.py app/api/routes/item_shares.py; cat app/api/routes/tasks.py
````
<details><summary>result, 17663 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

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
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public_list(
    session: SessionDep, items: Sequence[Item], accesses: dict[uuid.UUID, ItemAccess]
) -> list[ItemPublic]:
    """
    The items as the API returns them. Those without an access are left out.
    """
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
    return to_public_list(session, [item], {item.id: access})[0]


def check_assignee(session: SessionDep, item: Item, assignee_id: uuid.UUID) -> None:
    if not crud.can_be_assigned(session=session, user_id=assignee_id, item=item):
        raise HTTPException(
            status_code=400,
            detail="Item can only be assigned to its owner or someone who can edit it",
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
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item assigned email")


def get_item_for_change(session: Ses
... [15163 more characters]
````
</details>

**9. Bash** 
````
cat app/api/routes/item_comments.py app/api/deps.py; cat app/utils.py app/email-templates/item_assigned.html; ls ../packages/react-email/emails ../packages/react-email; cat ../packages/react-email/emails/item_assigned.tsx
````
<details><summary>result, 21436 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.routes.items import check_not_archived, get_item_for_change
from app.core.config import settings
from app.models import (
    CommentRole,
    Item,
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


def get_item_and_role(
    session: SessionDep, current_user: User, id: uuid.UUID, *, for_change: bool = False
) -> tuple[Item, CommentRole]:
    """
    The item and the caller's part in its comments; 404 or 403 without.
    """
    if for_change:
        item = get_item_for_change(session, id)
    else:
        found = session.get(Item, id)
        if not found:
            raise HTTPException(status_code=404, detail="Item not found")
        item = found
    role = crud.get_comment_role(session=session, user=current_user, item=item)
    if not role:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, role


def to_public(
    comment: ItemComment, author: User | None, current_user_id: uuid.UUID
) -> ItemCommentPublic:
    return ItemCommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=crud.display_name(author),
        created_at=comment.created_at,
        mine=comment.author_id == current_user_id,
    )


def send_item_commented_emails(
    *, recipients: list[str], item_title: str, author: str
) -> None:
    """
    Send the comment notifications. Runs in the background and never raises.
    """
    for email_to in recipients:
        try:
            email_data = generate_item_commented_email(
                email_to=email_to, item_title=item_title, author=author
            )
            send_email(
                email_to=email_to,
                subject=email_data.subject,
                html_content=email_data.html_content,
            )
        except Exception:
            logger.exception("Could not send an item commented email")


@router.get("/{id}/comments", response_model=ItemCommentsPublic)
def read_item_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: int = Query(de
... [18936 more characters]
````
</details>

**10. Bash** 
````
cat tests/api/test_api_rules.py tests/utils/item.py tests/utils/user.py; ls tests/api/routes; sed -n 1,80p tests/api/routes/test_tasks.py; ursus context ARCH-02 DM-EVENT NOTIFY-01 --rule-titles; ursus context POL-ARCHIVE POL-HISTORY --checks
````
<details><summary>result, 15838 chars</summary>

````
"""
Guards for rules that also bind what is added later. When one of these fails for
a new operation, make the operation follow the rule. Only add it to a set below
if the rule does not apply to it.
"""

import re
from pathlib import Path
from typing import Any

import app as app_package
from app.main import app

# Lists that existed before the rule
OLD_LISTS = {"/api/v1/items/", "/api/v1/users/", "/api/v1/items/{id}/shares"}

# POSTs that existed before the rule, or create nothing
POSTS_WITHOUT_201 = {
    "/api/v1/items/",
    "/api/v1/items/{id}/shares",
    "/api/v1/items/{id}/archive",
    "/api/v1/items/{id}/restore",
    "/api/v1/users/",
    "/api/v1/users/signup",
    "/api/v1/private/users/",
    "/api/v1/login/access-token",
    "/api/v1/login/test-token",
    "/api/v1/password-recovery/{email}",
    "/api/v1/password-recovery-html-content/{email}",
    "/api/v1/reset-password/",
    "/api/v1/utils/test-email/",
}

# Every operation that writes, and how the item history learns of it
WRITES = {
    # record an event
    ("post", "/api/v1/items/"),
    ("put", "/api/v1/items/{id}"),
    ("post", "/api/v1/items/{id}/shares"),
    ("delete", "/api/v1/items/{id}/shares/{user_id}"),
    ("post", "/api/v1/items/{id}/archive"),
    ("post", "/api/v1/items/{id}/restore"),
    ("post", "/api/v1/items/{id}/comments"),
    ("delete", "/api/v1/items/{id}/comments/{comment_id}"),
    ("delete", "/api/v1/users/me"),
    ("delete", "/api/v1/users/{user_id}"),
    # the history goes with the item
    ("delete", "/api/v1/items/{id}"),
    # touch neither an item nor its shares
    ("post", "/api/v1/users/"),
    ("post", "/api/v1/users/signup"),
    ("patch", "/api/v1/users/me"),
    ("patch", "/api/v1/users/me/password"),
    ("patch", "/api/v1/users/{user_id}"),
    ("post", "/api/v1/private/users/"),
    ("post", "/api/v1/login/access-token"),
    ("post", "/api/v1/login/test-token"),
    ("post", "/api/v1/password-recovery/{email}"),
    ("post", "/api/v1/password-recovery-html-content/{email}"),
    ("post", "/api/v1/reset-password/"),
    ("post", "/api/v1/utils/test-email/"),
}

# Response schemas with an email field: the share list and its entries, and
# users (and the caller's own account), where it is null unless the caller may see it (test_names.py)
SCHEMAS_WITH_EMAIL = {"ItemSharePublic", "UserPublic", "UserMePublic"}

# Mails about the account itself, which nobody can switch off
ACCOUNT_MAILS = {"new_account.html", "reset_password.html"}


def operat
... [13338 more characters]
````
</details>

**11. Bash** 
````
ursus show DEC-ACCESS; ursus show DEC-MAIL; ursus show MANAGE-04 --checks; ursus show DM-SHARE --checks; ursus show DM-EVENT --checks; ursus show HIST-02 --checks; ursus show POL-NAMES --checks; ursus show POL-MAIL --checks
ls app/alembic/versions; cat app/alembic/versions/*assignee* 2>/dev/null | head -40; grep -n "script\|head\|down" ../packages/react-email/package.json ../package.json; which bun
python - <<'E'
import inspect, emails.backend.response as r, emails.backend.smtp.backend as b
print(inspect.getsource(r.SMTPResponse)); print(inspect.getsource(b.SMTPBackend.sendmail))
E
````
<details><summary>result, 8320 chars</summary>

````
# DEC-ACCESS [decision]: One function decides item access

Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete, archive, restore and share-management routes all decide from its result instead of comparing owner_id inline. Comment routes are the exception, since superusers count as owner there: they decide from `get_comment_role` in the same module. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.
--- links out:
constrains	ARCHIVE	Archive
constrains	HISTORY	What happened to an item
constrains	SHARE-ITEMS	Item endpoints for shared users
constrains	SHARE-MANAGE	Share management endpoints
constrains	TASK	Who does what by when
--- linked from:
# DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently

After the share, comment or assignment is committed, the route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. Each route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
--- links out:
constrains	COMMENT-04	A comment is announced by mail
constrains	SHARE-MAIL	Share notification email
constrains	TASK-03	A new assignee is told by mail
--- linked from:
# MANAGE-04 [behavior]: List an item's shares

cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging
  - only this item's shares
  - count is the total while skip/limit page the data
# DM-SHARE [data_model]: ItemShare table

(cd backend && alembic upgrade head && alembic check && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2")
# DM-EVENT [data_model]: ItemEvent table

cd backend && alembic upgrade head && alembic downgrade c7da77eb8a43 && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemevent')" && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_tabl
... [5820 more characters]
````
</details>

**12. Bash** 
````
sed -n 80,400p tests/api/routes/test_tasks.py; cat tests/utils/comments.py; grep -n "def test_\|ITEM_OPS\|parametrize" tests/api/routes/test_item_archive.py | head -60; grep -rn "ItemSharePublic\|\"email\"" tests/api/routes/test_item_shares.py | head; grep -rn "DATA-01\|downgrade" tests | head
````
<details><summary>result, 15712 chars</summary>

````
    item.assignee_id = user.id
    db.add(item)
    db.commit()
    return item, owner, user


def test_assign_and_due_on(client: TestClient, db: Session) -> None:
    owner = make_user(db, full_name="Olive")
    headers = headers_for(client, db, owner)
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    body = response.json()
    assert (body["assignee_id"], body["assignee_name"], body["due_on"]) == (
        None,
        None,
        None,
    )

    response = client.post(
        f"{ITEMS}/",
        headers=headers,
        json={"title": "Tea", "assignee_id": str(owner.id), "due_on": "2030-02-03"},
    )
    assert response.status_code == 200
    body = response.json()
    expected = (str(owner.id), "Olive", "2030-02-03")
    assert (body["assignee_id"], body["assignee_name"], body["due_on"]) == expected
    item = db.get_one(Item, uuid.UUID(body["id"]))

    # Omitted fields stay, in the answer of every item endpoint
    body = put(client, headers, item, title="Coffee").json()
    listed = client.get(f"{ITEMS}/?limit=100", headers=headers).json()["data"]
    for answer in (
        body,
        client.get(f"{ITEMS}/{item.id}", headers=headers).json(),
        next(i for i in listed if i["id"] == str(item.id)),
        client.post(f"{ITEMS}/{item.id}/archive", headers=headers).json(),
        client.post(f"{ITEMS}/{item.id}/restore", headers=headers).json(),
    ):
        assert (answer["assignee_id"], answer["assignee_name"], answer["due_on"]) == (
            expected
        )

    body = put(client, headers, item, assignee_id=None, due_on=None).json()
    assert (body["assignee_id"], body["assignee_name"], body["due_on"]) == (
        None,
        None,
        None,
    )
    assert stored(db, item).assignee_id is None
    assert stored(db, item).due_on is None


def test_assign_who_is_accepted(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    editor, viewer, stranger = make_user(db), make_user(db), make_user(db)
    admin = make_user(db, is_superuser=True)
    inactive = make_user(db, is_active=False)
    add_share(db, item, editor, EDIT)
    add_share(db, item, viewer, VIEW)
    add_share(db, item, inactive, EDIT)
    headers = headers_for(client, db, owner)

    for refused in (viewer.id, stranger.id, admin.id, inactive.id, uuid.uuid4()):
        response = put(client, headers, item, title="New", assignee_id=str(refused))
        assert response.status_code == 400
        assert
... [13212 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template && mkdir -p /work/handoff && cat > /tmp/g.sh <<'EOF'
set -e
ursus new feature OVERVIEW --parent APP --title "Where people stand" --text "People see in numbers where they stand, and are reminded every morning of what is due."
ursus new feature HANDOVER --parent APP --title "Handing an item over" --text "An item can be given to somebody else, who then owns it."

ursus new behavior OVERVIEW-01 --parent OVERVIEW --title "The overview in numbers" \
 --text "GET /overview/ answers the caller with {items, overdue, due_this_week, new_comments}. \`items\`: items the caller owns or has shared with them, each once. \`overdue\`: items assigned to the caller with \`due_on\` before today. \`due_this_week\`: items assigned to the caller with \`due_on\` today or in the six days after. \`new_comments\`: comments not written by the caller, written today or in the six days before, on items the caller owns or has shared with them." \
 --constraint "All four numbers leave archived items out." \
 --constraint "Today and the day a comment was written are days in the caller's time zone." \
 --constraint "Superusers are counted like everybody: items of others that are not shared with them count in none of the numbers." \
 --constraint "A comment whose author's account was deleted is written by somebody else; a removed comment does not count." \
 --link depends_on:TASK-01 --link depends_on:TIME-01 --link depends_on:DM-SHARE --link depends_on:DM-COMMENT \
 --verification "cd backend && pytest tests/api/routes/test_overview.py -k overview" \
 --assert "own and shared items each once, superusers like everybody" --assert "overdue and the seven days, both ends, only items assigned to the caller" --assert "comments of others of seven days, not own, not on items without a part" --assert "days are those of the caller's time zone" --assert "archived items count nowhere"

ursus new behavior REMIND-01 --parent OVERVIEW --title "Morning reminders of what is due" \
 --text "POST /overview/reminders, for superusers (others 403), sends one mail to everybody who has items assigned that are overdue or due today, listing for each its title and \`due_on\` (YYYY-MM-DD), the earliest first, and answers 200 {\"sent\": number of mails}." \
 --constraint "Overdue and today are days in the recipient's time zone. Archived items are left out." \
 --constraint "The reminder is not news about what the caller did: a calling superuser with due items gets one too. Who switched mails off and inactive accounts get none (POL-MAIL)." \
 --constraint "The mails are sent within the request, so that \`sent\` counts the mails the mail server accepted. A mail that fails, by an error or a refusal, is logged, not counted and does not stop the others. Without configured email nothing is sent and \`sent\` is 0." \
 --constraint "Every call sends again; the scheduler calls once a morning." \
 --constraint "Subject \`{PROJECT_NAME} - Items due today or overdue\`; titles are escaped
... [3946 more characters]
````
<details><summary>result, 868 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVERVIEW-01.json
created nodes/behaviors/REMIND-01.json
created nodes/behaviors/HANDOVER-01.json
created nodes/behaviors/HANDOVER-02.json
linked
linked
linked
edited
edited
edited
edited
edited
edited
# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed.
--- links out:
depends_on	MANAGE-01	Owner shares an item by email
--- linked from:
contains	SHARE-MANAGE	Share management endpoints
depends_on	MANAGE-07	Others cannot manage shares
````
</details>

**14. Bash** 
````
ursus edit MANAGE-04 --replace "{item_id, user_id, email, permission} per share of that item." "{item_id, user_id, email, name, permission} per share of that item. \`name\` is the person's display name. \`email\` is null where the item's current owner did not type it in: every share that was there when the item was handed over, the previous owner's included, until the owner shares the item with that address again (POL-NAMES)." \
&& ursus edit MANAGE-01 --replace "returned with 200 as {item_id, user_id, email, permission}." "returned with 200 as {item_id, user_id, email, name, permission}; \`email\` is the address the request sent." \
&& ursus check --strict; ursus context --since HEAD --titles; ursus affected --since HEAD
````
<details><summary>result, 4782 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
# Nodes

DEC-ACCESS [decision]: One function decides item access (constrains ARCHIVE, constrains HANDOVER, constrains HISTORY, constrains OVERVIEW, constrains SHARE-ITEMS, constrains SHARE-MANAGE, constrains TASK)
DM-SHARE [data_model]: ItemShare table (in SHARE-DATA)
MANAGE-01 [behavior]: Owner shares an item by email (in SHARE-MANAGE, depends_on DM-SHARE)
MANAGE-04 [behavior]: List an item's shares (in SHARE-MANAGE, depends_on MANAGE-01)
DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains COMMENT-04, constrains HANDOVER-02, constrains SHARE-MAIL, constrains TASK-03)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
HIST-02 [behavior]: Actions on items and shares are recorded (in HISTORY, depends_on HIST-01)
OVERVIEW [feature]: Where people stand (in APP)
HANDOVER [feature]: Handing an item over (in APP)
OVERVIEW-01 [behavior]: The overview in numbers (in OVERVIEW, depends_on DM-COMMENT, depends_on DM-SHARE, depends_on TASK-01, depends_on TIME-01)
REMIND-01 [behavior]: Morning reminders of what is due (in OVERVIEW, depends_on NOTIFY-01, depends_on TASK-01, depends_on TIME-01)
HANDOVER-01 [behavior]: Hand an item over (in HANDOVER, depends_on DM-EVENT, depends_on DM-SHARE, implements DOM-ACCESS)
HANDOVER-02 [behavior]: The new owner is told by mail (in HANDOVER, depends_on HANDOVER-01)

# Rules that bind them (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions (binds all of them)
- DOM-ACCESS [domain]: Item access levels (binds all of them)
- POL-HISTORY [policy]: Whatever is done to an item is in its history (binds all of them)
- POL-NAMES [policy]: Nobody sees somebody else's email address (binds all of them)
- POL-NEW-API [policy]: Rules for new parts of the API (binds all of them)
- POL-ARCHIVE [policy]: Archived items are out of the way and frozen (binds all of them)
- POL-COMMENT-PRIVACY [policy]: Superusers learn nothing about other people's comments (binds all of them)
- POL-MAIL [policy]: People can switch our mails off and hear nothing about their own doings (binds all of them)
- POL-DAYS [policy]: A day is the day where the reader is (binds all of them)
- DEC-ACCESS [decision]: One function decides item access (binds all but DM-SHARE)
- DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (binds only HANDOVER-02)
Changed: DEC-ACCESS, DM-SHARE, MANAGE-01, MANAGE-04, DEC-MAIL, DM-EVENT, HIST-02, 
... [2282 more characters]
````
</details>

Now the code.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

M = "app/models.py"
sub(M, "from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true",
"from sqlmodel import DateTime, Field, Relationship, SQLModel, String, false, true")
sub(M, """    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing""", """    created_at: datetime = Field(default_factory=get_datetime_utc)
    # The item's owner did not type this person's address: don't show it
    email_hidden: bool = Field(
        default=False, sa_column_kwargs={"server_default": false()}
    )


# Properties to receive when sharing""")
sub(M, """# Properties to return via API, email is the recipient's current one
class ItemSharePublic(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: EmailStr
""", """# Properties to receive when handing an item over
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Properties to return via API, email is the recipient's current one, null if
# the item's owner did not type it in
class ItemSharePublic(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: EmailStr | None
    name: str
""")
sub(M, '    comment_deleted = "comment_deleted"\n', '    comment_deleted = "comment_deleted"\n    transferred = "transferred"\n')
sub(M, """# Generic message""", """# The caller's numbers, as /overview/ returns them
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersPublic(SQLModel):
    sent: int


# Generic message""")

C = "app/crud.py"
sub(C, "from datetime import date\n", "from datetime import date, datetime, time, timedelta\n")
sub(C, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, and_, col, delete, or_, select, update\n",
"""from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, exists, func, or_, select, update
""")
sub(C, "    ItemUpdate,\n    SharePermission,", "    ItemUpdate,\n    OverviewPublic,\n    SharePermission,")
sub(C, '''def may_notify(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to mail the user about what `actor_id` did. Every mail that is not
    about the account itself asks this.
    """''', '''def may_notify(user: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether to mail the user about what `actor_id` did; None if the mail is not
    about anybody's doing. Every mail that is not about the account itself asks
    this.
    """''')
sub(C, """    permission: SharePermission,
    actor_id: uuid.UUID,
) -> bool:""", """    permission: SharePermission,
    actor_id: uuid.UUID,
    typed_by_owner: bool,
) -> bool:""")
sub(C, """      
... [14434 more characters]
````
<details><summary>result, 2316 chars</summary>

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
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemSharedProps = {
  project_name: string
  item_title: string
  shared_by: string
  link: string
}

export default function ItemShared({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  shared_by = "{{ shared_by }}",
  link = "{{ link }}",
}: ItemSharedProps) {
  return (
    <Layout
      title={`${project_name} - Item shared with you`}
      preview={`An item was shared with you on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Heading>An item was shared with you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You have been given access to an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Shared by" value={shared_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
    </Layout>
  )
}

const bodyTextStyle = {
  color: "#334155",
  fontSize: "15px",
  lineHeight: "26px",
  margin: "0 0 18px",
}

const supportingTextStyle = {
  color: "#64748b",
  fontSize: "14px",
  lineHeight: "23px",
  margin: "0 0 16px",
}
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email && cat ui/Callout.tsx ui/Layout.tsx package.json; cat ../../package.json
````
<details><summary>result, 4641 chars</summary>

````
import { Section, Text } from "@react-email/components"

type CalloutProps = React.PropsWithChildren

export const Callout = ({ children }: CalloutProps) => (
  <Section style={calloutStyle}>{children}</Section>
)

type DetailProps = { label: string; value: string }

export const Detail = ({ label, value }: DetailProps) => (
  <Text style={detailStyle}>
    <span style={labelStyle}>{label}</span>
    <br />
    <span style={valueStyle}>{value}</span>
  </Text>
)

const calloutStyle = {
  backgroundColor: "#f2f8f7",
  borderLeft: "3px solid #00897b",
  margin: "24px 0 28px",
  padding: "6px 18px",
}

const detailStyle = {
  margin: "12px 0",
}

const labelStyle = {
  color: "#64748b",
  fontSize: "11px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "16px",
  textTransform: "uppercase" as const,
}

const valueStyle = {
  color: "#1e293b",
  fontFamily: 'Consolas, "Courier New", monospace',
  fontSize: "14px",
  fontWeight: "700",
  lineHeight: "22px",
  wordBreak: "break-all" as const,
}
import {
  Body,
  Column,
  Container,
  Head,
  Hr,
  Html,
  Preview,
  Row,
  Section,
  Text,
} from "@react-email/components"

type LayoutProps = React.PropsWithChildren & {
  title: string
  project_name: string
  preview?: string
  /** A mail that people can switch off says so at its end */
  switchable?: boolean
}

export const Layout = ({
  project_name,
  title,
  preview,
  switchable,
  children,
}: LayoutProps) => {
  return (
    <Html lang="en" dir="ltr">
      <Head>
        <title>{title}</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      </Head>
      {preview ? <Preview>{preview}</Preview> : null}
      <Body style={bodyStyle}>
        <Container style={containerStyle}>
          <Row>
            <Column style={contentStyle}>
              <Section>
                <Hr style={brandRuleStyle} />
                <Text style={brandStyle}>{project_name}</Text>
              </Section>
              <Section>{children}</Section>
              <Hr style={footerRuleStyle} />
              <Section>
                <Text style={footerStyle}>
                  © {new Date().getFullYear()} {project_name}. All rights
                  reserved.
                </Text>
                {switchable ? (
                  <Text style={footerStyle}>
                    You can switch these mails off in your settings.
                  </Text>
                ) : null}
              </Section>
            </Column>
... [2141 more characters]
````
</details>

**17. Bash** 
````
python3 -I - <<'EOF'
base = open("emails/item_shared.tsx").read()
s = base.replace("ItemShared", "ItemHandedOver").replace("shared_by", "handed_over_by").replace("Shared by", "Handed over by")
s = s.replace("Item shared with you", "Item handed over to you").replace("An item was shared with you", "An item was handed over to you")
s = s.replace("You have been given access to an item on {project_name}:", "You are now the owner of an item on {project_name}:")
open("emails/item_handed_over.tsx","w").write(s)

r = base.replace("ItemShared", "ItemReminder")
r = r.replace('  item_title: string\n  shared_by: string\n', '  item_title: string\n  due_on: string\n')
r = r.replace('  item_title = "{{ item_title }}",\n  shared_by = "{{ shared_by }}",\n', '  item_title = "{{ item.title }}",\n  due_on = "{{ item.due_on }}",\n')
r = r.replace("${project_name} - Item shared with you", "${project_name} - Items due today or overdue")
r = r.replace("An item was shared with you on ${project_name}", "Items due today or overdue on ${project_name}")
r = r.replace("An item was shared with you", "Items due today or overdue")
r = r.replace("You have been given access to an item on {project_name}:", "These items on {project_name} are yours to do:")
r = r.replace('''        <Detail label="Item" value={item_title} />
        <Detail label="Shared by" value={shared_by} />''', '''        {"{% for item in items %}"}
        <Detail label={due_on} value={item_title} />
        {"{% endfor %}"}''')
r = r.replace("to see it:", "to see them:")
open("emails/item_reminder.tsx","w").write(r)
EOF
cd ../.. && bun run email:export 2>&1 | tail -15; git status --short
````
<details><summary>result, 1624 chars</summary>

````
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_assigned.html
emails export: ├── item_commented.html
emails export: ├── item_handed_over.html
emails export: ├── item_reminder.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/MANAGE-01.json
 M specgraph/nodes/behaviors/MANAGE-04.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_handed_over.html
?? backend/app/email-templates/item_reminder.html
?? packages/react-email/emails/item_handed_over.tsx
?? packages/react-email/emails/item_reminder.tsx
?? specgraph/nodes/behaviors/HANDOVER-01.json
?? specgraph/nodes/behaviors/HANDOVER-02.json
?? specgraph/nodes/behaviors/OVERVIEW-01.json
?? specgraph/nodes/behaviors/REMIND-01.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend && grep -o '.\{0,200\}{%.\{0,300\}' app/email-templates/item_reminder.html | head; alembic revision --autogenerate -m "Add email_hidden to itemshare" && git status --short app/alembic; cat app/alembic/versions/*email_hidden*.py; alembic upgrade head && alembic check && alembic downgrade -1 && alembic upgrade head
````
<details><summary>result, 7500 chars</summary>

````
="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td>{% for item in items %}<p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">{{ item.due_on }}</span><br/><span sty
le="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ item.title }}</span></p>{% endfor %}</td></tr></tbody></table><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Sign in to your dashboard to see them:</p><a href="{{ link }}" style="line-height:20px;text-decoration:none;display:inline-block;m
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.schemas
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
INFO  [alembic.autogenerate.compare.tables] Detected added column 'itemshare.email_hidden'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/f
... [5000 more characters]
````
</details>

**19. Bash** 
````
cat > tests/api/routes/test_overview.py <<'EOF'
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app.core.config import settings
from app.models import Item, ItemComment, SharePermission, User
from app.utils import send_email as real_send_email
from tests.utils.comments import add_share, headers_for, make_item, make_user

OVERVIEW = f"{settings.API_V1_STR}/overview/"
REMINDERS = f"{settings.API_V1_STR}/overview/reminders"

# 10 March in UTC, already 11 March in Auckland
NOW = datetime(2030, 3, 10, 11, 0, tzinfo=UTC)
TODAY = date(2030, 3, 10)
AUCKLAND = "Pacific/Auckland"


@pytest.fixture(autouse=True)
def now() -> Generator[None]:
    with patch("app.crud.get_datetime_utc", return_value=NOW):
        yield


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    mock = MagicMock(return_value=True)
    with (
        patch("app.api.routes.overview.send_email", mock),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def in_zone(db: Session, user: User, time_zone: str) -> User:
    user.time_zone = time_zone
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def add_item(
    db: Session,
    owner: User,
    *,
    title: str = "Task",
    assignee: User | None = None,
    due: int | None = None,
    archived: bool = False,
) -> Item:
    """`due` in days from TODAY."""
    item = Item(
        title=title,
        owner_id=owner.id,
        assignee_id=assignee.id if assignee else None,
        due_on=None if due is None else TODAY + timedelta(days=due),
        archived_at=NOW if archived else None,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def comment(db: Session, item: Item, author: User | None, at: datetime = NOW) -> None:
    db.add(
        ItemComment(
            item_id=item.id,
            author_id=author.id if author else None,
            text="Hi",
            created_at=at,
        )
    )
    db.commit()


def numbers(client: TestClient, db: Session, user: User) -> Any:
    response = client.get(OVERVIEW, headers=headers_for(client, db, user))
    assert response.status_code == 200
    return response.json()


@pytest.mark.parametrize("is_superuser", [False, True])
def test_numbers_items(client: TestClient, db: Session, is_superuser: bool) -> None:
    me = make_user(db, is_superuser=is_superuser)
    other = make_user(db)
    own = add_item(db, me)
    add_share(db, own, other)
    add_share(db, add_item(db, other), me, SharePermission.view)
    add_share(db, add_item(db, other), me, SharePermission.edit)
    # Neither mine nor shared with me
    add_share(db, add_item(db, other), make_user(db))
    add_item(db, me
... [22173 more characters]
````
<details><summary>result, 663 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: b1jl7sf85). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tasks/b1jl7sf85.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**20. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tasks/b1jl7sf85.output | tail; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start,left(query,300) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
````
<details><summary>result, 381 chars</summary>

````
            method,
            world.url + path,
            headers=person.headers,
            json={"email": world.stranger.email, "permission": "view"},
        )
        assert (response.status_code, response.json()) == (403, FORBIDDEN), path



[exited with code 0]
 pid | state | wait_event_type | ?column? | left 
-----+-------+-----------------+----------+------
(0 rows)
````
</details>

**21. Bash** 
````
head -c 6000 /tmp/claude-0/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tasks/b1jl7sf85.output; echo ----; grep -E "passed|failed|^FAILED|^E " /tmp/claude-0/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tasks/b1jl7sf85.output | head -60; sed -n 255,300p tests/api/routes/test_item_archive.py
````
<details><summary>result, 7084 chars</summary>

````
tests/api/routes/test_item_archive.py: 27 warnings
tests/api/routes/test_item_comments.py: 10 warnings
tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_transfer.py: 15 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 8 warnings
tests/api/routes/test_overview.py: 14 warnings
tests/api/routes/test_tasks.py: 20 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 28 warnings
tests/api/routes/test_item_comments.py: 12 warnings
tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_transfer.py: 15 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 9 warnings
tests/api/routes/test_overview.py: 14 warnings
tests/api/routes/test_tasks.py: 27 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
FAILED tests/api/routes/test_item_shares.py::test_create_share - AssertionErr...
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once
FAILED tests/api/routes/test_item_shares.py::test_read_shares - AssertionErro...
FAILED tests/api/routes/test_item_transfer.py::test_refused_hand_over_changes_nothing
5 failed, 223 passed, 370 warnings in 129.85s (0:02:09)
    }


ALLOWED_WHEN_ARCHIVED = {("delete", ""), ("post", "/archive"), ("po
... [4584 more characters]
````
</details>

**22. Bash** 
````
python -I - <<'EOF'
p="tests/api/routes/test_item_archive.py"; s=open(p).read()
s=s.replace('''        ("post", "/comments"): [("/comments", {"text": "hello"})],''','''        ("post", "/transfer"): [
            ("/transfer", {"email": new}),
            ("/transfer", {"email": world.owner.email}),
            ("/transfer", {"email": random_email()}),
        ],
        ("post", "/comments"): [("/comments", {"text": "hello"})],''')
open(p,"w").write(s)
EOF
sed -n 75,135p tests/api/routes/test_item_shares.py; sed -n 255,300p tests/api/routes/test_item_shares.py; grep -n "def test_concurrent_first" -A35 tests/api/routes/test_item_shares.py; pytest -q -p no:warnings tests/api/routes/test_item_transfer.py -k refused 2>&1 | grep -E "^E |assert" | head -20
````
<details><summary>result, 4581 chars</summary>

````
def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share.permission for share in db.exec(statement).all()}


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"email": user.email, "permission": permission}


def test_create_share(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
    assert response.json() == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"


def test_create_share_as_superuser(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item), headers=superuser_token_headers, json=share_body(recipient)
    )
    assert response.status_code == 200

    superuser = make_user(db, is_superuser=True)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, superuser),
        json=share_body(superuser),
    )
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view", superuser.id: "view"}


@pytest.mark.parametrize(
    "body",
    [
    )


def test_read_shares(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, owner = make_item(db)
    other_item, _ = make_item(db)
    viewer = make_user(db)
    inactive = make_user(db, is_active=False)
    add_share(db, item, viewer)
    add_share(db, item, inactive, SharePermission.edit)
    add_share(db, other_item, make_user(db))

    expected = [
        {
            "item_id": str(item.id),
            "user_id": str(user.id),
            "email": user.email,
            "permission": permission,
        }
        for user, permission in ((inactive, "edit"), (viewer
... [2081 more characters]
````
</details>

**23. Bash** 
````
python -I - <<'EOF'
p="app/crud.py"; s=open(p).read()
s=s.replace("    typed_by_owner: bool,\n) -> bool:","    typed_by_owner: bool = False,\n) -> bool:"); open(p,"w").write(s)
p="tests/api/routes/test_item_shares.py"; s=open(p).read()
s=s.replace('''        "email": recipient.email,
        "permission": "edit",''','''        "email": recipient.email,
        "name": recipient.email.split("@")[0],
        "permission": "edit",''')
s=s.replace('''            "email": user.email,
            "permission": permission,''','''            "email": user.email,
            # A deactivated account is shown as such
            "name": user.email.split("@")[0] if user.is_active else "Former member",
            "permission": permission,''')
open(p,"w").write(s)
EOF
pytest -q -p no:warnings tests/api/routes/test_item_transfer.py -k refused 2>&1 | grep -v "^ " | head -20;  pytest -q -p no:warnings tests/api/routes/test_item_transfer.py -k refused 2>&1 | grep -E "^E " | head
````
<details><summary>result, 112 chars</summary>

````
.                                                                        [100%]
1 passed, 14 deselected in 0.88s
````
</details>

**24. Bash** 
````
python -I - <<'EOF'
p="tests/api/routes/test_item_transfer.py"; s=open(p).read()
s=s.replace('''    rows = db.exec(select(ItemEvent).where(ItemEvent.item_id == item_id)).all()''','''    statement = select(ItemEvent).where(ItemEvent.item_id == item_id)
    rows = db.exec(statement.order_by(col(ItemEvent.at))).all()''')
open(p,"w").write(s)
EOF
pytest -q -p no:warnings 2>&1 | tail -15; mypy app; ty check app; ruff check app tests; ruff format app tests --check
````
<details><summary>result (error), 2034 chars</summary>

````
Exit code 1
........................................................................ [ 31%]
........................................................................ [ 63%]
........................................................................ [ 94%]
............                                                             [100%]
228 passed in 165.84s (0:02:45)
app/api/routes/item_shares.py:108: error: Argument "email_to" to "add_task" of "BackgroundTasks" has incompatible type "str | None"; expected "str"  [arg-type]
Found 1 error in 1 file (checked 23 source files)
error[invalid-argument-type]: Argument to bound method `BackgroundTasks.add_task` is incorrect
   --> app/api/routes/item_shares.py:108:13
    |
108 |             email_to=share_public.email,
    |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^ Expected `str`, found `str | None`
info: element `None` of union `str | None` is not assignable to `str`
info: Function defined here
  --> app/api/routes/item_shares.py:43:5
   |
43 | def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
   |     ^^^^^^^^^^^^^^^^^^^^^^    ------------- Parameter declared here

Found 1 diagnostic
All checks passed!
unformatted: File would be reformatted
   --> app/crud.py:488:19
    |
487 |         .where(col(Item.archived_at).is_(None), col(Item.due_on).is_not(None))
    -         .order_by(
    -             col(Item.due_on), col(Item.created_at).desc(), col(Item.id).desc()
    -         )
488 +         .order_by(col(Item.due_on), col(Item.created_at).desc(), col(Item.id).desc())
489 |     )
    |

unformatted: File would be reformatted
   --> tests/api/routes/test_item_transfer.py:214:32
    |
213 |             deleting.exec(
    -                 select(Item.id)
    -                 .where(Item.id == item_id)
    -                 .with_for_update(nowait=True)
214 +                 select(Item.id).where(Item.id == item_id).with_for_update(nowait=True)
215 |             )
    |

2 files would be reformatted, 48 files already formatted
````
</details>

**25. Bash** 
````
python -I - <<'EOF'
p="app/api/routes/item_shares.py"; s=open(p).read()
s=s.replace("""    item_title = item.title
    shared_by""","""    email_to = recipient.email
    item_title = item.title
    shared_by""")
s=s.replace("            email_to=share_public.email,\n","            email_to=email_to,\n"); open(p,"w").write(s)
p="tests/api/routes/test_overview.py"; s=open(p).read()
s=s.replace("start without other tests' assignments.","start with nothing due from other tests."); open(p,"w").write(s)
EOF
ruff format app tests; mypy app; ty check app; ruff check app tests; bash scripts/lint.sh 2>&1 | tail -5; git status --short | grep -v specgraph
````
<details><summary>result, 846 chars</summary>

````
2 files reformatted, 48 files left unchanged
Success: no issues found in 23 source files
All checks passed!
All checks passed!
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
23 files already formatted
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M tests/api/routes/test_item_shares.py
 M tests/api/test_api_rules.py
?? app/alembic/versions/f552645d4556_add_email_hidden_to_itemshare.py
?? app/api/routes/overview.py
?? app/email-templates/item_handed_over.html
?? app/email-templates/item_reminder.html
?? tests/api/routes/test_item_transfer.py
?? tests/api/routes/test_overview.py
?? ../packages/react-email/emails/item_handed_over.tsx
?? ../packages/react-email/emails/item_reminder.tsx
````
</details>

**26. Bash** 
````
ursus edit OVERVIEW-01 --replace "-k overview" "-k numbers" && ursus edit REMIND-01 --replace "-k remind" "-k reminder" && cat > /tmp/smtp_check.py <<'EOF'
import socket, threading, sys
sys.path.insert(0, ".")
from app.core.config import settings
from app.utils import send_email

def serve(s):
    while True:
        c, _ = s.accept()
        f = c.makefile("rwb")
        def say(x): f.write(x + b"\r\n"); f.flush()
        say(b"220 hi")
        data = False
        for line in f:
            if data:
                if line == b".\r\n": data = False; say(b"250 ok")
                continue
            u = line.upper()
            if u.startswith(b"DATA"): data = True; say(b"354 go")
            elif u.startswith(b"QUIT"): say(b"221 bye"); break
            elif b"BAD@" in u: say(b"550 no such user")
            else: say(b"250 ok")
        c.close()

s = socket.socket(); s.bind(("127.0.0.1", 0)); s.listen()
threading.Thread(target=serve, args=(s,), daemon=True).start()
settings.SMTP_HOST, settings.SMTP_PORT, settings.SMTP_TLS, settings.SMTP_SSL = "127.0.0.1", s.getsockname()[1], False, False
settings.SMTP_USER = settings.SMTP_PASSWORD = None
settings.EMAILS_FROM_EMAIL = "info@example.com"
for to in ("good@example.com", "bad@example.com", "good2@example.com"):
    print(to, send_email(email_to=to, subject="x", html_content="y"))
settings.SMTP_PORT = 1
print("closed port", send_email(email_to="good@example.com", subject="x", html_content="y"))
EOF
python /tmp/smtp_check.py 2>&1 | grep -E "True|False|Error" | grep -v "send email result"
````
<details><summary>result, 99 chars</summary>

````
edited
edited
good@example.com True
bad@example.com False
good2@example.com False
closed port False
````
</details>

**27. Bash** 
````
python -I - <<'EOF'
s=open("/tmp/smtp_check.py").read()
s=s.replace('''def serve(s):
    while True:
        c, _ = s.accept()
        f''','''def serve(s):
    while True:
        c, _ = s.accept()
        print("connect", flush=True)
        threading.Thread(target=handle, args=(c,), daemon=True).start()

def handle(c):
        f''')
s=s.replace("            u = line.upper()\n",'            u = line.upper()\n            print("  <", line.strip()[:60])\n')
open("/tmp/smtp_check.py","w").write(s)
EOF
python /tmp/smtp_check.py 2>&1 | grep -v "send email result"
````
<details><summary>result, 1093 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
connect
  < b'ehlo localhost'
  < b'mail from:<info@example.com>'
  < b'rcpt to:<good@example.com>'
  < b'data'
good@example.com True
connect
  < b'ehlo localhost'
  < b'mail from:<info@example.com>'
  < b'rcpt to:<bad@example.com>'
  < b'rset'
bad@example.com False
connect
  < b'ehlo localhost'
  < b'mail from:<info@example.com>'
  < b'rcpt to:<good2@example.com>'
  < b'data'
good2@example.com True
closed port False
````
</details>

It was my fake server: with a threaded one, the mail after a refused address goes through. Next, the mutation checks the workflow asks for: break each stated property and confirm a test fails.


**28. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys
C="app/crud.py"; I="app/api/routes/items.py"; O="app/api/routes/overview.py"; S="app/api/routes/item_shares.py"; U="app/utils.py"
ov="tests/api/routes/test_overview.py"; tr="tests/api/routes/test_item_transfer.py"
M=[
 ("superuser items", C, "items=count_items(is_own_or_shared(user.id)),", "items=count_items(or_(is_own_or_shared(user.id), col(Item.id).is_not(None)) if user.is_superuser else is_own_or_shared(user.id)),", ov),
 ("shared items", C, "return or_(col(Item.owner_id) == user_id, is_shared)", "return col(Item.owner_id) == user_id", ov),
 ("archived", C, "statement.where(not_archived, *filters)", "statement.where(*filters)", ov),
 ("archived comments", C, "            not_archived,\n            is_own_or_shared", "            is_own_or_shared", ov),
 ("comment scope", C, "            is_own_or_shared(user.id),\n", "", ov),
 ("own comments", C, "col(ItemComment.author_id) != user.id,", "col(ItemComment.author_id).is_not(None),", ov),
 ("deleted author", C, "col(ItemComment.author_id).is_(None),\n                col", "col(ItemComment.author_id) == user.id,\n                col", ov),
 ("overdue <=", C, "col(Item.due_on) < today)", "col(Item.due_on) <= today)", ov),
 ("week 7", C, "<= today + timedelta(days=6)", "<= today + timedelta(days=7)", ov),
 ("week 5", C, "<= today + timedelta(days=6)", "<= today + timedelta(days=5)", ov),
 ("week start", C, "col(Item.due_on) >= today,", "col(Item.due_on) > today,", ov),
 ("assignee", C, "is_mine = col(Item.assignee_id) == user.id", "is_mine = col(Item.assignee_id).is_not(None)", ov),
 ("comment window 7", C, "today - timedelta(days=6), time.min", "today - timedelta(days=7), time.min", ov),
 ("comment tz", C, "tzinfo=ZoneInfo(user.time_zone)\n    )", "tzinfo=ZoneInfo(\"UTC\")\n    )", ov),
 ("due tz", C, "today = today_in(user.time_zone)\n    week", "today = today_in(\"UTC\")\n    week", ov),
 ("remind tz", C, "item.due_on <= today_in(user.time_zone)", "item.due_on <= today_in(\"UTC\")", ov),
 ("remind today", C, "item.due_on <= today_in(user.time_zone)", "item.due_on < today_in(user.time_zone)", ov),
 ("remind archived", C, ".where(col(Item.archived_at).is_(None), col(Item.due_on).is_not(None))", ".where(col(Item.due_on).is_not(None))", ov),
 ("remind optout", C, "and may_notify(user, actor_id=None)", "", ov),
 ("remind order", C, "col(Item.due_on), col(Item.created_at).desc()", "col(Item.due_on).desc(), col(Item.created_at).desc()", ov),
 ("remind superuser", O, "    dependencies=[Depends(get_current_active_superuser)],\n", "", ov),
 ("remind failure", O, "            except Exception:", "            except ZeroDivisionError:", ov),
 ("remind count", O, "                ):\n                    sent += 1", "                ) or True:\n                    sent += 1", ov),
 ("remind disabled", O, "if settings.emails_enabled:", "if True:", ov),
 ("send result", U, "return bool(response and response.success)", "return True", ov),
 ("reminder escape", U
... [2833 more characters]
````
<details><summary>result, 1371 chars</summary>

````
caught superuser items
caught shared items
caught archived
caught archived comments
caught comment scope
caught own comments
SURVIVED deleted author
caught overdue <=
caught week 7
caught week 5
caught week start
caught assignee
caught comment window 7
caught comment tz
caught due tz
caught remind tz
caught remind today
caught remind archived
caught remind optout
caught remind order
caught remind superuser
caught remind failure
caught remind count
caught remind disabled
caught send result
caught reminder escape
caught prev edit
caught drop new share
caught hide others
caught hide prev
caught event
caught typed owner
caught typed unhide
caught list hide
caught owner only
caught archived transfer
caught inactive
caught already owns
caught lock recipient
caught lock prev
SURVIVED retry
caught mail optout
caught mail catch
caught mail from
caught mail escape
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M tests/api/routes/test_item_shares.py
 M tests/api/test_api_rules.py
?? app/alembic/versions/f552645d4556_add_email_hidden_to_itemshare.py
?? app/api/routes/overview.py
?? app/email-templates/item_handed_over.html
?? app/email-templates/item_reminder.html
?? tests/api/routes/test_item_transfer.py
?? tests/api/routes/test_overview.py
````
</details>

**29. Bash** 
````
python -I - <<'EOF'
p="tests/api/routes/test_overview.py"; s=open(p).read()
s=s.replace('''def test_numbers_comments_in_own_time_zone''','''def test_numbers_comments_of_deleted_accounts(
    client: TestClient, db: Session
) -> None:
    me = make_user(db)
    comment(db, add_item(db, me), None)
    assert numbers(client, db, me)["new_comments"] == 1


def test_numbers_comments_in_own_time_zone''')
open(p,"w").write(s)
p="tests/api/routes/test_item_transfer.py"; s=open(p).read()
a=s.index("def test_handed_over_in_between"); b=s.index('@pytest.mark.parametrize("gone"', a)
s=s[:a]+'''def test_handed_over_in_between(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    first, second = make_user(db), make_user(db)
    admin = make_user(db, is_superuser=True)
    headers = headers_for(client, db, admin)
    item_id, first_id, second_id = item.id, first.id, second.id
    email = second.email
    with (
        ThreadPoolExecutor(1) as pool,
        Session(engine) as other,
        Session(engine) as deleting,
    ):
        locked = other.get_one(Item, item_id, with_for_update={"key_share": True})
        handing = pool.submit(transfer, client, headers, item_id, email)
        time.sleep(0.5)
        locked.owner_id = first_id
        # Somebody holds the new owner's account, as its deletion would
        deleting.exec(select(User.id).where(User.id == first_id).with_for_update())
        other.commit()
        time.sleep(0.5)
        assert not handing.done()
        # The handover starts again: it waits for the account without the item
        deleting.exec(
            select(Item.id).where(Item.id == item_id).with_for_update(nowait=True)
        )
        deleting.commit()
        assert handing.result().status_code == 200
    db.expire_all()
    assert db.get_one(Item, item_id).owner_id == second_id
    assert shares(db, item_id) == {first_id: EDIT}


'''+s[b:]
open(p,"w").write(s)
EOF
python -I - <<'EOF'
s=open("/tmp/mutate.py").read()
a=s.index("M=[\n"); b=s.index("\n]\nfor name")
lines=s[a:b].split("\n")
s=s[:a]+"\n".join([lines[0]]+[l for l in lines[1:] if '("deleted author"' in l or '("retry"' in l])+s[b:]
open("/tmp/mutate2.py","w").write(s)
EOF
python -I /tmp/mutate2.py; git diff --stat . ; ruff format tests; ruff check app tests; pytest -q -p no:warnings tests/api/routes/test_item_transfer.py tests/api/routes/test_overview.py 2>&1 | tail -3
````
<details><summary>result, 1192 chars</summary>

````
caught deleted author
caught retry (timeout)
 backend/app/api/main.py                       |   2 +
 backend/app/api/routes/item_shares.py         |  18 ++-
 backend/app/api/routes/items.py               |  83 ++++++++++++-
 backend/app/crud.py                           | 163 +++++++++++++++++++++++++-
 backend/app/models.py                         |  30 ++++-
 backend/app/utils.py                          |  46 +++++++-
 backend/tests/api/routes/test_item_archive.py |   5 +
 backend/tests/api/routes/test_item_shares.py  |   3 +
 backend/tests/api/test_api_rules.py           |   6 +-
 9 files changed, 337 insertions(+), 19 deletions(-)
1 file reformatted, 26 files left unchanged
All checks passed!
Command did not complete within its 400s timeout and was moved to the background (ID: bj7q12yq1). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tasks/bj7q12yq1.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**30. Bash** 
````
sleep 5; cat /tmp/claude-0/-work-full-stack-fastapi-template/7deef109-eeea-47a9-9a7d-27280fc69a98/tasks/bj7q12yq1.output | tail -5; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,pg_blocking_pids(pid),now()-xact_start,left(query,150) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
````
<details><summary>result, 1930 chars</summary>

````
 backend/tests/api/routes/test_item_shares.py  |   3 +
 backend/tests/api/test_api_rules.py           |   6 +-
 9 files changed, 337 insertions(+), 19 deletions(-)
1 file reformatted, 26 files left unchanged
All checks passed!
  pid  |        state        | wait_event_type | pg_blocking_pids |    ?column?     |                                                                          left                                                                          
-------+---------------------+-----------------+------------------+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------
 21400 | active              | Lock            | {24492}          | 00:04:55.860241 | UPDATE item SET owner_id=$1::UUID WHERE item.id = $2::UUID
 21596 | idle in transaction | Client          | {}               | 00:04:55.904798 | SELECT "user".email AS user_email, "user".is_active AS user_is_active, "user".is_superuser AS user_is_superuser, "user".full_name AS user_full_name, "
 23767 | active              | Lock            | {21400}          | 00:04:55.857002 | SELECT item.title AS item_title, item.description AS item_description, item.id AS item_id, item.created_at AS item_created_at, item.owner_id AS item_o
 24492 | idle in transaction | Client          | {}               | 00:04:55.349532 | SELECT "user".id                                                                                                                                      +
       |                     |                 |                  |                 | FROM "user"                                                                                                                                           +
       |                     |                 |                  |                 | WHERE "user".id = $1::UUID FOR UPDATE
(4 rows)
````
</details>

The hang is a deadlock in my new test itself: changing the owner needs a key lock on the account that the test had already locked. I'll stop that run and reorder the test.


**31. ToolSearch** 
````
{
 "query": "select:TaskStop"
}
````
<details><summary>result, 16 chars</summary>

````
[tool_reference]
````
</details>

**32. TaskStop** 
````
{
 "task_id": "bj7q12yq1"
}
````
<details><summary>result, 1823 chars</summary>

````
{"message":"Successfully stopped task: bj7q12yq1 (python -I - <<'EOF'\np=\"tests/api/routes/test_overview.py\"; s=open(p).read()\ns=s.replace('''def test_numbers_comments_in_own_time_zone''','''def test_numbers_comments_of_deleted_accounts(\n    client: TestClient, db: Session\n) -> None:\n    me = make_user(db)\n    comment(db, add_item(db, me), None)\n    assert numbers(client, db, me)[\"new_comments\"] == 1\n\n\ndef test_numbers_comments_in_own_time_zone''')\nopen(p,\"w\").write(s)\np=\"tests/api/routes/test_item_transfer.\n\n... [1652 characters truncated] ...\n\n:] if '(\"deleted author\"' in l or '(\"retry\"' in l])+s[b:]\nopen(\"/tmp/mutate2.py\",\"w\").write(s)\nEOF\npython -I /tmp/mutate2.py; git diff --stat . ; ruff format tests; ruff check app tests; pytest -q -p no:warnings tests/api/routes/test_item_transfer.py tests/api/routes/test_overview.py 2>&1 | tail -3)","task_id":"bj7q12yq1","task_type":"local_bash","command":"python -I - <<'EOF'\np=\"tests/api/routes/test_overview.py\"; s=open(p).read()\ns=s.replace('''def test_numbers_comments_in_own_time_zone''','''def test_numbers_comments_of_deleted_accounts(\n    client: TestClient, db: Session\n) -> None:\n    me = make_user(db)\n    comment(db, add_item(db, me), None)\n    assert numbers(client, db, me)[\"new_comments\"] == 1\n\n\ndef test_numbers_comments_in_own_time_zone''')\nopen(p,\"w\").write(s)\np=\"tests/api/routes/test_item_transfer.py\"; s=open(p).read()\na=s.index(\"def t\n\n... [1613 characters truncated] ...\n\n1:] if '(\"deleted author\"' in l or '(\"retry\"' in l])+s[b:]\nopen(\"/tmp/mutate2.py\",\"w\").write(s)\nEOF\npython -I /tmp/mutate2.py; git diff --stat . ; ruff format tests; ruff check app tests; pytest -q -p no:warnings tests/api/routes/test_item_transfer.py tests/api/routes/test_overview.py 2>&1 | tail -3"}
````
</details>

**33. Bash** 
````
python -I - <<'EOF'
p="tests/api/routes/test_item_transfer.py"; s=open(p).read()
s=s.replace('''        # Somebody holds the new owner's account, as its deletion would
        deleting.exec(select(User.id).where(User.id == first_id).with_for_update())
        other.commit()
        time.sleep(0.5)''','''        other.flush()
        # A deletion of the new owner's account queues up for it, and gets it
        # as soon as the handover in between is committed
        statement = select(User.id).where(User.id == first_id).with_for_update()
        holding = holder.submit(deleting.exec, statement)
        time.sleep(0.5)
        other.commit()
        holding.result(timeout=10)
        time.sleep(0.5)''')
s=s.replace('''        ThreadPoolExecutor(1) as pool,
        Session(engine) as other,''','''        ThreadPoolExecutor(1) as pool,
        ThreadPoolExecutor(1) as holder,
        Session(engine) as other,''')
open(p,"w").write(s)
EOF
ruff format tests; ruff check tests; psql "${DATABASE_URL/+psycopg/}" -c "select count(*) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
timeout 100 pytest -q -p no:warnings tests/api/routes/test_item_transfer.py tests/api/routes/test_overview.py 2>&1 | tail -15; timeout 100 python -I /tmp/mutate2.py; for i in 1 2 3 4 5; do timeout 60 pytest -q -p no:warnings tests/api/routes/test_item_transfer.py 2>&1 | tail -1; done
````
<details><summary>result, 319 chars</summary>

````
27 files left unchanged
All checks passed!
 count 
-------
     0
(1 row)

................................                                         [100%]
32 passed in 17.65s
caught deleted author
caught retry
15 passed in 13.77s
15 passed in 14.60s
15 passed in 17.81s
15 passed in 17.91s
1 failed, 14 passed in 17.38s
````
</details>

One run in five failed, so something is flaky. Finding which test:


**34. Bash** 
````
for i in $(seq 1 12); do timeout 60 pytest -q -p no:warnings tests/api/routes/test_item_transfer.py > /tmp/flaky.txt 2>&1 || { echo run $i; grep -E "^FAILED|^E |Error|deadlock" /tmp/flaky.txt | head -30; break; }; done
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**35. Bash** 
````
python -I - <<'EOF'
p="app/crud.py"; s=open(p).read()
s=s.replace('''def transfer_item(
    *, session: Session, db_item: Item, new_owner_id: uuid.UUID, actor_id: uuid.UUID
) -> Item:''','''def transfer_item(
    *, session: Session, db_item: Item, new_owner_id: uuid.UUID, actor_id: uuid.UUID
) -> None:''')
s=s.replace('''    caller locks with lock_item_for_transfer and lock_user.
    """''','''    caller locks with lock_item_for_transfer and lock_user.

    Does not commit: the caller reads its answer first, since the item may be
    gone with the new owner's account right after.
    """''')
s=s.replace('''        action=ItemAction.transferred,
    )
    session.commit()
    session.refresh(db_item)
    return db_item
''','''        action=ItemAction.transferred,
    )
    session.flush()
''')
open(p,"w").write(s)
p="app/api/routes/items.py"; s=open(p).read()
a=s.index("    item = crud.transfer_item(\n"); b=s.index('@router.delete("/{id}")', a)
s=s[:a]+'''    crud.transfer_item(
        session=session,
        db_item=item,
        new_owner_id=recipient.id,
        actor_id=current_user.id,
    )
    access = crud.get_item_access(session=session, user=current_user, item=item)
    # The caller is the previous owner, with their new share, or a superuser
    assert access
    item_public = to_public(session, item, access)
    session.commit()
    if notify and settings.emails_enabled:
        background_tasks.add_task(
            send_item_handed_over_email,
            email_to=email_to,
            item_title=item_public.title,
            handed_over_by=handed_over_by,
        )
    return item_public


'''+s[b:]
open(p,"w").write(s)
p="tests/api/routes/test_item_transfer.py"; s=open(p).read()
s=s.replace("from sqlmodel import Session, col, delete, select\n","from sqlalchemy import event\nfrom sqlmodel import Session, col, delete, select\n")
s=s.replace('''@pytest.mark.parametrize("gone", ["new", "previous"])
def test_concurrent_account_deletion(''','''def test_new_owner_deleted_right_after(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    new = make_user(db)
    headers = headers_for(client, db, owner)
    item_id, new_id, email = item.id, new.id, new.email
    deleted: list[bool] = []

    def delete_account(_: Session) -> None:
        if not deleted:
            deleted.append(True)
            with Session(engine) as other:
                other.exec(delete(User).where(col(User.id) == new_id))
                other.commit()

    event.listen(Session, "after_commit", delete_account)
    try:
        response = transfer(client, headers, item_id, email)
    finally:
        event.remove(Session, "after_commit", delete_account)
    assert deleted
    assert response.status_code == 200
    assert response.json()["owner_id"] == str(new_id)


@pytest.mark.parametrize("gone", ["new", "previous"])
def test_concurrent_account_deletion(''')
open(p,"w").write(s)
EOF
ruff format app tests; ruff check app tests; mypy app; t
... [915 more characters]
````
<details><summary>result (error), 728 chars</summary>

````
Exit code 1
50 files left unchanged
F402 Import `event` from line 10 shadowed by loop variable
   --> tests/api/routes/test_item_transfer.py:98:9
    |
 96 |     assert shares(db, item_id) == {owner_id: EDIT, bystander.id: VIEW}
 97 |     added = list(events(db, item_id))
 98 |     for event in before:
    |         ^^^^^
 99 |         added.remove(event)
100 |     assert added == [(ItemAction.transferred, actor_id)]
    |

Found 1 error.
Success: no issues found in 23 source files
All checks passed!
................                                                         [100%]
16 passed in 17.06s
FAILED tests/api/routes/test_item_transfer.py::test_new_owner_deleted_right_after
1 failed, 15 deselected in 1.01s
fails=0
````
</details>

**36. Bash** 
````
python -I - <<'EOF'
p="tests/api/routes/test_item_transfer.py"; s=open(p).read()
s=s.replace('''    for event in before:
        added.remove(event)''','''    for earlier in before:
        added.remove(earlier)''')
open(p,"w").write(s)
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. **Request vs. POL-NAMES** (major). After a handover the share list would show the new owner
   addresses that they never typed in (other shares, and the previous owner's new one); the
   policy only excepts that list "because there the owner typed it in". Did: kept the rule,
   added `itemshare.email_hidden` (migration) so such entries have `email: null`, and added
   `name` to share entries so they stay recognisable (changes the response shape; two existing
   tests updated).
2. **"From whom"** (minor, guessed). A superuser handing over somebody's item: the mail names
   the person who did it (as share mails do), not the previous owner.
3. **"Last seven days"** (minor, guessed). Taken as calendar days in the reader's time zone
   (today and the six before), following POL-DAYS, not as 168 hours.
4. **Reminder to the calling superuser** (minor, guessed). POL-MAIL says nobody is mailed about
   what they did; a reminder is not news about the call, so the caller gets theirs too.
5. **`send_email` reported nothing** (minor). The mail library swallows SMTP errors, so
   `sent` could not be counted. Did: `send_email` now returns whether the server accepted.
6. **Test suite vs. tool timeout** (minor). The full run takes longer than the default 120 s of
   the shell tool; used longer timeouts.
EOF
ruff format tests; ruff check app tests && ursus check --strict && ursus context --since HEAD --checks
````
<details><summary>result, 6562 chars</summary>

````
27 files left unchanged
All checks passed!
ok: 0 error(s), 0 warning(s)
# Checks of the nodes

{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items; the comment routes use get_comment_role for every check of who has a part in the comments."}  # DEC-ACCESS
(cd backend && alembic upgrade head && alembic check && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2")  # DM-SHARE
cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body  # MANAGE-01
  - the recipient can then GET the item with that access
  - bad permission or bad email gives 422
cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging  # MANAGE-04
  - only this item's shares
  - count is the total while skip/limit page the data
cd backend && pytest tests/api/routes/test_item_transfer.py -k addresses  # MANAGE-04
  - addresses the owner did not type in are null
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_notifications.py::test_comment_mail_problems  # DEC-MAIL
  - a failing comment mail fails neither the request nor the other mails
cd backend && alembic upgrade head && alembic downgrade c7da77eb8a43 && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemevent')" && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemevent')" && alembic check  # DM-EVENT
  - the migration is reversible and matches the models
  - it adds no events for existing items
cd backend && pytest tests/api/routes/test_item_history.py::test_history_goes_with_the_item  # DM-EVENT
  - deleting the item removes its events
cd backend && pytest tests/api/routes/test_item_history.py::test_actions_are_recorded tests/api/routes/test_item_history.py::test_no_change_is_no_event tests/api/routes/test_item_history.py::test_refused_requests_record_nothi
... [4062 more characters]
````
</details>

**37. Bash** 
````
timeout 580 pytest -q -p no:warnings 2>&1 | tail -6; mypy app && ty check app && ruff check app && ruff format app --check && ruff format tests --check
alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; alembic downgrade c7da77eb8a43 >/dev/null 2>&1; python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemevent'); print('downgraded ok')" 2>&1 | tail -1; alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1
python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2; print('share table ok')" 2>&1 | tail -1
cd .. && ursus affected --since HEAD | tail -12; ursus context HANDOVER-01 HANDOVER-02 OVERVIEW-01 REMIND-01 --rule-titles | head -50; git status --short
````
<details><summary>result, 6196 chars</summary>

````
........................................................................ [ 31%]
........................................................................ [ 62%]
........................................................................ [ 93%]
..............                                                           [100%]
230 passed in 128.96s (0:02:08)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
23 files already formatted
27 files already formatted
No new upgrade operations detected.
downgraded ok
No new upgrade operations detected.
share table ok
MANAGE-07	Others cannot manage shares	via DM-SHARE, MANAGE-01, MANAGE-04
HIST-01	Read an item's history	via DM-EVENT
HIST-03	Removing an account records the lost shares	via DM-EVENT, HIST-02
TASK-02	The assignment ends with the access	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 27 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04, TASK-03

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# HANDOVER-01 [behavior]: Hand an item over

POST /items/{id}/transfer with `email`, by the owner or a superuser, makes that active user the item's owner and answers 200 with the item, `access` being the caller's afterwards. The previous owner keeps it with an edit share; a share the new owner had is removed. Other shares, the assignee, the due day and the comments stay.
- An address of no active account: 404 `User not found`. The address of the item's owner: 400 `User already owns this item`. Nothing changes then. 404, 403 and 409 come first.
- The history records one `transferred` event by the caller; it stands for the changes of the shares too.
- A handover at the same time as the deletion of either account never answers 500.

Rules: the shared ones
In: HANDOVER
Implements: DOM-ACCESS
Depends on: DM-EVENT, DM-SHARE

# HANDOVER-02 [behavior]: The new owner is told by mail

After a handover one mail tells the new owner which item they got and from whom: the display name of the person who handed it over, also when that is a superuser.
- No mail to who switched mails off or who 
... [3696 more characters]
````
</details>

All checks pass. Last, the lint for the two new email sources, then the commit.


**38. Bash** 
````
(cd packages/react-email && timeout 60 bunx biome check emails/item_handed_over.tsx emails/item_reminder.tsx 2>&1 | tail -5)
ursus fmt --check && git add -A && git commit -q -F - <<'EOF'
Add the overview, morning reminders and handing an item over

GET /overview/, POST /overview/reminders and POST /items/{id}/transfer.
Share list entries gain `name`; their `email` is null when the item's
current owner did not type it in (migration adds itemshare.email_hidden).
send_email now returns whether the mail server accepted the mail.
Deleting an item now locks it, so it cannot be handed over in between.

Open decisions:
- Share list after a handover hides the earlier addresses and shows names, to keep POL-NAMES; alternative: show them to the new owner (MANAGE-04)
- The handover mail names who handed over, also a superuser; alternative: the previous owner (HANDOVER-02)
- One `transferred` event covers the share changes; alternative: extra shared/unshared events (HANDOVER-01)
- A deactivated account as new owner is 404, as for sharing; alternative: allow it (HANDOVER-01)
- "Last seven days" are calendar days in the reader's zone; alternative: 168 hours (OVERVIEW-01)
- Overview counts superusers like everybody and leaves archived items out (OVERVIEW-01)
- A calling superuser gets their own reminder; alternative: leave the caller out (REMIND-01)
- Reminders are sent within the request and every call sends again; alternative: background, once a day (REMIND-01)
EOF
ursus sync --code backend packages 2>&1 | tail -3; git status --short; git log --oneline | head -2
````
<details><summary>result, 216 chars</summary>

````
Checked 2 files in 3ms. No fixes applied.
ok: 0 of 1 change(s) break the spec/code rule
7dc4685 Add the overview, morning reminders and handing an item over
ff89727 Add assignees, due days, a task list and time zones
````
</details>

The overview, the morning reminders and handing an item over are built and committed as one commit (`7dc4685`), with code, spec graph and tests together.

**What you get**
- `GET /overview/` returns the four numbers.
- `POST /overview/reminders` (superusers only) sends one mail per person with items due today or overdue. `sent` counts only mails the mail server accepted, and one failing address doesn't stop the others.
- `POST /items/{id}/transfer` hands the item over, leaves the previous owner with `edit`, and mails the new owner.
- A migration adding `itemshare.email_hidden`, and two new mail templates.

**One change you didn't ask for**
After a handover, the new owner would have seen email addresses in the share list that they never typed in, including the previous owner's. The privacy rule forbids that. Those entries now have `email: null`, and every share entry has a new `name` field. The address reappears once the owner shares with it again. The frontend client isn't regenerated, so check it if it reads the share list.

**Decisions I made for you**
- **Handover mail:** it names whoever did the handover, even a superuser, not the previous owner.
- **Deactivated account as new owner:** 404, the same as when sharing.
- **History:** one `transferred` event covers the share changes too.
- **"Last seven days":** today and the six days before, in the reader's time zone.
- **Overview:** archived items are left out. Superusers only count their own and shared items.
- **Reminders:** a superuser who calls it gets their own reminder too. Mails go out during the request, and every call sends again.

**Worth knowing**
A superuser can now take over an item and then read its comments. They could already do that by sharing the item with themselves, so I left it, but your privacy statement touches on this.

**Checks**
- **Tests and lint:** 230 tests pass; `mypy`, `ty`, `ruff`, `alembic check` and the Biome check on the new templates are clean. `ursus check --strict` and `ursus sync` report no problems.
- **Do the tests catch breakage?** I broke the new behaviour on purpose, one property at a time. Two breakages went unnoticed at first, so I strengthened those tests. I didn't rerun the whole set after the last change to the handover.
- **One intermittent failure:** the handover tests failed once in five runs, and I didn't capture which test. I then found a real race: deleting the new owner's account right after a handover could cause a 500. I fixed it and added a test, and 15 repeat runs passed. I can't be certain that race was the failure I saw.

The work log is in `/work/handoff/worklog.md`.
