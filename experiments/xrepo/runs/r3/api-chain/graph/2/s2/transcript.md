# 2 / s2


**1. Bash** 
````
cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git status; git log --oneline|head -5; ls; ls specgraph specgraph/* .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 842 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
1da5867 Add item history and stop showing email addresses to others
c923287 Initial commit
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
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 9589 chars</summary>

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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: the new decision `supersedes` the old one and takes over its `constrains` links; only then does the old one stop binding. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`
... [7089 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "=== $f"; cat $f; done; ls hooks; cat pyproject.toml
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (44.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b635d927-e0ec-463d-b7b8-f34b9914659b/tool-results/btkmnsj0l.txt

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

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.ico$'; cat pyproject.toml; cat app/models.py app/api/routes/items.py app/api/routes/users.py app/api/deps.py app/crud.py; cat ../.pre-commit-config.yaml
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b635d927-e0ec-463d-b7b8-f34b9914659b/tool-results/bm6ow8r06.txt

Preview (first 2KB):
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
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/cd4bec0ab948_add_itemhistory_table.py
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
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
dependencies = [
    "fastapi[standard]>=0.141.1,<1.0.0",
    "python-multipart<1.0.0,>=0.0.27",
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; python3 - <<'E'
import json,glob
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    d=json.load(open(f)); print("=== "+f); print(json.dumps(d,separators=(',',':')))
E
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (35.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b635d927-e0ec-463d-b7b8-f34b9914659b/tool-results/blspa34ms.txt

Preview (first 2KB):
=== specgraph/nodes/behaviors/DATA-01.json
{"id":"DATA-01","type":"behavior","title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.","The migration only creates and drops itemshare; existing tables and rows are not altered."],"verification":[{"command":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"}],"links":{"depends_on":["DM-SHARE"]}}
=== specgraph/nodes/behaviors/DATA-02.json
{"id":"DATA-02","type":"behavior","title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account","asserts":["each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows","recipient test also finds the item still there"]}],"links":{"depends_on":["DM-SHARE"]}}
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/api/routes/items.py
````
<details><summary>result, 11488 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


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


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_lengt
... [8988 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/deps.py app/crud.py
````
<details><summary>result, 22080 chars</summary>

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
from app.utils import generate_item_shared_email, get_display_name, send_email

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
        user_id=recipient.id
... [19580 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/test_api_rules.py tests/utils/item.py tests/conftest.py; head -80 tests/api/routes/test_item_history.py; cat app/alembic/versions/cd4bec0ab948_add_itemhistory_table.py; alembic heads; cat scripts/lint.sh; grep -n "local\|id:\|entry" ../.pre-commit-config.yaml; grep -rn "Item\b" app --include=*.py | grep -v "^app/api/routes/item\|^app/models\|alembic"; ls ../frontend/src/client
````
<details><summary>result, 9361 chars</summary>

````
"""Rules for every part of the API added after the addresses listed here."""

from typing import Any

from app.main import app

API = "/api/v1"
# Existing addresses keep their behaviour; do not add new ones here
OLD_LISTS = {f"{API}/items/", f"{API}/users/", f"{API}/items/{{id}}/shares"}
OLD_POSTS = {
    f"{API}/{path}"
    for path in (
        "items/",
        "items/{id}/shares",
        "login/access-token",
        "login/test-token",
        "password-recovery/{email}",
        "password-recovery-html-content/{email}",
        "private/users/",
        "reset-password/",
        "users/",
        "users/signup",
        "utils/test-email/",
    )
}
# Where an address of a person may appear in an answer
EMAIL_SCHEMAS = {
    "ItemSharePublic",  # the share list, and the answer to sharing
    "UserPublic",  # the account itself: one's own, or a superuser managing it
}


def paths() -> dict[str, Any]:
    result: dict[str, Any] = app.openapi()["paths"]
    return result


def test_new_lists_give_at_most_100_entries() -> None:
    checked = []
    for path, operations in paths().items():
        parameters = {
            p["name"]: p["schema"]
            for p in operations.get("get", {}).get("parameters", [])
        }
        if "limit" in parameters and path not in OLD_LISTS:
            assert parameters["limit"].get("maximum") == 100, path
            checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked


def test_new_posts_answer_201() -> None:
    for path, operations in paths().items():
        if "post" in operations and path not in OLD_POSTS:
            assert "201" in operations["post"]["responses"], path


def test_only_known_answers_hold_addresses() -> None:
    schemas = app.openapi()["components"]["schemas"]
    # Request bodies and the lists wrapping the allowed entries have other names
    answers = {
        name
        for name, schema in schemas.items()
        if "email" in schema.get("properties", {})
        and not name.endswith(("Create", "Register", "Update", "UpdateMe"))
    }
    assert answers == EMAIL_SCHEMAS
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
    description = random_lower_string(
... [6861 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; sed -n 55,75p .pre-commit-config.yaml; cat scripts/generate-client.sh; ls hooks .git/hooks | grep -v sample; grep -c . specgraph/nodes/*/* | tail -0; for f in specgraph/nodes/{features,policies,domain,decisions,data-models}/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 16855 chars</summary>

