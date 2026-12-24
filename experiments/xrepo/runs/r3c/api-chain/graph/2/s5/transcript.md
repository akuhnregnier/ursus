# 2 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status; ls; ls specgraph specgraph/* .claude/skills backend /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13934 chars</summary>

````
2825bb9 Add assignee and due date to items, a task list and time zones
9a3c9c4 Add comments on items and a setting to switch mails off
b4a019e Add archiving of items
e030e6a Add item history, hide others' email addresses
24a5362 Initial commit
On branch main
nothing to commit, working tree clean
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
specgraph/graph.json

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
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`):
... [11434 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 13518 chars</summary>

````
# Nodes

APP [feature]: Items app backend API
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Migration adds archived_at and is reversible
    ARCH-02 [behavior]: Archive and restore an item
    ARCH-03 [behavior]: Ask for the archive
    DM-ARCHIVE [data_model]: Item.archived_at
  COMMENTS [feature]: Comments on items
    CMT-01 [behavior]: Migration adds comments and the mail setting
    CMT-02 [behavior]: List an item's comments
    CMT-03 [behavior]: Add a comment
    CMT-04 [behavior]: Remove a comment
    CMT-05 [behavior]: A comment emails the owner and earlier commenters
    DEC-COMMENT-ACCESS [decision]: Comment routes decide from membership, not from item access
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Migration adds the history table, empty, and is reversible
    HIST-02 [behavior]: Read an item's history
    HIST-03 [behavior]: Creating and changing an item is recorded
    HIST-04 [behavior]: Sharing and unsharing are recorded
    HIST-05 [behavior]: Deleting an account records the shares it ends
  NOTIFY [feature]: Mail settings
    NOTIFY-01 [behavior]: People switch their mails off and on
    NOTIFY-02 [behavior]: The test mail respects the setting
  PEOPLE [feature]: How people are named to each other
    NAME-01 [behavior]: User endpoints hide other people's addresses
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
      ITEM-05 [behavior]: Listing without scope lists one's own items
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]: A mail problem never fails sharing
    SHARE-MANAGE [feature]: Share management endpoints
      MANAGE-01 [beh
... [11018 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; find app tests scripts -name '*.py' -not -path '*__pycache__*' | xargs wc -l; cat pyproject.toml; ls scripts; ls ../hooks ../scripts; cat ../.pre-commit-config.yaml
````
<details><summary>result, 6943 chars</summary>

````
   557 app/crud.py
    57 app/api/deps.py
   123 app/api/routes/login.py
   242 app/api/routes/users.py
   160 app/api/routes/item_shares.py
    40 app/api/routes/utils.py
     0 app/api/routes/__init__.py
    52 app/api/routes/tasks.py
   158 app/api/routes/item_comments.py
   262 app/api/routes/items.py
    39 app/api/routes/private.py
    26 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    44 app/alembic/versions/fc86abd1b9e1_add_itemcomment_table_and_user_email_.py
    31 app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
    37 app/alembic/versions/ab145ca76d7c_add_item_assignee_and_due_date_and_user_.py
    37 app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    54 app/alembic/versions/e2412789c190_initialize_models.py
    42 app/alembic/versions/79653d14f8fa_add_itemevent_table.py
    29 app/alembic/versions/7fafc0d648fd_add_archived_at_to_item.py
    69 app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    34 app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
    90 app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    86 app/alembic/env.py
    36 app/main.py
   189 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   333 app/models.py
   584 tests/api/routes/test_tasks.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   380 tests/api/routes/test_item_archive.py
   513 tests/api/routes/test_item_shares.py
   521 tests/api/routes/test_users.py
   480 tests/api/routes/test_item_comments.py
   176 tests/api/routes/test_notifications.py
   374 tests/api/routes/test_item_history.py
    86 tests/api/routes/test_names.py
     0 tests/api/routes/__init__.py
   388 tests/api/routes/test_items_sharing.py
   164 tests/api/routes/test_items.py
     0 tests/api/__init__.py
    51 tests/scripts/test_migration_comments.py
     0 tests/scripts/__init__.py
    63 tests/scripts/test_migration_tasks.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    64 tests/utils/comment.py
    16 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  7334 total
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
dependencies = [
    "fastapi[standard]>=0.141.1,<1.0.0",
    "python-multipart
... [4443 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/crud.py app/models.py
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/9fd08484-ab76-4bb7-ab70-f75cd9d9283f/tool-results/biqg9hs17.txt

Preview (first 2KB):
import logging
import uuid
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
    ItemUpdate,
    Message,
    User,
)
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    return crud.to_items_public(
        session=session, items=[item], accesses={item.id: access}
    )[0]


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Tell somebody they are in charge. Runs in the background and never raises.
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

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you. `archived`: the
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_comments.py app/api/routes/item_shares.py app/api/routes/tasks.py app/api/deps.py app/api/main.py app/utils.py; ls app/email-templates/*; cat app/email-templates/src/*share* app/email-templates/src/*assign*
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
)
from app.utils import generate_item_comment_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_as_member(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess]:
    """
    The item, if its comments are the caller's business (superuser or not).
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_member_access(session=session, user=current_user, item=item)
    if not access:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, access


def to_public(
    comment: ItemComment, author: User | None, viewer: User
) -> ItemCommentPublic:
    return ItemCommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=crud.display_name(author),
        created_at=comment.created_at,
        mine=comment.author_id == viewer.id,
    )


def send_item_comment_emails(
    *, emails_to: list[str], item_title: str, commented_by: str
) -> None:
    """
    Tell people about a comment. Runs in the background and never raises.
    """
    for email_to in emails_to:
        try:
            email_data = generate_item_comment_email(
                email_to=email_to, item_title=item_title, commented_by=commented_by
            )
            send_email(
                email_to=email_to,
                subject=email_data.subject,
                html_content=email_data.html_content,
            )
        except Exception:
            logger.exception("Could not send an item comment email")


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
    get_item_as_member(session, current_user,
... [7540 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-07 TASK-02 TASK-03 TASK-04 TASK-05 MANAGE-01 MANAGE-03 CMT-02 HIST-02 HIST-03 > /tmp/ctx.txt; wc -c /tmp/ctx.txt
````
<details><summary>result, 18 chars</summary>

````
23133 /tmp/ctx.txt
````
</details>

**7. Read** 
````
{
 "file_path": "/tmp/ctx.txt"
}
````
<details><summary>result, 23945 chars</summary>

````
1	# ITEM-07 [behavior]: scope=all lists own and shared items together
2	
3	When GET /items/?scope=all is called, `data` holds the caller's own items and those shared with them, each once, in one newest-first order across both, and `count` is the number of all of them regardless of skip and limit.
4	- `scope` is the same parameter as in ITEM-06. Decision: for superusers `all` is own plus shared with them, NOT every item in the system (that remains the no-scope listing).
5	- Filter with OR / EXISTS (not a join that can multiply rows) and use the same filter for count and page.
6	
7	Rules: the shared ones, DEC-ACCESS
8	In: SHARE-ITEMS
9	Depends on: DM-SHARE
10	
11	# TASK-02 [behavior]: Set who is responsible for an item and by when
12	
13	POST /items/ and PUT /items/{id} take assignee_id and due_on (a date); both are null at first, null clears them and leaving them out keeps them. Every returned item has assignee_id, assignee_name and due_on.
14	- An item can be assigned to its owner or to somebody who has it shared with edit. Anyone else (view share, no share, unknown id, a superuser who is neither) is 400 `Assignee must be the owner or someone with edit access`, and nothing of the request is saved. Creating an item, that is only the caller.
15	- Only owner access (owner and superusers) may change assignee_id or due_on (DOM-ACCESS): an edit share that sends a different value gets 403 and nothing is saved, title and description included. Decision: sending the stored value unchanged is no change and is accepted, so that a client may send an item back whole.
16	- Order: 403, then 409 for an archived item, then 400. Eligibility is checked only when the assignee changes, under the item's lock, with the assignee's account row locked FOR KEY SHARE so that it cannot be deleted meanwhile.
17	- Decision: a deactivated account that is the owner or has an edit share can be assigned: deactivation takes no access away. It is named `Former member` and gets no mail.
18	- A change of either field is part of the one `changed` event of the save (HIST-03).
19	
20	Rules: the shared ones, DEC-MAIL
21	In: TASKS
22	Depends on: DM-TASK
23	
24	# TASK-03 [behavior]: An assignee who loses access is unassigned
25	
26	When the assignee loses edit access to an item (the share is removed by the owner, a superuser or themselves, its permission becomes view, or their account is deleted), the item is assigned to nobody, with an `unassigned` event by the person who did it.
27	- due_on stays. T
... [21445 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py
````
<details><summary>result, 18030 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update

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
    SharePermission,
    User,
    UserCreate,
    UserPublic,
    UserUpdate,
    get_datetime_utc,
)

FORMER_MEMBER = "Former member"


def display_name(user: User | None) -> str:
    """
    How a person is named to others. `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return FORMER_MEMBER
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def to_user_public(
    user: User, *, viewer: User | None, sent_email: str | None = None
) -> UserPublic:
    """
    The account as `viewer` may see it: the email address only if it is their
    own, or the one they sent in this very request (`sent_email`).
    """
    is_own = viewer is not None and viewer.id == user.id
    visible = is_own or sent_email == user.email
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if visible else None,
            "name": display_name(user),
        },
    )


