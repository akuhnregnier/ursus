# 3 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls; ls specgraph .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 12541 chars</summary>

````
053009b Add item archive: put items away and freeze them
64da76d Add item history and stop showing email addresses to others
7e68045 Initial commit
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
    - **A node contradi
... [10041 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; ls specgraph/nodes; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/node-types.md
````
<details><summary>result, 22883 chars</summary>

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

... [20383 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png'; cat app/models.py app/api/routes/items.py app/api/routes/users.py app/api/deps.py app/utils.py app/crud.py
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (39.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/cc038955-9c43-46f2-9c72-95391c4e0d24/tool-results/bce14j46z.txt

Preview (start and end):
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
app/alembic/versions/5b2e9d4a7c31_add_itemhistory_table.py
app/alembic/versions/8d3f1a6b2c94_add_archived_at_to_item.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
[… 37.2KB omitted …]
    )
    unchanged_statement = select(col(ItemShare.user_id)).where(
        ItemShare.item_id == item_id,
        ItemShare.user_id == user_id,
        ItemShare.permission == permission,
    )
    while True:
        action: ItemAction | None = None
        if session.exec(insert_statement).first() is not None:
            action = ItemAction.shared
        elif session.exec(update_statement).first() is not None:
            action = ItemAction.permission_changed
        elif session.exec(unchanged_statement).first() is None:
            # The share was removed in between: insert again
            continue
        if action:
            add_item_history(
                session=session, item_id=item_id, user_id=actor_id, action=action
            )
        session.commit()
        return action == ItemAction.shared


def remove_item_share(
    *, session: Session, item_id: uuid.UUID, user_id: uuid.UUID, actor_id: uuid.UUID
) -> bool:
    """
    Remove the user's share on the item. Return False if there was none.
    """
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == user_id)
        .returning(col(ItemShare.user_id))
    )
    if session.exec(statement).first() is None:
        return False
    add_item_history(
        session=session,
        item_id=item_id,
        user_id=actor_id,
        action=ItemAction.unshared,
    )
    session.commit()
    return True
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/api/routes/items.py
````
<details><summary>result, 13434 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlalchemy import DateTime, Index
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


