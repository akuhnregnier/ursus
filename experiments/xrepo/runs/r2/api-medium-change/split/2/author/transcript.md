# 2 / author


**1. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md && ls /opt/ursus/docs specgraph specgraph/nodes /work/handoff && git log --oneline | head -5 && git status --short
````
<details><summary>result, 7812 chars</summary>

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
... [5312 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json && for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b213926e-4dcb-4ce4-adf7-4a0c4cfd3f39/tool-results/badfdq94i.txt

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
cd /opt/ursus/docs && cat node-types.md edge-types.md minimalism.md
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
cd /opt/ursus/docs && cat cli.md workflow.md; ursus --help; ursus new --help
````
<details><summary>result, 24761 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [22261 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes && cat features/*.json policies/*.json domain/*.json decisions/*.json data-models/*.json
````
<details><summary>result, 8303 chars</summary>

````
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
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Exis
... [5803 more characters]
````
</details>

**6. Bash** 
````
cat behaviors/*.json
````
<details><summary>result, 17660 chars</summary>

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
  "id": "ITEM-01",
  "type": "behavior",
  "title": "Shared users can read the item",
  "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_item
... [15160 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; git ls-files backend | grep -v lock; cat backend/app/models.py backend/app/api/routes/items.py backend/app/api/main.py; ls backend/app/api/routes backend/tests -R
````
<details><summary>result, 12046 chars</summary>

````
backend/.dockerignore
backend/.gitignore
backend/Dockerfile
backend/README.md
backend/alembic.ini
backend/app/__init__.py
backend/app/alembic/README
backend/app/alembic/env.py
backend/app/alembic/script.py.mako
backend/app/alembic/versions/.keep
backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
backend/app/alembic/versions/e2412789c190_initialize_models.py
backend/app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
backend/app/api/__init__.py
backend/app/api/deps.py
backend/app/api/main.py
backend/app/api/routes/__init__.py
backend/app/api/routes/item_shares.py
backend/app/api/routes/items.py
backend/app/api/routes/login.py
backend/app/api/routes/private.py
backend/app/api/routes/users.py
backend/app/api/routes/utils.py
backend/app/core/__init__.py
backend/app/core/config.py
backend/app/core/db.py
backend/app/core/security.py
backend/app/crud.py
backend/app/email-templates/item_shared.html
backend/app/email-templates/new_account.html
backend/app/email-templates/reset_password.html
backend/app/email-templates/test_email.html
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/pyproject.toml
backend/scripts/format.sh
backend/scripts/lint.sh
backend/scripts/prestart.sh
backend/scripts/test.sh
backend/scripts/tests-start.sh
backend/tests/__init__.py
backend/tests/api/__init__.py
backend/tests/api/routes/__init__.py
backend/tests/api/routes/test_item_shares.py
backend/tests/api/routes/test_items.py
backend/tests/api/routes/test_items_sharing.py
backend/tests/api/routes/test_login.py
backend/tests/api/routes/test_private.py
backend/tests/api/routes/test_users.py
backend/tests/conftest.py
backend/tests/crud/__init__.py
backend/tests/crud/test_user.py
backend/tests/scripts/__init__.py
backend/tests/utils/__init__.py
backend/tests/utils/item.py
backend/tests/utils/user.py
backend/tests/utils/utils.py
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
    is_ac
... [9546 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/crud.py app/utils.py app/email-templates/item_shared.html | cut -c1-300; cat ../packages/react-email/emails/item_shared.tsx app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
````
<details><summary>result, 17841 chars</summary>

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
... [15341 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py; grep -n "delete\|ItemShare" app/api/routes/users.py app/api/routes/private.py; alembic heads
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (34.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b213926e-4dcb-4ce4-adf7-4a0c4cfd3f39/tool-results/bqcpdi7ls.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py | sed -n 55,500p
````
<details><summary>result, 14915 chars</summary>

````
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
    return {"email": user.email, "permission": permission}


def test_create_share(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
    assert response.json() == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"


def test_create_share_as_superuser(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item), headers=superuser_token_headers, json=share_body(recipient)
    )
    assert response.status_code == 200

    superuser = make_user(db, is_superuser=True)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, superuser),
        json=share_body(superuser),
    )
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view", superuser.id: "view"}


@pytest.mark.parametrize(
    "body",
    [
        {"email": "a@example.com", "permiss
... [12415 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,400p tests/api/routes/test_items_sharing.py; cat tests/conftest.py; grep -n "delete\|ItemShare" app/api/routes/users.py app/api/routes/private.py; alembic heads; cat app/api/deps.py
````
<details><summary>result, 17360 chars</summary>

````
import uuid
from datetime import timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import Session, func, select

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
USERS = f"{settings.API_V1_STR}/users"


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def share_item(
    db: Session, item: Item, user: User, permission: SharePermission
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def make_item(db: Session, owner: User, **fields: Any) -> Item:
    item = Item(title=random_lower_string(), owner_id=owner.id, **fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def count_shares(db: Session, *, item_id: uuid.UUID) -> int:
    db.expire_all()
    statement = (
        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == item_id)
    )
    return db.exec(statement).one()


def list_items(
    client: TestClient, headers: dict[str, str], **params: Any
) -> dict[str, Any]:
    response = client.get(f"{ITEMS}/", headers=headers, params=params)
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def entries(content: dict[str, Any]) -> dict[str, str]:
    return {item["id"]: item["access"] for item in content["data"]}


def test_shares_removed_with_item(client: TestClient, db: Session) -> None:
    item = create_random_item(db)
    item_id = item.id
    owner = db.get_one(User, item.owner_id)
    share_item(db, item, create_random_user(db), SharePermission.view)
    share_item(db, item, create_random_user(db), SharePermission.edit)

    response = client.delete(
        f"{ITEMS}/{item_id}", headers=headers_for(cli
... [14860 more characters]
````
</details>

I've read the graph and code; now writing the invitation changes into the spec.


**12. Bash** 
````
mkdir -p /tmp/spec && cat > /tmp/spec/edit.py <<'EOF'
import json, subprocess, glob
ROOT='/work/full-stack-fastapi-template/specgraph'
def path(i): return glob.glob(f'{ROOT}/nodes/*/{i}.json')[0]
def load(i): return json.load(open(path(i)))
def save(n): open(path(n['id']),'w').write(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def ursus(*a): subprocess.run(['ursus','-g',ROOT,*a],check=True,stdout=subprocess.DEVNULL)
def upd(i, **kw):
    n=load(i); n.update(kw); save(n)
def rep(i, field, old, new):
    n=load(i)
    if field=='constraints':
        assert any(old in c for c in n[field]),(i,old)
        n[field]=[c.replace(old,new) for c in n[field]]
    else:
        assert old in n[field],(i,old); n[field]=n[field].replace(old,new)
    save(n)
def cmd(tests, *asserts):
    v={"command":"cd backend && pytest "+tests}
    if asserts: v["asserts"]=list(asserts)
    return [v]
def beh(i, parent, title, expectation, verification, constraints=(), deps=()):
    ursus('new','behavior',i,'--title',title,'--expectation',expectation,'--verification','x','--parent',parent)
    n=load(i); n['verification']=verification
    if constraints: n['constraints']=list(constraints)
    save(n)
    for d in deps: ursus('link',i,'depends_on',d)
TI='tests/api/routes/test_invitations.py::'
TS='tests/api/routes/test_item_shares.py::'

# ---- features
upd('SHARE', description="Owners invite other users to single items as view or edit; a share takes effect when the invited person accepts. Backend only (backend/); all paths are below /api/v1.")
upd('SHARE-MANAGE', description="Endpoints under /items/{id}/shares, where the owner invites, lists, and ends or withdraws shares.")
upd('SHARE-MAIL', description="The invitation email a person gets when an invitation is created for them.")
upd('SHARE-DATA', description="The share table (accepted shares and invitations), its migrations and its lifetime.")
ursus('new','feature','SHARE-INVITE','--title','Answering invitations','--description','Endpoints under /invitations where the invited person sees, accepts and declines invitations.','--parent','SHARE')

# ---- domain
ursus('new','domain','DOM-INVITE','--title','Invitation lifecycle','--statement','x','--verification','x')
n=load('DOM-INVITE')
n['statement']=("Sharing is an invitation. A share of an item with a person is in exactly one state. `pending`: an invitation that has not been answered and has not lapsed; it gives no access. `accepted`: the invited person accepted it (or it already existed before invitations); it has no expiry and stays until removed. "
 "An invitation is created pending with expires_at = the moment of creation + 14 days. It is open while now < expires_at and lapsed from expires_at on. "
 "A lapsed, declined or withdrawn invitation is treated as if it had never been sent: it cannot be accepted or declined, appears in no response, and the same person can be invited again as a first invitation, with a new 14 days. "
 "Only the invited person accepts or decli
... [19119 more characters]
````
<details><summary>result, 3353 chars</summary>

````
error: no node INVITE-02
Traceback (most recent call last):
  File "/tmp/spec/edit.py", line 141, in <module>
    beh('MANAGE-08','SHARE-MANAGE',"A lapsed, declined or withdrawn person can be invited again",
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     "When POST /items/{id}/shares names a user whose earlier invitation lapsed, was declined or was withdrawn, a new pending invitation is created as for a first one, with a new 14 days, and a new email is sent.",
     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     cmd(TS+"test_invite_again","for each of the three ways: 200, status pending, expires_at 14 days from now, send_email called once for the new invitation",
     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
         "over a lapsed row: permission, created_at, invited_by_id and expires_at are the new ones, one row, and the person can accept it"),
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     (),['MANAGE-01','INVITE-02','INVITE-03','MANAGE-05'])
     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/spec/edit.py", line 26, in beh
    for d in deps: ursus('link',i,'depends_on',d)
                   ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/spec/edit.py", line 6, in ursus
    def ursus(*a): subprocess.run(['ursus','-g',ROOT,*a],check=True,stdout=subprocess.DEVNULL)
                   ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['ursus', '-g', '/work/full-stack-fastapi-template/specgraph', 'link', 'MANAGE-08', 'depends_on', 'INVITE-02']' returned non-zero exit status 2.
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 35 node(s))
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/DATA-01.json
 M ../specgraph/nodes/behaviors/ITEM-06.json
 M ../specgraph/nodes/behaviors/ITEM-07.json
 M ../specgraph
... [853 more characters]
````
</details>

**13. Bash** 
````
cd /tmp/spec && python - <<'EOF'
src=open('edit.py').read()
head=src[:src.index('# ---- features')]
tail=src[src.index("upd('MANAGE-04'"):]
open('rest.py','w').write(head+tail+"\nfor d in ['INVITE-02','INVITE-03','MANAGE-05']: ursus('link','MANAGE-08','depends_on',d)\nursus('link','DATA-04','depends_on','INVITE-01')\n")
EOF
python rest.py && cd /work/full-stack-fastapi-template && mv specgraph/nodes/domains/DOM-INVITE.json specgraph/nodes/domain/ && rmdir specgraph/nodes/domains && sed -i 's#nodes/domains/DOM-INVITE.json#nodes/domain/DOM-INVITE.json#' specgraph/graph.json
cat >> /work/handoff/worklog.md <<'EOF'
# Work log
- minor: `ursus new domain` wrote DOM-INVITE to `nodes/domains/`, while the existing graph keeps domain nodes in `nodes/domain/`. Expected it to follow the existing folder. Moved the file and fixed the path in graph.json by hand (`check` passes).
- minor: constraints, extra verification entries and edits to existing text have no CLI command, so I edited node JSON with a script (`ursus new` with placeholders, then overwrite).
EOF
ursus fmt >/dev/null; ursus check --strict; ursus lint; ursus fmt --check
ursus context DATA-03 DATA-04 ITEM-08 ITEM-09 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-08 MAIL-01 MAIL-02 INVITE-01 INVITE-02 INVITE-03 INVITE-04
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b213926e-4dcb-4ce4-adf7-4a0c4cfd3f39/tool-results/b484h4jbr.txt

Preview (first 2KB):
ok: 0 error(s), 0 warning(s)
[redundant_edge] DATA-04: DATA-04 depends_on DM-SHARE is implied via INVITE-01
[redundant_edge] MANAGE-08: MANAGE-08 depends_on MANAGE-01 is implied via MANAGE-05
2 finding(s)
components: 1 (largest 39 node(s))
# DATA-03 [behavior]: Invitation migration keeps every existing share

{
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every share stays in effect as accepted (expires_at NULL) with nothing for anyone to do.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_existing_shares_stay_accepted tests/scripts/test_invitation_migration.py::test_downgrade_drops_unaccepted",
      "asserts": [
        "a row inserted by SQL at c7da77eb8a43 is unchanged after upgrade, with expires_at and invited_by_id NULL",
        "downgrade to c7da77eb8a43 with one accepted, one pending and one lapsed row keeps only the accepted one, and upgrading again succeeds"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' adds the two nullable columns and the foreign key, without server default and without backfill.",
    "Decision: downgrade first deletes every row with expires_at not NULL, then drops the columns; otherwise unanswered invitations would turn into effective shares.",
    "The tests run `alembic` as a subprocess, commit the session-wide `db` session first (its open transaction would block ALTER TABLE), and upgrade to head again in a `finally`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# DATA-04 [behavior]: Deleting the sender's account keeps the share

{
  "expectation": "When the account of a superuser who invited someone to another user's item is deleted, the deletion succeeds and the pending invitation or accepted share stays.",
  "verification": [
    {
...
</persisted-output>
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; ursus unlink DATA-04 depends_on DM-SHARE; ursus unlink MANAGE-08 depends_on MANAGE-01; ursus lint; ursus context DATA-03 DATA-04 ITEM-08 ITEM-09 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-08 MAIL-01 MAIL-02 INVITE-01 INVITE-02 INVITE-03 INVITE-04 > /tmp/spec/ctx.md; wc -c /tmp/spec/ctx.md; head -c 16000 /tmp/spec/ctx.md | tail -c 13000
````
<details><summary>result, 13089 chars</summary>

````
unlinked
unlinked
0 finding(s)
components: 1 (largest 39 node(s))
33548 /tmp/spec/ctx.md
l there",
        "the same user's GET and POST /items/{id}/shares get 403 too"
      ]
    }
  ],
  "constraints": [
    "Decision: an invited person ends a pending invitation only by declining it; DELETE on the share is for accepted shares."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-09 [behavior]: An unaccepted invitation puts the item in no list

{
  "expectation": "When a user (not a superuser) has a pending or lapsed invitation on an item, GET /items/ without scope, with scope=shared and with scope=all neither returns that item nor counts it.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_unaccepted_invitation_not_listed",
      "asserts": [
        "pending and lapsed invitations next to one accepted share and one own item: data and count of all three scopes leave both out",
        "a superuser with a pending invitation does not get the item in scope=shared or scope=all"
      ]
    }
  ],
  "constraints": [
    "Superusers still see every item without scope, from their role; their `shared` and `all` scopes follow accepted shares only."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-06 [behavior]: scope=shared lists items others shared with me

{
  "expectation": "When GET /items/?scope=shared is called, `data` holds only items the caller has an accepted share on and does not own, newest first, and `count` is the number of all such items regardless of skip and limit.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_scope_shared",
      "asserts": [
        "3 shared, 2 own, 1 unrelated: pages of limit=2 cover exactly the 3 once, count 3 on every page including one past the end",
        "a superuser with one share gets only that item"
      ]
    }
  ],
  "constraints": [
    "`scope` is an optional query parameter typed Literal['shared','all'] | None; any other value is rejected with FastAPI's 422. Decision: there is no `own` value; omitting scope is the current behaviour.",
    "Decision: scope means the same for superusers as for everyone (only real shares count), and 
... [10589 more characters]
````
</details>

**15. Bash** 
````
tail -c 17000 /tmp/spec/ctx.md; cd /work/full-stack-fastapi-template; ursus affected DM-SHARE; ursus affected DOM-ACCESS | head -50
````
<details><summary>result, 20933 chars</summary>

````
 shared_by, expires_at) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} invited you to \"{item_title}\"`, with runs of whitespace/newlines collapsed to one space. Decision: the body says the deadline as `expires_at` in UTC formatted `%Y-%m-%d %H:%M UTC`. The body says it is an invitation and that the item is accessible only after accepting; it no longer says access has been given. It links to settings.FRONTEND_HOST (there is no accept page or one-click accept link; accepting is done through the API).",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Template source packages/react-email/emails/item_shared.tsx (placeholders project_name, item_title, shared_by, expires_at, link; title, preview, heading and text reworded as an invitation), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the changed item_shared.html; revert changes export makes to other templates. If bun cannot install packages, edit the html by hand and say so in the commit message."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-02, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MAIL, SHARE (2 hops)

# MAIL-02 [behavior]: A mail problem never fails sharing

{
  "expectation": "When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share tests/api/routes/test_item_shares.py::test_share_without_email_configured",
      "asserts": [
        "first: send_email patched to raise",
        "second: SMTP_HOST patched to None, send_email not called"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MAIL, SHARE (2 hops)

# INVITE-01 [behavior]: Invited person lists their open invitations

{
  "expectation": "When a user calls GET /invitations/, they get {data, count} with one {item_id, item_title, permission, invited_by, expires_at} for each of their own open invitations, where invited_by is the email of whoever sent it.",
  "verification": [
    {
      "command": "
... [18433 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template
python - <<'EOF'
import sys
sys.path.insert(0,'/tmp/spec')
src=open('/tmp/spec/edit.py').read(); exec(src[:src.index('# ---- features')])
n=load('MANAGE-02'); n['constraints'].append("crud.set_item_share additionally takes the sender's id and reports whether it created a new invitation and the stored expires_at; adapt the call in test_concurrent_first_shares_insert_once."); save(n)
ursus('link','MANAGE-05','depends_on','INVITE-01'); ursus('link','MANAGE-05','depends_on','INVITE-02')
EOF
ursus lint; ursus unlink MANAGE-08 depends_on INVITE-02; ursus fmt >/dev/null; ursus check --strict && ursus fmt --check && ursus lint
cat > /work/handoff/units.json <<'EOF'
{"units": [{"id": "U1", "title": "Sharing becomes an invitation", "nodes": ["DATA-03", "DATA-04", "ITEM-08", "ITEM-09", "ITEM-06", "ITEM-07", "MANAGE-01", "MANAGE-02", "MANAGE-04", "MANAGE-05", "MANAGE-06", "MANAGE-07", "MANAGE-08", "MAIL-01", "MAIL-02", "INVITE-01", "INVITE-02", "INVITE-03", "INVITE-04"]}]}
EOF
python -m json.tool /work/handoff/units.json >/dev/null && ursus context $(python -c "import json;print(*json.load(open('/work/handoff/units.json'))['units'][0]['nodes'])") | grep -A8 -i "named in the text" ; git add specgraph && git commit -q -F - <<'EOF'
spec: sharing becomes an invitation

Spec only: the named tests do not exist yet; the implementation makes them pass.

Open decisions:
- Posting again during an open invitation changes only the permission: same
  expiry and sender, no email.
- Lapsed invitations are hidden from the owner; DELETE on one gives 404.
- An invited person cannot DELETE a pending share (403); they decline.
- Accept/decline without an open invitation: always 404 "Invitation not found".
- Superusers keep the access their role gives, invited or not.
- A deleted sender's invitations name the item owner as invited_by.
- Migration downgrade deletes unaccepted invitations (DATA-03).
- Email gives the deadline in UTC and links to the frontend, which has no
  accept screen (backend only).
- New tests named in: DATA-03, DATA-04, ITEM-08, ITEM-09, MANAGE-02,
  MANAGE-05, MANAGE-08, INVITE-01..04; changed asserts in MANAGE-01,
  MANAGE-04, MAIL-01.
EOF
git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 376 chars</summary>

````
[redundant_edge] MANAGE-08: MANAGE-08 depends_on INVITE-02 is implied via MANAGE-05
1 finding(s)
components: 1 (largest 39 node(s))
unlinked
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 39 node(s))
 specgraph/nodes/features/SHARE.json        |  5 +--
 specgraph/nodes/policies/POL-BACKEND.json  |  2 +-
 30 files changed, 389 insertions(+), 50 deletions(-)
````
</details>

I've updated the spec graph for invitations and committed it, graph only. `ursus check --strict`, `fmt --check` and `lint` are clean. No product code or tests were written, so the new tests the graph names don't exist yet.

**Added**
- The invitation lifecycle rule (`DOM-INVITE`) and an "Answering invitations" feature with list, accept, decline and the 404 case (`INVITE-01` to `04`).
- An unaccepted invitation gives no access and shows in no list (`ITEM-08`, `ITEM-09`).
- Inviting again after a lapse, decline or withdrawal (`MANAGE-08`).
- A migration that keeps existing shares accepted (`DATA-03`).
- Keeping a share when the account of the superuser who sent it is deleted (`DATA-04`).

**Changed**
- The share table gains `expires_at` (empty means accepted) and `invited_by_id`.
- The access rules, the invite, list and withdraw endpoints, and the email now follow invitations.
- The rule that existing tests pass unchanged now allows edits where behaviour really changed.

**Removed:** no nodes. Some old statements are gone, such as "the share row doesn't record who created it".

The handoff is a single unit, `U1`, because the pieces depend closely on each other.

**Decisions I took for you** (marked in the graph or listed in the commit message)
- Sharing again while an invitation is open changes only the permission. It doesn't extend the deadline or send another email, so if an email gets lost you have to withdraw and invite again.
- Lapsed invitations disappear from the owner's share list, and deleting one returns 404.
- An invited person can't use the delete-share endpoint on a pending invitation; they decline instead.
- Accept and decline return the same 404 whenever there is no open invitation, even for unknown items.
- Superusers keep the access their role already gives them, whether or not they've accepted.
- If the sender's account is deleted, the invitation shows the item owner as `invited_by`.
- Rolling back the migration deletes unaccepted invitations, so they can't turn into real shares.
- The email gives the deadline in UTC.

**Check before release:** the work is backend only, so there is no screen for accepting. The email links to the frontend, but people can only accept through the API until someone builds that screen.

**What I couldn't express well**
- The developer's brief doesn't show which behaviours are new and which already work.
- Which existing tests need editing is stated only as a general rule, plus a few specific cases.
- The rule that all access goes through one function is still checked only by reading the code.

Two minor tool problems are in `/work/handoff/worklog.md`.
