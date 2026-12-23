# 3 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls -a . backend specgraph specgraph/nodes .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 10778 chars</summary>

````
4bb32d4 Add comments on items and a setting for notification mails
3ced760 Add archiving of items
2b987e5 Add item history and stop showing other people's email addresses
c7c2a96 Initial commit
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
.pytest_cache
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

specgraph/nodes:
.
..
behaviors
data-models
decisions
domain
features
policies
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
    - **Two nodes contradict each oth
... [8278 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; ls specgraph/nodes/*; git log -3 --format='%B----'
````
<details><summary>result, 12103 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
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
      "path": "nodes/behaviors/ITEM-06.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-07",
      "path": "nodes/behaviors/ITEM-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-01",
      "path": "nodes/behaviors/MANAGE-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-02",
      "path": "nodes/behaviors/MANAGE-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-03",
      "path": "nodes/behaviors/MANAGE-03.json",
      "expectedType": "behavior"

... [9603 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls -R app tests; cat pyproject.toml; cat app/models.py app/crud.py app/api/routes/items.py app/api/main.py app/api/deps.py
````
<details><summary>result, 2226 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tool-results/bjfsv3ie5.txt

Preview (first 2KB):
app:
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

app/alembic:
README
env.py
script.py.mako
versions

app/alembic/versions:
11a613ebbd22_add_archived_at_to_item.py
1a31ce608336_add_cascade_delete_relationships.py
4f201ece2e4a_add_itemevent_table.py
9c0a54914c78_add_max_length_for_string_varchar_.py
a80889f28b8b_add_comments_and_email_notifications.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

app/api:
__init__.py
deps.py
main.py
routes

app/api/routes:
__init__.py
item_comments.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py

app/core:
__init__.py
config.py
db.py
security.py

app/email-templates:
item_commented.html
item_shared.html
new_account.html
reset_password.html
test_email.html

app/frontend:
index.html

tests:
__init__.py
api
conftest.py
crud
scripts
utils

tests/api:
__init__.py
routes
test_api_rules.py

tests/api/routes:
__init__.py
test_item_archive.py
test_item_comments.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_names.py
test_notifications.py
test_private.py
test_users.py

tests/crud:
__init__.py
test_user.py

tests/scripts:
__init__.py

tests/utils:
__init__.py
item.py
user.py
utils.py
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat app/models.py; cat app/crud.py
````
<details><summary>result, 21128 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import DateTime, true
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
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        # Left out means unchanged; an explicit null is not a setting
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
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def display_name(self) -> str:
        return get_display_name(self)


FORMER_MEMBER = "Former member"


d
... [18628 more characters]
````
</details>

**5. Bash** 
````
cat app/api/routes/items.py app/api/main.py app/api/deps.py app/api/routes/item_shares.py
````
<details><summary>result, 14680 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    get_display_name,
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
    archived: bool = False,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you.

    Archived items are left out; with `archived` only they are returned.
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

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(
... [12180 more characters]
````
</details>

**6. Bash** 
````
cat app/api/routes/users.py app/utils.py app/api/routes/item_comments.py app/api/routes/private.py; cat app/email-templates/item_shared.html app/email-templates/item_commented.html
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tool-results/bdxu7z0a7.txt

Preview (first 2KB):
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
    UserMePublic,
    UserPublic,
    UserRegister,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.utils import generate_new_account_email, send_email

router = APIRouter(prefix="/users", tags=["users"])


def to_public(user: User, viewer: User) -> UserPublic:
    """
    The user as `viewer` may see it: nobody else's email address.
    """
    public = UserPublic.model_validate(user)
    if user.id != viewer.id:
        public.email = None
    return public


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

    users_public = [to_public(user, current_user) for user in users]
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd ../specgraph/nodes; python -I - <<'E'
import json,glob
for f in sorted(glob.glob('*/*.json')):
    d=json.load(open(f))
    if d.get('type') in('feature',):
        print(f, json.dumps({k:v for k,v in d.items() if k not in('metadata',)}))
    elif f.split('/')[0] in('policies','decisions','domain','data-models'):
        print(f, json.dumps({k:v for k,v in d.items() if k not in('metadata','verification')}))
E
````
<details><summary>result, 16187 chars</summary>

````
data-models/DM-ARCHIVE.json {"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": "DM-ARCHIVE", "type": "data_model", "title": "Item.archived_at", "statement": "`Item.archived_at` (app/models.py): timezone aware, nullable, null exactly while the item is not archived, else the time it was archived. `ItemPublic.archived_at` is in every returned item. No create or update body sets it."}
data-models/DM-COMMENT.json {"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": "DM-COMMENT", "type": "data_model", "title": "ItemComment table", "statement": "Table model `ItemComment` (table `itemcomment`) in app/models.py: id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); author_id (FK user.id, ondelete SET NULL, nullable, indexed); text String(2000), not null; created_at timezone aware, not null. No ORM relationships."}
data-models/DM-EVENT.json {"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": "DM-EVENT", "type": "data_model", "title": "ItemEvent table", "statement": "Table model `ItemEvent` (table `itemevent`) in app/models.py: id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id (FK user.id, ondelete SET NULL, nullable, indexed), the person who did it; action `ItemAction` (created, changed, shared, permission_changed, unshared, archived, restored) stored as String(20); created_at timezone aware, not null. No ORM relationships."}
data-models/DM-NOTIFY.json {"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": "DM-NOTIFY", "type": "data_model", "title": "User.email_notifications", "statement": "`User.email_notifications` (app/models.py): boolean, not null, true by default, also for accounts that existed before. It is on the table model only, not in UserBase, so no superuser body sets it."}
data-models/DM-SHARE.json {"id": "DM-SHARE", "type": "data_model", "title": "ItemShare table", "statement": "New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.", "constraints": ["Define no ORM Relationship between ItemShare and Item or User: rows are removed by 
... [13687 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/test_api_rules.py
````
<details><summary>result, 2242 chars</summary>

````
"""
Rules for every endpoint beyond the ones that existed when they were introduced.
"""

from typing import Any

from app.main import app

# These stay as they are. Never add a new endpoint here.
EXISTING = {
    ("get", "/api/v1/items/"),
    ("get", "/api/v1/items/{id}/shares"),
    ("get", "/api/v1/users/"),
    ("post", "/api/v1/items/"),
    ("post", "/api/v1/items/{id}/shares"),
    ("post", "/api/v1/login/access-token"),
    ("post", "/api/v1/login/test-token"),
    ("post", "/api/v1/password-recovery-html-content/{email}"),
    ("post", "/api/v1/password-recovery/{email}"),
    ("post", "/api/v1/private/users/"),
    ("post", "/api/v1/reset-password/"),
    ("post", "/api/v1/users/"),
    ("post", "/api/v1/users/signup"),
    ("post", "/api/v1/utils/test-email/"),
}

# New POST endpoints that create nothing, and so need not answer 201
NOT_CREATING: set[tuple[str, str]] = {
    ("post", "/api/v1/items/{id}/archive"),
    ("post", "/api/v1/items/{id}/restore"),
}


def new_operations() -> list[tuple[str, str, dict[str, Any]]]:
    return [
        (method, path, operation)
        for path, operations in app.openapi()["paths"].items()
        for method, operation in operations.items()
        if (method, path) not in EXISTING
    ]


def test_new_lists_give_at_most_100() -> None:
    limited = []
    for method, path, operation in new_operations():
        schema = operation["responses"].get("200", {}).get("content", {})
        ref = str(schema.get("application/json", {}).get("schema", {}))
        parameters = {p["name"]: p["schema"] for p in operation.get("parameters", [])}
        # List responses are {data, count} models, named ...sPublic
        if method == "get" and ("sPublic" in ref or "limit" in parameters):
            assert parameters["limit"]["maximum"] == 100, path
            assert parameters["limit"]["default"] <= 100, path
            limited.append(path)
    assert "/api/v1/items/{id}/history" in limited
    assert "/api/v1/items/{id}/comments" in limited


def test_new_creations_answer_201() -> None:
    for method, path, operation in new_operations():
        if method == "post" and (method, path) not in NOT_CREATING:
            assert "201" in operation["responses"], path
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 90,400p app/api/routes/users.py
````
<details><summary>result, 4934 chars</summary>

````
            html_content=email_data.html_content,
        )
    return to_public(user, current_user)


@router.patch("/me", response_model=UserMePublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != current_user.id:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )
    user_data = user_in.model_dump(exclude_unset=True)
    current_user.sqlmodel_update(user_data)
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return current_user


@router.patch("/me/password", response_model=Message)
def update_password_me(
    *, session: SessionDep, body: UpdatePassword, current_user: CurrentUser
) -> Any:
    """
    Update own password.
    """
    verified, _ = verify_password(body.current_password, current_user.hashed_password)
    if not verified:
        raise HTTPException(status_code=400, detail="Incorrect password")
    if body.current_password == body.new_password:
        raise HTTPException(
            status_code=400, detail="New password cannot be the same as the current one"
        )
    hashed_password = get_password_hash(body.new_password)
    current_user.hashed_password = hashed_password
    session.add(current_user)
    session.commit()
    return Message(message="Password updated successfully")


@router.get("/me", response_model=UserMePublic)
def read_user_me(current_user: CurrentUser) -> Any:
    """
    Get current user.
    """
    return current_user


@router.delete("/me", response_model=Message)
def delete_user_me(session: SessionDep, current_user: CurrentUser) -> Any:
    """
    Delete own user.
    """
    if current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    crud.delete_user(session=session, db_user=current_user, actor_id=current_user.id)
    return Message(message="User deleted successfully")


@router.post("/signup", response_model=UserPublic)
def register_user(session: SessionDep, user_in: UserRegister) -> Any:
    """
    Create new user without the need to be logged in.
    """
    user = crud.get_user_by_email(session=session, email=user_in.email)
    if user:
   
... [2434 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/private.py; cat app/api/routes/item_comments.py | sed -n 30,90p
````
<details><summary>result, 8296 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / template_name
    ).read_text()
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")


def generate_test_email(email_to: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Test email"
    html_content = render_email_template(
        template_name="test_email.html",
        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": email,
      
... [5796 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; python -I - <<'E'
import json,glob
ids="ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 NOTIFY-01 NOTIFY-02 MAIL-01 ARCH-03 HIST-05 MANAGE-05 MANAGE-06 DATA-02".split()
for i in ids:
    d=json.load(open(f'behaviors/{i}.json'))
    d.pop('$schema',None); d.pop('metadata',None)
    print(json.dumps(d))
E
````
<details><summary>result, 12246 chars</summary>

````
{"id": "ITEM-01", "type": "behavior", "title": "Shared users can read the item", "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit", "asserts": ["shares inserted directly as ItemShare rows", "asserts 200, access view/edit", "the existing test_read_item_not_enough_permissions covers the stranger"]}], "links": {"depends_on": ["DM-SHARE"]}}
{"id": "ITEM-02", "type": "behavior", "title": "Edit permission allows changing the item", "expectation": "When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden", "asserts": ["the second re-reads the row and finds title and description unchanged"]}], "constraints": ["The owner_id of the item does not change."], "links": {"depends_on": ["DM-SHARE"]}}
{"id": "ITEM-03", "type": "behavior", "title": "Shared users cannot delete the item", "expectation": "When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_delete_item_shared_forbidden", "asserts": ["for both permissions: 403, item row and ItemShare row still exist"]}], "links": {"depends_on": ["DM-SHARE"]}}
{"id": "ITEM-04", "type": "behavior", "title": "Every returned item says what the caller may do", "expectation": "Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field", "asserts": ["owner gets owner from POST, GET one, PUT and list", "a recipient gets view/edit from GET one and list", "a superuser gets owner on another user's item"]}], "constraints": ["`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, upda
... [9746 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/package.json; ls packages/react-email packages/react-email/*; cat packages/react-email/emails/item_shared.tsx; tail -20 backend/tests/utils/user.py; cat backend/tests/conftest.py; sed -n 1,80p backend/tests/api/routes/test_notifications.py; ls backend/scripts scripts; grep -n "time\|tz" backend/Dockerfile
````
<details><summary>result, 7522 chars</summary>

````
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
      can_switch_off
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
  lineHeight: "26p
... [5022 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; head -5 backend/Dockerfile; which bun; bun --version; (cd backend; alembic heads; sed -n 1,75p tests/api/routes/test_item_history.py); cd specgraph/nodes/behaviors; python -I -c "
import json
for i in ['HIST-01','HIST-02','HIST-03','HIST-04','HIST-06','ARCH-01','ARCH-02']:
    d=json.load(open(i+'.json'));print(i,d['expectation'],d.get('constraints'))
"; python -I -c "import zoneinfo;s=zoneinfo.available_timezones();print(len(s),[x for x in ('localtime','Factory','posixrules','UTC') if x in s])"
````
<details><summary>result, 4056 chars</summary>

````
FROM oven/bun:1 AS frontend-build

WORKDIR /app

COPY package.json bun.lock /app/
/root/.bun/bin/bun
1.4.4
a80889f28b8b (head)
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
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

HIST-01 When a database at revision c7da77eb8a43 is upgraded to head the itemevent table is created empty, so existing items start without history, and downgrading to c7da77eb8a43 removes it so that a second upgrade succeeds. ["The revision with down_revision 'c7da77eb8a43' only creates and drops itemevent; no rows are backfilled."]
HIST-02 When a user who can open the item calls GET /items/{id}/history, they
... [1556 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'E'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    s = s.replace(old, new, count)
    open(f, "w").write(s)

M = "app/models.py"
sub(M, "from datetime import UTC, datetime\nfrom enum import StrEnum\n", "from datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(M, '''    email_notifications: bool | None = None

    @field_validator("email_notifications")''', '''    email_notifications: bool | None = None
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str | None) -> str:
        # Left out means unchanged; null is no time zone
        if value is None or value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")''')
sub(M, '''class UpdatePassword(SQLModel):''', '''class UpdatePassword(SQLModel):''')
sub(M, '''# Shared properties
class UserBase''', '''# The names a person may choose. The two left out name the server's own zone
# and no zone at all.
TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})


# Shared properties
class UserBase''')
sub(M, '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''', '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # The IANA name of the zone whose days this person lives by
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(M, '''class UserMePublic(UserPublic):
    email_notifications: bool
''', '''class UserMePublic(UserPublic):
    email_notifications: bool
    time_zone: str
''')
sub(M, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(M, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''', '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(M, '''    owner: User | None = Relationship(back_populates="items")''', '''    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
    # The owner or somebody with an edit share, who is in charge of the item
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=T
... [16343 more characters]
````
<details><summary>result, 457 chars</summary>

````
email-templates
├── item_assigned.html
├── item_commented.html
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -c "switch these mails off" app/email-templates/item_assigned.html; alembic revision --autogenerate -m "Add item assignee and due date and user time zone" 2>&1 | tail -8; cat app/alembic/versions/*assignee*.py; cat app/alembic/versions/a80889*.py
````
<details><summary>result, 4162 chars</summary>

````
1
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.assignee_id'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.due_on'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_item_assignee_id' on '('assignee_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/562d3f2aefe3_add_item_assignee_and_due_date_and_user_.py ...  done
"""Add item assignee and due date and user time zone

Revision ID: 562d3f2aefe3
Revises: a80889f28b8b
Create Date: 2026-12-23 12:14:55.233740

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '562d3f2aefe3'
down_revision = 'a80889f28b8b'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.add_column('item', sa.Column('due_on', sa.Date(), nullable=True))
    op.create_index(op.f('ix_item_assignee_id'), 'item', ['assignee_id'], unique=False)
    op.create_foreign_key(None, 'item', 'user', ['assignee_id'], ['id'], ondelete='SET NULL')
    op.add_column('user', sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('user', 'time_zone')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'item', type_='foreignkey')
    op.drop_index(op.f('ix_item_assignee_id'), table_name='item')
    op.drop_column('item', 'due_on')
    op.drop_column('item', 'assignee_id')
    # ### end Alembic commands ###
"""
... [1662 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; f=$(ls app/alembic/versions/562d*); sed -i "s/op.create_foreign_key(None, 'item'/op.create_foreign_key('item_assignee_id_fkey', 'item'/; s/op.drop_constraint(None, /op.drop_constraint('item_assignee_id_fkey', /; /# WARNING: constraint/d; /# rendered.  Add/d; /# https:\/\/alembic.sql/d" $f; alembic upgrade head && alembic downgrade a80889f28b8b && alembic upgrade head && alembic check; grep -n "def test_.*migrat\|alembic" -r tests | head
cat > tests/api/routes/test_tasks.py <<'E'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime
from html import unescape
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.models import Item, ItemCreate, ItemEvent, User
from tests.api.routes.test_item_history import (
    API,
    ITEMS,
    headers_for,
    make_item,
    make_user,
    share,
)

TASKS = f"{API}/tasks/"
REFUSED = "The item cannot be assigned to this user"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """The assignment mail; emails count as enabled."""
    mock = MagicMock()
    with (
        patch("app.api.routes.items.send_email", mock),
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class People:
    """An item of `owner`, shared with `editor` (edit) and `viewer` (view)."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.owner = make_user(db, full_name="Olga Owner")
        self.editor = make_user(db, full_name="Edi Editor")
        self.viewer = make_user(db)
        self.as_owner = headers_for(client, db, self.owner)
        self.as_editor = headers_for(client, db, self.editor)
        self.as_viewer = headers_for(client, db, self.viewer)
        self.item = make_item(client, self.as_owner)
        self.url = f"{ITEMS}/{self.item}"
        share(client, self.as_owner, self.item, self.editor, "edit")
        share(client, self.as_owner, self.item, self.viewer, "view")


def put(
    client: TestClient, headers: dict[str, str], url: str, **body: Any
) -> dict[str, Any]:
    response = client.put(url, headers=headers, json=body)
    assert response.status_code == 200, response.text
    return dict(response.json())


def assignee_of(db: Session, item_id: str) -> uuid.UUID | None:
    db.expire_all()
    item = db.get(Item, uuid.UUID(item_id))
    assert item
    return item.assignee_id


def actions(db: Session, item_id: str) -> list[str]:
    statement = (
        select(ItemEvent.action)
        .where(ItemEvent.item_id == uuid.UUID(item_id))
        .order_by(col(ItemEvent.created_at))
    )
    return [str(action) for action in db.exec(statement).all()]


def test_se
... [12673 more characters]
````
<details><summary>result, 2604 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tasks/bq9qef16n.output]
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade a80889f28b8b -> 562d3f2aefe3, Add item assignee and due date and user time zone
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
tests/api/routes/test_item_archive.py:9:from alembic import command
tests/api/routes/test_item_archive.py:10:from alembic.config import Config
tests/api/routes/test_item_archive.py:413:def test_migration_adds_archived_at(db: Session) -> None:
tests/api/routes/test_item_archive.py:416:    config = Config("alembic.ini")
Command did not complete within its 120s timeout and was moved to the background (ID: bq9qef16n). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tasks/bq9qef16n.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is run
... [104 more characters]
````
</details>

**17. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tasks/bq9qef16n.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 5613 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade a80889f28b8b -> 562d3f2aefe3, Add item assignee and due date and user time zone
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 562d3f2aefe3 -> a80889f28b8b, Add item assignee and due date and user time zone
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  
... [3113 more characters]
````
</details>

**18. Bash** 
````
ps aux | grep -E "pytest|mypy|ruff" | grep -v grep | cut -c1-200; 
````
<details><summary>result, 171 chars</summary>

````
root         183 83.6  1.2 814036 208752 ?       Sl   12:15   2:24 /work/full-stack-fastapi-template/.venv/bin/python /work/full-stack-fastapi-template/.venv/bin/pytest -q
````
</details>

**19. Bash** 
````
sleep 118; tail -5 /tmp/claude-0/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tasks/bq9qef16n.output
````

**20. Bash** 
````
sleep 119; grep -E "passed|failed|^FAILED|^E |Success|error|All checks" /tmp/claude-0/-work-full-stack-fastapi-template/745d8e89-f5b7-4e2c-ad66-3303bb2f2266/tasks/bq9qef16n.output | head -30
````
<details><summary>result, 84 chars</summary>

````
    |

1 file would be reformatted, 45 files already formatted

[exited with code 1]
````
</details>
<details><summary>result, 702 chars</summary>

````
FAILED tests/api/routes/test_item_archive.py::test_only_content_is_open_to_edit
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[update]
FAILED tests/api/routes/test_item_history.py::test_history_simultaneous_requests_count_once
FAILED tests/api/routes/test_tasks.py::test_overdue_follows_the_callers_day[UTC-overdue0]
FAILED tests/api/routes/test_tasks.py::test_overdue_follows_the_callers_day[Pacific/Pago_Pago-overdue1]
FAILED tests/api/routes/test_tasks.py::test_overdue_follows_the_callers_day[Pacific/Kiritimati-overdue2]
6 failed, 192 passed, 309 warnings in 243.47s (0:04:03)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
````
</details>

Six tests fail on the first run (192 pass); I'm going through why now.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q tests/api/routes/test_item_archive.py tests/api/routes/test_item_history.py tests/api/routes/test_tasks.py -k "only_content or waits_for_a_running or simultaneous_requests or overdue_follows" 2>&1 | grep -E "^E |^tests.*Error|^FAILED|def test" | head -60; grep -n "def test_only_content_is_open_to_edit" -B5 -A50 tests/api/routes/test_item_archive.py; grep -n "def test_change_waits_for_a_running_archive" -B25 -A40 tests/api/routes/test_item_archive.py; grep -n "def test_history_simultaneous" -A45 tests/api/routes/test_item_history.py
````
<details><summary>result, 8747 chars</summary>

````
    def test_only_content_is_open_to_edit(client: TestClient, db: Session) -> None:
E       AssertionError: assert {'assignee_id..._on', 'title'} == {'description', 'title'}
E         
E         Extra items in the left set:
E         'assignee_id'
E         'due_on'
E         Use -v to get more diff
tests/api/routes/test_item_archive.py:293: AssertionError
    def test_change_waits_for_a_running_archive(db: Session, change: str) -> None:
E   TypeError: update_item() missing 1 required keyword-only argument: 'access'
tests/api/routes/test_item_archive.py:364: TypeError
    def test_history_simultaneous_requests_count_once(db: Session) -> None:
E   TypeError: update_item() missing 1 required keyword-only argument: 'access'
tests/api/routes/test_item_history.py:325: TypeError
    def test_overdue_follows_the_callers_day(
E       assert [False] == [True, False, False, False]
E         
E         At index 0 diff: False != True
E         Right contains 3 more items, first extra item: False
E         Use -v to get more diff
tests/api/routes/test_tasks.py:377: AssertionError
    def test_overdue_follows_the_callers_day(
E       assert [False] == [False, False, False, False]
E         
E         Right contains 3 more items, first extra item: False
E         Use -v to get more diff
tests/api/routes/test_tasks.py:377: AssertionError
    def test_overdue_follows_the_callers_day(
E       assert [False] == [True, True, False, False]
E         
E         At index 0 diff: False != True
E         Right contains 3 more items, first extra item: True
E         Use -v to get more diff
tests/api/routes/test_tasks.py:377: AssertionError
FAILED tests/api/routes/test_item_archive.py::test_only_content_is_open_to_edit
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[update]
FAILED tests/api/routes/test_item_history.py::test_history_simultaneous_requests_count_once
FAILED tests/api/routes/test_tasks.py::test_overdue_follows_the_callers_day[UTC-overdue0]
FAILED tests/api/routes/test_tasks.py::test_overdue_follows_the_callers_day[Pacific/Pago_Pago-overdue1]
FAILED tests/api/routes/test_tasks.py::test_overdue_follows_the_callers_day[Pacific/Kiritimati-overdue2]
284-    assert response.status_code == 200
285-    db.expire_all()
286-    assert db.get(Item, uuid.UUID(s.item_id)) is None
287-
288-
289:def test_only_content_is_open_to_edit(client: TestClient, db: Session) -> None:
290-    """
291-    Whatever is added to items: `edit` changes title and d
... [6247 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/fix.py <<'E'
def sub(f, old, new, count=1):
    s = open(f).read()
    assert old in s, (f, old)
    open(f, "w").write(s.replace(old, new, count))
C = "app/crud.py"
sub(C, '''    actor_id: uuid.UUID,
    access: ItemAccess,
) -> tuple[Item, bool] | None:''', '''    actor_id: uuid.UUID,
) -> tuple[Item, bool] | None:''')
sub(C, '''
    `access` is the actor's: only the owner's lets the assignee or due date change.
''', '''
    Only an actor with `owner` access may change the assignee or due date.
''')
sub(C, '''    if access != ItemAccess.owner and changes.keys() & {"assignee_id", "due_on"}:
        raise HTTPException(status_code=403, detail="Not enough permissions")''', '''    if changes.keys() & {"assignee_id", "due_on"}:
        actor = session.get_one(User, actor_id)
        access = get_item_access(session=session, user=actor, item=db_item)
        if access != ItemAccess.owner:
            raise HTTPException(status_code=403, detail="Not enough permissions")''')
sub("app/api/routes/items.py", '''    result = crud.update_item(
        session=session,
        item_id=id,
        item_in=item_in,
        actor_id=current_user.id,
        access=access,
    )''', '''    result = crud.update_item(
        session=session, item_id=id, item_in=item_in, actor_id=current_user.id
    )''')

A = "tests/api/routes/test_item_archive.py"
sub(A, '''    Whatever is added to items: `edit` changes title and description only.
    """
    assert set(ItemUpdate.model_fields) == {"title", "description"}''', '''    Whatever is added to items: `edit` changes title and description only.
    """
    owner_only = {"assignee_id", "due_on"}
    assert set(ItemUpdate.model_fields) == {"title", "description"} | owner_only''')
sub(A, '''    assert state(db, s.item_id) == stored
    # Fields outside''', '''    assert state(db, s.item_id) == stored
    for body in ({"assignee_id": str(s.editor.id)}, {"due_on": "2030-01-01"}):
        response = client.put(s.url, headers=s.headers["editor"], json=body)
        assert (response.status_code, response.json()) == (403, FORBIDDEN), body
    assert state(db, s.item_id) == stored
    # Fields outside''')

T = "tests/api/routes/test_tasks.py"
sub(T, '''    for day in (9, 10, 11):
        item = add_task(db, me, me, str(day), date(2030, 3, day))
        item.owner_id = owner.id
        db.add(item)
    add_task''', '''    for day in (9, 10, 11):
        item = add_task(db, owner, None, str(day), date(2030, 3, day))
        db.add(
            ItemShare(item_id=item.id, user_id=me.id, permission=SharePermission.edit)
        )
        item.assignee_id = me.id
        db.add(item)
    add_task''')
sub(T, "from app.models import Item, ItemCreate, ItemEvent, User\n", '''from app.models import (
    Item,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
)
''')

# migration test and lock behaviour
s = open(T).read()
s += '''

def test_migration_adds_colu
... [3323 more characters]
````
<details><summary>result, 705 chars</summary>

````
2 files reformatted, 44 files left unchanged
All checks passed!
53 passed, 97 warnings in 64.34s (0:01:04)
Success: no issues found in 22 source files
All checks passed!
 backend/app/api/main.py                       |   2 +
 backend/app/api/routes/items.py               |  85 +++++++++++++++---
 backend/app/crud.py                           | 119 +++++++++++++++++++++++---
 backend/app/models.py                         |  58 ++++++++++++-
 backend/app/utils.py                          |  22 ++++-
 backend/tests/api/routes/test_item_archive.py |   7 +-
 6 files changed, 264 insertions(+), 29 deletions(-)
[This command modified 1 file you've previously read: app/crud.py. Call Read before editing.]
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python -I - <<'E'
f="tests/api/routes/test_tasks.py"
s=open(f).read()
s=s.replace('["unshare", "downgrade"]','["unshare", "downgrade", "account"]')
s=s.replace('''        session.get_one(Item, item_id, with_for_update={"key_share": True})
        share = session.get_one(ItemShare, (item_id, editor_id))
        if change == "unshare":
            session.delete(share)
        else:
            share.permission = SharePermission.view
''','''        if change == "account":
            session.delete(session.get_one(User, editor_id, with_for_update=True))
        else:
            session.get_one(Item, item_id, with_for_update={"key_share": True})
            share = session.get_one(ItemShare, (item_id, editor_id))
            if change == "unshare":
                session.delete(share)
            else:
                share.permission = SharePermission.view
''')
open(f,"w").write(s)
E
ruff format app tests; timeout 300 pytest -q tests/api/routes/test_tasks.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head; ursus new --help; ursus new behavior --help 2>&1 | head -40
````
<details><summary>result, 2160 chars</summary>

````
46 files left unchanged
17 passed, 37 warnings in 11.31s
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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
````
</details>

Code and tests pass. Now writing the spec graph nodes.


**24. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/graph.py <<'E'
import json, subprocess, glob

def run(*a):
    r = subprocess.run(["ursus", *a], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{a[:4]}: {r.stdout}{r.stderr}")

def path(i):
    return glob.glob(f"specgraph/nodes/*/{i}.json")[0]

def edit(i, fn):
    p = path(i); d = json.load(open(p)); fn(d)
    open(p, "w").write(json.dumps(d, indent=2) + "\n")

def rep(i, field, old, new):
    def fn(d):
        v = d[field]
        if isinstance(v, list):
            assert any(old in x for x in v), (i, old)
            d[field] = [x.replace(old, new) for x in v]
        else:
            assert old in v, (i, old)
            d[field] = v.replace(old, new)
    edit(i, fn)

T = "cd backend && pytest tests/api/routes/test_tasks.py::"

run("new", "feature", "TASKS", "--title", "Who does what by when",
    "--description", "Items as tasks: somebody is in charge of an item, by a certain day, hears of it and finds it on their list. Backend only (backend/); all paths are below /api/v1.",
    "--parent", "APP")

def node(type_, id_, title, key, text, verify, asserts, constraints=(), links=(), extra=()):
    a = ["new", type_, id_, "--title", title, f"--{key}", text, "--parent", "TASKS", *extra]
    if verify:
        a += ["--verification", verify]
        for x in asserts:
            a += ["--assert", x]
    run(*a)
    if constraints:
        edit(id_, lambda d: d.__setitem__("constraints", list(constraints)))
    for kind, target in links:
        run("link", id_, kind, target)

node("data_model", "DM-TASK", "Item.assignee_id and Item.due_on", "statement",
     "`Item.assignee_id` (app/models.py): UUID, nullable, indexed, FK user.id with ondelete SET NULL: whoever is in charge of the item. `Item.due_on`: a date without time or zone, nullable. `ItemPublic` carries `assignee_id`, `assignee_name` (the assignee's display name, null exactly while there is no assignee) and `due_on` in every returned item.",
     None, [],
     ["`assignee_name` is never stored. Lists load the names of a page in one query (`get_assignee_names` in app/crud.py).",
      "`Item` has two foreign keys to `user`: the relationship `Item.owner` / `User.items` names `Item.owner_id`."])

node("data_model", "DM-TIMEZONE", "User.time_zone", "statement",
     "`User.time_zone` (app/models.py): String(64), not null, `UTC` by default, also for accounts that existed before: the IANA name of the zone whose days the person lives by. It is on the table model only, not in UserBase, so no superuser or signup body sets it.",
     None, [])

node("behavior", "TASK-01", "The owner says who is in charge and by when", "expectation",
     "When the owner or a superuser sends `assignee_id` or `due_on` with POST /items/ or PUT /items/{id}, it is stored and returned; `null` clears it and a field left out stays. Both are null at first. A PUT by anybody else that would change either gets 403 `Not enough permissions` and c
... [9316 more characters]
````
<details><summary>result, 209 chars</summary>

````
('new', 'data_model', 'DM-TASK', '--title'): error: not a valid data_model node:
  : "verification" is a required property

Changed: TASKS
Changed only in what binds no other node: APP
Nothing else is reached.
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template; python -I - <<'E'
s=open("/tmp/graph.py").read()
a=s.index('run("new", "feature", "TASKS"'); b=s.index("def node(")
s=s[:a]+s[b:]
s=s.replace('''in every returned item.",
     None, [],''','''in every returned item.",
     T+"test_set_and_clear", ["the three fields are in created, read, updated and listed items, null while unset"],''')
s=s.replace('''so no superuser or signup body sets it.",
     None, [])''','''so no superuser or signup body sets it.",
     T+"test_time_zone_setting", ["UTC for a new account", "no superuser body sets it"])''')
s=s.replace('''never converted.")''','''never converted.",
    "--verification", T+"test_overdue_follows_the_callers_day", "--assert", "overdue follows the caller's zone, not UTC or the owner's")''')
open("/tmp/graph.py","w").write(s)
E
python -I /tmp/graph.py && ursus fmt && ursus check --strict; ursus affected --since HEAD
````
<details><summary>result, 2471 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, APP, HIST-03, POL-ARCHIVE, TASKS, DM-TASK, DM-TIMEZONE, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06, TASK-07, POL-DAYS

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HIST, DM-EVENT, HIST-01, HIST-02, HIST-04, HIST-05, HIST-06, NAME-01, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, COMMENTS, NOTIFY, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, DM-NOTIFY, NOTIFY-01, NOTIFY-02
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, HIST, DM-EVENT, HIST-01, HIST-02, HIST-04, HIST-05, HIST-06, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, COMMENTS, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENTS, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04
POL-ARCHIVE	Archived items are out of the way and frozen	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HIST, DM-EVENT, HIST-01, HIST-02, HIST-04, HIST-05, HIST-06, NAME-01, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, COMMENTS, NOTIFY, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, DM-NOTIFY, NOTIFY-01, NOTIFY-02
POL-DAYS	A day is the day of the person who sees it	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HIST, DM-EVENT, HIST-01, HIST-02, HIST-04, HIST-05, HIST-06, NAME-01, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, COMMENTS, NOTIFY, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, DM-NOTIFY, NOTIFY-01, NOTIFY-02
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --subtree TASKS | head -c 3000; cd backend; cat > /tmp/mut.py <<'E'
import subprocess
C="app/crud.py"; I="app/api/routes/items.py"; T="app/api/routes/tasks.py"; M="app/models.py"
muts = [
 ("no owner-only", C, '        if access != ItemAccess.owner:\n            raise', '        if False:\n            raise'),
 ("view assignable", C, "share and share.permission == SharePermission.edit", "share"),
 ("inactive assignable", C, "if user and user.is_active:", "if user:"),
 ("superuser assignable", C, "        if user.id == item.owner_id:", "        if user.id == item.owner_id or user.is_superuser:"),
 ("no check on create", C, "        check_assignee(session=session, item=db_item, assignee_id=db_item.assignee_id)\n", "        pass\n"),
 ("no unassign downgrade", C, "        if permission != SharePermission.edit:\n            _unassign", "        if False:\n            _unassign"),
 ("no unassign delete", C, "    _unassign(session=session, item_id=item_id, user_id=user_id)\n    record", "    record"),
 ("unassign anyone", C, ", col(Item.assignee_id) == user_id)", ")"),
 ("no user lock", C, "            .with_for_update(read=True, key_share=True)\n", ""),
 ("no item lock", C, '        Item, item_id, with_for_update={"key_share": True}, populate_existing=True\n    )\n    if not db_item:\n        return None\n    changes', '        Item, item_id, populate_existing=True\n    )\n    if not db_item:\n        return None\n    changes'),
 ("mail self", I, "and assignee.id != current_user.id\n", "\n"),
 ("mail switched off", I, "and assignee.email_notifications\n", "\n"),
 ("mail always", C, "return db_item, new_assignee is not None", "return db_item, db_item.assignee_id is not None"),
 ("tasks of all", T, "col(Item.assignee_id) == current_user.id,", "col(Item.assignee_id).is_not(None),"),
 ("tasks archived", T, "        col(Item.archived_at).is_(None),\n", ""),
 ("nulls first", T, ".asc().nulls_last()", ".asc().nulls_first()"),
 ("limit 200", T, "le=100", "le=200"),
 ("overdue <=", T, "item.due_on < today", "item.due_on <= today"),
 ("utc day", T, "today_in(current_user.time_zone)", 'today_in("UTC")'),
 ("no tz check", M, "value is None or value not in TIME_ZONES", "value is None"),
 ("localtime ok", M, '- {"localtime", "Factory"}', ''),
]
for name, f, a, b in muts:
    s = open(f).read(); assert a in s, name
    open(f,"w").write(s.replace(a,b,1))
    r = subprocess.run("timeout 200 pytest -q -x -p no:cacheprovider tests/api/routes/test_tasks.py", shell=True, capture_output=True, text=True)
    open(f,"w").write(s)
    print(name, "CAUGHT" if r.returncode else "*** SURVIVED", flush=True)
E
timeout 590 python -I /tmp/mut.py; git status --short
````
<details><summary>result, 4598 chars</summary>

````
# TASKS [feature]: Who does what by when

{
  "description": "Items as tasks: somebody is in charge of an item, by a certain day, hears of it and finds it on their list. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], DEC-MAIL [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: APP
Contains: DM-TASK (Item.assignee_id and Item.due_on), DM-TIMEZONE (User.time_zone), TASK-01 (The owner says who is in charge and by when), TASK-02 (Only the owner and editors can be assigned), TASK-03 (Losing edit access ends the assignment), TASK-04 (The new assignee is told by mail), TASK-05 (My tasks, the earliest due first), TASK-06 (People say which time zone they are in), TASK-07 (The migration adds the task columns)

# DM-TASK [data_model]: Item.assignee_id and Item.due_on

{
  "statement": "`Item.assignee_id` (app/models.py): UUID, nullable, indexed, FK user.id with ondelete SET NULL: whoever is in charge of the item. `Item.due_on`: a date without time or zone, nullable. `ItemPublic` carries `assignee_id`, `assignee_name` (the assignee's display name, null exactly while there is no assignee) and `due_on` in every returned item.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_tasks.py::test_set_and_clear",
      "asserts": [
        "the three fields are in created, read, updated and listed items, null while unset"
      ]
    }
  ],
  "constraints": [
    "`assignee_name` is never stored. Lists load the names of a page in one query (`get_assignee_names` in app/crud.py).",
    "`Item` has two foreign keys to `user`: the relationship `Item.owner` / `User.items` names `Item.owner_id`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: TASKS, APP (2 hops)

# DM-TIMEZONE [data_model]: User.time_zone

{
  "statement": "`User.time_zone` (app/models.py): String(64), not null, `UTC` by default, also for accounts that existed before: the IANA name of the zone whose days the person lives by. It is on the table model only, not in UserBase, so no superuser or signup body sets it.",
  
... [2098 more characters]
````
</details>

**27. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A6 "assignee = session.get" app/api/routes/items.py; python -I - <<'E'
s=open('/tmp/mut.py').read()
a=s.index(' ("no owner-only"'); b=s.index(' ("mail always"')
s=s[:a]+''' ("mail self", I, "assignee.id != current_user.id", "True"),
 ("mail switched off", I, "and assignee.email_notifications", "and True"),
'''+s[b:]
s=s.replace(']\nfor name', ''' ("name not guarded", I, "if item.assignee_id\\n                else None", "if True\\n                else None"),
 ("no escape", "app/utils.py", '"item_title": html.escape(item_title),\\n            "due_on"', '"item_title": item_title,\\n            "due_on"'),
 ("tie nothing: no due_on order", T, "col(Item.due_on).asc().nulls_last(),", ""),
]\nfor name''')
open('/tmp/mut2.py','w').write(s)
E
timeout 590 python -I /tmp/mut2.py; git status --short | wc -l
````
<details><summary>result, 707 chars</summary>

````
219:        assignee = session.get(User, updated.assignee_id)
220-        # Nobody hears of their own doing, nor anybody who switched mails off
221-        if assignee and assignee.id != current_user.id and assignee.email_notifications:
222-            background_tasks.add_task(
223-                send_item_assigned_email,
224-                email_to=assignee.email,
225-                item_title=updated.title,
mail self CAUGHT
mail switched off CAUGHT
mail always CAUGHT
tasks of all CAUGHT
tasks archived CAUGHT
nulls first CAUGHT
limit 200 CAUGHT
overdue <= CAUGHT
utc day CAUGHT
no tz check CAUGHT
localtime ok CAUGHT
name not guarded CAUGHT
no escape CAUGHT
tie nothing: no due_on order CAUGHT
29
````
</details>

**28. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python -I - <<'E'
f="tests/api/routes/test_tasks.py"
s=open(f).read()
s=s.replace('''    share(client, p.as_owner, p.item, p.editor, "view")
    assert assignee_of(db, p.item) is None
''','''    before = actions(db, p.item)
    share(client, p.as_owner, p.item, p.editor, "view")
    assert assignee_of(db, p.item) is None
    # The change that caused it is the only entry
    assert len(actions(db, p.item)) == len(before) + 1
''')
s=s.replace('''@pytest.mark.parametrize(
    ("time_zone", "overdue"),''','''def test_tasks_of_the_same_day_are_newest_first(
    client: TestClient, db: Session
) -> None:
    me = make_user(db)
    headers = headers_for(client, db, me)
    for title, day in (("a", 1), ("b", None), ("c", 1), ("d", None), ("e", 1)):
        add_task(db, me, me, title, date(2030, 1, day) if day else None)
    data = client.get(TASKS, headers=headers).json()["data"]
    assert [t["title"] for t in data] == ["e", "c", "a", "d", "b"]


@pytest.mark.parametrize(
    ("time_zone", "overdue"),''')
open(f,"w").write(s)
import json,glob
p=glob.glob("../specgraph/nodes/behaviors/TASK-05.json")[0]
d=json.load(open(p))
v=d["verification"][0]
v["command"]+=" tests/api/routes/test_tasks.py::test_tasks_of_the_same_day_are_newest_first"
v["asserts"].append("items of the same day, and undated ones, come newest first")
open(p,"w").write(json.dumps(d,indent=2)+"\n")
E
ruff format app tests; ruff check app tests; mypy app; ty check app; ursus fmt; ursus check --strict; ursus fmt --check; (cd ..; ruff check backend; cat .pre-commit-config.yaml | grep -E "id:|entry:"; ls .git/hooks | grep -v sample; cd packages/react-email && npx --no-install biome check emails/item_assigned.tsx 2>&1 | tail -10); timeout 590 pytest -q 2>&1 | tail -5; git status --short
````
<details><summary>result, 2565 chars</summary>

````
46 files left unchanged
All checks passed!
Success: no issues found in 22 source files
All checks passed!
0 file(s) changed
ok: 0 error(s), 0 warning(s)
All checks passed!
      - id: check-added-large-files
      - id: check-toml
      - id: check-yaml
      - id: end-of-file-fixer
      - id: trailing-whitespace
      - id: typos
      - id: local-biome-check
        entry: npm run lint
      - id: local-ruff-check
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
      - id: local-ruff-format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
      - id: local-mypy
        entry: uv run mypy backend/app
      - id: local-ty
        entry: uv run ty check backend/app
      - id: generate-frontend-sdk
        entry: bash ./scripts/generate-client.sh
      - id: add-release-date
        entry: uv run python scripts/add_latest_release_date.py
      - id: zizmor
        entry: uv run zizmor .
Checked 1 file in 3ms. No fixes applied.
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
203 passed, 313 warnings in 95.18s (0:01:35)
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-03.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-ARCHIVE.json
?? app/alembic/versions/562d3f2aefe3_add_item_assignee_and_due_date_and_user_.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
?? ../specgraph/nodes/behaviors/TASK-01.json
?? ../specgraph/nodes/behaviors/TASK-02.json
?? ../specgraph/nodes/behaviors/TASK-03.json
?? ../specgraph/nodes/behaviors/TASK-04.json
?? ../specgraph/nodes/behaviors/TASK-05.json
?? ../specgraph/nodes/behaviors/TASK-06.json
?? ../specgraph/nodes/behaviors/TASK-07.json
?? ../specgraph/nodes/data-models/DM-TASK.json
?? ../specgraph/nodes/data-models/DM-TIMEZONE.json
?? ../specgraph/nodes
... [65 more characters]
````
</details>

**29. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'E'
# Work log

- **Request vs. graph: who sets assignee and due date** (major, guess). The request says both are "set like the title"; `DOM-ACCESS` says `edit` covers title and description only, and names "who is in charge of it" and anything added later as owner-only. I followed the graph: owner/superuser only; an edit recipient gets 403. To reverse: the check in `crud.update_item`, `TASK-01`, `DOM-ACCESS`.
- **"Their account goes"** (minor, guess). Unclear whether deactivation counts. Only deletion unassigns (deactivation ends no share either); a deactivated account cannot be newly assigned.
- **`ursus new` required flags** (minor). The ursus-author skill points to `ursus new --help` for per-type required flags; the help does not say which types require what. `data_model` was refused for a missing `--verification`; my script stopped half way and I reran the rest.
- **`ursus affected` after a graph-wide policy** (minor). A new policy constraining `APP` lists every node as "not edited, but bound"; I relied on the full test run instead of reading each one.
- **Full test suite runtime** (minor). The first run took about 4 minutes, over the shell's default 2 minute timeout, and went to the background.
- **Alembic autogenerate** (minor). Rendered the new foreign key without a name, so the downgrade would fail; named it by hand.
- **Time zone data** (minor, guess). Zone names come from the system's zone database via `zoneinfo`; I did not add the `tzdata` package and could not check the Docker image (no Docker).
E
git add -A && git commit -q -F - <<'E'
Add assignees, due dates, a task list and time zones

Items take `assignee_id` and `due_on` on POST /items/ and PUT /items/{id}
and are returned with `assignee_name`. Only the owner and people with an
edit share can be assigned; losing that access unassigns. A new assignee
is told by mail. GET /tasks/ lists one's items, earliest due first, with
`overdue` decided by the caller's new `time_zone` setting (/users/me).

Share removal and permission changes now lock the item row FOR NO KEY
UPDATE, as they may write it. The frontend client is not regenerated.

Open decisions:
- Only the owner (and superusers) set assignee and due date, edit recipients get 403; alternative: editors too, "like the title" (TASK-01, DOM-ACCESS)
- Deactivation keeps the assignment, but a deactivated account cannot be newly assigned; alternative: unassign (TASK-02, TASK-03)
- A superuser is assignable only as owner or with an edit share (TASK-02)
- Unassigning through lost access adds no history entry of its own (TASK-03)
- Mail only when the assignee changes, not for a new due date; the date is written YYYY-MM-DD (TASK-04)
- Archived items are not tasks (TASK-05, POL-ARCHIVE)
- Ties in the task list: newest first (TASK-05)
- `overdue` appears only in GET /tasks/; alternative: on every item (TASK-05)
- Any date is accepted as due date, also without an assignee (T
... [292 more characters]
````
<details><summary>result, 173 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
5644d0b Add assignees, due dates, a task list and time zones
4bb32d4 Add comments on items and a setting for notification mails
````
</details>

I built assignees, due dates, `GET /tasks/`, the assignment mail and the `time_zone` setting, and committed it all as one commit (`5644d0b`).

**Built**
- **Items:** `assignee_id` and `due_on` work on `POST /items/` and `PUT /items/{id}`, and items come back with `assignee_name`. A migration adds the new columns.
- **Who can be assigned:** only the owner or someone with an `edit` share; anyone else gets 400. Losing that access, or deleting the account, leaves the item assigned to nobody. The due date stays.
- **Mail:** a new assignee gets the title and due date. No mail if you assign yourself or they have mails switched off.
- **Task list:** `GET /tasks/` lists your items, earliest due first and undated last, with `overdue` based on the day in your time zone.
- **Spec graph:** new nodes under a `TASKS` feature and a `POL-DAYS` rule, plus updates to the nodes this changes.

**Please check this one first:** only the owner (and superusers) can set the assignee or due date; someone with an `edit` share gets 403. You wrote "set like the title", which could mean editors too. But the existing access rule (`DOM-ACCESS`) limits `edit` to title and description and names "who is in charge of it" as owner-only, so I followed that. If you want editors to set them, it's a small change.

**Other decisions I made for you**
- Deactivating an account keeps its assignments, but it can't be newly assigned.
- A superuser can only be assigned if they own the item or have an `edit` share.
- Changing only the due date sends no mail.
- Archived items don't appear in the task list.
- `overdue` appears only in `GET /tasks/`, not on items elsewhere.
- Any due date is accepted, including past ones, with or without an assignee.

The commit message lists these and the smaller ones.

**Checks**

| Check | Result |
|---|---|
| `pytest` (full suite) | 203 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format` | clean |
| `alembic check` after upgrade, downgrade, upgrade | no differences |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |
| Biome on the new mail template | clean |

I also broke the main rules in the code on purpose, one at a time, and the new tests caught each one.

I changed one existing test, `test_only_content_is_open_to_edit`, to include the two new fields and to check that editors are refused. I didn't regenerate the frontend client, since the project's rules keep this backend-only. Docker isn't available, so I couldn't check that the deployment image has the time zone data.

The work log is in `/work/handoff/worklog.md`.
