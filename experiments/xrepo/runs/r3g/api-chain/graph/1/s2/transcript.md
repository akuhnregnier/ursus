# 1 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; ls -a . specgraph backend .claude/skills /work/handoff /opt/ursus/docs; git log --oneline|head -5; git status --short; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1012 chars</summary>

````
Exit code 1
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

/opt/ursus/docs:
.
..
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
e048aeb Add item history and show names instead of email addresses
a532044 Initial commit
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15673 chars</summary>

````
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and 
... [13173 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 7359 chars</summary>

````
# Nodes

APP [feature]: Items product
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: Item history storage
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to who has a share are recorded
    HIST-04 [behavior]: Deleting an account records the end of its shares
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
  USERS [feature]: User accounts
    USER-01 [behavior]: User administration shows no address

# Rules that bind them

## POL-NAMES [policy, hard]: Nobody is shown another person's email address

Nobody is ever shown somebody else's email address, in an API answer or a mail, superusers included, whatever exists now or is added later. The one exception is the list of an item's shares (GET /items/{id}/shares). Wherever else a person is shown to others, they appear by their full name; without one (none or only blanks), by the part of their address before the `@`; and as `Former member` when their account is deactivated or deleted. An answer may repeat an add
... [4859 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '^$'; cat pyproject.toml; ls scripts; cat ../.pre-commit-config.yaml
````
<details><summary>result, 6257 chars</summary>

````
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/bb130f42c1d3_add_itemevent_table.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
app/initial_data.py
app/main.py
app/models.py
app/utils.py
pyproject.toml
scripts/format.sh
scripts/lint.sh
scripts/prestart.sh
scripts/test.sh
scripts/tests-start.sh
tests/__init__.py
tests/api/__init__.py
tests/api/routes/__init__.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_users.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
dependencies = [
    "fastapi[standard]>=0.141.1,<1.0.0",
    "python-multipart<1.0.0,>=0.0.27",
    "email-validator<3.0.0.0,>=2.1.0.post1",
    "pydantic>=2.13.5",
    "emails>=1.1.2,<2.0",
    "jinja2<4.0.0,>=3.1.4",
    "alembic>=1.19.1,<2.0.0",
    "httpx<1.0.0,>=0.25.1",
    "psycopg[binary]>=3.3.6,<4.0.0",
    "sqlmodel>=0.0.46,<1.0.0",
    "pydantic-settings<3.0.0,>=2.2.1",
    "sentry-sdk[fastapi]>=2.70.0,<3.0.0",
    "pyjwt>=2.15.0,<3.0.0",
    "pwdlib[argon2,bcrypt]>=0.3.1",
]

[dependency-groups]
dev = [
    "pytest<10.0.0,>=7.4.3",
    "mypy<3.0.0,>=1.8.0",
    "ty>=0.0.25",
    "ruff<1.0.0,>=0.16.0",
    "coverage
... [3757 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HIST-01 HIST-02 HIST-03 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 DM-EVENT
````
<details><summary>result, 12590 chars</summary>

````
# HIST-01 [behavior]: Read an item's history

When somebody who can open an item (owner, superuser, edit or view) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per event of that item, newest first; `by` is the person's name, `at` the time.
Constraints:
- skip (default 0) and limit (default 100); count is the number of all events of the item. A negative skip or limit is refused with 422.
- Unknown item 404, no access 403, as DOM-ACCESS says.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Implements: DOM-ACCESS
Depends on: DM-EVENT

# HIST-02 [behavior]: Creating and changing an item is recorded

When an item is created, its history gets `created`; when a request changes its title or description, `changed`; by the caller.
Constraints:
- A save that leaves every value as it was, also with an empty body, records nothing. A refused request records nothing.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT

# HIST-03 [behavior]: Changes to who has a share are recorded

When a share is created the history gets `shared`; when its permission changes, `permission_changed`; when it is removed, by the owner, a superuser or the recipient, `unshared`; by the caller.
Constraints:
- Sharing again with the same permission records nothing. A refused request records nothing.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT, MANAGE-02, MANAGE-06

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
Constraints:
- The owner_id of the item does not change.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` =
... [10090 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MAIL-01 DATA-02 HIST-04 DM-SHARE DATA-01 --rule-titles
````
<details><summary>result, 9929 chars</summary>

````
# MANAGE-01 [behavior]: Owner shares an item by email

When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.
Constraints:
- Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.
- Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.
- A superuser may create a share for any non-owner, including themselves.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
Constraints:
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.
Constraints:
- Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.
- Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
Constraints:
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of
... [7429 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py api/routes/items.py api/routes/item_shares.py; cat api/routes/users.py | grep -n -i -B3 -A10 'item\|share'
````
<details><summary>result, 25039 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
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


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    # None when the account is somebody else's than the caller's
    email: EmailStr | None = Field(default=None, max_length=255)  # type: ignore[assignment]  # ty: ignore[incompatible-attribute-override]
    id: uuid.UUID
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase):
    pass


# Pro
... [22539 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/utils/item.py tests/conftest.py; sed -n 1,80p tests/api/routes/test_item_history.py; cat app/alembic/versions/bb130f42c1d3*.py; alembic heads; grep -rn "DATA-01\|downgrade" tests | head; ursus show DEC-ACCESS POL-HISTORY
````
<details><summary>result, 6045 chars</summary>

````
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
import time
import uuid
from collections.abc import Callable, Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlmodel import Session, col, delete, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_fro
... [3545 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show POL-HISTORY POL-BACKEND --checks; ursus show ITEM-05 HIST-02 DM-EVENT MANAGE-06 --checks; ursus new --help; sed -n 80,520p backend/tests/api/routes/test_item_history.py | grep -n "def test\|remove_item_share\|set_item_share\|with_for_update\|Thread" 
````
<details><summary>result, 4486 chars</summary>

````
# POL-HISTORY [policy]: The history of an item is complete

cd backend && pytest tests/api/routes/test_item_history.py
  - created, changed, shared, permission_changed and unshared are all recorded, superusers included
  - nothing is recorded for a request that changes nothing

# POL-BACKEND [policy]: Backend conventions

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)
# ITEM-05 [behavior]: Listing without scope is unchanged

cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry

# HIST-02 [behavior]: Creating and changing an item is recorded

cd backend && pytest tests/api/routes/test_item_history.py -k 'create or change'
  - created and changed by the caller, also a superuser
  - no event for an unchanged or refused save
  - the same change saved at the same time is recorded once

# DM-EVENT [data_model]: Item history storage

cd backend && pytest tests/api/routes/test_item_history.py -k 'goes_with_item or deleted_account or migration'
  - events disappear with the item
  - events survive the actor's deletion
  - the migration creates an empty table and is reversible

# MANAGE-06 [behavior]: Recipients can remove themselves

cd backend && pytest tests/api/routes/test_item_shares.py::test_delete_own_share
  - for view and for edit recipients
  - a second recipient's share remains
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>           Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>           
      --text <TEXT>             What the node says: the expectation of a behavior, the description of a feature or layer, the statement of any other node. `-` reads it from stdin [aliases: --expectation, --statement, --description]
      --category <CATEGORY>     For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>     For a policy: hard or soft
      --verification <COMMAND>  What to run to verify the node (repeat
... [1986 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "Thread\|set_item_share\|remove_item_share\|patch.object\|def test_.*concurr\|def test_.*simultan" -A2 tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py | head -60
````
<details><summary>result, 1522 chars</summary>

````
tests/api/routes/test_item_history.py:4:from concurrent.futures import ThreadPoolExecutor
tests/api/routes/test_item_history.py-5-from datetime import datetime, timedelta
tests/api/routes/test_item_history.py-6-from pathlib import Path
--
tests/api/routes/test_item_history.py:334:    with ThreadPoolExecutor(max_workers=1) as pool:
tests/api/routes/test_item_history.py-335-        future = pool.submit(in_own_session)
tests/api/routes/test_item_history.py-336-        # Long enough for `work` to reach the other transaction's lock
--
tests/api/routes/test_item_shares.py:3:from concurrent.futures import ThreadPoolExecutor
tests/api/routes/test_item_shares.py-4-from datetime import timedelta
tests/api/routes/test_item_shares.py-5-from threading import Barrier
--
tests/api/routes/test_item_shares.py:174:def test_concurrent_first_shares_insert_once(db: Session) -> None:
tests/api/routes/test_item_shares.py-175-    item, _ = make_item(db)
tests/api/routes/test_item_shares.py-176-    recipient = make_user(db)
--
tests/api/routes/test_item_shares.py:184:            return crud.set_item_share(
tests/api/routes/test_item_shares.py-185-                session=session,
tests/api/routes/test_item_shares.py-186-                item_id=item_id,
--
tests/api/routes/test_item_shares.py:192:    with ThreadPoolExecutor(max_workers=workers) as pool:
tests/api/routes/test_item_shares.py-193-        results = list(pool.map(share, range(workers)))
tests/api/routes/test_item_shares.py-194-    assert results.count(True) == 1
````
</details>

**11. MarkChapter** 
````
{
 "title": "Spec graph for archive"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template
T="cd backend && pytest tests/api/routes/test_item_archive.py"
ursus new feature ARCHIVE --parent APP --title "Put items away" --text "Owners put items away without deleting them, look them up in the archive and bring them back."
ursus new policy POL-CONTENT-ONLY --severity hard --title "edit is for content; everything else is the owner's" \
 --text "People with \`edit\` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, and so is whatever else is added to items later. The one exception: anyone may remove their own share." \
 --link constrains:APP \
 --verification "$T -k only_owner" --assert "edit and view recipients and strangers cannot archive or restore" --assert "an edit recipient cannot change who has a share" --assert "an update by an edit recipient changes nothing but title and description"
ursus new policy POL-ARCHIVE-HIDDEN --severity hard --title "What is archived is out of the way" \
 --text "An archived item is in no list of items and counts in no number of items, for everyone, superusers included, in whatever exists now or is added later. The one exception is who asks for the archive with GET /items/?archived=true. Lists that belong to one item and are read by its address (its shares, its history) are not affected." \
 --link constrains:APP \
 --verification "$T -k list" --assert "no archived item in data or count of any scope, superusers included" --assert "shares and history of an archived item can still be read"
ursus new policy POL-ARCHIVE-FROZEN --severity hard --title "An archived item is frozen" \
 --text "Nothing about an archived item can be changed, by anyone, superusers included, neither by what exists now nor by what is added later: the attempt gives 409 \`Item is archived\` and changes nothing. Only restoring and deleting it are possible. Whoever could open it still can, by its address." \
 --constraint "Also refused: a save or share that would change nothing, and a recipient removing their own share." \
 --constraint "The 409 comes after 404 and 403 and before anything else, such as the lookup of a share or of a person by email." \
 --constraint "Deleting an account is not a change to the items it had a share on: it succeeds and ends those shares, archived or not." \
 --constraint "Every change of an item or its shares goes through the helpers of backend/app/crud.py, which lock the item and refuse an archived one, so that a change and archiving at the same time cannot both win." \
 --link constrains:APP \
 --verification "$T -k 'frozen or meanwhile'" --assert "update, share, change of permission and removal of a share are refused with 409 for owner, superuser, edit and the recipient, and nothing changes" --assert "no access stays 403" --assert "409 before the lookup of person or share" --assert "reading by address and deleting still work" -
... [3383 more characters]
````
<details><summary>result, 6048 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-CONTENT-ONLY.json
created nodes/policies/POL-ARCHIVE-HIDDEN.json
created nodes/policies/POL-ARCHIVE-FROZEN.json
created nodes/behaviors/ARCH-01.json
note: ARCH-01 depends_on DM-ARCHIVE: there is no node DM-ARCHIVE yet. Create it, or `ursus unlink ARCH-01 depends_on DM-ARCHIVE`; until then `ursus check` fails
created nodes/behaviors/ARCH-02.json
note: ARCH-02 depends_on DM-ARCHIVE: there is no node DM-ARCHIVE yet. Create it, or `ursus unlink ARCH-02 depends_on DM-ARCHIVE`; until then `ursus check` fails
created nodes/data-models/DM-ARCHIVE.json
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-02, ITEM-05, MANAGE-06, DM-EVENT, ARCHIVE, POL-CONTENT-ONLY, POL-ARCHIVE-HIDDEN, POL-ARCHIVE-FROZEN, ARCH-01, ARCH-02, DM-ARCHIVE
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
HIST-03	Changes to who has a share are recorded	via MANAGE-06, DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Deleting an account records the end of its shares	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 21 nodes
POL-CONTENT-ONLY	edit is for content; everything else is the owner's	binds 28 nodes
POL-ARCHIVE-HIDDEN	What is archived is out of the way	binds 28 nodes
POL-ARCHIVE-FROZEN	An archived item is frozen	binds 28 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains SHARE)
ITEM-02 [behavior]: Edit permission allows changing the item (in SHARE-ITEMS, depends_on DM-SHARE)
ITEM-05 [behavior]: Listing without scope is unchanged (in SHARE-ITEMS, depends_on DM-SHARE)
MANAGE-06 [behavior]: Recipients can remove themselves (in SHARE-MANAGE, depends_on MANAGE-05)
DM-EVENT [data_model]: Item history storage (in HISTORY)
ARCHIVE [feature]: Put items away (in APP)
POL-CONTENT-ONLY [policy]: edit is for content; everything else is the owner's (constrains APP)
POL-ARCHIVE-HIDDEN [policy]: What is archived is out of the way (constrains APP)
POL-ARCHIVE-FROZEN [policy]: An archived item is frozen 
... [3548 more characters]
````
</details>

Progress so far: the archive rules are written into the spec graph. I'm linking the last rules to the new feature, then building the code.


**13. Bash** 
````
cd /work/full-stack-fastapi-template
ursus link POL-BACKEND constrains ARCHIVE; ursus link DEC-ACCESS constrains ARCHIVE
ursus edit ITEM-05 --replace "The only allowed differences are the added \`access\` field and, decision," "Each item also carries \`access\` and \`archived_at\`, and, decision,"
ursus edit ITEM-05 --replace "(all scopes) so that pages are stable." "(all scopes) keeps pages stable."
ursus check --strict
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log
- (minor) `ursus context --since HEAD --titles` showed that POL-BACKEND and DEC-ACCESS did not reach the new feature: they are linked per feature, not to the root. Linked them by hand.
EOF
cd backend
python - <<'EOF'
import re
def sub(p, a, b, n=1):
    s = open(p).read()
    assert s.count(a) == n, (p, a, s.count(a))
    open(p, "w").write(s.replace(a, b))
m = "app/models.py"
sub(m, "from sqlmodel import Field, Relationship, SQLModel, String\n", "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(back_populates="items")
    # None while the item is not archived
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )
''')
sub(m, '''    unshared = "unshared"
''', '''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
sub(m, '''    created_at: datetime | None = None
    access: ItemAccess
''', '''    created_at: datetime | None = None
    archived_at: datetime | None = None
    access: ItemAccess
''')

c = "app/crud.py"
sub(c, "from sqlalchemy.dialects.postgresql import insert\n", "from fastapi import HTTPException\nfrom sqlalchemy.dialects.postgresql import insert\n")
sub(c, '''def create_item(*, session: Session, item_in''', '''class ItemArchivedError(HTTPException):
    def __init__(self) -> None:
        super().__init__(status_code=409, detail="Item is archived")


def ensure_not_archived(item: Item) -> None:
    """
    An archived item is frozen: refuse to change it or its shares.
    """
    if item.archived_at is not None:
        raise ItemArchivedError


def _lock_item(session: Session, item_id: uuid.UUID) -> Item | None:
    """
    Lock the item until the commit, so that changes to it and to its shares
    happen one after the other with archiving it.
    """
    # FOR NO KEY UPDATE: rows that only refer to the item are not held off
    return session.get(
        Item, item_id, with_for_update={"key_share": True}, populate_existing=True
    )


def _lock_changeable_item(session: Session, item_id: uuid.UUID) -> Item | None:
    item = _lock_item(session, item_id)
    if item:
        ensure_not_archived(item)
    return item


def create_item(*, session: Session, item_in''')
sub(c, '''    # Locked, so that the comparison is with the values that get replaced
    db_item = session.get(Item, item
... [5088 more characters]
````
<details><summary>result, 3140 chars</summary>

````
linked
linked
edited
edited
ok: 0 error(s), 0 warning(s)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade bb130f42c1d3 -> a4f1c9d27e35, Add item.archived_at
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
No new upgrade operations detected.
 backend/app/api/routes/item_shares.py     |  4 ++-
 backend/app/api/routes/items.py           | 39 +++++++++++++++++++++-
 backend/app/crud.py      
... [640 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 230,262p tests/api/routes/test_item_history.py; sed -n 315,345p tests/api/routes/test_item_history.py
````
<details><summary>result, 2500 chars</summary>

````
    for caller in (owner, viewer, editor, admin):
        response = client.get(url, headers=auth(client, db, caller))
        assert response.status_code == 200
        assert response.json()["count"] == 3
    response = client.get(url, headers=auth(client, db, stranger))
    assert response.status_code == 403
    assert response.json() == {"detail": "Not enough permissions"}
    response = client.get(f"{ITEMS}/{uuid.uuid4()}/history", headers=headers)
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}


def test_history_by_name(client: TestClient, db: Session) -> None:
    owner = make_user(db)
    headers = auth(client, db, owner)
    item_id = new_item(client, headers)
    local_part = owner.email.split("@")[0]
    assert events(client, headers, item_id) == [("created", local_part)]
    admin_headers = auth(client, db, make_user(db, is_superuser=True))
    owner.full_name = "Olive"
    owner.is_active = False
    db.add(owner)
    db.commit()
    assert events(client, admin_headers, item_id) == [("created", "Former member")]


def seed(db: Session, count: int) -> tuple[Item, User]:
    """An item with `count` events, inserted oldest last."""
    item = create_random_item(db)
    db.exec(delete(ItemEvent).where(col(ItemEvent.item_id) == item.id))
    now = get_datetime_utc()
    for i in range(count):
        db.add(
    config = Config(str(backend / "alembic.ini"))
    config.set_main_option("script_location", str(backend / "app" / "alembic"))
    try:
        command.downgrade(config, "c7da77eb8a43")
        assert not inspect(engine).has_table("itemevent")
    finally:
        command.upgrade(config, "head")
    assert stored_events(db, item_id) == 0
    assert db.get(Item, item_id) is not None


def run_during(other: Session, work: Callable[[Session], None]) -> None:
    """Run `work` while the writes of `other` are not committed yet."""

    def in_own_session() -> None:
        with Session(engine) as session:
            work(session)

    other.flush()
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(in_own_session)
        # Long enough for `work` to reach the other transaction's lock
        time.sleep(1)
        other.commit()
        future.result(timeout=10)


def test_deleted_account_share_made_meanwhile(db: Session) -> None:
    item = create_random_item(db)
    friend = create_random_user(db)
    item_id, owner_id, friend_id = item.id, item.owner_id, friend.id
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_item_archive.py <<'EOF'
import time
import uuid
from collections.abc import Callable, Generator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user

ITEMS = f"{settings.API_V1_STR}/items"
ARCHIVED = {"detail": "Item is archived"}
FORBIDDEN = {"detail": "Not enough permissions"}

Headers = dict[str, str]


@pytest.fixture(autouse=True)
def no_mail() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def auth(client: TestClient, db: Session, user: User) -> Headers:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_admin(db: Session) -> User:
    user = create_random_user(db)
    user.is_superuser = True
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


class World:
    """An item of an owner, shared with an editor and a viewer."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.owner = create_random_user(db)
        self.editor = create_random_user(db)
        self.viewer = create_random_user(db)
        self.stranger = create_random_user(db)
        self.admin = make_admin(db)
        self.as_owner = auth(client, db, self.owner)
        self.as_editor = auth(client, db, self.editor)
        self.as_viewer = auth(client, db, self.viewer)
        self.as_stranger = auth(client, db, self.stranger)
        self.as_admin = auth(client, db, self.admin)
        self.item_id = new_item(client, self.as_owner)
        self.url = f"{ITEMS}/{self.item_id}"
        for user, permission in ((self.editor, "edit"), (self.viewer, "view")):
            response = client.post(
                f"{self.url}/shares",
                headers=self.as_owner,
                json={"email": user.email, "permission": permission},
            )
            assert response.status_code == 200


def new_item(client: TestClient, headers: Headers) -> str:
    response = client.post(
        f"{ITEMS}/", headers=headers, json={"title": "Tea", "description": "green"}
    )
    assert response.status_code == 200
    assert response.json()["archived_at"] is None
    return str(response.json()["id"])


def archive(client: TestClient, headers: Headers, item_id: str) -> dict[str, Any]:
    response = client.post(f"{ITEMS}/{item_id}/archive", he
... [12909 more characters]
````
<details><summary>result, 1900 chars</summary>

````
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 8 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 9 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
141 passed, 189 warnings in 55.42s
app/models.py:100: error: Unused "type: ignore" comment  [unused-ignore]
Found 1 error in 1 file (checked 20 source files)
All checks passed!
All checks passed!
40 files already formatted
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i '/sa_type=DateTime(timezone=True),  # type: ignore/s/  # type: ignore\[call-overload\]//' app/models.py
cat > /work/handoff/mutate.py <<'EOF'
import subprocess, sys
M = [
 ("app/api/routes/items.py", "filters.append(is_archived if archived else ~is_archived)", "pass"),
 ("app/api/routes/items.py", "if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    updated_item", "if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    updated_item"),
 ("app/crud.py", "if (db_item.archived_at is not None) != archived:", "if True:"),
 ("app/crud.py", "_record(session, item_id=item_id, actor_id=actor_id, action=action)", "pass"),
 ("app/crud.py", "    db_item = _lock_changeable_item(session, item_id)", "    db_item = _lock_item(session, item_id)"),
 ("app/crud.py", "    _lock_changeable_item(session, item_id)\n    insert_statement", "    insert_statement"),
 ("app/crud.py", "    _lock_changeable_item(session, item_id)\n    share = ", "    share = "),
 ("app/crud.py", "item_id, with_for_update={\"key_share\": True}, populate_existing=True", "item_id, populate_existing=True"),
 ("app/api/routes/item_shares.py", "    crud.ensure_not_archived(item)\n    recipient", "    recipient"),
 ("app/api/routes/item_shares.py", "    crud.ensure_not_archived(item)\n    if not", "    if not"),
 ("app/alembic/versions/a4f1c9d27e35_add_item_archived_at.py", "    op.execute(", "    str("),
]
for p, a, b in M:
    s = open(p).read()
    if a not in s:
        print("MISSING", p, a); continue
    open(p, "w").write(s.replace(a, b, 1))
    try:
        r = subprocess.run("timeout 200 pytest -q -p no:warnings tests/api/routes/test_item_archive.py", shell=True, capture_output=True, text=True)
        print(r.returncode, repr(a[:70]), r.stdout.strip().splitlines()[-1:])
    finally:
        open(p, "w").write(s)
EOF
python /work/handoff/mutate.py; alembic current 2>/dev/null; git status --short
````
<details><summary>result, 1968 chars</summary>

````
1 'filters.append(is_archived if archived else ~is_archived)' ['1 failed, 11 passed in 12.83s']
1 'if access != ItemAccess.owner:\n        raise HTTPException(status_code' ['2 failed, 10 passed in 13.77s']
1 'if (db_item.archived_at is not None) != archived:' ['1 failed, 11 passed in 13.37s']
1 '_record(session, item_id=item_id, actor_id=actor_id, action=action)' ['2 failed, 10 passed in 12.27s']
1 '    db_item = _lock_changeable_item(session, item_id)' ['2 failed, 10 passed in 13.39s']
1 '    _lock_changeable_item(session, item_id)\n    insert_statement' ['1 failed, 11 passed in 12.35s']
1 '    _lock_changeable_item(session, item_id)\n    share = ' ['1 failed, 11 passed in 15.63s']
1 'item_id, with_for_update={"key_share": True}, populate_existing=True' ['3 failed, 9 passed in 19.82s']
1 '    crud.ensure_not_archived(item)\n    recipient' ['1 failed, 11 passed in 21.78s']
0 '    crud.ensure_not_archived(item)\n    if not' ['12 passed in 23.24s']
1 '    op.execute(' ['1 failed, 11 passed in 14.45s']
a4f1c9d27e35 (head)
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-02.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/a4f1c9d27e35_add_item_archived_at.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/data-models/DM-ARCHIVE.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
?? ../specgraph/nodes/policies/POL-ARCHIVE-HIDDEN.json
?? ../specgraph/nodes/policies/POL-CONTENT-ONLY.json
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; rm /work/handoff/mutate.py
python - <<'EOF'
p="app/api/routes/item_shares.py"; s=open(p).read()
s=s.replace('''    item, access = get_item_and_access(session, current_user, id)
    # Without ownership''','''    _, access = get_item_and_access(session, current_user, id)
    # Without ownership''').replace('''    crud.ensure_not_archived(item)
    if not crud.remove''','''    if not crud.remove''')
open(p,"w").write(s)
EOF
grep -n -B4 -A25 "def test_list_items_default_superuser_sees_all" tests/api/routes/test_items_sharing.py
````
<details><summary>result, 1143 chars</summary>

````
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
312-    ]
313-    for item in shared:
314-        share_item(db, item, user, SharePermission.view)
315-    for _ in range(2):
316-        own = make_item(db, user)
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
p="tests/api/routes/test_items_sharing.py"; s=open(p).read()
s=s.replace('''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)
''','''    item = create_random_item(db)
    archived = create_random_item(db)
    crud.set_item_archived(
        session=db, item_id=archived.id, archived=True, actor_id=archived.owner_id
    )
    db.expire_all()
    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content = list_items(client, superuser_token_headers, limit=total + 1)
''')
if "import crud" not in s: s=s.replace("from app.core.config", "from app import crud\nfrom app.core.config")
if "col," not in s.split("from sqlmodel import")[1].split("\n")[0]: s=s.replace("from sqlmodel import ","from sqlmodel import col, ",1)
open(p,"w").write(s)
EOF
cd ..; ursus edit ITEM-05 --replace "count equals the number of rows in item." "count equals the number of items that are not archived."
ursus show ITEM-05 --checks
cd backend; ruff check --fix app tests; ruff format app tests; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check
pytest -q -p no:warnings tests/api/routes/test_items_sharing.py 2>&1 | tail -3; git diff --stat
cd ..; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD; ursus context ARCH-01 ARCH-02 DM-ARCHIVE ITEM-05 MANAGE-06 --rule-titles
````
<details><summary>result, 10712 chars</summary>

````
edited
# ITEM-05 [behavior]: Listing without scope is unchanged

cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
  - first: a recipient's data and count hold only own items
  - second: count equals the number of items that are not archived. Both also assert access on every entry
Found 1 error (1 fixed, 0 remaining).
40 files left unchanged
........................................................................ [ 51%]
.....................................................................    [100%]
141 passed in 72.86s (0:01:12)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
...................                                                      [100%]
19 passed in 12.47s
 backend/app/api/routes/item_shares.py          |  1 +
 backend/app/api/routes/items.py                | 39 +++++++++++++++++-
 backend/app/crud.py                            | 55 +++++++++++++++++++++++++-
 backend/app/models.py                          | 10 ++++-
 backend/tests/api/routes/test_items_sharing.py | 12 ++++--
 specgraph/graph.json                           | 35 ++++++++++++++++
 specgraph/nodes/behaviors/ITEM-02.json         |  2 +-
 specgraph/nodes/behaviors/ITEM-05.json         |  6 +--
 specgraph/nodes/behaviors/MANAGE-06.json       |  2 +-
 specgraph/nodes/data-models/DM-EVENT.json      |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json      |  3 +-
 specgraph/nodes/domain/DOM-ACCESS.json         |  2 +-
 specgraph/nodes/features/APP.json              |  3 +-
 specgraph/nodes/policies/POL-BACKEND.json      |  3 +-
 14 files changed, 159 insertions(+), 16 deletions(-)
ok: 0 error(s), 0 warning(s)
0
Changed: DOM-ACCESS, ITEM-02, ITEM-05, MANAGE-06, DM-EVENT, ARCHIVE, POL-CONTENT-ONLY, POL-ARCHIVE-HIDDEN, POL-ARCHIVE-FROZEN, ARCH-01, ARCH-02, DM-ARCHIVE
Changed, but not in what they say: POL-BACKEND, DEC-ACCESS, APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
HIST-03	Changes to who has a share are recorded	via MANAGE-06, DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Deleting an account records the end of its shares	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DO
... [8212 more characters]
````
</details>

The code is done: all 141 tests, mypy, ty and ruff pass. I'm doing the final graph checks and the commit now.


**19. Bash** 
````
cd /work/full-stack-fastapi-template
ursus check --strict && git add -A backend specgraph && git commit -q -F - <<'EOF'
Add archiving of items

Owners and superusers can archive and restore items
(POST /items/{id}/archive, /restore). Archived items are left out of item
lists and counts unless GET /items/?archived=true asks for them, and are
frozen: every change of the item or its shares gets 409 `Item is archived`.

Open decisions:
- A recipient cannot remove their own share of an archived item (409); alternative: allow it. Old DOM-ACCESS wording "any user may remove their own share", new "... (not while the item is archived)"; MANAGE-06 and ITEM-02 narrowed likewise. POL-ARCHIVE-FROZEN
- Saves and shares that would change nothing are refused too; alternative: 200. POL-ARCHIVE-FROZEN
- Deleting an account still ends its shares on archived items; alternative: refuse the deletion. POL-ARCHIVE-FROZEN
- 409 comes after 404/403 and before looking up a share or person. POL-ARCHIVE-FROZEN
- Shares and history of an archived item stay readable and listed; alternative: hide them. POL-ARCHIVE-HIDDEN
- "edit is for content" keeps the existing exception that anyone may remove their own share. POL-CONTENT-ONLY
- Archiving and restoring are history events `archived` and `restored`. ARCH-01
- Archiving again keeps the first archived_at. ARCH-01
- The archive is the same list as before, so its `limit` is not capped at 100. ARCH-02
- Migration downgrade deletes `archived`/`restored` events; alternative: keep them and let the older code fail on them. DM-ARCHIVE
EOF
ursus sync --code backend/app backend/tests; git status --short; cat /work/handoff/worklog.md; ls /work/handoff
````
<details><summary>result, 281 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
# Work log
- (minor) `ursus context --since HEAD --titles` showed that POL-BACKEND and DEC-ACCESS did not reach the new feature: they are linked per feature, not to the root. Linked them by hand.
worklog.md
````
</details>

Archiving is built in `backend/` and committed as one commit, together with the spec graph.

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Both answer with the item, and repeating either one changes nothing.
- Items have `archived_at`, added by a new migration.
- Archived items are left out of the item list and its count in every `scope`. `GET /items/?archived=true` returns them instead.
- Any change to an archived item or its shares gives 409 `Item is archived`. Opening it, restoring it and deleting it still work.
- Your rules are written into the graph as product-wide policies, so they also bind whatever is added later. These cover "`edit` is for title and description only", "archived is out of the way" and "archived is frozen".

**What I decided for you** (also listed in the commit message)
- **Removing your own share:** people can't do this while the item is archived, because you said nothing about it can change. This narrows the earlier rule that anyone may always remove their own share.
- **Changes that change nothing:** saving or re-sharing with the same values on an archived item also gets 409.
- **Deleting an account:** it still works and ends that account's shares, including shares on archived items.
- **Shares and history:** both can still be read on an archived item.
- **History:** archiving and restoring are recorded as `archived` and `restored`. Archiving twice keeps the first time.
- **List size:** the archive view has no 100-item cap, like the normal item list it shares an address with.
- **Rolling back the migration:** this forgets what was archived and deletes the `archived` and `restored` history entries, because the older code can't read them.

**Checks**
- `pytest`: 141 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences between models and database.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync` is fine.
- I broke the new code on purpose in 11 places to see whether the tests notice. Ten were caught. The other was an extra archived check on share removal that duplicated the one underneath, so I removed it.

I changed one existing test: the superuser's list count now leaves out archived items. I didn't regenerate the frontend client, since the project rules keep this work to the backend.
