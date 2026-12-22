# 3 / author


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/*; git status; git log --oneline | head
````
<details><summary>result, 7871 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [5371 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/59817409-62a4-4964-8020-8036592c4835/tool-results/bqkmrp7ab.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat node-types.md edge-types.md minimalism.md
````
<details><summary>result, 18818 chars</summary>

````
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (string) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `statement`, `cat
... [16318 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat workflow.md cli.md validation.md
````
<details><summary>result, 28245 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [25745 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls . app app/* app/alembic/versions tests tests/*; cat app/models.py app/crud.py app/api/routes/items.py app/api/main.py
````
<details><summary>result, 15584 chars</summary>

````
app/__init__.py
app/crud.py
app/initial_data.py
app/main.py
app/models.py
app/utils.py
tests/__init__.py
tests/conftest.py

.:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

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
1a31ce608336_add_cascade_delete_relationships.py
9c0a54914c78_add_max_length_for_string_varchar_.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

app/api:
__init__.py
deps.py
main.py
routes

app/core:
__init__.py
config.py
db.py
security.py

app/email-templates:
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
    new_pa
... [13084 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json | python -c "import json,sys;g=json.load(sys.stdin);print({k:v for k,v in g.items() if k!='nodes'})"; for f in nodes/{features,policies,domain,decisions,data-models}/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 8681 chars</summary>

````
{'specgraphVersion': '1.0.0'}
=== nodes/features/SHARE-DATA.json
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
=== nodes/features/SHARE-ITEMS.json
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
=== nodes/features/SHARE-MAIL.json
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
=== nodes/features/SHARE-MANAGE.json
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
=== nodes/features/SHARE.json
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
=== nodes/policies/POL-BACKEND.json
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new r
... [6181 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; for f in nodes/behaviors/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 18268 chars</summary>

````
=== nodes/behaviors/DATA-01.json
{
  "id": "DATA-01",
  "type": "behavior",
  "title": "Migration adds the share table and is reversible",
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
    "The migration only creates and drops itemshare; existing tables and rows are not altered."
  ],
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
=== nodes/behaviors/DATA-02.json
{
  "id": "DATA-02",
  "type": "behavior",
  "title": "Shares disappear with the item or either account",
  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.",
  "constraints": [
    "Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.",
    "Deactivating an account (is_active=false) removes nothing."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account",
      "asserts": [
        "each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows",
        "recipient test also finds the item still there"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
=== nodes/behaviors/ITEM-01.json
{
  "id": "ITEM-01",
  "type": "behavior",
  "title": "Shared users can read the item",
  "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": [
    {
      "command": "cd backend && p
... [15768 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/utils.py app/email-templates/item_shared.html app/alembic/versions/c7da77eb8a43_add_itemshare_table.py; ls tests/api/routes; cat app/api/routes/private.py app/api/routes/users.py | head -150; alembic heads; ls ../frontend/src ../frontend/src/client; ls ..
````
<details><summary>result, 21556 chars</summary>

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
... [19056 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py; sed -n 1,80p tests/api/routes/test_items_sharing.py; grep -n "def test\|ItemShare\|shares" tests/api/routes/test_items_sharing.py | head -60; cat tests/conftest.py tests/utils/user.py tests/utils/item.py; ls ../packages/react-email/emails; cat ../packages/react-email/emails/item_shared.tsx; grep -rn "slowapi\|APScheduler\|freezegun\|time.machine\|time-machine" pyproject.toml ../pyproject.toml
````
<details><summary>result, 25880 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_active: bool = True,
    is_superuser: bool = False,
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_active=is_active,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share.permission for share in db.exec(statement).all()}


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"email": user.ema
... [23380 more characters]
````
</details>

**10. MarkChapter** 
````
{
 "title": "Editing the spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**11. Bash** 
````
mkdir -p /tmp/w /work/handoff && cat > /tmp/w/edit.py <<'EOF'
import json, subprocess
G='/work/full-stack-fastapi-template/specgraph'
def u(*a): subprocess.run(['ursus','-g',G,*a],check=True)
FOLD={'B':'behaviors','F':'features','P':'policies','D':'domain','M':'data-models','C':'decisions'}
def edit(kind,i,fn):
    p=f'{G}/nodes/{FOLD[kind]}/{i}.json'; n=json.load(open(p)); fn(n)
    open(p,'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def put(kind,i,**kw):
    def f(n):
        for k,v in kw.items(): n[k]=v
    edit(kind,i,f)
T='cd backend && pytest '
I='tests/api/routes/test_invitations.py::'
S='tests/api/routes/test_item_shares.py::'
X='tests/api/routes/test_items_sharing.py::'
def ver(cmd,*a): return [{"command":cmd,"asserts":list(a)}]

# ---- groups
u('new','feature','SHARE-INVITE','--title','Invitations','--description','What an invited person does under /invitations, and how an invitation lapses.','--parent','SHARE')
put('F','SHARE',description="Owners share single items with other users as view or edit. A share starts as an invitation and takes effect only when the invited person accepts it. Backend only (backend/); all paths are below /api/v1.")
put('F','SHARE-MAIL',description="The email a person gets when they are invited to an item.")

# ---- domain
u('new','domain','DOM-INVITE','--title','Share invitation lifecycle','--statement','x','--verification','x')
u('link','DOM-INVITE','constrains','SHARE')
put('D','DOM-INVITE',
 statement="Between an item and a user who is not its owner there is at most one share, in exactly one state: `pending` (an open invitation: it can be accepted until `expires_at`) or `accepted` (`expires_at` is null). Otherwise there is none. Sharing with someone who has none creates a pending share with `expires_at` = the time of that request + 14 days. The invited person accepting makes it accepted; declining removes it; the owner withdrawing it (the same call that ends a share) removes it. A pending share is open only while now < `expires_at`; from then on it has lapsed. A lapsed invitation is treated everywhere exactly as if it had never been sent: no endpoint lists it, accepts it, declines it, withdraws it or changes it, and sharing with that person again creates a new invitation. Only the invited person can accept or decline; nobody can accept for them, not the owner and not a superuser. An accepted share never lapses and never returns to pending: changing its permission needs no new consent. Shares that existed before invitations are accepted.",
 constraints=["Decision: the 14 days are a fixed constant in the code, not a setting.",
   "Decision: lapsing is decided when a row is read, by comparing `expires_at` with the current time. There is no cleanup job; a lapsed row may stay in the table until the person is invited again or the item or account is deleted."],
 verification=[{"kind":"command","command":"pytest tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py","cwd":"backen
... [20353 more characters]
````
<details><summary>result, 5196 chars</summary>

````
created nodes/features/SHARE-INVITE.json
created nodes/domains/DOM-INVITE.json
linked
Traceback (most recent call last):
  File "/tmp/w/edit.py", line 26, in <module>
    put('D','DOM-INVITE',
    ~~~^^^^^^^^^^^^^^^^^^
     statement="Between an item and a user who is not its owner there is at most one share, in exactly one state: `pending` (an open invitation: it can be accepted until `expires_at`) or `accepted` (`expires_at` is null). Otherwise there is none. Sharing with someone who has none creates a pending share with `expires_at` = the time of that request + 14 days. The invited person accepting makes it accepted; declining removes it; the owner withdrawing it (the same call that ends a share) removes it. A pending share is open only while now < `expires_at`; from then on it has lapsed. A lapsed invitation is treated everywhere exactly as if it had never been sent: no endpoint lists it, accepts it, declines it, withdraws it or changes it, and sharing with that person again creates a new invitation. Only the invited person can accept or decline; nobody can accept for them, not the owner and not a superuser. An accepted share never lapses and never returns to pending: changing its permission needs no new consent. Shares that existed before invitations are accepted.",
     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     constraints=["Decision: the 14 days are a fixed constant in the code, not a setting.",
     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
... [2696 more characters]
````
</details>

I'm partway through editing the graph. My script stopped because `ursus new` put the new domain node in a different folder from the existing one, so I'm fixing that and resuming.


**12. Bash** 
````
cd /work/full-stack-fastapi-template && mv specgraph/nodes/domains/DOM-INVITE.json specgraph/nodes/domain/ && rmdir specgraph/nodes/domains && sed -i 's#nodes/domains/DOM-INVITE.json#nodes/domain/DOM-INVITE.json#' specgraph/graph.json
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) `ursus new domain DOM-INVITE` wrote the file to `nodes/domains/`, while the existing graph keeps domain nodes in `nodes/domain/`. My edit script assumed the existing folder and stopped. I wanted `new` to follow the folder already in use. I moved the file and fixed its path in graph.json by hand (no `ursus` command moves a node file).
EOF
python3 - <<'EOF'
s=open('/tmp/w/edit.py').read()
a=s.index("# ---- groups"); b=s.index("put('D','DOM-INVITE',")
open('/tmp/w/edit2.py','w').write(s[:a]+s[b:].replace("u('link','DATA-04','depends_on','INVITE-01') if False else None\n",""))
EOF
python3 /tmp/w/edit2.py && ursus fmt && ursus pin; ursus check --strict; ursus lint; ursus fmt --check; echo $?; git status --short
````
<details><summary>result, 1920 chars</summary>

````
created nodes/behaviors/DATA-03.json
linked
created nodes/behaviors/DATA-04.json
created nodes/behaviors/ITEM-08.json
linked
created nodes/behaviors/INVITE-01.json
linked
linked
created nodes/behaviors/INVITE-02.json
linked
created nodes/behaviors/INVITE-03.json
linked
created nodes/behaviors/INVITE-04.json
linked
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
[redundant_edge] DATA-04: DATA-04 depends_on INVITE-01 is implied via INVITE-02
[redundant_edge] INVITE-01: INVITE-01 depends_on DM-SHARE is implied via MANAGE-01
2 finding(s)
components: 1 (largest 37 node(s))
0
 M specgraph/graph.json
 M specgraph/nodes/behaviors/DATA-01.json
 M specgraph/nodes/behaviors/DATA-02.json
 M specgraph/nodes/behaviors/ITEM-01.json
 M specgraph/nodes/behaviors/ITEM-02.json
 M specgraph/nodes/behaviors/ITEM-03.json
 M specgraph/nodes/behaviors/ITEM-06.json
 M specgraph/nodes/behaviors/ITEM-07.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/behaviors/MANAGE-01.json
 M specgraph/nodes/behaviors/MANAGE-02.json
 M specgraph/nodes/behaviors/MANAGE-04.json
 M specgraph/nodes/behaviors/MANAGE-05.json
 M specgraph/nodes/behaviors/MANAGE-06.json
 M specgraph/nodes/behaviors/MANAGE-07.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/SHARE-DATA.json
 M specgraph/nodes/features/SHARE-ITEMS.json
 M specgraph/nodes/features/SHARE-MAIL.json
 M specgraph/nodes/features/SHARE.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? specgraph/nodes/behaviors/DATA-03.json
?? specgraph/nodes/behaviors/DATA-04.json
?? specgraph/nodes/behaviors/INVITE-01.json
?? specgraph/nodes/behaviors/INVITE-02.json
?? specgraph/nodes/behaviors/INVITE-03.json
?? specgraph/nodes/behaviors/INVITE-04.json
?? specgraph/nodes/behaviors/ITEM-08.json
?? specgraph/nodes/domain/DOM-INVITE.json
?? specgraph/nodes/features/SHARE-INVITE.json
````
</details>

**13. Bash** 
````
ursus unlink DATA-04 depends_on INVITE-01 && ursus unlink INVITE-01 depends_on DM-SHARE && ursus lint && ursus context SHARE --subtree > /tmp/w/ctx.txt; wc -c /tmp/w/ctx.txt; cat /tmp/w/ctx.txt
````
<details><summary>result, 2076 chars</summary>

````
<persisted-output>
Output too large (43.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/59817409-62a4-4964-8020-8036592c4835/tool-results/bisq8z6ee.txt

Preview (start and end):
unlinked
unlinked
0 finding(s)
components: 1 (largest 37 node(s))
44675 /tmp/w/ctx.txt
# SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. A share starts as an invitation and takes effect only when the invited person accepts it. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [direct], DOM-ACCESS [direct], DOM-INVITE [direct]
[… 41.9KB omitted …]
  }
}

## DEC-MAIL [decision]: Share email is sent in the background and may fail silently

{
  "category": "pattern",
  "statement": "After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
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
  }
}
</persisted-output>
````
</details>

**14. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/59817409-62a4-4964-8020-8036592c4835/tool-results/bisq8z6ee.txt",
 "limit": 260
}
````
<details><summary>result, 14426 chars</summary>

````
1	unlinked
2	unlinked
3	0 finding(s)
4	components: 1 (largest 37 node(s))
5	44675 /tmp/w/ctx.txt
6	# SHARE [feature]: Share items with other users
7	
8	{
9	  "description": "Owners share single items with other users as view or edit. A share starts as an invitation and takes effect only when the invited person accepts it. Backend only (backend/); all paths are below /api/v1."
10	}
11	
12	Rules: POL-BACKEND [direct], DOM-ACCESS [direct], DOM-INVITE [direct]
13	Contains: SHARE-DATA (Share storage), SHARE-INVITE (Invitations), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)
14	
15	# SHARE-DATA [feature]: Share storage
16	
17	{
18	  "description": "The share table, its migration and its lifetime."
19	}
20	
21	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
22	Within: SHARE
23	Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DATA-03 (Migration keeps existing shares accepted), DATA-04 (Deleting the inviter keeps the invitation), DM-SHARE (ItemShare table)
24	
25	# SHARE-ITEMS [feature]: Item endpoints for shared users
26	
27	{
28	  "description": "What the existing /items endpoints do once items can be shared."
29	}
30	
31	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], DOM-INVITE [inherited]
32	Within: SHARE
33	Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together), ITEM-08 (An unaccepted invitation gives no access)
34	
35	# SHARE-MANAGE [feature]: Share management endpoints
36	
37	{
38	  "description": "Endpoints under /items/{id}/shares."
39	}
40	
41	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], DOM-INVITE [inherited]
42	Within: SHARE
43	Contains: MANAGE-01 (Owner shares an item by email), MANAGE-02 (Sharing again changes the permission), MANAGE-03 (Sharing with the owner or an unknown person is refused), MANAGE-04 (List an item's shares), MANAGE-05 (Owner ends a share or withdraws an invitation), MANAGE-06 (Recipients can remove themselves), MANAGE-07 (Others cannot manage shares)
44	
45	# SHARE-MAIL [
... [11926 more characters]
````
</details>

**15. Bash** 
````
sed -i 's/which covers both new and lapsed; if it returns nothing/which covers both new and lapsed (a lapsed row gets the new permission, created_at, expires_at and invited_by_id); if it returns nothing/' specgraph/nodes/behaviors/MANAGE-02.json && ursus fmt && ursus check --strict && ursus lint && ursus fmt --check && grep -c "a lapsed row gets" specgraph/nodes/behaviors/MANAGE-02.json
python3 - <<'EOF'
import json,glob,os
ids=sorted(os.path.basename(p)[:-5] for p in glob.glob('specgraph/nodes/behaviors/*.json'))
json.dump({"units":[{"id":"U1","title":"Sharing becomes an invitation","nodes":ids}]},open('/work/handoff/units.json','w'),indent=1)
print(len(ids),ids)
EOF
cat > /tmp/w/msg <<'EOF'
Spec: sharing becomes an invitation

Spec only; the code and tests follow. A share is pending until the
invited person accepts, lapses after 14 days, and can be declined or
withdrawn. Existing shares stay accepted.

Not yet satisfied by the code (tests named in their verification are to be
written or changed): DM-SHARE, DOM-INVITE, DATA-03, DATA-04, ITEM-08,
INVITE-01, INVITE-02, INVITE-03, INVITE-04, MANAGE-01, MANAGE-02,
MANAGE-04, MANAGE-05, MAIL-01.

Open decisions:
- DM-SHARE: one nullable expires_at column encodes accepted/pending.
- DOM-INVITE: 14 days is a constant; no cleanup job.
- DOM-ACCESS, ITEM-08: a superuser's rights are unaffected, but their
  unaccepted invitations are not in scope=shared/all.
- DATA-03: downgrading deletes unaccepted invitations.
- DATA-04: if the inviting superuser is deleted, the owner is shown.
- MANAGE-02: sharing again while pending changes the permission only; no new
  email, no extension.
- MANAGE-04, MANAGE-05: lapsed invitations are not listed; DELETE gives 404.
- INVITE-01: paging and order of GET /invitations/.
- INVITE-02, INVITE-03: response messages; 404 `Invitation not found`; a
  decline leaves no trace and the owner is not told.
- MAIL-01: subject, date format; no frontend page for accepting.
- POL-BACKEND: existing tests may change where described behaviour changed.
EOF
git add specgraph && git commit -qF /tmp/w/msg && git status --short && git show --stat HEAD | tail -3; cat /work/handoff/worklog.md
````
<details><summary>result, 903 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 37 node(s))
1
25 ['DATA-01', 'DATA-02', 'DATA-03', 'DATA-04', 'INVITE-01', 'INVITE-02', 'INVITE-03', 'INVITE-04', 'ITEM-01', 'ITEM-02', 'ITEM-03', 'ITEM-04', 'ITEM-05', 'ITEM-06', 'ITEM-07', 'ITEM-08', 'MAIL-01', 'MAIL-02', 'MANAGE-01', 'MANAGE-02', 'MANAGE-03', 'MANAGE-04', 'MANAGE-05', 'MANAGE-06', 'MANAGE-07']
 specgraph/nodes/features/SHARE.json        |  5 ++--
 specgraph/nodes/policies/POL-BACKEND.json  |  2 +-
 31 files changed, 330 insertions(+), 44 deletions(-)
- (minor) `ursus new domain DOM-INVITE` wrote the file to `nodes/domains/`, while the existing graph keeps domain nodes in `nodes/domain/`. My edit script assumed the existing folder and stopped. I wanted `new` to follow the folder already in use. I moved the file and fixed its path in graph.json by hand (no `ursus` command moves a node file).
````
</details>

**16. Bash** 
````
ursus context $(python3 -c "import json;print(*json.load(open('/work/handoff/units.json'))['units'][0]['nodes'])") > /tmp/w/brief.txt; wc -c /tmp/w/brief.txt; grep -n "^## \|^# DM\|Named in" /tmp/w/brief.txt; grep -A8 "^## DM-SHARE" /tmp/w/brief.txt | cut -c1-120
````
<details><summary>result, 1232 chars</summary>

````
41082 /tmp/w/brief.txt
570:## POL-BACKEND [policy]: Backend conventions for the sharing work
584:## DOM-ACCESS [domain]: Item access levels
597:## DOM-INVITE [domain]: Share invitation lifecycle
614:## DEC-ACCESS [decision]: One function decides item access
630:## DEC-MAIL [decision]: Share email is sent in the background and may fail silently
657:## DM-SHARE [data_model]: ItemShare table
670:## SHARE-DATA [feature]: Share storage
676:## SHARE [feature]: Share items with other users
682:## SHARE-INVITE [feature]: Invitations
688:## SHARE-ITEMS [feature]: Item endpoints for shared users
694:## SHARE-MAIL [feature]: Share notification email
700:## SHARE-MANAGE [feature]: Share management endpoints
## DM-SHARE [data_model]: ItemShare table

{
  "statement": "Table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK ite
  "constraints": [
    "Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relati
    "A row inserted without expires_at is an accepted share; the existing test helpers that add ItemShare rows directly 
    "The API models derive `status` (StrEnum `ShareStatus`: pending, accepted) from expires_at."
  ]
````
</details>

**17. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) The unit may list only behaviors, features and foundations. DM-SHARE is then a referenced node, and `ursus context` printed its statement and constraints but not its verification or rationale (the docs say this for `depends_on` targets). The developer does not see the schema check I updated in it. I wanted data models a unit changes to arrive in full. I left it: the statement and constraints carry the rules, and DATA-03 covers the migration.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

The spec graph now describes sharing as an invitation, committed as one commit (graph only). `ursus check --strict`, `lint` and `fmt --check` are clean. No code or tests exist yet, so I haven't run any node's verification commands.

**One thing to check first:** invited people can't accept from the web interface. The existing spec limits sharing to the backend and you didn't ask for a page, so accept and decline exist only in the API. The email therefore doesn't promise an accept button. If people should be able to accept in the browser, that needs a follow-up request.

**Changes**
- **Added:**
  - the invitation lifecycle rule
  - listing, accepting and declining invitations, and inviting again after a lapse
  - no access until acceptance
  - a migration that keeps existing shares accepted
  - what happens when the inviter's account is deleted
- **Changed:**
  - the share table, access rules and share management endpoints
  - the email, which is now an invitation with an accept-by time
  - the backend rule that existing tests stay unchanged: they may now change where the described behaviour changed
- **Removed:** nothing.

`/work/handoff/units.json` has one unit with all 25 behaviors, because the change is too intertwined to split cleanly.

**Decisions I took for you**
- **Sharing again while pending:** it changes the permission only, with no new email and no extension. To send a fresh invitation, withdraw it and share again.
- **Lapsed invitations:** they disappear from the owner's list, and deleting one returns 404.
- **Declines:** nothing is kept and the owner isn't told.
- **Superusers:** they keep full access, but an invitation they haven't accepted doesn't appear among their shared items.
- **Inviter's account deleted:** the invitation stays and shows the item owner as `invited_by`.
- **Rolling back the database migration:** it deletes unaccepted invitations, so the old code can't treat them as shares.
- **Fixed details:** 14 days is not configurable. The email shows the deadline in UTC, and its subject reads "… invited you to …".

The smaller choices, such as response messages and list ordering, are in the nodes marked "Decision:" and listed in the commit message.

**What I couldn't express well:** a unit can't list the share table's data model directly. The developer gets its description and rules, but not its schema check or reasoning. That and a minor `ursus new` folder mismatch are in `/work/handoff/worklog.md`.
