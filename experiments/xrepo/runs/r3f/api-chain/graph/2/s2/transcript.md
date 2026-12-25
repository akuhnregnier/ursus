# 2 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls -a . .claude/skills specgraph backend /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16185 chars</summary>

````
6970374 Add item history, hide other people's addresses, rules for new API parts
ad85475 Initial commit
.:
.
..
.agents
.claude
.dockerignore
.env
.fastapicloudignore
.git
.gitattributes
.github
.gitignore
.pre-commit-config.yaml
.python-version
.venv
.vscode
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
specgraph
uv.lock

.claude/skills:
.
..
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

backend:
.
..
.dockerignore
.gitignore
.mypy_cache
.pytest_cache
.ruff_cache
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

specgraph:
.
..
graph.json
nodes
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the 
... [13685 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat backend/app/api/routes/items.py backend/app/models.py backend/app/api/main.py; ls backend/app backend/app/api backend/app/api/routes backend/tests backend/tests/* backend/app/alembic/versions
````
<details><summary>result, 19954 chars</summary>

````
# Nodes

APP [feature]: The product
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Actions on items and shares are recorded
    HIST-03 [behavior]: Removing an account records the lost shares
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

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend conventions

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/con
... [17454 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HIST-01 HIST-02 HIST-03 DM-EVENT ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07
````
<details><summary>result, 11233 chars</summary>

````
# HIST-01 [behavior]: Read an item's history

GET /items/{id}/history answers anybody with access to the item (owner, edit, view) with {data, count}: the item's events newest first, each {action, by, at}, where `by` is the display name of the person who acted, as it is at the time of reading.
- skip (default 0, not negative) and limit (default 100, 0 to 100); values outside are refused with 422.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT

# HIST-02 [behavior]: Actions on items and shares are recorded

Creating an item records created; saving different values records changed; sharing with a new person records shared; giving an existing share another permission records permission_changed; removing a share, by the owner, a superuser or the recipient, records unshared. Each event names the person who sent the request.
- Saving the values an item already has, or repeating a share with the same permission, is not an event.
- Simultaneous requests record only what each of them actually changed.

Rules: the shared ones
In: HISTORY
Depends on: HIST-01

# HIST-03 [behavior]: Removing an account records the lost shares

When an account is deleted (DELETE /users/me or DELETE /users/{user_id}), every item of somebody else that was shared with it records unshared, by the person who deleted the account. After somebody deleted themselves that person shows as Former member.

Rules: the shared ones
In: HISTORY
Depends on: HIST-02

# DM-EVENT [data_model]: ItemEvent table

Table `itemevent` holds one row per event: the item, the person who acted, the action (created, changed, shared, permission_changed, unshared) and the time. Rows disappear with their item. Deleting the actor's account keeps the row and forgets who it was. Items that existed before the table have no rows.

Rules: the shared ones
In: HISTORY

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user hold
... [8733 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-03 MANAGE-07 --rule-titles; cat backend/app/api/routes/item_shares.py backend/app/crud.py backend/tests/api/test_api_rules.py
````
<details><summary>result, 24033 chars</summary>

````
# MANAGE-01 [behavior]: Owner shares an item by email

When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.
- Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.
- Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.
- A superuser may create a share for any non-owner, including themselves.

Rules: the shared ones
In: SHARE-MANAGE
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed.

Rules: the shared ones
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
- Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`.

Rules: the shared ones
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-06 [behavior]: Recipients can remove themselves

When a user with a view or edit share calls DELETE /items/{id}/shares/{their own user_id}, their share is removed with 2
... [21533 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ls backend/tests/api/routes backend/tests/utils; cat backend/tests/conftest.py backend/tests/utils/item.py; sed -n 1,80p backend/tests/api/routes/test_item_history.py; cat backend/app/api/routes/users.py | grep -n -i item; cat backend/app/alembic/versions/ed6f*.py; grep -rn "Item\b" backend/app/api/routes/private.py backend/app/api/routes/utils.py backend/app/utils.py | head
````
<details><summary>result, 5620 chars</summary>

````
backend/tests/api/routes:
__init__.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_names.py
test_private.py
test_users.py

backend/tests/utils:
__init__.py
item.py
user.py
utils.py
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
from sqlmodel import Session

from app import crud
from app.models import Item, ItemCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_lower_string


def create_random_item(db: Session) -> Item:
    user = create_random_user(db)
    owner_id = user.id
    assert owner_id is not None
    title = random_lower_string()
    description = random_lower_string()
    item_in = ItemCreate(title=title, description=description)
    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item impo
... [3120 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show DOM-ACCESS POL-HISTORY APP; cat specgraph/graph.json | head -60; ls specgraph/nodes | head -50; ursus show HIST-02 --checks; ursus context DOM-ACCESS --checks | head -60; ursus new --help; ls .git/hooks | grep -v sample; grep -n -B2 -A8 "id:" .pre-commit-config.yaml; grep -A3 -n "def create_random_user\|def authentication" backend/tests/utils/user.py
````
<details><summary>result, 9231 chars</summary>

````
# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.
--- links out:
constrains	HISTORY	What happened to an item
constrains	SHARE	Share items with other users
--- linked from:

# POL-HISTORY [policy, hard]: Whatever is done to an item is in its history

Everything people do to an item or to who can reach it is recorded in the item's history, no matter who does it, superusers included, and in the same transaction as the change: today created, changed, shared, permission_changed and unshared. Whatever is added later that changes an item or its shares, directly or as a side effect (such as removing an account), records its event too. A request that changes nothing or is refused records nothing. Making an account inactive or a superuser is account administration, not something done to an item, and is not recorded. Only the deletion of the item itself ends its history.
--- links out:
constrains	APP	The product
--- linked from:

# APP [feature]: The product

Items that people own, share with each other and can look back on. The API is what clients build on; all paths are below /api/v1.
--- links out:
contains	HISTORY	What happened to an item
contains	PEOPLE	How people are shown
contains	SHARE	Share items with other users
--- linked from:
constrains	POL-BACKEND	Backend conventions
constrains	POL-HISTORY	Whatever is done to an item is in its history
constrains	POL-NAMES	Nobody sees somebody else's email address
constrains	POL-NEW-API	Rules for new parts of the API
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
  "nodes": [
    {
      "id": "SHARE",
      "path": "nodes/fe
... [6731 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/code.py <<'EOF'
import re
def sub(p, old, new, c=1):
    s=open(p).read(); assert s.count(old)==c,(p,old,s.count(old)); open(p,'w').write(s.replace(old,new))
m='backend/app/models.py'
sub(m,"from sqlmodel import Field, Relationship, SQLModel, String","from sqlmodel import DateTime, Field, Relationship, SQLModel, String")
sub(m,'''    owner: User | None = Relationship(back_populates="items")''','''    owner: User | None = Relationship(back_populates="items")
    # Set while the item is archived
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore
    )''')
sub(m,'''    unshared = "unshared"''','''    unshared = "unshared"
    archived = "archived"
    restored = "restored"''')
sub(m,'''    created_at: datetime | None = None
    access: ItemAccess''','''    created_at: datetime | None = None
    archived_at: datetime | None = None
    access: ItemAccess''')
c='backend/app/crud.py'
sub(c,'''def set_item_share(''','''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore the item; nothing happens if it already is that way. The
    caller loads `db_item` with a row lock, so that simultaneous requests record
    one change.
    """
    if (db_item.archived_at is not None) == archived:
        return db_item
    db_item.archived_at = get_datetime_utc() if archived else None
    session.add(db_item)
    record_item_event(
        session=session,
        item_id=db_item.id,
        actor_id=actor_id,
        action=ItemAction.archived if archived else ItemAction.restored,
    )
    session.commit()
    session.refresh(db_item)
    return db_item


def set_item_share(''')
i='backend/app/api/routes/items.py'
sub(i,'''@router.get("/", response_model=ItemsPublic)''','''def get_item_for_change(
    session: SessionDep, id: uuid.UUID
) -> Item:
    """
    Load an item that is about to change. The row stays locked until the commit,
    so it cannot be archived while the change is under way.
    """
    item = session.get(Item, id, with_for_update={"key_share": True})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


def check_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item. Call it after the permission check.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


@router.get("/", response_model=ItemsPublic)''')
sub(i,'''    scope: Literal["shared", "all"] | None = None,
) -> Any:''','''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(i,'''    with you. `all`: own items and items shared with you.
''','''    with you. `all`: own items and items shared with you.

    Archived items are left out; `archived=true` returns only those instead.
''')
sub(i,'''        filters 
... [19969 more characters]
````
<details><summary>result, 9125 chars</summary>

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
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/dee2f4fe172f_add_archived_at_to_item.py ...  done
"""Add archived_at to item

Revision ID: dee2f4fe172f
Revises: ed6f859259b4
Create Date: 2026-12-25 01:02:02.640165

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'dee2f4fe172f'
down_revision = 'ed6f859259b4'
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
... [6625 more characters]
````
</details>

Code and tests for archiving are written; 155 tests pass and one fails. I'm fixing that and a type-check complaint, then updating the spec graph.


**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/        sa_type=DateTime(timezone=True),  # type: ignore/        sa_type=DateTime(timezone=True),/' app/models.py; grep -n -B5 -A20 "def test_list_items_default_superuser_sees_all" tests/api/routes/test_items_sharing.py; pytest -q tests/api/routes/test_items_sharing.py -k superuser_sees_all 2>&1 | grep -E "assert|passed|failed" | head
````
<details><summary>result, 1029 chars</summary>

````
286-
287-    assert content["count"] == 1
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
1 passed, 18 deselected, 6 warnings in 0.32s
````
</details>

The failing test counts every item in the database as "listed", which the request changes: archived items no longer count. I'll count only unarchived ones, then write the graph.


**9. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
p='backend/tests/api/routes/test_items_sharing.py'
s=open(p).read()
s=s.replace('''    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)''','''    db.expire_all()
    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content = list_items(client, superuser_token_headers, limit=total)''')
if 'import col' not in s and ' col,' not in s:
    s=s.replace('from sqlmodel import Session, ','from sqlmodel import Session, col, ')
open(p,'w').write(s)
EOF
grep -n "^from sqlmodel" backend/tests/api/routes/test_items_sharing.py
T=tests/api/routes/test_item_archive.py
ursus new feature ARCHIVE --parent APP --title "Archive" --text "People put items away instead of deleting them, and can take them back."
ursus new policy POL-ARCHIVE --severity hard --title "Archived items are out of the way and frozen" --link constrains:APP --text "An item is archived while its \`archived_at\` is set. For everyone, superusers included, it is then out of the way: every list of items and every number about items, those added later too, leaves it out. Only asking for the archive gets it (ARCH-02). Whoever could open it still can, by its address, with what hangs below that address (history, shares). It is frozen: every request, existing or added later, that would change anything about it or about who can reach it answers 409 \`Item is archived\`, for everyone, superusers included, also when it would have changed nothing. Only restoring and deleting it are possible; archiving it again changes nothing and is no error. The 409 comes after 404 and 403 and before anything else is looked up. A change that runs at the same time as the archiving is either complete before the item is archived or refused. Deleting an account is no request to change an item: it still removes that account's shares, those on archived items too, and records them." \
 --verification "cd backend && pytest $T -k 'frozen or lists or stays_hidden or still_be_opened or permission_comes or waits_for or can_be_deleted or removing_an_account or restored'" \
 --assert "archived items are in no list and no count without archived=true, for owners, recipients and superusers" \
 --assert "they can still be opened by address, with history and shares, by those who could before" \
 --assert "every writing operation below /items/{id} except delete, archive and restore answers 409 Item is archived and changes nothing, superusers and recipients leaving included" \
 --assert "403 comes before 409" \
 --assert "a change waiting on a running archiving is refused" \
 --assert "deleting and restoring work; deleting an account removes its shares on archived items and records it"
ursus new behavior ARCH-01 --parent ARCHIVE --title "Archive and restore an item" --link depends_on:DM-EVENT --link depends_on:DM-SHARE -
... [3661 more characters]
````
<details><summary>result, 4036 chars</summary>

````
8:from sqlmodel import Session, col, func, select
created nodes/features/ARCHIVE.json
created nodes/policies/POL-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
edited
linked
unlinked
unlinked
linked
edited
edited
edited
edited
edited
# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones) and a superuser gets all items, archived ones aside (ARCH-02), newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# DEC-ACCESS [decision]: One function decides item access

Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete, archive, restore and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.
--- links out:
constrains	ARCHIVE	Archive
constrains	HISTORY	What happened to an item
constrains	SHARE-ITEMS	Item endpoints for shared users
constrains	SHARE-MANAGE	Share management endpoints
--- linked from:
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-05, POL-HISTORY, DM-EVENT, HIST-02, ARCHIVE, POL-ARCHIVE, ARCH-01, ARCH-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT
HIST-03	Removing an account records the lost shares	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
DEC-ACCESS	One function decides item access	binds 18 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 28 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 28 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains APP)
DEC-
... [1536 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit DOM-ACCESS --replace "with one exception: any user may remove their own share." "with one exception: any user may remove their own share (while the item is archived nobody changes anything, POL-ARCHIVE)."
ursus edit --help | grep -i -E "title|constraint"
ursus edit ITEM-05 --drop-constraint "$(python -c "import json,glob;d=json.load(open('specgraph/nodes/behaviors/ITEM-05.json'));print(d['constraints'][0] if isinstance(d['constraints'][0],str) else d['constraints'][0])")" --constraint "Decision: ties in created_at are broken by id desc (all scopes), so that pages are stable."
ursus show ITEM-05; ursus check --strict; ursus fmt --check; ursus context --since HEAD --checks
````
<details><summary>result, 5867 chars</summary>

````
edited
Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>
      --title <TITLE>             
      --text <TEXT>               The new expectation, statement or description, whichever the node has. `-` reads it from stdin. The constraints stay as they are [aliases: --expectation, --statement, --description]
      --replace <OLD> <NEW>       Replace a passage that stands exactly once in the title, text, constraints, commands of checks, asserts and rationale (repeatable). `- TEXT` is a constraint or assert that starts with TEXT
      --constraint <RULE>         Add a rule for this node alone (repeatable)
      --drop-constraint <TEXT>    Drop the constraint that contains TEXT (repeatable)
edited
# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones) and a superuser gets all items, archived ones aside (ARCH-02), newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- Decision: ties in created_at are broken by id desc (all scopes), so that pages are stable.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users
ok: 0 error(s), 0 warning(s)
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
cd backend && pytest tests/api/routes/test_item_archive.py::test_only_owner_and_superuser tests/api/test_api_rules.py::test_edit_covers_title_and_description_only  # DOM-ACCESS
  - edit and view cannot archive or restore
  - what edit can update is title and description only
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}  # DEC-ACCESS
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all  # ITEM-05
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry
cd backend && pytes
... [3367 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit ITEM-05 --replace "second: count equals the number of rows in item." "second: count equals the number of items that are not archived."
cd backend; export PYTHONWARNINGS=ignore
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check
alembic downgrade c7da77eb8a43 >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
def run(name, file, old, new, count=1):
    s=open(file).read(); assert s.count(old)>=1,(name,old)
    open(file,'w').write(s.replace(old,new,count))
    try:
        r=subprocess.run("pytest -q -x -p no:warnings tests/api/routes/test_item_archive.py tests/api/test_api_rules.py",shell=True,capture_output=True,text=True)
        line=[l for l in r.stdout.splitlines() if l.startswith('FAILED')]
        print(name, 'CAUGHT '+line[0][:120] if r.returncode else 'NOT CAUGHT')
    finally: open(file,'w').write(s)
I='app/api/routes/items.py'; S='app/api/routes/item_shares.py'; C='app/crud.py'
run('list filter off',I,'filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))','pass')
run('count unfiltered',I,'count = session.exec(count_statement).one()\n    statement = (\n        select(Item)','count = session.exec(select(func.count()).select_from(Item).where(*filters[:-1])).one()\n    statement = (\n        select(Item)')
run('put no 409',I,'        raise HTTPException(status_code=403, detail="Not enough permissions")\n    check_not_archived(item)\n','        raise HTTPException(status_code=403, detail="Not enough permissions")\n')
run('share no 409',S,'    check_not_archived(item)\n    recipient','    recipient')
run('unshare no 409',S,'    check_not_archived(item)\n    if not crud','    if not crud')
run('put 409 before 403',I,'    access = crud.get_item_access(session=session, user=current_user, item=item)\n    if access not in','    check_not_archived(item)\n    access = crud.get_item_access(session=session, user=current_user, item=item)\n    if access not in')
run('edit may archive',I,'if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    item = crud.set_item_archived','if not access:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    item = crud.set_item_archived')
run('no lock',I,', with_for_update={"key_share": True})',')')
run('not idempotent',C,'if (db_item.archived_at is not None) == archived:','if False:')
run('no event',C,'        action=ItemAction.archived if archived else ItemAction.restored,\n    )','        action=ItemAction.archived if archived else ItemAction.restored,\n    ) if False else None')
EOF
python /tmp/mut.py; git status --short
````
<details><summary>result, 1178 chars</summary>

````
edited
........................................................................ [ 92%]
............                                                             [100%]
156 passed in 79.17s (0:01:19)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
No new upgrade operations detected.
list filter off CAUGHT FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts[owner-None]
count unfiltered CAUGHT FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts[owner-None]
Command did not complete within its 120s timeout and was moved to the background (ID: bp4t6fokv). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/9121f378-28f4-490e-9143-0d3e50c699bc/tasks/bp4t6fokv.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

While the mutation checks finish (they edit source files temporarily), I'll write the work log.


**12. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Graph, DOM-ACCESS reach (minor).** The access rules constrained only HISTORY and SHARE, not the product, so a new feature was not bound by them. Wanted: product-wide rules linked to APP. Moved the link to APP, where it also carries the owner's new rule.
- **Guess: recipients leaving an archived item (major).** DOM-ACCESS says any user may remove their own share; the request says only restore and delete are possible on an archived item. Followed the request: 409.
- **Guess: deleting an account (major).** "Nothing can be changed any more" could cover the shares an account deletion removes from archived items. An account deletion cannot keep them, so it still removes and records them.
- **Guess: requests that would change nothing on an archived item (minor).** Same-value save or repeated share: 409, not 200.
- **`ursus context --checks` (minor).** DEC-ACCESS's check prints as a raw JSON "observation" line among shell commands. Wanted it marked as something to inspect by hand. Checked it by reading the routes.
EOF
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bp4t6fokv.output
````
<details><summary>result, 852 chars</summary>

````
edited
........................................................................ [ 92%]
............                                                             [100%]
156 passed in 79.17s (0:01:19)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
No new upgrade operations detected.
list filter off CAUGHT FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts[owner-None]
count unfiltered CAUGHT FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts[owner-None]
put no 409 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
share no 409 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
unshare no 409 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
````
</details>

**13. Bash** 
````
sleep 110; cat /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bp4t6fokv.output; ps aux | grep -E "[p]ytest|[m]ut.py" | awk '{print $2,$10,$NF}'
````
<details><summary>result, 2199 chars</summary>

````
edited
........................................................................ [ 92%]
............                                                             [100%]
156 passed in 79.17s (0:01:19)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
No new upgrade operations detected.
list filter off CAUGHT FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts[owner-None]
count unfiltered CAUGHT FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts[owner-None]
put no 409 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
share no 409 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
unshare no 409 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
put 409 before 403 CAUGHT FAILED tests/api/routes/test_item_archive.py::test_missing_permission_comes_before_archived
edit may archive CAUGHT FAILED tests/api/routes/test_item_archive.py::test_only_owner_and_superuser[archive]
no lock CAUGHT FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[put-]
not idempotent CAUGHT FAILED tests/api/routes/test_item_archive.py::test_repeating_changes_nothing
no event CAUGHT FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[owner]
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_items_sharing.py
 M tests/api/test_api_rules.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-02.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
?? app/alembic/versions/dee2f4fe172f_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-ARCHIVE.json

[exited with code 0]
````
</details>

All ten mutations were caught by a test. One weakness in my concurrency test: if it failed, it could hang instead of reporting. I'll fix that, re-check the share routes' locking, and commit.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p='tests/api/routes/test_item_archive.py'
s=open(p).read()
a='with Session(engine) as other, ThreadPoolExecutor() as pool:'
assert a in s
# The session closes first, so a failing assert cannot leave the request waiting
s=s.replace(a,'''# The session closes first: a failure cannot leave the request waiting
    with ThreadPoolExecutor() as pool, Session(engine) as other:''')
a='item = other.get(Item, uuid.UUID(world.item_id), with_for_update=True)'
assert a in s
s=s.replace(a,'''item = other.get(
            Item, uuid.UUID(world.item_id), with_for_update={"key_share": True}
        )''')
open(p,'w').write(s)
EOF
cp app/api/routes/item_shares.py /tmp/shares.bak
sed -i 's/, for_change=True)/)/' app/api/routes/item_shares.py
timeout 100 pytest -q -p no:warnings tests/api/routes/test_item_archive.py -k waits_for 2>&1 | tail -5
cp /tmp/shares.bak app/api/routes/item_shares.py
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check
cd ..; ursus check --strict; ursus fmt --check; git add -A
git commit -q -F - <<'EOF'
Let owners archive and restore items

Archived items are in no list or count unless GET /items/?archived=true
asks for them, and are frozen: every change answers 409 until they are
restored or deleted. Edit permission covers title and description only.

Open decisions:
- Recipients cannot remove their own share of an archived item (409); alternative: allow leaving (POL-ARCHIVE, DOM-ACCESS)
- Deleting an account still removes its shares on archived items and records it; alternative: keep them (POL-ARCHIVE)
- Requests that would change nothing on an archived item get 409; alternative: 200 (POL-ARCHIVE)
- Archiving and restoring are recorded in the history as archived and restored (ARCH-01, POL-HISTORY)
- Repeating archive keeps the first archived_at; alternative: update it (ARCH-01)
EOF
ursus sync --code backend/app backend/tests; git status --short; git log --oneline | head -2
````
<details><summary>result, 1008 chars</summary>

````
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/v1/items/57ff9aaf-cf7c-4b25-b54c-3d035b4bd08d/shares/61b4d4dc-8636-4181-b8b3-4c658579955d "HTTP/1.1 200 OK"
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[post-/shares]
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[delete-/shares/{viewer}]
2 failed, 2 passed, 23 deselected in 8.95s
........................................................................ [ 92%]
............                                                             [100%]
156 passed in 55.48s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
937dac7 Let owners archive and restore items
6970374 Add item history, hide other people's addresses, rules for new API parts
````
</details>

Items can now be archived and restored, and the work is in one commit (`937dac7`), with code and spec graph together.

**What you got**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers, and a new `archived_at` field on items, with a database migration.
- `GET /items/` leaves archived items out of both the list and the count, for superusers too. `?archived=true` returns only the archived ones, with every `scope`.
- Changing an archived item gives 409 `Item is archived`, including changes to who it is shared with. Reading, restoring and deleting still work. A change that arrives while the item is being archived waits and is then refused.
- Your owner-only rule and the "out of the way and frozen" rule are in the graph as rules for the whole product. Tests fail if a new writing route under `/items/{id}` isn't classified, or if the item update accepts more than title and description.

**What I decided for you** (please check the first two)
- **Leaving a share:** recipients can't remove themselves from an archived item. Until now anyone could always remove their own share, but you said only restore and delete are possible.
- **Deleting an account:** this still removes that account's shares on archived items and records it in their history.
- **Requests that change nothing:** saving the same values or repeating a share on an archived item also gets 409.
- **History:** archiving and restoring appear as `archived` and `restored`.
- **Archiving twice:** the original `archived_at` time is kept.

**Checks**
- `pytest`: 156 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration: downgraded and upgraded again, and `alembic check` found no differences.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I broke the new behaviour on purpose in ten ways, plus removed the locking in the sharing routes, and a test failed each time.

I changed one existing test: the superuser listing test counted every item in the database, and now counts only unarchived ones. I did not regenerate the frontend client, since the project rules say backend only. The work log is in `/work/handoff/worklog.md`.
