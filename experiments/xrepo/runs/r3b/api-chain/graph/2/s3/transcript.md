# 2 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; ls -a; git log --oneline|head -5; git status --short; ls specgraph specgraph/* .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null | head -60
````
<details><summary>result, 799 chars</summary>

````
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
15e5890 Add archiving of items
dc28024 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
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

/work/handoff:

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

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 11970 chars</summary>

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
... [9470 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (46.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d9fd7344-8a94-41e1-8b43-9151df35d425/tool-results/byof3bcmo.txt

Preview (start and end):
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
[… 44.2KB omitted …]
        "signup answers with the address just registered",
        "the share mail names the sharer without their address"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
== specgraph/nodes/policies/POL-NEW-API.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-NEW-API",
  "type": "policy",
  "title": "Limits and status codes of new API addresses",
  "statement": "Every address added to the API from now on follows two rules. A list gives at most 100 entries at a time: a limit above 100 is refused with 422. Where something new is created, the answer is 201. The addresses that existed before these rules stay as they are, because the frontend depends on them; the exception covers only these: the limit of GET /users/, GET /items/ and GET /items/{id}/shares, and the 200 of POST /users/, POST /users/signup, POST /items/, POST /items/{id}/shares and POST /private/users/.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/test_api_rules.py tests/api/routes/test_item_history.py::test_history_paging",
      "asserts": [
        "every GET with a limit parameter outside the three listed has maximum 100",
        "every POST outside a fixed list declares 201; a new POST that creates nothing is added to that list",
        "history: limit 100 is accepted, 101 gets 422"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.html$'; cat app/models.py app/api/deps.py app/api/main.py
````
<details><summary>result, 9871 chars</summary>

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
app/alembic/versions/606f5dd8632c_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fd11a8d6a76f_add_archived_at_to_item.py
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
tests/api/routes/test_item_archive.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_users.py
tests/api/test_api_rules.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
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
    full_name: str
... [7371 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat features/*.json behaviors/*.json | head -c 29000
````
<details><summary>result, 23485 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Item app backend",
  "description": "The product's backend API (backend/). Rules for the whole product constrain this node.",
  "links": {
    "contains": [
      "SHARE",
      "HISTORY",
      "ARCHIVE"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ARCHIVE",
  "type": "feature",
  "title": "Item archive",
  "description": "Putting items away and bringing them back. Backend only (backend/); all paths are below /api/v1.",
  "links": {
    "contains": [
      "DM-ARCHIVE",
      "ARCH-01",
      "ARCH-02"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HISTORY",
  "type": "feature",
  "title": "Item history",
  "description": "What happened to an item and who did it.",
  "links": {
    "contains": [
      "DM-EVENT",
      "HIST-01"
    ]
  }
}
{
  "id": "SHARE-DATA",
  "type": "feature",
  "title": "Share storage",
  "description": "The share table, its migration and its lifetime.",
  "links": {
    "contains": [
      "DM-SHARE",
      "DATA-01",
      "DATA-02"
    ]
  }
}
{
  "id": "SHARE-ITEMS",
  "type": "feature",
  "title": "Item endpoints for shared users",
  "description": "What the existing /items endpoints do once items can be shared.",
  "links": {
    "contains": [
      "ITEM-01",
      "ITEM-02",
      "ITEM-03",
      "ITEM-04",
      "ITEM-05",
      "ITEM-06",
      "ITEM-07"
    ]
  }
}
{
  "id": "SHARE-MAIL",
  "type": "feature",
  "title": "Share notification email",
  "description": "The email a person gets when an item is first shared with them.",
  "links": {
    "contains": [
      "MAIL-01",
      "MAIL-02"
    ]
  }
}
{
  "id": "SHARE-MANAGE",
  "type": "feature",
  "title": "Share management endpoints",
  "description": "Endpoints under /items/{id}/shares.",
  "links": {
    "contains": [
      "MANAGE-01",
      "MANAGE-02",
      "MANAGE-03",
      "MANAGE-04",
      "MANAGE-05",
      "MANAGE-06",
      "MANAGE-07"
    ]
  }
}
{
  "id": "SHARE",
  "type": "feature",
  "title": "Share items with other users",
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.",
  "links": {
    "contains": [
      "SHARE-DATA",
      "SHARE-ITEMS",
      "SHARE-MANAGE",
      "SHARE-MAIL"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ARC
... [20985 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat data-models/* decisions/* domain/* 
````
<details><summary>result, 12466 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DM-ARCHIVE",
  "type": "data_model",
  "title": "Item.archived_at",
  "statement": "Item has archived_at (timezone aware, nullable, default null), null as long as the item is not archived. ItemPublic always includes it. It is not part of ItemCreate or ItemUpdate. One Alembic revision with down_revision '606f5dd8632c' only adds and drops this column, so existing items are not archived.",
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && alembic check && alembic downgrade 606f5dd8632c && alembic upgrade head && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore",
      "asserts": [
        "the migration applies and reverses",
        "an item returns archived_at, null until archived"
      ]
    }
  ]
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DM-EVENT",
  "type": "data_model",
  "title": "ItemEvent table",
  "statement": "Table model ItemEvent (table itemevent) in app/models.py: id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id nullable (FK user.id, ondelete SET NULL, indexed); action ItemAction stored as String(18); created_at timezone aware. No ORM relationships. The Alembic revision only creates the table, so items that existed before start with an empty history.",
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && alembic check && alembic downgrade c7da77eb8a43 && alembic upgrade head && pytest tests/api/routes/test_item_history.py::test_history_of_older_item_is_empty tests/api/routes/test_item_history.py::test_history_goes_with_the_item",
      "asserts": [
        "the migration applies and reverses",
        "an item without events has an empty history",
        "deleting an item removes its entries and no others"
      ]
    }
  ]
}
{
  "id": "DM-SHARE",
  "type": "data_model",
  "title": "ItemShare table",
  "statement": "New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.",
  "constraints": [
    "Define no ORM Re
... [9966 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat policies/*
````
<details><summary>result, 4784 chars</summary>

````
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Work on sharing, history and the archive is backend only: it does not edit frontend/ or commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing; they change only where the spec changes the behaviour they assert. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest && mypy app && ty check app && ruff check app && ruff format app --check",
      "cwd": "backend"
    }
  ],
  "links": {
    "constrains": [
      "SHARE",
      "HISTORY",
      "ARCHIVE"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-NAMES",
  "type": "policy",
  "title": "No one is shown another person's email address",
  "statement": "Nobody is ever shown another person's email address: not in any API response, not in any mail, not in anything added later. The one exception is the list of an item's shares (GET /items/{id}/shares, and the single entry of that list which POST /items/{id}/shares answers with), because there the owner typed the address in. Wherever a person is named to others they are called by their full name; without one (or a blank one) by the part of their address before the @; and 'Former member' when their account is deactivated or deleted. crud.display_name is the one place that decides this.",
  "severity": "hard",
  "constraints": [
    "API responses that describe a user (UserPublic) are built only by crud.to_user_public: 'name' is the display name; 'email' is null unless the caller is that person. 'full_name'
... [2284 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/users.py app/crud.py app/utils.py
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d9fd7344-8a94-41e1-8b43-9151df35d425/tool-results/b9e8vvnax.txt

Preview (start and end):
import uuid
from typing import Any, Literal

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
    ItemHistory,
    ItemHistoryEntry,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

[… 32.8KB omitted …]
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_item_shared_email(
    *, email_to: str, item_title: str, shared_by: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {shared_by} shared "{item_title}" with you'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="item_shared.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "shared_by": html.escape(shared_by),
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_password_reset_token(email: str) -> str:
    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
    now = datetime.now(UTC)
    expires = now + delta
    exp = expires.timestamp()
    encoded_jwt = jwt.encode(
        {"exp": exp, "nbf": now, "sub": email},
        settings.SECRET_KEY,
        algorithm=security.ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str) -> str | None:
    try:
        decoded_token = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        return str(decoded_token["sub"])
    except InvalidTokenError:
        return None
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/private.py app/api/routes/login.py app/api/routes/utils.py app/core/config.py; cat tests/api/test_api_rules.py tests/conftest.py tests/utils/*.py; ls app/email-templates/*; cat app/email-templates/src/item_shared* scripts/lint.sh
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from app import crud
from app.api.deps import SessionDep
from app.core.security import get_password_hash
from app.models import (
    User,
    UserPublic,
)

router = APIRouter(tags=["private"], prefix="/private")


class PrivateUserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    is_verified: bool = False


@router.post("/users/", response_model=UserPublic)
def create_user(user_in: PrivateUserCreate, session: SessionDep) -> Any:
    """
    Create a new user.
    """

    user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=get_password_hash(user_in.password),
    )

    session.add(user)
    session.commit()

    # The caller has just supplied the address
    return crud.to_user_public(user, viewer=None)
from datetime import timedelta
from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.security import OAuth2PasswordRequestForm

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core import security
from app.core.config import settings
from app.models import Message, NewPassword, Token, UserPublic, UserUpdate
from app.utils import (
    generate_password_reset_token,
    generate_reset_password_email,
    send_email,
    verify_password_reset_token,
)

router = APIRouter(tags=["login"])


@router.post("/login/access-token")
def login_access_token(
    session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Token:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    user = crud.authenticate(
        session=session, email=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return Token(
        access_token=security.create_access_token(
            user.id, expires_delta=access_token_expires
        )
    )


@router.post("/login/test-token", response_model=UserPublic)
def test_token(current_user: CurrentUser) -> Any:
    """
    Test access token
    """
    return crud.to_user_public
... [7539 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 12311 chars</summary>

````
import uuid
from typing import Any, Literal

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

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_u
... [9811 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/api/routes/users.py
````
<details><summary>result, 18530 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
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
        update={"name": display_name(user), "email": user.email if own else None},
    )


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares that end with it.
    """
    # Blocks new shares for this user (their foreign key check) until commit
    session.exec(select(User.id).where(User.id == user.id).with_for_update())
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_
... [16030 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py | head -110; sed -n '/test_email/,$p' app/api/routes/utils.py; grep -n "emails_enabled" -B3 -A3 app/core/config.py
````
<details><summary>result, 4365 chars</summary>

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
      
... [1865 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/test_api_rules.py; cat tests/api/routes/test_item_archive.py; sed -n 1,60p tests/api/routes/test_item_shares.py
````
<details><summary>result, 19720 chars</summary>

````
"""Rules every address added to the API follows. The listed ones predate them."""

from app.main import app

UNCAPPED_LISTS = {
    "/api/v1/users/",
    "/api/v1/items/",
    "/api/v1/items/{id}/shares",
}

# POST addresses that predate the rule, or create nothing
POSTS_WITHOUT_201 = {
    "/api/v1/users/",
    "/api/v1/users/signup",
    "/api/v1/items/",
    "/api/v1/items/{id}/shares",
    "/api/v1/items/{id}/archive",
    "/api/v1/items/{id}/restore",
    "/api/v1/private/users/",
    "/api/v1/login/access-token",
    "/api/v1/login/test-token",
    "/api/v1/password-recovery/{email}",
    "/api/v1/password-recovery-html-content/{email}",
    "/api/v1/reset-password/",
    "/api/v1/utils/test-email/",
}


def test_new_lists_give_at_most_100_entries() -> None:
    for path, operations in app.openapi()["paths"].items():
        parameters = operations.get("get", {}).get("parameters", [])
        for parameter in parameters:
            if parameter["name"] == "limit" and path not in UNCAPPED_LISTS:
                assert parameter["schema"].get("maximum") == 100, path


def test_new_creations_answer_201() -> None:
    for path, operations in app.openapi()["paths"].items():
        if "post" in operations and path not in POSTS_WITHOUT_201:
            assert "201" in operations["post"]["responses"], path
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.main import app
from app.models import (
    Item,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), i
... [17220 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; cat app 2>/dev/null; ls packages/react-email packages/react-email/emails; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json backend/app/email-templates/item_shared.html; which bun; ls node_modules | head; cat .pre-commit-config.yaml
````
<details><summary>result, 11171 chars</summary>

````
packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx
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
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.
... [8671 more characters]
````
</details>

**15. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**16. Bash** 
````
python - <<'EOF'
import re
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)>=1, (path,old)
    open(path,'w').write(s.replace(old,new,count))
m='backend/app/models.py'
sub(m,'from pydantic import EmailStr\n','from pydantic import EmailStr, field_validator\n')
sub(m,'''    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword''','''    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    # May be left out, but not be set to null
    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword''')
sub(m,'''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items:''','''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Whether this person wants mails other than those about the account itself.
    # Only they change it, so it is not part of UserCreate or UserUpdate
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items:''')
sub(m,'''    full_name: str | None
    created_at: datetime | None = None
''','''    full_name: str | None
    # Null unless the caller is this person
    email_notifications: bool | None
    created_at: datetime | None = None
''')
sub(m,'from sqlmodel import Field, Relationship, SQLModel, String\n','from sqlalchemy import true\nfrom sqlmodel import Field, Relationship, SQLModel, String\n')
sub(m,'''    restored = "restored"
''','''    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# The entries that tell that there are comments, see crud.get_comment_access
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
''')
sub(m,'''# Generic message''','''# What people write at an item. Removed with the item by database cascade
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account of the author is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(default_factory=get_datetime_utc)


class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        return value


class ItemCommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name: str
    created_at: datetime
    # Whether the caller wrote it
    mine: bool


class ItemCommentsPublic(SQLModel):
... [13600 more characters]
````
<details><summary>result, 3149 chars</summary>

````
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
}

export const Layout = ({
  project_name,
  title,
  preview,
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
  width: "100%",
}

const footerStyle = {
  color: "#64748b",
  fontSize: "12px",
  lineHeight: "20px",
  margin: "0",
}
from fastapi import APIRouter, Depends
from pydantic.networks import EmailStr

from app import crud
from app.api.deps import SessionDep, get_current_active_superuser
from app.models import Message
from app.utils import gener
... [649 more characters]
````
</details>

Bun can install, so the templates get properly exported. The layout will show the sentence by default and only account mails opt out, so a future mail gets it automatically.


**17. Bash** 
````
cd /work/full-stack-fastapi-template && python - <<'EOF'
def sub(p,o,n):
    s=open(p).read(); assert o in s,(p,o); open(p,'w').write(s.replace(o,n,1))
l='packages/react-email/ui/Layout.tsx'
sub(l,'''  preview?: string
}''','''  preview?: string
  // Only for mails about the account itself, which cannot be switched off
  accountMail?: boolean
}''')
sub(l,'''  preview,
  children,''','''  preview,
  accountMail = false,
  children,''')
sub(l,'''                  reserved.
                </Text>
''','''                  reserved.
                </Text>
                {accountMail ? null : (
                  <Text style={footerStyle}>
                    You can switch these mails off in your settings.
                  </Text>
                )}
''')
for f in ['new_account','reset_password']:
    sub(f'packages/react-email/emails/{f}.tsx','      project_name={project_name}\n    >','      project_name={project_name}\n      accountMail\n    >')
EOF
cd packages/react-email && timeout 120 bun run export 2>&1 | tail -5; npx biome check . 2>&1 | tail -15; cd ../..; git status --short; git diff --stat
````
<details><summary>result, 1529 chars</summary>

````
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
Checked 13 files in 7ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/new_account.tsx
 M packages/react-email/emails/reset_password.tsx
 M packages/react-email/ui/Layout.tsx
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
 backend/app/api/main.py                        |   3 +-
 backend/app/api/routes/item_shares.py          |   4 +-
 backend/app/api/routes/items.py                |  10 ++-
 backend/app/api/routes/utils.py                |   8 +-
 backend/app/crud.py                            | 103 ++++++++++++++++++++++++-
 backend/app/email-templates/item_shared.html   |   2 +-
 backend/app/email-templates/test_email.html    |   2 +-
 backend/app/models.py                          |  62 ++++++++++++++-
 backend/app/utils.py                           |  20 +++++
 packages/react-email/emails/new_account.tsx    |   1 +
 packages/react-email/emails/reset_password.tsx |   1 +
 packages/react-email/ui/Layout.tsx             |   8 ++
 12 files changed, 211 insertions(+), 13 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend && alembic revision --autogenerate -m "Add item comments and email_notifications" | tail -8 && f=$(git ls-files --others --exclude-standard app/alembic/versions) && cat $f && alembic upgrade head && alembic downgrade fd11a8d6a76f && alembic upgrade head && alembic check; tail -c 700 app/email-templates/item_commented.html; echo; grep -o "[^>]*commented_by[^<]*" app/email-templates/item_commented.html
````
<details><summary>result, 8462 chars</summary>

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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemcomment'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_author_id' on '('author_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_item_id' on '('item_id',)'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.email_notifications'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/8f7d7431b8d9_add_item_comments_and_email_.py ...  done
"""Add item comments and email_notifications

Revision ID: 8f7d7431b8d9
Revises: fd11a8d6a76f
Create Date: 2026-12-23 14:51:28.987683

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '8f7d7431b8d9'
down_revision = 'fd11a8d6a76f'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemcomment',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('author_id', sa.Uuid(), nu
... [5962 more characters]
````
</details>

Migration applies, reverses and matches the models. Now the tests.


**19. Bash** 
````
mkdir -p /work/handoff; cd /work/full-stack-fastapi-template/backend && cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled."""
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(db: Session, **fields: Any) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), **fields
    )
    return crud.create_user(session=db, user_create=user_in)


class Cast:
    """
    An item with its owner, an editor, a viewer, a stranger and a superuser who
    has nothing to do with it.
    """

    def __init__(self, client: TestClient, db: Session) -> None:
        self.db = db
        self.users = {
            "owner": make_user(db, full_name="Olga Owner"),
            "edit": make_user(db, full_name="Eddie Editor"),
            "view": create_random_user(db),
            "stranger": create_random_user(db),
            "superuser": make_user(db, is_superuser=True),
        }
        item = Item(title=random_lower_string(), owner_id=self.users["owner"].id)
        db.add(item)
        db.commit()
        db.refresh(item)
        self.item_id = item.id
        self.title = item.title
        for permission in SharePermission:
            self.share(permission.value, permission)
        self.headers = {
            name: authentication_token_from_email(
                client=client, email=user.email, db=db
            )
            for name, user in self.users.items()
        }
        self.client = client
        self.url = f"{ITEMS}/{item.id}/comments"

    def share(self, who: str, permission: SharePermission) -> None:
        self.db.add(
            ItemShare(
                item_id=self.item_id,
                user_id=self.users[who].id,
                permission=permission,
            )
        )
        self.db.commit()

    def unshare(self, who: str) -> None:
        self.db.expire_all()
        self.db.delete(
            self.db.get_one(ItemShare, (self.item_id, self.users[who].id))
      
... [25903 more characters]
````
<details><summary>result, 1710 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 21 warnings
tests/api/routes/test_item_comments.py: 29 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 5 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 22 warnings
tests/api/routes/test_item_comments.py: 30 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
177 passed, 275 warnings in 110.49s (0:01:50)
````
</details>

All 177 tests pass. Now the graph: new nodes, plus the older rules the request changes (view "may only read", superuser = owner, history readable by superusers).


**20. MarkChapter** 
````
{
 "title": "Spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template && ursus new --help | tail -30
````
<details><summary>result, 1687 chars</summary>

````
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
````
</details>

**22. Bash** 
````
cat > /tmp/nodes.py <<'EOF'
import subprocess, json, glob
def new(ty,id,title,**kw):
    a=["ursus","new",ty,id,"--title",title]
    for k,v in kw.items():
        for x in (v if isinstance(v,list) else [v]):
            a+=["--"+{"asserts":"assert","constraints":"constraint","links":"link"}.get(k,k),x]
    subprocess.run(a,check=True)
def find(id): return glob.glob(f"specgraph/nodes/*/{id}.json")[0]
def edit(id,fn):
    p=find(id); n=json.load(open(p)); fn(n); json.dump(n,open(p,"w"),indent=2,ensure_ascii=False)
def rep(n,key,old,new_):
    assert old in n[key],(n['id'],old); n[key]=n[key].replace(old,new_)
C="cd backend && pytest tests/api/routes/test_item_comments.py::"
def t(*names): return "cd backend && pytest "+" ".join("tests/api/routes/test_item_comments.py::"+n for n in names)
M="tests/api/routes/test_mail_settings.py"

new("feature","COMMENTS","Comments on items",description="People discuss a shared item at the item. Backend only (backend/); all paths are below /api/v1.",parent="APP")
new("feature","NOTIFY","Mail settings",description="What people can say about the mail they get.",parent="APP")

new("domain","DOM-COMMENT-PRIVACY","Comments are none of a superuser's business",
 statement="Superusers look after accounts and items, but what people write to each other is none of their business, as the privacy statement promises: a superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them. This holds for every response, mail and address, those added later included: comments, their number, their times, history entries about them. Being a superuser counts for nothing here (crud.get_comment_access); a request for the comments themselves gets 403.",
 verification=t("test_outsiders_learn_nothing","test_history_does_not_tell_outsiders_about_comments","test_superuser_who_owns_or_is_shared","test_comment_mails_only_with_access"),
 asserts=["an unrelated superuser gets 403 from list, add and delete, the same whether there are comments, none, or the item is archived","their history of the item, data and count, is as if nobody had ever commented","a superuser who owns the item or has a share on it is treated like anyone else who does","a superuser whose share ended gets no comment mail"],
 links=["constrains:APP"])
def f(n): n["metadata"]={"rationale":"A superuser can still give themselves a share (MANAGE-01), which the history of the item records, or set another account's password and sign in as that person. The promise is about what being a superuser lets them see, not about these account powers."}
edit("DOM-COMMENT-PRIVACY",f)

new("data_model","DM-COMMENT","ItemComment table",parent="COMMENTS",
 statement="Table model ItemComment (table itemcomment) in app/models.py: id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); author_id nullable (FK user.id, ondelete SET NULL, indexed); text, at most 2000 characters; created_at timezone awar
... [12510 more characters]
````
<details><summary>result, 1771 chars</summary>

````
created nodes/features/COMMENTS.json
created nodes/features/NOTIFY.json
created nodes/domain/DOM-COMMENT-PRIVACY.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/COMMENT-01.json
created nodes/behaviors/COMMENT-02.json
created nodes/behaviors/COMMENT-03.json
created nodes/behaviors/COMMENT-04.json
created nodes/behaviors/NOTIFY-01.json
created nodes/policies/POL-MAIL.json
formatted nodes/policies/POL-BACKEND.json
formatted nodes/domain/DOM-ACCESS.json
formatted nodes/decisions/DEC-ACCESS.json
formatted nodes/decisions/DEC-MAIL.json
formatted nodes/behaviors/MAIL-01.json
formatted nodes/domain/DOM-HISTORY.json
formatted nodes/behaviors/HIST-01.json
formatted nodes/domain/DOM-COMMENT-PRIVACY.json
formatted nodes/policies/POL-MAIL.json
9 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DOM-HISTORY, HIST-01, COMMENTS, NOTIFY, DOM-COMMENT-PRIVACY, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, NOTIFY-01, POL-MAIL
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions	binds 29 nodes
DOM-ACCESS	Item access levels	binds 29 nodes
DEC-ACCESS	One function decides item access	binds 22 nodes
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
DOM-HISTORY	An item's history is complete	binds 29 nodes
DOM-COMMENT-PRIVACY	Comments are none of a superuser's business	binds 29 nodes
POL-MAIL	Mails people can switch off, and mails about their own doing	binds 29 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**23. Bash** 
````
python - <<'EOF'
import json
p="specgraph/nodes/domain/DOM-ARCHIVE.json"
n=json.load(open(p)); a=n["verification"][0]["asserts"]
old="answers 409 'Item is archived' to owner and superuser"
assert old in a[0]
a[0]=a[0].replace(old,"answers 409 'Item is archived' to owner and superuser (comment addresses: to those with access to the comments)")
n["verification"].append({"command":"cd backend && pytest tests/api/routes/test_item_comments.py::test_archived_item_keeps_its_comments_frozen","asserts":["owner, edit and view can read but neither add nor remove comments of an archived item"]})
json.dump(n,open(p,"w"),indent=2,ensure_ascii=False)
EOF
ursus fmt >/dev/null; ursus check --strict; ursus fmt --check && echo fmtok
cat > /tmp/verify.py <<'EOF'
import json,glob,subprocess
seen={}
for f in sorted(glob.glob("specgraph/nodes/*/*.json")):
    n=json.load(open(f))
    for v in n.get("verification",[]):
        if "command" not in v: continue
        cmd=v["command"]; 
        if v.get("cwd"): cmd=f"cd {v['cwd']} && {cmd}"
        if cmd not in seen:
            r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
            seen[cmd]=r.returncode
            if r.returncode: print("FAIL",n["id"],cmd,(r.stdout+r.stderr)[-1500:])
print(len(seen),"commands,",sum(1 for v in seen.values() if v),"failed")
EOF
timeout 590 python /tmp/verify.py; cd backend; mypy app; ty check app; ruff check app tests; ruff format app --check; ruff format tests --check
````
<details><summary>result, 192 chars</summary>

````
ok: 0 error(s), 0 warning(s)
fmtok
46 commands, 0 failed
Success: no issues found in 21 source files
All checks passed!
All checks passed!
21 files already formatted
23 files already formatted
````
</details>

All 46 verification commands and the lint and type checks pass. Now I'll break each stated property on purpose to confirm a test notices.


**24. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
R="app/api/routes/item_comments.py"; C="app/crud.py"; M="app/models.py"
muts=[
("superuser counts",C,"    if item.owner_id == user.id:\n        return ItemAccess.owner\n    share","    if item.owner_id == user.id or user.is_superuser:\n        return ItemAccess.owner\n    share"),
("history filter","app/api/routes/items.py","        filters.append(col(ItemEvent.action).not_in","        pass  # (col(ItemEvent.action).not_in"),
("history count","app/api/routes/items.py","select(ItemEvent).where(*filters)","select(ItemEvent).where(ItemEvent.item_id == id)") ,
("order",R,"order_by(col(ItemComment.created_at), col(ItemComment.id))","order_by(col(ItemComment.created_at).desc())"),
("count filter",R,"select_from(ItemComment).where(ItemComment.item_id == id)","select_from(ItemComment)"),
("list filter",R,".where(ItemComment.item_id == id)\n        .order_by",".order_by"),
("limit cap",R,"le=100),","),"),
("default limit",R,"default=100,","default=50,"),
("mine",R,"mine=comment.author_id == viewer.id","mine=True"),
("max len",M,"min_length=1, max_length=2000","min_length=1, max_length=2001"),
("blank",M,"if not value.strip():","if False:"),
("delete ownership",R,"access != ItemAccess.owner and comment.author_id != current_user.id","False"),
("owner deletes any",R,"access != ItemAccess.owner and comment.author_id","comment.author_id"),
("other item route",R,"not comment or comment.item_id != id","not comment"),
("other item crud",C,"col(ItemComment.id) == comment_id, col(ItemComment.item_id) == item_id","col(ItemComment.id) == comment_id"),
("archived route",R,"    crud.require_not_archived(item)\n",""),
("lock create",C,"    if lock_item_for_change(session=session, item_id=item_id) is None:\n        return None\n    comment","    comment"),
("event add",C,"        action=ItemAction.commented,\n    )\n    session.commit()","        action=ItemAction.changed,\n    )\n    session.commit()"),
("recipient owner",C,"or_(col(User.id) == item.owner_id, col(User.id).in_(commenters))","col(User.id).in_(commenters)"),
("commenters this item",C,"ItemEvent.item_id == item.id, ItemEvent.action","ItemEvent.action"),
("recipient access",C,"        and get_comment_access(session=session, user=user, item=item)\n",""),
("own action",C,"        recipient.id != actor_id\n        and ","        "),
("opt out",C,"        and recipient.email_notifications\n",""),
("active",C,"        and recipient.is_active\n",""),
("share notify","app/api/routes/item_shares.py","is_new and notify and","is_new and"),
("test mail","app/api/routes/utils.py","if user and not user.email_notifications:","if False:"),
("setting private",C,'user.email_notifications if own else None','user.email_notifications'),
("null",M,"        if value is None:\n            raise","        if False:\n            raise"),
("escape title","app/utils.py",'"item_title": html.escape(item_title),\n            "commented_by"','"item_title": item_title,\n            "commented_by"
... [664 more characters]
````
<details><summary>result, 1844 chars</summary>

````
superuser counts caught
history filter caught
Traceback (most recent call last):
  File "/tmp/mut.py", line 37, in <module>
    s=open(f).read(); assert o in s,name
                             ^^^^^^
AssertionError: history count
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/utils.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/email-templates/test_email.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M ../packages/react-email/emails/new_account.tsx
 M ../packages/react-email/emails/reset_password.tsx
 M ../packages/react-email/ui/Layout.tsx
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-01.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ARCHIVE.json
 M ../specgraph/nodes/domain/DOM-HISTORY.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/8f7d7431b8d9_add_item_comments_and_email_.py
?? app/api/routes/item_comments.py
?? app/email-templates/item_commented.html
?? tests/api/routes/test_item_comments.py
?? tests/api/routes/test_mail_settings.py
?? ../packages/react-email/emails/item_commented.tsx
?? ../specgraph/nodes/behaviors/COMMENT-01.json
?? ../specgraph/nodes/behaviors/COMMENT-02.json
?? ../specgraph/nodes/behaviors/COMMENT-03.json
?? ../specgraph/nodes/behaviors/COMMENT-04.json
?? ../specgraph/nodes/behaviors/NOTIFY-01.json
?? ../specgraph/nodes/data-models/DM-COMMENT.json
?? ../specgraph/nodes/domain/DOM-COMMENT-PRIVACY.json
?? ../specgraph/nodes/features/COMMENTS.json
?? ../specgraph/nodes/features/NOTIFY.json
?? ../specgraph/nodes/policies/POL-MAIL.json
````
</details>

**25. Bash** 
````
grep -n -A4 "count_statement = select(func" app/api/routes/items.py | sed -n 1,20p
````
<details><summary>result, 472 chars</summary>

````
65:    count_statement = select(func.count()).select_from(Item).where(*filters)
66-    count = session.exec(count_statement).one()
67-    statement = (
68-        select(Item)
69-        .where(*filters)
--
117:    count_statement = select(func.count()).select_from(ItemEvent).where(*filters)
118-    count = session.exec(count_statement).one()
119-    statement = (
120-        select(ItemEvent, User)
121-        .outerjoin(User, col(User.id) == col(ItemEvent.actor_id))
````
</details>

**26. Bash** 
````
sed -i 's/"select(ItemEvent).where(\*filters)","select(ItemEvent).where(ItemEvent.item_id == id)"/"select_from(ItemEvent).where(*filters)","select_from(ItemEvent).where(ItemEvent.item_id == id)"/; s/^for name,f,o,n in muts:/for name,f,o,n in muts[2:]:/' /tmp/mut.py && timeout 590 python /tmp/mut.py; git diff --stat | tail -1
````
<details><summary>result, 470 chars</summary>

````
history count caught
order caught
count filter caught
list filter caught
limit cap caught
default limit caught
mine caught
max len caught
blank caught
delete ownership caught
owner deletes any caught
other item route SURVIVED
other item crud caught
archived route caught
lock create caught
event add caught
recipient owner caught
commenters this item SURVIVED
recipient access caught
own action caught
opt out caught
 23 files changed, 339 insertions(+), 32 deletions(-)
````
</details>

The run hit the time limit, so first I check that no mutation was left in the source. Two mutations survived and need tests.


**27. Bash** 
````
grep -n -A6 "return (\$" app/crud.py | grep -A5 recipient; python - <<'EOF'
p='tests/api/routes/test_item_comments.py'
s=open(p).read()
s=s.replace('''    assert response.status_code == 404
    assert other.texts() == ["Hello"]
''','''    assert response.status_code == 404
    # Not 403 either: it is not a comment of this item, whoever wrote it
    response = client.delete(f"{cast.url}/{comment_id}", headers=cast.headers["view"])
    assert response.status_code == 404
    assert other.texts() == ["Hello"]
''')
s=s.replace('''def test_comment_mails_only_with_access(''','''def test_comment_mails_only_to_commenters_of_the_item(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    cast = Cast(client, db)
    other = Cast(client, db)
    # The viewer of the first item comments on another one only
    db.add(
        ItemShare(
            item_id=other.item_id,
            user_id=cast.users["view"].id,
            permission=SharePermission.view,
        )
    )
    db.commit()
    response = client.post(
        other.url, headers=cast.headers["view"], json={"text": "there"}
    )
    assert response.status_code == 201

    send_email.reset_mock()
    cast.post("edit")

    assert cast.mailed(send_email) == ["owner"]


def test_comment_mails_only_with_access(''')
open(p,'w').write(s)
p='/work/full-stack-fastapi-template/specgraph/nodes/behaviors/COMMENT-04.json'
s=open(p).read()
s=s.replace("::test_comment_mails ","::test_comment_mails tests/api/routes/test_item_comments.py::test_comment_mails_only_to_commenters_of_the_item ",1).replace('"owner and earlier commenters once each, never the author"','"owner and earlier commenters of this item once each, never the author"')
open(p,'w').write(s)
EOF
ruff format tests
python - <<'EOF'
s=open('/tmp/mut.py').read()
s=s.replace('for name,f,o,n in muts[2:]:','for name,f,o,n in [m for m in muts if m[0] in ("other item route","commenters this item","active","share notify","test mail","setting private","null","escape title","mail try")]:')
open('/tmp/mut.py','w').write(s)
EOF
timeout 590 python /tmp/mut.py; git diff app/crud.py | grep -A6 "def wants_notification"
````
<details><summary>result, 677 chars</summary>

````
87-        recipient.id != actor_id
88-        and recipient.email_notifications
89-    )
90-
91-
92-def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
23 files left unchanged
other item route caught
commenters this item caught
Traceback (most recent call last):
  File "/tmp/mut.py", line 37, in <module>
    s=open(f).read(); assert o in s,name
                             ^^^^^^
AssertionError: active
+def wants_notification(recipient: User, *, actor_id: uuid.UUID) -> bool:
+    """
+    Whether to mail this person about something `actor_id` did.
+
+    Every mail except those about the account itself asks here first.
+    """
+    return (
````
</details>

The timeout had left the "active" mutation in `app/crud.py`. Restoring it and running the remaining mutations.


**28. Bash** 
````
sed -i 's/^        recipient.id != actor_id$/        recipient.id != actor_id\n        and recipient.is_active/' app/crud.py && sed -n 82,92p app/crud.py && timeout 590 python /tmp/mut.py; git status --short | wc -l
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- minor (my tooling): the mutation-check script was killed by the 10 min timeout and left one mutation in app/crud.py (the is_active check removed). Its `finally` does not run on SIGTERM. Found it before committing, restored it, re-ran the suite. Run long mutation batches in smaller chunks.
- minor (ursus docs/skills): ursus-implement asks to see new tests fail on the base revision; for a new feature that only yields import/404 failures, so I relied on the per-property mutations.
- minor (graph/request, guessed): DOM-HISTORY ("every action on an item is in its history", superusers can read it) collides with the privacy promise. Resolved by hiding comment entries from superusers without access.
- minor (graph/request, guessed): DOM-ACCESS says "view may only read" and superusers count as owner; the request contradicts both for comments. Changed the rule narrowly.
EOF
````
<details><summary>result, 447 chars</summary>

````
    Whether to mail this person about something `actor_id` did.

    Every mail except those about the account itself asks here first.
    """
    return (
        recipient.id != actor_id
        and recipient.is_active
        and recipient.email_notifications
    )


other item route caught
commenters this item caught
active caught
share notify caught
test mail caught
setting private caught
null caught
escape title caught
mail try caught
39
````
</details>

All mutations are now caught. Final full run on the finished tree, then the commit.


**29. Bash** 
````
cd /work/full-stack-fastapi-template && (timeout 590 python /tmp/verify.py) && (cd backend && pytest -q -p no:warnings 2>&1 | tail -3 && alembic check 2>&1 | tail -1 && mypy app && ty check app && ruff check app tests && ruff format app tests --check) && (cd packages/react-email && npx biome check . | tail -2) && ursus check --strict && git status --short
````
<details><summary>result, 658 chars</summary>

````
46 commands, 0 failed
Command did not complete within its 600s timeout and was moved to the background (ID: b2lf5wnb9). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/d9fd7344-8a94-41e1-8b43-9151df35d425/tasks/b2lf5wnb9.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

The final run is still going in the background. I'll commit once it finishes.


**30. Bash** 
````
f=/tmp/claude-0/-work-full-stack-fastapi-template/d9fd7344-8a94-41e1-8b43-9151df35d425/tasks/b2lf5wnb9.output; until grep -qE "ok: 0 error|FAIL|rror:" $f; do sleep 10; done; sleep 5; cat $f
````
<details><summary>result, 2115 chars</summary>

````
46 commands, 0 failed
........................................................................ [ 80%]
..................................                                       [100%]
178 passed in 126.62s (0:02:06)
No new upgrade operations detected.
Success: no issues found in 21 source files
All checks passed!
All checks passed!
44 files already formatted
Checked 13 files in 12ms. No fixes applied.
ok: 0 error(s), 0 warning(s)
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_archive.py
 M packages/react-email/emails/new_account.tsx
 M packages/react-email/emails/reset_password.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/domain/DOM-ARCHIVE.json
 M specgraph/nodes/domain/DOM-HISTORY.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/8f7d7431b8d9_add_item_comments_and_email_.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? backend/tests/api/routes/test_item_comments.py
?? backend/tests/api/routes/test_mail_settings.py
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/COMMENT-01.json
?? specgraph/nodes/behaviors/COMMENT-02.json
?? specgraph/nodes/behaviors/COMMENT-03.json
?? specgraph/nodes/behaviors/COMMENT-04.json
?? specgraph/nodes/behaviors/NOTIFY-01.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/domain/DOM-COMMENT-PRIVACY.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/NOTIFY.json
?? specgraph/nodes/policies/POL-MAIL.json

[exited with code 0]
````
</details>

**31. Bash** 
````
cd /work/full-stack-fastapi-template && git add -A && git commit -q -F - <<'EOF'
Add comments on items and a setting to switch mails off

Comments on items (list, add, delete), a mail about new comments, and
email_notifications in /users/me. Superusers learn nothing about comments
on items that are not theirs or shared with them.

Open decisions:
- DOM-ACCESS: was "view may only read" and "Everything else about an item ... is up to the owner and superusers"; now edit and view may also comment and remove their own comments, and superusers count for nothing there. Alternative: none that meets the request.
- DOM-ACCESS: was "they may do everything"; now "with the item and its shares ... they may do everything".
- DEC-ACCESS: comment routes use get_comment_access instead of get_item_access. Alternative: a flag on get_item_access.
- DOM-HISTORY, HIST-01: comments and deletions are history entries, hidden (also from count) from superusers without access. Alternative: keep comments out of the history.
- DOM-COMMENT-PRIVACY: a superuser may still share an item with themselves and then reads its comments (MANAGE-01 unchanged). Alternative: forbid self-shares.
- COMMENT-02, COMMENT-03: archived items refuse new comments and deletions with 409, comments stay readable (DOM-ARCHIVE).
- COMMENT-03: only the owner removes others' comments, not a superuser who merely has a share. On an archived item the 409 comes before "not your comment".
- COMMENT-04: people whose comments were all removed still get mails; deactivated accounts get none. Alternative: only current comments.
- DM-COMMENT: comments stay when the author's account is deleted ("Former member"). Alternative: delete them.
- NOTIFY-01: email_notifications is null for everyone but the person, superusers included.
- MAIL-01, POL-MAIL: no share mail for a self-share; the test mail is not sent to an account with mails off, and the answer says so.
- POL-MAIL: the test mail and password recovery are still sent to the person who asked for them.
EOF
ursus sync --code backend/app packages/react-email; git status --short | head; git log --oneline | head -2
````
<details><summary>result, 140 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
5ade742 Add comments on items and a setting to switch mails off
15e5890 Add archiving of items
````
</details>

Comments and the mail setting are built in `backend/`, and everything is in one commit (`5ade742`).

**What you got**
- **Comments:** list, add and delete at `/items/{id}/comments`.
- **Privacy:** a superuser gets 403 on an item that isn't theirs or shared with them. Comment entries are also left out of that item's history for them, including the total count.
- **Mail:** comment mails go to the owner and earlier commenters who still have access.
- **Setting:** `email_notifications` in `/users/me`, on by default, including for existing accounts.
- **Footer:** every mail you can switch off now ends with your sentence. I changed the React Email templates, re-exported them, and added a database migration and the spec nodes.

**Check this before relying on the privacy statement:** a superuser can still share any item with themselves and then read its comments. That follows your wording ("shared with them"), and the share shows up in the item's history. A superuser can also set someone's password and sign in as them. If the statement should rule these out, that needs a further change.

**What I decided for you**
- **Older rules:** people with `view` access may now comment, although they could "only read" before. Superuser rights count for nothing on comments.
- **History:** adding and deleting comments are recorded there, because the project requires every action on an item to be.
- **Archived items:** comments can be read, but not added or deleted (409).
- **Deleting:** only the real owner can remove other people's comments. A superuser who merely has a share can't.
- **Deleted comments and accounts:** someone whose comments were all deleted still gets mails about new ones. Comments from a deleted account stay, shown as "Former member".
- **Own actions:** a superuser sharing an item with themselves no longer gets a mail.
- **Test mail:** it isn't sent to an account with mails off, and the response says so, which tells the superuser that person's setting. A superuser can still send one to their own address.
- **Password recovery:** it is still sent, even though the person triggered it themselves.

The commit message lists these under "Open decisions", with the alternatives.

**Checks on the final code**

| Check | Result |
|---|---|
| `pytest` | 178 passed |
| `mypy app`, `ty check app`, `ruff check`, `ruff format --check` | clean |
| `alembic check`, migration down and up | passed |
| All 46 verification commands in the spec graph | passed |
| `ursus check --strict`, `ursus sync` | ok |
| Biome on the mail templates | no fixes needed |

I also broke the key rules in the code one at a time to see that a test fails. Two went unnoticed at first, and I added tests for both.

I did not regenerate the frontend client, since this is backend only. The work log is in `/work/handoff/worklog.md`.