def add_item_event(
    *,
    session: Session,
    item_id: uuid.UUID,
    actor_id: uuid.UUID | None,
    action: ItemAction,
) -> None:
    """
    Record what somebody did. Does not commit: the event belongs to the same
    transaction as the change it describes.
    """
    session.add(ItemEvent(item_id=item_id, actor_id=actor_id, action=action))


class ItemArchivedError(HTTPException):
    """
    Somebody tried to change an archived item.
    """

    def __init__(self) -> None:
        super().__init__(status_code=409, detail="Item is archived")


def check_not_archived(item: Item) -> None:
    if item.archived_at is not None:
        raise ItemArchivedError


def lock_item(*, session: Session, item_id: uuid.UUID) -> Item:
    """
    Lock the item's row until the transaction ends and reread it.
    """
    # NO KEY UPDATE lets rows that refer to the item (events) still be written
    item = session.get(
        Item, item_id, with_for_update={"key_share": True}, popula
... [15530 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py
````
<details><summary>result, 8783 chars</summary>

````
import logging
import uuid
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
    ItemUpdate,
    Message,
    User,
)
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    return crud.to_items_public(
        session=session, items=[item], accesses={item.id: access}
    )[0]


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Tell somebody they are in charge. Runs in the background and never raises.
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

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you. `archived`: the
    archived items of that selection instead of the others.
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
    archived_at = col(Item.ar
... [6283 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py
````
<details><summary>result, 9709 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# IANA names; `localtime` and `Factory` only mean something to the host
TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})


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
        # Only runs for a value that was sent: leaving it out is fine
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Only runs for a value that was sent: leaving it out is fine
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(defau
... [7209 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/tasks.py app/api/deps.py app/api/main.py app/email-templates/item_assigned.html; head -60 app/utils.py
````
<details><summary>result, 17145 chars</summary>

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
    # Before the recipient is looked at; set_item_share checks again under lock
    crud.check_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the o
... [14645 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,140p tests/api/routes/test_tasks.py; cat tests/utils/*.py tests/conftest.py; cat ../.gitignore .gitignore; ls -a ..
````
<details><summary>result, 11064 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemCreate,
    ItemEvent,
    ItemUpdate,
    SharePermission,
    User,
)
from tests.utils.comment import Person, SharedItem, create_person, create_shared_item

API = settings.API_V1_STR
SENTENCE = "You can switch these mails off in your settings."
REFUSED = {"detail": "Assignee must be the owner or someone with edit access"}
FORBIDDEN = {"detail": "Not enough permissions"}


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "localhost"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


@pytest.fixture
def shared(client: TestClient, db: Session) -> SharedItem:
    return create_shared_item(client, db)


def put(client: TestClient, url: str, person: Person, **body: Any) -> Any:
    return client.put(url, headers=person.headers, json=body)


def assign(
    client: TestClient, shared: SharedItem, assignee: Person, **body: Any
) -> None:
    r = put(client, shared.url, shared.owner, assignee_id=str(assignee.user.id), **body)
    assert r.status_code == 200, r.text


def stored(db: Session, item_id: uuid.UUID) -> Item:
    db.expire_all()
    return db.get_one(Item, item_id)


def events(db: Session, item_id: uuid.UUID) -> list[tuple[str, uuid.UUID | None]]:
    db.expire_all()
    statement = select(ItemEvent).where(ItemEvent.item_id == item_id)
    return [(str(e.action), e.actor_id) for e in db.exec(statement).all()]


def count_of(db: Session, item_id: uuid.UUID, action: str) -> int:
    return sum(a == action for a, _ in events(db, item_id))


def set_user(db: Session, person: Person, **values: Any) -> None:
    user = db.get_one(User, person.user.id)
    user.sqlmodel_update(values)
    db.add(user)
    db.commit()


def tasks(client: TestClient, person: Person, query: str = "") -> Any:
    r = client.get(f"{API}/tasks/{query}", headers=person.headers)
    assert r.status_c
... [8564 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; ls . emails theme components 2>/dev/null; cat package.json emails/item_assigned.tsx emails/item_shared.tsx; which bun node; ls ../../node_modules | grep -i email; cd ../..; sed -n 1,80p backend/tests/api/routes/test_notifications.py; python -c "import json;d=json.load(open('specgraph/graph.json'));print(json.dumps(d,indent=1)[:2000])"; cat specgraph/nodes/behaviors/TASK-05.json specgraph/nodes/behaviors/TASK-04.json
````
<details><summary>result, 11754 chars</summary>

````
.:
biome.json
emails
package.json
tsconfig.json
ui

emails:
item_assigned.tsx
item_comment.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/email-templates"
  },
  "dependencies": {
    "@react-email/components": "1.0.12",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-email": "6.11.16"
  },
  "devDependencies": {
    "@biomejs/biome": "^2.6.9",
    "@react-email/ui": "6.11.16",
    "@types/react": "^19.3.3",
    "@types/react-dom": "^19.3.0"
  }
}
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemAssignedProps = {
  project_name: string
  item_title: string
  due_on: string
  link: string
}

export default function ItemAssigned({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  due_on = "{{ due_on }}",
  link = "{{ link }}",
}: ItemAssignedProps) {
  return (
    <Layout
      title={`${project_name} - Item assigned to you`}
      preview={`An item on ${project_name} is assigned to you`}
      project_name={project_name}
      can_switch_off
    >
      <Heading>An item is assigned to you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now responsible for an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Due on" value={due_on} />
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
import { Text } from "@react-email/components"
import { LinkButton } from "
... [9254 more characters]
````
</details>

I'm writing the spec nodes for the three features next; first I'm checking how the mail library reports failures, since that decides what `sent` can count.


**14. Bash** 
````
cd /work/full-stack-fastapi-template; D=$(python -c "import emails,os;print(os.path.dirname(emails.__file__))"); cat $D/backend/smtp/backend.py; grep -n "def send\b" -A40 $D/message.py; grep -rn send_email backend/tests | grep -v "patch\|def \|mock\|assert" | head; grep EMAIL -i .env | sed 's/PASSWORD=.*/PASSWORD=/'; ursus new --help | tail -40; ursus context DEC-MAIL --checks | head -30
````
<details><summary>result, 9381 chars</summary>

````
from __future__ import annotations

import logging
import smtplib
from collections.abc import Callable
from functools import wraps
from types import TracebackType
from typing import Any

from ..response import SMTPResponse
from .client import SMTPClientWithResponse, SMTPClientWithResponse_SSL
from ...utils import DNS_NAME
from .exceptions import SMTPConnectNetworkError


__all__ = ['SMTPBackend']

logger = logging.getLogger(__name__)


class SMTPBackend:

    """
    SMTPBackend manages a smtp connection.
    """

    DEFAULT_SOCKET_TIMEOUT = 5

    connection_cls = SMTPClientWithResponse
    connection_ssl_cls = SMTPClientWithResponse_SSL
    response_cls = SMTPResponse

    def __init__(self, ssl: bool = False, fail_silently: bool = True,
                 mail_options: list[str] | None = None, **kwargs: Any) -> None:

        self.smtp_cls = self.connection_ssl_cls if ssl else self.connection_cls

        self.ssl = ssl
        self.tls = kwargs.get('tls')
        if self.ssl and self.tls:
            raise ValueError(
                "ssl/tls are mutually exclusive, so only set "
                "one of those settings to True.")

        kwargs.setdefault('timeout', self.DEFAULT_SOCKET_TIMEOUT)
        kwargs.setdefault('local_hostname', DNS_NAME.get_fqdn())
        kwargs['port'] = int(kwargs.get('port', 0))  # Issue #85

        self.smtp_cls_kwargs = kwargs

        self.host: str | None = kwargs.get('host')
        self.port: int = kwargs['port']  # always set as int two lines above
        self.fail_silently = fail_silently
        self.mail_options = mail_options or []

        self._client: SMTPClientWithResponse | None = None

    def get_client(self) -> SMTPClientWithResponse:
        if self._client is None:
            self._client = self.smtp_cls(parent=self, **self.smtp_cls_kwargs)
        return self._client

    def close(self) -> None:

        """
        Closes the connection to the email server.
        """

        if self._client:
            try:
                self._client.quit()
            except Exception:
                    if self.fail_silently:
                        return
                    raise
            finally:
                self._client = None

    def make_response(self, exception: Exception | None = None) -> SMTPResponse:
        return self.response_cls(backend=self, exception=exception)

    def retry_on_disconnect(self, func: Callable[..., SMTPResponse | None]) -> Callable[..., SMTPResponse | None]:
     
... [6881 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat decisions/DEC-MAIL.json decisions/DEC-ACCESS.json decisions/DEC-COMMENT-ACCESS.json data-models/DM-EVENT.json domain/DOM-HISTORY.json features/TASKS.json
````
<details><summary>result, 7559 chars</summary>

````
{
  "id": "DEC-MAIL",
  "type": "decision",
  "title": "Notification mails are sent in the background and may fail silently",
  "category": "pattern",
  "statement": "Notification mails (share, comment, assignment): after the change is committed, the route that made it schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. Each route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`, `app.api.routes.item_comments.send_email` or `app.api.routes.items.send_email`. Tests of sharing, commenting and assigning must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share",
      "cwd": "backend"
    }
  ],
  "metadata": {
    "rationale": "A slow or broken mail server must not delay or fail sharing; send_email asserts configuration and rendering can raise, so both are guarded.",
    "rejected_alternatives": [
      {
        "title": "Send inline like create_user does",
        "reason": "An exception or a slow SMTP server would fail or stall the share request."
      },
      {
        "title": "Task queue with retries",
        "reason": "No queue exists in the project and delivery guarantees were not requested."
      }
    ]
  },
  "links": {
    "constrains": [
      "SHARE-MAIL",
      "COMMENTS",
      "TASKS"
    ]
  }
}
{
  "id": "DEC-ACCESS",
  "type": "decision",
  "title": "One function decides item access",
  "category": "architecture",
  "statement": "Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete, archive, restore, history and share-management routes all decide from its result instead of comparing owner_id inline. Comments are the exception (DEC-COMMENT-ACCESS). `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.",
  "verification": [
    {
      "kind": "observation",
      "description": "app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."
    }
  ],
  "metadata": {
    "rationale": "Permission checks are
... [5059 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template
B="Backend only; all paths are below /api/v1."
ursus new feature MORNING --title "The morning overview" --description "Where people stand, in numbers and in a daily reminder mail. $B" --parent APP
ursus new feature HANDOVER --title "Handing items over" --description "An item gets another owner. $B" --parent APP

ursus new behavior OVR-01 --parent MORNING --title "The overview counts where I stand" \
 --expectation "GET /overview/ returns {items, overdue, due_this_week, new_comments}, each a number about the caller: items they own or have shared with them; items assigned to them that are overdue; items assigned to them due today or in the six days after; comments that others wrote in the last seven days on items they can open." \
 --constraint "No archived item counts in any of the four (DOM-ARCHIVE). Days are the caller's (POL-DAYS): overdue is due_on before today, as in GET /tasks/; due_this_week is today up to and including today plus 6." \
 --constraint "items counts each item once, also for superusers only own and shared ones, not every item they can open." \
 --constraint "Decision: the last seven days are calendar days of the caller, today and the six before: from the start of that sixth day in their time_zone, not a span of 168 hours." \
 --constraint "new_comments leaves out the caller's own comments and counts those of deleted or deactivated accounts. The items are those the caller owns or has shared with them (view or edit), for superusers too (DEC-COMMENT-ACCESS)." \
 --verification "cd backend && pytest tests/api/routes/test_overview.py -k overview" \
 --assert "items: own and shared ones once each, not others', also for a superuser" \
 --assert "overdue and due_this_week: only the caller's assigned items, the bounds yesterday, today, +6, +7 by the caller's time zone" \
 --assert "new_comments: others' comments since the start of the sixth day before today in the caller's time zone, on own and shared items only" \
 --assert "archived items count nowhere" \
 --link depends_on:TASK-05 --link depends_on:ITEM-07 --link depends_on:DM-COMMENT --link depends_on:DEC-COMMENT-ACCESS

ursus new behavior OVR-02 --parent MORNING --title "The morning reminder mails" \
 --expectation "When a superuser calls POST /overview/reminders, everyone who has items assigned that are overdue or due today gets one mail listing those items' titles and days, and the answer is {sent: number of mails}; anyone else gets 403." \
 --constraint "Overdue and due today are judged by the recipient's time_zone (POL-DAYS). Items without a day, due later or archived are not listed; who has none left gets no mail." \
 --constraint "No mail to people with mails switched off or a deactivated account (POL-MAIL). The calling superuser gets theirs like anyone: the reminder is about what is due, not about something they did." \
 --constraint "The mails are sent within the request, so that they can be counted. sent counts the mails the mail serve
... [6110 more characters]
````
<details><summary>result, 1433 chars</summary>

````
created nodes/features/MORNING.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVR-01.json
created nodes/behaviors/OVR-02.json
created nodes/behaviors/XFER-01.json
created nodes/behaviors/XFER-02.json
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DEC-ACCESS, DEC-MAIL, DOM-HISTORY, DM-EVENT, DEC-COMMENT-ACCESS, MORNING, HANDOVER, OVR-01, OVR-02, XFER-01, XFER-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Migration adds the history table, empty, and is reversible	via DM-EVENT
HIST-02	Read an item's history	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Sharing and unsharing are recorded	via DM-EVENT
CMT-02	List an item's comments	via DEC-COMMENT-ACCESS
CMT-03	Add a comment	via DEC-COMMENT-ACCESS
CMT-04	Remove a comment	via DEC-COMMENT-ACCESS
CMT-05	A comment emails the owner and earlier commenters	via DEC-COMMENT-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds 18 nodes
DOM-HISTORY	Item history is complete	binds 55 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
19563 /tmp/ctx2.txt
````
</details>

**17. Read** 
````
{
 "file_path": "/tmp/ctx2.txt",
 "limit": 60
}
````
<details><summary>result, 7816 chars</summary>

````
1	# OVR-01 [behavior]: The overview counts where I stand
2	
3	GET /overview/ returns {items, overdue, due_this_week, new_comments}, each a number about the caller: items they own or have shared with them; items assigned to them that are overdue; items assigned to them due today or in the six days after; comments that others wrote in the last seven days on items they can open.
4	- No archived item counts in any of the four (DOM-ARCHIVE). Days are the caller's (POL-DAYS): overdue is due_on before today, as in GET /tasks/; due_this_week is today up to and including today plus 6.
5	- items counts each item once, also for superusers only own and shared ones, not every item they can open.
6	- Decision: the last seven days are calendar days of the caller, today and the six before: from the start of that sixth day in their time_zone, not a span of 168 hours.
7	- new_comments leaves out the caller's own comments and counts those of deleted or deactivated accounts. The items are those the caller owns or has shared with them (view or edit), for superusers too (DEC-COMMENT-ACCESS).
8	
9	Rules: the shared ones
10	In: MORNING
11	Depends on: DEC-COMMENT-ACCESS, DM-COMMENT, ITEM-07, TASK-05
12	
13	# OVR-02 [behavior]: The morning reminder mails
14	
15	When a superuser calls POST /overview/reminders, everyone who has items assigned that are overdue or due today gets one mail listing those items' titles and days, and the answer is {sent: number of mails}; anyone else gets 403.
16	- Overdue and due today are judged by the recipient's time_zone (POL-DAYS). Items without a day, due later or archived are not listed; who has none left gets no mail.
17	- No mail to people with mails switched off or a deactivated account (POL-MAIL). The calling superuser gets theirs like anyone: the reminder is about what is due, not about something they did.
18	- The mails are sent within the request, so that they can be counted. sent counts the mails the mail server accepted; one that fails, whether by refusal or by an error, is logged and does not stop the others. Without email configuration nothing is sent and sent is 0.
19	- Decision: the status is 200. Nothing is remembered: every call sends again, so the scheduler calls once a day.
20	- The mail lists the earliest day first (same day: by title), days as YYYY-MM-DD. app/utils.py has generate_reminder_email(*, email_to, items: list[tuple[str, date]]) -> EmailData; subject {PROJECT_NAME} - Items due; titles escaped for html. Template source pa
... [5316 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/impl.py <<'E'
import pathlib
def sub(p,a,b,n=1):
    f=pathlib.Path(p); s=f.read_text(); assert s.count(a)==n,(p,a,s.count(a)); f.write_text(s.replace(a,b))

sub('specgraph/nodes/behaviors/XFER-01.json','Sharing and deleting also decide under that lock, so that the new owner never gets a share and a previous owner cannot delete the item.','Sharing refuses the owner, and deleting decides on access, under that same lock, so that the new owner never gets a share and a previous owner cannot delete the item with a request that was already on its way.')

p='backend/app/utils.py'
sub(p,'''    html_content: str = "",
) -> None:''','''    html_content: str = "",
) -> bool:
    """
    Return whether the mail server accepted the mail: most failures to send do
    not raise.
    """''')
sub(p,'''    logger.info(f"send email result: {response}")''','''    logger.info(f"send email result: {response}")
    return response is not None and bool(response.success)''')
sub(p,'''def generate_password_reset_token''','''def generate_item_transferred_email(
    *, email_to: str, item_title: str, transferred_by: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {transferred_by} handed "{item_title}" over to you'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="item_transferred.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "transferred_by": html.escape(transferred_by),
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_reminder_email(
    *, email_to: str, items: list[tuple[str, date]]
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Items due"
    # The template is not autoescaped, and the titles are user input
    html_content = render_email_template(
        template_name="item_reminder.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "items": [
                {"title": html.escape(title), "due_on": due_on.isoformat()}
                for title, due_on in items
            ],
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_password_reset_token''')

p='backend/app/models.py'
sub(p,'''# Database model, no ORM relationships: rows are removed by database cascades
class ItemShare(''','''# Properties to receive when handing an item to somebody else
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Database model, no ORM relationships: rows are removed by database cascades
class ItemShare(''')
sub(p,''
... [13501 more characters]
````
<details><summary>result, 1876 chars</summary>

````
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_assigned.html
├── item_comment.html
├── item_reminder.html
├── item_shared.html
├── item_transferred.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-COMMENT-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-HISTORY.json
 M specgraph/nodes/features/APP.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/item_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/OVR-01.json
?? specgraph/nodes/behaviors/OVR-02.json
?? specgraph/nodes/behaviors/XFER-01.json
?? specgraph/nodes/behaviors/XFER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/MORNING.json
{% for item in items %}<table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td><p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:
{% endfor %}<p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Sign in to your dashboard to see them:</p><a href="{{ link }}" style="line-height:20px;text-decoration:none;display:inline-block;max-width:100%;mso-padding-
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "ThreadPool" -B8 -A30 tests/api/routes/test_tasks.py | sed -n 8,80p
````
<details><summary>result, 2305 chars</summary>

````
8-import pytest
9-from fastapi import HTTPException
10-from fastapi.testclient import TestClient
11-from sqlmodel import Session, select
12-
13-from app import crud
14-from app.core.config import settings
15-from app.core.db import engine
16-from app.models import (
17-    Item,
18-    ItemCreate,
19-    ItemEvent,
20-    ItemUpdate,
21-    SharePermission,
22-    User,
23-)
24-from tests.utils.comment import Person, SharedItem, create_person, create_shared_item
25-
26-API = settings.API_V1_STR
27-SENTENCE = "You can switch these mails off in your settings."
28-REFUSED = {"detail": "Assignee must be the owner or someone with edit access"}
29-FORBIDDEN = {"detail": "Not enough permissions"}
30-
31-
32-@pytest.fixture(autouse=True)
33-def send_email() -> Generator[MagicMock]:
--
337-                    db_item=session.get_one(Item, item_id),
338-                    item_in=ItemUpdate(assignee_id=editor_id),
339-                    actor_id=owner_id,
340-                )
341-            except HTTPException as error:
342-                return error.status_code
343-            return 200
344-
345:    with Session(engine) as session, ThreadPoolExecutor() as pool:
346-        # The other change is under way: made, but not committed yet
347-        with patch.object(session, "commit", session.flush):
348-            if change == "unshare":
349-                crud.remove_item_share(
350-                    session=session,
351-                    item_id=item_id,
352-                    user_id=editor_id,
353-                    actor_id=owner_id,
354-                )
355-            else:
356-                crud.delete_user(
357-                    session=session,
358-                    db_user=session.get_one(User, editor_id),
359-                    actor_id=owner_id,
360-                )
361-        future = pool.submit(assign_now)
362-        with pytest.raises(TimeoutError):
363-            future.result(timeout=1)
364-        session.commit()
365-        assert future.result(timeout=10) == 400
366-    assert stored(db, item_id).assignee_id is None
367-
368-
369-def test_superuser_sets_for_others(
370-    client: TestClient,
371-    db: Session,
372-    shared: SharedItem,
373-    superuser_token_headers: dict[str, str],
374-) -> None:
375-    r = client.put(
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/api/routes/test_overview.py <<'E'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app import crud
from app.core.config import settings
from app.models import Item, ItemComment, ItemCreate, SharePermission, User
from app.utils import send_email as real_send_email
from tests.utils.comment import Person, create_person

API = settings.API_V1_STR
SENTENCE = "You can switch these mails off in your settings."
# Already the 11th in Kiritimati (+14), still the 9th in Pago Pago (-11)
NOW = datetime(2031, 3, 10, 10, 30, tzinfo=UTC)
TODAY = date(2031, 3, 10)


@pytest.fixture(autouse=True)
def now() -> Generator[None]:
    with (
        patch("app.crud.get_datetime_utc", return_value=NOW),
        patch("app.api.routes.overview.get_datetime_utc", return_value=NOW),
    ):
        yield


@pytest.fixture(autouse=True)
def send_email(db: Session) -> Generator[MagicMock]:
    # Reminders go to everyone: start with nobody having anything to do
    db.exec(update(Item).values(assignee_id=None))
    db.commit()
    with (
        patch("app.api.routes.overview.send_email", return_value=True) as mock,
        patch("app.core.config.settings.SMTP_HOST", "localhost"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def set_values(db: Session, model: type, id: uuid.UUID, **values: Any) -> None:
    row = db.get_one(model, id)
    row.sqlmodel_update(values)
    db.add(row)
    db.commit()


def item(
    db: Session,
    owner: Person,
    title: str = "t",
    due_on: date | None = None,
    assignee: Person | None = None,
    archived: bool = False,
) -> uuid.UUID:
    created = crud.create_item(
        session=db, item_in=ItemCreate(title=title), owner_id=owner.user.id
    )
    set_values(
        db,
        Item,
        created.id,
        due_on=due_on,
        assignee_id=assignee.user.id if assignee else None,
        archived_at=NOW if archived else None,
    )
    return created.id


def share(
    db: Session,
    item_id: uuid.UUID,
    person: Person,
    permission: SharePermission = SharePermission.view,
) -> None:
    crud.set_item_share(
        session=db, item_id=item_id, user_id=person.user.id, permission=permission
    )


def overview(client: TestClient, headers: dict[str, str]) -> dict[str, int]:
    r = client.get(f"{API}/overview/", headers=headers)
    assert r.status_code == 200, r.text
    return dict(r.json())


def test_overview_items_are_own_and_shared(client: TestClient, db: Session) -> None:
    me, other = create_person(client, db), create_person(client, db)
    mine = item(db, me)
    share(db, mine, other)
    share(db, item(db, other), me)
    item(db, other)
    item(db, me, archived=True)

... [20073 more characters]
````
<details><summary>result, 2654 chars</summary>

````
        if not (_html or _text):
>           raise ValueError("Message must contain 'html' or 'text'")
E           ValueError: Message must contain 'html' or 'text'

../.venv/lib/python3.14/site-packages/emails/message.py:324: ValueError
=============================== warnings summary ===============================
../.venv/lib/python3.14/site-packages/anyio/pytest_plugin.py:14
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/anyio/pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_overview.py: 14 warnings
tests/api/routes/test_transfer.py: 21 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_overview.py: 14 warnings
tests/api/routes/test_transfer.py: 19 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_overview.py::test_overview_of_a_superuser_count
... [154 more characters]
````
</details>

The new tests are written and 34 of 36 pass; I'm looking at the two failures.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/subject="s") is False/subject="s", html_content="x") is False/; s/subject="s") is True/subject="s", html_content="x") is True/' tests/api/routes/test_overview.py; pytest -q -p no:warnings tests/api/routes/test_overview.py 2>&1 | grep -E "^E|passed|failed" | head -20
````
<details><summary>result, 139 chars</summary>

````
E       assert (1, 0) == (1, 1)
E         
E         At index 1 diff: 0 != 1
E         Use -v to get more diff
1 failed, 14 passed in 7.15s
````
</details>

The failure is a bug in the test: its comments carry the real date, not the frozen one.


**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'E'
import pathlib
p=pathlib.Path('tests/api/routes/test_overview.py'); s=p.read_text()
a='''        crud.create_item_comment(
            session=db, item_id=item_id, author_id=other.user.id, text="hi"
        )
'''
b='''        comment = crud.create_item_comment(
            session=db, item_id=item_id, author_id=other.user.id, text="hi"
        )
        set_values(db, ItemComment, comment.id, created_at=NOW)
'''
assert a in s; p.write_text(s.replace(a,b))
E
pytest -q -p no:warnings 2>&1 | tail -8; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -2
````
<details><summary>result, 2539 chars</summary>

````
........................................................................ [ 29%]
........................................................................ [ 59%]
........................................................................ [ 89%]
.........................                                                [100%]
241 passed in 148.62s (0:02:28)
Success: no issues found in 23 source files
All checks passed!
ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:173:25
    |
172 | def test_delete_own_or_any_as_owner(
173 |     client: TestClient, db: Session, shared: SharedItem
    |                         ^^
174 | ) -> None:
175 |     by_owner = comment(client, shared, shared.owner, "owner")
    |

ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:213:25
    |
212 | def test_delete_needs_a_current_share(
213 |     client: TestClient, db: Session, shared: SharedItem
    |                         ^^
214 | ) -> None:
215 |     own = comment(client, shared, shared.viewer)
    |

F401 [*] `sqlmodel.col` imported but unused
  --> tests/api/routes/test_overview.py:9:31
   |
 7 | import pytest
 8 | from fastapi.testclient import TestClient
 9 | from sqlmodel import Session, col, update
   |                               ^^^
10 |
11 | from app import crud
   |
help: Remove unused import: `sqlmodel.col`
   |
8  | from fastapi.testclient import TestClient
   - from sqlmodel import Session, col, update
9  + from sqlmodel import Session, update
10 |
   |

Found 3 errors.
[*] 1 fixable with `--fix`.
unformatted: File would be reformatted
   --> tests/api/routes/test_overview.py:331:16
    |
330 |     ):
    -         assert real_send_email(email_to="a@example.com", subject="s", html_content="x") is False
331 +         assert (
332 +             real_send_email(email_to="a@example.com", subject="s", html_content="x")
333 +             is False
334 +         )
335 |     with (
--------------------------------------------------------------------------------
340 |         send.return_value.success = True
    -         assert real_send_email(email_to="a@example.com", subject="s", html_content="x") is True
341 +         assert (
342 +             real_send_email(email_to="a@example.com", subject="s", html_content="x")
343 +             is True
344 +         )
    |

1 file would be reformatted, 50 files already formatted
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comme
... [39 more characters]
````
</details>

All 241 tests, mypy, ty and `alembic check` pass. Next I'm tidying lint, then breaking each stated property in the source to confirm a test catches it.


**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i 's/^from sqlmodel import Session, col, update$/from sqlmodel import Session, update/' tests/api/routes/test_overview.py; ruff format tests/api/routes/test_overview.py tests/api/routes/test_transfer.py; ruff check app tests/api/routes/test_overview.py tests/api/routes/test_transfer.py
cat > /tmp/mutate.py <<'E'
import pathlib, subprocess
O='app/api/routes/overview.py'; C='app/crud.py'; I='app/api/routes/items.py'; U='app/utils.py'
M=[
(O,'col(Item.owner_id) == current_user.id,\n        crud','col(Item.owner_id) != None,\n        crud'),
(O,'        crud.is_shared_with(current_user.id),\n',''),
(O,'items=count_items(mine_or_shared)','items=count_items()'),
(O,'col(Item.due_on) < today)','col(Item.due_on) <= today)'),
(O,'today + timedelta(days=6)','today + timedelta(days=7)'),
(O,'today + timedelta(days=6)','today + timedelta(days=5)'),
(O,'between(today,','between(today - timedelta(days=1),'),
(O,'assigned_to_me = col(Item.assignee_id) == current_user.id','assigned_to_me = col(Item.owner_id) == current_user.id'),
(O,'not_archived = col(Item.archived_at).is_(None)','not_archived = col(Item.id).is_not(None)'),
(O,'today = crud.today_for(current_user)\n','today = get_datetime_utc().date()\n'),
(O,'today - timedelta(days=6), time.min','today - timedelta(days=7), time.min'),
(O,'today - timedelta(days=6), time.min','today - timedelta(days=5), time.min'),
(O,'tzinfo=ZoneInfo(current_user.time_zone)','tzinfo=ZoneInfo("UTC")'),
(O,'            mine_or_shared,\n',''),
(O,'col(ItemComment.author_id).is_distinct_from(current_user.id)','col(ItemComment.author_id) != current_user.id'),
(O,'            col(ItemComment.author_id).is_distinct_from(current_user.id),\n',''),
(O,'    dependencies=[Depends(get_current_active_superuser)],\n',''),
(O,'    if not settings.emails_enabled:\n        return RemindersSent(sent=0)\n',''),
(O,'            col(Item.archived_at).is_(None),\n            col(Item.due_on) <=','            col(Item.due_on) <='),
(O,'            col(User.is_active),\n',''),
(O,'            col(User.email_notifications),\n',''),
(O,'timedelta(days=1)\n    statement','timedelta(days=0)\n    statement'),
(O,'item.due_on <= todays[user.id]','item.due_on < todays[user.id]'),
(O,'item.due_on <= todays[user.id]','item.due_on'),
(O,'todays[user.id] = crud.today_for(user)','todays[user.id] = get_datetime_utc().date()'),
(O,'order_by(col(Item.due_on), ','order_by('),
(O,'    except Exception:\n        logger.exception("Could not send a reminder email")\n        return False\n','    except ZeroDivisionError:\n        return False\n'),
(O,'    return sent\n','    return True\n'),
(U,'return response is not None and bool(response.success)','return True'),
(U,'"title": html.escape(title)','"title": title'),
(U,'"item_title": html.escape(item_title),\n            "transferred_by"','"item_title": item_title,\n            "transferred_by"'),
(U,'"transferred_by": html.escape(transferred_by)','"transferred_by": trans
... [2481 more characters]
````
<details><summary>result, 763 chars</summary>

````
1 file reformatted, 1 file left unchanged
All checks passed!
SURVIVED 25 app/api/routes/overview.py order_by(col(Item.due_on),
Command did not complete within its 600s timeout and was moved to the background (ID: b9d1doti5). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/9fd08484-ab76-4bb7-ab70-f75cd9d9283f/tasks/b9d1doti5.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**24. Bash** 
````
sleep 420; cat /tmp/claude-0/-work-full-stack-fastapi-template/9fd08484-ab76-4bb7-ab70-f75cd9d9283f/tasks/b9d1doti5.output
````
<details><summary>result, 1127 chars</summary>

````
1 file reformatted, 1 file left unchanged
All checks passed!
SURVIVED 25 app/api/routes/overview.py order_by(col(Item.due_on), 
done 48
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-COMMENT-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-HISTORY.json
 M ../specgraph/nodes/features/APP.json
?? app/api/routes/overview.py
?? app/email-templates/item_reminder.html
?? app/email-templates/item_transferred.html
?? tests/api/routes/test_overview.py
?? tests/api/routes/test_transfer.py
?? ../packages/react-email/emails/item_reminder.tsx
?? ../packages/react-email/emails/item_transferred.tsx
?? ../specgraph/nodes/behaviors/OVR-01.json
?? ../specgraph/nodes/behaviors/OVR-02.json
?? ../specgraph/nodes/behaviors/XFER-01.json
?? ../specgraph/nodes/behaviors/XFER-02.json
?? ../specgraph/nodes/features/HANDOVER.json
?? ../specgraph/nodes/features/MORNING.json

[exited with code 0]
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'E'
import pathlib
p=pathlib.Path('tests/api/routes/test_overview.py'); s=p.read_text()
def sub(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
sub('item(db, other, "long ago", TODAY - timedelta(days=30), me)','item(db, other, "zz long ago", TODAY - timedelta(days=30), me)\n    item(db, me, "also today", TODAY, me)')
sub('''    assert body.index("2031-02-08") < body.index("today &lt;b&gt;")
    assert body.index("today &lt;b&gt;") < body.index("2031-03-10")
''','''    # Earliest day first, the same day by title, each title followed by its day
    order = ["zz long ago", "2031-02-08", "also today", "2031-03-10", "today &lt;b"]
    positions = [body.index(text) for text in order]
    assert positions == sorted(positions)
    assert body.rindex("2031-03-10") > body.index("today &lt;b")
''')
p.write_text(s)
p=pathlib.Path('tests/api/routes/test_transfer.py'); s=p.read_text()
sub('''# Mail
''','''@pytest.mark.parametrize(("whose", "status"), [("viewer", 404), ("owner", 404)])
def test_hand_over_waits_for_an_account_being_deleted(
    db: Session, shared: SharedItem, whose: str, status: int
) -> None:
    item_id, owner_id = shared.item.id, shared.owner.user.id
    new_owner_id = shared.viewer.user.id
    deleted_id = new_owner_id if whose == "viewer" else owner_id
    actor_id = shared.editor.user.id
    set_values(db, User, actor_id, is_superuser=True)

    def hand_over() -> int:
        with Session(engine) as session:
            try:
                crud.transfer_item(
                    session=session,
                    item_id=item_id,
                    new_owner_id=new_owner_id,
                    actor=session.get_one(User, actor_id),
                )
            except HTTPException as error:
                return error.status_code
            return 200

    with Session(engine) as session, ThreadPoolExecutor() as pool:
        with patch.object(session, "commit", session.flush):
            crud.delete_user(
                session=session,
                db_user=session.get_one(User, deleted_id),
                actor_id=actor_id,
            )
        future = pool.submit(hand_over)
        with pytest.raises(TimeoutError):
            future.result(timeout=1)
        session.commit()
        assert future.result(timeout=10) == status


# Mail
''')
p.write_text(s)
for f,a,b in [('../specgraph/nodes/behaviors/OVR-01.json','test_overview.py -k overview','test_overview.py -k \'not reminder\''),
 ('../specgraph/nodes/behaviors/OVR-02.json','in order, ending','earliest day first and then by title, ending'),
 ('../specgraph/nodes/behaviors/XFER-01.json','"one transferred event",','"one transferred event",\n        "an account being deleted meanwhile gives 404, not a failure",')]:
    p=pathlib.Path(f); s=p.read_text(); assert a in s,a; p.write_text(s.replace(a,b))
E
ruff format tests/api/routes/test_overview.py tests/api/routes/test_transfer.py
cat > /tmp/mutate2.py <<'E'

... [776 more characters]
````
<details><summary>result, 2078 chars</summary>

````
2 files left unchanged
1 ['INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"', 'INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"', 'INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/overview/reminders "HTTP/1.1 200 OK"', '=========================== short test summary info ============================', 'FAILED tests/api/routes/test_overview.py::test_reminder_lists_what_is_due - a...', '1 failed, 37 passed in 38.76s']
0 ['......................................                                   [100%]', '38 passed in 39.18s']
1 ['INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"', 'INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"', 'INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"', '=========================== short test summary info ============================', 'FAILED tests/api/routes/test_transfer.py::test_hand_over_waits_for_an_account_being_deleted[viewer-404]', '1 failed, 37 passed in 38.05s']
 backend/app/api/main.py                           |  2 +
 backend/app/api/routes/items.py                   | 84 ++++++++++++++++++++---
 backend/app/crud.py                               | 74 +++++++++++++++++++-
 backend/app/models.py                             | 18 +++++
 backend/app/utils.py                              | 48 ++++++++++++-
 specgraph/graph.json                              | 30 ++++++++
 specgraph/nodes/data-models/DM-EVENT.json         |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json         |  5 +-
 specgraph/nodes/decisions/DEC-COMMENT-ACCESS.json |  2 +-
 specgraph/nodes/decisions/DEC-MAIL.json           |  6 +-
 specgraph/nodes/domain/DOM-HISTORY.json           |  4 +-
 specgraph/nodes/features/APP.json                 |  4 +-
 12 files changed, 258 insertions(+), 21 deletions(-)
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'E'
import pathlib
p=pathlib.Path('tests/api/routes/test_overview.py'); s=p.read_text()
a='    item(db, me, "also today", TODAY, me)\n'
b='''    # Several on one day: by chance they would not come out in order
    for title in ("also e", "also c", "also a", "also d", "also b"):
        item(db, me, title, TODAY, me)
'''
assert a in s; s=s.replace(a,b)
a='"2031-02-08", "also today", "2031-03-10", "today &lt;b"]'
b='"2031-02-08", "also a", "also b", "also c", "also d", "also e"]\n    order.append("today &lt;b")'
assert a in s; s=s.replace(a,b); p.write_text(s)
E
ruff format tests/api/routes/test_overview.py; ruff check app tests/api/routes/test_overview.py tests/api/routes/test_transfer.py
python - <<'E'
import pathlib, subprocess
p=pathlib.Path('app/api/routes/overview.py'); s=p.read_text()
p.write_text(s.replace(' col(Item.title), col(Item.id))',' col(Item.id))'))
try:
    r=subprocess.run('timeout 100 pytest -q -p no:warnings tests/api/routes/test_overview.py -k lists',shell=True,capture_output=True,text=True)
    print("mutant exit",r.returncode)
finally: p.write_text(s)
E
pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app; ruff format app tests --check; cd ..; typos $(git status --porcelain -uall | awk '{print $2}') 2>&1 | tail; cd packages/react-email && npx biome check emails/item_reminder.tsx emails/item_transferred.tsx 2>&1 | tail -20; cd ../..; ursus fmt; ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -40; ursus context OVR-01 OVR-02 XFER-01 XFER-02 --checks
````
<details><summary>result, 5504 chars</summary>

````
1 file reformatted
All checks passed!
mutant exit 1
........................................................................ [ 59%]
........................................................................ [ 88%]
...........................                                              [100%]
243 passed in 161.02s (0:02:41)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
51 files already formatted
/bin/bash: line 49: typos: command not found
Checked 2 files in 8ms. No fixes applied.
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0
Changed: DEC-ACCESS, DEC-MAIL, DOM-HISTORY, DM-EVENT, DEC-COMMENT-ACCESS, MORNING, HANDOVER, OVR-01, OVR-02, XFER-01, XFER-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Migration adds the history table, empty, and is reversible	via DM-EVENT
HIST-02	Read an item's history	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Sharing and unsharing are recorded	via DM-EVENT
CMT-02	List an item's comments	via DEC-COMMENT-ACCESS
CMT-03	Add a comment	via DEC-COMMENT-ACCESS
CMT-04	Remove a comment	via DEC-COMMENT-ACCESS
CMT-05	A comment emails the owner and earlier commenters	via DEC-COMMENT-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds 18 nodes
DOM-HISTORY	Item history is complete	binds 55 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd backend && pytest tests/api/routes/test_overview.py -k 'not reminder'
  for OVR-01
  - items: own and shared ones once each, not others', also for a superuser
  - overdue and due_this_week: only the caller's assigned items, the bounds yesterday, today, +6, +7 by the caller's time zone
  - new_comments: others' comments since the start of the sixth day before today in the caller's time zone, on own and shared items only
  - archived items count nowhere
cd backend && pytest tests/api/routes/test_overview.py -k reminder
  for OVR-02
  - one mail per person with overdue or due-today items, listing escaped titles and days earliest day first and then by title, ending with the switch-off sentence
  - by the recipient's day; nothing for later, undated, archived, unassigned items, mails off, deactiv
... [3004 more characters]
````
</details>

**27. Bash** 
````
cd /work/full-stack-fastapi-template; ls .git/hooks | grep -v sample
cat > /work/handoff/worklog.md <<'E'
# Work log

- **major** — `send_email` (app/utils.py). Wanted to count reminder mails; the `emails` library fails silently, so a refused or unreachable server raises nothing and every mail would have counted as sent. Read the library source; `send_email` now returns whether the server accepted the mail. Existing callers ignore the result, so their failures still only show in the log line.
- **minor** — Access is checked before the item is locked in the update, archive and share routes. That was harmless while an owner could not change. I made sharing refuse the new owner and deleting decide under the lock; an update, archive or share with another person that the previous owner already had in flight can still land just after a hand-over. Left as is.
- **minor** — DEC-MAIL said all notification mails go out in the background; reminders must answer a count. Added the exception to the node.
- **minor** — The request left open what "last seven days" and "belongs to nobody" mean for POL-DAYS and deactivated accounts. Decided (calendar days of the reader; deactivated = 404) and wrote it into OVR-01 and XFER-01.
- **minor** — `typos` (a pre-commit hook) is not installed here; that check was not run.
E
git add -A && git commit -q -F - <<'E'
Add the overview, morning reminders and handing items over

GET /overview/ counts the caller's items, overdue and due tasks and new
comments. POST /overview/reminders mails everyone what is overdue or due
today. POST /items/{id}/transfer gives an item another owner, who is told
by mail; the previous owner keeps it with edit.

send_email now returns whether the mail server accepted the mail. Deleting
an item and sharing decide under the item's lock, now that owners change.

Open decisions:
- "last seven days" is the reader's calendar days, today and six before; alternative: 168 hours (OVR-01)
- overview items and comments count own and shared only, superusers too; alternative: everything a superuser can open (OVR-01)
- reminders are sent within the request and count accepted mails; alternative: background, count attempts (OVR-02, DEC-MAIL)
- reminders are not remembered, a second call sends again; alternative: once per day (OVR-02)
- the calling superuser gets their own reminder; alternative: leave them out (OVR-02)
- reminders and hand-over answer 200; alternative: 201 (OVR-02, XFER-01)
- a deactivated address is 404 like an unknown one; an archived item is 409 (XFER-01)
- the assignee and other shares stay on hand-over; alternative: clear them (XFER-01)
- one "transferred" event covers the share changes; alternative: also shared/unshared (XFER-01)
- the mail names whoever did the hand-over, also a superuser; alternative: the previous owner (XFER-02)
E
ursus sync --code backend/app; git status --short; git log --stat --oneline -1 | tail -5
````
<details><summary>result, 338 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/domain/DOM-HISTORY.json           |   4 +-
 specgraph/nodes/features/APP.json                 |   4 +-
 specgraph/nodes/features/HANDOVER.json            |  13 +
 specgraph/nodes/features/MORNING.json             |  13 +
 25 files changed, 1393 insertions(+), 21 deletions(-)
````
</details>

All three features are built in `backend/` and committed as one commit together with the spec graph changes.

**What you have**
- **Overview:** `GET /overview/` returns your four numbers. Archived items are left out, and days follow each person's time zone.
- **Reminders:** `POST /overview/reminders` (superuser only) sends each person one mail listing their overdue and due-today items. It answers `{"sent": n}`, and one bad address doesn't stop the others.
- **Handing over:** `POST /items/{id}/transfer` moves ownership, leaves the previous owner with `edit`, records a `transferred` history event and mails the new owner.

**Changes to existing behaviour**
- `send_email` now reports whether the mail server accepted the mail. The mail library fails silently, so without this `sent` would have counted failed mails.
- Sharing and deleting now check again while the item is locked, because an item's owner can now change.

**Decided for you (easy to change)**
- "Last seven days" means today and the six calendar days before, not 168 hours.
- Superusers' `items` and `new_comments` count only their own and shared items.
- Calling the reminders twice sends the mails twice, so the scheduler should call once a day.
- A superuser who calls the reminders gets their own reminder too.
- Both new POST routes answer 200.
- Handing over to a deactivated account gives 404, and handing over an archived item gives 409.
- The assignee and other people's shares stay as they are.
- The mail names whoever did the hand-over, including a superuser.

**Checks**
- `pytest`: 243 passed.
- `mypy app`, `ty check app`, `ruff check app`, `ruff format app tests --check`: clean.
- `ruff check` on the two new test files: clean. On all of `tests`, it reports unused arguments in the existing `test_item_comments.py`, which I left alone.
- `alembic check`: no new operations, so no migration is needed.
- Biome on the two new mail templates, `ursus check --strict`, `ursus fmt --check` and `ursus sync --code backend/app`: all ok.
- I broke the new code on purpose to see whether the tests notice. The one gap this found, the ordering of items in the reminder mail, is fixed.
- `typos`, one of the pre-commit checks, isn't installed here and was not run.

**One remaining gap:** an update, archive or share that the previous owner sends at the same instant as a hand-over can still go through just after it. Closing that means re-checking access under the lock in those routes too.

The work log is in `/work/handoff/worklog.md`.