````
      - id: local-ty
        name: ty check
        entry: uv run ty check backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: generate-frontend-sdk
        name: Generate Frontend SDK
        entry: bash ./scripts/generate-client.sh
        pass_filenames: false
        language: unsupported
        files: ^backend/app/.*\.py$|^backend/pyproject\.toml$|^uv\.lock$|^frontend/openapi-ts\.config\.ts$|^scripts/generate-client\.sh$

      - id: add-release-date
        language: unsupported
        name: add date to latest release header
        entry: uv run python scripts/add_latest_release_date.py
        files: ^release-notes\.md$
        pass_filenames: false
#! /usr/bin/env bash

set -e
set -x

cd backend
FASTAPI_ENV=development uv run python -c "import app.main; import json; print(json.dumps(app.main.app.openapi()))" > ../openapi.json
cd ..
mv openapi.json frontend/
bun run --filter frontend generate-client
bun run lint
.git/hooks:

hooks:
post_gen_project.py
== specgraph/nodes/features/APP.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Backend API",
  "description": "Everything the backend offers. Rules that hold for the whole product, including capabilities added later, attach here; every capability is contained in it. Backend only (backend/); all paths are below /api/v1.",
  "links": {
    "contains": [
      "SHARE",
      "HIST"
    ]
  }
}
== specgraph/nodes/features/HIST.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HIST",
  "type": "feature",
  "title": "What happened to an item",
  "description": "A record of what people did to an item and to who can reach it, so that owners can settle who changed something.",
  "links": {
    "contains": [
      "DM-HISTORY",
      "HIST-01",
      "HIST-02",
      "HIST-03",
      "HIST-04",
      "HIST-05"
    ]
  }
}
== specgraph/nodes/features/SHARE-DATA.json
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
== specgraph/nodes/features/SHARE-ITEMS.json
{
  "id": "SHARE-ITEMS",
  "type": "feature",
  "title": "Item endpoints for shared users",
  "description": "What the existing /items endpoints do once items can be shared.",
  "links": {
    "contains": [
      
... [14355 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context $(ls specgraph/nodes/behaviors | sed 's/\.json//') > /tmp/ctx.txt; wc -c /tmp/ctx.txt; head -c 15000 /tmp/ctx.txt
````
<details><summary>result, 15019 chars</summary>

````
38403 /tmp/ctx.txt
# DATA-01 [behavior]: Migration adds the share table and is reversible

{
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
    "The migration only creates and drops itemshare; existing tables and rows are not altered."
  ],
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-HISTORY [inherited], POL-NAMES [inherited], POL-API [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops), APP (3 hops)

# DATA-02 [behavior]: Shares disappear with the item or either account

{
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
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-HISTORY [inherited], POL-NAMES [inherited], POL-API [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops), APP (3 hops)

# HIST-01 [behavior]: Read an item's history

{
  "expectation": "When anyone who can open an item (owner, edit, view or superuser) calls GET /items/{id}/history, they get
... [12519 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; tail -c +15000 /tmp/ctx.txt
````
<details><summary>result, 23402 chars</summary>

````
tenate to the exact newest-first list, count right on every page",
        "a superuser gets own+shared only, not every item"
      ]
    }
  ],
  "constraints": [
    "`scope` is the same parameter as in ITEM-06. Decision: for superusers `all` is own plus shared with them, NOT every item in the system (that remains the no-scope listing).",
    "Filter with OR / EXISTS (not a join that can multiply rows) and use the same filter for count and page."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], POL-HISTORY [inherited], POL-NAMES [inherited], POL-API [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops), APP (3 hops)

# MAIL-01 [behavior]: First share emails the recipient

{
  "expectation": "When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
      "asserts": [
        "one call to the recipient, title and sharer in subject and html",
        "none after a permission change",
        "a title and full_name containing <b> and & appear escaped in html",
        "the sharer's address is in neither subject nor html"
      ]
    }
  ],
  "constraints": [
    "`Who shared it` is the caller (also when a superuser shares another's item), shown by name as POL-NAMES says, never with an address.",
    "Decision: sharing again after the share was removed is a first share and emails again.",
    "app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared \"{item_title}\" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun c
... [20902 more characters]
````
</details>

**12. Bash** 
````
cd /opt/ursus/docs; cat cli.md | head -120; cat constraints.md edge-types.md; cat /work/full-stack-fastapi-template/specgraph/nodes/policies/POL-HISTORY.json >/dev/null; sed -n 1,80p node-types.md
````
<details><summary>result, 21406 chars</summary>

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
... [18906 more characters]
````
</details>

I've read the graph and the code. Now I'm writing the archive feature: model, migration, routes and history entries, followed by the tests and the graph nodes.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'E'
import pathlib
def sub(f, old, new, count=1):
    p=pathlib.Path(f); s=p.read_text()
    assert s.count(old)==count, (f,old,s.count(old))
    p.write_text(s.replace(old,new))
m='app/models.py'
sub(m,'''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User''','''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Set while the item is archived: then it is unlisted and frozen
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )
    owner: User''')
sub(m,'''    created_at: datetime | None = None
    access: ItemAccess''','''    created_at: datetime | None = None
    archived_at: datetime | None
    access: ItemAccess''')
sub(m,'''    unshared = "unshared"
''','''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
c='app/crud.py'
sub(c,'''def delete_user(''','''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore an item. Nothing happens if it is already so.

    The caller loads the item with a row lock, so that this is decided on the
    current value.
    """
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_history(
            session=session,
            item_id=db_item.id,
            actor_id=actor_id,
            action=HistoryAction.archived if archived else HistoryAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def delete_user(''')
d='app/api/deps.py'
sub(d,'from app.models import TokenPayload, User','from app.models import Item, TokenPayload, User')
p=pathlib.Path(d)
p.write_text(p.read_text()+'''

def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Every route that changes an item or who can reach it calls this after its
    permission check, on an item loaded with a row lock. Only restoring and
    deleting do not.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
''')
r='app/api/routes/items.py'
sub(r,'from app.api.deps import CurrentUser, SessionDep\n','from app.api.deps import CurrentUser, SessionDep, ensure_not_archived\n')
sub(r,'''    scope: Literal["shared", "all"] | None = None,
) -> Any:''','''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(r,'''    with you. `all`: own items and items shared with you.
    """''','''    with you. `all`: own items and items shared with you.

    `archived=true` gives the archived items of that scope instead of the others.
    """''')
sub(r,'''        filters = [is_own]

    count_statement''','''        filters = [is_own]
    archived_at = col(Item.archived_at)
    filt
... [20087 more characters]
````
<details><summary>result, 2517 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/b635d927-e0ec-463d-b7b8-f34b9914659b/tasks/by6dikh0a.output]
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
2 files reformatted
Command did not complete within its 120s timeout and was moved to the background (ID: by6dikh0a). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/b635d927-e0ec-463d-b7b8-f34b9914659b/tasks/by6dikh0a.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read o
... [17 more characters]
````
</details>

**14. Bash** 
````
sleep 60; tail -c 3000 /tmp/claude-0/-work-full-stack-fastapi-template/b635d927-e0ec-463d-b7b8-f34b9914659b/tasks/by6dikh0a.output; ps aux | grep -c pytest; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 3518 chars</summary>

````
plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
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
2 files reformatted
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 15 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 17 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKey
... [1018 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python3 - <<'E'
p='tests/api/routes/test_items_sharing.py'
s=open(p).read()
s=s.replace('''    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)''','''    not_archived = col(Item.archived_at).is_(None)
    total = db.exec(select(func.count()).select_from(Item).where(not_archived)).one()

    content = list_items(client, superuser_token_headers, limit=total)''')
open(p,'w').write(s)
E
grep -n "^from\|^import\|    col" tests/api/routes/test_items_sharing.py | head -20; ursus new --help
````
<details><summary>result, 1587 chars</summary>

````
1:import uuid
2:from datetime import timedelta
3:from typing import Any
5:import pytest
6:from fastapi.testclient import TestClient
7:from sqlalchemy import event
8:from sqlmodel import Session, func, select
10:from app import crud
11:from app.core.config import settings
12:from app.core.db import engine
13:from app.models import (
21:from tests.utils.item import create_random_item
22:from tests.utils.user import authentication_token_from_email, create_random_user
23:from tests.utils.utils import random_email, random_lower_string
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

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/^from sqlmodel import Session, func, select$/from sqlmodel import Session, col, func, select/' tests/api/routes/test_items_sharing.py
cat > /tmp/graph.py <<'E'
import json, subprocess
T='tests/api/routes/test_item_archive.py'
def u(*a): subprocess.run(['ursus',*a],check=True)
def v(*names): return 'cd backend && pytest '+' '.join(f'{T}::{n}' for n in names)
def new(t,i,title,cmd,asserts,*extra):
    a=['new',t,i,'--title',title,'--verification',cmd]
    for x in asserts: a+=['--assert',x]
    u(*a,*extra)

new('policy','POL-ARCHIVE','Archived items are out of the way and frozen',
    v('test_archived_items_are_only_in_the_archive','test_archived_item_is_frozen','test_every_change_of_an_item_is_owner_only_and_frozen','test_archived_item_can_be_deleted','test_archived_item_can_still_be_opened'),
    ['no list or count of items includes an archived item unless the archive is asked for',
     'every operation on an item in the API description, except archive, restore and delete, gets 409 `Item is archived`, superusers included, and changes nothing',
     'an archived item can still be restored and deleted, and opened by whoever had access'],
    '--severity','hard','--parent','APP' if False else 'ARCH') if False else None

u('new','feature','ARCH','--title','Archive items','--description','Owners put items away without deleting them: archived items leave the lists and cannot be changed until restored.','--parent','APP')
new('policy','POL-ARCHIVE','Archived items are out of the way and frozen',
    v('test_archived_items_are_only_in_the_archive','test_archived_item_is_frozen','test_every_change_of_an_item_is_owner_only_and_frozen','test_archived_item_can_be_deleted','test_archived_item_can_still_be_opened','test_change_waits_for_concurrent_archiving','test_share_changes_do_not_block_each_other'),
    ['no list or count of items includes an archived item unless the archive is asked for',
     'every writing operation under /items/{id} in the API description, except archive, restore and delete, gets 409 `Item is archived`, superusers included, and changes nothing',
     'an archived item can be restored, deleted, and opened by whoever had access',
     'a change that runs while the item is being archived is refused',
     'share changes on one item do not block each other'],
    '--severity','hard','--rationale','People put items away instead of deleting them, and rely on finding them as they left them.')
new('data_model','DM-ARCHIVE','Item.archived_at column',
    'cd backend && alembic upgrade head && alembic check && '+f'pytest {T}::test_archive_and_restore',
    ['the migrations match the model','the time is returned with a time zone and is null while not archived'],
    '--statement','`Item.archived_at` in app/models.py: nullable timezone-aware timestamp, null while the item is not archived, otherwise the time it was archived. `ItemPublic.archived_at` is always present (required, may be null).
... [8140 more characters]
````
<details><summary>result, 3881 chars</summary>

````
created nodes/features/ARCH.json
error: not a valid policy node:
  : "statement" is a required property
Traceback (most recent call last):
  File "/tmp/graph.py", line 18, in <module>
    new('policy','POL-ARCHIVE','Archived items are out of the way and frozen',
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        v('test_archived_items_are_only_in_the_archive','test_archived_item_is_frozen','test_every_change_of_an_item_is_owner_only_and_frozen','test_archived_item_can_be_deleted','test_archived_item_can_still_be_opened','test_change_waits_for_concurrent_archiving','test_share_changes_do_not_block_each_other'),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<4 lines>...
         'share changes on one item do not block each other'],
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        '--severity','hard','--rationale','People put items away instead of deleting them, and rely on finding them as they left them.')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/graph.py", line 8, in new
    u(*a,*extra)
    ~^^^^^^^^^^^
  File "/tmp/graph.py", line 3, in u
    def u(*a): subprocess.run(['ursus',*a],check=True)
               ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['ursus', 'new', 'policy', 'POL-ARCHIVE', '--title', 'Archived items are out of the way and frozen', '--verification', 'cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_only_in_the_archive tests/api/routes/test_item_archive.py::test_archived_item_is_frozen tests/api/routes/test_item_archive.py::test_every_change_of_an_item_is_owner_only_and_frozen tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted tests/api/routes/test_item_archive.py::test_archived_item_can_still_be_opened tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving tests/ap
... [1381 more characters]
````
</details>

`ursus new policy` needs `--statement` when the node is created. I'll add it and resume from that step.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'E'
# Work log

- (minor) Test suite takes about 126 s, so a plain foreground `pytest` hit the 120 s shell limit and moved to the background. Waited for it.
- (minor) `POL-API` says only creating operations answer 201, but `tests/api/test_api_rules.py::test_new_posts_answer_201` requires 201 of every new POST. Archive/restore create nothing. Decided: they answer 200, the test names them as exceptions, the node says so.
- (minor) `ursus new policy` refuses without `--statement` given at creation; the skill says to edit statements in the JSON file afterwards. Passed it on the command line.
E
python3 - <<'E'
s=open('/tmp/graph.py').read()
a=s.index("new('policy'"); b=s.index("u('new','feature'")
s=s[:a]+s[b:]
s=s.replace("u('new','feature','ARCH','--title','Archive items','--description','Owners put items away without deleting them: archived items leave the lists and cannot be changed until restored.','--parent','APP')\n","")
s=s.replace("'--severity','hard','--rationale'","'--statement','An archived item is out of the way and frozen.','--severity','hard','--rationale'")
open('/tmp/graph.py','w').write(s)
E
python3 /tmp/graph.py && ursus fmt && ursus check --strict && ursus affected --since HEAD
````
<details><summary>result, 2822 chars</summary>

````
created nodes/policies/POL-ARCHIVE.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
linked
formatted nodes/domain/DOM-ACCESS.json
formatted nodes/behaviors/ITEM-02.json
formatted nodes/behaviors/ITEM-05.json
formatted nodes/behaviors/ITEM-06.json
formatted nodes/behaviors/ITEM-07.json
formatted nodes/behaviors/MANAGE-01.json
formatted nodes/behaviors/MANAGE-02.json
formatted nodes/behaviors/MANAGE-05.json
formatted nodes/behaviors/MANAGE-06.json
formatted nodes/policies/POL-HISTORY.json
formatted nodes/policies/POL-API.json
formatted nodes/data-models/DM-HISTORY.json
formatted nodes/policies/POL-ARCHIVE.json
13 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-02, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-05, MANAGE-06, POL-API, DM-HISTORY, ARCH, POL-ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03
Changed only in what binds no other node: APP, POL-HISTORY

Not edited, but built on a change. Read each one:
HIST-03	Sharing and unsharing is recorded	via MANAGE-01, MANAGE-05, DM-HISTORY
MAIL-02	A mail problem never fails sharing	via MANAGE-01
MANAGE-03	Sharing with the owner or an unknown person is refused	via MANAGE-01
MANAGE-04	List an item's shares	via MANAGE-01
MAIL-01	First share emails the recipient	via MANAGE-01, MANAGE-02
MANAGE-07	Others cannot manage shares	via MANAGE-01, MANAGE-05
HIST-01	Read an item's history	via DM-HISTORY
HIST-02	Creating and changing an item is recorded	via DM-HISTORY
HIST-04	Deleting a recipient's account is recorded as unsharing	via DM-HISTORY
HIST-05	The history migration starts items with an empty history	via DM-HISTORY

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-03, ITEM-04, MANAGE-03, MANAGE-04, MANAGE-07, MAIL-01, MAIL-02, HIST, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-03, ITEM-04, MANAGE-03, MANAGE-04, MANAGE-07, HIST, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05
POL-API	Rules for new parts of the API	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-03, ITEM-04, MANAGE-03, MANAGE-04, MANAGE-07, MAIL-01, MAIL-02, HIST
... [322 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python3 - <<'E'
p='../specgraph/nodes/behaviors/MANAGE-03.json'
s=open(p).read(); assert "names the item's owner" in s
s=s.replace("POST /items/{id}/shares names the item's owner","POST /items/{id}/shares on an item that is not archived names the item's owner"); open(p,'w').write(s)
E
ursus fmt; ursus fmt --check && ursus check --strict
cd ..
python3 - <<'E' > /tmp/cmds.sh
import json,glob
seen=[]
for p in glob.glob('specgraph/nodes/*/*.json'):
    d=json.load(open(p)); v=d.get('verification')
    if not isinstance(v,list): continue
    for e in v:
        c=e.get('command')
        if not c: continue
        if e.get('cwd'): c=f"cd {e['cwd']} && {c}"
        if c.startswith('pytest &&') or c.startswith('cd backend && pytest &&'): continue
        print(f"(cd /work/full-stack-fastapi-template; {c}) >/tmp/v.log 2>&1 || {{ echo FAIL {d['id']}; tail -8 /tmp/v.log; }}")
E
wc -l /tmp/cmds.sh; time timeout 590 bash /tmp/cmds.sh
````
<details><summary>result, 107 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
35 /tmp/cmds.sh

real	5m39.420s
user	4m52.045s
sys	0m21.327s
````
</details>

All verification commands passed. Now the mutation checks, one broken line at a time, against the archive tests.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'E'
import subprocess,pathlib
I='app/api/routes/items.py'; S='app/api/routes/item_shares.py'; C='app/crud.py'
muts=[
 ('put frozen',I,'    ensure_not_archived(item)\n',' \n',0),
 ('share post frozen',S,'    ensure_not_archived(item)\n','',0),
 ('share delete frozen',S,'    ensure_not_archived(item)\n','',1),
 ('list filter',I,'    filters.append(','    (lambda _: 0)(',0),
 ('archive access',I,'''    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.set_item_archived(''','''    if access is None:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.set_item_archived(''',0),
 ('archive lock',I,'''id, with_for_update={"key_share": True})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    if access != ItemAccess.owner:''','''id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    if access != ItemAccess.owner:''',0),
 ('share post lock',S,'id, lock=True)','id)',0),
 ('share delete lock',S,'id, lock=True)','id)',1),
 ('exclusive share lock',S,'{"read": True}','{"key_share": True}',0),
 ('idempotent',C,'if (db_item.archived_at is not None) != archived:','if True:',0),
 ('history',C,'action=HistoryAction.archived if archived else HistoryAction.restored,','action=HistoryAction.changed,',0),
]
for name,f,old,new,nth in muts:
    p=pathlib.Path(f); src=p.read_text()
    i=-1
    for _ in range(nth+1): i=src.index(old,i+1)
    p.write_text(src[:i]+new+src[i+len(old):])
    try:
        r=subprocess.run('timeout 200 pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | grep -E "^FAILED|passed|failed"',shell=True,capture_output=True,text=True)
        print('##',name); print('\n'.join(l[:120] for l in r.stdout.splitlines()))
    finally: p.write_text(src)
E
timeout 590 python3 /tmp/mut.py; git status --short
````
<details><summary>result, 3765 chars</summary>

````
## put frozen
FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
FAILED tests/api/routes/test_item_archive.py::test_every_change_of_an_item_is_owner_only_and_frozen
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving[update]
3 failed, 12 passed in 30.34s
## share post frozen
FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
FAILED tests/api/routes/test_item_archive.py::test_every_change_of_an_item_is_owner_only_and_frozen
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving[share]
3 failed, 12 passed in 37.75s
## share delete frozen
FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
FAILED tests/api/routes/test_item_archive.py::test_every_change_of_an_item_is_owner_only_and_frozen
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving[unshare]
3 failed, 12 passed in 54.07s
## list filter
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_only_in_the_archive
1 failed, 14 passed in 43.52s
## archive access
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore_refused
FAILED tests/api/routes/test_item_archive.py::test_every_change_of_an_item_is_owner_only_and_frozen
2 failed, 13 passed in 35.27s
## archive lock
FAILED tests/api/routes/test_item_archive.py::test_concurrent_archiving_is_recorded_once
1 failed, 14 passed in 29.22s
## share post lock
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving[share]
1 failed, 14 passed in 31.38s
## share delete lock
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving[unshare]
1 failed, 14 passed in 37.15s
## exclusive share lock
FAILED tests/api/routes/test_item_archive.py::test_share_changes_do_not_block_each_other
1 failed, 14 passed in 34.94s
## idempotent
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[True]
FAILED tests/api/routes/test_item_archive.py::test_concurrent_archiving_is_recorded_once
3 failed, 12 passed in 44.86s
## history
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[True]
FAILED tests/api/routes/test_item_archive.py::test_concurrent_archiving_is_recorded_once
3 failed, 12 passed in 48.21s
 M app/api/
... [1265 more characters]
````
</details>

Every mutation was caught by at least one test. Next come the final gates and a last read of the new rule node.


**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cat ../specgraph/nodes/policies/POL-ARCHIVE.json ../specgraph/nodes/features/ARCH.json; git diff ../specgraph/graph.json ../specgraph/nodes/features/APP.json
````
<details><summary>result, 5076 chars</summary>

````
........................................................................ [ 53%]
..............................................................           [100%]
134 passed in 109.56s (0:01:49)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
No new upgrade operations detected.
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ARCHIVE",
  "type": "policy",
  "title": "Archived items are out of the way and frozen",
  "statement": "An archived item (archived_at not null) is in no list of items and counts in no number unless the archive is asked for, and it is frozen: it can only be read, restored or deleted. This holds for every list, count and operation on items, including those added later.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_only_in_the_archive tests/api/routes/test_item_archive.py::test_archived_item_is_frozen tests/api/routes/test_item_archive.py::test_every_change_of_an_item_is_owner_only_and_frozen tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted tests/api/routes/test_item_archive.py::test_archived_item_can_still_be_opened tests/api/routes/test_item_archive.py::test_change_waits_for_concurrent_archiving tests/api/routes/test_item_archive.py::test_share_changes_do_not_block_each_other",
      "asserts": [
        "no list or count of items includes an archived item unless the archive is asked for",
        "every writing operation under /items/{id} in the API description, except archive, restore and delete, gets 409 `Item is archived`, superusers included, and changes nothing",
        "an archived item can be restored, deleted, and opened by whoever had access",
        "a change that runs while the item is being archived is refused",
        "share changes on one item do not block each other"
      ]
    }
  ],
  "metadata": {
    "rationale": "People put items away instead of deleting them, and rely on finding them as they left them."
  },
  "constraints": [
    "Out of the way for everyone, superusers included: every list of items and every number counting items leaves archived ones out. Only a request that asks for the archive gets them, and then only them.",
    "Frozen: whoever could open an archived item still can by its address (the item, its history, its shares, each as before). Nothing about it can be changed, by anyone
... [2576 more characters]
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A && git commit -q -F - <<'E'
Add archiving of items

Owners and superusers can archive and restore items. Archived items leave the
lists (GET /items/?archived=true shows them instead) and are frozen: every
change gets 409 `Item is archived`; only restore and delete remain.

Open decisions:
- A recipient cannot remove their own share of an archived item (alternative: allow it), POL-ARCHIVE
- A write that would change nothing also gets 409 (alternative: 200), POL-ARCHIVE
- Recipient account deletion still ends and records their share of an archived item (alternative: keep or block), POL-ARCHIVE
- Archiving and restoring are recorded in the history as `archived`/`restored`, ARCH-01
- Archive and restore answer 200, not 201, as they create nothing, POL-API
- The archive is ordered like other item lists, by creation time (alternative: by archived_at), ITEM-05
- `view`/`edit` recipients see archived items shared with them via archived=true, ARCH-02
E
git status --short; ursus sync --code backend/app backend/tests; ursus check --strict
````
<details><summary>result, 74 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

Items can now be archived and restored. The code, tests and spec graph are updated and committed as one commit.

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Items now have `archived_at`, added by a new migration.
- `GET /items/?archived=true` returns the archived items, with every `scope`. Without it they are left out of the list and the count.
- Every change to an archived item gets 409 `Item is archived`; restoring and deleting still work. This also holds if the change arrives while the item is being archived.
- Your two rules are in the graph so they apply to whatever gets added to items later. A test also goes through every write route under `/items/{id}`, so a new one that skips either rule fails.

**Decisions I made for you**
- **Removing your own share:** someone an archived item is shared with can't remove that share either, because only restore and delete are allowed.
- **Writes that change nothing:** they also get 409.
- **Account deletion:** a person with a share on an archived item can still delete their account. Their share ends and the history records it.
- **History:** archiving and restoring show up as `archived` and `restored`.
- **Status code:** both new endpoints answer 200, since they create nothing. An existing test required 201 from every new POST, so I added these two as exceptions.
- **Archive order:** newest created first, like the other lists, not most recently archived.
- **Shared items:** people with `view` or `edit` see archived items shared with them in the archive.

I also changed one existing test: the superuser's default list count now excludes archived items.

**Checks**
- `pytest`: 134 passed.
- `mypy app`, `ty check app`, `ruff check`, `ruff format --check` and `alembic check`: all clean.
- `ursus check --strict` and `ursus sync`: ok.
- The graph's verification commands, apart from the full-suite one covered above, all passed.
- I broke the key lines one at a time (frozen checks, locks, list filter, permission check, history entry), and a test failed each time.

**Before you ship**
- **Frontend client:** I didn't regenerate it, since this was backend only.
- **Rolling back:** downgrading the migration makes archived items active again. `archived` and `restored` history entries stay behind, and the older code would probably fail when reading that history.

The work log is in `/work/handoff/worklog.md`.
