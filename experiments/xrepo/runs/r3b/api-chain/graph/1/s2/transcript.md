# 1 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md backend/AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 12564 chars</summary>

````
04347d2 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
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

specgraph/nodes:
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
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.

... [10064 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "== $f"; cat $f; done
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (44.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/f2d47798-4cd5-4526-8edd-ffa9cd237635/tool-results/by38p2v0k.txt

Preview (start and end):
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
[… 42.6KB omitted …]
        "a superuser gets no other user's address from the user endpoints"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  },
  "constraints": [
    "POST /password-recovery-html-content/{email} (a superuser's preview of the mail to that address) and the development-only POST /private/users/ repeat the address that the caller sent in that same request; they reveal no address the caller did not supply."
  ]
}
== specgraph/nodes/policies/POL-NEW-API.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-NEW-API",
  "type": "policy",
  "title": "Rules for new parts of the API",
  "statement": "Everything added to the API follows two rules. A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422 (use SkipQuery and LimitQuery from app/api/deps.py, which also refuse negative values). Where something new is created, the answer is 201. The exceptions are these addresses, which the frontend depends on and which keep their limits and status codes: GET /items/, GET /users/, GET /items/{id}/shares, POST /items/, POST /items/{id}/shares, POST /users/, POST /users/signup and POST /private/users/, all below /api/v1.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging",
      "asserts": [
        "limit 100 is served, 101 is refused with 422"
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

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . ; cat app/models.py app/crud.py app/api/routes/items.py app/api/main.py app/api/deps.py; cat pyproject.toml; ls scripts; cat ../.pre-commit-config.yaml; ls ../hooks
````
<details><summary>result, 27026 chars</summary>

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
app/alembic/versions/737872b7e537_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_history.py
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
    password: str = 
... [24526 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat features/* domain/* data-models/*
````
<details><summary>result, 6207 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Items application",
  "description": "The product: people keep items and share them with each other. The HTTP API is in backend/.",
  "links": {
    "contains": [
      "SHARE",
      "HISTORY",
      "NAMES"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HISTORY",
  "type": "feature",
  "title": "Item history",
  "description": "What happened to an item: who did what to it, or to who can reach it, and when. GET /api/v1/items/{id}/history.",
  "links": {
    "contains": [
      "DM-HISTORY",
      "HIST-05",
      "HIST-01",
      "HIST-02",
      "HIST-03",
      "HIST-04",
      "HIST-06"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "NAMES",
  "type": "feature",
  "title": "Names instead of addresses",
  "description": "What people see of each other.",
  "links": {
    "contains": [
      "NAME-01"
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
  "i
... [3707 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat behaviors/*
````
<details><summary>result, 24538 chars</summary>

````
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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HIST-01",
  "type": "behavior",
  "title": "Read an item's history",
  "expectation": "When anyone who can open an item (owner, view or edit share, superuser) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per event of that item, newest first, paged by skip (default 0) and limit (default 
... [22038 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat decisions/* policies/*
````
<details><summary>result, 8130 chars</summary>

````
{
  "id": "DEC-ACCESS",
  "type": "decision",
  "title": "One function decides item access",
  "category": "architecture",
  "statement": "Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.",
  "verification": [
    {
      "kind": "observation",
      "description": "app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."
    }
  ],
  "metadata": {
    "rationale": "Permission checks are currently repeated inline in three item routes; adding two more levels and three share routes would let them drift apart."
  },
  "links": {
    "constrains": [
      "SHARE-ITEMS",
      "SHARE-MANAGE",
      "HISTORY"
    ]
  }
}
{
  "id": "DEC-MAIL",
  "type": "decision",
  "title": "Share email is sent in the background and may fail silently",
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
  },
  "links": {
    "constrains": [
      "SHARE-MAIL"
    ]
  }
}
{
  "id": "POL-BACKEND",
  "type": "policy",
  "t
... [5630 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/item_history.py app/api/routes/users.py app/api/routes/private.py; cat tests/conftest.py tests/utils/item.py tests/utils/user.py; cat tests/api/routes/test_item_history.py; cat app/alembic/versions/737872*; head -60 tests/api/routes/test_items_sharing.py; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (45.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/f2d47798-4cd5-4526-8edd-ffa9cd237635/tool-results/b132956ff.txt

Preview (start and end):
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

[… 43.6KB omitted …]
3. **Act** on what the review finds, in the same commit: edit the node, fix the code, or record why nothing changes in the commit message. Do not leave a reached node unreviewed.
4. For a rule that reaches many nodes, run the changed node's own `verification` once over the whole code base and review what it flags, instead of reading each descendant. A rule that can only be checked by reading each descendant's code is too vague to be a constraint.

## Audit code against the graph

For each behavior, run its verification and compare the effective constraints with what the code does. A failing verification is a code bug or a stale node; deciding which is a human call. Nodes without a runnable verification, or with a weak one, are findings by themselves.

## Review a graph

Walk the [minimalism checklist](minimalism.md#checklist-for-a-reviewer): atomic nodes, runnable verification, rules stated once, justified decisions, no orphans, `check --strict` clean.

## Roles

| Who | Does |
|---|---|
| Person | Decides behaviors, decisions, policies; approves graph changes via the normal review (git). |
| Agent | Reads context, implements and verifies, proposes graph edits, runs checks. |
| Tooling | Validates shape and integrity, computes inverses and effective constraints, lists what a change reaches (`affected`), checks that code and graph changes travel together (`sync`). |

Status is never written into the graph: a node is "approved" when its change is merged.
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/item_history.py; cat app/api/routes/users.py | sed -n 100,300p
````
<details><summary>result, 11544 chars</summary>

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
... [9044 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_history.py; cat tests/utils/item.py tests/utils/user.py tests/conftest.py; cat app/alembic/versions/737872*; head -60 tests/api/routes/test_items_sharing.py
````
<details><summary>result, 21063 chars</summary>

````
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


def make_user(db: Session, *, is_superuser: bool = False) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=random_lower_string(),
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    assert response.status_code == 200
    item_id: str = response.json()["id"]
    return item_id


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
    content = response.json()
    assert content["count"] == len(content["data"])
    return [(entry["action"], entry["by"]) for entry in content["data"]]


def count_events(db: Session, item_id: str) -> int:
    statement = (
        select(func.count())
        .select_from(ItemEvent)
        .where(col(ItemEvent.item_id) == uuid.UUID(item_id))
    )
    return db.exec(statement).one()


def test_created_entry(client: TestClient, db: Session) -> None:
    owner = make_user(db)
    headers = headers_for(client, db, owner)
   
... [18563 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/impl.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)>=1,(p,old); s=s.replace(old,new,count); open(p,'w').write(s)
m='app/models.py'
sub(m,'from sqlmodel import Field, Relationship, SQLModel, String\n','from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n')
sub(m,'    owner: User | None = Relationship(back_populates="items")\n','''    owner: User | None = Relationship(back_populates="items")
    # Null as long as the item is not archived
    archived_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))
''')
sub(m,'    unshared = "unshared"\n','    unshared = "unshared"\n    archived = "archived"\n    restored = "restored"\n')
sub(m,'    access: ItemAccess\n','    access: ItemAccess\n    archived_at: datetime | None = None\n')

c='app/crud.py'
sub(c,'def _item_access(','''def get_item_for_change(*, session: Session, item_id: uuid.UUID) -> Item | None:
    """
    Read an item that is about to be changed, or whose shares are.

    The row stays locked until the transaction ends, so that it cannot be archived
    in between. FOR NO KEY UPDATE: rows referring to the item can still be added.
    """
    return session.get(Item, item_id, with_for_update={"key_share": True})


def set_item_archived(
    *, session: Session, item: Item, archived: bool, actor_id: uuid.UUID
) -> None:
    """
    Archive or restore an item read with get_item_for_change.
    """
    if (item.archived_at is not None) != archived:
        item.archived_at = get_datetime_utc() if archived else None
        session.add(item)
        record_item_event(
            session=session,
            item_id=item.id,
            actor_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(item)


def _item_access(''')

sub('app/api/deps.py','from app.models import TokenPayload, User\n','from app.models import Item, TokenPayload, User\n')
with open('app/api/deps.py','a') as f: f.write('''

def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item or its shares.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
''')

r='app/api/routes/items.py'
sub(r,'from app.api.deps import CurrentUser, SessionDep\n','from app.api.deps import CurrentUser, SessionDep, ensure_not_archived\n')
sub(r,'    scope: Literal["shared", "all"] | None = None,\n','    scope: Literal["shared", "all"] | None = None,\n    archived: bool = False,\n')
sub(r,'''    with you. `all`: own items and items shared with you.
''','''    with you. `all`: own items and items shared with you.

    `archived=true` returns the archived items instead of the others.
''')
sub(r,'''        filters = [is_own]

''','''        filters = [is_own]
    archived_at = col(Item.archived_at)
    filters.append(archived_at.is_n
... [3811 more characters]
````
<details><summary>result, 5611 chars</summary>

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
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/8e807ca2512d_add_archived_at_to_item.py ...  done
"""Add archived_at to item

Revision ID: 8e807ca2512d
Revises: 737872b7e537
Create Date: 2026-12-23 14:43:46.634572

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '8e807ca2512d'
down_revision = '737872b7e537'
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
... [3111 more characters]
````
</details>

The code and migration are in place. Next I'm writing the tests, then the spec graph.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p='tests/api/routes/test_items_sharing.py'
s=open(p).read()
s=s.replace('''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)
''','''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content = list_items(client, superuser_token_headers, limit=total)
''')
s=s.replace('from sqlmodel import Session, func, select','from sqlmodel import Session, col, func, select')
open(p,'w').write(s)
EOF
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemShare, ItemUpdate, User, get_datetime_utc
from tests.api.routes.test_item_history import (
    count_events,
    headers_for,
    history,
    make_item,
    make_user,
    share,
)

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"
ARCHIVED = {"detail": "Item is archived"}
FORBIDDEN = {"detail": "Not enough permissions"}


def act(client: TestClient, headers: dict[str, str], item_id: str, what: str) -> Any:
    response = client.post(f"{ITEMS}/{item_id}/{what}", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


def read(client: TestClient, headers: dict[str, str], item_id: str) -> Any:
    response = client.get(f"{ITEMS}/{item_id}", headers=headers)
    assert response.status_code == 200
    return response.json()


def listed(
    client: TestClient, headers: dict[str, str], **params: str | int
) -> tuple[list[str], int]:
    response = client.get(f"{ITEMS}/", headers=headers, params=params)
    assert response.status_code == 200
    content = response.json()
    return [item["id"] for item in content["data"]], content["count"]


def shares_of(db: Session, item_id: str, user: User) -> str | None:
    db.expire_all()
    share = db.get(ItemShare, (uuid.UUID(item_id), user.id))
    return share.permission if share else None


@pytest.mark.parametrize("as_superuser", [False, True])
def test_archive_and_restore(
    client: TestClient, db: Session, as_superuser: bool
) -> None:
    owner, admin = make_user(db), make_user(db, is_superuser=True)
    owner_headers = headers_for(client, db, owner)
    caller = admin if as_superuser else owner
    headers = headers_for(client, db, caller)
    item_id = make_item(client, owner_headers)
    other_id = make_item(client, owner_headers)
    assert read(client, owner_headers, item_id)["archived_at"] is None

    # Restoring what is not archived ch
... [13684 more characters]
````
<details><summary>result, 2289 chars</summary>

````
2 files reformatted, 39 files left unchanged
All checks passed!
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 27 warnings
tests/api/routes/test_item_history.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 28 warnings
tests/api/routes/test_item_history.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 5 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_only_listed_on_request[True-None]
1 failed, 158 passed, 235 warnings in 81.66s (0:01:21)
Success: no issues found in 21 source files
All checks passed!
21 files already formatted
 M app/api/deps.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_items_sharing.py
?? app/alembic/versions/8e807ca2512d_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p='tests/api/routes/test_item_archive.py'
s=open(p).read()
a=s.index('    for flag in ({}, {"archived": "false"}):')
b=s.index('    ids, count = listed(client, headers, **params, archived="true")')
s=s[:a]+'''    for flag in ({}, {"archived": "false"}):
        ids, count = listed(client, headers, **params, **flag)
        assert count == count_before - len(gone)
        assert ids[: len(kept)] == kept
        assert not set(ids) & set(archived)
        # The superuser's list of everything also holds other tests' items
        if not (scope is None and is_superuser):
            assert ids == [i for i in ids_before if i not in gone]

'''+s[b:]
open(p,'w').write(s)
EOF
ruff format tests; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -4
````
<details><summary>result, 368 chars</summary>

````
20 files left unchanged
All checks passed!
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/v1/items/ "HTTP/1.1 200 OK"
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_only_listed_on_request[True-None]
1 failed, 158 passed in 68.86s (0:01:08)
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings "tests/api/routes/test_item_archive.py::test_archived_items_are_only_listed_on_request[True-None]" 2>&1 | grep -E "^E|assert|test_item_archive.py:" | head -30
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p='tests/api/routes/test_item_archive.py'
s=open(p).read()
s=s.replace('''    # Far in the future, so that they lead even the superuser's list of everything
    start = get_datetime_utc() + timedelta(days=365)
''','''    # Newer than every item there is, so that they lead even the superuser's list
    newest = db.exec(select(func.max(Item.created_at))).one()
    start = max(newest or get_datetime_utc(), get_datetime_utc()) + timedelta(days=1)
''')
s=s.replace('from sqlmodel import Session\n','from sqlmodel import Session, func, select\n')
open(p,'w').write(s)
EOF
ruff format tests; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -4
````
<details><summary>result, 313 chars</summary>

````
20 files left unchanged
All checks passed!
........................................................................ [ 45%]
........................................................................ [ 90%]
...............                                                          [100%]
159 passed in 80.44s (0:01:20)
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | tail -40; ursus link --help
````
<details><summary>result, 2107 chars</summary>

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
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
T=backend/tests/api/routes/test_item_archive.py
P="cd backend && pytest tests/api/routes/test_item_archive.py"
ursus new feature ARCHIVE --title "Archive" --description "People put items away instead of deleting them. POST /items/{id}/archive and /restore, GET /items/?archived=true." --parent APP
ursus new policy POL-CONTENT --title "Edit works on the content, everything else is the owner's" --severity hard \
 --statement "People with \`edit\` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers. This holds for whatever is added to items later: unless it is the title or the description, \`edit\` does not give it. The one exception is that people may remove their own share of an item (DELETE /items/{id}/shares/{their own user_id}), with view as with edit." \
 --verification "$P::test_only_title_and_description_are_content $P::test_only_owner_and_superuser_archive_and_restore" --link constrains:APP
ursus new policy POL-ARCHIVED --title "What is archived is out of the way and frozen" --severity hard \
 --statement "An archived item (\`archived_at\` set) is out of the way for everyone, superusers included: it is in no list of items and counts in no number of items, those added later too. Only those who ask for the archive get it. It is frozen: whoever could open it still can, by its address, but nothing about it, including who can reach it, can be changed by anyone, superusers included, in any way, those added later too: that gives 409 \`Item is archived\`. Only restoring and deleting it are possible. The one thing that still happens to it: deleting an account ends that account's shares, on archived items as well (and is recorded), and deletes the items it owns." \
 --verification "$P::test_archived_items_are_only_listed_on_request $P::test_archived_item_can_still_be_opened $P::test_archived_item_cannot_be_changed" --link constrains:APP
ursus new data_model DM-ARCHIVE --title "Item.archived_at" --statement "\`Item.archived_at\` in app/models.py: nullable, timezone aware, null as long as the item is not archived. It is the only record of whether an item is archived. \`ItemPublic.archived_at\` returns it wherever an item is returned. One Alembic revision (down_revision 737872b7e537) only adds and drops the column; items that exist already are not archived." \
 --verification "cd backend && alembic downgrade 737872b7e537 && alembic upgrade head && alembic check && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore" --parent ARCHIVE
ursus new behavior ARCH-01 --title "Archive and restore an item" --parent ARCHIVE --link depends_on:DM-ARCHIVE \
 --expectation "When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, they get 200 with the item, archived_at set to the time of archiving or null again. Archiving something a
... [5320 more characters]
````
<details><summary>result, 1283 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-CONTENT.json
created nodes/policies/POL-ARCHIVED.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
linked
linked
formatted nodes/domain/DOM-ACCESS.json
formatted nodes/behaviors/ITEM-05.json
formatted nodes/behaviors/ITEM-06.json
formatted nodes/behaviors/ITEM-07.json
formatted nodes/behaviors/MANAGE-06.json
formatted nodes/policies/POL-HISTORY.json
6 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, POL-HISTORY, ARCHIVE, POL-CONTENT, POL-ARCHIVED, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03
Changed, but not in what they say: DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 30 nodes
POL-CONTENT	Edit works on the content, everything else is the owner's	binds 30 nodes
POL-ARCHIVED	What is archived is out of the way and frozen	binds 30 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Code and graph are written, and `ursus check --strict` is clean. Now I'm breaking the code on purpose to confirm the new tests catch each rule.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
M=[
("list filter","app/api/routes/items.py","filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))","pass"),
("count unfiltered","app/api/routes/items.py","select(Item).count_placeholder",""),
("put guard","app/api/routes/items.py","    ensure_not_archived(item)\n    update_dict","    update_dict"),
("share guard","app/api/routes/item_shares.py","    ensure_not_archived(item)\n    recipient","    recipient"),
("unshare guard","app/api/routes/item_shares.py","    ensure_not_archived(item)\n    removed","    removed"),
("403 after 409","app/api/routes/items.py","    if access not in (ItemAccess.owner, ItemAccess.edit):","    ensure_not_archived(item)\n    if access not in (ItemAccess.owner, ItemAccess.edit):"),
("edit may archive","app/api/routes/items.py","    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    crud.set_item_archived","    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    crud.set_item_archived"),
("not idempotent","app/crud.py","if (item.archived_at is not None) != archived:","if True:"),
("no event","app/crud.py","action=ItemAction.archived if archived else ItemAction.restored,","action=ItemAction.changed,"),
("no lock","app/crud.py",'with_for_update={"key_share": True})','with_for_update=None)'),
]
for name,f,a,b in M:
    p=pathlib.Path(f); s=p.read_text()
    if a not in s: print("skip",name); continue
    p.write_text(s.replace(a,b,1))
    r=subprocess.run("pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | tail -1",shell=True,capture_output=True,text=True)
    p.write_text(s); print(name,"->",r.stdout.strip())
p=pathlib.Path("app/api/routes/items.py"); s=p.read_text()
p.write_text(s.replace("select(func.count()).select_from(Item).where(*filters)","select(func.count()).select_from(Item).where(*filters[:-1])"))
r=subprocess.run("pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | tail -1",shell=True,capture_output=True,text=True)
p.write_text(s); print("count",r.stdout.strip())
EOF
python /tmp/mut.py; git diff --stat
alembic downgrade fe56fa70289e && alembic upgrade head && alembic downgrade 737872b7e537 && alembic upgrade head && alembic check 2>&1 | tail -1
pytest -q -p no:warnings 2>&1 | tail -1; mypy app; ty check app; ruff check app; ruff format app --check
````
<details><summary>result, 877 chars</summary>

````
list filter -> 6 failed, 21 passed in 26.12s
skip count unfiltered
put guard -> 4 failed, 23 passed in 17.90s
share guard -> 3 failed, 24 passed in 17.30s
unshare guard -> 4 failed, 23 passed in 17.04s
403 after 409 -> 1 failed, 26 passed in 21.54s
Command did not complete within its 120s timeout and was moved to the background (ID: b04gn0zd9). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/f2d47798-4cd5-4526-8edd-ffa9cd237635/tasks/b04gn0zd9.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**18. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/f2d47798-4cd5-4526-8edd-ffa9cd237635/tasks/b04gn0zd9.output; ps aux | grep -E "pytest|alembic|mut.py" | grep -v grep | head
````
<details><summary>result, 5097 chars</summary>

````
list filter -> 6 failed, 21 passed in 26.12s
skip count unfiltered
put guard -> 4 failed, 23 passed in 17.90s
share guard -> 3 failed, 24 passed in 17.30s
unshare guard -> 4 failed, 23 passed in 17.04s
403 after 409 -> 1 failed, 26 passed in 21.54s
edit may archive -> 2 failed, 25 passed in 24.33s
not idempotent -> 4 failed, 23 passed in 25.43s
no event -> 2 failed, 25 passed in 23.28s
root       96155  0.0  0.0   5000  3760 ?        Ss   14:49   0:00 /bin/bash -c source /root/.claude/shell-snapshots/snapshot-bash-empzwuivfidc.sh 2>/dev/null || true && \builtin export BUN_OPTIONS="--smol${BUN_OPTIONS:+ $BUN_OPTIONS}" && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /root/.claude/rm-guard/2adce93fc29a6d4480ad620274d34e2e/refuse/rm && \builtin test -x /bin/sh && \builtin export PATH=/root/.claude/rm-guard/2adce93fc29a6d4480ad620274d34e2e/refuse"${PATH:+:$PATH}" && \builtin shopt -s checkhash; } 2>/dev/null || :; } && eval 'cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'"'"'EOF'"'"' import subprocess, pathlib M=[ ("list filter","app/api/routes/items.py","filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))","pass"), ("count unfiltered","app/api/routes/items.py","select(Item).count_placeholder",""), ("put guard","app/api/routes/items.py","    ensure_not_archived(item)\n    update_dict","    update_dict"), ("share guard","app/api/routes/it
... [2597 more characters]
````
</details>

**19. Bash** 
````
sleep 90; cat /tmp/claude-0/-work-full-stack-fastapi-template/f2d47798-4cd5-4526-8edd-ffa9cd237635/tasks/b04gn0zd9.output | tail -3; psql "${DATABASE_URL/+psycopg/}" -Atc "select pid,state,wait_event_type,now()-xact_start,left(query,90) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
````
<details><summary>result, 509 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 737872b7e537 -> 8e807ca2512d, Add archived_at to item
No new upgrade operations detected.
19495|idle in transaction|Client|00:00:00.057248|SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "
19914|idle in transaction|Client|00:00:00.06286|SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "
12705|idle|Client||COMMIT
````
</details>

**20. Bash** 
````
sleep 80; cat /tmp/claude-0/-work-full-stack-fastapi-template/f2d47798-4cd5-4526-8edd-ffa9cd237635/tasks/b04gn0zd9.output; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 6653 chars</summary>

````
list filter -> 6 failed, 21 passed in 26.12s
skip count unfiltered
put guard -> 4 failed, 23 passed in 17.90s
share guard -> 3 failed, 24 passed in 17.30s
unshare guard -> 4 failed, 23 passed in 17.04s
403 after 409 -> 1 failed, 26 passed in 21.54s
edit may archive -> 2 failed, 25 passed in 24.33s
not idempotent -> 4 failed, 23 passed in 25.43s
no event -> 2 failed, 25 passed in 23.28s
no lock -> 5 failed, 22 passed in 26.76s
count 6 failed, 21 passed in 36.12s
 backend/app/api/deps.py                        | 10 +++++-
 backend/app/api/routes/item_shares.py          | 19 ++++++++---
 backend/app/api/routes/items.py                | 44 ++++++++++++++++++++++++--
 backend/app/crud.py                            | 29 +++++++++++++++++
 backend/app/models.py                          |  7 +++-
 backend/tests/api/routes/test_items_sharing.py |  6 ++--
 specgraph/graph.json                           | 35 ++++++++++++++++++++
 specgraph/nodes/behaviors/ITEM-05.json         |  8 ++---
 specgraph/nodes/behaviors/ITEM-06.json         |  2 +-
 specgraph/nodes/behaviors/ITEM-07.json         |  2 +-
 specgraph/nodes/behaviors/MANAGE-06.json       |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json      |  3 +-
 specgraph/nodes/domain/DOM-ACCESS.json         |  5 +--
 specgraph/nodes/features/APP.json              |  3 +-
 specgraph/nodes/policies/POL-HISTORY.json      |  2 +-
 15 files changed, 153 insertions(+), 24 deletions(-)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 8e807ca2512d -> 737872b7e537, Add archived_at to item
INFO  [alembic.runtime.migration] Running downgrade 737872b7e537 -> c7da77eb8a43, Add itemevent table
INFO  [alembic.runtime.migration] Running downgrade c
... [4153 more characters]
````
</details>

**21. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, guess) The request says nothing about an archived item can change, but deleting an account ends its shares. Kept account deletion working: it ends and records shares on archived items too (written into POL-ARCHIVED).
- (minor, guess) "Nothing can be changed" vs. MANAGE-06 (recipients remove themselves): leaving an archived item now gives 409.
- (minor, repo) Tests share one database for the whole run; a new list test passed alone and failed in the full run because of other tests' future-dated rows. Made it date its items after the newest existing one.
EOF
cd /work/full-stack-fastapi-template && ursus check --strict && ursus fmt --check && git add -A && git commit -q -F - <<'EOF'
Add an archive for items

POST /items/{id}/archive and /restore (owner and superusers), GET
/items/?archived=true, archived_at on items. Archived items are left out
of lists and counts and are frozen (409 "Item is archived") apart from
restoring and deleting. Both actions are recorded in the history.

Open decisions:
- A recipient cannot remove their own share of an archived item (409); alternative: allow leaving (POL-ARCHIVED, MANAGE-06).
- Deleting an account still ends its shares on archived items; alternative: keep or block (POL-ARCHIVED).
- Removing one's own share stays allowed for view and edit on live items, as the one exception to the owner rule (POL-CONTENT).
- Archiving and restoring are history events "archived"/"restored" (ARCH-01, POL-HISTORY).
- A change that would alter nothing on an archived item is also 409; alternative: 200 (ARCH-03).
- access still reports edit/view on archived items; alternative: report view (ARCH-03).
- The archive is ordered by creation like other lists, not by archived_at (ARCH-02).
- archive and restore answer 200, as nothing is created (POL-NEW-API as it stands).
- DOM-ACCESS: "edit may read and change" is now "edit may read and change the title and description".
EOF
ursus sync --code backend/app backend/tests; ursus affected --since HEAD~1 | head -5; git status --short
````
<details><summary>result, 473 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
Changed: DOM-ACCESS, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, POL-HISTORY, ARCHIVE, POL-CONTENT, POL-ARCHIVED, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03
Changed, but not in what they say: DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
````
</details>

The archive is built in `backend/` and committed as one commit, together with its spec graph changes.

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Repeating either changes nothing.
- Items have a new `archived_at` field, added by one migration.
- `GET /items/?archived=true` returns the archived items, with every `scope`. Without it, archived items are left out of both the list and the count.
- Any change to an archived item or its shares gives 409 `Item is archived`. Opening, restoring and deleting still work. A change that arrives while the item is being archived is refused too.
- Your two general rules are now policies in the graph, so they also bind future additions: `POL-CONTENT` (`edit` covers title and description only) and `POL-ARCHIVED`.

**Decisions I made for you (please check)**
- **Leaving a share:** someone can't remove their own share of an archived item (409), because that changes who can see it.
- **Deleting an account:** this still ends its shares on archived items and records that in their history.
- **Removing your own share:** on items that aren't archived, `view` and `edit` users can still do this. It's the one exception to your owner rule.
- **History:** archiving and restoring appear there as `archived` and `restored`.
- **No-op edits:** saving an archived item without changing anything also gives 409.
- **`access` field:** it still says `edit` or `view` on archived items; `archived_at` shows that they're frozen.
- **Order and status:** the archive is sorted by creation date like other lists, not by archiving date. Both new endpoints answer 200.

**Checks**
- `pytest`: 159 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration downgrade and upgrade, then `alembic check`: no differences.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync`: ok.
- I broke the key rules in the code one at a time (filter, count, each 409 guard, permissions, history event, row lock), and the new tests failed every time.

I changed one existing test: the superuser list test now counts only items that aren't archived. As the project's rules require, I didn't regenerate the frontend client, so the frontend doesn't know about the new field or endpoints yet. The work log is in `/work/handoff/worklog.md`.
