# 3 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git status; git log --oneline|head -5; ls . specgraph specgraph/nodes .claude/skills backend backend/app backend/tests /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1082 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
64da76d Add item history and stop showing email addresses to others
7e68045 Initial commit
.:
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

backend/app:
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

backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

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
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-{author,implement}/SKILL.md; ursus --help
````
<details><summary>result, 13924 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and name it as `"root"` in `graph.json`. `ursus new` and `ursus lint` then point out what it does not contain.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the required flags of the type (listed at the end of `ursus new --help`). `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing the file afterwards. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule fo
... [11424 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (39.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tool-results/bq0owe3sh.txt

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
[… 38KB omitted …]
    ]
  }
}
=== nodes/policies/POL-NAMES.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-NAMES",
  "type": "policy",
  "title": "Nobody sees another person's email address",
  "statement": "We never show anybody's email address to somebody else, superusers included, in the API as well as in mails. The one exception is the list of an item's shares (GET /items/{id}/shares, and the answer of POST /items/{id}/shares, which is the entry of that list for the address sent in that request), because there the owner typed it in. Everywhere else people see the person's full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted. `crud.display_name` is the one place that decides the name.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py::test_history_uses_names_not_addresses tests/api/routes/test_item_history.py::test_history_of_former_members tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only",
      "asserts": [
        "full name, else local part (also for a blank full name), `Former member` when deactivated or deleted",
        "another person's account never carries the email, also for a superuser",
        "history and share mail carry names, not addresses"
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
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/main.py app/api/deps.py app/api/routes/items.py app/api/routes/users.py; ls app/api/routes app/alembic/versions tests/api/routes tests/utils; cat pyproject.toml scripts/{lint,test}*.sh; cat ../.pre-commit-config.yaml ../hooks/* | head -80
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (35.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tool-results/bh3m0vq33.txt

Preview (start and end):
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
[… 33.6KB omitted …]
        types: [text]
        files: ^frontend/

      - id: local-ruff-check
        name: ruff check
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
        require_serial: true
        language: unsupported
        types: [python]

      - id: local-ruff-format
        name: ruff format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
        require_serial: true
        language: unsupported
        types_or: [python, markdown]

      - id: local-mypy
        name: mypy check
        entry: uv run mypy backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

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

      - id: zizmor
        name: zizmor
        language: python
        entry: uv run zizmor .
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in */*.json; do echo "=== $f"; python -c 'import json,sys;d=json.load(open(sys.argv[1]));[d.pop(k,None) for k in("$schema",)];print(json.dumps(d,separators=(",",":")))' $f; done | head -c 21000
````
<details><summary>result, 21000 chars</summary>

````
=== behaviors/DATA-01.json
{"id":"DATA-01","type":"behavior","title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.","The migration only creates and drops itemshare; existing tables and rows are not altered."],"verification":[{"command":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"}],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/DATA-02.json
{"id":"DATA-02","type":"behavior","title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account","asserts":["each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows","recipient test also finds the item still there"]}],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/HIST-01.json
{"id":"HIST-01","type":"behavior","title":"Read an item's history","expectation":"When anyone who can open the item calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per thing that happened to it, newest first, where `by` is the person's name as POL-NAMES gives it; others get 403, an unknown item 404.","constraints":["skip (default 0) and limit (default 100, at most 100) page the data, count is the total; a negative skip or limit is 422. Ties on `at` are ordered by id.","An entry n
... [18500 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in */*.json; do echo "=== $f"; python -c 'import json,sys;d=json.load(open(sys.argv[1]));[d.pop(k,None) for k in("$schema",)];print(json.dumps(d,separators=(",",":")))' $f; done | tail -c +21000
````

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py; cat app/api/routes/items.py
````
<details><summary>result, 10697 chars</summary>

````
ite primary key enforces one share per person in the database. A plain varchar avoids a PostgreSQL enum type that downgrade would have to drop separately.","rejected_alternatives":[{"title":"Postgres enum for permission","reason":"Autogenerated downgrade leaves the type behind, breaking a later re-upgrade."}]}}
=== decisions/DEC-ACCESS.json
{"id":"DEC-ACCESS","type":"decision","title":"One function decides item access","category":"architecture","statement":"Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.","verification":[{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}],"metadata":{"rationale":"Permission checks are currently repeated inline in three item routes; adding two more levels and three share routes would let them drift apart."},"links":{"constrains":["SHARE-ITEMS","SHARE-MANAGE","HISTORY"]}}
=== decisions/DEC-MAIL.json
{"id":"DEC-MAIL","type":"decision","title":"Share email is sent in the background and may fail silently","category":"pattern","statement":"After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.","verification":[{"kind":"command","command":"pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share","cwd":"backend"}],"metadata":{"rationale":"A slow or broken mail server must not delay or fail sharing; send_email asserts configuration and rendering can raise, so both are guarded.","rejected_alternatives":[{"title":"Send inline like create_user does","reason":"An exception or a slow SMTP server would fail or stall the share request."},{"title":"Task queue with retries","reason":"No queue exists in the project and delivery guarantees were not requested."}]},"l
... [8197 more characters]
````
</details>
<details><summary>result, 11714 chars</summary>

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
... [9214 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/api/deps.py; grep -rnE "Item\b" app --include=*.py | grep -v "models.py\|routes/items.py"; ls app/api/routes app/alembic/versions tests/api/routes tests/utils
````
<details><summary>result, 14300 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemHistory,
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


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


def display_name(user: User | None) -> str:
    """
    What other people see of a person; never the email address.

    `user` is None when the account has been deleted.
    """
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User) -> UserPublic:
    """
    The account as `viewer` may see it: the email only if it is their own.
    """
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if user.id == viewer.id else None,
            "name": display_name(user),
        },
    )


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete the account with its items and shares.

    Losing a share this way is recorded in the item's history.
    """
    # Lock the items first, then the account: a change to one of the items can
    # finish, and no new share for 
... [11800 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py tests/api/routes/test_api_rules.py tests/utils/item.py tests/utils/user.py; cat tests/conftest.py; sed -n 1,140p tests/api/routes/test_item_history.py; cat app/alembic/versions/5b2e*.py; cat /opt/ursus/docs/constraints.md /opt/ursus/docs/edge-types.md
````
<details><summary>result, 28843 chars</summary>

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
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Re
... [26343 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus check --strict; ursus sync --help; ursus context ITEM-02 MANAGE-01 MANAGE-05 ITEM-07 HIST-01 | head -150
````
<details><summary>result, 9744 chars</summary>

````
ok: 0 error(s), 0 warning(s)
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <PATH>... [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range), before `--code`; default: the last commit. Ignored with `--staged`

Options:
      --code <PATH>...    Paths whose change needs a spec change, relative to the root of the repository
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
# ITEM-02 [behavior]: Edit permission allows changing the item

{
  "expectation": "When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden",
      "asserts": [
        "the second re-reads the row and finds title and description unchanged"
      ]
    }
  ],
  "constraints": [
    "The owner_id of the item does not change."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops), APP (3 hops)

# MANAGE-01 [behavior]: Owner shares an item by email

{
  "expectation": "When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body",
      "asserts": [
        "the recipient can then GET the item with that access",
        "bad permission or bad email gives 422"
      ]
    }
  ],
  "constraints": [
    "Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePu
... [7244 more characters]
````
</details>

**11. MarkChapter** 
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

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner:''', '''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Set while the item is put away: it is then in no list and frozen
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )
    owner:''')
sub(m, '''    unshared = "unshared"
''', '''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
sub(m, '''    created_at: datetime | None = None
    access: ItemAccess
''', '''    created_at: datetime | None = None
    archived_at: datetime | None
    access: ItemAccess
''')

c = "app/crud.py"
sub(c, '''def _item_access(''', '''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore an item loaded with `get_item_for_change`.

    Asking for the state the item is already in changes and records nothing.
    """
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        add_item_history(
            session=session,
            item_id=db_item.id,
            user_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def _item_access(''')

d = "app/api/deps.py"
sub(d, "from app.models import TokenPayload, User\n", "from app.models import Item, TokenPayload, User\n")
p = pathlib.Path(d)
p.write_text(p.read_text() + '''

def check_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Every route that changes an item or who can reach it calls this, after the
    permission check and before anything else; only restore and delete do not.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
''')

r = "app/api/routes/items.py"
sub(r, "from app.api.deps import CurrentUser, SessionDep\n", "from app.api.deps import CurrentUser, SessionDep, check_not_archived\n")
sub(r, '''    scope: Literal["shared", "all"] | None = None,
) -> Any:''', '''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(r, '''    with you. `all`: own items and items shared with you.
    """''', '''    with you. `all`: own items and items shared with you.

    Archived items are left out. With `archived=true` only they are returned.
    """''')
sub(r, '''    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "
... [3994 more characters]
````
<details><summary>result, 942 chars</summary>

````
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
````
</details>

Archive and restore, the list filter and the 409 freeze are in place. Next come the tests and the spec graph.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_items_sharing.py"); s=p.read_text()
old='total = db.exec(select(func.count()).select_from(Item)).one()'
assert s.count(old)==1
s=s.replace(old,'''total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()''')
if "col," not in s and " col" not in s.split("from sqlmodel import",1)[1].split("\n")[0]:
    s=s.replace("from sqlmodel import ","from sqlmodel import col, ",1)
p.write_text(s)
EOF
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from datetime import datetime
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.main import app
from app.models import Item, ItemShare, ItemUpdate, SharePermission, User
from tests.api.routes.test_item_history import (
    events,
    headers_for,
    history,
    make_old_item,
    make_user,
    share,
)

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"
ARCHIVED = (409, {"detail": "Item is archived"})

Headers = dict[str, str]


class World:
    """An item with an owner, an editor, a viewer, a stranger and a superuser."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.owner, self.editor, self.viewer, self.stranger = (
            make_user(db) for _ in range(4)
        )
        self.admin = make_user(db, is_superuser=True)
        self.owner_h, self.editor_h, self.viewer_h, self.stranger_h, self.admin_h = (
            headers_for(client, db, user)
            for user in (
                self.owner,
                self.editor,
                self.viewer,
                self.stranger,
                self.admin,
            )
        )
        self.item = make_old_item(db, self.owner)
        self.url = f"{ITEMS}/{self.item.id}"
        share(client, self.owner_h, self.item.id, self.editor, "edit")
        share(client, self.owner_h, self.item.id, self.viewer, "view")


def archive(client: TestClient, headers: Headers, url: str) -> Any:
    response = client.post(f"{url}/archive", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


def restore(client: TestClient, headers: Headers, url: str) -> Any:
    response = client.post(f"{url}/restore", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


def state(db: Session, item_id: uuid.UUID) -> Any:
    """Everything stored about the item and who can reach it."""
    db.expire_all()
    item = db.get(Item, item_id)
    assert item
    shares = {
        share.user_id: share.permission
        for share in db.query(ItemShare).filter_by(item_id=item_id)
    }
    return item.model_dump(), shares


@pytest.mark.parametrize("who", ["owner", "admin"])
def test_archive_and_restore(client: TestClient, db: Session, who: str) -> No
... [10831 more characters]
````
<details><summary>result, 7077 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 5b2e9d4a7c31 -> 8d3f1a6b2c94, Add archived_at to item
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 8d3f1a6b2c94 -> 5b2e9d4a7c31, Add archived_at to item
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.
... [4577 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff check --fix -q tests; sed -i 's/for share in db.query(ItemShare).filter_by(item_id=item_id)/for share in db.exec(select(ItemShare).where(ItemShare.item_id == item_id))/; s/^from sqlmodel import Session$/from sqlmodel import Session, select/' tests/api/routes/test_item_archive.py; pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | grep -E "^E |passed|failed|Error" | head -40
````
<details><summary>result, 1175 chars</summary>

````
            raise orm_exc.DetachedInstanceError(
                raise sa_exc.InvalidRequestError(
>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<Item at 0x7f51ea237250>' has been deleted, or its row is otherwise not present.
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py:1686: ObjectDeletedError
            raise orm_exc.DetachedInstanceError(
                raise sa_exc.InvalidRequestError(
>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<Item at 0x7f51ea2cbf70>' has been deleted, or its row is otherwise not present.
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py:1686: ObjectDeletedError
            raise orm_exc.DetachedInstanceError(
                raise sa_exc.InvalidRequestError(
>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<Item at 0x7f51ea2c9e50>' has been deleted, or its row is otherwise not present.
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py:1686: ObjectDeletedError
3 failed, 13 passed in 28.13s
````
</details>

The three failures come from my test code, which reads the id of an item object after the row was deleted. I'll keep the id separately.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_item_archive.py"); s=p.read_text()
s=s.replace('        self.url = f"{ITEMS}/{self.item.id}"','        self.item_id = self.item.id\n        self.url = f"{ITEMS}/{self.item_id}"')
s=s.replace("w.item.id","w.item_id")
p.write_text(s)
EOF
ruff format -q app tests; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format --check app tests; git status --short
````
<details><summary>result, 595 chars</summary>

````
........................................................................ [ 50%]
......................................................................   [100%]
142 passed in 65.86s (0:01:05)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
 M app/api/deps.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_api_rules.py
 M tests/api/routes/test_items_sharing.py
?? app/alembic/versions/8d3f1a6b2c94_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
````
</details>

**16. MarkChapter** 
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

**17. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help
````
<details><summary>result, 1761 chars</summary>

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
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template
T=tests/api/routes/test_item_archive.py
ursus new feature ARCHIVE --title "Archive" --description "People put items away instead of deleting them, and bring them back." --parent APP
ursus new data_model DM-ARCHIVE --title "Item.archived_at" --parent ARCHIVE \
 --statement "\`Item.archived_at\`: timezone aware, nullable, null as long as the item is not archived; it is the only record of an item being archived. \`ItemPublic.archived_at\` is in every returned item, null included. Items that existed before are not archived." \
 --verification "cd backend && alembic upgrade head && alembic downgrade 5b2e9d4a7c31 && alembic upgrade head && alembic check" --assert "the migration matches the model and is reversible"
ursus new behavior ARCH-01 --title "Owner archives and restores an item" --parent ARCHIVE --link depends_on:DM-ARCHIVE \
 --expectation "When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200; others get 403 \`Not enough permissions\`, an unknown item 404 \`Item not found\`." \
 --constraint "Archiving an archived item or restoring one that is not archived changes nothing (archived_at stays, no history entry) and is no error." \
 --constraint "200, not 201, because nothing is created." \
 --verification "cd backend && pytest $T::test_archive_and_restore $T::test_only_owner_and_superusers_put_away" \
 --assert "owner and superuser archive and restore; the answer is the item with archived_at set or null and nothing else changed" \
 --assert "repeating either changes and records nothing" \
 --assert "one \`archived\` and one \`restored\` entry with the actor" \
 --assert "edit, view and stranger get 403 on both and nothing changes; unknown item 404"
ursus new behavior ARCH-02 --title "The archive is listed on request" --parent ARCHIVE --link depends_on:DM-ARCHIVE \
 --expectation "When GET /items/?archived=true is called, \`data\` and \`count\` cover the archived items instead of the others, for no scope and for every \`scope\` alike; without \`archived\` (or with false) they cover only items that are not archived." \
 --constraint "Apart from that, scope, order (newest created first, not last archived), skip and limit work as without \`archived\`." \
 --verification "cd backend && pytest $T::test_archived_items_are_listed_only_in_the_archive" \
 --assert "no scope, shared and all: each item is in exactly one of the two listings, for owner, recipients and superuser, and count matches"
ursus new behavior ARCH-03 --title "An archived item still opens by its address" --parent ARCHIVE --link depends_on:DM-ARCHIVE \
 --expectation "When someone who could open an item before it was archived reads it, its history or (owner and superusers) its shares, they get it as before; \`access\` still says owner, edit or view." \
 --verification "cd backend && pytest $T::test_archived_item_still_opens_by_its_address" \
 --assert "owner, su
... [5556 more characters]
````
<details><summary>result, 1433 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
created nodes/policies/POL-ARCHIVE-HIDDEN.json
created nodes/policies/POL-ARCHIVE-FROZEN.json
created nodes/policies/POL-OWNER.json
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 46 node(s))
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-04, ITEM-05, MANAGE-06, POL-HISTORY, DM-HISTORY, ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, POL-ARCHIVE-HIDDEN, POL-ARCHIVE-FROZEN, POL-OWNER
Changed, but not in what they say: APP, POL-API

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-HISTORY
HIST-02	History starts empty and goes with the item	via DM-HISTORY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 24 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 26 nodes
POL-ARCHIVE-HIDDEN	What is archived is out of the way	binds 26 nodes
POL-ARCHIVE-FROZEN	An archived item is frozen	binds 26 nodes
POL-OWNER	Editors work on content, the rest is the owner's	binds 26 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph checks are clean. Next, a consistency tweak to the two scope behaviours, then a check that the new tests actually fail when each rule is broken.


**19. Bash** 
````
cd /work/full-stack-fastapi-template
python - <<'EOF'
import pathlib
for i,old in (("ITEM-06","`data` holds only items the caller has a share on and does not own,"),("ITEM-07","`data` holds the caller's own items and those shared with them,")):
    p=pathlib.Path(f"specgraph/nodes/behaviors/{i}.json"); s=p.read_text(); assert old in s
    p.write_text(s.replace(old,old+" leaving out archived ones unless `archived=true` asks for those instead,"))
EOF
ursus fmt; ursus check --strict; ursus fmt --check && echo fmt-ok
cd backend
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
T="tests/api/routes/test_item_archive.py"
muts=[
 ("app/api/routes/items.py","    check_not_archived(item)\n    item = crud.update_item(","    item = crud.update_item("),
 ("app/api/routes/item_shares.py","    check_not_archived(item)\n    recipient","    recipient"),
 ("app/api/routes/item_shares.py","    check_not_archived(item)\n    removed","    removed"),
 ("app/api/routes/items.py","    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived","    if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived"),
 ("app/api/routes/items.py","[is_archived if archived else ~is_archived]","[]"),
 ("app/api/routes/items.py","count_statement = select(func.count()).select_from(Item).where(*filters)","count_statement = select(func.count()).select_from(Item).where(*filters[1:])"),
 ("app/api/routes/items.py","        filters += [is_shared_with_me","        filters = [is_shared_with_me"),
 ("app/crud.py","if (db_item.archived_at is not None) != archived:","if True:"),
 ("app/crud.py","action=ItemAction.archived if archived else ItemAction.restored,","action=ItemAction.changed,"),
]
for f,a,b in muts:
    p=pathlib.Path(f); s=p.read_text(); assert s.count(a)==1,a
    p.write_text(s.replace(a,b))
    try:
        r=subprocess.run(["pytest","-q","-p","no:warnings",T],capture_output=True,text=True)
        print(f, repr(a[:50]), r.stdout.strip().splitlines()[-1])
    finally: p.write_text(s)
EOF
python /tmp/mut.py
pytest -q -p no:warnings 2>&1 | tail -2
alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; git status --short
````
<details><summary>result, 1108 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
fmt-ok
app/api/routes/items.py '    check_not_archived(item)\n    item = crud.updat' 4 failed, 12 passed in 16.03s
app/api/routes/item_shares.py '    check_not_archived(item)\n    recipient' 2 failed, 14 passed in 24.35s
app/api/routes/item_shares.py '    check_not_archived(item)\n    removed' 2 failed, 14 passed in 28.85s
app/api/routes/items.py '    if access != ItemAccess.owner:\n        raise H' 3 failed, 13 passed in 28.18s
Command did not complete within its 120s timeout and was moved to the background (ID: btjsk4iva). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tasks/btjsk4iva.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

While the mutation run finishes, I'll write the work log.


**20. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log: Archive

- (minor, guessed) "Nothing about it can be changed" meets the existing rule that anyone may remove their own share. Followed the request: 409 on archived items too.
- (minor, guessed) Account deletion removes shares, also on archived items. Refusing would block deleting an account, so it stays allowed and is recorded.
- (minor) `tests/api/routes/test_api_rules.py` requires 201 for every new POST and says its exemption sets never grow, while POL-API asks for 201 only where something is created. Added a separate set for POSTs that create nothing.
- (minor) My mutation check (9 mutants, full archive test file each) exceeded the 120 s foreground limit and was moved to the background.
EOF
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tasks/btjsk4iva.output
````
<details><summary>result, 780 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
fmt-ok
app/api/routes/items.py '    check_not_archived(item)\n    item = crud.updat' 4 failed, 12 passed in 16.03s
app/api/routes/item_shares.py '    check_not_archived(item)\n    recipient' 2 failed, 14 passed in 24.35s
app/api/routes/item_shares.py '    check_not_archived(item)\n    removed' 2 failed, 14 passed in 28.85s
app/api/routes/items.py '    if access != ItemAccess.owner:\n        raise H' 3 failed, 13 passed in 28.18s
app/api/routes/items.py '[is_archived if archived else ~is_archived]' 1 failed, 15 passed in 30.54s
app/api/routes/items.py 'count_statement = select(func.count()).select_from' 1 failed, 15 passed in 31.90s
app/api/routes/items.py '        filters += [is_shared_with_me' 1 failed, 15 passed in 30.18s
````
</details>

**21. Bash** 
````
sleep 110; cat /tmp/claude-0/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tasks/btjsk4iva.output
````
<details><summary>result, 969 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
fmt-ok
app/api/routes/items.py '    check_not_archived(item)\n    item = crud.updat' 4 failed, 12 passed in 16.03s
app/api/routes/item_shares.py '    check_not_archived(item)\n    recipient' 2 failed, 14 passed in 24.35s
app/api/routes/item_shares.py '    check_not_archived(item)\n    removed' 2 failed, 14 passed in 28.85s
app/api/routes/items.py '    if access != ItemAccess.owner:\n        raise H' 3 failed, 13 passed in 28.18s
app/api/routes/items.py '[is_archived if archived else ~is_archived]' 1 failed, 15 passed in 30.54s
app/api/routes/items.py 'count_statement = select(func.count()).select_from' 1 failed, 15 passed in 31.90s
app/api/routes/items.py '        filters += [is_shared_with_me' 1 failed, 15 passed in 30.18s
app/crud.py 'if (db_item.archived_at is not None) != archived:' 2 failed, 14 passed in 31.85s
app/crud.py 'action=ItemAction.archived if archived else ItemAc' 2 failed, 14 passed in 35.14s
````
</details>

All nine deliberate breakages were caught. Now waiting for the final full run and the migration check.


**22. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tasks/btjsk4iva.output | tail -16
````
<details><summary>result, 688 chars</summary>

````
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-API.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
?? app/alembic/versions/8d3f1a6b2c94_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/behaviors/ARCH-03.json
?? ../specgraph/nodes/data-models/DM-ARCHIVE.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
?? ../specgraph/nodes/policies/POL-ARCHIVE-HIDDEN.json
?? ../specgraph/nodes/policies/POL-OWNER.json

[exited with code 0]
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template; grep -B3 -A4 "passed" /tmp/claude-0/-work-full-stack-fastapi-template/60f2dfe5-b600-405f-8bda-f72fe766c8b3/tasks/btjsk4iva.output | tail -8; git diff --stat; git diff specgraph/nodes/features/APP.json specgraph/nodes/policies/POL-API.json; cd backend; alembic current 2>&1 | tail -1; python -c "
from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; print('dm-share ok')" 2>&1 | tail -1
````
<details><summary>result, 2558 chars</summary>

````
app/crud.py 'if (db_item.archived_at is not None) != archived:' 2 failed, 14 passed in 31.85s
app/crud.py 'action=ItemAction.archived if archived else ItemAc' 2 failed, 14 passed in 35.14s
......................................................................   [100%]
142 passed in 67.67s (0:01:07)
No new upgrade operations detected.
 M app/api/deps.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 backend/app/api/deps.py                        | 13 +++++++-
 backend/app/api/routes/item_shares.py          |  6 ++--
 backend/app/api/routes/items.py                | 46 +++++++++++++++++++++++---
 backend/app/crud.py                            | 22 ++++++++++++
 backend/app/models.py                          |  8 +++++
 backend/tests/api/routes/test_api_rules.py     |  9 ++++-
 backend/tests/api/routes/test_items_sharing.py |  6 ++--
 specgraph/graph.json                           | 40 ++++++++++++++++++++++
 specgraph/nodes/behaviors/ITEM-04.json         |  2 +-
 specgraph/nodes/behaviors/ITEM-05.json         |  6 ++--
 specgraph/nodes/behaviors/ITEM-06.json         |  2 +-
 specgraph/nodes/behaviors/ITEM-07.json         |  2 +-
 specgraph/nodes/behaviors/MANAGE-06.json       |  2 +-
 specgraph/nodes/data-models/DM-HISTORY.json    |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json      |  2 +-
 specgraph/nodes/domain/DOM-ACCESS.json         |  2 +-
 specgraph/nodes/features/APP.json              |  3 +-
 specgraph/nodes/policies/POL-API.json          |  2 +-
 specgraph/nodes/policies/POL-HISTORY.json      |  9 ++---
 19 files changed, 157 insertions(+), 27 deletions(-)
diff --git a/specgraph/nodes/features/APP.json b/specgraph/nodes/features/APP.json
index 55f0534..98db5ee 100644
--- a/specgraph/nodes/features/APP.json
+++ b/specgraph/nodes/features/APP.json
@@ -8,7 +8,8 @@
     "contains": [
       "SHARE",
       "HISTORY",
-      "NAMES"
+      "NAMES",
+      "ARCHIVE"
     ]
   }
 }
diff --git a/specgraph/nodes/policies/POL-API.json b/specgraph/nodes/policies/POL-API.json
index 5d01a51..0094b53 100644
--- a/specgraph/nodes/policies/POL-API.json
+++ b/specgraph/nodes/policies/POL-API.json
@@ -10,7 +10,7 @@
       "command": "cd backend && pytest tests/api/routes/test_api_rules.py",
       "asserts": [
         "every list outside the three named has a `limit` with maximum 100",
-        "every POST outside the earlier ones declares 201"
+        "every POST outside the earlier ones declares 201, except archive and restore, which create noth
... [58 more characters]
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A && git commit -q -F - <<'EOF'
Add item archive: put items away and freeze them

POST /items/{id}/archive and /restore for the owner and superusers, a new
`archived_at` field, and GET /items/?archived=true. Archived items are left
out of lists and counts and refuse every change with 409 until restored.
Adds the history actions `archived` and `restored` and a migration.

Open decisions:
- Removing one's own share of an archived item is refused (alternative: keep it possible). DOM-ACCESS, POL-ARCHIVE-FROZEN
- Deleting an account still removes its shares on archived items (alternative: keep or refuse). POL-ARCHIVE-FROZEN
- A change request on an archived item gets 409 even if it would change nothing (alternative: 200). POL-ARCHIVE-FROZEN
- Archiving and restoring are recorded in the history. DM-HISTORY, ARCH-01
- Both answer 200, not 201, as nothing is created. ARCH-01
- `access` on an archived item is unchanged (alternative: report `view`). ARCH-03
- The archive is ordered like other lists, by creation, not by archiving time. ARCH-02
EOF
ursus sync --code backend; ursus check --strict; git status --short; git log --oneline | head -1
````
<details><summary>result, 131 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
053009b Add item archive: put items away and freeze them
````
</details>

The archive is built in the backend and committed as one commit (`053009b`), with code and spec graph updated together.

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Both return the item, and repeating either changes nothing.
- Items have `archived_at`, added by a new database migration.
- Archived items are left out of the item list and its count. `GET /items/?archived=true` returns only the archived ones, with any `scope`.
- An archived item still opens by its address. Editing it or changing its shares gives 409 `Item is archived`; restoring and deleting still work.
- The history records `archived` and `restored`, following the existing rule that everything done to an item is recorded.
- Your rules are in the graph as three product-wide policies, so they also bind future features: archived items are hidden, archived items are frozen, and people with `edit` change only title and description.

**Decided for you (please overrule any you disagree with)**
- **Leaving a shared item:** people can normally remove their own share, but not while the item is archived. I read "nothing can be changed, by anyone" as covering this.
- **Deleting an account:** this still works and removes that account's shares on archived items too, recorded as `unshared`.
- **Changes that change nothing:** saving identical content to an archived item still gives 409.
- **Editors removing themselves:** this stays the one exception to "who sees it is up to the owner".
- **Smaller points:**
  - Archive and restore answer 200, since nothing is created.
  - `access` on an archived item still says `owner`, `edit` or `view`.
  - The archive is sorted by creation date, not by when items were archived.

**Checks**
- `pytest`: 142 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration: upgrade, downgrade and `alembic check` passed.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync` is fine.
- I broke the code on purpose in nine ways, and the new tests caught each one.

I changed two existing tests: the superuser list test now counts only items that aren't archived, and the API rules test exempts archive and restore from "new POSTs answer 201".

The frontend is untouched and its generated client isn't regenerated, as the task was backend only. The work log is in `/work/handoff/worklog.md`.