# Properties to return via API, id is always required.
# `email` is only filled in when the account is the caller's own, `name` is what
# others see: build instances with crud.to_user_public.
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    name: str
    is_active: bool
    is_superuser: bool
    full_name: str | None
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# P
... [10934 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/deps.py app/utils.py
````
<details><summary>result, 14106 chars</summary>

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

    users_public = [crud.to_user_public(user, viewer=current_user) for user in users]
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
    return crud.to_user_public(user, viewer=current_user)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.ge
... [11606 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in features/*.json policies/*.json decisions/*.json domain/*.json data-models/*.json; do echo "== $f"; jq -c 'del(.["$schema"])' $f; done
````
<details><summary>result, 16911 chars</summary>

````
== features/APP.json
{"id":"APP","type":"feature","title":"Item app","description":"The product: items that people own and share. Backend only (backend/); all paths are below /api/v1.","links":{"contains":["SHARE","HISTORY","NAMES","ARCHIVE"]}}
== features/ARCHIVE.json
{"id":"ARCHIVE","type":"feature","title":"Archive","description":"People put items away instead of deleting them, and bring them back.","links":{"contains":["DM-ARCHIVE","ARCH-01","ARCH-02","ARCH-03"]}}
== features/HISTORY.json
{"id":"HISTORY","type":"feature","title":"Item history","description":"What happened to an item.","links":{"contains":["DM-HISTORY","HIST-01","HIST-02"]}}
== features/NAMES.json
{"id":"NAMES","type":"feature","title":"How people are shown to others","description":"Names instead of email addresses.","links":{"contains":["NAME-01"]}}
== features/SHARE-DATA.json
{"id":"SHARE-DATA","type":"feature","title":"Share storage","description":"The share table, its migration and its lifetime.","links":{"contains":["DM-SHARE","DATA-01","DATA-02"]}}
== features/SHARE-ITEMS.json
{"id":"SHARE-ITEMS","type":"feature","title":"Item endpoints for shared users","description":"What the existing /items endpoints do once items can be shared.","links":{"contains":["ITEM-01","ITEM-02","ITEM-03","ITEM-04","ITEM-05","ITEM-06","ITEM-07"]}}
== features/SHARE-MAIL.json
{"id":"SHARE-MAIL","type":"feature","title":"Share notification email","description":"The email a person gets when an item is first shared with them.","links":{"contains":["MAIL-01","MAIL-02"]}}
== features/SHARE-MANAGE.json
{"id":"SHARE-MANAGE","type":"feature","title":"Share management endpoints","description":"Endpoints under /items/{id}/shares.","links":{"contains":["MANAGE-01","MANAGE-02","MANAGE-03","MANAGE-04","MANAGE-05","MANAGE-06","MANAGE-07"]}}
== features/SHARE.json
{"id":"SHARE","type":"feature","title":"Share items with other users","description":"Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.","links":{"contains":["SHARE-DATA","SHARE-ITEMS","SHARE-MANAGE","SHARE-MAIL"]}}
== policies/POL-API.json
{"id":"POL-API","type":"policy","title":"Rules for new parts of the API","statement":"Everything added to the API follows two rules, so that clients know what to expect. (1) A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422. (2) Where something new is created, the answer is 201. The addresses that exist already stay as they are
... [14411 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in behaviors/*.json; do echo "== $f"; jq -c 'del(.["$schema"])' $f; done
````
<details><summary>result, 21611 chars</summary>

````
== behaviors/ARCH-01.json
{"id":"ARCH-01","type":"behavior","title":"Owner archives and restores an item","expectation":"When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200; others get 403 `Not enough permissions`, an unknown item 404 `Item not found`.","constraints":["Archiving an archived item or restoring one that is not archived changes nothing (archived_at stays, no history entry) and is no error.","200, not 201, because nothing is created."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore tests/api/routes/test_item_archive.py::test_only_owner_and_superusers_put_away","asserts":["owner and superuser archive and restore; the answer is the item with archived_at set or null and nothing else changed","repeating either changes and records nothing","one `archived` and one `restored` entry with the actor","edit, view and stranger get 403 on both and nothing changes; unknown item 404"]}],"links":{"depends_on":["DM-ARCHIVE"]}}
== behaviors/ARCH-02.json
{"id":"ARCH-02","type":"behavior","title":"The archive is listed on request","expectation":"When GET /items/?archived=true is called, `data` and `count` cover the archived items instead of the others, for no scope and for every `scope` alike; without `archived` (or with false) they cover only items that are not archived.","constraints":["Apart from that, scope, order (newest created first, not last archived), skip and limit work as without `archived`."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_in_the_archive","asserts":["no scope, shared and all: each item is in exactly one of the two listings, for owner, recipients and superuser, and count matches"]}],"links":{"depends_on":["DM-ARCHIVE"]}}
== behaviors/ARCH-03.json
{"id":"ARCH-03","type":"behavior","title":"An archived item still opens by its address","expectation":"When someone who could open an item before it was archived reads it, its history or (owner and superusers) its shares, they get it as before; `access` still says owner, edit or view.","verification":[{"command":"cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_item_still_opens_by_its_address","asserts":["owner, superuser, edit and view get the item with their access and its history; the owner lists the shares; a stranger gets 403"]}],"lin
... [19111 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/crud.py; cat app/api/main.py app/api/routes/private.py app/api/routes/login.py; cat app/api/routes/utils.py
````
<details><summary>result, 22137 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, check_not_archived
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
    session: SessionDep, current_user: User, id: uuid.UUID, *, for_change: bool = False
) -> tuple[Item, ItemAccess | None]:
    if for_change:
        item = crud.get_item_for_change(session=session, item_id=id)
    else:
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
    item, access = get_item_and_access(session, current_user, id, for_change=True)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    check_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot 
... [19637 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_api_rules.py; cat tests/conftest.py tests/utils/*.py; sed -n 1,80p tests/api/routes/test_item_shares.py; grep -n "send_email\|def test_share_email" -A0 tests/api/routes/*.py | head -40; ls app/email-templates ../packages/react-email/emails; cat ../packages/react-email/emails/item_shared.tsx ../packages/react-email/package.json app/email-templates/item_shared.html; grep -n "test_history_records_every_action\|def test_archived_item_still\|every.*route\|app.routes\|openapi" -r tests | head -30
````
<details><summary>result, 19653 chars</summary>

````
"""Rules every address added to the API has to follow."""

from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

# Addresses that keep their behaviour because the frontend depends on them.
# Nothing is ever added to these two sets.
UNCAPPED_LISTS = {f"{API}/items/", f"{API}/users/", f"{API}/items/{{id}}/shares"}
EARLIER_POSTS = {
    f"{API}/login/access-token",
    f"{API}/login/test-token",
    f"{API}/password-recovery/{{email}}",
    f"{API}/password-recovery-html-content/{{email}}",
    f"{API}/reset-password/",
    f"{API}/users/",
    f"{API}/users/signup",
    f"{API}/items/",
    f"{API}/items/{{id}}/shares",
    f"{API}/private/users/",
}


# POSTs that create nothing and therefore answer 200
POSTS_CREATING_NOTHING = {
    f"{API}/items/{{id}}/archive",
    f"{API}/items/{{id}}/restore",
}


def operations(method: str) -> dict[str, Any]:
    paths = app.openapi()["paths"]
    return {path: ops[method] for path, ops in paths.items() if method in ops}


def is_list(schema: dict[str, Any], operation: dict[str, Any]) -> bool:
    content = operation["responses"]["200"].get("content", {})
    ref = content.get("application/json", {}).get("schema", {}).get("$ref")
    if not ref:
        return False
    model = schema["components"]["schemas"][ref.rsplit("/", 1)[1]]
    return "data" in model.get("properties", {})


def test_new_lists_give_at_most_100_entries() -> None:
    schema = app.openapi()
    checked = []
    for path, operation in operations("get").items():
        if path in UNCAPPED_LISTS or not is_list(schema, operation):
            continue
        limits = [p for p in operation.get("parameters", []) if p["name"] == "limit"]
        assert limits, path
        assert limits[0]["schema"]["maximum"] == 100, path
        assert limits[0]["schema"]["default"] <= 100, path
        checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked


def test_new_posts_answer_201() -> None:
    # A POST that creates nothing needs its own, stated exemption here
    for path, operation in operations("post").items():
        if path not in EARLIER_POSTS | POSTS_CREATING_NOTHING:
            assert "201" in operation["responses"], path
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models im
... [17153 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 250,420p tests/api/routes/test_item_archive.py; sed -n 75,220p tests/api/routes/test_item_history.py; sed -n 355,500p tests/api/routes/test_item_shares.py; grep -rn "set(.*keys\|== {" tests/api/routes/test_names.py tests/api/routes/test_users.py | head; cat app/core/config.py | sed -n 40,130p; cat app/alembic/versions/8d3f*.py; alembic heads; cat ../packages/react-email/ui/Layout.tsx; ls ../node_modules ../packages/react-email/node_modules 2>/dev/null | head; which bun; cat ../.pre-commit-config.yaml; cat ../hooks/* 2>/dev/null | head -30; grep -rn "Gemfile\|parse_cors" /dev/null
````
<details><summary>result, 22482 chars</summary>

````
        client.delete(f"{w.url}/shares/{w.viewer.id}", headers=w.editor_h),
        client.delete(f"{w.url}/shares/{w.stranger.id}", headers=w.stranger_h),
        client.delete(w.url, headers=w.editor_h),
    ):
        assert response.status_code == 403


@pytest.mark.parametrize("who", ["owner", "admin"])
def test_archived_item_can_be_deleted(
    client: TestClient, db: Session, who: str
) -> None:
    w = World(client, db)
    archive(client, w.owner_h, w.url)
    assert client.delete(w.url, headers=getattr(w, f"{who}_h")).status_code == 200
    db.expire_all()
    assert db.get(Item, w.item_id) is None


def test_account_deletion_ends_shares_on_archived_items(
    client: TestClient, db: Session
) -> None:
    w = World(client, db)
    archive(client, w.owner_h, w.url)
    assert client.delete(f"{USERS}/me", headers=w.viewer_h).status_code == 200
    assert state(db, w.item_id)[1] == {w.editor.id: SharePermission.edit}
    assert events(client, w.owner_h, w.item_id)[0][0] == "unshared"
    # And the owner's account takes its archived items with it
    assert client.delete(f"{USERS}/me", headers=w.owner_h).status_code == 200
    db.expire_all()
    assert db.get(Item, w.item_id) is None


def item_writes() -> set[tuple[str, str]]:
    """Every (method, path) below one item that is not a read."""
    prefix = f"{ITEMS}/{{id}}"
    return {
        (method, path.removeprefix(prefix))
        for path, operations in app.openapi()["paths"].items()
        if path.startswith(prefix)
        for method in operations
        if method != "get"
    }


# How to call each of them. A new route has to be added here, which puts it
# under the two tests below
BODIES: dict[tuple[str, str], dict[str, str] | None] = {
    ("put", ""): {"title": "x"},
    ("delete", ""): None,
    ("post", "/archive"): None,
    ("post", "/restore"): None,
    ("post", "/shares"): {"email": "nobody@example.com", "permission": "view"},
    ("delete", "/shares/{user_id}"): None,
}


def test_every_change_but_restore_and_delete_is_frozen(
    client: TestClient, db: Session
) -> None:
    assert item_writes() == set(BODIES)
    w = World(client, db)
    archive(client, w.owner_h, w.url)
    before = state(db, w.item_id)
    allowed = {("delete", ""), ("post", "/restore"), ("post", "/archive")}
    for method, path in item_writes() - allowed:
        response = client.request(
            method,
            w.url + path.format(user_id=w.viewer.id),
            headers=w.admin_h,
        
... [19982 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, n=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == n, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr, field_validator\n")
sub(m, "from sqlalchemy import DateTime, Index\n", "from sqlalchemy import DateTime, Index, true\n")
sub(m, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    # Only applied when sent; null is refused
    email_notifications: bool = True


class UpdatePassword""")
sub(m, """    hashed_password: str
    created_at""", """    hashed_password: str
    # Off: no mail except about the account itself (POL-MAIL)
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    created_at""")
sub(m, """# `email` is only filled in when the account is the caller's own, `name` is what
# others see:""", """# `email` and `email_notifications` are only filled in when the account is the
# caller's own, `name` is what others see:""")
sub(m, """    full_name: str | None
    created_at: datetime | None = None


class UsersPublic""", """    full_name: str | None
    email_notifications: bool | None
    created_at: datetime | None = None


class UsersPublic""")
sub(m, """    restored = "restored"
""", """    restored = "restored"
    commented = "commented"
    comment_removed = "comment_removed"


# History actions that would tell that an item has comments
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_removed)
""")
sub(m, """# Properties to return via API, id is always required
class ItemPublic(ItemBase):""", """# Database model. Comments go with the item, but stay when the author is deleted
class Comment(SQLModel, table=True):
    __table_args__ = (Index("ix_comment_item_id_created_at", "item_id", "created_at"),)

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", ondelete="CASCADE")
    user_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


# Properties to receive when commenting
class CommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def check_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Text must not be blank")
        # PostgreSQL cannot store it
        if "\\x00" in value:
            raise ValueError("Text must not contain null characters")
        return value


# Properties to return via API
class Comment
... [16688 more characters]
````
<details><summary>result, 1235 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 8d3f1a6b2c94 -> a4c7e2b19d53, Add comment table and user.email_notifications
INFO  [alembic.runtime.migration] Running downgrade a4c7e2b19d53 -> 8d3f1a6b2c94, Add comment table and user.email_notifications
INFO  [alembic.runtime.migration] Running upgrade 8d3f1a6b2c94 -> a4c7e2b19d53, Add comment table and user.email_notifications
No new upgrade operations detected.
14:    "email:export": "bun run --filter emails export"
$ bun run --filter emails export
emails export: /usr/bin/bash: line 1: email: command not found
emails export: Exited with code 127
error: script "email:export" exited with code 127
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? backend/app/alembic/versions/a4c7e2b19d53_add_comments_and_email_notifications.py
?? backend/app/api/routes/comments.py
?? packages/react-email/emails/item_commented.tsx
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; timeout 90 bun install --frozen-lockfile 2>&1 | tail -5; git status --short | grep -v backend
````
<details><summary>result, 262 chars</summary>

````
[0.04ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [323.00ms]
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? packages/react-email/emails/item_commented.tsx
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; bun run email:export 2>&1 | tail -12; git status --short; git diff --stat; for f in backend/app/email-templates/*.html; do echo "$f $(grep -c 'You can switch these mails off in your settings\.' $f)"; done
````
<details><summary>result, 2110 chars</summary>

````
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? backend/app/alembic/versions/a4c7e2b19d53_add_comments_and_email_notifications.py
?? backend/app/api/routes/comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
 backend/app/api/main.py                      | 11 +++-
 backend/app/api/routes/item_shares.py        |  9 ++-
 backend/app/api/routes/items.py              | 12 ++--
 backend/app/api/routes/utils.py              |  9 ++-
 backend/app/crud.py                          | 94 +++++++++++++++++++++++++++-
 backend/app/email-templates/item_shared.html |  2 +-
 backend/app/email-templates/test_email.html  |  2 +-
 backend/app/models.py                        | 66 +++++++++++++++++--
 backend/app/utils.py                         | 20 ++++++
 packages/react-email/emails/item_shared.tsx  |  1 +
 packages/react-email/emails/test_email.tsx   |  1 +
 packages/react-email/ui/Layout.tsx           | 13 ++++
 12 files changed, 223 insertions(+), 17 deletions(-)
backend/app/email-templates/item_commented.html 1
backend/app/email-templates/item_shared.html 1
backend/app/email-templates/new_account.html 0
backend/app/email-templates/reset_password.html 0
backend/app/email-templates/test_email.html 1
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; mkdir -p tests/utils
cat > tests/utils/email.py <<'EOF'
from html.parser import HTMLParser

SWITCH_OFF_SENTENCE = "You can switch these mails off in your settings."


class _Text(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.parts.append(data.strip())


def visible_text(html_content: str) -> str:
    parser = _Text()
    parser.feed(html_content)
    return " ".join(parser.parts)
EOF
cat > tests/api/routes/test_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app.core.config import settings
from app.models import Comment, Item, SharePermission, User, get_datetime_utc
from tests.api.routes.test_item_shares import add_share, headers_for, make_user
from tests.utils.email import SWITCH_OFF_SENTENCE, visible_text

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"
FORBIDDEN = (403, {"detail": "Not enough permissions"})


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled."""
    with (
        patch("app.api.routes.comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class World:
    """An item with an owner, a viewer and an editor; a stranger and a superuser."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.owner = make_user(db, full_name="Olive Owner")
        self.viewer = make_user(db, full_name="Vic Viewer")
        self.editor = make_user(db, full_name="Eddie Editor")
        self.stranger = make_user(db)
        self.admin = make_user(db, is_superuser=True)
        self.item = Item(title="Tea", owner_id=self.owner.id)
        db.add(self.item)
        db.commit()
        db.refresh(self.item)
        add_share(db, self.item, self.viewer)
        add_share(db, self.item, self.editor, SharePermission.edit)
        self.item_id = self.item.id
        self.url = f"{ITEMS}/{self.item_id}"
        self.comments = f"{self.url}/comments"
        self.headers = {
            user.id: headers_for(client, db, user)
            for user in (
                self.owner,
                self.viewer,
                self.editor,
                self.stranger,
                self.admin,
            )
        }

    def h(self, user: User) -> dict[str, str]:
        return self.headers[user.id]

    def comment(self, user: User, text: str = "Hello") -> str:
        response = self.client.post(
            self.comments, headers=self.h(user), json={"text": text}
        )
        asse
... [21386 more characters]
````
<details><summary>result, 1784 chars</summary>

````
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_comments.py: 28 warnings
tests/api/routes/test_email_notifications.py: 7 warnings
tests/api/routes/test_item_archive.py: 16 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_comments.py: 28 warnings
tests/api/routes/test_email_notifications.py: 7 warnings
tests/api/routes/test_item_archive.py: 16 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
177 passed, 269 warnings in 99.74s (0:01:39)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
45 files already formatted
````
</details>

Code, mails and tests are green. Now the graph.


**15. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | head -40; ursus link --help | head; 
````
<details><summary>result, 1908 chars</summary>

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
Add a link: `ursus link FROM depends_on TO`

Usage: ursus link [OPTIONS] <FROM> <EDGE> <TO>

Arguments:
  <FROM>  
  <EDGE>  
  <TO>    

Options:
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/graph.py <<'EOF'
import json, subprocess, pathlib

def new(ty, id, title, parent=None, links=(), constraints=(), checks=(), **kw):
    cmd = ["ursus", "new", ty, id, "--title", title]
    for k, v in kw.items():
        cmd += [f"--{k}", v]
    if parent: cmd += ["--parent", parent]
    for l in links: cmd += ["--link", l]
    for c in constraints: cmd += ["--constraint", c]
    if checks: cmd += ["--verification", checks[0][0]]
    for a in (checks[0][1] if checks else []): cmd += ["--assert", a]
    subprocess.run(cmd, check=True)

T = "cd backend && pytest "
C = T + "tests/api/routes/test_comments.py::"
N = T + "tests/api/routes/test_email_notifications.py"

new("feature", "COMMENTS", "Comments on items", parent="APP",
    description="People who share an item discuss it at the item.")
new("feature", "NOTIFY", "Mail notifications", parent="APP",
    description="Which mails people get and how they switch them off.")

new("policy", "POL-COMMENT-PRIVACY", "Comments are none of a superuser's business", severity="hard",
    statement="What people write to each other on an item is for the item's owner and the people it is shared with, and for nobody else. Being a superuser counts for nothing here: unless the item belongs to them or is shared with them, a superuser learns nothing about its comments, neither what they say nor that there are any, and is answered 403 where they ask for them. We promise this in our privacy statement. It binds everything that exists or is added later: routes, lists, numbers, history entries, mails, exports, fields of other answers and error messages. Whatever touches comments decides with `crud.get_item_membership`, never with `crud.get_item_access`.",
    checks=[(C + "test_no_access_for_others_and_superusers " + "tests/api/routes/test_comments.py::test_superuser_history_hides_comments tests/api/routes/test_comments.py::test_superuser_who_owns_or_is_shared",
             ["a superuser without ownership or share gets 403 on reading, adding and removing comments, also on an archived item", "that superuser's item history shows no sign of comments, neither in data nor in count", "a superuser who owns the item or has a share reads them; with a share they remove only their own"])])
subprocess.run(["ursus", "link", "POL-COMMENT-PRIVACY", "constrains", "APP"], check=True)

new("policy", "POL-MAIL", "Who gets mail at all", severity="hard",
    statement="Whatever mail we send, now or added later, on whatever occasion: (1) people who switched `email_notifications` off do not get it; (2) nobody gets a mail about something they did themselves; (3) it ends with the sentence `You can switch these mails off in your settings.`. The one exception from (1) and (3) are mails about the account itself: the new account mail and the forgotten password mail, which are always sent. Code that sends a notification asks `crud.wants_notification(user, actor_id=...)`.",
    checks=[(N + " tests/api/ro
... [10834 more characters]
````
<details><summary>result, 1039 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, MAIL-01, POL-HISTORY, DM-HISTORY, HIST-01, POL-OWNER, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, NOTIFY-01, NOTIFY-02
Changed, but not in what they say: APP, POL-ARCHIVE-FROZEN

Not edited, but built on a change. Read each one:
HIST-02	History starts empty and goes with the item	via DM-HISTORY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 25 nodes
DEC-ACCESS	One function decides item access	binds 18 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 32 nodes
POL-OWNER	Editors work on content, the rest is the owner's	binds 32 nodes
POL-COMMENT-PRIVACY	Comments are none of a superuser's business	binds 32 nodes
POL-MAIL	Who gets mail at all	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

The graph passes `check --strict`. Next, as the implement skill asks, I'll break each stated property in the source and confirm that a test notices.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
R="app/api/routes/comments.py"; C="app/crud.py"; I="app/api/routes/items.py"; S="app/api/routes/item_shares.py"
M="app/models.py"; U="app/api/routes/utils.py"; T="app/utils.py"
muts = [
 (C,'    if item.owner_id == user.id:\n        return ItemAccess.owner\n    share','    if user.is_superuser or item.owner_id == user.id:\n        return ItemAccess.owner\n    share'),
 (I,"    if not crud.get_item_membership(session=session, user=current_user, item=item):\n        filters","    if False:\n        filters"),
 (I,"count_statement = select(func.count()).select_from(ItemHistory).where(*filters)","count_statement = select(func.count()).select_from(ItemHistory).where(ItemHistory.item_id == id)"),
 (R,"select(func.count()).select_from(Comment).where(Comment.item_id == id)","select(func.count()).select_from(Comment)"),
 (R,"        .where(Comment.item_id == id)\n","\n"),
 (R,".order_by(col(Comment.created_at), col(Comment.id))",".order_by(col(Comment.created_at).desc(), col(Comment.id))"),
 (R,"Query(ge=0, le=100)] = 100","Query(ge=0, le=200)] = 100"),
 (R,"Query(ge=0, le=100)] = 100","Query(ge=0, le=100)] = 50"),
 (R,"mine=comment.user_id == viewer_id","mine=True"),
 (R,"    check_not_archived(item)\n    comment = crud","    comment = crud"),
 (R,"    check_not_archived(item)\n    comment = session","    comment = session"),
 (R,"if not comment or comment.item_id != id:","if not comment:"),
 (R,"if membership != ItemAccess.owner and comment.user_id != current_user.id:","if False:"),
 (R,"status_code=201","status_code=200"),
 (M,"text: str = Field(min_length=1, max_length=2000)\n\n    @","text: str = Field(min_length=1, max_length=2001)\n\n    @"),
 (M,"if not value.strip():","if False:"),
 (M,'if "\\x00" in value:','if False:'),
 (M,"    email_notifications: bool = True\n","    email_notifications: bool | None = True\n"),
 (C,"return user.is_active and user.email_notifications and user.id != actor_id","return user.email_notifications and user.id != actor_id"),
 (C,"return user.is_active and user.email_notifications and user.id != actor_id","return user.is_active and user.id != actor_id"),
 (C,"return user.is_active and user.email_notifications and user.id != actor_id","return user.is_active and user.email_notifications"),
 (C,"and_(col(User.id).in_(commented), col(User.id).in_(shared_with))","col(User.id).in_(commented)"),
 (C,"and_(col(User.id).in_(commented), col(User.id).in_(shared_with))","col(User.id).in_(shared_with)"),
 (C,"ItemHistory.item_id == item.id, ItemHistory.action == ItemAction.commented","ItemHistory.action == ItemAction.commented"),
 (C,"            col(User.id) == item.owner_id,\n","            col(User.id) == None,\n"),
 (C,'''                user.email_notifications if user.id == viewer.id else None''','''                user.email_notifications'''),
 (C,"func.lower(User.email) == email.lower()","User.email == email"),
 (S,"        an
... [899 more characters]
````
<details><summary>result, 2746 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/cc038955-9c43-46f2-9c72-95391c4e0d24/tasks/bkftejd1c.output]
caught app/api/routes/comments.py '        .where(Comment.item_id == id)\n' -> '\n'
caught app/api/routes/comments.py '.order_by(col(Comment.created_at), col(Comment.id))' -> '.order_by(col(Comment.created_at).desc()'
caught app/api/routes/comments.py 'Query(ge=0, le=100)] = 100' -> 'Query(ge=0, le=200)] = 100'
caught app/api/routes/comments.py 'Query(ge=0, le=100)] = 100' -> 'Query(ge=0, le=100)] = 50'
caught app/api/routes/comments.py 'mine=comment.user_id == viewer_id' -> 'mine=True'
caught app/api/routes/comments.py '    check_not_archived(item)\n    comment = crud' -> '    comment = crud'
caught app/api/routes/comments.py '    check_not_archived(item)\n    comment = session' -> '    comment = session'
caught app/api/routes/comments.py 'if not comment or comment.item_id != id:' -> 'if not comment:'
caught app/api/routes/comments.py 'if membership != ItemAccess.owner and comment.user_id != cur' -> 'if False:'
caught app/api/routes/comments.py 'status_code=201' -> 'status_code=200'
caught app/models.py 'text: str = Field(min_length=1, max_length=2000)\n\n    @' -> 'text: str = Field(min_length=1, max_leng'
caught app/models.py 'if not value.strip():' -> 'if False:'
caught app/models.py 'if "\\x00" in value:' -> 'if False:'
caught app/models.py '    email_notifications: bool = True\n' -> '    email_notifications: bool | None = T'
caught app/crud.py 'return user.is_active and user.email_notifications and user.' -> 'return user.email_notifications and user'
caught app/crud.py 'return user.is_active and user.email_notifications and user.' -> 'return user.is_active and user.id != act'
caught app/crud.py 'return user.is_active and user.email_notifications and user.' -> 'return user.is_active and user.email_not'
caught app/crud.py 'and_(col(User.id).in_(commented), col(User.id).in_(shared_wi' -> 'col(User.id).in_(commented)'
caught app/crud.py 'and_(col(User.id).in_(commented), col(User.id).in_(shared_wi' -> 'col(User.id).in_(shared_with)'
Command did not complete within its 600s timeout and was moved to the background (ID: bkftejd1c). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/cc038955-9c43-46f2-9c72-95391c4e0d24/tasks/bkftejd1c.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is runn
... [246 more characters]
````
</details>

**18. Bash** 
````
until ! pgrep -f "python /tmp/mut.py" >/dev/null; do sleep 15; done; grep -E "caught|SURVIVED" /tmp/claude-0/-work-full-stack-fastapi-template/cc038955-9c43-46f2-9c72-95391c4e0d24/tasks/bkftejd1c.output | grep -cE caught; grep SURVIVED /tmp/claude-0/-work-full-stack-fastapi-template/cc038955-9c43-46f2-9c72-95391c4e0d24/tasks/bkftejd1c.output; tail -14 /tmp/claude-0/-work-full-stack-fastapi-template/cc038955-9c43-46f2-9c72-95391c4e0d24/tasks/bkftejd1c.output; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 3092 chars</summary>

````
31
caught app/crud.py 'return user.is_active and user.email_notifications and user.' -> 'return user.is_active and user.email_not'
caught app/crud.py 'and_(col(User.id).in_(commented), col(User.id).in_(shared_wi' -> 'col(User.id).in_(commented)'
caught app/crud.py 'and_(col(User.id).in_(commented), col(User.id).in_(shared_wi' -> 'col(User.id).in_(shared_with)'
caught app/crud.py 'ItemHistory.item_id == item.id, ItemHistory.action == ItemAc' -> 'ItemHistory.action == ItemAction.comment'
caught app/crud.py '            col(User.id) == item.owner_id,\n' -> '            col(User.id) == None,\n'
caught app/crud.py '                user.email_notifications if user.id == viewe' -> '                user.email_notifications'
caught app/crud.py 'func.lower(User.email) == email.lower()' -> 'User.email == email'
caught app/api/routes/item_shares.py '        and crud.wants_notification(recipient, actor_id=acto' -> ''
caught app/api/routes/utils.py '    if crud.has_notifications_off(session=session, email=ema' -> '    if False:'
caught app/utils.py '"item_title": html.escape(item_title),\n            "author_n' -> '"item_title": item_title,\n            "a'
caught app/api/routes/comments.py '    except Exception:\n        logger' -> '    except ValueError:\n        logger'
 23 files changed, 316 insertions(+), 41 deletions(-)

[exited with code 0]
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
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-HISTORY.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/a4c7e2b19d53_add_comments_and_email_notifications.py
?? backend/app/api/routes/comments.py
?? backend/app/email-templates/item_commented.html
?? backend/tests/api/routes/test_comments.py
?? backend/tests/api/
... [592 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn "permission_changed\|/history" frontend/src --include=*.ts* | grep -v "client/" | head -5
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor: `bun run email:export` failed with `email: command not found` although dependencies were said to be installed. `bun install --frozen-lockfile` (437 packages, lockfile unchanged) fixed it. Wanted: node_modules present.
- minor: POL-OWNER, POL-HISTORY and DOM-ACCESS ("superuser counts as owner") all collide with the new comment privacy rule. Nobody to ask; added the narrowest exceptions I could and listed them under Open decisions in the commit.
- minor: a mutation run over three test files exceeded the 600 s foreground limit and finished in the background.
EOF
git add -A; git commit -q -F - <<'EOF'
Add comments on items and a switch for notification mails

People discuss an item at the item: list, add and remove comments below
/items/{id}/comments. The owner and earlier commenters are mailed. Superusers
get no special access to comments. `email_notifications` in /users/me switches
off every mail that is not about the account itself.

Open decisions:
- History records `commented` / `comment_removed`, hidden (data and count) from superusers without ownership or share; alternative: record nothing, breaking "whatever is done is in the history" (POL-HISTORY, POL-COMMENT-PRIVACY)
- Everyone with access, view included, may comment; only the real owner removes others' comments, not a superuser; old rule: everything but title, description and one's own share is the owner's and superusers' (POL-OWNER)
- Superuser status counts for nothing on comments; old rule: superuser counts as owner everywhere (DOM-ACCESS, DEC-ACCESS)
- A superuser can still share an item with themselves and then read it, as "shared with them" allows; alternative: forbid self-sharing (POL-COMMENT-PRIVACY)
- Archived items: comments readable, adding and removing 409 (CMT-02, CMT-03, POL-ARCHIVE-FROZEN)
- Comments of lost shares and deleted accounts stay; alternative: erase them (CMT-01)
- Losing the share also loses the right to remove one's comments (CMT-03)
- "Commented before" includes removed comments; alternative: only existing ones (CMT-04)
- Deactivated accounts get no comment mail (CMT-04)
- Test email is not sent to accounts with mails off, but may go to the superuser's own address (NOTIFY-02)
- `email_notifications` is null in other people's accounts (NOTIFY-01)
- No mail to a superuser who shares an item with themselves (POL-MAIL, MAIL-01)
EOF
ursus sync --code backend packages 2>&1 | tail -3; ursus check --strict; ursus fmt --check; echo $?; cd backend; (pytest -q -p no:warnings 2>&1 | tail -3); mypy app | tail -1; ty check app; ruff check app; ruff format app --check; alembic check 2>&1 | tail -1; git status --short
````
<details><summary>result, 413 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
0
........................................................................ [ 81%]
.................................                                        [100%]
177 passed in 111.21s (0:01:51)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
21 files already formatted
No new upgrade operations detected.
````
</details>

I've built comments on items (list, add, remove, mails) and the `email_notifications` switch, and committed it all as one commit, with the spec graph updated to match.

**What's in it**
- `GET`, `POST` and `DELETE` for `/items/{id}/comments`, with a new `comment` table and a migration.
- A mail to the owner and to earlier commenters who still have access, naming the item and the writer but not the text.
- The setting in `/users/me`, applied to share, comment and test mails, each of which now ends with your sentence. New account and password mails are unaffected.
- Nobody is mailed about their own action, including a superuser sharing an item with themselves.

**Please check this about privacy.** A superuser can still share any item with themselves and then read its comments. That fits "unless it is shared with them", and the owner can see the share in the history. A superuser can also reset other people's passwords and so sign in as them. If your privacy statement should rule these out, that needs a further change.

**What I decided for you**
- **History:** adding and removing comments is recorded, because everything done to an item must be. A superuser with no ownership or share doesn't see those entries, and they aren't counted.
- **Who can do what:** people with `view` can comment. Only the item's owner can remove other people's comments; being a superuser doesn't count. This is an exception to the existing rules on superusers and owner-only actions.
- **Archived items:** comments can be read, but not added or removed.
- **Lost access:** comments stay after someone loses their share or account. Without a share they can no longer remove their own.
- **Mail recipients:** someone whose earlier comment was removed still counts as having commented. Deactivated accounts get no comment mail.
- **Test email:** it isn't sent to an account with mails off. A superuser with mails on can still send it to their own address.
- **Other accounts:** `email_notifications` shows as `null` when you look at someone else's account.

The commit message lists these under `Open decisions:` if you want to overrule any.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 177 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check app`, `ruff format app --check` | clean |
| Migration up, down and up, then `alembic check` | no differences |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |
| Deliberately breaking the main rules in the code (31 changes) | tests caught every one |

The frontend and its generated client are unchanged, as this was backend only. The mail templates in `packages/react-email` did change, and the HTML was exported from them. The work log is in `/work/handoff/worklog.md`.
