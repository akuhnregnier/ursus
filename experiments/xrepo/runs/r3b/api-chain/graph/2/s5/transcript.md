# 2 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls -a . specgraph specgraph/* backend backend/app backend/app/* backend/tests backend/tests/*; cat CLAUDE.md AGENTS.md 2>/dev/null; ls .claude/skills /opt/ursus/docs /work/handoff
````
<details><summary>result, 2244 chars</summary>

````
d3c022f Add tasks: assignee, due date, task list and time zone
5ade742 Add comments on items and a setting to switch mails off
15e5890 Add archiving of items
dc28024 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py
specgraph/graph.json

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
node_modules
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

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

backend/app:
.
..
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
.
..
README
env.py
script.py.mako
versions

backend/app/api:
.
..
__init__.py
deps.py
item_views.py
main.py
routes

backend/app/core:
.
..
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
.
..
item_assigned.html
item_commented.html
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
.
..
index.html

backend/tests:
.
..
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
.
..
__init__.py
routes
test_api_rules.py

backend/tests/crud:
.
..
__init__.py
test_user.py

backend/tests/scripts:
.
..
__init__.py

backend/tests/utils:
.
..
__init__.py
item.py
user.py
utils.py

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
behaviors
data-models
decisions
domain
features
policies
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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 13924 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code can do:** ask or choose as above. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committi
... [11424 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (75.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/9d32f128-fd84-46a8-a57d-53db0d1f16ae/tool-results/bjvyxum6k.txt

Preview (first 2KB):
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
  "nodes": [
    {
      "id": "SHARE",
      "path": "nodes/features/SHARE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-DATA",
      "path": "nodes/features/SHARE-DATA.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-ITEMS",
      "path": "nodes/features/SHARE-ITEMS.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MANAGE",
      "path": "nodes/features/SHARE-MANAGE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MAIL",
      "path": "nodes/features/SHARE-MAIL.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-BACKEND",
      "path": "nodes/policies/POL-BACKEND.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-ACCESS",
      "path": "nodes/domain/DOM-ACCESS.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-ACCESS",
      "path": "nodes/decisions/DEC-ACCESS.json",
      "expectedType": "decision"
    },
    {
      "id": "DM-SHARE",
      "path": "nodes/data-models/DM-SHARE.json",
      "expectedType": "data_model"
    },
    {
      "id": "DATA-01",
      "path": "nodes/behaviors/DATA-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "DATA-02",
      "path": "nodes/behaviors/DATA-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-01",
      "path": "nodes/behaviors/ITEM-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-02",
      "path": "nodes/behaviors/ITEM-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-03",
      "path": "nodes/behaviors/ITEM-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-04",
      "path": "nodes/behaviors/ITEM-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-05",
      "path": "nodes/behaviors/ITEM-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-06",
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; python -c '
import json,glob
for f in sorted(glob.glob("features/*.json")+glob.glob("policies/*.json")+glob.glob("domain/*.json")+glob.glob("decisions/*.json")+glob.glob("data-models/*.json")):
    d=json.load(open(f)); d.pop("verification",None); print(json.dumps(d,separators=(",",":")))
'
````
<details><summary>result, 20632 chars</summary>

````
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DM-ARCHIVE","type":"data_model","title":"Item.archived_at","statement":"Item has archived_at (timezone aware, nullable, default null), null as long as the item is not archived. ItemPublic always includes it. It is not part of ItemCreate or ItemUpdate. One Alembic revision with down_revision '606f5dd8632c' only adds and drops this column, so existing items are not archived."}
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DM-COMMENT","type":"data_model","title":"ItemComment table","statement":"Table model ItemComment (table itemcomment) in app/models.py: id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); author_id nullable (FK user.id, ondelete SET NULL, indexed); text, at most 2000 characters; created_at timezone aware. No ORM relationships. So comments go with their item, and stay when their author's account is deleted."}
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DM-EVENT","type":"data_model","title":"ItemEvent table","statement":"Table model ItemEvent (table itemevent) in app/models.py: id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id nullable (FK user.id, ondelete SET NULL, indexed); action ItemAction stored as String(18); created_at timezone aware. No ORM relationships. The Alembic revision only creates the table, so items that existed before start with an empty history."}
{"id":"DM-SHARE","type":"data_model","title":"ItemShare table","statement":"New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.","constraints":["Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)","The row does not record who created the share; `either person` in the request means the item's owner and the recipient."],"metadata":{"rationale":"Composite primary key enforces one share per person in the database. A plain varchar a
... [18132 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/item_views.py app/api/deps.py app/api/main.py
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (31.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/9d32f128-fd84-46a8-a57d-53db0d1f16ae/tool-results/bf9ihroog.txt

Preview (first 2KB):
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# The names a person can choose. "localtime" is the zone of whatever machine
# runs the server and "Factory" is a placeholder, neither is a place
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
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    # May be left out, but not be set to null
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls app/api/routes tests/api/routes tests/utils; cat app/api/routes/items.py app/utils.py; cat app/core/config.py
````
<details><summary>result, 17414 chars</summary>

````
app/api/routes:
__init__.py
item_comments.py
item_shares.py
items.py
login.py
private.py
tasks.py
users.py
utils.py

tests/api/routes:
__init__.py
test_item_archive.py
test_item_comments.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_mail_settings.py
test_names.py
test_private.py
test_tasks.py
test_users.py

tests/utils:
__init__.py
item.py
user.py
utils.py
import uuid
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.item_views import notify_assignee, to_public, to_public_items
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemHistory,
    ItemHistoryEntry,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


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
    with you. `all`: own items and items shared with you.
    With `archived`, the archived items of that selection instead of the others.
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
    is_archived = col(Item.archived_at).is_not(None)
    filters.append(is_archived if archived else ~is_archived)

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

    accesses = crud.get_item
... [14914 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py | sed -n 80,600p
````
<details><summary>result, 7040 chars</summary>

````
    # Whether this person wants mails other than those about the account itself.
    # Only they change it, so it is not part of UserCreate or UserUpdate
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    # Where this person's days begin and end. Like email_notifications, only
    # they change it
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    # Item has a second foreign key to user, the assignee
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )


# Properties to return via API. Built only by crud.to_user_public
class UserPublic(SQLModel):
    id: uuid.UUID
    # What to call this person; never an email address
    name: str
    # Null unless the caller is this person
    email: EmailStr | None
    is_active: bool
    is_superuser: bool
    full_name: str | None
    # Null unless the caller is this person
    email_notifications: bool | None
    # Null unless the caller is this person
    time_zone: str | None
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
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Null as long as the item is not archived
    archived_at: datetime | None = None
    # Who is to do it: the owner or someone with an edit share, see
    # crud.require_assignable
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id"
... [4540 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py
````
<details><summary>result, 17976 chars</summary>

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
    What other people call this user. Never the email address.

    None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User | None) -> UserPublic:
    """
    The user as `viewer` may see them: the email only if it is their own.

    `viewer` is None only where the caller has just supplied the address.
    """
    own = viewer is None or viewer.id == user.id
    return UserPublic.model_validate(
        user,
        update={
            "name": display_name(user),
            "email": user.email if own else None,
            "email_notifications": user.email_notifications if own else None,
            "time_zone": user.time_zone if own else None,
        },
    )


def today_for(user: User) -> date:
    """
    The current day where this person is.

    Whatever speaks of a day to someone ("today", "overdue") takes it from here,
    with the person who gets to see it.
   
... [15476 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/item_views.py app/api/deps.py app/api/main.py app/api/routes/tasks.py app/api/routes/item_shares.py app/api/routes/item_comments.py
````
<details><summary>result, 17258 chars</summary>

````
"""
How items are answered and told about, for every route that does so.
"""

import logging
from collections.abc import Sequence

from fastapi import BackgroundTasks
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import Item, ItemAccess, ItemPublic, User
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)


def to_public_items(
    session: Session, items: Sequence[tuple[Item, ItemAccess]]
) -> list[ItemPublic]:
    names = crud.get_assignee_names(session=session, items=[i for i, _ in items])
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": access,
                "assignee_name": names.get(item.assignee_id)
                if item.assignee_id
                else None,
            },
        )
        for item, access in items
    ]


def to_public(session: Session, item: Item, access: ItemAccess) -> ItemPublic:
    return to_public_items(session, [(item, access)])[0]


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: str | None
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


def notify_assignee(
    session: Session,
    background_tasks: BackgroundTasks,
    item: ItemPublic,
    actor: User,
) -> None:
    """
    Mail the person the item was just assigned to, unless they did it themselves
    or switched mails off.
    """
    if not settings.emails_enabled or item.assignee_id is None:
        return
    # The item is stored: a problem with the mail must not fail the request
    try:
        assignee = session.get(User, item.assignee_id)
        if assignee and crud.wants_notification(assignee, actor_id=actor.id):
            background_tasks.add_task(
                send_item_assigned_email,
                email_to=assignee.email,
                item_title=item.title,
                due_on=item.due_on.isoformat() if item.due_on else None,
            )
    except Exception:
        logger.exception("Could not prepare the 
... [14758 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes/behaviors; python -c '
import json,glob
for f in sorted(glob.glob("*.json")):
    d=json.load(open(f)); d.pop("$schema",None); v=d.pop("verification",None); print(json.dumps(d,separators=(",",":"))); 
    if f in("TASK-02.json","MANAGE-01.json","DATA-02.json"): print("VERIF",json.dumps(v))
'
````
<details><summary>result, 19333 chars</summary>

````
{"id":"ARCH-01","type":"behavior","title":"Archive and restore an item","expectation":"When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, they get 200 with the item, archived_at set to the time of archiving or null again. Archiving something archived or restoring something that is not changes nothing and is no error.","constraints":["Repeating a request keeps the first archived_at and records no history event; a real change records 'archived' or 'restored' (crud.set_item_archived). Others get 403, an unknown item 404. Both answer 200, not 201: nothing new is created."],"links":{"depends_on":["DM-ARCHIVE"]}}
{"id":"ARCH-02","type":"behavior","title":"List the archive","expectation":"When GET /items/?archived=true is called, with any scope or none, data and count hold the archived items of that selection instead of the others; without archived (default false) they hold only items that are not archived.","links":{"depends_on":["DM-ARCHIVE"]}}
{"id":"COMMENT-01","type":"behavior","title":"List an item's comments","expectation":"When the owner of an item or someone it is shared with (view or edit) calls GET /items/{id}/comments, they get 200 with {data, count}: one {id, text, author_name, created_at, mine} per comment of that item, oldest first; mine says whether the caller wrote it.","constraints":["skip defaults to 0 and limit to 100; both must be 0 or more. Order: created_at, then id. author_name is crud.display_name at the time of reading. Archived items' comments can still be read. Unknown item: 404."],"links":{"depends_on":["DM-COMMENT"]}}
{"id":"COMMENT-02","type":"behavior","title":"Comment on an item","expectation":"When the owner of an item or someone it is shared with, view included, calls POST /items/{id}/comments with `text` of 1 to 2000 characters that are not only blanks, the comment is stored and answered with 201 in the form of the list.","constraints":["The text is stored as sent, surrounding blanks included. Anything else gets 422. An archived item gets 409. crud.create_item_comment writes the comment and the history event 'commented'."],"links":{"depends_on":["DM-COMMENT"]}}
{"id":"COMMENT-03","type":"behavior","title":"Remove a comment","expectation":"When DELETE /items/{id}/comments/{comment_id} is called by the author of the comment who can still read the comments, or by the owner of the item for any comment on it, the comment is removed and the answer is 200. Another person with access gets 403; a c
... [16833 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ls packages/react-email packages/react-email/*; cat packages/react-email/package.json packages/react-email/emails/item_assigned.tsx packages/react-email/emails/item_shared.tsx; cat package.json; cat backend/tests/api/test_api_rules.py; sed -n 1,90p backend/tests/api/routes/test_tasks.py; cat backend/tests/conftest.py backend/tests/utils/*.py; grep -n "" backend/scripts/*.sh
````
<details><summary>result, 14355 chars</summary>

````
packages/react-email/biome.json
packages/react-email/package.json
packages/react-email/tsconfig.json

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_assigned.tsx
item_commented.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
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
      preview={`An item was assigned to you on ${project_name}`}
      project_name={project_name}
    >
      <Heading>An item was assigned to you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now responsible for an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Due" value={due_on} />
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
  margin: "0 
... [11855 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; which bun; ls node_modules/.bin | grep -i email; cat packages/react-email/ui/Layout.tsx packages/react-email/ui/Callout.tsx; python - <<'E'
import inspect, emails.backend.response as r
print(inspect.getsource(r.SMTPResponse))
E
cat backend/app/email-templates/item_assigned.html | head -c 600; echo; grep -rn "send_email" backend/tests | grep -v "patch(" | head; grep -rn "history\|ItemAction" backend/tests/api/routes/test_item_history.py | head -20
````
<details><summary>result, 7587 chars</summary>

````
/root/.bun/bin/bun
email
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
  // Only for mails about the account itself, which cannot be switched off
  accountMail?: boolean
}

export const Layout = ({
  project_name,
  title,
  preview,
  accountMail = false,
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
                {accountMail ? null : (
                  <Text style={footerStyle}>
                    You can switch these mails off in your settings.
                  </Text>
                )}
              </Section>
            </Column>
          </Row>
        </Container>
      </Body>
    </Html>
  )
}

const fontFamily =
  '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'

const bodyStyle = {
  backgroundColor: "#f4f7f6",
  color: "#1e293b",
  fontFamily,
  margin: "0",
  padding: "32px 12px",
}

const containerStyle = {
  backgroundColor: "#ffffff",
  border: "1px solid #dce7e5",
  borderRadius: "8px",
  boxSizing: "border-box" as const,
  margin: "0 auto",
  maxWidth: "560px",
  width: "100%",
}

const contentStyle = {
  padding: "40px 36px 32px",
}

const brandRuleStyle = {
  border: "0",
  borderTop: "3px solid #00897b",
  margin: "0 0 16px",
  width: "32px",
}

const brandStyle = {
  color: "#334155",
  fontSize: "13px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "20px",
  margin: "0 0 32px",
  textTransform: "uppercase" as const,
}

const footerRuleStyle = {
  border: "0",
  borderTop: "1px solid #dce7e5",
  margin: "36px 0 18px",
... [5087 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(p, old, new, n=1):
    f=pathlib.Path(p); s=f.read_text()
    assert s.count(old)==n, (p, old, s.count(old))
    f.write_text(s.replace(old,new))
M='backend/app/models.py'
sub(M,'''# Generic message
class Message''','''# Where the caller stands, in numbers. Archived items count nowhere
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Generic message
class Message''')
sub(M,'''    comment_deleted = "comment_deleted"
''','''    comment_deleted = "comment_deleted"
    transferred = "transferred"
''')

C='backend/app/crud.py'
sub(C,'''def wants_notification(recipient: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to mail this person about something `actor_id` did.

    Every mail except those about the account itself asks here first.''','''def wants_notification(recipient: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether to mail this person about something `actor_id` did; None for a mail
    that is about nothing anybody did, such as a reminder.

    Every mail except those about the account itself asks here first.''')
sub(C,'''def get_item_accesses(''','''def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Filter for the items this user has a share on.
    """
    return exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == user_id,
    )


def is_own_or_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Filter for the items that belong to this user or are shared with them.
    """
    return or_(col(Item.owner_id) == user_id, is_shared_with(user_id))


def get_item_accesses(''')
sub(C,'''    lock_item_for_change(session=session, item_id=item_id)
    insert_statement = (''','''    db_item = lock_item_for_change(session=session, item_id=item_id)
    # Again under the lock: the item may have been handed to this person since
    # the route looked, and an owner never has a share
    if db_item is not None and db_item.owner_id == user_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )
    insert_statement = (''')
sub(C,'''def create_item_comment(''','''def transfer_item(
    *,
    session: Session,
    item_id: uuid.UUID,
    new_owner_id: uuid.UUID,
    actor: User,
) -> tuple[Item, User] | None:
    """
    Hand the item to another owner; the previous owner keeps it with `edit`.
    Return None if it no longer exists, else the item and the previous owner.
    """
    item = session.get(Item, item_id)
    if item is None:
        return None
    # Both accounts before the item, as delete_user does, so that neither is
    # deleted halfway and the two cannot deadlock. In id order, so that two
    # handovers cannot either
    for user_id in so
... [14340 more characters]
````
<details><summary>result, 1732 chars</summary>

````
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/test_api_rules.py
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/item_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
top:0;margin-right:0;margin-bottom:18px;margin-left:0">These items assigned to you on <!-- -->{{ project_name }}<!-- --> are overdue or due today:</p>{% for item in items %}<table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td><p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px
700;line-height:22px;word-break:break-all">{{ item.due_on }}</span></p></td></tr></tbody></table>{% endfor %}<p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right
      1 item_reminder.html:{% endfor %}
      1 item_reminder.html:{% for item in items %}
      1 item_reminder.html:{{ item.due_on }}
      1 item_reminder.html:{{ item.title }}
      3 item_reminder.html:{{ link }}
      5 item_reminder.html:{{ project_name }}
      1 item_transferred.html:{{ item_title }}
      3 item_transferred.html:{{ link }}
      5 item_transferred.html:{{ project_name }}
      1 item_transferred.html:{{ transferred_from }}
````
</details>

The export added only the two new templates. Now the tests; first a look at the existing notice test.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "ends_with_the_notice" -B25 -A20 tests/api/routes/test_mail_settings.py
````
<details><summary>result, 1609 chars</summary>

````
149-    superuser_token_headers: dict[str, str],
150-    mails: dict[str, MagicMock],
151-) -> None:
152-    user = create_random_user(db)
153-    switch_off(client, headers_for(client, db, user))
154-
155-    client.post(f"{API}/password-recovery/{user.email}")
156-    mails["login"].assert_called_once()
157-    assert NOTICE not in mails["login"].call_args.kwargs["html_content"]
158-
159-    response = client.post(
160-        f"{API}/users/",
161-        headers=superuser_token_headers,
162-        json={"email": random_email(), "password": random_lower_string()},
163-    )
164-    assert response.status_code == 200
165-    mails["users"].assert_called_once()
166-    assert NOTICE not in mails["users"].call_args.kwargs["html_content"]
167-
168-
169-def visible_text(content: str) -> str:
170-    text = re.sub(r"<!--.*?-->|<[^>]*>", " ", content, flags=re.DOTALL)
171-    return " ".join(unescape(text).split())
172-
173-
174:def test_every_mail_that_can_be_switched_off_ends_with_the_notice() -> None:
175-    """
176-    A new template is one that can be switched off, unless it is added to the
177-    account mails here.
178-    """
179-    account_mails = {"new_account.html", "reset_password.html"}
180-    templates = list((Path(utils.__file__).parent / "email-templates").iterdir())
181-    assert len(templates) >= 5
182-    for template in templates:
183-        text = visible_text(template.read_text())
184-        if template.name in account_mails:
185-            assert NOTICE not in text, template.name
186-        else:
187-            assert text.endswith(NOTICE), template.name
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_overview.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app.core.config import settings
from app.models import Item, ItemComment, User, get_datetime_utc
from tests.api.routes.test_tasks import People, make_item, share

API = settings.API_V1_STR
OVERVIEW = f"{API}/overview/"
REMINDERS = f"{API}/overview/reminders"

# 22:00 on 10 May in Auckland, 00:00 on 11 May in Kiritimati, 23:00 on 9 May
# in Pago Pago
NOW = datetime(2030, 5, 10, 10, 0, tzinfo=UTC)


@pytest.fixture(autouse=True)
def mails() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.overview.send_email", return_value=True) as send,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield send


@pytest.fixture
def people(client: TestClient, db: Session) -> People:
    return People(client, db)


@pytest.fixture
def now() -> Generator[None]:
    with patch("app.crud.get_datetime_utc", return_value=NOW):
        yield


@pytest.fixture
def nothing_due(db: Session) -> None:
    """Other tests leave dated items behind, which would be reminded too."""
    db.exec(update(Item).where(col(Item.due_on).is_not(None)).values(due_on=None))
    db.commit()


def overview(client: TestClient, people: People, user: User) -> dict[str, Any]:
    response = client.get(OVERVIEW, headers=people.headers(user))
    assert response.status_code == 200
    result: dict[str, Any] = response.json()
    return result


def comment(
    db: Session, item: Item, author_id: uuid.UUID | None, at: datetime | None = None
) -> None:
    db.add(
        ItemComment(
            item_id=item.id,
            author_id=author_id,
            text="Hello",
            created_at=at or get_datetime_utc(),
        )
    )
    db.commit()


def test_overview_counts_own_and_shared_items(
    client: TestClient, db: Session, people: People
) -> None:
    for is_superuser in (False, True):
        me, other = people.new(is_superuser=is_superuser), people.new()
        make_item(db, me)
        for permission in ("view", "edit"):
            share(db, make_item(db, other), me, permission)
        share(db, make_item(db, me), other)
        make_item(db, other)
        make_item(db, me, archived_at=get_datetime_utc())
        share(db, make_item(db, other, archived_at=get_datetime_utc()), me)

        assert overview(client, people, me) == {
            "items": 4,
            "overdue": 0,
            "due_this_week": 0,
            "new_comments": 0,
        }


@pytest.mark.usefixtures("now")
@pytest.mark.parametrize(
    ("zone", "today"),
    [
        ("Pacific/Kiritimati", date(2030, 5, 11))
... [14184 more characters]
````
<details><summary>result, 663 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: b0e8o8vx0). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/9d32f128-fd84-46a8-a57d-53db0d1f16ae/tasks/b0e8o8vx0.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**16. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/9d32f128-fd84-46a8-a57d-53db0d1f16ae/tasks/b0e8o8vx0.output; ps aux | grep -E "pytest|mypy" | grep -v grep | head; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 2441 chars</summary>

````
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 5 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_overview.py: 8 warnings
tests/api/routes/test_tasks.py: 35 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 22 warnings
tests/api/routes/test_item_comments.py: 31 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_transfer.py: 8 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_overview.py: 11 warnings
tests/api/routes/test_tasks.py: 40 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_archived_item_refuses_every_change
1 failed, 238 passed, 387 warnings in 159.31s (0:02:39)
Success: no issues found in 24 source files
All checks passed!
All checks passed!
41 files already formatted

[exited with code 0]
  pid  | state  | wait_event_type | ?column? |                                                           left                                                            
-------+--------+-----------------+----------+---------------------------------------------------------------------------------------------------------------------------
 17942 | active |                 | 00:00:00 | select pid,state,wait_event_type,now()-query_start,left(query,150) from pg_stat_activity where datname=current_database()
(1 row)
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_archived_item_refuses_every_change" -B30 -A50 tests/api/routes/test_item_archive.py
````
<details><summary>result, 3805 chars</summary>

````
195-            url = path
196-            for name, value in ids.items():
197-                url = url.replace(name, value)
198-            body = {"email": cast.users["stranger"].email, "permission": "view"}
199-            response = client.request(
200-                method, url, headers=cast.headers["edit"], json=body
201-            )
202-            assert response.status_code == 403, (method, path)
203-            tried += 1
204-    assert tried >= 5
205-    for body in (
206-        {"assignee_id": str(cast.users["edit"].id)},
207-        {"due_on": "2030-01-01"},
208-    ):
209-        response = client.put(cast.url, headers=cast.headers["edit"], json=body)
210-        assert response.status_code == 403, body
211-    assert state(db, cast.item_id) == before
212-
213-    response = client.put(
214-        cast.url,
215-        headers=cast.headers["edit"],
216-        json={
217-            "archived_at": get_datetime_utc().isoformat(),
218-            "owner_id": str(cast.users["edit"].id),
219-        },
220-    )
221-    assert response.status_code == 200
222-    assert state(db, cast.item_id) == before
223-
224-
225:def test_archived_item_refuses_every_change(
226-    client: TestClient, db: Session, send_email: MagicMock
227-) -> None:
228-    """
229-    Every address under an item that is not a GET has to answer 409, except
230-    restoring, deleting and archiving again, which changes nothing.
231-    """
232-    cast = Cast(client, db)
233-    client.post(f"{cast.url}/archive", headers=cast.headers["owner"])
234-    before = state(db, cast.item_id)
235-    allowed = {
236-        ("delete", f"{ITEMS}/{{id}}"),
237-        ("post", f"{ITEMS}/{{id}}/archive"),
238-        ("post", f"{ITEMS}/{{id}}/restore"),
239-    }
240-    requests: list[tuple[str, str, str, dict[str, str] | None]] = []
241-    shares = f"{cast.url}/shares"
242-    for who in ("owner", "superuser"):
243-        requests += [
244-            (who, "put", cast.url, {"title": "Changed"}),
245-            # Nothing would change, it is refused all the same
246-            (who, "put", cast.url, {}),
247-            # A new share, a new permission, the same permission
248-            (who, "post", shares, {"email": cast.users["stranger"].email}),
249-            (who, "post", shares, {"email": cast.users["view"].email, "p": "edit"}),
250-            (who, "post", shares, {"email": cast.users["view"].email}),
251-            # Refusals that would come later give way to the 40
... [1305 more characters]
````
</details>

That test lists every write address under an item, so it rightly noticed the new one. I'll add the handover to it (409 on archived items), then rerun.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
f=pathlib.Path('tests/api/routes/test_item_archive.py'); s=f.read_text()
old='''            (who, "delete", f"{shares}/{uuid.uuid4()}", None),
        ]
'''
new='''            (who, "delete", f"{shares}/{uuid.uuid4()}", None),
            (who, "post", f"{cast.url}/transfer", {"email": random_email()}),
        ]
'''
assert s.count(old)==1; f.write_text(s.replace(old,new))
EOF
timeout 110 pytest -q tests/api/routes/test_item_archive.py tests/api/routes/test_item_transfer.py tests/api/routes/test_overview.py 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -30
````
<details><summary>result, 32 chars</summary>

````
45 passed, 82 warnings in 26.58s
````
</details>

Next, the check that the tests actually catch breakage: I break each stated property in the source, one at a time, and expect a failure.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
O='app/api/routes/overview.py'; I='app/api/routes/items.py'; C='app/crud.py'; U='app/utils.py'
M=[
(O,'timedelta(days=6), time.min','timedelta(days=7), time.min'),
(O,'timedelta(days=6), time.min','timedelta(days=5), time.min'),
(O,'ZoneInfo(current_user.time_zone)\n','ZoneInfo("UTC")\n'),
(O,'today = crud.today_for(current_user)','today = date(2030,5,10)'),
(O,'statement.where(not_archived, *filters)','statement.where(*filters)'),
(O,'            not_archived,\n            mine,','            mine,'),
(O,'            mine,\n            # Also','            # Also'),
(O,'.is_distinct_from(current_user.id)','!= current_user.id'),
(O,'col(ItemComment.author_id).is_distinct_from(current_user.id),\n',''),
(O,'mine = crud.is_own_or_shared_with(current_user.id)','mine = col(Item.owner_id) == current_user.id'),
(O,'overdue=count_items(assigned, col(Item.due_on) < today)','overdue=count_items(assigned, col(Item.due_on) <= today)'),
(O,'overdue=count_items(assigned, ','overdue=count_items('),
(O,'col(Item.due_on) >= today,','col(Item.due_on) > today,'),
(O,'timedelta(days=6),\n        ),','timedelta(days=7),\n        ),'),
(O,'            assigned,\n            col(Item.due_on) >= today','            col(Item.due_on) >= today'),
(O,'    dependencies=[Depends(get_current_active_superuser)],\n',''),
(O,'            col(Item.archived_at).is_(None),\n            col(Item.due_on).is_not','            col(Item.due_on).is_not'),
(O,'item.due_on <= crud.today_for(user)','item.due_on < crud.today_for(user)'),
(O,'item.due_on <= crud.today_for(user)','item.due_on <= crud.get_datetime_utc().date()'),
(O,'and crud.wants_notification(user, actor_id=None)',''),
(O,'.order_by(col(Item.due_on), ','.order_by(col(Item.due_on).desc(), '),
(O,'        logger.exception("Could not send an item reminder email")\n        return False','        raise'),
(O,'return send_email(','send_email('),
(U,'return bool(response and response.success)','return True'),
(U,'"title": html.escape(title)','"title": title'),
(I,'if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    # Before the lookup, so that an archived item answers 409 whatever is sent\n    crud.require_not_archived(item)\n    recipient','if not access:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    # x\n    crud.require_not_archived(item)\n    recipient'),
(I,'    crud.require_not_archived(item)\n    recipient = crud.get_user_by_email(session=session, email=transfer_in','    recipient = crud.get_user_by_email(session=session, email=transfer_in'),
(I,'crud.wants_notification(recipient, actor_id=current_user.id)','True'),
(I,'transferred_from=crud.display_name(previous_owner)','transferred_from=crud.display_name(current_user)'),
(I,'        except Exception:\n            logger.exception("Could not prepare the item transferred email")',
... [1237 more characters]
````
<details><summary>result, 476 chars</summary>

````
done 38
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M tests/api/test_api_rules.py
?? app/api/routes/overview.py
?? app/email-templates/item_reminder.html
?? app/email-templates/item_transferred.html
?? tests/api/routes/test_item_transfer.py
?? tests/api/routes/test_overview.py
?? ../packages/react-email/emails/item_reminder.tsx
?? ../packages/react-email/emails/item_transferred.tsx
````
</details>

All 38 mutations were caught. Now the spec graph.


**20. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; sed -n '/verification/,+20p' /opt/ursus/docs/node-types.md | head -40
````
<details><summary>result, 3449 chars</summary>

````
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (array, 1+, no strings) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).


... [949 more characters]
````
</details>

**21. Bash** 
````
cat > /tmp/graph.py <<'EOF'
import json, pathlib, subprocess
def u(*a): subprocess.run(['ursus',*a],check=True,cwd='/work/full-stack-fastapi-template')
def pt(names, f): return 'cd backend && pytest '+' '.join(f'{f}::{n}' for n in names.split())
O='tests/api/routes/test_overview.py'; T='tests/api/routes/test_item_transfer.py'
u('new','feature','OVERVIEW','--title','Overview and reminders','--description','Where people stand, in numbers, and the morning reminder about what is due. Backend only (backend/); all paths are below /api/v1.','--parent','APP')
u('new','feature','HANDOVER','--title','Handing items over','--description','An item is given to another owner. Backend only (backend/); all paths are below /api/v1.','--parent','APP')

u('new','behavior','OVER-01','--title','The overview in numbers','--parent','OVERVIEW',
 '--expectation','When someone calls GET /overview/, they get 200 with {items, overdue, due_this_week, new_comments}: items that belong to them or are shared with them; items assigned to them that are overdue; items assigned to them that are due today or in the six days after; comments that others wrote in the last seven days on items that belong to them or are shared with them.',
 '--constraint','Archived items and their comments count in none of the four (DOM-ARCHIVE). Being a superuser adds nothing to any of them (DOM-COMMENT-PRIVACY).',
 '--constraint',"Decision: the last seven days are calendar days where the caller is (DOM-DAYS), today and the six before, not the last 168 hours.",
 '--constraint','Comments without an author (deleted account) were written by others and count.',
 '--constraint','Routes in app/api/routes/overview.py; response model OverviewPublic. crud.is_own_or_shared_with selects the items, as for GET /items/?scope=all.',
 '--link','depends_on:DM-TASK','--link','depends_on:DM-COMMENT','--link','depends_on:DM-SHARE',
 '--verification',pt('test_overview_counts_own_and_shared_items test_overview_counts_what_is_due_where_the_caller_is test_overview_counts_comments_of_others_in_seven_days test_overview_tells_superusers_nothing_about_others_comments',O),
 '--assert','items: own and shared (view or edit) each once, for superusers too; not others, not archived',
 '--assert',"overdue: assigned to the caller and due before the caller's today; due_this_week: today and the six days after; neither counts archived or unassigned items",
 '--assert',"new_comments: by others (deleted accounts too) since the start of the day six days ago in the caller's zone; not one's own, not on archived or inaccessible items",
 '--assert','an unrelated superuser counts no comments')

u('new','behavior','REMIND-01','--title','The morning reminder','--parent','OVERVIEW',
 '--expectation','When a superuser (the scheduler) calls POST /overview/reminders, everyone who has items assigned to them that are overdue or due today gets one mail that lists the titles and days of those items, and the answer is 200 with {sent}, the number of mails that we
... [6869 more characters]
````
<details><summary>result, 1145 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/REMIND-01.json
created nodes/behaviors/TRANSFER-01.json
created nodes/behaviors/TRANSFER-02.json
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DOM-ACCESS, DEC-MAIL, DOM-HISTORY, POL-MAIL, OVERVIEW, HANDOVER, OVER-01, REMIND-01, TRANSFER-01, TRANSFER-02
Changed, but not in what they say: DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions	binds 47 nodes
DOM-ACCESS	Item access levels	binds 47 nodes
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04, TASK-02
DOM-HISTORY	An item's history is complete	binds 47 nodes
POL-MAIL	Mails people can switch off, and mails about their own doing	binds 47 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
0 finding(s)
components: 1 (largest 64 node(s))
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context OVER-01 REMIND-01 TRANSFER-01 TRANSFER-02 | head -150; python - <<'E'
import json,glob
c=set()
for f in glob.glob('specgraph/nodes/*/*.json'):
    for v in json.load(open(f)).get('verification',[]): c.add(v['command'])
for x in sorted(c):
    if 'pytest' not in x: print(x)
E
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
# OVER-01 [behavior]: The overview in numbers

{
  "expectation": "When someone calls GET /overview/, they get 200 with {items, overdue, due_this_week, new_comments}: items that belong to them or are shared with them; items assigned to them that are overdue; items assigned to them that are due today or in the six days after; comments that others wrote in the last seven days on items that belong to them or are shared with them.",
  "constraints": [
    "Archived items and their comments count in none of the four (DOM-ARCHIVE). Being a superuser adds nothing to any of them (DOM-COMMENT-PRIVACY).",
    "Decision: the last seven days are calendar days where the caller is (DOM-DAYS), today and the six before, not the last 168 hours.",
    "Comments without an author (deleted account) were written by others and count.",
    "Routes in app/api/routes/overview.py; response model OverviewPublic. crud.is_own_or_shared_with selects the items, as for GET /items/?scope=all."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_overview.py::test_overview_counts_own_and_shared_items tests/api/routes/test_overview.py::test_overview_counts_what_is_due_where_the_caller_is tests/api/routes/test_overview.py::test_overview_counts_comments_of_others_in_seven_days tests/api/routes/test_overview.py::test_overview_tells_superusers_nothing_about_others_comments",
      "asserts": [
        "items: own and shared (view or edit) each once, for superusers too; not others, not archived",
        "overdue: assigned to the caller and due before the caller's today; due_this_week: today and the six days after; neither counts archived or unassigned items",
        "new_comments: by others (deleted accounts too) since the start of the day six days ago in the caller's zone; not one's own, not on archived or inaccessible items",
        "an unrelated superuser counts no comments"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DOM-HISTORY [inherited], DOM-ARCHIVE [inherited], DOM-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], DOM-ASSIGNEE [inherited], DOM-DAYS [inherited]
Depends on: DM-COMMENT, DM-SHARE, DM-TASK
Within: OVERVIEW, APP (2 hops)

# REMIND-01 [behavior]: The morning reminder

{
  "expectation": "When a superuser (the scheduler) calls POST /overview/reminders, everyone who has items assigned to them that are overdue or due today gets one mail that lis
... [7539 more characters]
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template; sed -i 's/delete the item share it on (manage shares) or hand it over,/delete the item, share it on (manage shares) or hand it over,/' specgraph/nodes/domain/DOM-ACCESS.json; grep -c "delete the item, share it on" specgraph/nodes/domain/DOM-ACCESS.json; ursus fmt; ursus fmt --check; ursus check --strict
cd backend; (timeout 580 pytest -q -p no:warnings 2>&1 | tail -5); mypy app; ty check app; ruff check app tests scripts 2>&1 | tail -3; ruff format app --check; alembic check 2>&1 | tail -2; cd ..; bun run --filter emails lint 2>&1 | tail -5; git status --short
````
<details><summary>result, 1869 chars</summary>

````
1
0 file(s) changed
ok: 0 error(s), 0 warning(s)
........................................................................ [ 30%]
........................................................................ [ 60%]
........................................................................ [ 90%]
.......................                                                  [100%]
239 passed in 179.05s (0:02:59)
Success: no issues found in 24 source files
All checks passed!
All checks passed!
24 files already formatted
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
emails lint: Checked 16 files in 16ms. No fixes applied.
emails lint: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_archive.py
 M backend/tests/api/test_api_rules.py
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/domain/DOM-HISTORY.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-MAIL.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_reminder.html
?? backend/app/email-templates/item_transferred.html
?? backend/tests/api/routes/test_item_transfer.py
?? backend/tests/api/routes/test_overview.py
?? packages/react-email/emails/item_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/REMIND-01.json
?? specgraph/nodes/behaviors/TRANSFER-01.json
?? specgraph/nodes/behaviors/TRANSFER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**24. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Repository: `app.utils.send_email` returned nothing, and the mail library does not raise when the server refuses a mail, so failures could not be counted for `{"sent": n}`. Wanted a result; made it return whether the server took the mail.
- (minor) Repository: the full `pytest` run takes about 3 minutes, longer than my shell's default timeout of 2 minutes; the first run moved to the background. Reran with a longer timeout.
- (minor) Guess: "from whom" in the handover mail could be the previous owner or whoever did the handover (they differ for superusers). Chose the previous owner; MAIL-01 names the caller for shares.
- (minor) Guess: "the last seven days" read as seven calendar days in the reader's zone (DOM-DAYS), not 168 hours.
EOF
cd /work/full-stack-fastapi-template; git add -A; git commit -q -F - <<'EOF'
Add the overview, morning reminders and handing items over

GET /overview/, POST /overview/reminders and POST /items/{id}/transfer,
with two new mails, a 'transferred' history action and their spec nodes
(OVER-01, REMIND-01, TRANSFER-01, TRANSFER-02).

send_email now returns whether the mail server took the mail, and sharing
refuses under the item lock to give the owner a share, since an item's
owner can now change.

Open decisions:
- "Last seven days" is today and the six before where the reader is, not 168 hours (OVER-01)
- Archived items and their comments count nowhere and are not reminded (OVER-01, REMIND-01)
- Superusers' numbers cover only own and shared items (OVER-01)
- Reminders are sent within the request so that "sent" counts real deliveries, not in the background (REMIND-01)
- A superuser calling the reminders gets their own; every call sends again (REMIND-01)
- The handover mail names the previous owner, not the superuser who did it; the previous owner gets no mail (TRANSFER-02)
- Archived items cannot be handed over (409); deactivated addresses give 404 (TRANSFER-01)
- The assignee and other shares stay through a handover (TRANSFER-01)
EOF
git status --short; git log --stat --oneline -1 | tail -5; ursus sync --code backend/app packages/react-email
````
<details><summary>result, 338 chars</summary>

````
 specgraph/nodes/features/HANDOVER.json            |  13 +
 specgraph/nodes/features/OVERVIEW.json            |  13 +
 specgraph/nodes/policies/POL-BACKEND.json         |   6 +-
 specgraph/nodes/policies/POL-MAIL.json            |   2 +-
 28 files changed, 1172 insertions(+), 22 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

I've built all three: `GET /overview/`, `POST /overview/reminders` and `POST /items/{id}/transfer`. It's committed as one commit, with the two new mail templates and the spec graph updated to match.

**What you get**
- **Overview:** the four numbers. Days are counted in the reader's own time zone.
- **Reminders:** one mail per person listing what's overdue or due today. A failing address doesn't stop the others, and `sent` counts only mails the mail server accepted.
- **Handing over:** the new owner gets the item and a mail, and the previous owner keeps `edit`. It shows in the item's history as `transferred`.

**Two changes to existing behaviour**
- The mail-sending function now reports whether the server took the mail. Before, a refused mail looked the same as a delivered one.
- Because an item's owner can now change, sharing checks again that it isn't giving the owner a share.

**What I decided for you**
- "The last seven days" means today and the six days before, not the past 168 hours.
- Archived items and their comments aren't counted or reminded about, and archived items can't be handed over (409).
- A superuser's overview covers only their own and shared items.
- Reminders are sent during the request rather than in the background, so `sent` can be accurate. With many failing or slow addresses, the scheduler's call will take longer.
- Calling reminders twice sends the mails twice. A superuser calling it also gets their own reminder.
- The handover mail names the **previous owner**, even when a superuser did the handover. If you meant whoever did it, that's a one-line change.
- A deactivated address gives 404 on handover. The assignee and other people's shares stay as they were.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 239 passed |
| `mypy app`, `ty check app`, `ruff` check and format | clean |
| `alembic check` | no new migration needed |
| Email template lint | clean |
| `ursus check --strict`, `ursus sync` | ok |
| Deliberately breaking the new code, 38 ways | the new tests caught every one |

The extra locking that protects a handover while an account is being deleted has no concurrency test. The work log is in `/work/handoff/worklog.md`.
