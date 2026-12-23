# 1 / s2


**1. Bash** 
````
git log --oneline | head -15 && git status --short && ls . backend backend/app backend/app/* backend/tests backend/tests/* /work/handoff; cat CLAUDE.md AGENTS.md backend/README.md 2>/dev/null | head -150
````
<details><summary>result, 6797 chars</summary>

````
7eb8cce Add item history and stop showing email addresses to others
0d29aac Initial commit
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
package.json
packages
pyproject.toml
release-notes.md
scripts
uv.lock

/work/handoff:

backend:
Dockerfile
README.md
alembic.ini
app
htmlcov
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

backend/tests/crud:
__init__.py
test_user.py

backend/tests/scripts:
__init__.py

backend/tests/utils:
__init__.py
item.py
user.py
utils.py
# FastAPI Project - Backend

## Requirements

* [Docker](https://www.docker.com/).
* [uv](https://docs.astral.sh/uv/) for Python package and environment management.

## Local Development

Run the backend locally and connect it to PostgreSQL in Docker Compose.

From the project root, start PostgreSQL and Mailpit:

```console
$ docker compose up -d db mailpit
```

Then, from `./backend/`, install the dependencies, prepare the database, and start the development server:

```console
$ uv sync
$ uv run bash scripts/prestart.sh
$ uv run fastapi dev
```

The API is available at `http://localhost:8000`, with automatic interactive docs at `http://localhost:8000/docs`.

## General Workflow

Run backend commands from `./backend/` with `uv run`. Make sure your editor uses the Python interpreter at `.venv/bin/python` in the project root.

Modify or add SQLModel models for data and SQL tables in `./backend/app/models.py`, API endpoints in `./backend/app/api/`, CRUD (Create, Read, Update, Delete) utils in `./backend/app/crud.py`.

## API Conventions

New parts of the API follow these rules (older endpoints keep their behavior, the frontend depends on it):

* A list returns at most 100 entries: a 
... [4297 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/crud.py app/api/deps.py app/api/main.py; ls app/api/routes app/alembic/versions tests/api/routes scripts
````
<details><summary>result, 16932 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Name shown for a user whose account is deactivated or deleted
FORMER_MEMBER = "Former member"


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


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def name(self) -> str:
        """
        How other people see this user. Never the full email address.
        """
        if not self.is_active:
            return FORMER_MEMBER
        full_name = (self.full_name or "").strip()
        return full_name or self.email.partition("@")[0]


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    id: uuid.UUID
    # Only filled in for one's own account, or echoed back to whoever typed it
    email: EmailStr | None
    name: str
    is_active: bool = True
    is_s
... [14432 more characters]
````
</details>

**3. Bash** 
````
cat app/api/routes/items.py; git show --stat HEAD | tail -30
````
<details><summary>result, 7649 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    FORMER_MEMBER,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventAction,
    ItemEventPublic,
    ItemEventsPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
    item = session.get(Item, id)
    if not item:
     
... [5149 more characters]
````
</details>

**4. Bash** 
````
cat app/api/routes/item_shares.py app/api/routes/users.py; cat app/utils.py | grep -n -i -B3 -A20 'share'; cat app/alembic/versions/4a995b533e42*.py
````
<details><summary>result, 15362 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemShare,
    ItemShareCreate,
    ItemSharePublic,
    ItemSharesPublic,
    Message,
    User,
)
from app.utils import generate_item_shared_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_access(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess | None]:
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    return item, access


def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
    """
    Send the share notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_shared_email(
            email_to=email_to, item_title=item_title, shared_by=shared_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item shared email")


@router.post("/{id}/shares", response_model=ItemSharePublic)
def create_item_share(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    share_in: ItemShareCreate,
    background_tasks: BackgroundTasks,
) -> Any:
    """
    Share an item with a user, or change the permission of an existing share.
    """
    item, access = get_item_and_access(session, current_user, id)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the objects
    share_public = ItemSharePublic(
        item_id=item.id,
        user_id=recipient.id,
        email=re
... [12862 more characters]
````
</details>

**5. Bash** 
````
cat tests/api/routes/test_item_history.py tests/utils/*.py tests/conftest.py; head -80 tests/api/routes/test_items_sharing.py; cat scripts/lint.sh scripts/test.sh; cat app/api/routes/private.py; grep -rn "Item\b" app/core app/initial_data.py; ls ../frontend/src; ls ../hooks; cat ../.pre-commit-config.yaml
````
<details><summary>result, 19173 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from threading import Barrier
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, SharePermission, User, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(db: Session, full_name: str | None = None) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), full_name=full_name
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Plan"})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    headers: dict[str, str],
    item_id: str,
    user: User,
    permission: str = "view",
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=headers,
        json={"email": user.email, "permission": permission},
    )
    assert response.status_code == 200


def history(
    client: TestClient, headers: dict[str, str], item_id: str
) -> list[tuple[str, str]]:
    response = client.get(f"{ITEMS}/{item_id}/history", headers=headers)
    assert response.status_code == 200
    body: dict[str, Any] = response.json()
    assert body["count"] == len(body["data"])
    return [(event["action"], event["by"]) for event in body["data"]]


def test_history_records_everything(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    owner = make_user(db, "Olive Own
... [16673 more characters]
````
</details>

**6. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '''# Properties to receive on item update
class''', '''# Properties to receive on item update, all a user with `edit` may change
class''')
sub(m, '''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User''', '''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Set while the item is archived, which freezes it
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )
    owner: User''')
sub(m, '''    unshared = "unshared"
''', '''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
sub(m, '''    created_at: datetime | None = None
    access: ItemAccess''', '''    created_at: datetime | None = None
    archived_at: datetime | None = None
    access: ItemAccess''')

d = "app/api/deps.py"
sub(d, "from app.models import TokenPayload, User\n", "from app.models import Item, TokenPayload, User\n")
p = pathlib.Path(d)
p.write_text(p.read_text() + '''

def check_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Load the item with a row lock, so that it cannot be archived before the
    change is committed.
    """
    if item.archived_at:
        raise HTTPException(status_code=409, detail="Item is archived")
''')

i = "app/api/routes/items.py"
sub(i, "from app.api.deps import CurrentUser, SessionDep\n", "from app.api.deps import CurrentUser, SessionDep, check_not_archived\n")
sub(i, '''    User,
)

router''', '''    User,
    get_datetime_utc,
)

router''')
sub(i, '''    scope: Literal["shared", "all"] | None = None,
) -> Any:''', '''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(i, '''    with you. `all`: own items and items shared with you.
''', '''    with you. `all`: own items and items shared with you.

    `archived`: return the archived items instead of the others.
''')
sub(i, '''        filters = [is_own]

    count_statement''', '''        filters = [is_own]
    archived_at = col(Item.archived_at)
    filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))

    count_statement''')
sub(i, '''        raise HTTPException(status_code=403, detail="Not enough permissions")
    update_dict''', '''        raise HTTPException(status_code=403, detail="Not enough permissions")
    check_not_archived(item)
    update_dict''')
sub(i, '''@router.delete("/{id}")''', '''def set_archived(
    session: SessionDep, current_user: User, id: uuid.UUID, *, archived: bool
) -> ItemPublic:
    """
    Archive or restore an item. Nothing happens if it already is as asked.
    """
    item = session.get(Item, id, with_for_update={"key_share": True})
    if not item:
        raise H
... [17528 more characters]
````
<details><summary>result, 8567 chars</summary>

````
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
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.archived_at'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/2fb3435e8527_add_archived_at_to_item.py ...  done
"""Add archived_at to item

Revision ID: 2fb3435e8527
Revises: 4a995b533e42
Create Date: 2026-12-23 02:40:21.067982

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '2fb3435e8527'
down_revision = '4a995b533e42'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=True))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('item', 'archived_at')
    # ### end Alembic commands ###
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/fu
... [6067 more characters]
````
</details>

**7. Bash** 
````
grep -n -B3 -A30 'def test_list_items_default_superuser_sees_all' tests/api/routes/test_items_sharing.py; pytest -q tests/api/routes/test_items_sharing.py -k superuser_sees_all -p no:warnings 2>&1 | grep -E '^E|assert|passed|failed' | head -30; psql "${DATABASE_URL/+psycopg/}" -c "select count(*), count(archived_at) from item"
````
<details><summary>result, 1416 chars</summary>

````
288-    assert entries(content) == {str(own.id): "owner"}
289-
290-
291:def test_list_items_default_superuser_sees_all(
292-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
293-) -> None:
294-    item = create_random_item(db)
295-    db.expire_all()
296-    total = db.exec(select(func.count()).select_from(Item)).one()
297-
298-    content = list_items(client, superuser_token_headers, limit=total)
299-
300-    assert content["count"] == total
301-    assert len(content["data"]) == total
302-    assert entries(content)[str(item.id)] == "owner"
303-    assert set(entries(content).values()) == {"owner"}
304-
305-
306-def test_list_items_scope_shared(client: TestClient, db: Session) -> None:
307-    user = create_random_user(db)
308-    other = create_random_user(db)
309-    now = get_datetime_utc()
310-    shared = [
311-        make_item(db, other, created_at=now - timedelta(minutes=i)) for i in range(3)
312-    ]
313-    for item in shared:
314-        share_item(db, item, user, SharePermission.view)
315-    for _ in range(2):
316-        own = make_item(db, user)
317-        # Own items are not shared with their owner, even given a stray row
318-        share_item(db, own, user, SharePermission.view)
319-    make_item(db, other)
320-    headers = headers_for(client, db, user)
321-
1 passed, 18 deselected in 1.24s
 count | count 
-------+-------
     0 |     0
(1 row)
````
</details>

**8. Bash** 
````
python - <<'EOF'
import pathlib
p = pathlib.Path("tests/api/routes/test_items_sharing.py")
s = p.read_text()
old = '''    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)'''
new = '''    statement = (
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    )
    total = db.exec(statement).one()

    content = list_items(client, superuser_token_headers, limit=total)'''
assert s.count(old) == 1
s = s.replace(old, new).replace("from sqlmodel import Session, func, select", "from sqlmodel import Session, col, func, select")
p.write_text(s)
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Existing test counts all rows** (minor). Ran the full `pytest`; `test_list_items_default_superuser_sees_all` failed because it compares the superuser's list with every row in `item`, and the test database is shared, so archived items left by other tests were included. Wanted: a test that holds with archived items around. Did: count only unarchived items in that test.
EOF
ruff format app tests; ruff check app tests; mypy app; ty check app; pytest -q -p no:warnings 2>&1 | tail -4; alembic check 2>&1 | tail -1
git status --short; git diff --stat; ls ../.git/hooks | grep -v sample
````
<details><summary>result, 1014 chars</summary>

````
40 files left unchanged
All checks passed!
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 55%]
.........................................................                [100%]
129 passed in 68.07s (0:01:08)
No new upgrade operations detected.
 M README.md
 M app/api/deps.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/models.py
 M tests/api/routes/test_items_sharing.py
?? app/alembic/versions/2fb3435e8527_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
 backend/README.md                              |  4 ++
 backend/app/api/deps.py                        | 13 ++++++-
 backend/app/api/routes/item_shares.py          | 12 +++---
 backend/app/api/routes/items.py                | 51 +++++++++++++++++++++++++-
 backend/app/models.py                          | 10 ++++-
 backend/tests/api/routes/test_items_sharing.py |  7 +++-
 6 files changed, 87 insertions(+), 10 deletions(-)
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template && git add backend && git commit -q -m "Add archiving of items

- POST /items/{id}/archive and /restore for the owner and superusers, a new
  item.archived_at column, and both actions in the item history.
- Archived items are left out of GET /items/ and its count unless
  archived=true is asked for.
- Archived items are frozen: updates and share changes answer 409. Changes
  lock the item row, so a concurrent archive cannot slip in between.
````
<details><summary>result, 30 chars</summary>

````
c514ff8 Add archiving of items
````
</details>

Archiving is built and committed as one commit (`c514ff8`). The full test suite passes (129 tests).

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Items now have `archived_at`.
- `GET /items/` and its count leave archived items out. `?archived=true` returns only archived ones, with any `scope`.
- Changing an archived item's title, description or shares gives 409 `Item is archived`. It can still be opened, restored and deleted. A change that arrives while the item is being archived waits, then gets the 409.
- People with `edit` still change only title and description. I wrote that rule, and the freeze rule for future features, into `backend/README.md`.
- A database migration adds the column, so it needs to run on deploy.

**What I decided for you**
- **Shares are frozen too.** An owner can't revoke someone's access, and a recipient can't leave, without the item being restored first (or deleted). If removing access should always work, that's a small change.
- **Deleting a user account** still removes their shares on archived items, and the history records it.
- **History:** archiving and restoring appear as `archived` and `restored`. Repeating either one records nothing.
- **Reading:** history and the share list of an archived item stay readable by the same people as before.
- **Errors:** someone without permission gets 403, not 409.
- **Order:** the archive is sorted like the normal list, newest created first, not most recently archived.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 129 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check` and `ruff format --check` on `app` and `tests` | clean |
| `alembic check` | no missing migrations |
| Migration upgrade, downgrade, upgrade | worked |

I changed one existing test: it compared the superuser's list with every item in the database, so it now counts only unarchived ones. That is noted in `/work/handoff/worklog.md`.

I didn't regenerate the frontend API client because you asked for backend only. Regenerate it before the frontend uses archiving or shows the two new history actions.
